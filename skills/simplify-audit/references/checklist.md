# Simplify audit checklist

Every finder uses the complete checklist. Do not assign one category to one agent. Category J is the one exception: the lead checks work records once, from repository facts. A finding needs evidence from the code, not a matching name or a guess.

## Categories

### A. Dead and legacy code

- Functions, classes, exports, routes, files, or config keys that nothing uses.
- Support for an old version, client, or format that no caller still sends.
- Feature flags that are always on or always off.
- Commented-out code.
- Shims and adapters left after a migration finished.

### B. Layers that do nothing

- A wrapper that only forwards its arguments to one other function.
- An interface, factory, or base class with one implementation and no planned second one.
- A setting or option that has only one value in every caller and every config file.
- Re-exports that exist only to rename a symbol.

### C. Duplication and inconsistency

- The same logic in two or more places, including near copies with small edits.
- Two or more ways to do the same job in one repo: HTTP clients, date handling, error shapes, logging, or config loading.
- Different names for one concept, or one name for two concepts.
- Web and native platform files that copy shared logic instead of importing it.

### D. One-off special cases

- A long `if`/`elif`/`else` or `switch` chain on a type, string, or ID that a lookup table or a map would replace.
- A branch for one customer, one environment, one record, or one test.
- The same literal string or number repeated in several places with one meaning.
- A boolean parameter that makes one function do two different jobs.

### E. Checks for cases that cannot happen

- Validation that repeats a check the caller or the type system already guarantees.
- A `try`/`except` or `try`/`catch` that only re-raises the same error, or that hides an error the caller must see.
- Null or empty checks on values that cannot be null or empty at that point.

Never mark a security check, an authorization check, or input validation at a trust boundary as needless. Report a doubt about one as a high-risk finding.

### F. Comments and docs

- A comment that repeats what the next line says.
- A comment or docstring that contradicts the code.
- Docs that describe a removed option or command.

### G. Tests

- A test that cannot fail: it asserts nothing, asserts a constant, or checks the mock instead of the code.
- A test that duplicates another test: the same setup, input, branch, and assertions.
- A test that sleeps for a fixed time to wait for work.

