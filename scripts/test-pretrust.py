#!/usr/bin/env python3
"""Verify the checkout pre-trust helper against a fake home folder."""

import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib
import unittest
from unittest import mock


sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/herdr-research/scripts"))

import pretrust_checkout
from pretrust_checkout import main


GIT_ENV = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def git(*args):
    # A fixed identity and no user or system config, so CI and laptops agree.
    result = subprocess.run(
        ["git", "-c", "user.name=Test", "-c", "user.email=test@localhost", "-c", "commit.gpgsign=false", *args],
        capture_output=True, text=True, env={**os.environ, **GIT_ENV}, check=False,
    )
    if result.returncode != 0:
        raise AssertionError(f"git {' '.join(args)} failed: {result.stderr.strip()}")


class PretrustTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / "home"
        (self.home / ".codex").mkdir(parents=True)
        (self.home / ".grok").mkdir()
        (self.home / ".gemini/antigravity-cli").mkdir(parents=True)
        self.codex = self.home / ".codex/config.toml"
        self.codex.write_text('model = "x"\n\n[projects."/elsewhere"]\ntrust_level = "trusted"\n')
        self.codex.chmod(0o600)
        self.grok = self.home / ".grok/trusted_folders.toml"
        self.grok.write_text("")
        self.agy = self.home / ".gemini/antigravity-cli/settings.json"
        self.agy.write_text(json.dumps({"model": "m", "trustedWorkspaces": ["/elsewhere"]}, indent=2) + "\n")
        self.claude = self.home / ".claude.json"
        self.claude.write_text(json.dumps({"numStartups": 3, "name": "é", "projects": {"/elsewhere": {"x": 1}}}, indent=2))
        self.repo = self.root / "repo"
        self.repo.mkdir()
        git("init", "-q", str(self.repo))
        env = mock.patch.dict(os.environ, {}, clear=False)
        env.start()
        self.addCleanup(env.stop)
        for name in ("CODEX_HOME", "CLAUDE_CONFIG_DIR", "GIT_DIR", "GIT_WORK_TREE"):
            os.environ.pop(name, None)

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(list(args), home=self.home)
        return code, out.getvalue(), err.getvalue()

    def files(self):
        return {p: p.read_bytes() for p in (self.codex, self.grok, self.agy, self.claude)}

    def test_adds_every_provider_then_is_idempotent(self):
        code, out, _ = self.run_main(str(self.repo))
        self.assertEqual(code, 0, out)
        self.assertIn(f"checkout: {self.repo}", out)
        self.assertEqual(out.count(": added"), 4)
        key = str(self.repo)
        codex = tomllib.loads(self.codex.read_text())
        self.assertEqual(codex["projects"][key]["trust_level"], "trusted")
        self.assertEqual(codex["model"], "x")
        self.assertEqual(codex["projects"]["/elsewhere"]["trust_level"], "trusted")
        self.assertEqual(self.codex.stat().st_mode & 0o777, 0o600)
        grok = tomllib.loads(self.grok.read_text())["folders"][key]
        self.assertIs(grok["trusted"], True)
        self.assertIsInstance(grok["decided_at"], int)
        self.assertEqual(json.loads(self.agy.read_text())["trustedWorkspaces"], ["/elsewhere", key])
        self.assertTrue(self.agy.read_text().endswith("\n"))
        claude = json.loads(self.claude.read_text())
        self.assertIs(claude["projects"][key]["hasTrustDialogAccepted"], True)
        self.assertEqual(claude["numStartups"], 3)
        self.assertIn("é", self.claude.read_text())
        before = self.files()
        code, out, _ = self.run_main(str(self.repo))
        self.assertEqual(code, 0)
        self.assertEqual(out.count("already trusted"), 4)
        self.assertEqual(before, self.files())

    def test_dry_run_changes_nothing(self):
        before = self.files()
        code, out, _ = self.run_main(str(self.repo), "--dry-run")
        self.assertEqual(code, 0)
        self.assertEqual(out.count("would add"), 4)
        self.assertEqual(before, self.files())

    def test_refuses_protected_paths(self):
        for target in (str(self.home), "/", str(self.home.parent)):
            for extra in ((), ("--snapshot",)):
                code, _, err = self.run_main(target, *extra)
                self.assertEqual(code, 3, target)
                self.assertIn("pretrust: refused:", err)

    def test_paths_git_cannot_confirm_fail_so_the_lead_answers_the_prompt(self):
        sub = self.repo / "sub"
        sub.mkdir()
        plain = self.root / "plain"
        plain.mkdir()
        before = self.files()
        for target, words in ((sub, "not the top folder"), (plain, "use --snapshot"),
                              (self.root / "missing", "not a folder")):
            code, _, err = self.run_main(str(target))
            self.assertEqual(code, 1, target)
            self.assertIn("pretrust: failed:", err)
            self.assertIn(words, err)
        self.assertEqual(before, self.files())

    def test_snapshot_folder_is_trusted_only_with_the_flag(self):
        snapshot = self.root / "run" / "snapshot"
        snapshot.mkdir(parents=True)
        code, out, _ = self.run_main(str(snapshot), "--snapshot")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.count(": added"), 4)
        code, _, err = self.run_main(str(self.repo), "--snapshot")
        self.assertEqual(code, 1)
        self.assertIn("--snapshot is only for", err)

    def test_snapshot_needs_a_plain_not_a_repository_answer(self):
        snapshot = self.root / "snap"
        snapshot.mkdir()
        real_git = pretrust_checkout.git

        def dubious(path, *args):
            if Path(path) == snapshot:
                return 128, "", "fatal: detected dubious ownership in repository"
            return real_git(path, *args)

        with mock.patch.object(pretrust_checkout, "git", dubious):
            code, _, err = self.run_main(str(snapshot), "--snapshot")
        self.assertEqual(code, 1)
        self.assertIn("dubious ownership", err)
        holder = self.root / "holder"
        (holder / "inner").mkdir(parents=True)
        (holder / ".git").write_text("")
        code, _, err = self.run_main(str(holder / "inner"), "--snapshot")
        self.assertEqual(code, 1)
        self.assertIn("outside any git repository", err)

    def test_a_denied_folder_git_cannot_read_fails_closed(self):
        denied = self.root / "denied"
        git("init", "-q", str(denied))
        self.codex.write_text(f'[projects."{denied}"]\ntrust_level = "untrusted"\n')
        before = self.codex.read_bytes()
        real_git = pretrust_checkout.git

        def dubious(path, *args):
            if Path(path) == denied:
                return 128, "", "fatal: detected dubious ownership in repository"
            return real_git(path, *args)

        with mock.patch.object(pretrust_checkout, "git", dubious):
            code, out, _ = self.run_main(str(self.repo), "--providers", "codex")
        self.assertEqual(code, 1, out)
        self.assertIn("codex: failed:", out)
        self.assertEqual(before, self.codex.read_bytes())

    def test_an_error_that_quotes_the_words_in_a_path_is_not_an_answer(self):
        denied = self.root / "denied"
        git("init", "-q", str(denied))
        self.codex.write_text(f'[projects."{denied}"]\ntrust_level = "untrusted"\n')
        before = self.codex.read_bytes()
        real_git = pretrust_checkout.git

        def dubious(path, *args):
            if Path(path) == denied:
                return 128, "", "fatal: detected dubious ownership in repository at '/x/not a git repository/'"
            return real_git(path, *args)

        with mock.patch.object(pretrust_checkout, "git", dubious):
            code, out, _ = self.run_main(str(self.repo), "--providers", "codex")
        self.assertEqual(code, 1, out)
        self.assertEqual(before, self.codex.read_bytes())

    def test_old_git_broken_link_message_fails_closed(self):
        denied = self.root / "denied"
        denied.mkdir()
        self.codex.write_text(f'[projects."{denied}"]\ntrust_level = "untrusted"\n')
        before = self.codex.read_bytes()
        real_git = pretrust_checkout.git

        def old_git(path, *args):
            if Path(path) == denied:
                return 128, "", f"fatal: not a git repository: {denied}/.git"
            return real_git(path, *args)

        with mock.patch.object(pretrust_checkout, "git", old_git):
            code, out, _ = self.run_main(str(self.repo), "--providers", "codex")
        self.assertEqual(code, 1, out)
        self.assertEqual(before, self.codex.read_bytes())

    def test_a_denied_path_with_a_newline_fails_closed(self):
        self.grok.write_text('[folders."/gone/wt\\nname"]\ntrusted = false\n')
        before = self.grok.read_bytes()
        code, out, _ = self.run_main(str(self.repo), "--providers", "grok")
        self.assertEqual(code, 1, out)
        self.assertIn("control character", out)
        self.assertEqual(before, self.grok.read_bytes())

    def test_codex_managed_denial_is_kept(self):
        managed = self.root / "managed_config.toml"
        managed.write_text(f'[projects."{self.repo}"]\ntrust_level = "untrusted"\n')
        before = self.codex.read_bytes()
        with mock.patch.object(pretrust_checkout, "CODEX_MANAGED_CONFIG", managed):
            code, out, _ = self.run_main(str(self.repo), "--providers", "codex")
        self.assertEqual(code, 3, out)
        self.assertEqual(before, self.codex.read_bytes())

    def test_a_deleted_denied_worktree_is_still_refused(self):
        git("-C", str(self.repo), "commit", "-q", "--allow-empty", "-m", "base")
        worktree = self.root / "old-worktree"
        git("-C", str(self.repo), "worktree", "add", "-q", str(worktree))
        self.grok.write_text(f'[folders."{worktree}"]\ntrusted = false\n')
        shutil.rmtree(worktree)
        code, out, _ = self.run_main(str(self.repo), "--providers", "grok")
        self.assertEqual(code, 3, out)
        self.assertIn("another checkout of this repository", out)

    def test_refuses_quote_and_control_characters(self):
        for name in ('re"po', "re\x01po"):
            code, _, err = self.run_main(str(self.root / name))
            self.assertEqual(code, 1, name)
            self.assertIn("quote, backslash, or control character", err)

    def test_git_dir_in_the_environment_does_not_pass_a_plain_folder(self):
        plain = self.root / "plain"
        plain.mkdir()
        os.environ["GIT_DIR"] = str(self.repo / ".git")
        os.environ["GIT_WORK_TREE"] = str(plain)
        code, _, err = self.run_main(str(plain))
        self.assertEqual(code, 1)
        self.assertIn("not in a git work tree", err)

    def test_keeps_an_untrusted_decision(self):
        key = str(self.repo)
        self.codex.write_text(f'[projects."{key}"]\ntrust_level = "untrusted"\n')
        self.grok.write_text(f'[folders."{key}"]\ntrusted = false\n')
        before = self.files()
        code, out, _ = self.run_main(key, "--providers", "codex,grok")
        self.assertEqual(code, 3)
        self.assertEqual(out.count("refused:"), 2)
        self.assertEqual(before, self.files())

    def test_keeps_an_untrusted_decision_under_another_spelling(self):
        alias = self.root / "alias"
        alias.symlink_to(self.repo)
        self.codex.write_text(f'[projects."{alias}/"]\ntrust_level = "untrusted"\n')
        before = self.codex.read_bytes()
        code, out, _ = self.run_main(str(self.repo), "--providers", "codex")
        self.assertEqual(code, 3)
        self.assertIn("refused:", out)
        self.assertEqual(before, self.codex.read_bytes())

    def test_linked_worktree_keeps_the_main_checkout_denial(self):
        git("-C", str(self.repo), "commit", "-q", "--allow-empty", "-m", "base")
        worktree = self.root / "worktree"
        git("-C", str(self.repo), "worktree", "add", "-q", str(worktree))
        self.codex.write_text(f'[projects."{self.repo}"]\ntrust_level = "untrusted"\n')
        code, out, _ = self.run_main(str(worktree), "--providers", "codex,claude")
        self.assertEqual(code, 3)
        self.assertIn("codex: refused:", out)
        self.assertIn("another checkout of this repository", out)
        self.assertIn("claude: added", out)

    def test_separate_git_dir_worktree_keeps_the_main_checkout_denial(self):
        main_repo = self.root / "main-repo"
        git("init", "-q", "--separate-git-dir", str(self.root / "gitdata"), str(main_repo))
        git("-C", str(main_repo), "commit", "-q", "--allow-empty", "-m", "base")
        worktree = self.root / "wt2"
        git("-C", str(main_repo), "worktree", "add", "-q", str(worktree))
        self.grok.write_text(f'[folders."{main_repo}"]\ntrusted = false\n')
        before = self.files()
        code, out, _ = self.run_main(str(worktree), "--providers", "grok")
        self.assertEqual(code, 3, out)
        self.assertIn("another checkout of this repository", out)
        self.assertEqual(before, self.files())

    def test_git_link_to_a_denied_repository_is_refused(self):
        denied = self.root / "denied"
        git("init", "-q", str(denied))
        linked = self.root / "linked"
        linked.mkdir()
        (linked / ".git").symlink_to(denied / ".git")
        self.codex.write_text(f'[projects."{denied}"]\ntrust_level = "untrusted"\n')
        code, out, _ = self.run_main(str(linked), "--providers", "codex")
        self.assertEqual(code, 3, out)
        self.assertIn("another checkout of this repository", out)

    def test_codex_profile_and_system_denials_are_kept(self):
        key = str(self.repo)
        self.codex.write_text(f'[profiles.work.projects."{key}"]\ntrust_level = "untrusted"\n')
        code, out, _ = self.run_main(key, "--providers", "codex")
        self.assertEqual(code, 3, out)
        system = self.root / "etc-codex.toml"
        system.write_text(f'[projects."{key}"]\ntrust_level = "untrusted"\n')
        self.codex.write_text("")
        with mock.patch.object(pretrust_checkout, "CODEX_SYSTEM_CONFIG", system):
            code, out, _ = self.run_main(key, "--providers", "codex")
        self.assertEqual(code, 3, out)
        self.assertEqual(self.codex.read_text(), "")

    def test_codex_profile_file_denial_is_kept(self):
        git("-C", str(self.repo), "commit", "-q", "--allow-empty", "-m", "base")
        worktree = self.root / "worktree"
        git("-C", str(self.repo), "worktree", "add", "-q", str(worktree))
        (self.codex.parent / "work.config.toml").write_text(
            f'[projects."{self.repo}"]\ntrust_level = "untrusted"\n')
        before = self.codex.read_bytes()
        code, out, _ = self.run_main(str(worktree), "--providers", "codex")
        self.assertEqual(code, 3, out)
        self.assertEqual(before, self.codex.read_bytes())

    def test_own_trusted_entry_wins_over_a_sibling_denial(self):
        git("-C", str(self.repo), "commit", "-q", "--allow-empty", "-m", "base")
        trusted, denied = self.root / "wt-trusted", self.root / "wt-denied"
        for worktree in (trusted, denied):
            git("-C", str(self.repo), "worktree", "add", "-q", str(worktree))
        self.grok.write_text(f'[folders."{trusted}"]\ntrusted = true\n\n[folders."{denied}"]\ntrusted = false\n')
        before = self.grok.read_bytes()
        code, out, _ = self.run_main(str(trusted), "--providers", "grok")
        self.assertEqual(code, 0, out)
        self.assertIn("grok: already trusted", out)
        code, out, _ = self.run_main(str(denied), "--providers", "grok")
        self.assertEqual(code, 3, out)
        self.assertEqual(before, self.grok.read_bytes())

    def test_a_number_that_cannot_round_trip_fails_without_a_write(self):
        self.agy.write_text('{"limit": 1e400, "trustedWorkspaces": []}\n')
        before = self.agy.read_bytes()
        code, out, _ = self.run_main(str(self.repo), "--providers", "agy")
        self.assertEqual(code, 1, out)
        self.assertIn("agy: failed:", out)
        self.assertEqual(before, self.agy.read_bytes())

    def test_unknown_repository_fails_closed(self):
        before = self.files()
        real_git = pretrust_checkout.git

        def no_common_dir(path, *args):
            return (128, "", "boom") if "--git-common-dir" in args else real_git(path, *args)

        with mock.patch.object(pretrust_checkout, "git", no_common_dir):
            code, _, err = self.run_main(str(self.repo))
        self.assertEqual(code, 1)
        self.assertIn("pretrust: failed:", err)
        self.assertEqual(before, self.files())

    def test_linked_worktree_is_trusted_when_the_main_checkout_is_not_denied(self):
        git("-C", str(self.repo), "commit", "-q", "--allow-empty", "-m", "base")
        worktree = self.root / "worktree"
        git("-C", str(self.repo), "worktree", "add", "-q", str(worktree))
        code, out, _ = self.run_main(str(worktree))
        self.assertEqual(code, 0, out)
        self.assertEqual(out.count(": added"), 4)

    def test_claude_false_means_never_accepted_and_becomes_true(self):
        key = str(self.repo)
        self.claude.write_text(json.dumps({"projects": {key: {"hasTrustDialogAccepted": False, "lastCost": 1}}}))
        code, out, _ = self.run_main(key, "--providers", "claude")
        self.assertEqual(code, 0)
        project = json.loads(self.claude.read_text())["projects"][key]
        self.assertEqual(project, {"hasTrustDialogAccepted": True, "lastCost": 1})

    def test_symlinked_settings_file_keeps_the_link(self):
        dotfiles = self.root / "dotfiles"
        dotfiles.mkdir()
        real = dotfiles / "config.toml"
        real.write_text(self.codex.read_text())
        self.codex.unlink()
        self.codex.symlink_to(real)
        code, out, _ = self.run_main(str(self.repo), "--providers", "codex")
        self.assertEqual(code, 0, out)
        self.assertTrue(self.codex.is_symlink())
        self.assertIn(str(self.repo), real.read_text())

    def test_dangling_settings_symlink_fails_without_a_write(self):
        self.codex.unlink()
        self.codex.symlink_to(self.root / "gone.toml")
        code, out, _ = self.run_main(str(self.repo), "--providers", "codex,grok")
        self.assertEqual(code, 1)
        self.assertIn("codex: failed:", out)
        self.assertIn("grok: added", out)
        self.assertTrue(self.codex.is_symlink())
        self.assertFalse((self.root / "gone.toml").exists())

    def test_wrong_shapes_fail_one_provider_and_the_rest_continue(self):
        cases = [
            (self.claude, json.dumps({"projects": None}), "claude"),
            (self.claude, json.dumps({"projects": {str(self.repo): "x"}}), "claude"),
            (self.claude, json.dumps([1]), "claude"),
            (self.agy, json.dumps({"trustedWorkspaces": "x"}), "agy"),
            (self.codex, 'projects = "x"\n', "codex"),
            (self.codex, f'projects."{self.repo}" = "x"\n', "codex"),
            (self.claude, '{"a": 1, "a": 2}', "claude"),
            (self.claude, "{not json", "claude"),
        ]
        for target, text, name in cases:
            with self.subTest(name=name, text=text):
                target.write_text(text)
                self.grok.write_text("")
                code, out, _ = self.run_main(str(self.repo), "--providers", f"{name},grok")
                self.assertEqual(code, 1, out)
                self.assertIn(f"{name}: failed:", out)
                self.assertIn("grok: added", out)
                self.assertEqual(target.read_text(), text)

    def test_unsupported_toml_layouts_fail_without_a_write(self):
        key = str(self.repo)
        for text in ('projects = { "/elsewhere" = { trust_level = "trusted" } }\n',
                     f'[projects."{key}"]\nmodel = "y"\n'):
            with self.subTest(text=text):
                self.codex.write_text(text)
                for extra in ((), ("--dry-run",)):
                    code, out, _ = self.run_main(key, "--providers", "codex", *extra)
                    self.assertEqual(code, 1, out)
                    self.assertIn("codex: failed:", out)
                self.assertEqual(self.codex.read_text(), text)

    def test_a_concurrent_write_is_kept(self):
        real_read = Path.read_bytes
        calls = {"n": 0}

        def racing_read(path):
            data = real_read(path)
            if path == self.claude and calls["n"] == 0:
                calls["n"] += 1
                other = json.loads(data)
                other["writtenByAnotherProgram"] = True
                self.claude.write_text(json.dumps(other, indent=2))
            return data

        with mock.patch.object(Path, "read_bytes", racing_read):
            code, out, _ = self.run_main(str(self.repo), "--providers", "claude")
        self.assertEqual(code, 0, out)
        final = json.loads(self.claude.read_text())
        self.assertIs(final["writtenByAnotherProgram"], True)
        self.assertIs(final["projects"][str(self.repo)]["hasTrustDialogAccepted"], True)

    def test_a_file_that_keeps_changing_fails(self):
        real_read = Path.read_bytes

        def always_racing(path):
            data = real_read(path)
            if path == self.claude:
                self.claude.write_text(data.decode() + " ")
            return data

        with mock.patch.object(Path, "read_bytes", always_racing):
            code, out, _ = self.run_main(str(self.repo), "--providers", "claude")
        self.assertEqual(code, 1)
        self.assertIn("kept changing", out)

    def test_config_home_overrides(self):
        other = self.root / "codex-home"
        other.mkdir()
        os.environ["CODEX_HOME"] = str(other)
        os.environ["CLAUDE_CONFIG_DIR"] = str(self.root / "claude-home")
        before = self.files()
        code, out, _ = self.run_main(str(self.repo), "--providers", "codex,claude")
        self.assertEqual(code, 0, out)
        self.assertIn("claude: skipped: CLAUDE_CONFIG_DIR is set", out)
        self.assertIn(str(self.repo), (other / "config.toml").read_text())
        self.assertEqual((other / "config.toml").stat().st_mode & 0o777, 0o600)
        self.assertEqual(before, self.files())

    def test_skips_a_missing_cli(self):
        self.agy.unlink()
        self.claude.unlink()
        code, out, _ = self.run_main(str(self.repo), "--providers", "agy,claude")
        self.assertEqual(code, 0)
        self.assertEqual(out.count("skipped:"), 2)

    def test_rejects_unknown_or_empty_providers(self):
        for value in ("claude,other", "", ","):
            code, _, err = self.run_main(str(self.repo), "--providers", value)
            self.assertEqual(code, 2, value)
            self.assertIn("name at least one", err)

    def test_a_write_just_before_the_replace_is_kept(self):
        real_copy = pretrust_checkout.temp_copy
        calls = {"n": 0}

        def copy_then_race(folder, name, content, mode):
            tmp = real_copy(folder, name, content, mode)
            if calls["n"] == 0:
                calls["n"] += 1
                other = json.loads(self.claude.read_text())
                other["writtenByAnotherProgram"] = True
                # Another program publishes a new file, as an atomic writer does.
                staged = self.root / "staged.json"
                staged.write_text(json.dumps(other, indent=2))
                os.replace(staged, self.claude)
            return tmp

        with mock.patch.object(pretrust_checkout, "temp_copy", copy_then_race):
            code, out, _ = self.run_main(str(self.repo), "--providers", "claude")
        self.assertEqual(code, 0, out)
        final = json.loads(self.claude.read_text())
        self.assertIs(final["writtenByAnotherProgram"], True)
        self.assertIs(final["projects"][str(self.repo)]["hasTrustDialogAccepted"], True)
        self.assertEqual([p.name for p in self.home.iterdir() if p.name.endswith(".tmp")], [])

    def test_skip_and_dry_run_do_not_wait_for_a_held_lock(self):
        self.agy.unlink()

        def held(target):
            raise AssertionError(f"locked {target}")

        others = (self.codex, self.grok, self.claude)
        before = [p.read_bytes() for p in others]
        with mock.patch.object(pretrust_checkout, "locked", held):
            code, out, _ = self.run_main(str(self.repo), "--providers", "agy")
            self.assertEqual(code, 0, out)
            self.assertIn("agy: skipped", out)
            code, out, _ = self.run_main(str(self.repo), "--dry-run")
            self.assertEqual(code, 0, out)
        self.assertEqual(before, [p.read_bytes() for p in others])
        self.assertFalse(self.agy.exists())

    def test_parallel_runs_keep_every_entry(self):
        self.codex.unlink()
        self.grok.unlink()
        repos = []
        for index in range(6):
            repo = self.root / f"parallel-{index}"
            git("init", "-q", str(repo))
            repos.append(str(repo))
        script = Path(pretrust_checkout.__file__)
        runs = []
        for index, repo in enumerate(repos):
            # Each run gets its own TMPDIR: the lock must not depend on it.
            tmp = self.root / f"tmp-{index}"
            tmp.mkdir()
            env = {**os.environ, "HOME": str(self.home), "TMPDIR": str(tmp)}
            runs.append(subprocess.Popen([sys.executable, str(script), repo], env=env,
                                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
        for run in runs:
            out, err = run.communicate(timeout=60)
            self.assertEqual(run.returncode, 0, out + err)
        codex = tomllib.loads(self.codex.read_text())["projects"]
        grok = tomllib.loads(self.grok.read_text())["folders"]
        agy = json.loads(self.agy.read_text())["trustedWorkspaces"]
        claude = json.loads(self.claude.read_text())["projects"]
        for repo in repos:
            self.assertEqual(codex[repo]["trust_level"], "trusted")
            self.assertIs(grok[repo]["trusted"], True)
            self.assertIn(repo, agy)
            self.assertIs(claude[repo]["hasTrustDialogAccepted"], True)
        self.assertEqual(self.codex.stat().st_mode & 0o777, 0o600)

    def test_command_line_entry_point(self):
        script = Path(pretrust_checkout.__file__)
        result = subprocess.run(
            [sys.executable, str(script), str(self.repo), "--dry-run", "--providers", "grok"],
            capture_output=True, text=True, env={**os.environ, "HOME": str(self.home)}, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("grok: would add", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
