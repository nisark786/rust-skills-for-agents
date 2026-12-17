"""Run local Rust contracts. Only evaluate trusted code in an isolated environment."""
import argparse
from pathlib import Path
import subprocess
import tempfile

FIXTURES = Path(__file__).resolve().parent / "fixtures"
SOLUTIONS = {
    "port": """
pub fn port(raw: Option<&str>) -> Result<u16, InvalidPort> {
    raw.map(str::parse::<u16>).transpose()
        .map(|v| v.unwrap_or(443)).map_err(|_| InvalidPort)
}
""",
    "normalize": """
pub fn normalize(raw: &str) -> Cow<'_, str> {
    let value = raw.trim();
    if value.contains('_') {
        Cow::Owned(value.replace('_', "-"))
    } else {
        Cow::Borrowed(value)
    }
}
""",
    "count": """
pub fn count_unique(items: &[&str]) -> Vec<(String, usize)> {
    let mut positions = std::collections::HashMap::new();
    let mut result: Vec<(String, usize)> = Vec::new();
    for &item in items {
        let index = *positions.entry(item).or_insert_with(|| {
            result.push((item.to_owned(), 0));
            result.len() - 1
        });
        result[index].1 += 1;
    }
    result
}
""",
}


def run(name, source, should_pass=True):
    tests = (FIXTURES / f"{name}_tests.rs").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "case.rs"
        src.write_text(source + "\n" + tests, encoding="utf-8")
        binary = Path(tmp) / "contract.exe"
        subprocess.run(["rustc", "--edition=2021", "--test", str(src), "-o", str(binary)],
                       check=True, timeout=60)
        result = subprocess.run([str(binary)], capture_output=True, text=True, timeout=10)
        if (result.returncode == 0) != should_pass or (
            not should_pass and "1 failed" not in result.stdout
        ):
            raise RuntimeError(name + "\n" + result.stdout + result.stderr)
        print(name, "PASS" if should_pass else "starter rejected as expected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--case", choices=SOLUTIONS)
    parser.add_argument("--candidate", type=Path)
    args = parser.parse_args()
    if args.self_test:
        for name, solution in SOLUTIONS.items():
            original = (FIXTURES / f"{name}.rs").read_text(encoding="utf-8")
            run(name, original, False)
            run(name, original.split("pub fn")[0] + solution)
    elif args.case and args.candidate:
        run(args.case, args.candidate.read_text(encoding="utf-8"))
    else:
        parser.error("Supply --self-test or --case NAME --candidate PATH")


if __name__ == "__main__":
    main()