`tests` and `both` modes add the [test rules](#test-rules).

### H. Code that bypasses the design system

These checks compare code with the project's design sources. They do not judge taste or visual design.

Locate the design sources first:

1. Read `DESIGN.md`. Use the token source that it or the repo instructions name.
2. If there is none, look for one central token file, theme object, or Tailwind theme config.
3. In a monorepo with more than one design system, check each UI file against the nearest `DESIGN.md` and token source. Record that source on each finding.
4. If no design source exists, skip the token checks and record the gap. Still check for duplicate components. Do not create `DESIGN.md` during the audit.

Findings:

- A raw color, spacing, font, font size, radius, shadow, z-index, or motion value outside the token source, where a token exists for it.
- An inline style or one-off class string with a fixed value that repeats or bypasses a token.
- Two or more components that do the same job, such as several buttons, cards, or modals with small differences.
- A screen that builds its own button, input, or dialog when the shared component kit has one.
- Code that breaks a rule that `DESIGN.md` states, such as a required token or component for a purpose.
- A token that nothing uses, or two tokens with the same value and meaning.

When the raw value equals a token, the fix keeps the look the same. When it is only close to a token, the fix changes the look. Mark that finding as a visual change.

Match the token by purpose as well as value. The token's name or its purpose in `DESIGN.md` must fit the element. A value-only match is unverified until the purpose fits.

These are not findings:

- Values inside the token source, theme definitions, and generated style files.
- A style value computed from data at run time, such as a progress bar width.
- Brand values that a provider requires, such as the Sign in with Google and Sign in with Apple button colors.
- Values that a third-party embed or platform API requires.

### I. Bugs found on the way

Record a real defect as a bug with its trigger, consequence, and evidence. Do not count it as a simplification. Do not fix it.

### J. Inactive work records

Old research reports, specs, plans, and reviews stay in the working folders after the work ends. Future agents then read them as current context. This category finds records to move to the archive folder. It never deletes a record.

The lead runs this check once, in the baseline step. It works from repository facts, not from a full read of every record. Finders do not repeat it.

- Records to check: each feature folder under `<work-root>`, legacy folders such as `docs/plans`, `docs/specs`, and `docs/research`, and any record folder that `AGENTS.md` or `CLAUDE.md` names. Leave out this run's own output folder and the archive folder.
- The archive folder: use the folder that the repo's `AGENTS.md` or `CLAUDE.md` names, such as `specs/archive/`. Otherwise use `docs/archive/`. Keep each record at `<archive folder>/<record-folder-name>/` with its inner paths, so its relative links stay valid.
- A record is active when any of these is true:
  - An open pull request or a branch with a live worktree names it or changes it.
  - An active task list, such as `TASKS.md`, names it.
  - Code, tests, configuration, `AGENTS.md`, `README.md`, or another active record cites its path.
  - It has a commit in the last 7 days.
  - Its own status line says that the work is in progress or waiting.
- A record is inactive when none of those is true and its work is finished, merged, or dropped. Give the evidence for each fact.
- A record that is only partly clear is a decision for the user. List it with the facts found. Do not propose to move it.
- An active contract, a runbook, or a record that something cites stays at its path. Propose the move only together with the change that updates every citation.
- Check the audience of the archive folder. A record must not move into a folder that a public site or mirror publishes.

Each inactive record is one finding of kind `archive`. Its win is the files and lines that leave the working folders. Its risk is low unless something cites it.

## Always excluded

- Generated files, vendored dependencies, lockfiles, and build output.
- Applied database migrations. They are history. A later migration makes a change.
- Fixtures that copy an external payload or a provider's documented format.
- Code that the repo's docs keep for compatibility, unless the docs give an end date that has passed.
- Secret classes. Do not read them:
  - Environment files such as `.env` and `.env.local`. Read a template such as `.env.example` only after a local pattern check finds no credential-shaped value in it.
  - Key and certificate files such as `*.pem`, `*.key`, `*.p12`, keystores, and agent key files.
  - Credential files such as service account JSON files and `credentials.json`.
  - Files that hold real customer or personal data.

## Defense checks

The defender tries to prove the proposed change wrong. Ask the question that fits the kind of finding:

- **Removal**: does anything use this code? One real use refutes the finding.
- **Simplification**: would the simpler form break a caller, a behavior, a side effect, or a requirement? A real use does not refute it. Both copies of duplicated logic have callers. The question is whether one shared form keeps every caller's behavior.
- **Test trim or delete**: does the test check an assertion, branch, platform, or past defect that no other test checks?

Check these sources:

- Config files, environment templates, and deploy files such as `render.yaml`, Dockerfiles, and CI workflows.
- Build scripts: Makefiles, bundler configs such as `vite.config`, code generation scripts, and scripts in `package.json` or `pyproject.toml`.
- Entry points: CLI commands, route tables, MCP tools, cron jobs, and webhooks.
- Dynamic use: `getattr`, `importlib`, string-based registries, reflection, plugin discovery, and file-name conventions.
- Public names: API `operation_id` values, exported package symbols, documented commands, and file formats.
- Platform variants, such as `.web.tsx` and `.native.tsx` files, and code paths for each host or OS.
- Consumers outside the repo: apps that install or copy this code, other repos, and published packages. Code in a recipe or template catalog can look unused in the catalog and still run in every app that installed it.
- Tests, docs, and guides that pin or promise the behavior.
- History: `git log -S <symbol>` and the pull request that added the code.
- Provider rules for brand values, and requirements in `DESIGN.md`.

Some uses do not prove a need:

- A test is the only caller. This refutes the finding only if the test guards a reported defect or a public behavior.
- An old guide mentions the code. This refutes it only if a current requirement or owner still needs it.

## Risk

| Risk | Meaning |
|------|---------|
| Low | A local change. A removal of code that the defense found unused, with no public name or outside consumer. A comment-only change. A simplification that tests cover. |
| Medium | Several modules or a shared component change. Tests cover the changed behavior only in part. A consumer is unverified. |
| High | The change touches authentication, authorization, billing, migrations, data deletion, a public API or file format, or a security check. Or live behavior changes and no test covers it. |

Use the highest row that applies. A simplification with no guard test is high risk until its group adds the test. Then use the row that fits.

## Test rules

Give each test one primary label: the first row in this table that applies. Record flaky and slow as extra flags when they apply too. The audit only recommends. The user approves the list.

| Primary label | Meaning | Recommendation |
|---------------|---------|----------------|
| Failing | It failed in all 10 runs. | Report it as a failing baseline or a bug. |
| Good | A CI failure links to a real defect, fix, or revert, or the test guards a reported bug. | Keep. Fix the cause if it is flagged flaky. |
| Cannot fail | See category G. | Delete, or rewrite it to test the code. The defense decides which. |
| Duplicate | Another test has the same setup, input, branch, and assertions. | Delete all copies but one. Name the copy that stays. |
| Fixed wait | It sleeps for a fixed time to wait for work. | Rewrite it to wait for a condition. |
| Flaky | It failed in some runs and passed in others. | Delete it if the defense shows that another test covers it. Otherwise fix the cause. |
| Slow | It takes more than five times the median duration of the tests in the same file. | Trim its setup, or move it to a slower suite. |
| Keep | None of the above. | Keep. |

After the defense, record one final recommendation for each test: keep, fix the cause, rewrite, trim, or delete. Only trims and deletes go in the test purge group. A rewrite or a cause fix is a simplification group.

A skipped test has no result for that run. Record it as skipped, not as passed.

If the 30-day CI history was not available, no test can be labelled good from history. Mark every delete recommendation as unverified. Do not put it on the approved list without the user's explicit choice.
