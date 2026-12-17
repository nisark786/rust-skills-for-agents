"""Test skill discovery with a local Codex app server and temporary project."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading

from install import select


def request(process, method, params, request_id=None):
    message = {"method": method, "params": params}
    if request_id:
        message["id"] = request_id
    process.stdin.write(json.dumps(message) + "\n")
    process.stdin.flush()
    if request_id:
        for line in process.stdout:
            response = json.loads(line)
            if response.get("id") == request_id:
                if "error" in response:
                    raise RuntimeError(response["error"])
                return response["result"]
        raise RuntimeError("Codex stopped before replying")


def check(root, home):
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name("install.py").resolve()),
                    "--project", str(root), "--agent", "codex", "--profile", "all"],
                   check=True, stdout=subprocess.DEVNULL)
    with subprocess.Popen(
        ["codex", "app-server", "--listen", "stdio://"], cwd=root,
        env=dict(os.environ, CODEX_HOME=str(home)), stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, text=True, encoding="utf-8"
    ) as process:
        timer = threading.Timer(30, process.kill)
        timer.start()
        try:
            request(process, "initialize", {"clientInfo": {"name": "check", "version": "1"}}, 1)
            request(process, "initialized", {})
            result = request(process, "skills/list", {"cwds": [str(root)], "forceReload": True}, 2)
            data = result["data"][0]
            found = sorted(s["name"] for s in data["skills"] if s["enabled"]
                           and s.get("path") and Path(s["path"]).resolve().is_relative_to(root))
            if data["errors"] or found != select("all", []):
                raise RuntimeError((data["errors"], found))
            print(f"Codex discovered {len(found)} enabled project skills with no loading errors")
        finally:
            timer.cancel()
            process.terminate()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp).resolve()
        (base / "cfg").mkdir()
        check(base / "project", base / "cfg")
