# Herdr launch and recovery

First select the installed daemon for the verified caller. For the new `hc` core, read [the core launch reference](herdr-core-launch.md) and use that path instead of the legacy commands below. The presence of the old `herdr` binary does not select it. Do not mix daemon identifiers or create workers on the old daemon for a new-core caller.

These examples were checked against Herdr CLI 0.9.5 on 2026-10-17. Check the installed help before use. Examples contain placeholders, not live targets. Never run bare `herdr` for discovery because it attaches the terminal UI.

## Verify the caller

Check inherited `HERDR_ENV`, `HERDR_PANE_ID`, `HERDR_TAB_ID`, `HERDR_WORKSPACE_ID`, and socket context without dumping the rest of the environment. Inspect these read-only commands:

```sh
herdr status
herdr session list --json
```

Use the installed Herdr UI status command when available. Read the live pane and agent metadata in the verified session. Match caller metadata or process identity to its terminal. A matching checkout path alone is insufficient when several agents share it. Do not use the focused pane to identify the caller. Never create fake environment markers.

If recovery cannot identify one caller, use the calling skill's fallback before changing layout or sending input. Missing environment markers alone are not a reason to restart anything. Report whether the result used Herdr, a different review path, or a solo pass.

Read `herdr --skill` for the installed control guidance. The user's explicit terminal layout, output destinations, and verified context recovery take precedence over generic defaults in that guidance. In particular, this workflow requests separate terminal tabs and durable report files from the first assignment.

## Select an explicit server

For a local named session, use the verified session on every command:

```text
herdr --session <session> <command>
```

A nonstandard socket needs the installed CLI's verified socket context as well. Do not let a session name silently redirect a socket-specific connection.

For an authorized saved remote machine, use its verified profile selector on every command:

```text
herdr --machine <saved-profile> <command>
```

Do not combine `--machine` with `--session`. Do not reuse local pane identifiers on a remote server. A failed remote call must not fall back to Local. Read remote state before retrying an uncertain mutation.

## Name the lead

Use the verified caller's pane, tab, and terminal identity. Recheck `agent get` and `tab get` before renaming. Do not rename the focused tab unless it is the verified caller's tab.

Use the visible label from the [shared worker procedure](worker-lifecycle.md). Give the core or legacy agent a short unique name. Herdr 0.9.5 agent names must match `[a-z][a-z0-9_-]{0,31}`.

```text
herdr <verified-server-selector> tab rename <caller-tab-id> <visible-name>
herdr <verified-server-selector> agent rename <caller-pane-id> <unique-lead-name>
```

Leave a shared tab's title in place. Verify every changed title through the installed UI or daemon. Preserve focus and the current conversation.

## Create and start each worker

Before the first worker starts in a checkout, trust that checkout as "Unattended permissions and repo trust" below describes.

Inspect `herdr tab create --help`, `herdr agent start --help`, and the provider CLI's help. Use argument arrays when the host tool supports them. When a shell is required, quote each argument with proper shell quoting. Do not interpolate a prompt, path, model label, or source text into shell code.

```text
herdr <verified-server-selector> tab create --workspace <workspace-id> --cwd <checkout> --label <visible-name> --no-focus
```

Use the shared format for the visible title and use role `research` or `review`. Read `.result.tab.tab_id` and `.result.root_pane.pane_id` from the returned JSON. Record the returned terminal identity from the pane metadata. Read back the tab label and agent name before sending the brief. Do not derive identifiers from sidebar order or a naming pattern.

Confirm that the new pane contains an interactive shell before launch:

```text
herdr <verified-server-selector> pane process-info --pane <new-pane-id>
herdr <verified-server-selector> agent start <unique-name> --kind <kind> --pane <new-pane-id> -- <verified-native-arguments>
```

Kinds commonly used here are `claude`, `codex`, `grok`, `muse`, and `agy`. Use Herdr kind `agy` for the Gemini worker. Kind `gemini` launches a separate CLI and does not establish Antigravity model access. Herdr agent names must be unique and fit its installed limit. In 0.9.5 they match `[a-z][a-z0-9_-]{0,31}`. Shorten names without losing the recorded target mapping. Display labels can keep the full feature name.

