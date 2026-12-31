"""Finish a scoped task from the repository root. Never select files for the agent."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

REPO = "banking-lab/brain"


def output(*args):
    return subprocess.check_output(args, text=True).strip()


def git(*args):
    return output("git", *args)


def api(path, *args):
    return json.loads(output("gh", "api", f"repos/{REPO}/{path}", *args))


def require(condition, message):
    if not condition:
        sys.exit(message)


def check_hooks():
    for name in ("pre-commit", "pre-push"):
        path = Path(".githooks") / name
        require(path.is_file() and os.access(path, os.X_OK), f"Missing executable hook: {path}")


def install():
    check_hooks()
    current = subprocess.run(["git", "config", "--get", "core.hooksPath"],
                             stdout=subprocess.PIPE, text=True)
    require(current.returncode in (0, 1), "Cannot read Git configuration.")
    if current.returncode == 0:
        require(current.stdout.strip() == ".githooks", "Keep existing hooks and integrate manually.")
        return
    hooks = Path(git("rev-parse", "--git-path", "hooks"))
    require(not any(p.is_file() and not p.name.endswith(".sample") for p in hooks.glob("*")),
            "Existing local hooks found. Integrate manually.")
    git("config", "--local", "core.hooksPath", ".githooks")


def finish(args):
    branch = git("branch", "--show-current")
    require(branch.startswith(("task/", "claude/")), "Use task/<name> or claude/<name>.")
    urls = {f"https://github.com/{REPO}", f"git@github.com:{REPO}"}
    for flags in ([], ["--push"]):
        url = git("remote", "get-url", "--all", *flags, "origin")
        require(url.removesuffix(".git") in urls, "Check origin before sending work.")
    require(git("config", "--get", "core.hooksPath") == ".githooks", "Run --install first.")
    check_hooks()
    if args.message:
        require(git("diff", "--cached", "--name-only"), "Stage only reviewed task changes first.")
        subprocess.run(["git", "commit", "-m", args.message], check=True)
    require(not git("status", "--porcelain"), "Unfinished edits remain. Preserve unrelated work and isolate the task.")
    head = git("rev-parse", "HEAD")
    git("fetch", "origin", "main")
    base = git("rev-parse", "FETCH_HEAD")
    require(head != base and git("merge-base", head, base) == base, "Update from main and review the task again.")
    git("diff", "--check", base, head)
    subprocess.run([sys.executable, "-B", "scripts/shift_left.py", "delivery", base,
                    *([] if args.merge_reviewed else ["--push"])], check=True)
    subprocess.run([sys.executable, "-B", "scripts/validate.py", head], check=True)
    if not args.merge_reviewed:
        subprocess.run(["git", "push", "-u", "origin", f"HEAD:refs/heads/{branch}"], check=True)
    require(git("ls-remote", "origin", f"refs/heads/{branch}").split()[:1] == [head],
            "Remote branch does not match local HEAD.")
    params = ["-X", "GET", "-f", "state=open", "-f", "base=main", "-f", f"head=banking-lab:{branch}"]
    pulls = api("pulls", *params)
    if not pulls and not args.merge_reviewed:
        body = ("Local checks cover vault links, research structure, credential patterns and unit tests. "
                "See the commits for scope. Review the diff before merging. "
                "Merging records work without granting banking policy or builder approval.")
        pulls = [api("pulls", "-f", f"head={branch}", "-f", "base=main", "-f",
                     "title=" + git("log", "-1", "--format=%s"), "-f", "body=" + body)]
        # Later runs after a merge repair what this one could not do.
        subprocess.run([sys.executable, "-B", "scripts/issues.py", "--apply", "--pull", str(pulls[0]["number"])])
    # GitHub can report the previous head briefly after a push.
    for _ in range(5):
        if len(pulls) != 1 or pulls[0]["head"]["sha"] == head:
            break
        time.sleep(3)
        pulls = api("pulls", *params)
    require(len(pulls) == 1 and pulls[0]["head"]["sha"] == head and pulls[0]["base"]["sha"] == base,
            "Check the open PR and its revisions.")
    pr = pulls[0]
    print(head, pr["html_url"])
    if args.merge_reviewed:
        require(args.merge_reviewed == head and not pr["draft"], "Review the current non-draft revision.")
        require((pr["head"].get("repo") or {}).get("full_name") == REPO,
                "Only merge task branches from this repository.")
        # GitHub atomically enforces the reviewed SHA and main's required audit.
        result = api(f"pulls/{pr['number']}/merge", "-X", "PUT", "-f", f"sha={head}",
                     "-f", "merge_method=squash")
        require(result["merged"], "Merge failed.")
        print("Merged", result["sha"])
        # The merge stands even if this fails. The next merge or a run by hand repairs it.
        if subprocess.run([sys.executable, "-B", "scripts/issues.py", "--apply"]).returncode:
            print("WARNING: The issues do not match the queue. Run python3 -B scripts/issues.py --apply again.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--install", action="store_true")
    modes.add_argument("-m", "--message")
    modes.add_argument("--resume", action="store_true")
    modes.add_argument("--merge-reviewed", metavar="FULL_SHA")
    options = parser.parse_args()
    try:
        if options.install:
            install()
        else:
            finish(options)
    except subprocess.CalledProcessError as error:
        if error.output:
            print(error.output, file=sys.stderr)
        sys.exit(error.returncode)
