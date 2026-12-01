"""Test-only execution of the documented local-history recipe."""

import re
from pathlib import Path
from typing import NamedTuple

from tests.support.git_fixtures import _git

SAFE = ["--no-pager", "--no-optional-locks", "--no-lazy-fetch", "--no-replace-objects",
        "-c", "core.fsmonitor=false", "-c", "maintenance.auto=false", "-c", "gc.auto=0",
        "-c", "log.showSignature=false"]
DISPLAY = ["--no-notes", "--no-decorate", "--color=never", "--no-ext-diff", "--no-textconv"]
FULL_OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")


class RevisionPin(NamedTuple):
    anchor: Path
    revision: str
    observation: tuple[str, str | None]


def query(repo, *args, check=True, binary=False, git_dir=None, input_data=None):
    location = [f"--git-dir={git_dir}"] if git_dir is not None else []
    return _git([*SAFE, *location, *args], cwd=git_dir or repo, check=check,
                binary=binary, input_data=input_data)


def _git_path(repo, *args):
    result = query(repo, "rev-parse", "--path-format=absolute", *args, check=False, binary=True)
    if result.returncode:
        return None
    path = Path(result.stdout.removesuffix(b"\n").decode("utf-8"))
    return path.resolve() if path.is_absolute() else None


def _pin(repo, revision):
    resolved = query(repo, "rev-parse", "--verify", "--end-of-options", revision + "^{commit}", check=False)
    oid = resolved.stdout.strip()
    if not resolved.returncode and FULL_OID.fullmatch(oid) and int(oid, 16):
        return "pinned", oid
    if revision == "HEAD":
        symbolic = query(repo, "symbolic-ref", "-q", "HEAD", check=False)
        ref = symbolic.stdout.rstrip("\n")
        if not symbolic.returncode and ref.startswith("refs/heads/"):
            ref_exists = query(repo, "show-ref", "--verify", "--quiet", ref, check=False)
            if ref_exists.returncode == 1:
                return "unborn", None
    return "unavailable", None


def _inventory(repo, common_dir):
    capture = query(repo, "worktree", "list", "--porcelain", "-z", check=False, binary=True)
    raw = capture.stdout
    limit = bool(capture.returncode or not raw.endswith(b"\0\0"))
    entries = []
    seen = set()
    for record in raw.split(b"\0\0")[:-1]:
        try:
            fields = record.decode("utf-8").split("\0")
            key, separator, path_text = fields[0].partition(" ")
            path = Path(path_text)
            if not separator or key != "worktree" or not path.is_absolute() or path in seen:
                raise ValueError("Invalid registered path")
            seen.add(path)
            entries.append(_checkout(path, fields[1:], common_dir))
        except (OSError, UnicodeError, ValueError):
            limit = True
    return entries, limit or not entries


def _checkout(path, fields, common_dir):
    flags = {field.partition(" ")[0] for field in fields}
    branch = next((field.removeprefix("branch ") for field in fields if field.startswith("branch ")), None)

    def observation(state, oid=None):
        return {"path": path, "oid": oid, "state": state, "branch": branch,
                "locked": "locked" in flags, "detached": "detached" in flags}

    if "bare" in flags:
        return observation("bare")
    recorded_tips = [field.removeprefix("HEAD ") for field in fields if field.startswith("HEAD ")]
    if len(recorded_tips) != 1 or not FULL_OID.fullmatch(recorded_tips[0]):
        return observation("malformed")
    if "prunable" in flags:
        return observation("prunable")
    if not path.is_dir():
        return observation("unavailable")
    if _git_path(path, "--show-toplevel") != path.resolve() or _git_path(path, "--git-common-dir") != common_dir:
        return observation("mismatched")
    state, oid = _pin(path, "HEAD")
    recorded = recorded_tips[0]
    if (state == "pinned" and oid != recorded) or (state == "unborn" and int(recorded, 16)):
        return observation("moved_before_pin")
    return observation(state, oid)


def _graph(common_dir, tips, budget, limits):
    revision_input = ("\n".join(tips) + "\n").encode("ascii")
    walk = query(
        common_dir, "rev-list", "--stdin", f"--max-count={budget + 1}",
        check=False, binary=True, git_dir=common_dir, input_data=revision_input,
    )
    if walk.returncode:
        limits.append("walk_error")
        return tips
    oids = walk.stdout.decode("ascii").splitlines()
    if (len(oids) > budget + 1 or len(oids) != len(set(oids))
            or any(not FULL_OID.fullmatch(oid) or not int(oid, 16) for oid in oids)
            or (len(oids) <= budget and not set(tips).issubset(oids))):
        limits.append("malformed_walk")
        return tips
    if len(oids) > budget:
        limits.append("budget")
    return list(dict.fromkeys([*tips, *oids]))[:budget]


