"""Synthetic traces test scoring only. They are never published as agent results."""
import json
from pathlib import Path
import tempfile
import unittest

from activation import CLIENTS, prepare, revision, score, trials


class ActivationTest(unittest.TestCase):
    def setUp(self):
        self.rows = trials()
        self.sample = {"client": "codex", "model": "test", "version": "test", "revision": revision(),
                       "seed": 1, "observations": []}

    def test_packs(self):
        with tempfile.TemporaryDirectory() as tmp:
            for client in CLIENTS:
                folder = Path(tmp) / client
                prepare(folder, client, 1)
                prompts = json.loads((folder / "prompts.json").read_text(encoding="utf-8"))
                self.assertEqual(len(prompts), 76)
                self.assertTrue(all(set(p) == {"id", "prompt"} for p in prompts))
                project = folder / "project"
                self.assertEqual(len(list(project.rglob("SKILL.md"))), 38)
                self.assertFalse((project / "observations.json").exists())
                result = score(json.loads((folder / "observations.json").read_text(encoding="utf-8")))
                self.assertFalse(result["complete"])
                self.assertIsNone(result["positive_activation"]["rate"])
                self.assertIsNone(result["false_activation"]["rate"])

    def test_accounting(self):
        for key, (_, target, kind) in self.rows.items():
            self.sample["observations"].append(
                {"id": key, "loaded": [target] if kind == "trigger" else [], "evidence": "fixture"})
        result = score(self.sample)
        self.assertTrue(result["complete"])
        self.assertEqual(result["positive_activation"]["rate"], 1)
        self.assertEqual(result["false_activation"]["rate"], 0)
        for row in self.sample["observations"][:2]:
            row["loaded"] = [] if row["loaded"] else [self.rows[row["id"]][1]]
        self.sample["observations"][2]["loaded"] = None
        result = score(self.sample)
        self.assertFalse(result["complete"])
        self.assertEqual(result["positive_activation"]["unknown"], 1)
        self.assertEqual(len(result["positive_activation"]["issues"]), 1)
        self.assertEqual(len(result["false_activation"]["issues"]), 1)

    def test_surrounding_whitespace(self):
        for key, (_, target, _) in self.rows.items():
            self.sample["observations"].append(
                {"id": key, "loaded": [f"\t {target} \r\n\u00a0"], "evidence": "fixture"})
        result = score(self.sample)
        self.assertTrue(result["complete"])
        for metric in ("positive_activation", "false_activation"):
            self.assertEqual(result[metric]["rate"], 1)
        for issue in result["false_activation"]["issues"]:
            self.assertEqual(issue["loaded"], [issue["target"]])
        self.assertTrue(self.sample["observations"][0]["loaded"][0].startswith("\t"))

    def test_reject_bad_evidence(self):
        key = next(iter(self.rows))
        row = {"id": key, "loaded": [], "evidence": "fixture"}
        for rows in ([row, row], [dict(row, evidence="")], [dict(row, id="missing")],
                     [dict(row, loaded=["  \t"])], [dict(row, loaded=[None])],
                     [dict(row, loaded="rust-cli")]):
            with self.assertRaises(ValueError):
                score(dict(self.sample, observations=rows))
        with self.assertRaises(ValueError):
            score(dict(self.sample, revision="outdated"))


if __name__ == "__main__":
    unittest.main()
