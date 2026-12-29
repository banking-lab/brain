"""Run vault checks on the staged snapshot, including partially staged changes."""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from datetime import date

SECRET = re.compile(
    rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|(?:AKIA|ASIA)[A-Z0-9]{16}|"
    rb"(?:gh[pousr]_|github_pat_|sk-)[a-zA-Z0-9_-]{24,}|"
    rb"(?i:(?:password|api_key|access_token)\s*[:=]\s*['\"][^'\"\n]{8,}['\"])"
)


def scan_history(head):
    """Include removed credentials in intermediate commits and commit messages."""
    objects = subprocess.check_output(["git", "rev-list", "--objects", "--no-object-names",
                                       head, "^refs/remotes/origin/main"])
    batch = subprocess.check_output(["git", "cat-file", "--batch"], input=objects)
    offset = 0
    while offset < len(batch):
        end = batch.index(b"\n", offset)
        oid, kind, size = batch[offset:end].split()
        offset = end + 2 + int(size)
        if kind != b"tree" and SECRET.search(batch, end + 1, offset):
            sys.exit(f"Possible credential in outgoing Git object {oid.decode()}")


def passed(record=False):
    """Remember a snapshot that passed today, so a commit, push and merge do not repeat the same run.

    The hosted check never reads this file. Dates matter because sources expire."""
    path = Path(subprocess.check_output(["git", "rev-parse", "--git-path", "validated"], text=True).strip())
    tree = subprocess.check_output(["git", "write-tree"], text=True).strip()
    key = f"{tree} {date.today()} {sys.version.split()[0]}\n"
    if record:
        path.write_text(key)
        return True
    return path.is_file() and path.read_text() == key and "CI" not in os.environ


def validate():
    if passed():
        print("The same snapshot passed these checks earlier today. Nothing was run again.")
        return
    before = subprocess.check_output(["git", "write-tree"])
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["git", "checkout-index", "--all", "--prefix", directory + "/"], check=True)
        for path in Path(directory).rglob("*"):
            if path.is_symlink() or path.name.startswith(".env") or path.suffix in {".pem", ".p12", ".key"}:
                sys.exit(f"Review sensitive or linked path: {path.relative_to(directory)}")
            if path.is_file() and SECRET.search(path.read_bytes()):
                sys.exit(f"Possible credential in {path.relative_to(directory)}")
        for args in (["scripts/check_vault.py"], ["scripts/research.py"],
                     ["scripts/shift_left.py", "handoff"],
                     ["-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"]):
            result = subprocess.run([sys.executable, "-B", *args], cwd=directory,
                                    env={k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GITHUB_"))},
                                    stdout=subprocess.PIPE)
            if result.returncode:
                sys.stderr.buffer.write(result.stdout)
                sys.exit(result.returncode)
        # The index can change during a long run, and then this result belongs to other files.
        if subprocess.check_output(["git", "write-tree"]) == before:
            passed(record=True)
        print("Snapshot passed credential patterns, vault, research, handoff and unit checks.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        scan_history(sys.argv[1])
    validate()