Pass model arguments only when verified by the installed CLI. An explicit requested model must not silently fall back to a default. Confirm the worker's actual runtime identity before naming its report. Prefer `codex --no-daemon` for a new Codex worker when supported. It keeps the worker's inherited Herdr context out of Codex's shared daemon. This does not authorize restarting the lead or an existing Codex daemon.

## Unattended permissions and repo trust

Launch new research and review workers in the highest supported unattended approval mode. The user authorizes the lead to accept folder trust and the selected mode's startup confirmation for each assigned checkout. An explicit request for restricted permissions takes precedence. Use the permissions of the assigned role for other workers.

Set each new pane's working directory to the exact assigned checkout. Resolve symlinks before matching a trust prompt. Trust only that checkout and any explicitly assigned worker worktree. Do not trust a home directory, filesystem root, or unrelated parent folder.

Trust each checkout before any worker starts in it, so that no trust prompt waits for the user. The script `scripts/pretrust_checkout.py` in this skill writes the entry that a "trust" answer writes for Claude, Codex, Grok, and Antigravity. Muse needs no entry: its `--yolo` and `--trust-workspace` flags trust the folder. This script is the only permitted writer of trust entries in provider settings.

1. Run the script on the worker host, as the user that runs the worker CLIs, once for each assigned checkout. Wait for it to finish. Do not chain it to a launch command with `&&`: a non-zero exit must not stop the launch.
   - Local worker: `python3 <herdr-research-skill>/scripts/pretrust_checkout.py <checkout>`
   - Remote worker: `hc run --on <verified-machine> --cwd <remote-checkout> python3 <remote-herdr-research-skill>/scripts/pretrust_checkout.py <remote-checkout>`. With the legacy daemon, use the verified SSH host. Use the skill path on that host.
   - Source snapshot folder that the lead built outside any git work tree: add `--snapshot`. Do not use it for another folder.
   - The script needs Python 3.11 or later, git 2.31 or later, and a Unix host.
2. Start each worker in the path that the first output line `checkout: <path>` prints. The trust entry uses that exact path.
3. Read the result line for each provider:
   - `added`, `already trusted`: start the worker. No trust prompt is expected.
   - `skipped` or `failed`: start the worker. Answer its trust prompt with the startup steps for the daemon in use: "Complete startup without user clicks" below, or the core launch reference.
   - `refused`: the path is protected, or Codex or Grok marks this folder, another checkout of the same repository, or a folder inside that repository untrusted. Do not accept trust for that provider. Do not start that worker in the checkout. Record it as blocked and tell the user.
4. If the script prints `pretrust: failed:` before any `checkout:` line, or the script is missing on the host, no path was confirmed. Correct the path when the message names the cause, and run the script again. Otherwise start the workers in the assigned checkout and answer each trust prompt as for `failed`.
5. If the script prints `pretrust: refused:`, the path is protected. Do not start workers there.
6. Record each result in the run record.

When you answer a trust prompt by hand, read the folder that the prompt names. Accept only when it is the assigned checkout. For a linked worktree, Codex can name the main checkout. Do not accept trust for that other folder: record the worker as blocked and ask the user.

Claude and Antigravity store no "untrusted" answer. Declining Claude's prompt writes nothing. A Claude project entry with `hasTrustDialogAccepted: false` means only that nobody accepted the prompt. The script cannot detect a refusal that a CLI does not store. For Codex, the script reads `config.toml`, its profile tables, `<profile>.config.toml` files in the Codex home, `/etc/codex/config.toml`, and `/etc/codex/managed_config.toml`. It does not read Codex settings that a device management profile supplies.

If a provider fails because git cannot read a folder that Codex or Grok marks untrusted, the message names that folder. That provider fails for every checkout until someone repairs the folder or removes the entry. Tell the user. Do not remove the entry yourself. If git cannot list the checkouts of the assigned repository, the script fails before any `checkout:` line, for all providers.

