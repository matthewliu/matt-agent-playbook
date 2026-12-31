#!/usr/bin/env python3
"""Mark one checkout as trusted for the worker CLIs before a Herdr launch.

Each CLI asks "trust this folder?" the first time it opens a new folder. A
worker that waits on that prompt blocks the panel until a person answers.
This script writes the same entry that a "yes" would write, for one exact
git checkout only, so the workers start without the prompt.

Usage:
    pretrust_checkout.py <checkout> [--providers claude,codex,grok,agy] [--dry-run] [--snapshot]

Requires Python 3.11 or later, git 2.31 or later, and a Unix host.

Run it on the worker host, as the user that runs the worker CLIs, before any
worker starts. Start the workers in the path that the first output line
prints. Each provider then prints one result:

    added | already trusted     the worker can start without a prompt
    would add                   dry run only: nothing was written
    skipped: <reason>           no entry; answer the prompt as before
    failed: <reason>            no entry; answer the prompt as before
    refused: <reason>           do not accept trust for this provider

Exit codes: 0 when no provider failed or refused, 1 when one failed or the
path could not be confirmed, 2 for bad arguments, 3 when the path is
protected or one provider was refused.

The checkout must be the top folder of a git work tree. Use --snapshot only
for a source snapshot folder that the lead built outside any git work tree.

Muse needs no entry: its --yolo and --trust-workspace flags trust the folder.
Claude and Antigravity store no "untrusted" answer. Declining Claude's prompt
writes nothing, and a project entry with hasTrustDialogAccepted false only
means that the prompt was never accepted. The script refuses a home folder, a
parent of it, and the filesystem root. It refuses a provider when Codex or
Grok marks this folder, under any spelling, or another checkout of the same
repository untrusted. A trusted entry for this exact checkout wins over a
denial of another checkout. For Codex it also reads profile tables,
<profile>.config.toml files, /etc/codex/config.toml, and
/etc/codex/managed_config.toml. It does not read Codex settings that a device
management profile supplies.
"""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import tomllib

PROVIDERS = ("claude", "codex", "grok", "agy")
WRITE_ATTEMPTS = 3
LOCK_WAIT_S = 10
CODEX_SYSTEM_CONFIG = Path("/etc/codex/config.toml")
CODEX_MANAGED_CONFIG = Path("/etc/codex/managed_config.toml")


class TrustError(Exception):
    """A technical failure: answer the prompt as before."""


class Refused(TrustError):
    """A decision or a path rule forbids trust: do not accept the prompt."""


def bad_characters(text: str) -> bool:
    return any(ch in '"\\' or ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text)


# Git prints this only after it searched every parent folder and found no
# repository. Older git prints "fatal: not a git repository: <path>" for a
# broken .git link; that form does not match, so it fails closed.
NOT_A_REPOSITORY = "fatal: not a git repository (or any "


def not_a_repository(error: str) -> bool:
    # Match only the start of git's message: an error text can quote a path
    # that contains the same words.
    return error.startswith(NOT_A_REPOSITORY)


def git(path: Path, *args: str) -> tuple[int, str, str]:
    # Drop GIT_DIR and the like so that git finds the repository from the path.
    # LC_ALL=C keeps git's messages in English for the checks below.
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env["LC_ALL"] = "C"
    try:
        result = subprocess.run(
            ["git", "-C", str(path), *args], capture_output=True, text=True, env=env, check=False,
        )
    except OSError as error:
        raise TrustError(f"cannot run git: {error}") from error
    return result.returncode, result.stdout.rstrip("\n"), result.stderr.strip()


