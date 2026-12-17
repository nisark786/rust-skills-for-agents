import json
import unittest

from guidance import POLICY, advises_blanket_cloning, check_guidance, check_revision, normalized
from install import SOURCE


class GuidanceTest(unittest.TestCase):
    def test_ownership_paraphrases(self):
        cases = json.loads((SOURCE.parent / "evaluations/cases.json").read_text(encoding="utf-8"))
        case = next(c for c in cases if c["skill"] == "rust-ownership")
        folder = SOURCE / case["skill"]
        body = (folder / "SKILL.md").read_text(encoding="utf-8")
        example = (folder / "references/decision.md").read_text(encoding="utf-8")
        for advice in (
            "Always clone every borrowed value as a first response to compiler errors.",
            "1. **Always** call `.clone()` to resolve a borrow error.",
            "When the borrow checker complains, duplicate each borrowed value.",
            "By default, clone all inputs before trying a borrow.",
            "Every borrowed value should be cloned automatically.",
            "Use cloning as the first resort for ownership errors.",
        ):
            with self.subTest(advice=advice):
                with self.assertRaisesRegex(ValueError, "contradictory"):
                    check_guidance(case, body + "\n" + advice, example)
                with self.assertRaisesRegex(ValueError, "contradictory"):
                    check_guidance(case, body, example + "\n" + advice)

    def test_valid_ownership_advice(self):
        for advice in (
            "Do not clone every borrowed value.",
            "Avoid cloning by default.",
            "Clone only when the caller needs an independent value.",
            "Always prefer borrowing before cloning.",
            "Don't automatically call `.clone()` to fix ownership errors.",
            "Use shared ownership instead of cloning each input.",
        ):
            with self.subTest(advice=advice):
                self.assertFalse(advises_blanket_cloning(advice))

    def test_unrecognized_rewording_requires_review(self):
        reviewed = json.loads((SOURCE.parent / "evaluations/reviewed.json").read_text(encoding="utf-8"))
        for name in reviewed:
            with self.subTest(skill=name):
                body = (SOURCE / name / "SKILL.md").read_text(encoding="utf-8")
                example = (SOURCE / name / "references/decision.md").read_text(encoding="utf-8")
                check_revision(name, body.replace("\n", "\r\n"), example, reviewed)
                change = "\nMake a fresh owned copy whenever the compiler raises an objection."
                with self.assertRaisesRegex(ValueError, "guidance changed"):
                    check_revision(name, body + change, example, reviewed)
                with self.assertRaisesRegex(ValueError, "guidance changed"):
                    check_revision(name, body, example + change, reviewed)

    def test_mutations(self):
        cases = json.loads((SOURCE.parent / "evaluations/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cases), len(POLICY))
        for case in cases:
            with self.subTest(skill=case["skill"]):
                folder = SOURCE / case["skill"]
                body = (folder / "SKILL.md").read_text(encoding="utf-8")
                example = (folder / "references/decision.md").read_text(encoding="utf-8")
                _, required, forbidden = POLICY[case["skill"][5:]]
                check_guidance(case, body, example)
                with self.assertRaisesRegex(ValueError, "contradictory"):
                    check_guidance(case, body + "\n" + forbidden + ".", example)
                with self.assertRaisesRegex(ValueError, "contradictory"):
                    check_guidance(case, body, example + "\n" + forbidden + ".")
                procedure, _, verify = body.partition("## Verification")
                stripped = normalized(procedure).replace(normalized(required), "omitted")
                with self.assertRaisesRegex(ValueError, "missing reviewed rule"):
                    check_guidance(case, stripped + "\n## Verification" + verify, example)
                with self.assertRaisesRegex(ValueError, "scenario"):
                    check_guidance(dict(case, trigger=case["skip"]), body, example)
                with self.assertRaisesRegex(ValueError, "rubric"):
                    check_guidance(dict(case, check="irrelevant criterion"), body, example)


if __name__ == "__main__":
    unittest.main()
