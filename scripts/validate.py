"""Run vault checks on the staged snapshot, including partially staged changes."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from datetime import date

NAMES = (rb"(?:password|passwd|passphrase|api[_-]?key|(?:access|secret|private)[_-]?key|(?:access|auth|refresh)[_-]?token|"
         rb"client[_-]?secret)\\?[\"']?")
# Everyday words, so they count as a name only in front of a sign and a value with a digit.
WORDS = rb"(?-i:(?<![a-zA-Z])|(?<=[a-z])(?=[STC]))(?:secret|token|credentials?)\\?[\"']?"
# A date, the ID of a rule or a few short words with hyphens is no key.
SHORT = rb"(?![ \t]{0,20}[a-z0-9]{1,8}(?:[-/][a-z0-9]{1,8}){1,9}(?![a-z0-9_.!@#$%^*+/=~-]))"
SECRET = re.compile(
    rb"-----BEGIN [A-Z0-9 ]*PRIVATE KEY(?: BLOCK)?-----|AGE-SECRET-KEY-1[A-Z0-9]{16}|(?:AKIA|ASIA)[A-Z0-9]{16}|"
    # Services that mark their keys. Random letters and digits must follow the mark.
    rb"[sr]k_(?:live|test)_[a-zA-Z0-9]{16}|whsec_[a-zA-Z0-9]{16}|xox[a-z]-[a-zA-Z0-9-]{16}|xapp-[0-9]-[a-zA-Z0-9-]{16}|"
    rb"hooks\.slack\.com/services/T[A-Z0-9]{6}|AIza[a-zA-Z0-9_-]{35}|GOCSPX-[a-zA-Z0-9_-]{16}|ya29\.[a-zA-Z0-9_-]{16}|"
    rb"gl(?:pat|rt|dt)-[a-zA-Z0-9_-]{20}|npm_[a-zA-Z0-9]{36}|pypi-[a-zA-Z0-9_-]{40}|hf_[a-zA-Z0-9]{30}|shp[a-z]{2}_[a-fA-F0-9]{16}|"
    rb"gl(?:ptt|ft|soat|cbt|agent|imt|oas)-[a-zA-Z0-9_-]{20}|do[or]_v1_[a-f0-9]{16}|gls?a_[a-zA-Z0-9_]{32}|glc_[a-zA-Z0-9+/=]{32}|"
    rb"hv[sbr]\.[a-zA-Z0-9_-]{24}|dapi[a-f0-9]{32}|lin_api_[a-zA-Z0-9]{32}|ntn_[a-zA-Z0-9]{40}|PMAK-[a-f0-9]{24}|sntry[su]_[a-zA-Z0-9+/=_-]{32}|"
    rb"dp\.[a-z]{2,5}\.[a-zA-Z0-9]{32}|rubygems_[a-f0-9]{32}|dckr_[po]at_[a-zA-Z0-9_-]{24}|figd_[a-zA-Z0-9_-]{32}|ATATT3[a-zA-Z0-9_=-]{32}|"
    rb"sbp_[a-f0-9]{32}|sq0(?:atp|csp)-[a-zA-Z0-9_-]{20}|HRKU-[a-zA-Z0-9_-]{30}|(?<![a-zA-Z0-9])(?:SK[a-f0-9]{32}|key-[a-f0-9]{32}|[0-9]{8,10}:AA[a-zA-Z0-9_-]{32})|"
    rb"[a-zA-Z0-9]{14}\.atlasv1\.[a-zA-Z0-9_=-]{32}|FlyV1 fm[12]_[a-zA-Z0-9+/=_-]{24}|PuTTY-User-Key-File-[0-9]|discord(?:app)?\.com/api/webhooks/[0-9]{17}|"
    rb"dop_v1_[a-f0-9]{16}|SG\.[a-zA-Z0-9_-]{16,64}\.[a-zA-Z0-9_-]{16}|eyJ[a-zA-Z0-9_-]{8,1000}\.eyJ[a-zA-Z0-9_-]{8}|"
    # After a letter, sk- followed only by small words with hyphens is a name such as "task-force-on-payments".
    # The last letter of an escaped sign or a colour code does not count, because a key may stand behind it.
    rb"(?:gh[pousr]_|github_pat_|(?:(?<![a-zA-Z])|(?<=\\[a-z])|(?<=[%x][0-9a-fA-F]{2})|(?<=[\\%]u[0-9a-fA-F]{4})|(?<=[0-9]m))sk-|"
    rb"sk-(?![a-z]{1,30}(?:-[a-z]{1,30}){1,30}(?![a-zA-Z0-9_-])))[a-zA-Z0-9_-]{24}|"
    # A name and a value in quotes. The quote that ends a JSON name may stand before the colon.
    rb"(?i:(?:" + NAMES + rb"|pwd\\?[\"']?)\s*[:=]\s*\\?['\"][^'\"\n]{8,}['\"])|"
    rb"(?i:" + WORDS + rb"\s{0,20}(?::=|[:=])\s{0,20}\\?['\"]" + SHORT + rb"(?=[^'\"\n\s]{0,200}[0-9])[^'\"\n\s]{8,}['\"])|"
    rb"(?i:\bauthorization\\?[\"']?\s{0,5}[:=]\s{0,5}\\?[\"']?(?:bearer|basic|token)\s(?=[a-z_.+/=~-]{0,100}[0-9])[a-z0-9_.+/=~-]{12})|"
    # Without quotes pwd mostly names a folder, and a digit must be in the value, so that code, sentences and examples such as password=changeme pass.
    rb"(?i:(?:" + NAMES + rb"[ \t]{0,20}[:=]|" + WORDS + rb"[ \t]{0,20}(?::=|[:=])[ \t]{0,20}" + SHORT + rb")[ \t]{0,20}(?=[a-z_.!@#$%^*+/=~-]{0,100}[0-9])[a-z0-9_.!@#$%^*+/=~-]{8}"
    rb"(?:[a-z0-9_.!@#$%^*+/=~-]{90}|[a-z0-9_.!@#$%^*+/=~-]{0,90}(?![a-z0-9_.!@#$%^*+/=~(\[{-])))|"
    rb"(?i:accountkey=[a-z0-9+/=]{16}|"
    rb"[a-z]://[^\s/:@\"'<>{}$]{0,80}:(?=[^\s/@\"'<>{}$0-9]{0,80}[0-9])[^\s/@\"'<>{}$]{4,80}@[a-z0-9])"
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
        # The hosted run knows no name, key or setting of the person who starts it. Without this a test could pass here and fail there.
        environment = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GITHUB_"))}
        environment |= {"HOME": directory, "XDG_CONFIG_HOME": directory}
        for args in (["scripts/check_vault.py"], ["scripts/research.py"],
                     ["scripts/shift_left.py", "handoff"], ["scripts/release.py"],
                     ["-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"]):
            result = subprocess.run([sys.executable, "-B", *args], cwd=directory, env=environment, stdout=subprocess.PIPE)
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