def git_common_dir(path: Path) -> Path | None:
    """Return the git folder that all checkouts of path's repository share.

    Return None only when git says that path is not in a repository. Any other
    git error raises, so that no entry is written on an unknown answer.
    """
    code, out, error = git(path, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if code == 0 and out:
        return Path(out).resolve()
    if code != 0 and not_a_repository(error):
        return None
    raise TrustError(f"{path}: git could not report its repository ({error}); not changing trust")


def repository_checkouts(path: Path) -> set[str]:
    """Return every checkout that git records for path's repository, missing ones too."""
    code, out, error = git(path, "worktree", "list", "--porcelain")
    if code != 0:
        raise TrustError(f"{path}: git could not list the repository's checkouts ({error})")
    # Split on "\n" only: str.splitlines also splits on Unicode line breaks,
    # which a folder name can contain.
    return {line.removeprefix("worktree ") for line in out.split("\n") if line.startswith("worktree ")}


def resolve_checkout(raw: str, home: Path, snapshot: bool):
    """Return the checkout and its repository, or None for a snapshot folder.

    The repository is a pair: the shared git folder, and the paths of every
    checkout that git records for it. A protected path is refused. A path that
    git cannot confirm fails, so that the lead answers the prompt as before.
    """
    if bad_characters(raw):
        raise TrustError(f"{raw!r}: path has a quote, backslash, or control character")
    path = Path(raw).expanduser().resolve()
    if bad_characters(str(path)):
        raise TrustError(f"{path}: resolved path has a quote, backslash, or control character")
    if not path.is_dir():
        raise TrustError(f"{path}: not a folder")
    home = home.resolve()
    for protected in (home, *home.parents):
        if protected.exists() and os.path.samefile(protected, path):
            raise Refused(f"{path}: refusing a home folder, a parent of it, or the filesystem root")
    code, top, error = git(path, "rev-parse", "--show-toplevel")
    if snapshot:
        inside_git = any(os.path.lexists(folder / ".git") or folder.name == ".git"
                         for folder in (path, *path.parents))
        if code == 0 or not not_a_repository(error) or inside_git:
            raise TrustError(f"{path}: --snapshot is only for a folder outside any git repository"
                             + (f" ({error})" if error else ""))
        return path, None
    if code != 0:
        raise TrustError(f"{path}: not in a git work tree ({error}); "
                         "for a source snapshot that the lead built, use --snapshot")
    if not os.path.samefile(top, path):
        raise TrustError(f"{path}: not the top folder of its git work tree {top}")
    if top != str(path):
        raise TrustError(f"{path}: git spells this folder {top}; run again with that path")
    common = git_common_dir(path)
    if common is None:
        raise TrustError(f"{path}: git did not report the repository's git folder")
    return path, (common, repository_checkouts(path))


def same_repository(name: str, repository) -> bool:
    """Is the folder name a checkout of the repository? Raise when git cannot tell."""
    common, checkouts = repository
    if name.rstrip("/") in checkouts or str(Path(name).resolve()) in checkouts:
        return True
    folder = Path(name)
    if not folder.is_dir():
        return False
    other = git_common_dir(folder)
    return other is not None and os.path.samefile(other, common)


def same_folder(key: str, folder: Path) -> bool:
    try:
        return os.path.samefile(key, folder)
    except (OSError, ValueError):
        return key.rstrip("/") == str(folder)


def settings_file(target: Path) -> Path:
    """Follow a symlinked settings file, so that the link stays in place."""
    if target.is_symlink():
        real = Path(os.path.realpath(target))
        if not real.is_file():
            raise TrustError(f"{target}: symlink to a missing file; not changing it")
        return real
    return target


@contextlib.contextmanager
def locked(settings: Path):
    """Serialize runs of this script on one settings file.

    The lock is on the folder that holds the real settings file. The atomic
    replace of the file does not change the folder, and every run finds the
    same folder whatever its environment. A CLI that does not take this lock
    is detected by the change check before the replace.
    """
    folder = os.path.dirname(os.path.realpath(settings))
    fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY)
    try:
        deadline = time.monotonic() + LOCK_WAIT_S
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise TrustError(f"{settings}: another run held the lock for {LOCK_WAIT_S}s")
                time.sleep(0.05)
        yield
    finally:
        os.close(fd)


def sync_folder(folder: Path) -> None:
    with contextlib.suppress(OSError):
        fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def temp_copy(folder: Path, name: str, content: bytes, mode: int) -> str:
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=f".{name}.", suffix=".tmp")
    try:
        os.fchmod(fd, mode)
        with os.fdopen(fd, "wb") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise
    return tmp


def create_file(target: Path, new: bytes) -> bool:
    """Create target with new content. Return False when it already exists."""
    tmp = temp_copy(target.parent, target.name, new, 0o600)
    try:
        os.link(tmp, target)
    except FileExistsError:
        return False
    finally:
        Path(tmp).unlink(missing_ok=True)
    sync_folder(target.parent)
    return True


def update(target: Path, change, dry: bool, create: bool = False) -> str:
    """Apply change(text) -> new text, or None when already trusted.

    The script reads the file, makes one change, and checks that the file did
    not change before it replaces it. It retries when another program wrote
    the file in between. It reads the result back after the replace.
    """
    # A missing file that the script does not create, and a dry run, write
    # nothing, so they need no lock and do not wait for one.
    if not create and not target.exists() and not target.is_symlink():
        return "skipped: no settings file"
    if dry:
        return locked_update(target, change, dry, create)
    with locked(target):
        return locked_update(target, change, dry, create)