def _metadata(common_dir, oid):
    metadata = query(
        common_dir, "show", "-s", *DISPLAY, "--format=%H%x00%P%x00%an%x00%ae%x00%at%x00%ct",
        oid, "--", check=False, git_dir=common_dir,
    )
    if metadata.returncode:
        raise ValueError("Metadata unavailable")
    sha, parents, name, email, authored, committed = metadata.stdout.removesuffix("\n").split("\0")
    parent_oids = parents.split()
    if sha != oid or any(not FULL_OID.fullmatch(parent) or not int(parent, 16) for parent in parent_oids):
        raise ValueError("Unexpected history OID")
    return {"oid": oid, "parents": parent_oids, "author_name": name, "author_email": email,
            "author": int(authored), "committer": int(committed), "message": None}


def history(repo: Path, *, start: int, end: int, emails: set[str] | None,
            basis: str = "author", budget: int = 1000, include_merges: bool = False,
            revision: str | None = None, expected_common_dir: Path | None = None,
            pinned_aliases: tuple[RevisionPin, ...] = ()) -> dict:
    if start >= end or basis not in {"author", "committer"} or budget < 1:
        raise ValueError("Invalid normalized selection")
    result = {"status": "blocked", "oid": None, "tips": [], "worktrees": [], "freshness": "observed",
              "records": [], "examined": 0, "selected": [], "limits": []}
    limits = result["limits"]
    try:
        if pinned_aliases and expected_common_dir is not None:
            common_dir = expected_common_dir
        else:
            common_dir = _git_path(repo, "--git-common-dir")
        if expected_common_dir is not None and common_dir != expected_common_dir:
            limits.append("source_changed")
            return result
        if common_dir is None:
            return result
        if revision is None:
            worktrees, incomplete = _inventory(repo, common_dir)
            result["worktrees"] = worktrees
            if incomplete or any(entry["state"] not in {"bare", "pinned", "unborn"} for entry in worktrees):
                limits.append("worktree_inventory")
            if not incomplete and len(worktrees) == 1 and worktrees[0]["state"] == "bare":
                revision = "HEAD"
            else:
                observations = [(entry["state"], entry["oid"]) for entry in worktrees]
        if revision is not None:
            observations = [pinned_aliases[0].observation if pinned_aliases else _pin(repo, revision)]
    except (OSError, UnicodeError, ValueError):
        limits.append("source_error")
        return result

    tips = sorted({oid for state, oid in observations if state == "pinned"})
    has_unborn = any(state == "unborn" for state, _ in observations)
    if not tips and not has_unborn:
        return result
    result["tips"] = tips
    if len(tips) == 1:
        result["oid"] = tips[0]
    if len(tips) > budget:
        limits.append("tip_budget")
        result["status"] = "needs_decision"
        return result

    try:
        shallow = query(common_dir, "rev-parse", "--is-shallow-repository", check=False, git_dir=common_dir)
        value = shallow.stdout.strip()
        if shallow.returncode or value not in {"true", "false"}:
            limits.append("shallow_unknown")
        elif value == "true":
            limits.append("shallow")
    except (OSError, UnicodeError):
        limits.append("shallow_unknown")
    try:
        graft_path = common_dir / "info" / "grafts"
        if graft_path.read_bytes().strip():
            limits.append("grafts")
    except FileNotFoundError:
        pass
    except OSError:
        limits.append("grafts_unknown")

    try:
        commits = _graph(common_dir, tips, budget, limits) if tips else []
    except (OSError, UnicodeError):
        limits.append("walk_error")
        commits = tips
    for commit in commits:
        try:
            record = _metadata(common_dir, commit)
        except (OSError, UnicodeError, ValueError):
            limits.append("record_error")
            continue
        result["records"].append(record)
        if (start <= record[basis] < end and (emails is None or record["author_email"] in emails)
                and (include_merges or len(record["parents"]) < 2)):
            try:
                message = query(common_dir, "show", "-s", *DISPLAY, "--format=%B", commit, "--",
                                check=False, git_dir=common_dir)
                if message.returncode:
                    raise ValueError("Message unavailable")
                record["message"] = message.stdout.removesuffix("\n")
            except (OSError, UnicodeError, ValueError):
                limits.append("message_error")
            result["selected"].append(record)

    if revision is None:
        try:
            if _git_path(repo, "--git-common-dir") != common_dir:
                result["freshness"] = "unverified"
            else:
                latest, incomplete = _inventory(repo, common_dir)
                if incomplete:
                    result["freshness"] = "unverified"
                elif latest != result["worktrees"]:
                    result["freshness"] = "changed"
        except (OSError, UnicodeError, ValueError):
            result["freshness"] = "unverified"
    else:
        for pin in pinned_aliases or (RevisionPin(repo, revision, observations[0]),):
            freshness = _revision_freshness(pin, common_dir)
            if freshness == "changed" or result["freshness"] == "observed":
                result["freshness"] = freshness

    result["examined"] = len(result["records"])
    result["limits"] = list(dict.fromkeys(limits))
    if result["records"] or has_unborn:
        result["status"] = "limited" if limits else ("reported" if result["selected"] else "no_op")
    return result


