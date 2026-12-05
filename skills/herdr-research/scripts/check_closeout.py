#!/usr/bin/env python3
"""Check a recorded Herdr worker against live state without changing it."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify_report(report):
    filename = Path(report["path"])
    require(filename == filename.resolve() and filename.is_file(), "report path is not a resolved file")
    digest = hashlib.sha256(filename.read_bytes()).hexdigest()
    require(digest == report["sha256"], "report digest changed")
    return filename


def accepted_worker(record, address):
    require(record["close_workers"] is True, "closeout is not authorized")
    require(record["close_authority"] in {"user-request", "personal-default"}, "closeout lacks authority")
    require(address != record["lead_address"], "target is the lead")
    require("/" not in address, "check remote dependencies on the worker's core")
    matches = [worker for worker in record["workers"] if worker["address"] == address]
    require(len(matches) == 1, "target is not a unique worker in this run")
    worker = matches[0]
    require(worker["role"] in {"research", "review"}, "target is not a panel worker")
    require(worker["accepted"] is True and worker["retain"] is False, "target is retained or unverified")
    require(worker["dependencies"] == [], "target has recorded dependencies")
    require(verify_report(record["final_report"]) != verify_report(worker["report"]), "reports overlap")
    return worker


def verify_live_target(record, worker, desktop, focus, core, terminal):
    address = worker["address"]
    tab_id = worker["tab_id"]
    require(focus["tab"] != tab_id and focus["agent"] != address, "target has user focus")
    require(focus["overlays"] == [], "desktop has an active overlay")
    spaces = [space for space in desktop["spaces"] if space["id"] == worker["space_id"]]
    require(len(spaces) == 1, "recorded space is unavailable")
    tabs = [tab for tab in spaces[0]["tabs"] if tab["id"] == tab_id]
    require(len(tabs) == 1 and tabs[0]["active"] is False, "recorded tab is unavailable or active")
    panes = tabs[0]["terminals"]
    require(len(panes) == 1, "tab contains other panes")
    pane = panes[0]
    require(pane["pane"] == worker["pane_id"] and pane["terminal"] == address, "pane occupant changed")
    require(pane["sub_agents"] == [], "pane has dependent agents")
    require(pane["status"] == "done" and pane["app"] == worker["app"], "pane is unfinished or changed")
    # hc ls omits parent for top-level terminals.
    require(
        not any(child.get("parent") == address and child["state"] == "live" for child in core["terminals"]),
        "terminal has live children",
    )
    require(terminal["address"] == address and terminal["state"] == "live", "terminal changed")
    require(terminal["created_ms"] == worker["created_ms"], "terminal creation time changed")
    require(terminal["status"]["state"] == "done", "terminal is unfinished or blocked")
    require(not terminal["status"].get("kind"), "terminal has a pending prompt")
    require(terminal["status"]["app"] == worker["app"], "terminal app changed")
    foreground = terminal["foreground"]
    require(foreground["pid"] == worker["pid"] and foreground["cwd"] == worker["cwd"], "foreground changed")
    labels = terminal["labels"]
    require(labels["run"] == record["run_id"] and labels["role"] == worker["role"], "run labels changed")
    require(labels["herdr.space"] == worker["space_id"] and labels["herdr.tab"] == tab_id, "tab mapping changed")
    require(not any("pin" in key.lower() or "retain" in key.lower() for key in labels), "target has retention labels")
    return worker["pane_id"]


def read_json(*command):
    result = subprocess.run(command, check=True, capture_output=True, text=True, timeout=10)
    return json.loads(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("address")
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        worker = accepted_worker(record, args.address)
        pane_id = verify_live_target(
            record,
            worker,
            read_json("herdr-app", "ls"),
            read_json("herdr-app", "status"),
            read_json("hc", "ls"),
            read_json("hc", "get", "--json", "--", args.address),
        )
    except (KeyError, TypeError, AttributeError, OSError, subprocess.SubprocessError, json.JSONDecodeError):
        parser.exit(1, "Keep worker: missing or unreadable run evidence or Herdr state.\n")
    except ValueError as error:
        parser.exit(1, f"Keep worker: {error}.\n")
    print(pane_id)


if __name__ == "__main__":
    main()