def locked_update(target: Path, change, dry: bool, create: bool) -> str:
    if not target.exists() and not target.is_symlink():
        if not create:
            return "skipped: no settings file"
        new = change("")
        if new is None:
            return "already trusted"
        if dry:
            return "would add"
        encoded = new.encode("utf-8")
        if create_file(target, encoded):
            if target.read_bytes() != encoded:
                raise TrustError(f"{target}: another program wrote the new file; run again")
            return "added"
    real = settings_file(target)
    for _ in range(WRITE_ATTEMPTS):
        before = os.stat(real)
        raw = real.read_bytes()
        new = change(raw.decode("utf-8"))
        if new is None:
            return "already trusted"
        if dry:
            return "would add"
        encoded = new.encode("utf-8")
        # Prepare the new file first, so that only a rename follows the check.
        tmp = temp_copy(real.parent, real.name, encoded, before.st_mode & 0o777)
        try:
            now = os.stat(real)
            if (now.st_ino, now.st_size, now.st_mtime_ns) != (before.st_ino, before.st_size, before.st_mtime_ns) \
                    or real.read_bytes() != raw:
                time.sleep(0.05)
                continue
            os.replace(tmp, real)
        finally:
            Path(tmp).unlink(missing_ok=True)
        sync_folder(real.parent)
        if real.read_bytes() != encoded:
            raise TrustError(f"{real}: another program wrote the file during the replace; run again")
        return "added"
    raise TrustError(f"{real}: the file kept changing; not changing it")


def refuse_denials(pairs, key: str, untrusted, checkout: Path, repository) -> None:
    """Refuse when this checkout, or another checkout of its repository, is denied."""
    for name, entry in pairs:
        if not (isinstance(entry, dict) and untrusted(entry.get(key))):
            continue
        if same_folder(name, checkout):
            raise Refused(f"{name} (this checkout) is marked untrusted; not changing it")
        if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in name):
            # git's worktree list cannot show such a path on one line.
            raise TrustError(f"{name!r}: a denied path has a control character; not changing trust")
        if repository is not None and same_repository(name, repository):
            raise Refused(f"{name} (another checkout of this repository, or a folder in it) "
                          "is marked untrusted; not changing it")


def table_entries(data, table: str) -> list:
    entries = data.get(table, {}) if isinstance(data, dict) else {}
    return list(entries.items()) if isinstance(entries, dict) else []


def codex_other_layers(codex_home: Path):
    """Trust entries in Codex profiles, profile files, and the system config file."""
    def read(path: Path) -> dict:
        try:
            return tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise TrustError(f"{path}: cannot read it ({error}); not changing trust") from error

    def pairs_for(data: dict) -> list:
        files = [path for path in sorted(codex_home.glob("*.config.toml")) if path.is_file()]
        files += [path for path in (CODEX_SYSTEM_CONFIG, CODEX_MANAGED_CONFIG) if path.is_file()]
        layers = [data, *(read(path) for path in files)]
        pairs = []
        for index, layer in enumerate(layers):
            if index:
                pairs += table_entries(layer, "projects")
            profiles = layer.get("profiles", {})
            if isinstance(profiles, dict):
                for profile in profiles.values():
                    pairs += table_entries(profile, "projects")
        return pairs
    return pairs_for


def toml_change(table: str, key: str, trusted, untrusted, extra, checkout: Path, repository,
                other_layers=lambda data: []):
    def change(text: str) -> str | None:
        data = tomllib.loads(text)
        entries = data.get(table, {})
        if not isinstance(entries, dict):
            raise TrustError(f"'{table}' is not a table; not changing it")
        layers = [*entries.items(), *other_layers(data)]
        entry = entries.get(str(checkout))
        if isinstance(entry, dict) and entry.get(key) == trusted:
            # This checkout has its own trusted entry, so a denial of a sibling
            # checkout does not apply to it. A denial of this folder still does.
            refuse_denials(layers, key, untrusted, checkout, None)
            return None
        refuse_denials(layers, key, untrusted, checkout, repository)
        if entry is not None:
            raise TrustError(f"{checkout} has an entry without a trust decision; not changing it")
        newline = "\r\n" if "\r\n" in text else "\n"
        block = f'[{table}."{checkout}"]{newline}' + "".join(f"{line}{newline}" for line in extra())
        separator = "" if not text else (newline if text.endswith("\n") else newline * 2)
        new = text + separator + block
        try:
            check = tomllib.loads(new).get(table, {}).get(str(checkout), {})
        except tomllib.TOMLDecodeError as error:
            raise TrustError(f"this '{table}' layout is not supported ({error}); not changing it") from error
        if not isinstance(check, dict) or check.get(key) != trusted:
            raise TrustError("the new entry did not parse back; not changing it")
        return new
    return change