_CONFIGURED_EMAIL = object()


def _effective_email(anchor):
    try:
        capture = query(anchor, "config", "--null", "--get", "user.email", check=False, binary=True)
        value = capture.stdout.decode("utf-8")
    except (OSError, UnicodeError):
        return None
    email, delimiter, remainder = value.partition("\0")
    if not capture.returncode and delimiter and not remainder:
        return email or None
    return None


def _revision_freshness(pin, common_dir):
    try:
        if _git_path(pin.anchor, "--git-common-dir") != common_dir:
            return "unverified"
        latest = _pin(pin.anchor, pin.revision)
        if latest[0] == "unavailable":
            return "unverified"
        return "observed" if latest == pin.observation else "changed"
    except (OSError, UnicodeError, ValueError):
        return "unverified"


def histories(selections, *, start, end, emails=_CONFIGURED_EMAIL, **filters):
    """Aggregate explicitly selected (anchor, revision) pairs without merging clones."""
    result = {"status": "blocked", "repositories": [], "records": [], "selected": []}
    scopes = {}
    identities = set()
    for anchor, revision in selections:
        try:
            common_dir = _git_path(anchor, "--git-common-dir")
        except (OSError, UnicodeError, ValueError):
            common_dir = None
        if common_dir is None:
            result["repositories"].append({"anchor": anchor, "common_dir": None, "status": "blocked"})
            identities.add(None)
            continue
        if emails is _CONFIGURED_EMAIL:
            identities.add(_effective_email(anchor))
        scopes.setdefault(common_dir, []).append((anchor, revision))
    if not scopes:
        return result
    if emails is _CONFIGURED_EMAIL:
        if len(identities) != 1 or None in identities:
            result["status"] = "needs_decision"
            return result
        emails = identities

    pins_by_scope = {}
    for common_dir, aliases in scopes.items():
        has_wide_scope = any(revision is None for _, revision in aliases)
        explicit = [(anchor, revision) for anchor, revision in aliases if revision is not None]
        if has_wide_scope and explicit:
            result["status"] = "needs_decision"
            return result
        if len(explicit) < 2:
            continue
        try:
            pins = []
            for anchor, revision in explicit:
                if _git_path(anchor, "--git-common-dir") != common_dir:
                    raise ValueError("Selected alias no longer matches the repository")
                pins.append(RevisionPin(anchor, revision, _pin(anchor, revision)))
        except (OSError, UnicodeError, ValueError):
            pins_by_scope[common_dir] = None
            continue
        if len({pin.observation for pin in pins}) != 1:
            result["status"] = "needs_decision"
            return result
        pins_by_scope[common_dir] = tuple(pins)

    for common_dir, aliases in scopes.items():
        anchor, revision = aliases[0]
        pins = pins_by_scope.get(common_dir, ())
        if pins is None:
            result["repositories"].append({"anchor": anchor, "common_dir": common_dir, "status": "blocked",
                                           "limits": ["source_changed"]})
            continue
        snapshot = history(anchor, start=start, end=end, emails=emails, revision=revision,
                           expected_common_dir=common_dir, pinned_aliases=pins, **filters)
        result["repositories"].append({"anchor": anchor, "common_dir": common_dir, **snapshot})
        for record in snapshot["records"]:
            record["repository"] = common_dir
        result["records"].extend(snapshot["records"])
        result["selected"].extend(snapshot["selected"])

    statuses = {snapshot["status"] for snapshot in result["repositories"]}
    if "needs_decision" in statuses:
        result["status"] = "needs_decision"
    elif statuses == {"blocked"}:
        result["status"] = "blocked"
    elif statuses & {"blocked", "limited"}:
        result["status"] = "limited"
    else:
        result["status"] = "reported" if result["selected"] else "no_op"
    return result
