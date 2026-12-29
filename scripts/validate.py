"""Run vault checks on the staged snapshot, including partially staged changes."""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

SECRET = re.compile(
    rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|(?:AKIA|ASIA)[A-Z0-9]{16}|"
    rb"(?:gh[pousr]_|github_pat_|sk-)[a-zA-Z0-9_-]{24,}|"
    rb"(?i:(?:password|api_key|access_token)\s*[:=]\s*['\"][^'\"\n]{8,}['\"])"
)


def validate():
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["git", "checkout-index", "--all", "--prefix", directory + "/"], check=True)
        for path in Path(directory).rglob("*"):
            if path.is_symlink() or path.name.startswith(".env") or path.suffix in {".pem", ".p12", ".key"}:
                sys.exit(f"Review sensitive or linked path: {path.relative_to(directory)}")
            if path.is_file() and SECRET.search(path.read_bytes()):
                sys.exit(f"Possible credential in {path.relative_to(directory)}")
        for args in (["scripts/check_vault.py"], ["scripts/research.py"],
                     ["-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"]):
            result = subprocess.run([sys.executable, "-B", *args], cwd=directory,
                                    env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
                                    stdout=subprocess.PIPE)
            if result.returncode:
                sys.stderr.buffer.write(result.stdout)
                sys.exit(result.returncode)
        print("Snapshot passed credential patterns, vault, research and unit checks.")


if __name__ == "__main__":
    validate()
