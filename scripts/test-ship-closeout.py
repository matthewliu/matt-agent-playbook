#!/usr/bin/env python3
"""Exercise worktree closeout against a real disposable Git repository."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "skills/ship-feature/scripts/check_worktree.py"
BRANCH = "feat/example"
TARGET = "refs/remotes/origin/main"


class WorktreeCloseoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.repo = root / "repo"
        self.repo.mkdir()
        self.worktree = root / "feature"
        self.env = {
            **os.environ,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": str(root / "empty.gitconfig"),
        }
        self.git(self.repo, "init", "-q", "--initial-branch=main")
        self.git(self.repo, "config", "user.name", "Test")
        self.git(self.repo, "config", "user.email", "test@localhost")
        (self.repo / ".gitignore").write_text(".env\n.venv/\n", encoding="utf-8")
        self.git(self.repo, "add", ".gitignore")
        self.git(self.repo, "commit", "-qm", "base")
        self.base = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "worktree", "add", "-qb", BRANCH, str(self.worktree))
        (self.worktree / "feature.txt").write_text("feature\n", encoding="utf-8")
        self.git(self.worktree, "add", "feature.txt")
        self.git(self.worktree, "commit", "-qm", "feature")
        self.pr_head = self.git(self.worktree, "rev-parse", "HEAD")
        self.git(self.repo, "merge", "--squash", BRANCH)
        self.git(self.repo, "commit", "-qm", "squash feature")
        self.merge_commit = self.git(self.repo, "rev-parse", "HEAD")
        self.git(self.repo, "update-ref", TARGET, self.merge_commit)

    def git(self, cwd, *args):
        return subprocess.run(
            ("git", *args), cwd=cwd, env=self.env, text=True, capture_output=True, check=True,
        ).stdout.strip()

    def check(self, *flags, cwd=None, path=None, ref=None, head=None, target=TARGET):
        return subprocess.run(
            (
                sys.executable, str(CHECK), str(path or self.worktree), ref or f"refs/heads/{BRANCH}",
                head or self.pr_head, self.pr_head, self.merge_commit, target, *flags,
            ),
            cwd=cwd or self.repo, env=self.env, text=True, capture_output=True,
        )

    def assert_keeps(self, result, reason):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(reason, result.stderr)
        self.assertTrue(self.worktree.is_dir())

    def test_accepts_squash_merged_worktree_without_removing_it(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(result.stdout.strip()), self.worktree)
        self.assertTrue(self.worktree.is_dir())
        self.git(self.repo, "worktree", "remove", "--", str(self.worktree))
        self.assertFalse(self.worktree.exists())

    def test_keeps_open_or_unrelated_target(self):
        self.git(self.repo, "update-ref", TARGET, self.base)
        self.assert_keeps(self.check(), "merge is not in the fetched target")
        self.assert_keeps(self.check(target="refs/heads/main"), "remote-tracking target")

    def test_keeps_worktree_with_new_commit(self):
        self.git(self.worktree, "commit", "--allow-empty", "-qm", "local commit")
        new_head = self.git(self.worktree, "rev-parse", "HEAD")
        self.assert_keeps(self.check(), "ref or head changed")
        self.assert_keeps(self.check(head=new_head), "outside the target")

    def test_keeps_dirty_and_untracked_files(self):
        (self.worktree / "draft.txt").touch()
        self.assert_keeps(self.check("--discard-ignored", "draft.txt"), "modified or untracked")
        (self.worktree / "draft.txt").unlink()
        (self.worktree / "feature.txt").write_text("local edit\n", encoding="utf-8")
        self.assert_keeps(self.check(), "modified or untracked")

    def test_checks_ignored_paths_separately(self):
        cache = self.worktree / ".venv"
        cache.mkdir()
        (cache / "package.py").touch()
        self.assert_keeps(self.check(), "outside the recorded disposable paths")
        result = self.check("--discard-ignored", ".venv/")
        self.assertEqual(result.returncode, 0, result.stderr)
        (self.worktree / ".env").touch()
        self.assert_keeps(
            self.check("--discard-ignored", ".venv/", "--discard-ignored", ".env"),
            "ignored environment file",
        )

    def test_keeps_index_entries_that_can_hide_edits(self):
        for option in ("assume-unchanged", "skip-worktree"):
            with self.subTest(option=option):
                self.git(self.worktree, "update-index", f"--{option}", "feature.txt")
                (self.worktree / "feature.txt").write_text("hidden local edit\n", encoding="utf-8")
                self.assert_keeps(self.check(), "index can hide local edits")
                self.git(self.worktree, "update-index", f"--no-{option}", "feature.txt")
                self.git(self.worktree, "restore", "feature.txt")

    def test_keeps_ignored_directory_with_env_or_nested_git(self):
        cache = self.worktree / ".venv"
        cache.mkdir()
        local = cache / ".env.local"
        local.touch()
        self.assert_keeps(self.check("--discard-ignored", ".venv/"), "contains an environment file")
        local.unlink()
        self.git(cache, "init", "-q")
        self.assert_keeps(self.check("--discard-ignored", ".venv/"), "contains a Git checkout")

    def test_keeps_locked_primary_current_and_foreign_worktrees(self):
        self.git(self.repo, "worktree", "lock", str(self.worktree))
        self.assert_keeps(self.check(), "locked")
        self.git(self.repo, "worktree", "unlock", str(self.worktree))
        self.assert_keeps(self.check(cwd=self.worktree), "outside the candidate")
        self.assert_keeps(self.check(cwd=self.worktree, path=self.repo), "not a registered linked")
        foreign = self.repo.parent / "separate"
        foreign.mkdir()
        self.git(foreign, "init", "-q")
        self.assert_keeps(self.check(path=foreign), "not a registered linked")

    def test_requires_the_recorded_ref_for_detached_worktree(self):
        self.git(self.worktree, "checkout", "-q", "--detach")
        self.assert_keeps(self.check(), "ref or head changed")
        result = self.check(ref="detached")
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
