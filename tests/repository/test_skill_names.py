"""Check canonical skill names where users choose and install capabilities."""
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


class SkillNameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        cls.skills = {item["name"]: item for item in catalog["skills"]
                      if item["status"] == "available"}
        cls.install = (ROOT / "docs/installation/individual-skills.md").read_text(encoding="utf-8")

    def test_router_lists_all_available_destinations(self):
        entry, = [name for name, item in self.skills.items() if item["role"] == "entry"]
        router = (ROOT / self.skills[entry]["path"] / "SKILL.md").read_text(encoding="utf-8")
        owners = re.findall(r"^\| [^|]+ \| `([a-z0-9-]+)` \|", router, re.MULTILINE)
        self.assertEqual(set(owners), self.skills.keys() - {entry})

    def test_individual_installation_lists_each_dependency_once(self):
        selections = re.findall(r"^\| `([a-z0-9-]+)` \| ([^|]+) \|$", self.install, re.MULTILINE)
        self.assertCountEqual([name for name, _ in selections], self.skills.keys())
        for name, selection in selections:
            with self.subTest(skill=name):
                expected = set()
                pending = [name]
                while pending:
                    current = pending.pop()
                    if current not in expected:
                        expected.add(current)
                        pending.extend(self.skills[current]["requires"])
                actual = [name] if selection == "That name only" else selection.strip("`").split()
                self.assertCountEqual(actual, expected)

    def test_pinned_report_examples_use_the_historical_selector_in_both_scopes(self):
        source = "https://github.com/omarfrancodev/devcraft-toolkit/tree/b05a8c4367dc02e33ac9d19a8eb98e0bdb31c04e"
        history = (ROOT / "docs/installation/preview.md").read_text(encoding="utf-8")
        examples = re.findall(r"```powershell\n(.*?)```", history, re.DOTALL)
        commands = [line for example in examples if source in example
                    for line in example.splitlines()
                    if " --skill " in line and " --skill $toolkitSkills " not in line]
        self.assertCountEqual(
            [(line.split(" --skill ")[1].split(" --agent ")[0], "--global" in line)
             for line in commands],
            [("natural-language-report-writer", False), ("natural-language-report-writer", True)],
        )

    def test_complete_installation_selects_every_available_skill_once(self):
        command = next(line for line in self.install.splitlines() if line.startswith("$toolkitSkills ="))
        self.assertCountEqual(re.findall(r"'([^']+)'", command), self.skills.keys())
