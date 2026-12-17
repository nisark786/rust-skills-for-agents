"""Prepare blind trials and score reviewed traces offline. Live capture uses the client login."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CLIENTS = ("codex", "claude", "antigravity", "cursor", "copilot")
CASES = HERE / "cases.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def trials():
    rows = {}
    for case in json.loads(CASES.read_text(encoding="utf-8")):
        for kind in ("trigger", "skip"):
            prompt = case[kind]
            key = digest(prompt.encode())[:12]
            if key in rows:
                raise ValueError("Duplicate prompt or ID collision")
            rows[key] = (prompt, case["skill"], kind)
    return rows


def revision():
    items = [CASES, *sorted((ROOT / "skills").rglob("*.md"))]
    return digest(json.dumps([(p.relative_to(ROOT).as_posix(), p.read_text(encoding="utf-8"))
                              for p in items]).encode())


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def prepare(out, client, seed):
    out.mkdir(parents=True, exist_ok=False)
    project = out / "project"
    subprocess.run(["git", "init", "-q", str(project)], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts/install.py"), "--project", str(project),
                    "--agent", client, "--profile", "all"], check=True, stdout=subprocess.DEVNULL)
    (project / "src").mkdir()
    (project / "src/lib.rs").write_text("// Disposable Rust project for skill selection.\n")
    (project / "Cargo.toml").write_text(
        '[package]\nname = "routing_trial"\nversion = "0.1.0"\nedition = "2021"\n')
    rows = list(trials().items())
    random.Random(seed).shuffle(rows)
    write_json(out / "prompts.json", [{"id": k, "prompt": row[0]} for k, row in rows])
    write_json(out / "observations.json", {
        "client": client, "version": "", "model": "", "seed": seed, "revision": revision(),
        "observations": [{"id": k, "loaded": None, "evidence": ""} for k, _ in rows],
    })
    print(f"Prepared {len(rows)} prompts. Open only {project} in {client}.")


def score(report):
    if report["client"] not in CLIENTS or report["revision"] != revision():
        raise ValueError("Unknown client or changed skill/case set. Prepare a fresh trial.")
    rows = trials()
    seen = set()
    counts = {k: {"hits": 0, "observed": 0, "total": 0, "issues": []} for k in ("trigger", "skip")}
    for _, _, kind in rows.values():
        counts[kind]["total"] += 1
    for item in report["observations"]:
        key, loaded = item["id"], item["loaded"]
        if key in seen or key not in rows:
            raise ValueError(f"Duplicate or unknown ID {key}")
        seen.add(key)
        if loaded is None:
            continue
        if not isinstance(loaded, list) or any(not isinstance(n, str) or not n.strip() for n in loaded):
            raise ValueError(f"Expected a list of observed skill names for {key}")
        loaded = [name.strip() for name in loaded]
        if not all(isinstance(s, str) and s.strip() for s in
                   [item["evidence"], report["version"], report["model"]]):
            raise ValueError(f"Observed trial {key} requires trace evidence, client version and model")
        _, target, kind = rows[key]
        stats = counts[kind]
        stats["observed"] += 1
        stats["hits"] += int(target in loaded)
        if (target in loaded) != (kind == "trigger"):
            stats["issues"].append({"id": key, "target": target, "loaded": loaded})
    summary = {k: report[k] for k in ("client", "version", "model", "revision", "seed")}
    for kind, stats in counts.items():
        n = stats["observed"]
        stats["unknown"] = stats["total"] - n
        stats["rate"] = round(stats["hits"] / n, 4) if n else None
        summary["positive_activation" if kind == "trigger" else "false_activation"] = stats
    summary["complete"] = all(s["unknown"] == 0 for s in counts.values())
    return summary


def capture_codex(folder, key):
    # Preserve raw client events for human review. Text mentions alone are not activation.
    report = json.loads((folder / "observations.json").read_text(encoding="utf-8"))
    if report["client"] != "codex" or report["revision"] != revision() or key not in trials():
        raise ValueError("Select a prompt ID from a current Codex trial")
    prompt = trials()[key][0]
    trace = folder / (key + ".jsonl")
    temporary = trace.with_suffix(".partial")
    if trace.exists():
        raise FileExistsError(f"Trace already exists at {trace}")
    with temporary.open("x", encoding="utf-8") as out:
        subprocess.run(["codex", "exec", "--sandbox", "read-only", "--ephemeral", "--json", prompt],
                       cwd=folder / "project", stdin=subprocess.DEVNULL, stdout=out,
                       timeout=180, check=True)
    temporary.rename(trace)
    print(f"Inspect {trace}. Record only what the client trace establishes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="command", required=True)
    new = cmd.add_parser("prepare")
    new.add_argument("--client", choices=CLIENTS, required=True)
    new.add_argument("--out", type=Path, required=True)
    new.add_argument("--seed", type=int, default=1)
    capture = cmd.add_parser("capture-codex")
    capture.add_argument("folder", type=Path)
    capture.add_argument("id")
    evaluate = cmd.add_parser("score")
    evaluate.add_argument("report", type=Path)
    evaluate.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.out, args.client, args.seed)
    elif args.command == "capture-codex":
        try:
            capture_codex(args.folder.resolve(), args.id)
        except (subprocess.SubprocessError, OSError) as exc:
            parser.exit(1, f"Capture failed. Keep this trial unknown. Review any .partial file before retrying. {exc}\n")
    else:
        result = score(json.loads(args.report.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2))
        if args.require_complete and not result["complete"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
