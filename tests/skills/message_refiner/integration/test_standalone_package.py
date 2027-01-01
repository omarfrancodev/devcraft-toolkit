"""Verify that Message Refiner ships as one self-contained folder."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_distribution import validate_distribution
from scripts.validate_repository import validate_repository

ROOT = Path(__file__).resolve().parents[4]


class MessageRefinerPackageTests(unittest.TestCase):
    def setUp(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        entries = [item for item in catalog["skills"] if item["name"] == "message-refiner"]
        self.assertEqual(entries, [{
            "name": "message-refiner",
            "role": "support",
            "status": "available",
            "path": "skills/message-refiner",
            "requires": [],
        }])
        router = next(item for item in catalog["skills"] if item["name"] == "devcraft-router")
        self.assertNotIn("message-refiner", router["requires"])

        directory = ROOT / "tests/.tmp"
        directory.mkdir(exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=directory)
        self.addCleanup(temp.cleanup)
        self.package = Path(temp.name)
        self.skill = self.package / entries[0]["path"]
        shutil.copytree(ROOT / entries[0]["path"], self.skill)

        # Only the validators consume the package metadata and root assets.
        catalog["skills"] = entries
        (self.package / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")
        for path in ("plugin.json", ".claude-plugin/plugin.json",
                     ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            (self.package / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, self.package / path)
        shutil.copytree(ROOT / "assets", self.package / "assets")

    def test_standalone_without_router_or_root_docs(self):
        self.assertEqual(validate_repository(self.package), [])
        self.assertEqual(validate_distribution(self.package), [])
        self.assertFalse((self.package / "docs").exists())
        self.assertEqual(list(self.skill.parent.iterdir()), [self.skill])

    def test_missing_examples_break_the_local_reference(self):
        (self.skill / "references/examples.md").unlink()
        self.assertTrue(any(issue.code == "missing-resource"
                            and issue.path == "skills/message-refiner/SKILL.md"
                            for issue in validate_repository(self.package)))

    def test_missing_presentation_breaks_distribution(self):
        (self.skill / "agents/openai.yaml").unlink()
        self.assertTrue(any(issue.code == "distribution-skill-interface"
                            and issue.path == "skills/message-refiner/agents/openai.yaml"
                            for issue in validate_distribution(self.package)))
