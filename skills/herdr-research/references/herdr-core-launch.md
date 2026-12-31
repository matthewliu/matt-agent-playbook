# Launch with the new Herdr core

This path applies to `hc`, not the legacy `herdr` daemon. The desktop launch and close commands were checked against core 0.1.23 and desktop 0.1.18. Read installed help before use.

## Verify the caller and machine

Read `hc --skill` and `hc run --help`. Inspect `HC_TERMINAL_ID` without dumping the environment. Use `hc get <caller>`, `hc ls`, and `hc machine ls`. When the desktop is available, read `herdr-app --skill` and `herdr-app ls`. Match the caller's process and terminal metadata. A shared checkout or the focused tab is not enough. Use the calling skill's fallback if the caller remains ambiguous. Use existing environment and service settings.

Record the caller address, process identity, machine, and `herdr.space` label. A remote address has the form `machine/t7`. Use the full returned address for later commands. Never fall back to Local after a remote error. A headless lead can create core terminals without a desktop. If visible placement cannot be verified, report that limit.

## Name the lead and workers

Use the verified caller terminal to find its exact tab in `herdr-app ls`. Apply the visible name from [the shared worker procedure](worker-lifecycle.md) with `herdr-app do tab.rename --id <tab-id> --name <visible-name>`. Leave a shared lead tab's title in place. Use the lifecycle record and `hc label` for identity when the UI is unavailable.

## Prepare fresh workers

Read the provider arguments, repo trust, and Gemini selection sections in [the shared reference](herdr-launch.md). Those task and permission limits still apply. Recheck the provider help on the selected host. Use Antigravity `agy`, not the separate `gemini` CLI, for the default Gemini worker. Codex must use `--no-daemon`. Do not change existing agents or enable unreviewed repo hooks.

Before any worker starts in a checkout, run the pre-trust script on the worker host as "Unattended permissions and repo trust" in the shared reference describes. Use the path that it prints as the worker's checkout. Follow its result for each provider.

Use one interactive core terminal per worker. Set the exact checkout. For a headless `hc run` launch, use `--outlive-parent` so the worker survives the lead. Use a short unique core `--name` from `a-z`, `0-9`, `-`, and `_`, with 1-32 characters. Record the human-readable desktop label separately.

When the verified workspace exists in the open desktop, create the worker through `herdr-app do tab.new` with its full name. Pass the verified space ID, the checkout on that space's machine, the provider argument array, and `--focus false`. The app creates the visible tab and its terminal together. Do not omit `--name`: an unnamed tab appears as a number. Do not infer the space from the focused tab. For example, with placeholders:

```text
herdr-app do tab.new --space <verified-space-id> --name <visible-name> --folder <checkout-on-that-machine> --argv '["codex","--no-daemon","--dangerously-bypass-approvals-and-sandbox","--search"]' --focus false
```

Read the returned tab and terminal IDs. Find that tab in `herdr-app ls` and confirm its name, terminal address, and space. Check the same address with `hc get` and read its startup screen before sending the brief. Restore the user's prior focus if the app moved it. If creation times out or returns an unclear result, inspect `herdr-app ls` before retrying; never make a duplicate panel on a guess.

If the desktop is unavailable, use `hc run` with `--label task=<feature-slug>` and `--label role=<research-or-review>`. A verified `herdr.space` label can attach it when the window returns, but it does not prove that the visible tab has the right name. Report that limit. If a named app launch is unavailable but a verified core launch succeeds, find the new tab by its terminal address and rename that exact tab with `herdr-app do tab.rename --id <tab-id> --name <visible-name>`. Read back the result before sending the brief.

Example argument shape, with placeholders:

```text
hc run --bg --outlive-parent --cwd <checkout> --name <unique-name> --label task=<feature-slug> --label role=<research-or-review> codex --no-daemon --dangerously-bypass-approvals-and-sandbox --search
hc run --bg --outlive-parent --on <verified-machine> --cwd <remote-checkout> --name <unique-name> --label task=<feature-slug> --label role=<research-or-review> claude --dangerously-skip-permissions
```

Use argument arrays through the tool API. Quote each argument if a shell is necessary. Do not insert the research prompt into shell code. Do not create a new SSH connection, workspace, or machine profile without authority. A core on a VPS does not require a desktop there.

Create the team before sending the shared brief. After each launch, record the returned address, creation time, launch arguments, working directory, and foreground identity from `hc get`. Set the run labels from the shared worker procedure for both desktop and headless launches. Read the exact worker screen with `hc read --lines 0 <address>`. A successful launch reply alone does not prove readiness.

Before the first task, check `hc get --json <address>` and read `foreground.argv` for every provider. Verify the expected permission mode for the actual running CLI. A Muse worker that needs unattended approval must show `--yolo` and the assigned `--workspace`. An Antigravity worker must show `--dangerously-skip-permissions` and the selected `--model`. Check the running process, not only the requested launch command. If the lead omitted these flags and no approval check rejected them, stop only that new, unassigned worker and launch it once with the verified arguments. Do not interrupt a worker that has begun its task. Monitor its prompts and report that it lacks unattended approval.

An automatic approval check can reject bypass flags. Do not retry the rejected action with renamed flags or a config override. In that case, Muse can use `--trust-workspace --approval-judge on --workspace <checkout>`, and Antigravity can use `--mode auto --model <selected-gemini-model>`. These modes can still ask about commands. The lead must watch the exact worker and handle only the assigned checkout's trust and authorized tool prompts. If no lead can attend, report the worker as blocked instead of leaving prompts for the user. A rejected bypass is not a successful unattended launch.

After launch, read each worker screen for two separate prompts: a folder-trust prompt and an unattended-mode confirmation. Accept a folder-trust prompt only for the assigned checkout and only when the pre-trust script did not refuse that provider. Accept the confirmation for the selected unattended mode. Use `hc keys <address> <keys...>` only after matching the actual prompt to that worker. Do not use a global Yes loop, approve hooks, or bypass an unrelated permission decision. Stop after two unsuccessful responses and diagnose. Authentication or managed-policy blocks remain blocks.

## Send and collect

After the CLI is ready, use `hc send <address> <common-brief>`. Check its sender context and include the verified reply address in the brief. Recheck `hc get` against the launch record before every later input. Stop if the terminal finished, changed program, or became a recovery shell. Do not send a model prompt to a shell. Inspect state after ambiguous delivery instead of blindly resending.

Send the same complete brief to every ready worker. Each worker writes its own durable report and does not launch more agents. Ask it to return its actual model identity, report path, digest, and limits. Where permitted, it can notify the verified lead with `hc send <lead-address> <short-result>`.

Use bounded `hc wait --timeout 45 <address>` calls while other workers run. Use `hc get` and bounded `hc read` for blockers. Do not infer completion from an idle screen or a notification. Read and verify each saved report under the parent skill's rules.

Preserve the user's existing focus. Creating visible worker tabs can affect focus; restore the previously verified terminal through `herdr-app do agent.focus --terminal <address>` when supported. After verification and follow-ups, apply the [shared closeout procedure](worker-lifecycle.md) if authorized.
