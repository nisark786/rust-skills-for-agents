"""Install independent Rust skill directories into a project. Python 3.9+."""
import argparse
import shutil
import sys
import tempfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "skills"
DEST = {"codex": ".agents", "antigravity": ".agents", "cursor": ".agents",
        "copilot": ".agents", "claude": ".claude"}
CORE = "core ownership error-handling type-system collections cargo testing debugging code-review"
PROFILES = {
    "core": CORE,
    "backend": CORE + " architecture async tokio backend database auth security observability",
    "systems": CORE + " unsafe ffi concurrency parallelism performance networking",
}


def select(profile, extra):
    available = {p.name for p in SOURCE.glob("rust-*") if (p / "SKILL.md").is_file()}
    if not available:
        raise ValueError("No skills found in source checkout")
    if profile == "all":
        chosen = available.copy()
    else:
        chosen = {"rust-" + n for n in PROFILES.get(profile, "").split()}
    chosen.update(extra)
    unknown = chosen - available
    if unknown:
        raise ValueError("Unknown skills: " + ", ".join(sorted(unknown)))
    return sorted(chosen)


def inventory(folder):
    result = {}
    for f in folder.rglob("*"):
        if f.is_symlink() or not (f.is_dir() or f.is_file()):
            raise ValueError(f"Refusing link or special file: {f}")
        data = None if f.is_dir() else f.read_bytes()
        # Git may check out Markdown with CRLF. Keep all other bytes significant.
        if data is not None and f.suffix == ".md":
            data = data.replace(b"\r\n", b"\n")
        result[f.relative_to(folder)] = data
    return result


def install(project, agents, names, dry_run):
    if not project.is_dir():
        raise ValueError("Choose an existing project directory")
    project = project.resolve()
    roots = sorted({project / DEST[a] / "skills" for a in agents})
    planned = []
    for root in roots:
        for directory in (root.parent, root):
            if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
                raise ValueError(f"Unsafe destination: {directory}")
        for name in names:
            src, dst = SOURCE / name, root / name
            if src.is_symlink() or dst.is_symlink():
                raise ValueError(f"Refusing linked skill: {name}")
            contents = inventory(src)
            if dst.exists():
                if not dst.is_dir() or inventory(dst) != contents:
                    raise ValueError(f"Conflict at {dst}. Review or move it before reinstalling.")
                print("Unchanged", dst)
            else:
                planned.append((src, dst))
    for src, dst in planned:
        if dry_run:
            print("Would install", dst)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dst.parent) as tmp:
            staged = Path(tmp) / src.name
            shutil.copytree(src, staged)
            if dst.exists() or dst.is_symlink():
                raise ValueError(f"Destination appeared during install: {dst}")
            staged.rename(dst)
        print("Installed", dst)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--agent", action="append", choices=sorted(DEST), required=True)
    parser.add_argument("--profile", choices=[*PROFILES, "all"])
    parser.add_argument("--skill", action="append", default=[], help="Exact rust-* folder name")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not args.profile and not args.skill:
        parser.error("Use --profile or one or more --skill names")
    try:
        install(args.project, args.agent, select(args.profile, args.skill), args.dry_run)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
