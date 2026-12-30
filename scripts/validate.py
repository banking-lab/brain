"""Run vault checks on the staged snapshot, including partially staged changes."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from datetime import date

# After a letter, sk- followed only by small words with hyphens is a name such as "task-force-on-payments".
# The letter of an escaped line break or tab does not count, because a key may stand behind it.
SECRET = re.compile(
    rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----|(?:AKIA|ASIA)[A-Z0-9]{16}|"
    rb"(?:gh[pousr]_|github_pat_|(?<![a-zA-Z])sk-|(?<=\\[nrt])sk-|sk-(?![a-z]{1,30}(?:-[a-z]{1,30}){1,30}(?![a-zA-Z0-9_-])))[a-zA-Z0-9_-]{24,}|"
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


def memory():
    """Name this snapshot, day and checker. The hosted run never reads the remembered name.

    A pass is reused by the commit, push and merge of the same files. The day matters because sources expire.
    This file runs from the working tree, so an unstaged edit to it is part of the name."""
    path = Path(subprocess.check_output(["git", "rev-parse", "--git-path", "validated"], text=True).strip())
    tree = subprocess.check_output(["git", "write-tree"], text=True).strip()
    checker = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return path, f"{tree} {date.today()} {sys.version.split()[0]} {checker}\n".encode()


def validate():
    remembered, name = memory()
    if "CI" not in os.environ and remembered.is_file() and remembered.read_bytes() == name:
        print("The same snapshot passed these checks earlier today. Nothing was run again.")
        return
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["git", "checkout-index", "--all", "--prefix", directory + "/"], check=True)
        for path in Path(directory).rglob("*"):
            if path.is_symlink() or path.name.startswith(".env") or path.suffix in {".pem", ".p12", ".key"}:
                sys.exit(f"Review sensitive or linked path: {path.relative_to(directory)}")
            if path.is_file() and SECRET.search(path.read_bytes()):
                sys.exit(f"Possible credential in {path.relative_to(directory)}")
        for args in (["scripts/check_vault.py"], ["scripts/research.py"],
                     ["scripts/shift_left.py", "handoff"], ["scripts/release.py"],
                     ["-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"]):
            result = subprocess.run([sys.executable, "-B", *args], cwd=directory,
                                    env={k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GITHUB_"))},
                                    stdout=subprocess.PIPE)
            if result.returncode:
                sys.stderr.buffer.write(result.stdout)
                sys.exit(result.returncode)
        # Files marked with git add -N were checked but are in no tree. Neither the index nor the day may move meanwhile.
        planned = subprocess.check_output(["git", "diff", "--name-only", "--diff-filter=A"])
        if not planned and memory()[1] == name:
            remembered.write_bytes(name)
        print("Snapshot passed credential patterns, vault, research, handoff and unit checks.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        scan_history(sys.argv[1])
    validate()
