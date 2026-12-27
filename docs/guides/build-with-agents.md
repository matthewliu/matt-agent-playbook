# Build your first app with a small team of agents

Give this guide and the [setup prompt](#1-give-this-prompt-to-your-setup-agent) to a coding agent that can work on your computer. The agent can explain each step as you go. Start with one agent and one small project.

**Last checked: 10 November 2026.** Product names, plans, commands, and access rules can change. The setup agent must check the current official instructions before it installs anything. This guide describes a workflow. It does not certify these tools as secure.

## Explain it like I'm five: how software gets built

Building an app is like opening a restaurant. Imagine you want to serve people who have 20 minutes for lunch. You need to decide what to serve, how orders reach the kitchen, and how to tell whether guests can get lunch in time.

1. **Find out what people want.** Watch how people order lunch nearby. Ask where they lose time and what they wish they could get. In app development, this is **research**.
2. **Choose the first menu.** Start with three dishes and counter pickup. Put delivery on the list to consider later. The **product spec** describes what guests should be able to do and what the first version includes.
3. **Plan how it will work.** Decide where people order, where they collect food, and how the kitchen tells the counter when a dish sells out. You can try a mock counter before you build it. The **engineering plan** assigns the work, puts it in order, and states how to check it.
4. **Build the parts and connect them.** One team sets up the counter while another prepares the kitchen. Both agree on what an order slip must say. In an app, agents can build the screens and server in parallel once they agree on the **API**, the rules for requests and replies.
5. **Try it before opening.** Ask someone to order a meal. Check that the kitchen gets the right order and the guest can tell when it is ready. Try ordering a sold-out dish too. In an app, **testing** checks what happens and **code review** has a fresh reviewer inspect the changes.
6. **Decide when to open.** Check the results, approve the changes, and watch how the first lunch service goes. In software, **merge** adds the approved changes to the main version. **Deploy** makes that version available to users.

| Restaurant | App | Example in this guide |
| --- | --- | --- |
| Menu and counter | **Frontend**. The screens people use to view options and take action. | A React page that shows your account balances. |
| Kitchen | **Backend**. The server code that checks the rules and carries out each request. | A Python server that checks and saves a balance. |
| Order slip | **API**. The agreed format for a request and its reply. | The screen sends a balance update. The server confirms the save. |
| Order book | **Database**. The records the app needs to keep. | PostgreSQL stores balances with their dates. |
| Storage room | **File storage**. Space for large files such as photos and videos. | An app can use file storage for an account statement that a person uploads. |
| Building and street address | **Hosting** runs the app. A **domain** is the name people use to reach it. | Render runs the app. People open it at a name like `balances.example.com`. |

You own the decisions. Choose what to serve first, what counts as a good test, and when people can use the app.

This guide shows **one way to build an app**. Use the playbook skills with any stack that fits your project. Matthew prefers Python, FastAPI, and React. Agentic App Bootstrap sets up that web stack. [Stack choices](#matthews-usual-stack) · [Agentic App Bootstrap](https://github.com/matthewliu/matt-agentic-app-bootstrap)

## Skill libraries at a glance

A **skill** is a reusable set of instructions for an agent. These libraries give agents the steps above as commands. Section 8 explains how to install them.

| Library | What it does | Where it fits |
| --- | --- | --- |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) | Plans, builds, reviews, and ships code. Commands include `/ce-brainstorm`, `/ce-plan`, `/ce-work`, `/ce-code-review`, and `/ce-commit-push-pr`. | Plan, build, review |
| [Impeccable](https://github.com/pbakaus/impeccable) | Design. Makes mockup directions for you to choose from before code. After the build, `audit`, `polish`, and `delight` clean up the interface. | Scope, build, review |
| [Refero](https://doc.refero.design/skill/overview) | Design research. Finds styles, screens, and flows from real products before you design. The skill works alone. Its MCP server needs a paid Refero plan. Use it for references, and use Impeccable for mockups and polish. | Scope |
| [Matthew's public skills](https://github.com/matthewliu/matt-agent-playbook) | `/herdr-research`, `/herdr-code-review`, `/feature-research`, `/research-synthesis`, `/product-spec`, `/architecture-review`, `/security-audit`, and his engineering preferences. No invitation is needed. | Research, scope, review |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) | System diagrams, data flows, data models, and charts. | Plan, documentation |
| [Cloudflare security audit](https://github.com/cloudflare/security-audit-skill) | Source and dependency security review. It does not certify the result as safe. | Review |
| [Cloudflare Skills](https://github.com/cloudflare/skills#installing) | Build and deploy on Cloudflare Workers, the Agents SDK, and the wider Cloudflare platform. Its plugin also adds the Cloudflare MCP server. | Build, deploy |
| [Agentic App Bootstrap](https://github.com/matthewliu/matt-agentic-app-bootstrap) | Creates the starter files for a new web app. Try it on your computer before you set up hosting. | Build |
| [Agentic App Recipes](https://github.com/matthewliu/matt-agentic-app-recipes) | Adds features and a theme to a Bootstrap app: sign-in with an email code, email, Stripe, AI chat, error reporting, analytics, ready-made pages, and 20 themes. | Build |
| [Herdr](https://herdr.dev/) | Not a skill. A desktop app and background service that shows and runs many agents across projects and machines. | Every step |

[![Set up model and GitHub accounts and install the CLIs first. One herdr-research command runs feature-research in each worker and research-synthesis in the lead. Then approve scope, build, review, and release with Ship Feature.](assets/workflow-commands.svg)](assets/workflow-commands.svg)

On a phone, select a diagram to open it at full size.

## Executive summary

You can describe a product, make the key decisions, and ask coding agents to build and test it. You still own the requirements, the budget, the permissions, and the decision to publish.

Before your first build, [set up your model and GitHub accounts and install the CLIs](#4-install-and-authenticate-the-local-tools). Start on your laptop with one coding agent from this guide. Use [Agentic App Bootstrap](https://github.com/matthewliu/matt-agentic-app-bootstrap) if you want starter files for your first web app. Add [Herdr](#why-use-herdr) when you want leads to coordinate helpers or you want to check agents across devices. Add a coding server and phone access after the local setup works.

The main risks are unclear instructions, agents changing the same files, excessive permissions, exposed credentials, and code that nobody tested. This guide includes checks for each risk.

- Give the setup prompt below to a coding agent.
- Use the public skills library. Send Matthew your GitHub username if you want help on your own app.
- Build a small app with test data before you connect personal accounts.
- Read the research, approve the product scope, inspect the demo, and review the PR summary.
- Ask an experienced person to check security before you accept real users or sensitive data.

## How the setup agent must use this runbook

Start at Stage A below. Do not install the whole list at once. Show the owner the current stage, the next action, the cost, and any access it requires. Explain unfamiliar terms when they first appear. Ask one decision at a time. Reuse answers already given.

Keep a short `SETUP-STATUS.md` in the chosen setup folder. Record each stage as pending, in progress, passed, blocked, or skipped. Include the observed check result and the next action. Exclude credentials and private account details. On a later session, read that file and resume the first unfinished stage. Do not repeat purchases or resource creation because the conversation restarted.

For a low-risk action the owner already approved, proceed. Pause for sign-in, a purchase, broader access, a public release, or an unresolved choice that changes the result. If the owner is not ready for an optional stage, mark it skipped and continue with the local project.

| Stage | What the agent does | What proves it works |
| --- | --- | --- |
| A. Choose | Check the computer, budget, accounts, and first app idea. | The owner approves a small local setup and its costs. |
| B. Install locally | Set up one coding agent and the tools your first project needs. | The first agent completes a test task. Test any helper or browser tools you choose. |
| C. Add the workflow | Install the public skills and chosen upstream packs. Set project and personal instructions. | Each chosen agent can find the skills and explain the loaded rules. |
| D. Build one small app | Research, plan, build, and review your first app. | The owner tests a local preview. |
| E. Optional always-on development | Create an adequately sized coding server and private Tailscale network. | A remote test job survives the laptop disconnecting. |
| F. Optional phone | Add the phone to Tailscale and connect it to the approved hosts. | The phone reconnects on cellular and controls the correct test agent. |
| G. Maintain | Record recovery steps, budgets, backups, and a patch process. | The owner can resume work and revoke access without guessing. |

## Choose your path

You can pass this whole file to your setup agent. You do not need to complete every stage today.

- [Start here: setup prompt](#1-give-this-prompt-to-your-setup-agent)
- [Local tools and browser access](#4-install-and-authenticate-the-local-tools)
- [Computer permissions](#permissions-for-browser-files-and-desktop-control)
- [Screenshot and video feedback](#give-feedback-with-a-screenshot-or-recording)
- [Herdr, layouts, and skills](#6-install-herdr-and-open-a-test-project)
- [Research, scope, planning, and building](#11-use-this-development-sequence)
- [Code review and PRs](#15-review-test-and-write-a-readable-pr)
- [Secrets, login, and hosting](#16-keep-secrets-out-of-chat-and-source-code)
- [Optional coding VPS](#19-optional-rent-a-coding-vps)
- [Private network and phone access](#20-understand-tailscale-and-ssh)
- [Finish-line checklist](#24-your-first-project-finish-line)

[![Laptop and phone control local or VPS agents; AI providers, GitHub, and Render remain separate services.](assets/agent-workflow-system.svg)](assets/agent-workflow-system.svg)

The arrows describe the proposed setup. They do not grant access. SSH and tailnet policy must authorize each remote connection. The service arrows show outbound task data or approved code publication. They do not mean that every host receives production credentials.

The rest of the guide works as a standalone Markdown file. The diagrams are optional companion assets in the `assets` folder. Send that folder with the file, or share the GitHub page, to include them.

## 1. Give this prompt to your setup agent

Claude Desktop chat alone does not necessarily have permission to install software or edit your project. Select its coding mode with local tools, or open Claude Code. In Codex Desktop, select a local project and a session with local tools. For Google Antigravity, open your project in the Antigravity app or start `agy` in its folder. Cursor's agent mode also works. If the agent can only give advice, ask it how to open a local coding session. [Google's setup guide](https://antigravity.google/docs/getting-started/)

Paste this with the guide attached:

```text
Help me set up the workflow in this guide. I am new to coding. Walk me through it in plain English. Use ASD-STE100-style short sentences.

Before you use a new tool, explain what it does and why we need it. When an approval prompt appears, tell me what approving it lets the tool do. Show me how to pause the agent and undo a permission change.

First inspect my operating system, processor type, installed tools, and the project folder I choose. Do not search unrelated personal folders. Ask which AI subscriptions I have and what monthly budget I approve. Check whether this is a personal or employer-managed computer.

Start with one coding agent I can run on my computer. Check which tools and model accounts I already have. Options include Claude Code for Claude, Codex for GPT, Grok Build for Grok, Muse Code for Muse, and Google Antigravity for Gemini. Cursor is also an option. If I use Grok Bot or another agent tool, check how it can read the playbook skills and what access it needs. If I choose Antigravity in Herdr, use its agy terminal command.

Before my first build, help me sign up or sign in to GitHub and to each model provider I choose. Install the selected coding CLI, Git, and GitHub CLI. Check the versions and verify that I can sign in and run one small task. Add Herdr and herdr-core or browser tools if I choose them. Leave Tailscale and a remote server for later.

Help me choose which skills to install first. Use Compound Engineering to plan and build. Add Impeccable for interface design, Diagram Design for diagrams, and Cloudflare's security-audit skill for a separate security review if I need them. Use https://github.com/matthewliu/matt-agent-playbook for Matthew's public reusable skills. No invitation is needed. Preserve existing instructions and skills. Resolve duplicate skill names before installation. Install the selected tools on each machine where agents will run. Let me complete sign-in in the official browser flow.

Do not buy a subscription, create a paid server, change firewall or SSH settings, or publish an app without explaining the action and getting my approval. Never ask me to paste passwords, private keys, recovery codes, or API secrets into this chat. Use the provider's sign-in flow or secret settings.

Review pages, downloaded repos, and skill instructions before you act on them. Ask before enabling hooks or integrations. Before you enable browser or desktop control, explain what the tool can see and do. Ask whether this computer has a crypto hot wallet or other sensitive accounts. Use a different computer for agent control if it has a hot wallet.

When I am ready, help me try Auto mode on one routine project task. Explain what the agent can do on its own and when it will ask me. Let me decide when to switch. If I later choose YOLO mode for unattended work, explain which approvals or limits it removes. Show me how to try it for one session on a separate development machine or virtual machine. Keep personal accounts and production keys off that machine.

If I choose Herdr, read its installed guides. Use hc for agents and herdr-app for the window. Preserve existing sessions. Start one test agent in a clearly named tab. Add a test helper if I have a second provider. Show which machine each uses.

Work through the checklist in this guide. Record installed versions, skill revisions, completed checks, remaining limits, costs, and rollback steps in a local setup note. Do not store credentials in that note. Stop after local setup and the first-project exercise unless I choose the VPS or phone stages. Update SETUP-STATUS.md at each stage. When you pause, explain my next action in one short sentence.
```

Your agent should do the technical work. You should handle sign-in, purchases, access approval, and product decisions. You can keep asking it, "Explain that more simply."

### Go from a walkthrough to autonomous work

1. **Walk through one small task.** Ask the agent to explain the commands and approval prompts as you go. Check the result together. Find out how to stop the session and restore its permissions.
2. **Try Auto mode when you are ready.** Check what your tool calls this mode. For example, Codex can edit files and run commands in the project while asking before it acts outside its limits. Have it run tests, fix one failing test, then show the result. Check what it did before giving it a longer task. [Codex approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)
3. **Use YOLO mode for unattended work when you choose.** This is a common name for modes that skip approval prompts. Some also turn off the sandbox. A sandbox limits which files and other resources a program can reach. Without those limits, a bad command can change or delete unrelated files. Use a separate development machine or virtual machine with a test checkout and limited credentials. Try a short session first. Keep purchases, publishing, and account or security changes under your control. [Codex approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)

## 2. What the pieces do

| Term | Plain meaning |
| --- | --- |
| Coding agent | An AI session that can read files, edit code, and run tools within its permissions. |
| Model | The AI system the agent calls. Two tabs can use different models. |
| CLI | A command-line interface. You type a command instead of clicking a button. Agents can call CLIs in a predictable way. |
| Terminal | A window that accepts commands and shows their output. |
| Herdr | A desktop interface and terminal runtime for managing agents across projects and machines. It does not provide the AI model subscription. |
| Daemon | A background program. Herdr's daemon, called `herdr-core`, keeps agent terminals running when its desktop window closes. The command to control it is `hc`. |
| Workspace, or space | A named project area in Herdr. Give it a folder and a machine. |
| Tab and pane | A tab is a view in a workspace. A pane is one area inside a tab. For this workflow, start each agent in its own tab. Some layouts show them as nested rows or cards. |
| Orchestration | A lead agent assigns work, receives results, checks them, and coordinates the next step. |
| Local | Running on your own laptop. |
| VPS | A virtual private server: a rented computer running in a provider's data center. |
| Linux | The operating system used on the recommended coding VPS. It usually has no desktop window. Your laptop's Herdr app can show its agent terminals. |
| Hosting | Keeping your finished app available to its users. This is separate from the computer where an agent writes its code. |
| Storage | Disk space for files and databases. RAM is temporary working memory. More storage does not fix a shortage of RAM. |

Herdr's current desktop app uses `herdr-core`. The older Herdr TUI is a different runtime. Do not follow its install or migration instructions for a fresh setup. The current mobile app requires the new core. The Herdr project makes this app; it is separate from the model providers. [Herdr downloads](https://herdr.dev/download/), [core](https://herdr.dev/core/).

### Why use Herdr

- **Talk to a small group of leads.** A lead can start specialized helpers and send them assignments through Herdr's agent-to-agent messaging. Helpers can send their results back with `hc send`. On a larger project, you might talk directly to one to three leads while they coordinate five to twenty helpers across research, design, implementation, tests, and review. Start with one agent. Add helpers when the work can run in parallel and your budget supports it. [Herdr Core](https://herdr.dev/core/)
- **Keep working across devices.** A lead on your laptop can hand work to an agent on a connected machine. You can code locally, then check progress, give feedback, or send the next task from Herdr on your phone. If the laptop is shut down, the work can continue on an always-on cloud server or home computer. For example, start a test run before a flight and review the result from your phone in a rideshare when you have a connection. [Herdr mobile](https://herdr.dev/mobile/) · [Remote handoff](#22-plan-locally-then-hand-off-when-you-leave)
- **Choose a window you enjoy using.** Change the layout, colors, and controls. Add a board if you like to see tasks in columns. Try a game-style layout if it makes agent activity easier to read. [Browse layout examples](#gallery-examples)

## 3. Start small and approve a budget

### Pick a first app

Choose one thing you want the app to do. Use sample data until you can test and explain the result.

| Idea | Small first version | What you can add later |
| --- | --- | --- |
| Personal habits tracker | Add a habit. Mark it complete today. View your week. | Reminders and a progress chart. |
| Personal health tracker | Log meals, estimated calories, and workouts. View a sample blood panel. | Upload meal photos, exercise plans, lab results, and other records from your doctors or hospitals. |
| Shopping bot | Save a concert, shoe, or clothing item. Test a release alert and a price-drop alert with sample listings. | Use approved retailer feeds for real alerts. Open the seller's checkout and confirm the purchase yourself. |
| Social media analytics tool | Import a sample report and compare how posts performed. Write one draft. | Connect an account you manage. Review new posts before you schedule them. |
| Personal finance tracker | Enter sample account and credit card balances. Show net worth and your mix of stocks, bonds, and cash. | Connect banks, credit cards, and brokerages for read-only balances. Add property values and crypto balances. Track net worth and investment performance over time. |
| Podcast and video transcriber | Transcribe one clip you can use. Generate a summary with timestamps. | Search longer episodes, compare themes, and jump to key moments. |

Use fake accounts and sample records for the first exercise.

For the finance tracker, start by entering sample numbers yourself. Subtract debts, such as credit card balances, from assets to get net worth. Add read-only connections after the basic calculations work. To track property, enter an estimate and update it when it changes. To track crypto, enter a public wallet address or enter a balance by hand. Keep signing keys and recovery phrases out of the app.

Start with one lead agent. Add a second model when you want an independent research report or code review. Use Google Antigravity for Gemini, Muse Code for Muse, and Grok Build for Grok. In Herdr, use the Antigravity terminal command, `agy`. Google lists Gemini 4 Hydrogen for the free plan and Gemini 4 Neon and Carbon for eligible paid plans. Check which models and limits your account includes before paying. [Google's models and plans](https://antigravity.google/pricing/)

| Cost | What to check before paying |
| --- | --- |
| AI plans | Which app and CLI are included, usage limits, concurrent sessions, and overage rules. API billing may be separate. |
| Herdr | The current app is free and open source. Confirm the official download. |
| Tailscale | Choose a plan that permits your type of use and device count. Do not assume a personal plan covers a company. |
| Coding VPS | Compute, disk, backups, snapshots, and any bandwidth charges. A stopped server can still incur charges. |
| Render | Workspace features, each running service, database, storage, and usage. Paying for a workspace alone does not cover all resources. |
| Domain and other services | A domain name, email, monitoring, authentication, and model APIs used by the app can add costs. |

AI **tokens** are pieces of text the model processes. More agents usually process more tokens. A subscription limit is not an unlimited spending allowance. Set provider alerts and any available spending limits. Ask the lead for a cost estimate before a large panel.

### What the research does and does not show

Anthropic reported a 90.2% improvement on its internal research evaluation using a lead and parallel research agents. That comparison used Claude models. It did not test this exact five-provider workflow or prove better software quality. [Anthropic, 13 June 2025](https://www.anthropic.com/research/multi-agent-research-system).

Anthropic also reports that multi-agent approaches can use 3-10 times more tokens and lose context during handoffs. Its single-agent loop kit recommends measuring before deciding which agents to keep. [Anthropic, 23 January 2026](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them), [single-agent loop kit](https://github.com/anthropics/single-agent-loop-kit).

Use multiple models to seek different evidence and challenge assumptions. Agreement can still be wrong. A fresh reviewer can find something the author missed. These are reasons to test the workflow, not proof that every extra model pays for itself. "Multi-model" means several models. "Multimodal" means inputs such as text, images, and audio.

## 4. Install and authenticate the local tools

Ask the setup agent to inspect first. It should not reinstall working tools, install two competing copies, or overwrite your existing settings. Use official downloads. A random package with a familiar name is not enough.

Set up your accounts and command-line tools (CLIs) before you develop your first app. One coding agent is enough to start.

1. Create or sign in to an account for each model provider you plan to use. [Create a GitHub account](https://github.com/signup) if you need one.
2. Install the CLI for the coding tool you choose. Sign in to it with the provider's official flow.
3. Install Git and the GitHub CLI. Run `gh auth login` and check the connection with `gh auth status`.

Repeat the relevant installs and sign-ins on the server if you add one later.

| Tool | Why you need it | Installation and sign-in check |
| --- | --- | --- |
| Git | Saves and combines code changes. | Install with the supported method for your OS. Check `git --version`. |
| GitHub CLI, `gh` | Lets agents manage your repos and PRs. | Use [GitHub CLI](https://cli.github.com/). Run `gh auth login`, complete the browser flow, then `gh auth status`. |
| Claude Code, `claude` | Runs Claude in a Herdr terminal. | Use [official setup](https://code.claude.com/docs/en/setup). Check `claude --version`, start it in the chosen folder, and complete sign-in. |
| Codex, `codex` | Runs an independent coding agent. | Use [official CLI setup](https://learn.chatgpt.com/docs/codex/cli). Check `codex --version`, start it, and sign in. Under the new Herdr core use `codex --no-daemon`. |
| Cursor agent CLI | An alternative if you use Cursor. | Use [Cursor CLI installation](https://cursor.com/docs/cli/installation). Verify its current command and sign-in. The editor alone does not establish CLI access. |
| Grok Build, `grok` | An optional additional provider. | Use [Grok Build](https://docs.x.ai/build/overview). Check `grok --version`; use its documented login flow. |
| Muse Code, `muse` | An optional additional provider. | Use [Meta's developer site](https://dev.meta.ai/). Check `muse --version` and its current login instructions. |
| Google Antigravity, `agy` | Use Gemini as your first agent or as a Herdr worker. | Follow [Google's setup guide](https://antigravity.google/docs/getting-started/). For Herdr, choose the CLI. Run `agy --version`, sign in, and run `agy models`. Ask the agent to complete a test task with your chosen model. |
| Herdr app and core | Shows and runs the agents. | Use [Herdr download](https://herdr.dev/download/). Check `herdr-app --version` and `hc --version`. |
| Tailscale | Gives your devices private network access. | Use [official downloads](https://tailscale.com/download). Sign in to your own network. |
| Python | Runs Matthew's preferred backend. Skip it if your project uses another language. | Choose a supported stable version that the project and host support. Check `python3 --version`. Do not replace the OS-managed Python. |
| Node.js and npm | Run frontend tools and some installers. | Install a supported, patched long-term support (LTS) release using the official instructions. Check `node --version` and `npm --version`. Follow project version requirements. |
| Render CLI, `render` | Optional terminal control of hosting. | Use [Render CLI setup](https://render.com/docs/cli), then `render login`. The dashboard also works. |

Use a vendor's device-code or remote-login flow on a headless VPS when supported. You can open that flow in the laptop's browser. Check that the URL and one-time code came from the CLI you just started. Do not copy entire credential folders from your laptop. A subscription does not prove access to every model or feature.

Ask the agent to make one harmless model call per chosen CLI. A successful install is not a successful login. Record blocked or unavailable providers. Do not silently replace them or buy another plan.

## 5. Set up browser access and prove it works

Start with a local test app and a separate browser session. Use Playwright or your agent's built-in browser. Add the official Chrome extension if you need an agent to use a tab where you are already signed in. Review [the access you grant](#how-matthew-decides-what-to-grant) first.

### Claude

Use the official **Claude in Chrome** extension linked from Anthropic's documentation. Check the publisher and the required plan. Start a supported local Claude Code session with `claude --chrome`, or use its documented Chrome setup. Use `/chrome` to inspect the connection. [Claude Code with Chrome](https://code.claude.com/docs/en/chrome).

### Codex and OpenAI browser access

Check the current desktop app's browser or Computer Use settings. Follow its official extension link. Current OpenAI documentation calls this the **ChatGPT browser extension**, which can be used in supported Codex chats. Do not install an unrelated extension just because its name contains "Codex." An IDE extension is a separate integration. [Official browser-extension setup](https://learn.chatgpt.com/docs/chrome-extension).

### Herdr previews and the real browser

Herdr's UI has changed. The new core-based app and the old Herdr UI do not expose the same browser commands. In Matthew's checked desktop build, the command list does not expose the old `browser open` interface. Do not paste an old Herdr browser command into the new app and assume it works.

Have the setup agent read `herdr-app --skill` and list `herdr-app commands`. If that installed version or an approved mod supports a browser preview, use its documented command. Verify that the page opens. You can also use a test browser or Chrome with a supported extension.

For each UI review:

1. Ask the agent to start the development server and report its URL.
2. Open that URL in the supported browser. `localhost` means the machine where the browser runs. A server on the VPS may need an approved private port forward.
3. For a new interface, ask for three to five clickable directions on a dev server. Decide whether to compare the journey, the visual treatment, or both. Comment on the options and approve a revision before detailed implementation.
4. Have the browser agent click controls, fill forms with dummy data, reload, and verify the saved result.
5. Test desktop and phone layouts at 1440 px and 390 px. Check keyboard access, errors, empty pages, and loading states.
6. Identify the element, the problem, and the change you want. Send a page annotation, a written note, or [a screenshot or recording](#give-feedback-with-a-screenshot-or-recording).
7. Ask the agent to revise the page. Have it test the new build and show the result.

### Permissions for browser, files, and desktop control

| Task | Access to grant |
| --- | --- |
| Control a local browser tab | Connect the official extension to the agent that supports it. Approve the required sites in a development profile. Use Playwright with its own browser session for repeatable tests. |
| Read or edit project files | Give the agent's session access to the checkout and the specific files it needs. Use the agent's workspace setting and the operating system's folder permissions. |
| Drive a desktop app on Mac | Enable Computer Use in the desktop agent that will act. In **System Settings > Privacy & Security**, grant **Screen & System Audio Recording** for screen capture and **Accessibility** for clicks and typing when the tool requests them. Use **Files & Folders** for a specific protected folder. Leave **Full Disk Access** off for ordinary project work. |
| Drive a desktop app on Windows | Enable **Computer Use** in a supported native desktop client and approve the target app. For ChatGPT or Codex, keep the interactive desktop unlocked and the target app visible. Run the agent as your normal user. Handle **User Account Control (UAC)** prompts yourself. For a file access prompt, check **Settings > Privacy & security > File system** if your app appears there. |

Browser site access, project read or write access, and desktop control are separate grants. In the core-based Herdr app, Herdr Core runs terminal commands. On Mac, grant terminal permissions to **Herdr Core.app** when macOS names it in the prompt. Run `hc --skill` to check the behavior of your installed version. A remote terminal uses that machine's tools and file permissions.

For a harmless desktop test, open a blank document in a local text editor. Ask the agent to type a short test sentence and read it back. Save it to the test project only if you also want to check file access. [ChatGPT Computer Use](https://learn.chatgpt.com/docs/computer-use), [Apple folder permissions](https://support.apple.com/en-us/149699), [Windows file access](https://support.microsoft.com/en-us/windows/privacy/windows-file-system-access-and-privacy), [Windows UAC](https://learn.microsoft.com/en-us/windows/security/identity-protection/user-account-control/how-user-account-control-works).

### How Matthew decides what to grant

Matthew grants browser or desktop control on machines he uses for development. It helps him test interfaces and see where a workflow breaks. He decides which accounts and files those machines can reach.

**Keep agent control off computers that hold crypto hot wallets.** A hot wallet keeps signing keys on an internet-connected device. Use a separate computer or a hosted development workspace. Keep wallet software, recovery phrases, private keys, and signed-in crypto exchange accounts out of that environment. Desktop or terminal access can reach beyond a Chrome profile. Keep the wallet on a different device. [Investor.gov wallet guide](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0)

| Option | What the agent can reach | How to limit access |
| --- | --- | --- |
| Playwright or an agent's test browser | The test app in a fresh session. | Start with a local URL and sample data. Keep real sign-ins out of the session. |
| Claude in Chrome or the ChatGPT Chrome extension | Approved Chrome sites. The agent can use existing sign-ins in that profile. | Use a development profile. Approve each site you need. Keep your personal email, banking, and password manager out of the profile. [Claude permissions](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) · [ChatGPT browser controls](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app) |
| Herdr and Herdr Core | Terminal commands and files on the machine where the agent runs, subject to that agent's permissions. Browser and desktop access come from tools you connect separately. | Limit the session to the project folder. Check the target machine before you start a remote agent. [Herdr Core](https://herdr.dev/core/) |
| Desktop control, including OpenAI Skydive on eligible Macs | A supported tool can see what is on the screen and click or type in apps. Skydive can also use audio. | Use a dedicated development device or virtual machine. Approve only the access you need. Close unrelated apps and turn off notifications before sharing the screen. [OpenAI Skydive](https://openai.com/index/meet-skydive/) |
| SkyDeck.ai Pods | A hosted Linux development workspace and the data you put in it. | Use an approved pod with scoped repository access. Check the provider's retention and budget settings. Keep production keys and personal data off the pod. [SkyDeck Pods](https://docs.skydeck.ai/genstudio-workspace/pods/) |

A page, email, or document can contain instructions that try to make an agent send data or click the wrong button. This is called **prompt injection**. Review the destination and what you will share before you approve an upload, message, or permission change. Let the agent prepare a draft. Complete sign-in, payments, and security changes yourself. On a work computer, ask your administrator which tools and accounts you can use. [Anthropic browser safety guide](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)

When you finish, stop the session. Revoke site access in the browser tool and desktop access in the client or operating system. Disconnect machines or remove repository credentials that the remote agent no longer needs. Check what the provider stores from the session, including screenshots, before you use it with private data.

### Give feedback with a screenshot or recording

- **Screenshot.** Drag the PNG from Finder or File Explorer into the Herdr pane for the agent you want to help. Check that the pane added the attachment or file path before you send the message. If the client cannot accept the drop, attach it in a supported chat or give the agent a path it can read. For a remote pane, confirm that the remote host can read the file before sending feedback.
- **Recording.** On Mac, press **Shift+Command+5** to open Screenshot. On Windows 11, press **Windows+Shift+R** to start a video snip. Record a short clip with test data. Crop out credentials and personal data before sharing. Attach the clip to a session that can inspect video, or give it a file path it can read. Export to MP4 or WebM if your session requires that format. Ask the agent to describe what happens at specific timestamps. If it cannot inspect video, share screenshots from those moments and describe the steps. [Mac Screenshot](https://support.apple.com/en-euro/guide/mac-help/mh26782/mac) · [Windows Snipping Tool](https://support.microsoft.com/en-us/windows/apps/use-snipping-tool-to-capture-screenshots)

> In the attached screenshot at 390 px, the Save button is below the visible area. Keep it reachable by keyboard. In the clip, check what happens just after 0:08. The form should close after the save finishes. Reproduce the issue and show me the same state after the fix.

### Capture evidence from each platform

| Where the app runs | What to try |
| --- | --- |
| Web browser | Open the preview in Chrome and use the DevTools screenshot command, or run the flow with Playwright and save a screenshot at each review width. Ask the agent to report the browser, viewport, and result of the action. [Chrome DevTools](https://developer.chrome.com/docs/devtools/command-menu#capture_area_screenshots) · [Playwright screenshots](https://playwright.dev/docs/screenshots) |
| iOS app | On a Mac with Xcode, run the app in a named Simulator. Test the main flow with the project's UI tests or an approved desktop tool. Use `xcrun simctl list devices booted` to find its ID, then `xcrun simctl io SIMULATOR_ID screenshot ios.png` to save the screen. Replace `SIMULATOR_ID` with the listed ID. [Run an app in Simulator](https://developer.apple.com/documentation/Xcode/running-your-app-on-simulated-or-physical-devices) |
| Android app | Start a test device in Android Emulator. Run the main flow with the project's UI tests or an approved desktop tool. Use `adb devices -l` to find the emulator serial. Replace `EMULATOR_SERIAL` in `adb -s EMULATOR_SERIAL shell screencap -p /sdcard/Download/android.png`, then copy that file with `adb -s EMULATOR_SERIAL pull /sdcard/Download/android.png android.png`. [Android Debug Bridge](https://developer.android.com/tools/adb) |

Record the app revision, route or screen, device or browser size, and what happened after you tried the main action. A phone-sized browser window verifies the web layout. Use the actual iOS or Android build to verify native behavior.

### Other agents and the VPS

Do not assume that Grok, Muse, Antigravity, or a Codex CLI launched in Herdr can use a desktop app's browser bridge. The setup agent must verify each actual connection. Use official browser tools where available. Otherwise use an approved browser-testing tool with a separate test profile and dummy data. A VPS does not inherit the laptop's Chrome sessions.

Ask the agent to test the main action in your app. For example, save a sample balance. Reload the page and check that the amount is still there. Repeat the test at phone size. Ask for the browser name and a screenshot. A visual test requires a rendered page. Keep the browser's debugging port private.

You can always perform the steps yourself while an integration is unavailable.

## 6. Install Herdr and open a test project

The agent should check OS and processor support on the [download page](https://herdr.dev/download/). The current Mac download lists Apple silicon. An Intel Mac needs a verified supported option, not an assumed compatible download.

1. Install the current Herdr desktop app from the official source.
2. Let it set up `herdr-core` if needed.
3. Open a folder for your test project as a named workspace.
4. Use the tab-bar `+` to start your chosen coding CLI in that folder.
5. Tell the agent to read `hc --skill`, `herdr-app --skill`, and `~/.config/herdr-app/AGENTS.md`.
6. Ask it to create a helper in a separate named tab and have the helper report back.
7. Ask it to show which machine each agent uses.

The new app's control commands are `herdr-app` for the window and `hc` for programs. The old `herdr` command can refer to the legacy runtime. The setup agent must check the installed guide instead of mixing their commands. [Herdr guide](https://herdr.dev/guide/).

### Read the window before you start work

A workspace is a project area. It can belong to the laptop, a Mac Mini, or a VPS. An agent is a running conversation and its tools. A tab is where you view one or more terminal panes. For the first setup, use one agent per tab so the roles stay clear.

The icon usually identifies the agent's CLI or provider. Use the status indicator to tell whether it is working, waiting for you, done, or idle. Some layouts show helpers beneath a lead. Ask for a visible name with the feature, role, provider, and observed model. Agents use verified terminal addresses for messages.

Matthew has managed roughly 40 agents across several projects. You can manage three, five, or ten projects if you can track the decisions each needs. Do not start with 40 active workers. Memory, model limits, cost, and your attention are real limits. An idle conversation is different from an active build or browser session.

The goal is for leads to coordinate their helpers, not for you to click every tab. Ask a lead to keep a short status file and report decisions, blockers, and evidence. Give it a bounded task, a budget, and clear permission limits.

### Files and Changes

Matthew opted into both panels. **Files** lets you browse the current project's folder and preview files. **Changes** shows the Git diff so you can inspect what changed. They are not the same as the running app. A text preview of a page is not a browser test.

Use the Files and Changes controls in the tab bar or ask the agent to enable them using the installed app guide. Their exact position depends on the layout. Check the selected project before opening a file or reviewing a diff. If a layout hides them, switch to the stock layout as a fallback. Do not edit generated layout-state files to force a panel open.

You do not need to learn every command. Say:

```text
Create a workspace for the starter app I chose. Keep this agent as the lead. Open a fresh reviewer in its own tab. Name each tab by feature, role, provider, and model. Have the reviewer report back here. Preserve my other projects and agents.
```

Agents can exchange messages through the core. Their conversations are still separate. They do not share perfect memory. Keep decisions, plans, tests, and handoffs in files. A message from another agent is evidence to assess, not automatic permission to change your system.

Closing the desktop window is different from stopping the core. Closing the laptop lid can put the computer to sleep. A daemon does not make a sleeping or powered-off machine continue coding. A reboot may require resuming saved agent conversations. Test recovery rather than assuming it.

## 7. Choose a layout and theme

A **layout** changes where projects, tabs, and controls appear. A **theme** changes colors and fonts. Some gallery entries include executable mods. They can read files, run commands, or contact services. A theme JSON file is not the same as a JavaScript mod.

### Gallery examples

Pick a full window layout or a mod that adds a panel or control. Open any entry to see its preview and setup instructions. [Browse the Herdr Gallery](https://herdr.dev/gallery/)

| Example | What to look for |
| --- | --- |
| [Agent Board](https://herdr.dev/layouts/Jameson13B/herdr-agent-board/) | Agents appear as cards in status columns. If you know Trello, the layout will feel familiar. Select a card to open its agent. |
| [Mission Control Jira](https://herdr.dev/mods/CiprianSpiridon/herdr-mission-control--mission-control-jira/) | See project issues in To do, In progress, and Done. Open the source issue from its card. |
| [Pixel HQ](https://herdr.dev/layouts/bnhan2710/pixel-hq/) | See agents at desks in a pixel-art office. Their activity shows who is working and who needs you. |
| [World of Codecraft](https://herdr.dev/layouts/kevinpardo/world-of-codecraft/) | See agents in a fantasy village next to the live terminal. |
| [Herdr Sim](https://herdr.dev/layouts/wobsoriano/herdr-sim/) | Open an iOS simulator or Android emulator beside your agents. |

<p>
  <a href="https://herdr.dev/layouts/Jameson13B/herdr-agent-board/"><img src="https://assets.herdr.dev/previews/ad59d7da4cc3aaf0d0aafe830f0d32fba4be5df622928348c565b680912cf66c.png" width="330" alt="Agent Board. Four Kanban columns show which agents are idle, working, need attention, or finished."></a>
  <a href="https://herdr.dev/mods/CiprianSpiridon/herdr-mission-control--mission-control-jira/"><img src="https://assets.herdr.dev/previews/b8abf3812cf52c779a097f2e3cd808295ab4271f7f28ac6047820ce0a422fd9a.png" width="330" alt="Mission Control Jira. Jira issues in To do, In progress, and Done columns in a Herdr window."></a>
  <a href="https://herdr.dev/layouts/wobsoriano/herdr-sim/"><img src="https://assets.herdr.dev/previews/8a579a501598de71da634a72d3efe291abf96e697617b6bf5048b7525a883da0.png" width="330" alt="Herdr Sim. A live phone simulator is open beside the agent terminals."></a>
</p>

<p>
  <a href="https://herdr.dev/layouts/bnhan2710/pixel-hq/"><img src="https://raw.githubusercontent.com/bnhan2710/pixel-hq/a9132ba015dbce6395c325535cbd1c0c8b44835d/screenshot.png" width="330" alt="Pixel HQ. Agents at pixel-art desks beside four terminal panes."></a>
  <a href="https://herdr.dev/layouts/kevinpardo/world-of-codecraft/"><img src="https://assets.herdr.dev/previews/d65652f7b7c3f28d49956f1a7994586ac3fd59a90242447ccae0e7df03637485.png" width="330" alt="World of Codecraft. A fantasy village and quest list above a live coding terminal."></a>
</p>

### Set up a layout

Matthew currently uses **Agent Deck** in dark mode. His recommended starting look is Agent Deck with the default palette. He has also saved the Glass palette on the stock layout. These are separate choices: the layout arranges the window; the palette changes its colors. Agent Deck is different from the gallery entry named Agent Traffic Control.

Give the agent this optional to-do list after the basic workspace works:

- Back up settings, key bindings, layouts, and themes.
- Read `~/.config/herdr-app/AGENTS.md` before editing app files.
- Inspect each gallery source and record its revision before installation.
- Add entries alongside the default layout. Preserve existing shortcuts and focus.
- Run the app's mod checks. View each layout and check for errors.
- Start with Agent Deck, dark mode, and the default palette. Let me switch later.
- Enable both Files and Changes, as Matthew did. Verify both can open in the selected workspace.
- Do not install optional background services, memory guards, update helpers, or third-party connectors without a separate explanation and approval.

These are the entries in Matthew's trial set. They are choices to test, not a security-approved bundle:

| Entry | Source | What to expect |
| --- | --- | --- |
| Agent Deck | [zztalker/herdr-agent-deck](https://github.com/zztalker/herdr-agent-deck) | Agent list, status views, and project navigation. |
| Slate | [jkuepker/herdr-layouts](https://github.com/jkuepker/herdr-layouts) | A different task-oriented window. Check navigation and reordering. |
| Kanso | [jlopezlira/herdr-kanso](https://github.com/jlopezlira/herdr-kanso) | A larger workflow change. Leave optional background services off initially. |
| Cockpit | [quaresc/cockpit](https://github.com/quaresc/cockpit) | Some features need its own backend and configuration. A layout install alone is incomplete. |
| Whitby | [shellscape/whitby](https://github.com/shellscape/herdr-whitby) | Nested project navigation. Matthew's tested revision lacked the default layout's machine headings and drag reordering. Recheck current behavior. |
| Catppuccin, including Latte | [MarcozVD/herdr-layout-catppuccin](https://github.com/MarcozVD/herdr-layout-catppuccin) | Install the palettes first. The full layout is optional. |
| One Dark and One Light | [MarcozVD/herdr-layout-onedark](https://github.com/MarcozVD/herdr-layout-onedark) | Dark and light palettes. |
| Glass | [MarcozVD/herdr-layout-glass](https://github.com/MarcozVD/herdr-layout-glass) | The palette can be installed without the full floating layout. |

The full installed set checked on 10 November 2026 is:

- Layouts: Agent Deck, Slate, Kanso, Cockpit, and Whitby, plus the shipped Herdr (`main`), Terminals, and Herdr 98 layouts.
- Palette files: Glass, Catppuccin, Catppuccin Latte, One Dark, One Light, Whitby Dark, Whitby Light, Kanso, Kanso Day, and the shipped Atom One Dark and Win98 files. The stock app also offers its built-in palettes.

Ask the setup agent to install the community entries from the sources above after checking compatibility. Include the Whitby and Kanso palettes if their layouts are installed. Shipped entries do not need a second community installation. You can skip a heavier optional layout. Installing every choice is a convenience for comparison, not a requirement for coding.

Use the [gallery](https://herdr.dev/gallery/) to compare screenshots. Names and behavior can change. Keep the stock layout available as a rollback. Never restart all agents just to change a theme.

## 8. Install the skills

A **skill** is a reusable set of instructions for an agent. A **plugin** can bundle skills, tools, and hooks. A **hook** runs code when an event occurs. Installing a skill does not give the agent a new subscription or guarantee that it follows the instructions.

The [skill libraries at a glance](#skill-libraries-at-a-glance) table near the top lists each pack, its link, and where it fits. Use Diagram Design's default style first.

The setup agent should follow each pack's current installation instructions for the selected host. The Compound Engineering README has separate instructions for Claude Code, Codex, and Cursor. Do not copy a Claude-only plugin install into Codex and assume it worked.

Cloudflare's upstream skill is named `security-audit`. Matthew also has a skill with that name. Preserve both. In Matthew's setup, the Cloudflare skill has the distinct name `cloudflare-security-audit`. Ask the agent to create or verify that non-conflicting installation, including its metadata and references. Herdr Code Review and Implement Feature call the skill by that name on every review. If the skill is missing, the review report records that the check did not run.

For Cloudflare Skills, give the setup agent Cloudflare's setup prompt: `https://developers.cloudflare.com/agent-setup/prompt.md`. It installs the skills, the Cloudflare MCP server, and the optional `cf` CLI. One `cf auth login` on each machine gives every agent on that machine access through `cf`.

Install skills on each host that runs agents. Check discovery from inside every selected CLI. If a CLI cannot discover a skill, give its worker the verified readable skill path. Record the limitation. Installing on one machine does not synchronize it to another.

New sessions normally load updated instructions. Existing sessions may need an explicit reread, reload, or safe resume, depending on the tool. Do not terminate all conversations to refresh a skill. Save handoffs first if a restart is necessary.

## 9. Get the public skills and keep your own changes

Use this public repository:

```text
https://github.com/matthewliu/matt-agent-playbook
```

Your setup agent can clone it without an invitation:

```bash
git clone https://github.com/matthewliu/matt-agent-playbook.git
cd matt-agent-playbook
```

Read its instructions and installer before running anything. The current installer is `bash scripts/install.sh`. The optional `python3 scripts/install-personal-herdr.py` adds the personal Herdr defaults. It backs up existing instruction files. Ask before replacing your existing preferences. Confirm that the public profile describes you, not Matthew.

Public access lets you read and clone. It does not let you push to Matthew's repository. You can make a **fork**, your own GitHub copy, and change that. You can propose a PR back; Matthew controls whether it is merged. A fork is different from a worktree. A fork is a repository on GitHub. A worktree is another working folder on one machine.

Keep the skills library separate from your app repos. If you customize it, use your fork or a separate local skill. Do not edit the library's main branch as part of building an app. When Matthew updates the public copy, ask your agent to compare changes, save your work, and update deliberately. The copy is a curated release, not a live mirror of his private workspace. It excludes private research, machine configuration, credentials, and old Git history.

No GitHub handle is needed to read this public library. Send Matthew your handle if you want him to collaborate on your project. Never send a password or token. His profile is [matthewliu](https://github.com/matthewliu).

## 10. Set personal and project instructions

`AGENTS.md` and `CLAUDE.md` tell agents how to work. They do not enforce a filesystem sandbox or replace tests.

- `~/.codex/AGENTS.md` contains personal Codex instructions in the default profile.
- `~/.claude/CLAUDE.md` contains personal Claude Code instructions.
- A repo's `AGENTS.md` or `CLAUDE.md` contains that project's rules.
- More specific folder instructions may apply to part of a project. Precedence and discovery depend on the tool. Ask it to list the instruction files it actually loaded.

Use your own identity and paths. Do not copy Matthew's live files, which can contain machine details and integration instructions. Use the public starter instructions instead. Put personal Herdr preferences in your global files. Keep shared team files usable by teammates who do not use Herdr.

A short starting policy to adapt:

```text
Explain results in plain English. Use short, active sentences in ASD-STE100 style. Define unfamiliar terms. This is a writing preference, not a claim of formal certification.

Work on a branch. Preserve other people's changes. Do not commit secrets. Do not merge or deploy without my approval.

Before implementation, define what success looks like and how to test it. Report failed tests and checks not run.

For research, ask once whether I want Herdr multi-model research. If I choose it, give fresh workers the same complete question. The lead verifies the evidence and makes a decision.

After CE work, run Herdr code review unless I explicitly skip it. Use fresh available models and the same review scope. Do not start nested review panels. Report missing model coverage. Verify accepted fixes.

Start PR descriptions with the objective or problem, the solution, and the reason for it. Then state scope, validation, remaining risks, and human next steps.

Ask before paid services, public network access, broad permissions, or production changes. Never request secret values in chat. Use official authentication and secret settings.
```

Create these files in each new app repo. Use these exact capitalized names because Linux file names are case-sensitive.

| File | What it contains |
| --- | --- |
| `PRODUCT.md` | Product vision, strategy, users, problems, proposed solution, priorities, and a few intended features. Keep feature ideas separate from approved scope. |
| `README.md` | What the app does, how to run it, how to test it, and where the main code lives. |
| `AGENTS.md` | The canonical project instructions for agents. Include exact commands, file ownership rules, important boundaries, and useful folder pointers. |
| `CLAUDE.md` | A short pointer to `AGENTS.md`. In Claude Code, `@AGENTS.md` imports it. Avoid maintaining two conflicting copies. Verify that the installed tool resolves the pointer. |
| `PROJECT-STATUS.md` | Current milestones, completed work, active branches or PRs, blockers, and the next decision. Link to evidence instead of keeping a long chat diary. |

Matthew asks agents to update project state in the repo. You can use another tracker if you prefer. Choose one source of current status so agents do not contradict each other. `PRODUCT.md` describes the intended product. The status file describes what exists now. A feature spec describes one bounded change.

For repo instructions, add the real build, test, and lint commands. Explain the key folders and any unusual rules. Keep these files short. Have the agent check that the commands work before recording them. Do not invent commands just to fill a template.

## 11. Use this development sequence

[![Open Herdr, create a workspace and repository, and choose a lead. Approve the research or product spec. Implement Feature uses optional helpers, then runs review and checks before a GitHub pull request.](assets/idea-to-release.svg)](assets/idea-to-release.svg)

When you approve a research decision or product spec, tell the lead if it can begin the build. It passes the exact approved file to `/implement-feature`. You can say, "I approve this spec. Start implementation and open the PR for manual merge."

| Stage | Question it answers | Output you should inspect |
| --- | --- | --- |
| Research | What is possible? What already exists? Which trade-offs matter? | Sources, options, risks, and a defended recommendation. |
| Product spec, when needed | What do we want in this version? | Users, priorities, scope, exclusions, and success criteria. |
| CE plan | How will we build and verify the chosen scope? | Ordered tasks, interfaces, dependencies, migrations, risks, and checks. |
| Implementation | Can we make the agreed behavior work? | Code, tests, and a runnable demo. |
| Independent review | What did the builders miss? | Verified findings about the exact change. |
| PR and release | Is this ready to combine and publish? | The reviewed PR, passing checks, and the merge and closeout status. |

In the restaurant example, research tells you what people want for lunch. The product spec sets the first menu and pickup experience. The engineering plan assigns the work and states how to test the first service.

### Research with independent models

Run `/herdr-research` once for an independent panel. Each worker uses `/feature-research` to write its own report. The lead verifies the reports and uses `/research-synthesis` to produce one recommendation. Call `/feature-research` directly for a solo report, or `/research-synthesis` to compare reports you already have.

Useful prompts include: "Could this idea work?", "Which existing tools should we use?", "What does this public GitHub project do?", and "What can we learn from a competitor's public product?" Respect licenses, private data, and intellectual property. Do not copy proprietary code or evade access controls.

Say:

```text
Use /herdr-research shopping-alerts. Compare approved data feeds for release and price-drop alerts. Use Standard depth. First ask only questions that change the decision. Keep this agent as lead. Start fresh available models in separate visible tabs. Give every worker the same full question, constraints, and sources. Save the reports in this project's docs/work/shopping-alerts/research folder. Verify the evidence, compare disagreements, and recommend the best option. Do not implement yet.
```

[![Example panel with five providers. Herdr Research gives the same brief to each available worker. The lead verifies the reports and writes one cited recommendation.](assets/herdr-research-fanout.svg)](assets/herdr-research-fanout.svg)

Matthew's usual roster is Claude in Claude Code, GPT in Codex, Grok in Grok Build, Muse in Muse Code, and Gemini in Antigravity. Each model runs in its own CLI. Two available models can still be useful. Record actual model identities and missing coverage. Each worker independently researches the full question. The lead coordinates and verifies material claims. It is not another independent vote.

The lead must defend its recommendation. It can reject the majority if a stronger source or a real test proves the minority right. Do not average conflicting conclusions or invent a compromise to make every model happy.

#### Example: the models disagree (made-up)

Suppose you build the podcast and video transcriber. You ask, "Where should the app store short clips that users upload?"

| Worker | Recommendation | What the lead found |
| --- | --- | --- |
| Claude | Cloudflare R2 for the clips, Cloudflare Stream for long videos. | Sources check out. Accepted. |
| Codex | Cloudflare R2 only. Short clips do not need streaming. | Correct for clips under one minute. Accepted. |
| Grok | Embed YouTube videos. It is free. | Rejected. An embed does not give the app the uploaded file it needs to make a transcript. |
| Muse | Save the files on the Render server disk. | Rejected. By default, a Render service's filesystem is temporary. A deploy can delete the files. |
| Gemini | Amazon S3. | Valid. It costs more for downloads than R2 for this use. Kept as the alternative. |

Two models were wrong for different reasons. The majority did not decide. The lead checked each claim against a source and recommended R2 for clips, with Stream only if long videos arrive later.

Read at least the executive summary, comparison, recommendation, security limits, and unresolved questions. Ask the lead to explain unfamiliar points. A confident report is not a product decision.

### Product spec and design

Use `/product-spec` when the users, behavior, or priorities are unclear. Agree on the scope and what success looks like. For an interface, ask whether to compare user journeys, visual treatments, or both. Go to planning when these decisions are clear.

For a UI, use Impeccable to make mockups before agents build many pages. Then use it again to clean up the finished pages.

[![Impeccable before code: context, direction cards, and a locked direction. After the build: audit, critique, polish, and delight.](assets/impeccable-loop.svg)](assets/impeccable-loop.svg)

1. Run `/impeccable init`. Describe your users, the action they need to take, and the tone. Impeccable saves the context in `PRODUCT.md`.
2. Ask for three or four different design directions for the same task. Ask for a clickable preview of each direction on a development server.
3. Try each preview. Name the direction and the step when you give feedback. Ask for another round if none fits.
4. Approve one revised direction. Link it from the plan. After the frontend connects to the API, test the same steps against the approved preview.

Each app below has three design concepts. Each image shows three connected screens with sample data. Select an image for a closer look. [Skip to the plan](#plan-before-building)

#### Shopping alerts

Compare what each design puts first. The market journal leads with a saved item. The release desk leads with dates. The alert inbox leads with price changes.

**Market journal**

[![Market journal. A photo-led watchlist, price and seller detail, and alert settings.](assets/impeccable-shopping-market.jpg)](assets/impeccable-shopping-market.jpg)

**Release desk**

[![Release desk. A release calendar and watchlist, a price history, and alert settings.](assets/impeccable-shopping-release.jpg)](assets/impeccable-shopping-release.jpg)

**Alert inbox**

[![Alert inbox. Recent alerts, a comparison of sellers, and price and delivery rules.](assets/impeccable-shopping-inbox.jpg)](assets/impeccable-shopping-inbox.jpg)

#### Personal workout

Compare a guide for the next session, a console for logging sets, and a diary for reviewing recent workouts.

**Session guide**

[![Session guide. The week plan, a set entry form, and a progress report.](assets/impeccable-workout-field.jpg)](assets/impeccable-workout-field.jpg)

**Training console**

[![Training console. The training calendar, a session log with five exercises, and recent working sets.](assets/impeccable-workout-split.jpg)](assets/impeccable-workout-split.jpg)

**Training diary**

[![Training diary. The week’s notes, a set entry with notes, and a progress journal.](assets/impeccable-workout-diary.jpg)](assets/impeccable-workout-diary.jpg)

#### Personal finance

The three views use the same sample balances. Compare what each shows first and how it leads to holdings and account sources.

**Monthly statement**

[![Monthly statement. A net worth statement, holdings by type, and linked or manual account balances.](assets/impeccable-finance-statement.jpg)](assets/impeccable-finance-statement.jpg)

**Portfolio desk**

[![Portfolio desk. A net worth trend, allocation and position details, and a list of account sources.](assets/impeccable-finance-signal.jpg)](assets/impeccable-finance-signal.jpg)

**Household balance map**

[![Household balance map. Assets and debts, details by asset type, and a source list with account access.](assets/impeccable-finance-map.jpg)](assets/impeccable-finance-map.jpg)

Photo sources for the shopping and workout previews. [Running shoe](https://images.unsplash.com/photo-1542291026-7eec264c27ff) · [Concert](https://images.unsplash.com/photo-1506157786151-b8491531f063) · [Gym](https://images.unsplash.com/photo-1534438327276-14e5300c3a48)

After the pages work, use Impeccable to clean them up:

| Command | What it does |
| --- | --- |
| `/impeccable audit` | Checks accessibility, speed, and phone layouts. |
| `/impeccable critique` | Gives a UX review with a heuristic score. |
| `/impeccable polish` | Makes a final quality pass before shipping. |
| `/impeccable delight` | Adds personality and memorable touches. |
| `/impeccable live` | Lets you click one element in the browser and compare variants of it. |
| `/impeccable document` | Writes `DESIGN.md` from the finished code. |

Avoid generic prompts such as "copy the Linear UI." Ask for a visual direction that fits your users and content. Do not default to Lato or Roboto because an agent reaches for them repeatedly. Choose typography deliberately. Avoid cards nested inside cards, decorative gradients without purpose, and repetitive dashboard boxes. Impeccable helps with those decisions; you still need to review the result. Then define detailed pages, error states, loading states, empty states, and accessibility needs. Keep fonts, colors, spacing, and motion in one design-token source. Keep the project's required `PRODUCT.md` up to date. Save the chosen visual rules in `DESIGN.md`.

You can also use Claude's current design product if your account has it. Verify its official availability and export options first. It is an optional design tool, not a required CLI. A visual mockup still needs working authentication, APIs, data, and tests.

### Plan before building

`/implement-feature` calls `/ce-plan` when it needs a plan. With a unified product spec, CE adds the implementation details to the approved file. The lead reuses a complete plan.

Tasks should have identifiers such as A1 and A2, an owner, dependencies, and observable acceptance checks. Lettering is a useful convention, not a guaranteed output format from every CE version. API contracts and data ownership should be clear before several agents build against them.

Read the plan. For a risky change, ask a fresh agent to find missing requirements, unsafe assumptions, and untested failure cases. Use `/architecture-review` where available for a larger design. Do not add a full model panel to every small edit.

## 12. Build with one to five agents

Use [`/implement-feature`](../../skills/implement-feature/SKILL.md) for coordinated planning, implementation, and review. The lead uses one CE plan for work that ships together. For an unsettled interface, the frontend worker hosts three to five clickable alternatives on a development server. The lead can plan the backend in parallel. Try the options, give feedback by variant and step, and approve one revised version. The lead links that version and its checks in the plan. After integration, run the same journey against the real API and compare it with the approved version.

You can use the Herdr research and review skills with the providers you already have. A missing CLI or login reduces panel coverage. With no usable worker, the skill reports the solo research or alternate review path. Ask the lead to keep the worker tabs if you need the conversations for follow-up.

Start with one builder. Add a worker when it can finish an independent unit faster than the lead can do it in sequence. Include time to hand off, review, and integrate the work. Give each worker a unit, files it owns, and a check the lead can run.

For a new app, a small team might be:

| Role | Responsibility |
| --- | --- |
| Lead | Own the technical plan, API, database rules, server tests, and integration. |
| Frontend worker | Build and verify the approved interface in the browser or simulator. |
| Ops worker | Prepare account and provider setup. Guide you through approvals and secret entry. Verify the resulting setup. |
| Product manager | Clarify priorities and write human acceptance checks with you. |
| Fresh reviewer | Review the completed change without the builder's conversation history. |

Matthew uses explicit CTO, product-manager, and designer agents when they help. They are workflow choices. One person or agent can cover several roles on a small task.

A **Git worktree** is another working folder linked to the same Git repository. Give each implementation agent its own branch and worktree. This reduces accidental edits to the same files. It is not a security boundary. Worktrees also do not automatically exist on another machine; a VPS needs its own clone and branches.

Set separate test ports and test databases when agents run apps in parallel. Do not let two agents run conflicting database migrations against the same shared database. Choose one integrator. It reviews and combines the branches, resolves conflicts, and reruns the combined tests. Separate tests passing do not prove that the combined app works.

You can tell a Herdr lead:

```text
Read the approved plan. Create separate worktrees for the independent backend and frontend tasks. Open one agent per task in a named tab. Give both the same API contract and acceptance criteria. Keep product questions in this lead tab. Do not let both agents edit the same branch. Integrate and test the combined result before review. Ask before adding paid services or changing production.
```

An agent can start helpers and receive reports even when they use different models. Keep the team small enough that the lead can check its work.

## 13. Understand the app you are building

You do not need to become a programmer first. You do need enough understanding to ask whether the app does what you intended.

| Concept | Plain meaning |
| --- | --- |
| Client or frontend | The page or mobile screen the person uses. For example, it shows your account balances. |
| Server or backend | Code that checks identity, enforces rules, and saves data. It runs on your host. |
| API | A defined way for programs to request actions or data. A screen can call an API to save a balance. An agent can later call the same API. |
| Request and response | The client sends a small data package, often JSON. The server returns a result or an error. |
| Database | Persistent storage for structured records. A process's RAM and temporary files are not a reliable database. |
| Data model | The main records and how they relate. A user can track several accounts. Each account can have balances for several dates. |
| Schema | The required structure of the data. A balance needs an account, an amount, a currency, and a date. |
| Model in application code | A representation of data such as a `AccountBalance`. This use of "model" differs from an AI model. |
| Migration | A controlled change to the database schema. It may affect existing records. |
| Separation of concerns | Keep presentation, business rules, storage, and external integrations in clear parts. |
| MVC | Model-view-controller: one way to separate data, presentation, and request handling. Modern stacks can use different names for similar responsibilities. |
| Object-oriented programming | Organizes related data and behavior in objects. It is one coding style, not a requirement for every feature. |

The frontend can do calculations and immediate input checks. The backend must still check permissions and validate important data. Anyone can modify a browser request. Hiding a button does not secure an API.

Ask Diagram Design to show which data moves between the client, API, and database. Ask it to label who owns each record and which actions trigger writes. A finance tracker must check that you own an account record before it returns or changes a balance.

### APIs, CLIs, and MCP use the same application rules

If you use FastAPI, it can describe request and response schemas and publish an OpenAPI specification. That gives a CLI or another client a documented contract. A **CLI** can turn a task such as saving a balance into a command. An **MCP server** exposes selected tools through Model Context Protocol so a compatible agent can call them.

These interfaces should share the same application rules or call the same authorized API. They should not implement three different versions of the business logic. Stable operation names and typed payloads make integration easier. FastAPI does not automatically create a safe CLI or MCP server. Each still needs authentication, per-user authorization, validation, error handling, and tests. Do not expose every API operation as an agent tool by default. [FastAPI features](https://fastapi.tiangolo.com/features/).

To use Matthew's web app setup, give your coding agent the [public Agentic App Bootstrap](https://github.com/matthewliu/matt-agentic-app-bootstrap) and ask it to follow the local setup in the README. The bootstrap creates starter files for the web app, the API, and tools that let agents use the API. Try the app on your computer before you create its GitHub repository or configure hosting.

To add a feature or a theme, give the agent the [Agentic App Recipes](https://github.com/matthewliu/matt-agentic-app-recipes) catalog and name the recipe. The catalog lists the accounts and costs for each recipe.

### Matthew's usual stack

A **stack** is the set of languages, frameworks, and services an app uses. Matthew prefers Python with FastAPI for the server and React for web interfaces, including on phones. Agentic App Bootstrap gives you starter files for that web stack, with React as an option. When a project needs a native phone app, Matthew often starts with React Native.

Choose the stack that fits your product and team. You can use the same skills to research, plan, build, and review an app in another stack. Give the agent your project's build and test commands so it can adapt the examples.

- **Python** for backend code. Matthew values its development speed and library support. Rust, Go, and TypeScript can also fit. Choose based on the product, team, hosting, and dependencies.
- **FastAPI** for a documented, API-first backend. Typed request models can make later agent integrations easier. They do not supply authorization automatically.
- **PostgreSQL** is Matthew's preferred database. Use it for the main records, such as users, accounts, and balances. Keep development, preview, and production data separate.
- **Cloudflare** for static files such as images and videos. Matthew prefers [Cloudflare R2](https://developers.cloudflare.com/r2/) to store files. [Cloudflare Images](https://developers.cloudflare.com/images/) and [Cloudflare Stream](https://developers.cloudflare.com/stream/) can resize images and stream video. Alternatives include [Amazon S3](https://aws.amazon.com/s3/), Google Cloud Storage, and your host's own storage. Keep large files in file storage, not in the database. Save each file's address in the database.
- **React** for browser interfaces. JavaScript and TypeScript are useful for interaction, animations, and browser behavior. A full JavaScript stack is a valid alternative.
- **React Native with React Native Web**, often using Expo, when a shared mobile and web codebase is justified. Some features still need platform-specific code, testing, and store releases. Discuss this before assuming a native app.

A vector database stores numerical representations for similarity search. It can help search documents by meaning. It is not required merely because the app uses AI. Start with PostgreSQL. Consider its vector extension or a separate vector service only for a demonstrated retrieval need.

### Python virtual environments

Give each Python project its own `.venv`. One app may require a different package version from another. A virtual environment keeps those package sets separate. It does **not** prevent code from reading your files, using the network, or accessing secrets available to your account. [Python `venv` documentation](https://docs.python.org/3/library/venv.html).

For a new project, the agent can use commands like these in the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The activation command above is for a POSIX shell. Ask the agent for the correct Windows command if needed. The requirements file must already be reviewed and appropriate for that project. Packages can run code during installation. Use maintained dependencies and a reproducible dependency lock. Do not copy a laptop's virtual environment to Linux. Recreate it on the target machine. Commit the dependency definitions, not `.venv`.

## 14. Use GitHub without losing your work

[![GitHub holds main and a feature branch. A pull request collects reviews from AI reviewers, Matthew, and a friend before the merge. On the laptop or VPS, each worktree folder holds one branch.](assets/github-flow.svg)](assets/github-flow.svg)

**Git** tracks code versions on a computer. **GitHub** stores repositories online and adds collaboration, review, and automation. A **repository**, or repo, is the project's tracked files and history. Private repos still need careful credential handling.

| Action | Meaning |
| --- | --- |
| Clone | Make a local copy of an online repo and its history. |
| Branch | A named line of work, separate from the main line. |
| `git add` | Select changes for the next commit. It does not upload them. |
| Commit | Save a named snapshot in local Git history. It does not necessarily reach GitHub. |
| Push | Upload commits to the remote repository. |
| Pull | Fetch remote changes and combine them with the current branch. Check for local work first. |
| PR, or pull request | A proposal to combine one branch into another. It shows the changes and review discussion. |
| Merge | Combine the approved work into the target branch. This can trigger a deployment. |
| CI, or continuous integration | Automated checks that run on changes, such as tests, lint, and builds. |

A simple sequence is: make a branch, edit, test, inspect the diff, stage the intended files, commit, push, open a PR, review, and merge when approved. The **diff** is the list of changed lines. CI checks only what it was configured to check. A green badge does not prove the app is correct or secure.

Ask the agent to explain each step the first time. Avoid `git add .` when the folder contains unrelated or sensitive files. Git is not a complete backup for untracked data, databases, or local secrets. Never put `.env`, private keys, or recovery phrases in a commit. Removing a secret from the latest file does not remove it from history. If a secret is exposed, revoke it first.

Your app should live in your own repo. Matthew is happy to help and can be invited as a collaborator on that repo with the access you intend. Do not give him your personal login or make him an administrator by default.

## 15. Review, test, and write a readable PR

After `/ce-work`, use **Herdr code review**, not Herdr research, to examine the implementation. Keep CE's required checks. If the workflow must review before publication, have an outer lead use CE's supported `mode:return-to-caller`, then own review and delivery. Do not silently bypass CE's review requirements.

[![Example panel with five providers. Herdr Code Review gives the same completed change to each available reviewer. The lead verifies the findings and retests accepted fixes.](assets/herdr-code-review-fanout.svg)](assets/herdr-code-review-fanout.svg)

The personal defaults can start `/herdr-code-review` automatically after CE work. Fresh models receive the same change, requirements, and test evidence. They report independently. The lead verifies findings, applies accepted fixes within its authority, and tests the changed result. It does not count the builder's own confidence as an independent review.

#### Example: the reviewers disagree (made-up)

Suppose the shopping app adds a button to save a price alert.

| Reviewer | Finding | What the lead did |
| --- | --- | --- |
| Codex | A signed-in user can change another user's price alert. | Wrote a test that tries it. The test failed. Fixed the server check. Accepted. |
| Claude | The alert appears active before the server saves it. A failed save leaves the wrong state. | Accepted. The screen now updates after the save succeeds. |
| Gemini | A double tap can create duplicate alerts. | Grok said this cannot happen. The lead wrote a double-tap test. It saved twice. Accepted. |
| Grok | Move the app to a different database. | Rejected. Out of scope for this change. |
| Muse | Rename a variable. | Skipped. Style only. |

Two reviewers disagreed about the double tap. A test settled it, not a vote. A teammate then read the PR and approved it.

Have the lead record the exact reviewed commit or diff. New edits can invalidate a review. A missing reviewer is a coverage gap. A review is not permission to merge or deploy.

Require tests that matter: the main action, invalid inputs, access by the wrong user, failure recovery, and the combined frontend/backend behavior. Also inspect a phone-size demo. Use fake accounts and data. Ask for a list of checks that failed or were not run. Screenshots help with visual review but do not replace behavior tests.

Use this PR structure:

```markdown
## Executive summary

What user problem or objective does this change address?
What will the user be able to do after it ships?

## Solution and reason

What did we choose, and why?
Include the evidence or trade-off that matters to the decision.

## Scope

What is included?
What was completed?
What is excluded or still unfinished?

## Validation and risks

Which tests and manual checks passed?
Which failed or were not run?
What security, data, migration, or compatibility risks remain?

## Human next steps

Who must review or approve this?
Where is the preview, and what should the person try?
What is the deployment and rollback plan?

## Change details

List file-level details only where they help the reviewer.
```

People can also review a PR. Add Matthew or a friend as a reviewer on GitHub. They can comment on a line, request changes, or approve. Read the executive summary and human next steps. Test the demo. Ask questions when the behavior differs from your intent. Do not merge only because several agents agreed.

### Merge and deploy are separate decisions

1. Confirm that the PR contains only the intended change. Check for secrets and unexpected files.
2. Read the summary, review findings, test results, and remaining limits. Try the preview yourself.
3. Approve merge only when the scope and evidence are acceptable. A reviewer can request fixes. The implementing agent should verify those fixes before asking again.
4. Merge the PR into the intended main branch. Protect that branch and require meaningful CI checks where your GitHub plan permits them.
5. Deploy the merged revision through the chosen host. Some hosts deploy automatically when main changes. Know that trigger before merging.
6. Run production smoke checks: the app loads, login works, the main action works, and unauthorized access fails. Check error logs without printing credentials.
7. Watch for regressions. Use the prepared rollback if a critical check fails. Handle database migrations separately from code rollback.
8. Update `PROJECT-STATUS.md` with the release, verified behavior, known limits, and next decision.

Use [`/ship-feature`](../../skills/ship-feature/SKILL.md) after review. The lead checks whether the work produced a lesson worth keeping with `/ce-compound`. It also lists completed research and specs that can go into `docs/archive/` and the worktrees this run can remove. After the approved PR merges, it verifies the archive copy before cleanup. Keep private archives out of public sync. You can approve each merge or grant permission to merge when the agreed checks pass. Approve any deployment separately.


## 16. Keep secrets out of chat and source code

A **secret** is a value that grants access: an API key, database password, session cookie, private SSH key, or OAuth client secret. **Configuration** means the settings that control an app. An **environment variable** is one way to supply a setting to a running program. A `.env` file is a local text file that a configured loader can use to set those variables.

Matthew prefers ordinary product settings in a typed configuration module, a versioned config file, or a database. Keep secrets separate. Environment variables can still hold non-secret deployment settings such as a port or environment name. They are not exclusively secrets. Follow the host's required interface rather than treating every non-secret environment variable as a defect.

| Kind of value | Example | Usual place |
| --- | --- | --- |
| Product rule | Maximum number of price alerts on a free account. | A documented configuration module or database. |
| User preference | A user's chosen display units. | The user's database record. |
| Deployment setting | The server's port or environment name. | Host settings or environment variables. |
| Secret | A provider API key or database password. | Secret manager, provider settings, or a protected local `.env`. |

A constant near the top of a Python module can be fine for a small fixed rule. Do not scatter copies of the same setting through the code. Define and validate settings in one place. A non-secret setting can still be sensitive if it changes authorization or disables a security check.

Use service-scoped names such as `OPENROUTER_API_KEY` when that is the provider. Use separate development and production credentials. Prefer a secret manager or the hosting service's secret settings. A local `.env` file can be convenient if it is excluded from Git, restricted, and never attached to a chat. Enter the secret directly into that file with your editor, or into the provider's secret field. Let the agent create the variable names with empty placeholders first. Do not ask it to read the completed file, print the process environment, or include values in debug logs. Secret managers and hosted secret settings are also valid; `.env` is not the only permitted place. `.env.example` contains names and harmless placeholders only.

Browser-delivered variables are public to the browser. Build tools may embed values with prefixes such as `VITE_` or `NEXT_PUBLIC_` into the frontend. Never put a private provider key there. A server-side environment variable can also leak through logs or an agent with sufficient access. Environment variables are storage and configuration mechanisms, not a complete security boundary.

An **access token** is a digital credential used instead of your password. Scope it to the required service or repo, set an expiry when supported, and know where to revoke it. A **public SSH key** can be registered with a server. Its matching **private key** must remain private. Do not share one owner's broad token among friends.

## 17. Add login without inventing your own security system

**Authentication** asks, "Who are you?" **Authorization** asks, "What are you allowed to access?" A valid Google login does not automatically give the user permission to see every record in your app.

Use Google login through OpenID Connect with a maintained library. Logto, an identity service, is another option. Matthew tried both and prefers Google login. Google identifies the person; your app must still enforce its own access rules. Avoid writing a password-storage or token-validation system from scratch. [Google OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect).

For a Google web login, ask the agent to guide you through these actions. The agent should prepare the callback URLs and variable names before you open the console. It must not ask to see the client secret.

1. Open [Google Cloud Console](https://console.cloud.google.com/) in your own account. Check that you are in the intended personal or corporate account.
2. Use the project picker at the top. Create a separate project for this app, or select the intended existing app project. Give it a recognizable name.
3. Find **Google Auth Platform** through the console search. If setup is not complete, select **Get started**.
4. Open **Branding**. Enter the app name and required contact details. Use your own details, not Matthew's. Add verified domains and policy links when Google requires them.
5. Open **Audience**. Use **External** for an app that accepts personal Gmail users. **Internal** is limited to an eligible Google Workspace organization. For a testing app, add the intended test users. Corporate policy can still block access. [Consent and audience setup](https://developers.google.com/workspace/guides/configure-oauth-consent).
6. Open **Clients**, then **Create client**. Select **Web application** for this web-server setup. Use separate clients for development and production when practical.
7. Enter the exact authorized redirect URI from the chosen login library. Add JavaScript origins only if that implementation requires them. An origin is a scheme, host, and optional port; a redirect URI includes its required path. Do not guess either value.
8. Create the client. Record its client ID. Put the client secret directly into the backend's `.env` or hosted secret settings. Do not paste it into the agent conversation or frontend code. [Create OAuth credentials](https://developers.google.com/workspace/guides/create-credentials).
9. In **Data Access**, request only the scopes needed for identity, typically `openid`, `email`, and `profile` for this flow. Gmail, Drive, and Calendar permissions are separate features. Do not request them for simple login.
10. Have the agent configure the maintained backend library, session cookies, callback validation, and per-user access rules. Use the variable names expected by that library. The backend must validate tokens; the frontend cannot declare itself logged in without server checks.
11. Test login with an allowed account, a disallowed account if the app is restricted, logout, an expired session, and access to another user's records. Test both the local callback and the deployed HTTPS callback.
12. Before inviting more users, check **Audience** and the current publishing or verification requirements. Do not assume that adding test users completed production approval. Keep development and production credentials separate.

Console labels can change. The agent should use current Google instructions if the menu differs. It should stop for your sign-in or consent, not bypass a warning. You can revoke a client secret or user grant later through the relevant Google settings.

Google uses the redirect URL to return the login response. A wrong URL causes an error. A maintained library helps validate the returned tokens and tie the response to the login session. Configure PKCE where applicable. PKCE helps stop a stolen login code from being used by another client. Corporate administrators may restrict third-party apps. Do not work around their policy. [Google web-server OAuth guide](https://developers.google.com/identity/protocols/oauth2/web-server).

## 18. Deploy the finished app (Render preferred)

The coding VPS is your development computer. Render is Matthew's preferred home for the app your users visit. It is not the only option. You can use Render without renting a coding VPS.

| Place | What runs there | What happens when your laptop closes |
| --- | --- | --- |
| Laptop development | Agents, source files, and a test app. | Work pauses if the laptop sleeps. |
| Always-on Mac Mini | Development agents and tests on that Mac. | Work can continue if the Mac stays awake and online. |
| Coding VPS | Development agents, builds, and test environments on a rented Linux machine. | Work can continue on the server. |
| Production hosting | The released app and persistent data used by real people. | Users can keep using it independently of your laptop. |

Render, Railway, Fly.io, and similar platforms manage much of the hosting infrastructure. AWS and Google Cloud offer several levels of managed services and infrastructure. They usually require more choices and operating knowledge. These are deployment options, not synonyms for a coding VPS.

Matthew prefers Render after Railway's October 2026 security incident. Railway reported unauthorized access to internal Railway systems. It told all customers to revoke and replace sensitive credentials stored on Railway before 21 October 2026. [Railway, 23 October 2026](https://railway.com/changelog/2026-10-23-october-21-security-incident). Any host can have an incident. Wherever you deploy, keep each secret scoped to one service and know how to replace it quickly.

Start with Render unless the app has a reason to choose another platform. Never run production on the same unrestricted development account just because it is convenient.

Create your own Render account and workspace. Review the total monthly cost before selecting paid resources. Connect only the GitHub repos Render needs. Prefer a staging or preview app before production.

For a basic FastAPI service, the agent should do the steps below. For another language, follow Render's guide for that language.

1. Push the reviewed code to your repo.
2. Create a Render Web Service for the intended branch and project folder.
3. Select a supported Python version and a reproducible dependency install.
4. Set the start command for the actual module and app object.
5. Add a health endpoint: a URL that reports whether the service is ready. Verify the deployment.

Render's simple example uses `pip install -r requirements.txt` and `uvicorn main:app --host 0.0.0.0 --port $PORT`. These are examples. A different folder or module needs a different command. [FastAPI deployment](https://render.com/docs/deploy-fastapi).

Then configure the rest of your app:

- Host the frontend as an appropriate static site or web service.
- Create a PostgreSQL database in the intended region. Use its internal connection where supported. Restrict external access.
- Put server secrets in Render's Environment settings. Keep secret values out of a committed `render.yaml`.
- Keep staging and production databases and credentials separate.
- Use durable file storage for uploads, such as Cloudflare R2 or Amazon S3. A temporary service filesystem can lose files during a replacement or deploy.
- Review the HTTPS domain, Google callback URLs, cookies, and allowed frontend origins. CORS is a browser access rule, not user authorization.
- Back up the database and test a restore with dummy data. Confirm the selected plan's retention and recovery features.
- Test a deployment rollback. Database changes may need a separate recovery plan; redeploying old code does not undo a migration.

Render supports paid PostgreSQL recovery features and environment-variable management, but you still own app permissions, data retention, and access grants. Confirm the plan and settings. [PostgreSQL setup](https://render.com/docs/postgresql-creating-connecting), [environment settings](https://render.com/docs/configure-environment-variables).

Keep automatic deployment disabled or pointed at the intended protected branch until you understand the trigger. Ask before the first public release. Confirm what data the app stores and who can delete or export it.

## 19. Optional: rent a coding VPS

Matthew uses Hetzner. A VPS runs even when your laptop is asleep. It is useful for longer work while you are at dinner, traveling, or away from your desk. You still need internet access to give new instructions. Without flight Wi-Fi you cannot monitor it, though an already running task can continue.

A VPS can reduce exposure to personal laptop files if you keep those files and credentials off it. It still holds source code, model credentials, and any GitHub or deployment access you give it. An agent running as root can control the whole server. A compromised server can use its credentials against other services. Tailscale does not remove those risks.

A small rented machine can be slower than a modern laptop. Parallel installs, browsers, tests, and builds can exhaust RAM. Remote interaction also adds latency. This does not necessarily make the hosted model itself slower.

For several active agents, start the sizing discussion around 4-8 virtual CPUs, 16 GB of RAM, and 100-160 GB of SSD storage. Consider 32 GB of RAM for several browser sessions or heavy builds. This is a planning suggestion, not a measured minimum. Matthew has seen memory pressure on a smaller server. Do not copy that smaller size just to minimize the bill. His own server upgrade is a separate task. Browser-heavy work or five agents may need more. Check your chosen project and current provider prices before buying. Monitor RAM, swap, CPU, and free disk. Increase capacity or reduce concurrency when checks show pressure.

### Setup sequence for the agent

1. Explain the selected server size, region, Linux release, monthly cost, and backup cost. Get approval before creating it.
2. Create a supported Ubuntu long-term support (LTS) server in your own Hetzner account. Use an SSH public key at creation.
3. Verify the server identity through the provider console. Patch the OS and reboot if needed before relying on it.
4. Create a separate coding user. Do routine work without root. Keep administrator access separate.
5. Install Tailscale and join your own tailnet. This runbook requires that private network before you use the server for remote development.
6. Verify a second working SSH path through Tailscale before restricting public access. Keep the provider console available for recovery.
7. Apply the approved provider and host firewall rules. Restrict SSH to the intended private path. Disable password and root SSH login only after the replacement login is verified. Do not publish agent, database, or browser-debugging ports.
8. Install the new `herdr-core`. No Herdr desktop app is needed on the VPS.
9. Install and authenticate each selected coding CLI, Git, GitHub CLI, project runtime, and required skill on that server.
10. Clone the project with the access needed for that project. Recreate its virtual environment and dependencies. Use test credentials.
11. Add the server to laptop Herdr with a clear name such as `coding-vps`. Create a remote workspace and verify the machine label.
12. Start a harmless test agent remotely. Close the laptop's Herdr window and reconnect. Confirm the agent is still there.

Use [Hetzner's server guidance](https://docs.hetzner.com/cloud/servers/getting-started/creating-a-server/) and [Herdr core instructions](https://herdr.dev/core/). The agent must verify current commands and recovery steps. Do not use an unattended firewall recipe without a working fallback.

Keep the server's SSH key separate from laptop keys where possible. Do not mount your whole laptop home folder onto it. Do not enable SSH agent forwarding by default. A coding VM is a stronger host separation than a Python virtual environment, but all projects under one unrestricted coding user can still affect each other. Higher-risk projects may need separate users, containers with enforced limits, or separate VMs. A container is not automatically safe when given host mounts or a Docker socket.

## 20. Understand Tailscale and SSH

**SSH** is an encrypted connection to another computer. It can provide terminal access and control. **Tailscale** builds a private network among your approved devices. That network is called a **tailnet**. A mesh network lets devices reach one another without putting every service on a public address.

[![The laptop, phone, and VPS join one tailnet and connect through encrypted tunnels. Tailscale's coordination service helps devices connect. A relay carries traffic when a direct path is blocked. GitHub, AI providers, and Render stay on the public internet.](assets/tailscale-mesh.svg)](assets/tailscale-mesh.svg)

Tailscale provides encryption and access policy. Its normal service also uses a hosted account and coordination service. Some connections use encrypted relays when a direct connection is unavailable. It does not make your provider accounts or model calls self-hosted. Ask the agent to explain the actual path. [How Tailscale works](https://tailscale.com/how-it-works).

Set up your own tailnet:

1. Create your own Tailscale account using a sign-in method you control.
2. Enable strong account authentication and keep recovery methods safe.
3. Install Tailscale on the laptop and sign in.
4. Add the VPS, if selected, to the same tailnet through its documented login flow.
5. Add your phone using the official app and the same intended tailnet.
6. Review the device list and remove unknown devices.
7. Have the agent set a minimal access policy for the required connections. Do not assume every device should reach every other service.
8. Test the approved connection and a connection that should be denied.

Tailscale installation alone does not close public SSH or protect a public web app. A Render site remains reachable according to its own settings. Tailscale also does not stop an authorized agent from misusing its account. [Tailscale quickstart](https://tailscale.com/docs/how-to/quickstart).

You can use ordinary SSH over Tailscale addresses, or Tailscale SSH on a supported server. Tailscale SSH is a separate feature with its own policy. Its server support depends on the OS and Tailscale variant. A normal Mac app install does not imply that feature is available. Use a verified supported path. [Tailscale SSH](https://tailscale.com/docs/features/tailscale-ssh).

## 21. Optional: connect your phone

Use the official Herdr mobile app linked from [Herdr mobile](https://herdr.dev/mobile/). Current documentation describes direct SSH access to each machine's new core. There is no Herdr account or Herdr relay in that connection. Tailscale can provide reachability away from home.

1. Install Tailscale on the phone and join the intended tailnet.
2. Confirm that the target computer is on, awake, and reachable.
3. Let the setup agent explain the server address, SSH user, and authentication method. Approve the intended access.
4. Add that host through Herdr mobile's current SSH connection flow. Use supported Tailscale SSH or a separately authorized SSH key. Follow the current UI; do not invent a pairing-code command.
5. Add the other host only if you want it reachable from the phone. Herdr can suggest known hosts; a suggestion is not approval.
6. Check that laptop and VPS agents have clear machine names.
7. Send a harmless prompt, read its result, and test Esc or interruption.
8. Disconnect and reconnect. Test from cellular data with Tailscale active.
9. Check the actual notification behavior with the app in the background. The documentation confirms in-app banners while open; do not rely on untested background push alerts.

The phone is a control device. The host still runs the job. A sleeping laptop becomes unavailable; the VPS can continue. A disconnected network can hide progress while the host continues, but an API outage can stop the task itself. Lock the phone, enable device protection, and know how to revoke its network membership and SSH credential. Removing one access route does not necessarily revoke another.

Matthew is still validating his mobile setup. Treat this stage as optional. Keep desktop and SSH recovery paths until your own test passes. You do not need Collie or an old web pairing link for this documented native-core path.

Herdr's advantage for Matthew is one interface across several projects, providers, and machines. Claude Remote Control and desktop computer-use tools can be useful too. Do not assume Herdr supplies less authority or stronger security: its SSH access can be powerful. Review the actual granted permissions.

## 22. Plan locally, then hand off when you leave

Matthew often does product work and planning on the laptop. He can code locally too. Before dinner, a trip, or a long flight, he asks the lead to hand a bounded implementation task to a VPS agent. An always-on Mac Mini at home is another development host if it stays powered, awake, and reachable. It is still local to that computer; it is not a public app host by default.

This is a **handoff**, not automatic live synchronization. The agent should save:

- The repo, branch, commit, and any uncommitted work that must be preserved.
- The approved spec and plan paths.
- The exact next task, exclusions, and acceptance checks.
- Test results, open questions, and permitted actions.
- How to report back and what must wait for human approval.

Push the authorized branch so the VPS can fetch it. Do not assume uncommitted files reached GitHub. Resolve local changes explicitly without stashing or deleting another agent's work. Start the remote agent in the correct clone and branch. Verify it can read the handoff and has begun the intended task. Then pause the old task owner so both do not implement the same work.

Say:

```text
I am leaving my laptop. Save the current plan and state. Hand implementation of the approved tasks to a fresh agent in my coding-vps workspace. Use its own branch and worktree. Keep personal data and production secrets off that machine. Verify that it received the task and started. Tell me what can continue without me, what is blocked, and how I can check from my phone. Do not merge or deploy while I am away unless I explicitly authorized that release.
```

Always ask the lead to show which host is working. Git commits, model conversations, dependencies, and running services are different kinds of state. A Git push does not transfer all of them.

## 23. Keep a security and maintenance workspace

A dedicated Herdr workspace can track your machines and security work. Daily vulnerability checks can be useful. Have it propose patches before it upgrades or restarts machines.

Ask the agent to inventory OS versions, browser versions, coding tools, Node, Python, project lockfiles, and each virtual environment. Use official advisories to check affected versions and actual installed versions. A **CVE** is an identifier for a reported vulnerability. A social post alone is not proof that your machine is affected.

The daily report should name the affected machine or project, installed version, fixed version, exposure, urgency, source, and proposed action. Supported distributions can backport a fix without using the newest upstream version number. Check the vendor advisory before declaring a system vulnerable.

Use a staged patch process: save work, back up important data, patch a low-risk target, run tests, verify services, then roll out. Separate routine patches from breaking runtime upgrades. Schedule reboots and production changes with a recovery path. Check bundled browsers as well as Chrome, and check every project environment rather than only system Python.

Enable available dependency alerts, secret scanning, account MFA, and device updates. Use Cloudflare's audit skill for application review. Keep a record of unresolved findings. A scan with no findings does not prove safety. A skills file does not schedule a daily task; set up and test a scheduler separately if you choose that automation.

If you use Grok Bot for everyday routines, research, Notion, Gmail, or Calendar, it can report issues through integrations you approved. That account's permissions are separate from Grok Build's coding CLI and from Herdr. Do not give all agents all of those integrations by default. Investment research is not a reason to grant transfer or trading authority.

## 24. Your first-project finish line

You are ready to use this workflow when you can observe these results:

- [ ] One chosen coding CLI signs in and completes a harmless task.
- [ ] A second chosen model can perform an independent review, or its absence is recorded.
- [ ] Herdr shows a project lead and a helper in separate named tabs. The helper can report back.
- [ ] The machine for each agent is clear.
- [ ] Skills are discoverable. Personal instructions use your identity and paths.
- [ ] Browser control completes a dummy task, or the manual fallback is documented.
- [ ] Any browser, file, or desktop access you chose has a recorded scope and a way to remove it.
- [ ] Research is saved with sources. You have read the recommendation and limits.
- [ ] The scope is approved. The plan has observable acceptance checks.
- [ ] Each builder has its own branch and worktree. Combined tests pass.
- [ ] A fresh review and accepted-fix checks are recorded for the final change.
- [ ] The PR explains the problem, solution, scope, tests, risks, and your next action.
- [ ] You can run the app and verify the main action yourself.
- [ ] The preview uses fake data. Secrets are absent from Git and chat.
- [ ] Before a real release, login permissions, backups, restore, spending, and rollback are checked.
- [ ] If selected, the VPS continues a harmless task after the laptop disconnects.
- [ ] If selected, the phone reconnects over cellular and shows the correct host's agents.

If something breaks, tell the lead the last action and the observed error. Ask it to inspect before reinstalling, restarting daemons, or rebuilding a machine. Keep your handoff, branches, and backups. That is often enough to recover without starting over.

Matthew is waiting to see your first project. Send him your GitHub handle, a short product description, and the first PR or preview. He is happy to collaborate and can use his agents to help review the work with your permission.

## Setup agent's final handoff

At the end of setup, provide a short note with:

1. The installed tools, versions, official sources, and skill revisions.
2. The machines and project folders, with no credential values.
3. Which logins and model calls worked. List unavailable providers.
4. Browser-control test results and the actual browser/profile used.
5. The selected layout, theme, and backup locations.
6. The instruction files loaded by each agent.
7. Approved recurring costs and any limits or alerts still missing.
8. Tests completed, failures, and actions that still need the owner.
9. How to resume, revoke access, restore settings, and remove optional services.
10. The next small project task the owner can approve.

Do not mark a step complete because a command was suggested. Mark it complete only after the intended result was observed.