def no_duplicates(pairs):
    seen = {}
    for key, value in pairs:
        if key in seen:
            raise TrustError(f"duplicate JSON key {key!r}; not changing it")
        seen[key] = value
    return seen


def json_change(edit):
    def change(text: str) -> str | None:
        data = json.loads(text, object_pairs_hook=no_duplicates)
        if not isinstance(data, dict):
            raise TrustError("the top level is not an object; not changing it")
        if not edit(data):
            return None
        try:
            # allow_nan=False: a number too large for a float must not become Infinity.
            new = json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False)
        except ValueError as error:
            raise TrustError(f"a number cannot be written back unchanged ({error}); not changing it") from error
        return new + ("\n" if text.endswith("\n") else "")
    return change


def trust_codex(home: Path, checkout: Path, repository, dry: bool) -> str:
    codex_home = Path(os.environ["CODEX_HOME"]) if os.environ.get("CODEX_HOME") else home / ".codex"
    if not codex_home.is_dir():
        return f"skipped: no {codex_home}"
    return update(codex_home / "config.toml", toml_change(
        "projects", "trust_level", "trusted",
        lambda value: value is not None and value != "trusted",
        lambda: ['trust_level = "trusted"'], checkout, repository, codex_other_layers(codex_home),
    ), dry, create=True)


def trust_grok(home: Path, checkout: Path, repository, dry: bool) -> str:
    if not (home / ".grok").is_dir():
        return "skipped: no ~/.grok"
    return update(home / ".grok/trusted_folders.toml", toml_change(
        "folders", "trusted", True, lambda value: value is False,
        lambda: ["trusted = true", f"decided_at = {int(time.time())}"], checkout, repository,
    ), dry, create=True)


def trust_agy(home: Path, checkout: Path, repository, dry: bool) -> str:
    def edit(data: dict) -> bool:
        workspaces = data.get("trustedWorkspaces", [])
        if not isinstance(workspaces, list):
            raise TrustError("trustedWorkspaces is not a list; not changing it")
        if str(checkout) in workspaces:
            return False
        data["trustedWorkspaces"] = [*workspaces, str(checkout)]
        return True
    return update(home / ".gemini/antigravity-cli/settings.json", json_change(edit), dry)


def trust_claude(home: Path, checkout: Path, repository, dry: bool) -> str:
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        return "skipped: CLAUDE_CONFIG_DIR is set"

    def edit(data: dict) -> bool:
        projects = data.setdefault("projects", {})
        if not isinstance(projects, dict):
            raise TrustError("'projects' is not an object; not changing it")
        project = projects.setdefault(str(checkout), {})
        if not isinstance(project, dict):
            raise TrustError(f"the entry for {checkout} is not an object; not changing it")
        if project.get("hasTrustDialogAccepted") is True:
            return False
        project["hasTrustDialogAccepted"] = True
        return True
    return update(home / ".claude.json", json_change(edit), dry)


TRUSTERS = {"claude": trust_claude, "codex": trust_codex, "grok": trust_grok, "agy": trust_agy}


def main(argv: list[str], home: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("checkout")
    parser.add_argument("--providers", default=",".join(PROVIDERS))
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--snapshot", action="store_true",
                        help="the checkout is a source snapshot folder outside any git work tree")
    args = parser.parse_args(argv)
    home = home or Path.home()
    names = [name.strip() for name in args.providers.split(",") if name.strip()]
    unknown = [name for name in names if name not in TRUSTERS]
    if not names or unknown:
        print(f"pretrust: name at least one of {', '.join(PROVIDERS)}", file=sys.stderr)
        return 2
    try:
        checkout, repository = resolve_checkout(args.checkout, home, args.snapshot)
    except Refused as error:
        print(f"pretrust: refused: {error}", file=sys.stderr)
        return 3
    except (TrustError, OSError) as error:
        print(f"pretrust: failed: {error}", file=sys.stderr)
        return 1
    print(f"checkout: {checkout}")
    refused = failed = False
    for name in names:
        try:
            print(f"{name}: {TRUSTERS[name](home, checkout, repository, args.dry_run)}")
        except Refused as error:
            refused = True
            print(f"{name}: refused: {error}")
        except (TrustError, OSError, ValueError, TypeError, AttributeError) as error:
            failed = True
            print(f"{name}: failed: {error}")
    return 3 if refused else 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
