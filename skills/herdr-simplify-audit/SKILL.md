---
name: herdr-simplify-audit
description: "When the user wants several models in Herdr to run the same simplify audit on a repository: keep the current agent as lead, launch independent finders and then fresh defenders, verify every finding, and save one ranked report without changing code."
---

# Herdr simplify audit

Keep the current agent as lead. Start fresh agents in separate Herdr terminals. Each finder reads the complete inventory against the `simplify-audit` checklist for the mode and reports what it finds. It does not defend, rank, or run commands. Fresh defenders from other model families then try to prove the merged findings wrong. The lead owns the snapshot, the baseline, the defense, later rounds, ranking, and the one report. No agent changes code.

Load `simplify-audit` before launch. Follow its ground rules, snapshot and command rules, checklist, risk table, and report structures. Use the [shared Herdr worker procedure](../herdr-research/references/worker-lifecycle.md) for connection checks, tab names, permissions, partial rosters, and closeout. Use role `review` for finders and defenders. Workers do not launch more agents.

## When Herdr is not available

Check Herdr first with the shared launch reference. Herdr is available when the `hc` command, or the legacy `herdr` command, is installed and its connection check answers. If Herdr is not available, do not start a panel. Run `simplify-audit` with one agent in this session on the same scope and mode. Tell the user that one agent ran the audit and why. Do not install, start, or restart Herdr.

## Do not split the checklist

Give every finder the same inventory and the same checklist for the mode. Do not assign one category, such as tests or design checks, to one model. When two models find the same problem on their own, that agreement is evidence. A split gives each finding one source and nothing to compare it with.

The lead runs checklist category J, inactive work records, once in the baseline step. It sends the resulting `archive` findings to the defenders with the merged findings. Finders do not repeat it.

## Invocation

```text
/herdr-simplify-audit <scope-slug>
Repo: <target checkout>
Scope: <folders, or whole repo>
Mode: code | tests | both
Models: Claude, Codex, Grok, Muse, Gemini
Close workers: <yes or keep>
```

Only the repo is essential. Use the defaults in `simplify-audit` for the rest. Calling this skill authorizes the model calls and report writes. It does not authorize fixes, commits, or pull requests.

Default to fresh Claude, Codex, Grok, Muse, and Gemini workers when available. Use Antigravity CLI (`agy`) for Gemini. Use `gemini-4-neon-high` when `agy models` on the worker host lists it. Otherwise use `gemini-4-carbon-high`. If the listing shows neither model, record Gemini as unavailable. Do not infer Antigravity model access from the separate `gemini` CLI. Honor a requested roster. Record unavailable models. Do not substitute a model silently.

Before launch, tell the user the planned number of agents: one finder per available model, two or three defenders, up to one finder and one defender for each later round, and one final set-check defender when test trims or deletes survive.

## 1. Scope, snapshot, and baseline

Settle the scope, mode, exclusions, and round limit as `simplify-audit` step 1 describes. Run the step 2 baseline once in the lead session, including the inventory file. In `tests` or `both` mode, the lead also runs the 10 suite runs and reads the CI history.

Before the snapshot is built, screen every file at the recorded commit for the secret classes and for unrelated private data, as `simplify-audit` step 2 describes. Remove them. Then build the snapshot. Tell the user which model providers receive repo content.

Create a private run folder outside the checkout. Each round's inputs go there as separate files that never change after a worker has read them: the inventory, the defender list, the surviving findings, and the refuted findings. Name each file with its round number. Record each file's SHA-256. For a worker on another host, copy the snapshot and the input files to that host. The worker checks each digest before it starts.

Resolve the output root before launch. Worker reports go to `<work-root>/<scope-slug>/reviews/` in the target checkout, or in a report worktree as `herdr-research` describes. That report worktree is the output root for this run.

Check each worker host for `simplify-audit` and `/ce-noslop`. Worker reports are inputs for the lead, not deliveries. A worker without `/ce-noslop` writes its report in plain English and records that gap. The lead's report always runs `/ce-noslop`.

## 2. Find, independently

Write one common brief from the finder prompt in [references/worker-prompt.md](references/worker-prompt.md). Fill in the reply method for the installed Herdr control path. Every finder gets the same brief. Do not include the lead's own suspicions.

Launch the finders as `herdr-research` does: one new tab per worker, launch identities recorded before sending work, the highest supported unattended mode, and trust accepted only for the assigned checkout. Each finder runs `simplify-audit` step 3 once on the whole inventory and saves a finder report. This first wave is round 1.

