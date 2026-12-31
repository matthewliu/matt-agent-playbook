# Herdr worker lifecycle

Use this procedure from any supported lead, including Claude Code, Codex, Grok, Muse, and Antigravity. Read [launch and recovery](herdr-launch.md) for the launch paths and per-harness settings. Apply the unattended panel settings only to research and review workers. Frontend workers follow the implementation permissions for their assignment. Ops workers use attended browser sessions.

## Establish the lead and the run

Match the lead's live process, checkout, and conversation to its terminal. Use the full returned terminal address, including the machine for a remote worker. Verify the sender context and recipient before a command that depends on an inherited caller ID. Include the verified reply address in the brief. Treat a title, focus, or inherited ID as a lookup hint.

Choose a unique run ID. Keep an ownership record in private, durable storage outside any public checkout. Record the lead address, feature, authorization, and exact workers this run launched. Record each worker's machine or legacy session, terminal, space, tab, pane, creation time, process identity, checkout, role, requested model, observed model, and report. Capture launch identities before sending work. App-created tabs can have no core parent. Track them by their verified addresses.

## Name worker tabs

Use `<feature> · <role> · <provider-or-harness>/<observed-model>`. For example, `import · review · codex/gpt-6.2-sol`. Use a consistent short feature label if the layout clips titles. Keep the full feature slug in the core `task` label. Use role names such as `lead`, `research`, `review`, `frontend`, and `ops`. Use `pending` until the runtime model is known. Add a short run suffix if titles collide in the same space.

Name the tab at launch. Rename it after confirming the model. Read back the title and address. Leave a shared lead tab's title in place. Keep any short core or legacy name separate from the visible title. If a rename fails, report the limit and keep the verified worker. Preserve the running conversation. Use exact addresses for messages and app IDs for tab actions.

For core workers, set `task=<feature-slug>`, `role=<role>`, and `run=<run-id>` with `hc label`. Use the run record for the rest of the identity. If the desktop is unavailable, record the intended title and report that visible placement could not be checked.

The desktop app (`herdr-app`) runs only where a person has the Herdr window, usually the Mac. On another machine, such as a VPS, `hc` can name a terminal but cannot title its tab. The app then shows each agent's own window title. When the lead's machine has no `herdr-app`:

1. Write the intended titles to `tab-titles.tsv` in the run folder. Use one line per worker: `<full terminal address><TAB><title>`. Update a line when the observed model is known.
2. A lead on a machine with `herdr-app` applies the titles. It finds each tab ID with `herdr-app ls`, then runs `herdr-app do tab.rename` with that ID and the title. It reads back each title.
3. When a lead on another machine started this run, that lead applies the titles each time it checks progress. Otherwise, the run lead tells the user that the titles are not applied and names the file.

## Continue with available workers

Use the authorized roster as candidates. Check which CLIs are installed on the selected host and inspect startup and model access. Before launch, the lead runs the pre-trust script from [launch and recovery](herdr-launch.md) for each assigned checkout. The lead handles any remaining routine trust and approval prompts for the exact assigned checkout. Verify live arguments and approval mode on each provider. If a CLI is missing, signed out, blocked by policy, or lacks the requested model, record that reason and start the ready workers. Keep startup independent of account setup, installations, or subscription changes.

If a worker becomes unavailable, verify the actual state before retrying. A partial roster still gets the same full brief. Report accepted independent sessions and distinct model families separately. With one verified report, give a single-worker result. With zero, use the calling skill's solo research or alternate review path. A fresh same-family session can be independent. An implementing agent's own review is a self-review. Honor project publication gates that require a minimum or a particular reviewer.

## Close finished workers

Use closeout when the user requests it or their personal defaults enable it. Honor a request to keep workers. The lead closes only dedicated research or review workers it launched for this run. Keep the lead, implementation workers, blocked and active workers, shared tabs, retained sessions, unrelated sessions, and live previews.

Finish the independent pass and follow-ups. Verify each report and save the synthesis or consolidated review. Record their paths and SHA-256 digests. Record the source of closeout authority. Track any preview, subprocess, or task the worker owns, including app-created terminals without a core parent. Check for active dependencies, focus, retention, and draft or recent user input where observable. Keep the worker if the lead cannot resolve a material uncertainty.

For core with a desktop, the bundled read-only check accepts this run record:

```json
{
  "run_id": "sample-import-1",
  "lead_address": "t1",
  "close_workers": true,
  "close_authority": "user-request",
  "final_report": {"path": "/work/sample/final.md", "sha256": "<digest>"},
  "workers": [{
    "address": "t2",
    "role": "review",
    "space_id": "sp-example",
    "tab_id": "tb-example",
    "pane_id": "p-example",
    "created_ms": 123,
    "pid": 456,
    "cwd": "/work/sample",
    "app": "codex",
    "accepted": true,
    "retain": false,
    "dependencies": [],
    "report": {"path": "/work/sample/reviewer.md", "sha256": "<digest>"}
  }]
}
```

Call `python3 <herdr-research-skill>/scripts/check_closeout.py <record> <address>`. Use resolved absolute paths. Set `close_workers` after verifying authorization and completing follow-ups. Set `close_authority` to `user-request` or `personal-default`. Record dependencies until their work has finished or the lead has moved them to a separate owner. Use an empty list only after verifying that nothing depends on the worker.

For a worker on the desktop's local core, check the record and live state immediately before acting. Close the exact pane. This keeps any other pane added to the tab between inspection and close. Use the ID from the launch record:

```text
python3 <herdr-research-skill>/scripts/check_closeout.py <record> <address> &&
  herdr-app do pane.close --pane <recorded-pane-id>
```

The check requires a completed worker state and returns the verified pane ID. If the command presents a dialog, verify the target again before responding. Retain the worker if status, user activity, or identity is ambiguous. Confirm that the worker pane is gone and its terminal finished. Preserve reports, worktrees, and branches.

For a remote worker, verify its dependencies on the worker's own core. For a different daemon or a headless session, use its exact-target commands only if the same checks are observable. Otherwise keep the worker and give the reason. Settling a run-owned tab can hide it while preserving the conversation. Preserve user focus.
