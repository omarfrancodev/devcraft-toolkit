import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[4]
class PublicationPackage(unittest.TestCase):
    def entries(self):return {e["name"]:e for e in json.loads((ROOT/"catalog.json").read_text(encoding="utf-8"))["skills"]}
    def closure(self,names):
        entries=self.entries();found=set()
        def visit(n):
            if n in found:return
            found.add(n)
            for d in entries[n]["requires"]:visit(d)
        for n in names:visit(n)
        return found
    def test_publication_available_with_five_folder_closure(self):
        e=self.entries()["git-publication-workflow"];self.assertEqual("available",e["status"])
        self.assertEqual({"git-push-branch","task-progress-tracker"},set(e["requires"]))
        self.assertEqual({"git-publication-workflow","git-push-branch","task-progress-tracker","git-inspect-context","git-preflight-check"},self.closure(["git-publication-workflow"]))
        for n in self.closure(["git-publication-workflow"]):self.assertTrue((ROOT/"skills"/n/"SKILL.md").is_file())
    def test_optional_publication_union_is_fifteen_folders(self):
        selected=["git-publication-workflow","git-create-branch","git-commit-workflow","git-update-branch","git-prepare-pull-request","git-merge-pull-request"]
        self.assertEqual({"git-publication-workflow","git-push-branch","task-progress-tracker","git-inspect-context","git-preflight-check","git-create-branch","git-commit-workflow","git-plan-commits","git-stage-changes","git-analyze-changes","conventional-commit-writer","project-validation","git-update-branch","git-prepare-pull-request","git-merge-pull-request"},self.closure(selected))
