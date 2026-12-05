#!/usr/bin/env python3
"""Verify the closeout guard without closing any live terminals."""

from copy import deepcopy
import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest


sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/herdr-research/scripts"))

from check_closeout import accepted_worker, verify_live_target


class CloseoutTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.worker = {
            "address": "t2", "role": "review", "space_id": "space", "tab_id": "tab",
            "pane_id": "pane", "created_ms": 123, "pid": 456, "cwd": str(self.root),
            "app": "codex", "accepted": True, "retain": False, "dependencies": [],
            "report": self.report("worker"),
        }
        self.record = {
            "run_id": "example-run", "lead_address": "t1", "close_workers": True,
            "close_authority": "user-request",
            "final_report": self.report("final"), "workers": [self.worker],
        }
        pane = {"pane": "pane", "terminal": "t2", "status": "done", "app": "codex", "sub_agents": []}
        self.tab = {"id": "tab", "active": False, "terminals": [pane]}
        self.desktop = {"spaces": [{"id": "space", "tabs": [self.tab]}]}
        self.focus = {"tab": "lead-tab", "agent": "t1", "overlays": []}
        self.core = {"terminals": [{"address": "t3", "state": "live"}]}
        self.terminal = {
            "address": "t2", "state": "live", "created_ms": 123,
            "status": {"state": "done", "app": "codex"},
            "foreground": {"pid": 456, "cwd": str(self.root)},
            "labels": {"run": "example-run", "role": "review", "herdr.space": "space", "herdr.tab": "tab"},
        }

    def report(self, name):
        path = self.root / name
        path.write_text(name, encoding="utf-8")
        return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}

    def check(self):
        worker = accepted_worker(self.record, "t2")
        return verify_live_target(self.record, worker, self.desktop, self.focus, self.core, self.terminal)

    def test_verified_worker_with_unrelated_terminal(self):
        self.assertEqual(self.check(), "pane")
        self.core["terminals"][0]["parent"] = None
        self.assertEqual(self.check(), "pane")

    def test_changed_source_identity(self):
        for field, value in (("created_ms", 124), ("address", "other-machine/t2")):
            with self.subTest(field=field):
                terminal = deepcopy(self.terminal)
                terminal[field] = value
                with self.assertRaises(ValueError):
                    verify_live_target(self.record, self.worker, self.desktop, self.focus, self.core, terminal)

    def test_keeps_focused_or_shared_tab(self):
        self.focus["agent"] = "t2"
        with self.assertRaisesRegex(ValueError, "focus"):
            self.check()
        self.focus["agent"] = "t1"
        self.tab["terminals"].append({"terminal": "other"})
        with self.assertRaisesRegex(ValueError, "other panes"):
            self.check()

    def test_keeps_blocked_or_retained_worker(self):
        self.terminal["status"]["state"] = "blocked"
        with self.assertRaisesRegex(ValueError, "unfinished or blocked"):
            self.check()
        self.terminal["status"]["state"] = "done"
        self.worker["retain"] = True
        with self.assertRaisesRegex(ValueError, "retained"):
            self.check()

    def test_keeps_worker_with_running_preview(self):
        self.core["terminals"].append({"address": "preview", "parent": "t2", "state": "live"})
        with self.assertRaisesRegex(ValueError, "live children"):
            self.check()

    def test_keeps_worker_with_a_recorded_unparented_preview(self):
        self.worker["dependencies"] = ["t3"]
        with self.assertRaisesRegex(ValueError, "recorded dependencies"):
            self.check()

    def test_keeps_worker_when_pane_is_replaced(self):
        self.tab["terminals"][0]["terminal"] = "t3"
        with self.assertRaisesRegex(ValueError, "pane occupant changed"):
            self.check()

    def test_refuses_remote_worker_on_the_local_guard(self):
        self.worker["address"] = "other-machine/t2"
        with self.assertRaisesRegex(ValueError, "remote dependencies"):
            accepted_worker(self.record, self.worker["address"])

    def test_refuses_lead_or_implementation_role(self):
        with self.assertRaisesRegex(ValueError, "target is the lead"):
            accepted_worker(self.record, "t1")
        self.worker["role"] = "frontend"
        with self.assertRaisesRegex(ValueError, "not a panel worker"):
            self.check()

    def test_idle_or_pending_prompt_is_not_done(self):
        self.terminal["status"]["state"] = "idle"
        with self.assertRaisesRegex(ValueError, "unfinished"):
            self.check()
        self.terminal["status"].update(state="done", kind="permission")
        with self.assertRaisesRegex(ValueError, "pending prompt"):
            self.check()

    def test_refuses_foreign_run(self):
        self.terminal["labels"]["run"] = "other-run"
        with self.assertRaisesRegex(ValueError, "run labels changed"):
            self.check()

    def test_refuses_unapproved_or_changed_report(self):
        self.record["close_workers"] = False
        with self.assertRaisesRegex(ValueError, "not authorized"):
            self.check()
        self.record["close_workers"] = True
        Path(self.worker["report"]["path"]).write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "digest changed"):
            self.check()


if __name__ == "__main__":
    unittest.main()
