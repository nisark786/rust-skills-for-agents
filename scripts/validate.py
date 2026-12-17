"""Check the repository's narrow, portable subset of Agent Skills metadata."""
import json
import re
from pathlib import Path

from guidance import POLICY, check_guidance, check_revision, normalized
from install import SOURCE, PROFILES, select

ROOT = SOURCE.parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate():
    names = select("all", [])
    require(set(SOURCE.iterdir()) == {SOURCE / n for n in names}, "Unexpected skill directory")
    catalog = (ROOT / "docs/catalog.md").read_text(encoding="utf-8")
    descriptions = set()
    for name in names:
        d = SOURCE / name
        require(re.fullmatch(r"rust-[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name)
        content = (d / "SKILL.md").read_text(encoding="utf-8")
        front, body = content.split("\n---\n", 1)
        marker, field, desc = front.splitlines()
        require(marker == "---" and field == f"name: {name}", name)
        require(desc.startswith('description: "'), name)
        desc = json.loads(desc.removeprefix("description: "))
        require(20 <= len(desc) <= 250 and " Skip " in desc and desc not in descriptions, name)
        descriptions.add(desc)
        for section in ["Scope", "Procedure", "Guardrails", "Verification"]:
            require(f"## {section}\n" in body, f"{name} missing {section}")
        require(100 <= len(body.split()) <= 450, name)
        require("](references/decision.md)" in body, name)
        example = (d / "references/decision.md").read_text(encoding="utf-8")
        for text in ("## Worked decision", "## Failure test", "](https://"):
            require(text in example, f"{name} missing {text}")
        require(catalog.count(f"../skills/{name}/SKILL.md") == 1, f"Catalog entry for {name}")
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        for link in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
            if link.startswith("https://"):
                continue
            target = (file.parent / link).resolve()
            scope = SOURCE / file.relative_to(SOURCE).parts[0] if file.is_relative_to(SOURCE) else ROOT
            require(target.is_relative_to(scope) and target.exists(), f"{file}: {link}")
    for profile in PROFILES:
        select(profile, [])
    cases = json.loads((ROOT / "evaluations/cases.json").read_text(encoding="utf-8"))
    require(sorted(x["skill"] for x in cases) == names, "Missing or duplicate evaluation case")
    require(sorted("rust-" + k for k in POLICY) == names, "Missing or orphaned guidance rule")
    reviewed = json.loads((ROOT / "evaluations/reviewed.json").read_text(encoding="utf-8"))
    require(not set(reviewed).difference(names), "Orphaned skill fingerprint in evaluations/reviewed.json")
    prompts = [normalized(c[field]) for c in cases for field in ("trigger", "skip")]
    require(len(set(prompts)) == len(prompts), "Duplicate activation prompt")
    for case in cases:
        require(all(case[k].strip() for k in ["trigger", "skip", "check"]), case["skill"])
        folder = SOURCE / case["skill"]
        content = (folder / "SKILL.md").read_text(encoding="utf-8")
        example = (folder / "references/decision.md").read_text(encoding="utf-8")
        check_guidance(case, content, example)
        check_revision(case["skill"], content, example, reviewed)
    print(f"Validated {len(names)} skills, reviewed decision rules, local links, profiles and {len(cases)*2} evaluation prompts")


if __name__ == "__main__":
    validate()
