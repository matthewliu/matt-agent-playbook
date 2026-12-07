# Merge and release

Proceed with publication when the audit, local checks, and required reviews cover the exact outgoing base and head. Verify file bytes if the evidence predates the commit. Record the final head in the evidence. Verify the current PR head again before merge.

- For a change to behavior, data, permissions, dependencies, configuration, or integration, run independent review and the quick audit again on the changed candidate. For an isolated editorial change, verify the changed lines and record a focused independent follow-up where the project requires it. Record the audit result for the new head. Preserve earlier evidence for unchanged lines only when the base and applicable checks still match.
- If the available result is a self-review, label it clearly and follow the project's independent review rules. Open or update a PR for manual review only when those rules allow it. Auto-merge requires independent review of the exact head.

- In manual mode, leave the PR open and give the user its URL and the remaining review items.
- For an authorized auto-merge run, check the PR, target branch, expected head, required approvals and checks, and the review and audit for that head. Use the repository's supported merge method or queue. Preserve branch rules and approvals.
- Arm deferred auto-merge only after verifying a named, protected check that requires independent review and audit evidence for each head SHA. Record the check and its result for the current head. Otherwise wait for checks and use an immediate merge with the forge's expected-head guard. If the forge has no such guard, leave the PR for manual merge. If the head drifts while auto-merge is armed, disarm where possible and verify the PR state. Refresh the evidence for the new head before retrying.
- Check whether a merge triggers a deployment. Obtain the applicable release authority before triggering it. For an authorized manual deployment, use the merged main-branch revision and check the agreed health criteria.

Report the verified PR state, the resulting commit when merged, and any remaining ops or rollback steps.
