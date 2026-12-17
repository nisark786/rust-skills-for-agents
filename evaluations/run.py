"""Run trusted Rust fixtures as downstream consumers, in a disposable environment."""
import argparse
from pathlib import Path
import subprocess
import tempfile

from seats import test_query

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
CONTROLS = HERE / "controls"
# Expected failing test for each starter. A compile failure or timeout always fails CI.
CASES = {"port": "port", "normalize": "ownership", "count": "order", "wake": "wake",
         "permits": "permits", "access": "access", "adapters": "adapters", "seats": "sqlite"}


def compile_rust(*args):
    subprocess.run(["rustc", "--edition=2021", *args], check=True, timeout=60)


def run(name, source, should_pass=True):
    with tempfile.TemporaryDirectory() as tmp:
        lib = Path(tmp) / "libcandidate.rlib"
        binary = Path(tmp) / "contract.exe"
        compile_rust("--crate-type=lib", "--crate-name", "candidate", source, "-o", lib)
        tests = FIXTURES / f"{name}_tests.rs"
        extra = [] if name == "seats" else ["--test"]
        compile_rust(*extra, tests, "--extern", f"candidate={lib}", "-o", binary)
        result = subprocess.run([str(binary)], capture_output=True, text=True, timeout=10)
        if name == "seats":
            result.check_returncode()
            try:
                test_query(result.stdout)
            except AssertionError as error:
                if should_pass or str(error) != "wrong tenant scope":
                    raise
            else:
                if not should_pass:
                    raise RuntimeError("Broken starter unexpectedly passed")
        else:
            expected = "ok" if should_pass else "FAILED"
            marker = f"test {CASES[name]}_contract ... {expected}"
            if marker not in result.stdout or (result.returncode == 0) != should_pass:
                raise RuntimeError(name + "\n" + result.stdout + result.stderr)
        print(name, "PASS" if should_pass else "starter rejected as expected", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--candidate", type=Path)
    args = parser.parse_args()
    if args.self_test and not args.candidate:
        for name in ([args.case] if args.case else CASES):
            run(name, FIXTURES / f"{name}.rs", False)
            run(name, CONTROLS / f"{name}.rs")
    elif args.case and args.candidate and not args.self_test:
        run(args.case, args.candidate.resolve())
    else:
        parser.error("Supply --self-test or --case NAME --candidate PATH")


if __name__ == "__main__":
    main()
