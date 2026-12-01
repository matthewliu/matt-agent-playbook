# Launch with the new Herdr core

This path applies to `hc`, not the legacy `herdr` daemon. Commands were checked against core 0.1.19 and desktop 0.1.14 on 2026-11-10. Read installed help before use. This check did not launch a model panel.

## Verify the caller and machine

Read `hc --skill` and `hc run --help`. Inspect `HC_TERMINAL_ID` without dumping the environment. Use `hc get <caller>`, `hc ls`, and `hc machine ls`. When the desktop is available, read `herdr-app --skill` and `herdr-app ls`. Match the caller's process and terminal metadata. A shared checkout or the focused tab is not enough. Ask if the caller remains ambiguous. Do not invent environment variables or restart services.

Record the caller address, process identity, machine, and `herdr.space` label. A remote address has the form `machine/t7`. Use the full returned address for later commands. Never fall back to Local after a remote error. A headless lead can create core terminals without a desktop. If visible placement cannot be verified, report that limit.

## Name the lead and workers

Form `<feature-slug>-<actual-model-slug>-lead`. Find its exact tab through `herdr-app ls` and the verified caller terminal. For a tab with only that agent, use `herdr-app do tab.rename --id <tab-id> --name <full-label>`. Keep a shared tab's label. Use `hc label <caller-address> task=<full-label> role=lead` to record the role without replacing its process. Core 0.1.19 does not expose a terminal rename command. Do not invent one. If the UI is unavailable, retain the role label and report the naming limit.

Name each worker tab `<feature-slug>-<actual-model-slug>-research` or `<feature-slug>-<actual-model-slug>-review`. If the model is unknown at launch, use its CLI name and rename the tab after the worker confirms its model. Use the same pattern for both skills. The role suffix tells the user whether the agent is the lead, a researcher, or a reviewer.

## Prepare fresh workers

Read the provider arguments, repo trust, and Gemini selection sections in [the shared reference](herdr-launch.md). Those task and permission limits still apply. Recheck the provider help on the selected host. Use Antigravity `agy`, not the separate `gemini` CLI, for the default Gemini worker. Codex must use `--no-daemon`. Do not change existing agents or enable unreviewed repo hooks.

Use one interactive core terminal per worker. Do not use print-only provider modes. Set the exact checkout. For a headless `hc run` launch, use `--outlive-parent` so the worker survives the lead. Set `--name` to the full label if it fits. Core names allow 1-32 characters from `a-z`, `0-9`, `-`, and `_`. If needed, shorten the feature part while keeping the model and role readable. Use a numeric suffix for a collision. Record the full display label separately when it needs shortening.

When the verified workspace exists in the open desktop, create the worker through `herdr-app do tab.new` with its full name. Pass the verified space ID, the checkout on that space's machine, the provider argument array, and `--focus false`. The app creates the visible tab and its terminal together. Do not omit `--name`: an unnamed tab appears as a number. Do not infer the space from the focused tab. For example, with placeholders:

```text
herdr-app do tab.new --space <verified-space-id> --name <full-label> --folder <checkout-on-that-machine> --argv '["codex","--no-daemon","--dangerously-bypass-approvals-and-sandbox","--search"]' --focus false
```

Read the returned tab and terminal IDs. Find that tab in `herdr-app ls` and confirm its name, terminal address, and space. Check the same address with `hc get` and read its startup screen before sending the brief. Restore the user's prior focus if the app moved it. If creation times out or returns an unclear result, inspect `herdr-app ls` before retrying; never make a duplicate panel on a guess.

If the desktop is unavailable, use `hc run` with `--label task=<full-label>` and `--label role=<research-or-review>`. A verified `herdr.space` label can attach it when the window returns, but it does not prove that the visible tab has the right name. Report that limit. If a named app launch is unavailable but a verified core launch succeeds, find the new tab by its terminal address and rename that exact tab with `herdr-app do tab.rename --id <tab-id> --name <full-label>`. Read back the result before sending the brief.

Example argument shape, with placeholders:

```text
hc run --bg --outlive-parent --cwd <checkout> --name <unique-name> --label task=<full-label> --label role=<research-or-review> codex --no-daemon --dangerously-bypass-approvals-and-sandbox --search
hc run --bg --outlive-parent --on <verified-machine> --cwd <remote-checkout> --name <unique-name> --label task=<full-label> --label role=<research-or-review> claude --dangerously-skip-permissions
```

Use argument arrays through the tool API. Quote each argument if a shell is necessary. Do not insert the research prompt into shell code. Do not create a new SSH connection, workspace, or machine profile without authority. A core on a VPS does not require a desktop there.

Create the team before sending the shared brief. After each launch, record the returned address, creation time, launch arguments, working directory, and foreground identity from `hc get`. Read the exact worker screen with `hc read --lines 0 <address>`. A successful launch reply alone does not prove readiness.

Before the first task, check `hc get --json <address>` and read `foreground.argv`. A Muse worker that needs unattended approval must show `--yolo` and the assigned `--workspace`. An Antigravity worker must show `--dangerously-skip-permissions` and the selected `--model`. Check the running process, not only the requested launch command. If the lead omitted these flags and no approval check rejected them, stop only that new, unassigned worker and launch it once with the verified arguments. Do not interrupt a worker that has begun its task. Monitor its prompts and report that it lacks unattended approval.

An automatic approval check can reject bypass flags. Do not retry the rejected action with renamed flags or a config override. In that case, Muse can use `--trust-workspace --approval-judge on --workspace <checkout>`, and Antigravity can use `--mode auto --model <selected-gemini-model>`. These modes can still ask about commands. The lead must watch the exact worker and handle only the assigned checkout's trust and authorized tool prompts. If no lead can attend, report the worker as blocked instead of leaving prompts for the user. A rejected bypass is not a successful unattended launch.

Handle the assigned checkout's trust prompt and the authorized unattended startup confirmation as described in the shared reference. Use `hc keys <address> <keys...>` only after matching the actual prompt to that worker. Do not use a global Yes loop, approve hooks, or bypass an unrelated permission decision. Stop after two unsuccessful responses and diagnose. Authentication or managed-policy blocks remain blocks.

## Send and collect

After the CLI is ready, use `hc send <address> <common-brief>`. Recheck `hc get` against the launch record before every later input. Stop if the terminal finished, changed program, or became a recovery shell. Do not send a model prompt to a shell. Inspect state after ambiguous delivery instead of blindly resending.

Send the same complete brief to every ready worker. Each worker writes its own durable report and does not launch more agents. Ask it to return its actual model identity, report path, digest, and limits. Where permitted, it can notify the verified lead with `hc send <lead-address> <short-result>`.

Use bounded `hc wait --timeout 45 <address>` calls while other workers run. Use `hc get` and bounded `hc read` for blockers. Do not infer completion from an idle screen or a notification. Read and verify each saved report under the parent skill's rules.

Preserve the user's existing focus. Creating visible worker tabs can affect focus; restore the previously verified terminal through `herdr-app do agent.focus --terminal <address>` when supported. Keep worker terminals and reports for follow-up. Do not use core cleanup advice to close them automatically during this workflow.