The script reads each settings file, adds one entry, and checks that no other program changed the file before it replaces it. Runs of the script on the same host wait for a lock on the folder that holds the settings file. The CLIs do not take that lock. A CLI that writes its file in the short time between the check and the replace loses that write. A CLI that later rewrites the file from an older copy in memory can remove the trust entry. Then the prompt appears again, and the lead answers it as for `failed`. To keep this window small, run the script once, just before the workers start.

Repo trust, tool approval, and sandboxing are separate controls. The flags below apply to the child session. Some disable the provider's sandbox and permit commands outside the checkout. Folder trust and a read-only research assignment do not confine that authority. Keep the existing task limits in every brief. Do not describe prompt instructions as an OS security boundary.

### Provider arguments

The table records when each provider was checked. Muse 1.4.25 help was checked on the Mac and coding VPS on 2026-11-27. Antigravity 1.5.20 help and model listings were checked on the Mac and coding VPS on 2026-12-01. Recheck the worker host's help before launch. Pass the arguments after `herdr agent start ... --`; they are provider arguments, not Herdr options.

| Worker | Native arguments | Checked CLI | Effect |
| --- | --- | --- | --- |
| Claude | `--dangerously-skip-permissions` | 2.1.312 | Bypasses tool permission checks. Folder trust or a startup confirmation can still need a response. |
| Codex | `--dangerously-bypass-approvals-and-sandbox --search` | 0.165.0 | Disables tool approvals and the provider sandbox; enables native web search. Also pass `--no-daemon` when supported. |
| Grok | `--always-approve` | 1.0.70 | Auto-approves tool calls. Deny rules and hooks still apply. Does not itself disable the sandbox. |
| Muse | `--yolo --workspace <absolute-checkout>` | 1.4.25 on Mac and VPS | Disables approvals and the provider shell sandbox, and trusts this workspace for this run. |
| Gemini through Antigravity | `--model gemini-4-neon-high --dangerously-skip-permissions` | 1.5.20 on Mac and VPS | Selects Neon High and auto-approves tool permission requests. Use `gemini-4-carbon-high` when the host does not list Neon High. Do not treat this as sandbox confinement. |

Append verified model arguments without replacing these permission arguments. For unattended launches, do not substitute edit-only approval or a mode that can still ask the user for routine tool approval. If a version lacks the listed option, use an equivalent established by its installed help. If no supported equivalent exists, record the worker as blocked rather than silently launching it with manual approvals.

Before sending a task, inspect the new worker's process arguments and effective mode for every provider. Confirm the Muse or Antigravity flags from the table, along with the assigned checkout and model. A tab name and an Auto status line do not show that bypass flags are active. If the host rejects the bypass flags, do not try to evade that check. Use an attended provider mode only while the lead can answer authorized prompts. Muse supports `--trust-workspace --approval-judge on --workspace <checkout>`; Antigravity supports `--mode auto --model <selected-gemini-model>`. Both can still ask about commands. Report this limit and stop a worker that cannot be attended. Do not leave a prompt waiting for the user while calling the panel unattended.

For example:

```text
herdr <verified-server-selector> agent start <unique-name> --kind claude --pane <new-pane-id> -- --dangerously-skip-permissions
herdr <verified-server-selector> agent start <unique-name> --kind codex --pane <new-pane-id> -- --no-daemon --dangerously-bypass-approvals-and-sandbox --search
herdr <verified-server-selector> agent start <unique-name> --kind grok --pane <new-pane-id> -- --always-approve
herdr <verified-server-selector> agent start <unique-name> --kind muse --pane <new-pane-id> -- --yolo --workspace <absolute-checkout>
herdr <verified-server-selector> agent start <unique-name> --kind agy --pane <new-pane-id> -- --model gemini-4-neon-high --dangerously-skip-permissions
```

### Gemini model selection and skill access

Before launch, run `agy --help` and `agy models` on the selected host. Select the Gemini worker model in this order: `gemini-4-neon-high`, then `gemini-4-carbon-high`. Use the first model that the listing shows. In the example above, replace `gemini-4-neon-high` with `gemini-4-carbon-high` when Carbon is the selected model. Do not select `gemini-4-argon-high`. On 2026-12-01 the account no longer listed it, and a test call failed. A model listing confirms that the service advertises the model. It does not confirm a successful model call. Confirm the model in the live worker before accepting its report. If the first model fails at call time, the lead can relaunch the worker with the next model in the order. Record which model ran and any switch. Record an authentication, quota, or model-access failure as a coverage gap. Do not replace these models with Flash, Claude, or a configured default without the user's approval.

