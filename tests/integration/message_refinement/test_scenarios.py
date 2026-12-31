"""Keep replay inputs separate from assertions and cover both owners' scopes."""
import json
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1] / "skills/message_refiner"


class MessageScenarioTests(unittest.TestCase):
    def test_scoped_replay_inputs(self):
        ids = []
        for fixture, scenario in (
            (SKILL / "fixtures/messages.json", SKILL / "scenarios/refinement.md"),
            (HERE / "fixtures/requests.json", HERE.parent / "scenarios/message-refinement-routing.md"),
        ):
            data = json.loads(fixture.read_text(encoding="utf-8"))
            self.assertEqual(data["schema_version"], 1)
            checks = re.findall(r"^\| (MR-\d+) \|", scenario.read_text(encoding="utf-8"), re.M)
            self.assertCountEqual(checks, [case["id"] for case in data["cases"]])
            for case in data["cases"]:
                with self.subTest(case=case["id"]):
                    ids.append(case["id"])
                    self.assertEqual(set(case), {"id", "turns", "allowed_effects"})
                    self.assertEqual(case["allowed_effects"], [])
                    self.assertTrue(case["turns"])
                    for turn in case["turns"]:
                        self.assertEqual(set(turn), {"role", "content"})
                        self.assertEqual(turn["role"], "user")
                        self.assertTrue(turn["content"].strip())
        self.assertCountEqual(ids, [f"MR-{number:02d}" for number in range(1, 49)])
