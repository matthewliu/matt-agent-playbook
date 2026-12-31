---
name: implement-feature
description: "Use when the user wants to implement a confirmed feature from research, a spec, or a CE plan. Coordinate the lead, frontend and ops workers, verify the integrated change, and hand it to ship-feature."
---

# Implement feature

Keep the current agent as lead. The lead owns the plan, worker assignments, integration, verification, and publication. Use Compound Engineering for planning and implementation. Use Impeccable for frontend design. Use the installed version of each skill and follow its supported inputs.

## 1. Confirm scope and merge intent

- Start from a confirmed request, an accepted research decision with build authorization, an approved spec with build authorization, or an implementation-ready CE plan. Use `product-spec` when material product behavior needs a decision. Pass exact artifact paths.
- Resolve merge and closeout intent at kickoff. Use the authorization rules in [ship-feature](../ship-feature/SKILL.md). Honor grants already given for this run.
- Verify which tools the lead and potential workers can use. Any supported harness can lead. Determine whether the project requires specific review coverage. Read the [shared Herdr worker procedure](../herdr-research/references/worker-lifecycle.md) when using Herdr. Apply the review skill's fallback when Herdr or part of the roster is unavailable.
- Keep a private run record when work spans agents or sessions. Record plan paths, revisions, owners, dependencies, approvals, preview URLs, and result paths. Record each worktree this run creates with its host, path, branch, and owner for closeout. Give each live worker its assigned units, file scope, verification, and the lead's reply address. Reconcile the record and live state before retrying a launch or an external action.

## 2. Plan and start workers

- Use one CE implementation plan for a feature that ships together. Pass an approved unified spec's exact path to `/ce-plan` so it adds engineering detail in place. Preserve the Product Contract and requirement IDs. Reuse a complete plan. Split plans only for separate repositories or independent releases that need their own ownership or rollout. Link those plans to the same requirements and API contract.
- Put each unit's owner, dependencies, and acceptance checks in the plan. Record the API contract, access and data boundaries, and the checks and prerequisites required for release. Add checks for changed permission rules, tenant isolation, credentials, payments, or sensitive data. The lead owns core backend, API, data changes, and integration by default.
- For UI work, start one frontend worker and read [frontend and prototype approval](references/frontend.md). If the journey or visual design is unsettled, start the frontend worker during backend planning. Have it host clickable alternatives and get approval before work that depends on the choice. Use confirmed requirements for independent backend units. Keep units that depend on a pending design decision out of the implementation assignment until the user approves it.
- Start an attended ops worker when external setup needs a person or a provider action. Use [external setup](references/ops.md). Start preparation early if it blocks implementation or release. Record the responsible person, verification, and any user-owned step that must finish first.
- Add a worker only for a ready unit that can run independently and finish sooner after handoff and integration costs. Give it distinct files, an agreed contract, and a check the lead can run. Keep coupled work with its current owner. Size alone does not require another worker. Only the lead adds workers and integrates their changes. Delegate within the user's and host's permissions.
- If Herdr cannot start a frontend or ops worker, use an available host worker. If no separate worker is available, the lead handles that work in order and records the fallback. Keep the design approval and external action checks.

## 3. Implement and integrate

- The lead runs `/ce-work mode:return-to-caller` on its assigned work. When CE can dispatch a bounded unit to its assigned worker, use that route. Otherwise give each separate worker only its assigned units as the implementation input and the full plan as context. If a worker calls CE work, it uses `mode:return-to-caller`. Workers return changes and evidence to the lead. Only the lead starts release review and runs the PR workflow.
- Run independent units in parallel from a verified baseline. Use separate worktrees for concurrent writers. Give shared types, migrations, and generated code a named owner. Run dependent units in order. Use fixtures from the agreed API contract so frontend implementation can proceed while the backend builds the real API.
- Check each worker's changes and local results against its assignment. Integrate the intended changes and test the complete flow against the real backend. For separate repos, verify the exact pair of revisions and check the rollout order. Keep worker commit ancestry when the project's integration method allows it. Record the target base, head, changed files, and verification evidence. Include new files in the review input.

## 4. Capture learnings, audit, and review

- Check whether the work corrected a verified assumption or found a defect that future work may repeat. If it qualifies under `/ce-compound`, run that skill and verify any learning, test, or rule it adds before final audit and review. If a late finding qualifies, run it before the next final review or pass the candidate lesson to `ship-feature` for a separate change after merge. Record the compound result in the release handoff. Routine work needs no learning file.

- Run the quick `security-audit` on each final feature PR candidate. Pass the intended PR base and exact candidate. Add focused checks for the sensitive boundaries in the plan. Use full mode when the requested or release scope calls for a repo-wide audit. Record findings, scanner coverage, and untested areas. Keep secret values out of review inputs and reports.
- Also run a focused review of the same candidate with Cloudflare's security audit skill, installed as `cloudflare-security-audit`. Use its guidance mode and follow its execution safety rules. Use its full audit workflow only under the same conditions as full mode above. If the skill is unavailable, record the check as not run and tell the user. In this skill, "the audit" means both security checks.
- Run `herdr-code-review` after integration and local checks. Give the panel the complete candidate and the same security questions. The lead owns the separate audit. Follow the order of work in the [review method](../herdr-code-review/references/review-method.md): the secret scan first as a gate, then the panel and both security checks at the same time on the same candidate, then one round of fixes for all accepted findings. Use a fresh reviewer or the documented fallback. Keep any other project-required review or tests.
- Fix verified blockers. Pause publication for an open High or Critical audit finding or a missing required gate. Check the exact outgoing source and base against the review and audit evidence. Use the [publication gates](../ship-feature/SKILL.md#verify-the-candidate) for changes after review and for self-review coverage.
- Hand the exact candidate, audit and review evidence, verification results, feature artifacts, owned worktrees, and recorded grants to `/ship-feature`. Keep the agreed preview available until the user finishes review. Use the Herdr procedure to close eligible panel workers.

## Done when

The lead has verified each integrated candidate and passed the exact review and audit evidence to `ship-feature`. Report the PR and closeout state, any pending user steps, and the live preview if one is still needed.