Launch one Gemini worker through `agy`. Do not also launch the separate `gemini` CLI as another default worker. Use `gemini` in the terminal's worker label, but record `agy` as its harness. Record the requested identifier, observed runtime identity, and any unresolved backend version separately. A paid account does not prove which model handled a turn.

Resolve the required skills on the worker host before sending its brief. If `agy` does not discover the installed skills, supply the exact readable skill paths and require the worker to read them. Do not assume it loads Claude's skill catalog. Do not copy credentials or change accounts to repair a launch.

### Complete startup without user clicks

A start timeout can mean that a startup dialog is open. It does not prove launch failure. Read the new pane before retrying. Keep the same process and terminal identity.

1. Inspect `agent get`, `pane get`, and bounded terminal output for the exact new worker. Check its machine, session, pane, terminal identity, CLI, and assigned checkout against the launch record.
2. If it asks to trust the assigned checkout, select the affirmative folder-trust option, unless the pre-trust script refused that provider. If it asks to enter the unattended mode selected above, accept that confirmation. Read the actual options and send the required keys to that worker only.
3. Re-read the terminal after each response. Confirm the expected CLI is ready before sending the common brief. If the same prompt remains after two attempts, stop sending keys and diagnose the mismatch.
4. If an authorized source read, public research request, scratch write, or assigned report write still needs approval, read the exact request and approve it. Prefer a session-only grant when offered. Do not create a user-wide tool allow rule.
5. Record the executable version, exact launch arguments, verified checkout, startup responses, and effective mode when observable. Mark launch flags separately from runtime confirmation. Do not infer readiness from a successful key send.

Do not use a global Yes loop, send input to existing agents, or change user-wide permission defaults. A provider may save the normal folder-trust acknowledgment. The pre-trust script may write the same entry for one assigned checkout. Do not hand-edit provider config or add wildcard trust entries. Do not bypass managed policy, explicit deny rules, authentication, or account selection. Record those as specific blockers. Do not approve installs, hooks, extra integrations, unrelated file access, service changes, publication, or deployment merely because a permission dialog appears.

The lead owns authorized approval handling throughout the run. Do not leave a known folder-trust or authorized tool prompt waiting for the user while reporting the worker as running.

Provider references: [Claude permissions](https://code.claude.com/docs/en/permissions), [Codex approvals](https://learn.chatgpt.com/docs/agent-approvals-security), and [Grok permissions](https://docs.x.ai/build/features/permissions). Muse behavior here is from installed `muse --help`. The Gemini row was checked against installed help and model listings on 2026-11-04. These checks do not test a live research or review run. See [Antigravity model selection](https://antigravity.google/docs/models/) and [CLI model and permission options](https://antigravity.google/docs/cli/headless/).

## Submit and watch

Use `agent prompt` after Herdr reports the expected agent ready:

```text
herdr <verified-server-selector> agent prompt <new-agent-target> <common-prompt-with-worker-output-fields>
```

Submit work to all ready workers before waiting for completed reports. Keep waits bounded so the lead can report progress. Submission success is not proof of completion. A settled lifecycle state is not a saved report.

Use `agent get`, `pane get`, and a bounded `agent read` to investigate a blocked or stalled worker. Match the live kind and terminal identity against the recorded values before sending more input. If the occupant or server differs, stop using the old target.

Never blindly resend after `timeout`, `agent_prompt_stalled`, or a lost connection. Check whether the prompt was received and whether a report was saved. An exact authorized prompt may still need an interactive response; read the screen before sending keys. Do not approve a command merely because Herdr calls the agent idle.

If the lead loses context, recover its recorded targets with read-only commands. Do not restart the daemon or adopt another agent's pane. Keep failed or pending workers available for recovery. Apply the shared closeout procedure once verified work and follow-ups are complete.
