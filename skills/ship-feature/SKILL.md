---
name: ship-feature
description: "Publish a reviewed feature PR, wait for checks and merge when authorized, then archive the feature's records and remove eligible worktrees. Also resume closeout for an existing PR."
---

# Ship feature

Use this after independent review or to resume a known PR. The lead owns publication. Read the project's rules, the exact feature scope and revisions, the local checks, the review and audit, and the run record. Establish the repository, target branch, and PR number if one already exists. Keep closeout evidence in private storage outside any worktree scheduled for removal. Never select a PR or feature from the current folder name alone.

## Resolve authority

- Check the user's grants for publishing the PR, merging, any deployment the merge triggers, archiving, and removing worktrees. Scope the grants to the run and repository. Use grants already given for the named actions. Resolve merge intent before work starts when invoked by `implement-feature`.
- Ask once if merge intent is open in an attended run. Offer manual review or merge after the agreed checks. If no merge grant is available, leave the PR open for manual review. Verify merge permission separately from deployment permission.
- If a PR already exists, read its live state first. An open PR can proceed to the applicable gates. If the PR is merged, verify the merged head and target from the forge before resuming closeout. If the PR closed without merging, preserve the artifacts and worktrees. Report where the run stopped.

## Verify the candidate

- Require local checks and the project's review and audit evidence for the exact outgoing base and head. If evidence predates the commit, compare the full reviewed files with the outgoing commit and record its SHA. A self-review satisfies only the project's rules for a manual PR. Automated merge requires independent review of the exact head.
- If the candidate changes after review, rerun the relevant verification and the audit on the new candidate. Rerun independent review for changes to behavior, data, permissions, dependencies, configuration, or integration. For isolated editorial edits, verify the edited lines and record any independent follow-up the project requires. Keep earlier evidence only for unchanged lines when the base and checks still match.
- Resolve required gates and blocking findings before publication. Check for a lesson worth keeping on each feature PR. Use `/ce-compound` for a verified lesson that can prevent a repeat and that the lead has not already recorded. If it changes the candidate, verify and review the resulting changes before publication. If the PR has merged, use a separate change for the lesson. Skip routine work with no qualifying lesson.

## Publish and merge

1. Read [archive and cleanup](references/closeout.md). Record the exact feature artifacts and run-owned worktrees that are candidates for closeout. Before merge, give the user a summary of the planned moves and any blocked cleanup. Keep private paths and reports out of the PR body. UI screenshots that `ui-design-gate` links by commit SHA stay in the PR body.
2. For an authorized unpublished candidate, use `/ce-commit-push-pr branding:off babysit:off`. Find the existing PR before retrying publication. Exclude unrelated changes, private reports, and run records. Verify the outgoing commit contains only the reviewed changes. Include the relevant plan, checks, audit and review coverage, preview, and remaining decisions. For an existing PR, observe checks and feedback on its current head. Route authorized fixes back through implementation and review before republishing.
3. For an authorized merge, verify the ready PR's base, head, approvals, and applicable CI checks on the forge. Require a named set of checks from branch rules or the repository's agreed CI configuration. Verify that each accepted check completed successfully for this PR candidate. Wait for pending checks. Treat missing or failed evidence as a blocker. Verify any ops prerequisite that must finish before merge or an automatic deployment. Confirm authority for any deployment that merge will trigger.
4. Wait for CI and use the forge's expected-head guard, such as GitHub's `gh pr merge --match-head-commit SHA` with the repository's allowed merge method. Recheck the base, head, checks, and approvals immediately before the call. The head guard does not pin the base. If a project requires the base to be pinned through merge, use its required up-to-date check or protected merge queue. Use a queue or deferred auto-merge only when a protected check enforces independent review and audit for each candidate head against the applicable base. If new commits invalidate queued or deferred approval, disarm it where possible and verify the PR state. Preserve branch requirements. If the merge path lacks the required guard, leave the PR open for manual review.
5. Check the forge for the final state, including after a timeout or a queued merge. Continue to archive and cleanup only after the forge confirms the reviewed head merged into the intended branch. Fetch the target and verify the resulting merge commit is in it. A green PR, a closed PR, or an enabled auto-merge setting cannot start cleanup.

## Closeout and report

Follow [archive and cleanup](references/closeout.md) using the verified merge record. Preserve active previews until their owner confirms they can stop. Run an authorized manual deployment from the merged main-branch revision only. Report the PR state, merge commit if available, archive location and status, each worktree removed or retained, and any remaining release or ops step. A rerun resumes verified steps and reports blocked steps without duplicating work.
