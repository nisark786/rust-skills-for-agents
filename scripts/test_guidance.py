import json
import unittest

from guidance import POLICY, check_guidance, normalized
from install import SOURCE


class GuidanceTest(unittest.TestCase):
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
