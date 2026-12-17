# Archive and cleanup

## Inventory before merge

Use only this run's recorded feature paths and worktrees. List completed specs, plans, research, and any linked files they need. Note open requirements, other PRs that still use the files, local-only records, and previews. Keep active materials where they are. Retain research sources and links. Keep raw reviews, credentials, and private run records in their intended private storage.

Record each worktree's host, resolved path, expected branch or detached state, and expected tip. Check for other agents or processes before adding it to the removal list. Treat old worktrees from other runs as a separate cleanup request. Approval to close this run does not authorize removing those worktrees.

## Archive after merge

1. Verify that the feature merged, archiving is authorized, and the material is complete. Move only the approved files into the repository's archive, normally `docs/archive/<feature-slug>/`. Resolve every source and destination within the approved storage boundary. Preserve paths within the feature folder when they keep relative links valid. Keep the archive out of normal plan discovery.
2. Verify the audience of the destination and every publish or mirror path. Private material needs a private repository or an approved private archive. If the repository has a public mirror, verify with a sync check that private archive content stays out before moving it. If you cannot verify a safe destination, retain the originals and report the blocker.
3. Compare existing archived files before resuming. Verify identical content and required link targets. Keep the originals if a destination conflicts. Never overwrite a different archive file.
4. For files approved for Git, commit the archive change on a branch from the merged target. Open an archive PR if changes still need to reach the target. Use the same repository gates. Merge that PR only when the grant covers it. Do not run feature closeout recursively for an archive-only PR. Verify the archived copy is on the target or in separately approved durable storage before removing a worktree that holds the only other copy. A pending archive PR can leave cleanup pending.

## Remove eligible worktrees

Confirm removal is authorized. Use only the recorded host and a retained checkout on that host. Confirm the worktree has no live terminal, preview, server, or dependent work. Recheck the run record and live processes immediately before removal. When a dependency or ownership is uncertain, keep the worktree. Preserve the primary checkout, protected branches, and any worktree created by another run.

Run the bundled read-only check for each candidate just before invoking Git. Pass the fetched remote-tracking target ref and the forge-verified feature and merge commits. In this example, replace the capitalized values with evidence from the run.

```bash
python3 SKILL_DIR/scripts/check_worktree.py WORKTREE EXPECTED_REF EXPECTED_SHA \
  MERGED_PR_HEAD MERGE_COMMIT refs/remotes/origin/main
```

Run it from a retained checkout, outside the candidate. Use a full ref such as `refs/heads/feat/example`, or `detached`. Full commit SHAs are required. The check keeps branches whose tips are outside both the merged PR head and the fetched target. Cherry-picking a worker commit can leave its original tip outside both. Verify the forge's merge record, permissions, and live dependencies separately.

The check keeps worktrees with changes or ignored files. If an ignored entry is a confirmed disposable build output for this run, pass its exact path relative to the worktree with `--discard-ignored`. Repeat the flag for each approved entry. Include the trailing slash printed by Git for a directory. Keep local secrets, databases, reports, and anything uncertain. The check keeps worktrees with ignored environment files, nested checkouts inside allowed directories, or index entries that can hide local edits. It still needs you to verify that each allowed path is disposable. Git can delete ignored files during normal worktree removal.

If the check passes, run `git worktree remove -- WORKTREE` on the exact checked path with no force. Verify the path and registration are gone. If the path is already gone and Git no longer lists it, record it as removed. Preserve branches unless the user also authorized branch deletion.
