# Matt's agent playbook

Build your first app with a coding agent. The playbook shows you what to ask the agent to do and which decisions are yours.

## Start here

1. Pick one coding agent you can run on your computer. Claude Code, Codex, and Google Antigravity are options. If you choose Antigravity, follow [Google's setup guide](https://antigravity.google/docs/getting-started/).
2. Give your agent the [step-by-step guide](docs/guides/build-with-agents.md) and its [setup prompt](docs/guides/build-with-agents.md#1-give-this-prompt-to-your-setup-agent). Ask it to explain each step and help you choose a small first project.
3. If you want a ready-made starting point for a new web app, use the public [Agentic App Bootstrap](https://github.com/matthewliu/matt-agentic-app-bootstrap). It creates a React web app and a Python server. It also gives agents an API, a way to use the app from code. Follow its [beginner guide](https://github.com/matthewliu/matt-agentic-app-bootstrap/blob/main/docs/beginner-guide.md). Use test data and try the app on your computer before you set up hosting.

Start with one agent. [Herdr](https://herdr.dev/) is optional. It gives you one workspace for a lead agent and additional agents that can research or review the same work independently. The Herdr workflow uses the Google Antigravity terminal command, `agy`, for Gemini. Check [Google's model and plan list](https://antigravity.google/pricing/) to see which Gemini 4 models you can use.

## Typical Herdr workflow

![Open Herdr and choose a lead. Research the feature, confirm the requirements, implement with optional helpers, then review the change and open a GitHub pull request.](docs/guides/assets/idea-to-release.svg)

A pull request shows you the proposed changes before they go into the main version of your app. For UI work, try clickable options, give feedback, and approve one version. The team compares the finished flow with that version after it connects to the real API. [Follow the workflow in the guide](docs/guides/build-with-agents.md#11-use-this-development-sequence).

## Install

A skill is a set of instructions your agent can reuse. Ask your agent to check what is already installed and explain the dry-run output before it runs the installer. Use your own accounts and directories. Do not install from a search advertisement or an unrelated package with the same name.

```bash
git clone https://github.com/matthewliu/matt-agent-playbook.git
cd matt-agent-playbook
bash scripts/install.sh --dry-run
bash scripts/install.sh
```

The installer manages Claude Code, Codex-compatible, and Cursor skill locations. It does not authenticate models, install upstream skill packs, or modify global instruction files automatically. Read the output and check each intended tool can discover the skills. Preserve existing unmanaged skills.

For optional personal defaults that run Herdr review after CE work and ask once about multi-model research:

```bash
python3 scripts/install-personal-herdr.py --check
python3 scripts/install-personal-herdr.py
```

This changes the current account's global `AGENTS.md` and `CLAUDE.md`, with backups. It does not enable Herdr for teammates. The public starter uses guarded worker permissions. Choose unattended mode only after you understand its authority. Instructions are not an enforced sandbox.

## Included skills

- [`implement-feature`](skills/implement-feature/SKILL.md) plans, builds, and reviews an approved feature. [See the clickable prototype workflow](skills/implement-feature/references/frontend.md).
- [`ship-feature`](skills/ship-feature/SKILL.md) opens the reviewed pull request, waits for checks, and handles an authorized merge, archive, and cleanup.
- `herdr-research`: fresh models research the same question; the lead verifies and synthesizes.
- `herdr-code-review`: fresh models review the same completed change; the lead verifies findings.
- `feature-research`: cited research for a decision.
- `research-synthesis`: compare existing reports and defend a recommendation.
- `product-spec`: clarify product requirements before planning.
- `architecture-review`: examine design boundaries, migrations, and failure modes.
- `security-audit`: review security findings and report coverage limits.
- `engineering-preferences`: plain English, readable PRs, scope, tests, and approval boundaries.

## Install these from their own sources

- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin)
- [Impeccable](https://github.com/pbakaus/impeccable)
- [Diagram Design](https://github.com/cathrynlavery/diagram-design)
- [Cloudflare security audit](https://github.com/cloudflare/security-audit-skill)
- [Herdr](https://herdr.dev/)

Follow the runbook for browser extensions, authentication, optional Tailscale and VPS setup, and deployment. Resolve the two `security-audit` skill names before installing both. Do not overwrite an existing skill silently.

## Verify changes

```bash
bash scripts/validate.sh
bash scripts/test-install.sh
python3 scripts/test-personal-herdr.py
```

Validation needs Python 3 and shellcheck. There is no compiled application build. Before the first public release, gitleaks found no credential matches in the selected files. Semgrep reported no findings but could not fully parse part of `scripts/install.sh`; shellcheck and the installer behavior tests passed. The source copy has no imported Git history. This was a focused publication check, not a full security audit. These checks do not prove a skill or dependency safe. Read `AGENTS.md` before editing. `CLAUDE.md` points to that canonical file.

## Updates and license

This repository is a curated public snapshot. Anyone can read, clone, or fork it. A fork is your own copy on GitHub. Maintainers control which changes go into this repository. The snapshot excludes private research, credentials, machine settings, conversations, and private Git history.

Save local changes before updating. Compare new releases rather than overwriting your custom rules. Install and authenticate separately on every host that runs agents. Model usage, hosting, and other services can cost money.

The original contents in this repository use the [MIT License](LICENSE). Linked tools keep their own licenses and terms. This repository does not grant access to anyone's paid accounts or private systems.
