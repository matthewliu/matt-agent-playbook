#!/usr/bin/env python3
"""Check the Git state of one run-owned worktree before removal."""

import argparse
import os
from pathlib import Path
import subprocess


def git(path, *arguments):
    return subprocess.run(
        ("git", "-C", os.fspath(path), *arguments),
        check=True,
        capture_output=True,
    ).stdout


def ancestor(path, before, after):
    result = subprocess.run(
        ("git", "-C", os.fspath(path), "merge-base", "--is-ancestor", before, after),
        capture_output=True,
    )
    if result.returncode not in (0, 1):
        raise ValueError("Git could not compare the recorded commits")
    return result.returncode == 0


def is_environment_file(name):
    return name == ".env" or name.startswith(".env.")


def raise_walk_error(error):
    raise error


def check_ignored_path(candidate, path, allowed):
    parts = Path(path).parts
    if any(is_environment_file(part) for part in parts):
        raise ValueError("worktree contains an ignored environment file")
    if path not in allowed:
        raise ValueError("worktree has ignored files outside the recorded disposable paths")

    ignored_path = candidate / path
    if ignored_path.is_symlink() or not ignored_path.is_dir():
        return
    for _, directories, files in os.walk(ignored_path, onerror=raise_walk_error):
        if any(is_environment_file(name) for name in directories + files):
            raise ValueError("an ignored directory contains an environment file")
        if ".git" in directories or ".git" in files:
            raise ValueError("an ignored directory contains a Git checkout")


def check(args):
    retained = Path.cwd().resolve()
    candidate = args.worktree.resolve(strict=True)
    if retained == candidate or candidate in retained.parents:
        raise ValueError("run the check from a retained checkout outside the candidate")

    records = os.fsdecode(git(retained, "worktree", "list", "--porcelain", "-z"))
    worktrees = [
        dict(field.partition(" ")[::2] for field in entry.split("\0"))
        for entry in records.rstrip("\0").split("\0\0")
    ]
    matches = [entry for entry in worktrees if Path(entry["worktree"]).resolve() == candidate]
    if len(matches) != 1 or matches[0] is worktrees[0]:
        raise ValueError("candidate is not a registered linked worktree in this repository")

    entry = matches[0]
    if "locked" in entry or "prunable" in entry:
        raise ValueError("candidate is locked or its worktree record is stale")
    actual_ref = entry.get("branch", "detached")
    if actual_ref != args.expected_ref or entry["HEAD"] != args.expected_head:
        raise ValueError("worktree ref or head changed")
    if not args.target_ref.startswith("refs/remotes/"):
        raise ValueError("use a fetched remote-tracking target ref")
    target = git(retained, "show-ref", "--verify", "--hash", args.target_ref).decode().strip()

    for oid in (args.merged_head, args.merge_commit):
        resolved = git(retained, "rev-parse", "--verify", "--end-of-options", f"{oid}^{{commit}}")
        if resolved.decode().strip() != oid:
            raise ValueError("use full commit IDs from the verified PR merge")
    if not ancestor(retained, args.merge_commit, target):
        raise ValueError("the recorded merge is not in the fetched target")
    if not (
        ancestor(retained, args.expected_head, target)
        or ancestor(retained, args.expected_head, args.merged_head)
    ):
        raise ValueError("worktree has commits outside the target and the merged PR head")

    indexed = git(candidate, "ls-files", "-v", "-z").split(b"\0")
    if any(row[:1].islower() or row.startswith(b"S ") for row in indexed):
        raise ValueError("worktree index can hide local edits")

    entries = os.fsdecode(
        git(
            candidate, "-c", "core.fsmonitor=false", "status", "--porcelain=v1", "-z",
            "--ignored=matching", "--untracked-files=all", "--ignore-submodules=none",
        )
    )
    allowed = set(args.discard_ignored)
    for line in filter(None, entries.split("\0")):
        if not line.startswith("!! "):
            raise ValueError("worktree has modified or untracked files")
        check_ignored_path(candidate, line[3:], allowed)
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worktree", type=Path)
    parser.add_argument("expected_ref")
    parser.add_argument("expected_head")
    parser.add_argument("merged_head")
    parser.add_argument("merge_commit")
    parser.add_argument("target_ref")
    parser.add_argument("--discard-ignored", action="append", default=[])
    try:
        print(check(parser.parse_args()))
    except ValueError as error:
        parser.exit(1, f"Keep worktree: {error}.\n")
    except (OSError, KeyError, subprocess.SubprocessError):
        parser.exit(1, "Keep worktree: Git state or the recorded path could not be verified.\n")


if __name__ == "__main__":
    main()