Finders do not read each other's reports or terminal output. Workers share the disk, so this rule is an instruction, not a technical barrier. Record any exposure. Do not count an exposed finding as independent agreement.

## 3. Verify the finder reports

Each finder saves its report at:

`<work-root>/<scope-slug>/reviews/<scope-slug>-simplify-audit-<actual-model-slug>.md`

Apply the storage and verification rules in `herdr-code-review` step 3: exclusive creation, run suffixes, the real path inside the output root, the SHA-256 digest, and a read of the saved file. Check the read record against the inventory. A finder that did not read the full inventory gives partial coverage. A terminal summary is not a report.

## 4. Merge

Merge duplicate findings into one list with new IDs, such as `M-001`. An ID never changes after a defender has judged it. Keep a lead-only map from each new ID to the original finder IDs and models. A finding that several models raised on their own is stronger evidence. It is not proof.

In `tests` or `both` mode, merge the test labels. Where finders disagree, use the evidence in the lead's test results. Each trim or delete, including each test labelled duplicate, cannot fail, or flaky, is a finding of kind "test trim or delete".

Merge the bugs separately and verify each one against the code. Send a critical security bug to the user at once.

Write the round's defender list: each finding's ID, category, kind, locations, and proposed change. Leave out model names, counts, and finder evidence.

## 5. Defend, across models

Use the lead-only map to choose the defenders before launch. Pick two families so that, for as many findings as possible, at least one defender did not raise the finding. If some findings were raised by both chosen families, add a third defender from a family that did not raise them, when one is available. Tell the user when a third defender starts. When every available family raised a finding, mark it "no cross-family defense" in the report.

Each defender receives the defender list and the snapshot. It follows the defense checks in the `simplify-audit` checklist. It saves a defense report at `<work-root>/<scope-slug>/reviews/<scope-slug>-simplify-defense-<actual-model-slug>.md`. Verify these reports as in step 3.

## 6. Lead judgment

Read every defense result. For each refuted result, check the evidence against the code. Withdraw the finding when the evidence holds. Keep it with a written reason when the evidence does not hold. When defenders disagree, the code decides, not a vote. Mark a finding unverified when a check could not run.

Check each surviving finding against the code yourself before it enters the report.

## 7. Later rounds

A later round starts one fresh finder session in a new terminal. Prefer a model family that has not yet run a later round. A family that already ran can run again in a new session. Give it the common brief and the round's surviving and refuted findings. It uses the finder prompt's later-round lines.

Verify its report as in step 3 and merge as in step 4. If it found nothing new, skip the defense. Otherwise start one fresh defender from a family that did not raise the new findings. If no such family is available, use a fresh session and mark those findings "no cross-family defense". Judge as in step 6.

Stop when two complete rounds in a row add no new surviving finding, or at the round limit. A round whose finder did not read the full inventory, or could not start, is not empty. If a later round cannot run, stop and report the incomplete coverage.

After the last round, when test trims or deletes survive, start one fresh defender for the final set check. Give it every surviving trim and delete from all rounds, with the prompt's set-check lines. Judge its results as in step 6.

## 8. Report and deliver

Rank and group the surviving findings as `simplify-audit` step 6 describes. Write the full report in private scratch, run `/ce-noslop` on it as `simplify-audit` step 8 requires, and then save it at:

`<work-root>/<scope-slug>/reviews/<scope-slug>-simplify-audit.md`

Use exclusive creation, the next unused `-run2` suffix when the file exists, and the `feature-research` path and storage-blocker rules. Add a coverage section: finders and defenders that ran, their actual models, unavailable models, every input file digest for each round, each round's coverage, findings with no cross-family defense, and any exposure that limited independence. Link every worker report. For each finding, list the models that raised it and the defense results.

Read back the saved report. Deliver its path and a summary of 10 lines or fewer. The fix handoff is the same as in `simplify-audit`.

## Fallbacks

- One valid finder report: merge and defend it as a single-finder audit, and say so.
- No valid finder report: run `simplify-audit` steps 3 to 6 in the lead session with the settled scope, snapshot, and baseline. Then save as in step 8 of this skill. This path replaces steps 4 to 7.
- No defender available: defend with fresh subagents as `simplify-audit` step 4 describes, and record the lower coverage.

## Closeout

After the report is saved and verified, apply the authorized closeout procedure. Close workers only when the user asked for closeout or a personal default authorizes it. Otherwise keep them. Preserve reports, worktrees, and branches.
