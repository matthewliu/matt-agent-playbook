---
name: implement-feature
description: "When the user asks to implement a feature through CE planning and work, with optional frontend and ops workers, a security audit, independent review, and a pull request."
---

# Implement feature

Keep the current agent as lead. The lead owns the plan, worker assignments, integration, verification, and publication. Use Compound Engineering for planning, implementation, and pull requests. Use Impeccable for frontend design. Use the installed version of each skill and follow its supported inputs.

## 1. Confirm scope and merge intent

- Start from a confirmed request, approved spec, or implementation-ready CE plan. Use `product-spec` when material product behavior needs a decision. Use research as evidence for planning.
- Ask once at kickoff if merge intent is open. Offer manual review before merge or auto-merge after the agreed checks pass. Honor an answer already provided. If the run is unattended and has no merge grant, leave the PR open for manual review. Record the grant and its repository and branch scope. Merge and deploy have separate authority.
- Verify which tools the lead and potential workers can use. Any supported harness can lead. Determine whether the project requires specific review coverage. Read the [shared Herdr worker procedure](../herdr-research/references/worker-lifecycle.md) when using Herdr. Apply the review skill's fallback when Herdr or part of the roster is unavailable.
- Keep a private run record when work spans agents or sessions. Record plan paths, revisions, task owners, dependencies, approvals, preview URLs, and result paths. Give each live worker its assigned units, file scope, verification, and the lead's reply address. Reconcile the record and live state before retrying a launch or an external action.

## 2. Plan and start workers

- Build or reuse a CE implementation plan. The lead decides whether to use one or two plans and records why. Default to one when the change ships together and has shared acceptance checks. Use two when separate repos or independently released changes need separate ownership, verification, or rollout. Link both to the same feature requirements and versioned contract. Record dependency order and the combined verification.
- Identify access and data boundaries in the plan. Add checks for changes to permission rules, tenant isolation, credentials, payments, or sensitive data. Define what evidence the lead needs before publication.
- For UI work, start one frontend worker and read [frontend and prototype approval](references/frontend.md). If the design is unsettled, start the frontend worker during backend planning. Use confirmed requirements for independent backend units. Keep units that depend on a pending design decision out of the implementation assignment until the user approves it.
- Queue an ops worker when external setup needs a person or an account change. Use [external setup](references/ops.md). Start preparation early if the result blocks implementation or release.
- If Herdr cannot start a frontend or ops worker, use an available host worker. If no separate worker is available, the lead handles the work in order. Keep the design approval and external action checks.

## 3. Implement and integrate

- The lead runs `/ce-work mode:return-to-caller` for each applicable plan. Dispatch bounded plan units through CE when it supports the chosen worker. A separately launched frontend agent uses Impeccable for design and works from its own CE assignment. If it calls CE work, require `mode:return-to-caller` and pass only its assignment as implementation input. Keep the full plan as context. Worker completion returns to the lead for integration. Only the lead launches the release review, pushes branches, and opens PRs.
- Run independent units in parallel from a verified baseline. Use separate worktrees for concurrent writers. Give shared types, migrations, and generated code a named owner. Run dependent units in order. Use fixtures from the agreed API contract so frontend implementation can proceed while the backend builds the real API.
- Check each worker's changes and local results against its assignment. Integrate the intended changes and test the complete flow against the real backend. For separate repos, verify the exact pair of revisions and check the rollout order. Record the target base, head, changed files, and verification evidence. Include new files in the review input.

## 4. Audit, review, and open the PR

- Run the quick `security-audit` on each final feature PR candidate. Pass the intended PR base and exact candidate. Add focused checks for the sensitive boundaries in the plan. Use full mode when the requested or release scope calls for a repo-wide audit. Record findings, scanner coverage, and untested areas. Keep secret values out of review inputs and reports.
- Also run a focused review of the same candidate with Cloudflare's security audit skill, installed as `cloudflare-security-audit`. Use its guidance mode and follow its execution safety rules. Use its full audit workflow only under the same conditions as full mode above. If the skill is unavailable, record the check as not run and tell the user. In this skill, "the audit" means both security checks.
- Run `herdr-code-review` after integration and local checks. Give the panel the complete candidate and the same security questions. The lead owns the separate audit. Use a fresh reviewer or the documented fallback. Keep any other project-required review or tests.
- Fix verified blockers. Pause publication for an open High or Critical audit finding or a missing required gate. Check the exact outgoing source and base against the review and audit evidence. Use the rules in [merge and release](references/release.md) for changes after review and for self-review coverage.
- When the gates pass, use `/ce-commit-push-pr branding:off babysit:off` to push and open or update the PR. Exclude private reports, run records, and pre-existing work. Verify the outgoing commit contains only the reviewed files. Include a safe summary of the plan, audit, coverage, tests, preview evidence, and remaining decisions. Find an existing PR before retrying. Observe checks and feedback without authoring changes. Route authorized fixes back through local verification, review, and audit before the next push.
- Follow the release decision in [merge and release](references/release.md). Keep the agreed preview available until the user finishes review. Close only eligible panel workers under the Herdr procedure.

## Done when

The lead has verified each integrated candidate and recorded the audit and review for its exact source state. The lead has opened or updated the authorized PRs, reported the merge state, and given the user any needed external steps or live preview. If a gate blocks publication, report its evidence and preserve the completed work.
