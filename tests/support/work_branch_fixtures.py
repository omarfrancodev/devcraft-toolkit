"""Owned primitive recipes and semantic snapshots; never installed runtime policy."""
from pathlib import Path
from subprocess import CompletedProcess
from tests.support.remote_git_fixtures import git, refs, head
from tests.support.git_fixtures import snapshot_repository


def branch_snapshot(repo: Path) -> dict:
    raw=snapshot_repository(repo)
    return {
        "head": raw["HEAD"], "symbolic": raw["symbolic-HEAD"], "refs": refs(repo),
        "index": git(repo,"ls-files","--stage","-z").stdout.hex(),
        "files": {k:v for k,v in raw.items() if k.startswith(("working:","working-mode:"))},
        "config": git(repo,"config","--local","--null","--list").stdout.hex(),
    }


def create_linked_branch(repo: Path, name: str, destination: Path, source_oid: str):
    # Exercise the protocol's linked-root comparison against the current fixture registry.
    listing = git(repo, "worktree", "list", "--porcelain", "-z").stdout
    roots = [
        Path(field.removeprefix(b"worktree ").decode("utf-8")).resolve()
        for field in listing.split(b"\0")
        if field.startswith(b"worktree ")
    ]
    target = destination.resolve()
    if any(root == target or root in target.parents for root in roots[1:]):
        return CompletedProcess(["worktree destination guard"], 1, b"",
                                b"Destination belongs to a registered linked checkout")
    return git(repo, "worktree", "add", "--no-track", "-b", name,
               str(destination), source_oid, check=False)


def create_branch(repo: Path, name: str, source_oid: str):
    # Explicit in-place mode. Caller owns name validation and preflight.
    # This deliberately exposes Git's actual partial effects, not a policy simulator.
    return git(repo,"switch","--no-guess","--no-track","--no-recurse-submodules",
               "--no-overwrite-ignore","-c",name,source_oid,check=False)
