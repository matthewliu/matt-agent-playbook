# Simplify audit reports

Use these structures. Omit a section only when it has nothing to report. Keep the executive summary in the full report.

## Full report

The single-agent audit and the Herdr lead write this report.

```markdown
# Simplify audit: <scope name>

Artifact: simplify-audit · Repo: <repo> · Scope: <folders, or whole repo> · Mode: <code, tests, or both>
Source state: <commit SHA, branch, and uncommitted file digests>
Inventory: <file count> files, list digest <SHA-256>
Authoring model: <display name and version> (<exact model ID, when available>)
Date: <YYYY-MM-DD> · Rounds: <n>, stopped because <two complete rounds in a row added no new surviving finding, or the round limit>
· Work folder: <only when the repo overrides docs/work: the folder and the file that sets it>

## Executive summary

<Two to four sentences: how much can go, where most of it is, and the main risk.>

- Findings that stand: <n> (<n> refuted, <n> unverified)
- Estimated net lines removed: <n> of <baseline total>, plus <n> branches removed
- Fix groups: <n>, of which <n> need the user's approval
- Bugs found: <n>

Recommended first pull requests:

1. <Group ID and theme>: <win>, <risk>
2. ...

## Baseline

| Measure | Value |
|---------|-------|
| Tests | <passed, failed, skipped, duration, and tests excluded by the command rules> |
| Lint | <result> |
| Lines of code | <per language, and the tool or method used> |
| CI wall time | <median of the last 10 runs, or "not available"> |

## Fix groups

| Group | Type | Theme | Findings | Win | Risk | Approval | Guard tests or removal checks |
|-------|------|-------|----------|-----|------|----------|-------------------------------|
| G-01 | Removal | <theme> | F-003, F-007 | -120 lines | Low | No | <build, suite, and entry-point checks> |

## Findings

### F-001 <short title>

- Category and kind: <category>, <removal, simplification, test trim or delete, or archive>
- Locations: `<path:line>`, ...
- Evidence: <the code and why it is not needed or can be simpler>
- Proposed change: <one or two sentences>
- Win: <net lines, branches removed, files touched>
- Risk: <low, medium, or high, and why>
- Defense: <stands, or unverified with the check or consumer that could not be read>

## Refuted findings

| Finding | What the change would break |
|---------|-----------------------------|
| F-004 | <the use, behavior, or requirement the defender found> |

## Bugs found

### B-001 <short title>

- Location: `<path:line>`
- Trigger: <input or state>
- Consequence: <what goes wrong>
- Evidence: <code or test>

## Test results

<Only in tests or both mode: the 10-run results, the label and recommendation for each test that is not "keep", good tests from CI history, and the expected time saved with its method.>

## Coverage and limits

<Files not read in full and why, commands not run and why, checks and consumers that could not be checked, missing tools, and source changes during the audit.>

## Next steps

The user chooses fix groups. Each chosen group goes to `implement-feature` as one pull request with before and after numbers.
```

## Finder report

A `herdr-simplify-audit` finder writes this shorter report. It has no defense, ranking, or fix groups.

```markdown
# Simplify audit findings: <scope name>

Artifact: simplify-audit-finder · Round: <n> · Source state: <commit SHA and digests>
Inventory digest: <SHA-256> · Model: <display name and version>

## Findings

<One entry per finding, as in the full report, without the Defense line.>

## Test labels

<Only in tests or both mode: the label and recommendation for each test that is not "keep".>

## Bugs found

## Read record

<Counts of files read in full, partly read, and not read, and each file not read in full with the reason.>

## Limits
```

## Defense report

A `herdr-simplify-audit` defender writes this report.

```markdown
# Simplify audit defense: <scope name>

Artifact: simplify-defense · Round: <n> · Source state: <commit SHA and digests>
Defender list for this round: <path and SHA-256> · Model: <display name and version>

| Finding | Result | Evidence or missing check |
|---------|--------|---------------------------|
| M-001 | Refuted | <path:line or command result> |
| M-002 | Stands | <checks run> |
| M-003 | Unverified | <the check or consumer that could not be read> |

## Limits
```
