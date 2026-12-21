# SPDX-FileCopyrightText: 2026 RiftWii contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Prepare RiftWii-HM merges and upstream contributions. Never commit or push."""

import argparse
import subprocess


PAGE = ("README.md", "docs/images/hm")
FORK_ONLY = (*PAGE, "tools/hm_sync.py", "AGENTS.md")


def git(*args):
    return subprocess.check_output(["git", *args])


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "~0").decode().strip()


def merge_upstream(source):
    # A merge driver only runs on conflicting edits. Stop before committing
    # even on a fast-forward so a clean upstream edit cannot replace our page.
    result = subprocess.run(["git", "-c", "user.name=riftwii", "-c", "user.email=riftwii@localhost",
                             "merge", "--no-ff", "--no-commit", "--no-overwrite-ignore", source])
    if not merge_pending():
        raise SystemExit(result.returncode)
    if commit("MERGE_HEAD") != source:
        raise SystemExit("A different merge is in progress.")
    for path in PAGE:
        if git("diff", "--cached", "--name-only", "--no-renames", "HEAD", "--", path):
            git("restore", "--source=HEAD", "--staged", "--worktree", "--", path)
    if git("ls-files", "--unmerged"):
        raise SystemExit("The fork page is preserved. Resolve the remaining conflicts before committing.")
    if result.returncode not in (0, 1):
        raise SystemExit(result.returncode)


def merge_pending():
    result = subprocess.run(["git", "rev-parse", "--quiet", "--verify", "MERGE_HEAD"],
                            stdout=subprocess.DEVNULL)
    return result.returncode == 0


def prepare_pr(source, since):
    base = commit(since) if since else git("merge-base", "HEAD", source).decode().strip()
    git("merge-base", "--is-ancestor", base, source)
    # Apply the selected changes without making the fork's commits ancestors
    # of upstream. Exclude both sides of a rename independently.
    exclusions = [":(exclude,top)" + path for path in FORK_ONLY]
    patch = git("diff", "--binary", "--no-ext-diff", "--no-renames", base, source, "--", ".", *exclusions)
    if not patch:
        print("No upstream changes in this range.")
        return
    subprocess.run(["git", "apply", "--3way", "--index", "-"], input=patch, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("merge", help="Merge upstream while keeping the fork page").add_argument("ref")
    pr = actions.add_parser("pr", help="Stage a feature on a clean upstream branch")
    pr.add_argument("ref", help="Feature branch or last commit")
    pr.add_argument("--since", help="Parent of the first commit to include")
    actions.add_parser("check", help="Check the PR diff against upstream").add_argument("ref")
    args = parser.parse_args()
    if git("rev-parse", "--show-prefix").strip():
        raise SystemExit("Run this from the root of the destination checkout.")
    source = commit(args.ref)
    if args.action == "check":
        changed = git("diff", "--name-only", "--no-renames", source + "...HEAD", "--", *FORK_ONLY)
        if changed:
            raise SystemExit("Fork files in the PR diff:\n" + changed.decode())
        print("The PR diff contains no fork documentation or helpers.")
        return
    if git("status", "--porcelain") or merge_pending():
        raise SystemExit("Use a clean checkout. Your existing changes were left in place.")
    if args.action == "merge":
        merge_upstream(source)
    else:
        prepare_pr(source, args.since)
    print("Review the staged changes with git diff --cached before committing.")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from error
