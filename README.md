# Matt's agent playbook

Build your first app with a coding agent. The playbook shows you what to ask the agent to do and which decisions are yours.

## Start here

1. Pick one supported coding tool below. Open a session with access to your project.
2. Give your agent the [setup prompt below](#setup-prompt-for-your-agent). Use the [step-by-step guide](docs/guides/build-with-agents.md) to choose a small first project and set it up.
3. If you want a ready-made starting point for a new web app, use the public [Agentic App Bootstrap](https://github.com/matthewliu/matt-agentic-app-bootstrap). It creates an app that runs on the web, iOS, and Android, and a Python server. It also gives agents an API, a way to use the app from code. Follow its [beginner guide](https://github.com/matthewliu/matt-agentic-app-bootstrap/blob/main/docs/beginner-guide.md). Use test data and try the app on your computer before you set up hosting.
4. To add a feature or a theme to that app, give your agent the [Agentic App Recipes](https://github.com/matthewliu/matt-agentic-app-recipes) catalog and name the recipe. Examples: sign-in with an email code, Stripe Checkout, AI chat, error reporting, and 20 themes.

Start with one agent. [Herdr](https://herdr.dev/) is optional. It gives the lead and independent research or review agents one workspace.

## Supported coding tools

A coding tool, also called a harness, gives the model access to your project and tools. Pick the model your account and tool support.

| Coding tool | Model family | Skill folder for a user install |
| --- | --- | --- |
| Claude Code | Claude | `~/.claude/skills/` |
| Codex | GPT | `~/.agents/skills/` |
| Grok Build CLI (`grok`) | Grok | `~/.agents/skills/` |
| Muse Code (`muse`) | Muse | `~/.agents/skills/` |
| Google Antigravity (`agy` in Herdr) | Gemini | `~/.gemini/config/skills/` |
| Cursor or Grok Build desktop | The models available in the app | `~/.cursor/skills/` |

Check the vendor's current model and plan list for your tool. [Grok Build skills](https://docs.grok.com/build/agents-window/skills) · [Muse Code skills](https://dev.meta.ai/docs/muse-code/extending) · [Antigravity skills](https://antigravity.google/docs/skills/) · [Gemini plans](https://antigravity.google/pricing/)

For [Grok Bot](https://docs.grok.com/grok-bot/overview), give the Bot the playbook URL and the skill you want it to use. For a private project, connect only the repository it needs. Ask it to read the skill and its linked files. If setup needs local commands, check which computer will run them and approve that access in the Bot. [Grok Bot skills](https://docs.grok.com/grok-bot/skills-routines-and-automations) · [Grok Bot computer access](https://docs.grok.com/grok-bot/approvals-security-and-privacy)

For another compatible tool, use its documented skill location or give the agent the readable `SKILL.md` path with its references. Install on the machine that runs the agent. Check discovery in that session because local, remote, and hosted sessions can use different files.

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

The installer sets up this playbook's skills and preserves unmanaged skills. To limit the install to one repository, run `bash scripts/install.sh --project /path/to/project`. Sign in through your coding tool. Have the agent verify skill discovery from the target project.

For optional personal defaults that run Herdr review after CE work and ask once about multi-model research:

```bash
python3 scripts/install-personal-herdr.py --check
python3 scripts/install-personal-herdr.py
```

This updates your account's global `AGENTS.md` and `CLAUDE.md` and saves backups. Teammates choose their own Herdr settings. Ask the agent to walk you through the tools and approval prompts. When you are ready, try Auto mode for a routine task. [Guide to Auto and YOLO modes](docs/guides/build-with-agents.md#go-from-a-walkthrough-to-autonomous-work)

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
- `simplify-audit`: find code that can go or can be simpler, challenge each finding, and rank fix groups. It reports only.
- `herdr-simplify-audit`: fresh models run the same simplify audit; other models challenge the findings, and the lead verifies them.
- [`ui-design-gate`](skills/ui-design-gate/SKILL.md) grounds a new UI surface or a redesign in real product references, builds it with Impeccable, and requires a detector and screenshot gate before the pull request. It works on web, iOS, and Android. [Inspiration sources](skills/ui-design-gate/references/inspiration-sources.md) lists Refero, Aura, Awesome DESIGN.md, Recent, landing.love, Awwwards, Codrops, 60fps, Spotted in Prod, Mobbin, Growth.Design, and six official design systems.
- `engineering-preferences`: plain English, readable PRs, scope, tests, and approval boundaries.

## Install the companion skills

Ask your coding agent to follow the current instructions for its tool. Start with [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin#install) for planning, implementation, and review. Add [Impeccable Design](https://github.com/pbakaus/impeccable#installation) for UI work. Add [Refero](https://doc.refero.design/skill/overview) to find design references from real products. The `refero-design` skill works alone. Its [MCP server](https://doc.refero.design/mcp/getting-started) searches real styles, screens, and flows, and needs a paid Refero plan. The skill calls itself the default design skill. Tell your agent to use Refero for research and Impeccable for mockups and polish. Use the tool-specific install when the publisher provides one. For skills that support a file-based install, follow your tool's import instructions and include the whole skill folder. For example, Muse Code accepts `muse skills install <skill-folder>`. Use a supported coding tool for any steps that require a missing plugin or hook.

### Let your agent set it up

Give this README and the beginner guide to a coding agent with terminal access on the machine where you plan to work. Ask it to summarize the setup, check your tools, run the installers you choose, and verify that the skills load. You can follow the guide yourself or let the agent run the commands. Complete sign-in and approve access when the tool asks. [Beginner guide and setup prompt](docs/guides/build-with-agents.md#1-give-this-prompt-to-your-setup-agent)

### Setup prompt for your agent

> Check this project and which coding tool and machine this session uses. Install the playbook skills here. Follow the official instructions above to install Compound Engineering and Impeccable Design for this tool. Keep my existing skills. Ask me to complete any sign-in or hook approval. Reload skills as needed. Show where you found `implement-feature`, `ce-plan`, and `impeccable`. Try a read-only planning or design task to verify the relevant skills load. Tell me which step needs a different tool if any pack is unavailable.

### Other sources

- [Diagram Design](https://github.com/cathrynlavery/diagram-design)
- [Refero](https://github.com/referodesign/refero_skill)
- [Emil Kowalski's skills](https://github.com/emilkowalski/skills) for motion and interaction polish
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
