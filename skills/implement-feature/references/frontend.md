# Frontend and prototype approval

Start one frontend worker for a meaningful UI change. Give it the confirmed feature behavior, affected routes, visual context, and intended file scope. Give it a separate worktree when it will write in parallel with the backend. Have it check the app, component library, tokens, `DESIGN.md`, and `PRODUCT.md`. Follow Impeccable's workflow for new visual work or for an established design system. Use the existing components and design tokens. Follow the voice in `PRODUCT.md` for interface copy. Use existing application code as evidence when a design document is missing. Ask before creating a product vision document. Follow [`ui-design-gate`](../../ui-design-gate/SKILL.md) for reference grounding and the pull request gate.

## Compare clickable alternatives

1. Launch the frontend worker while the lead plans independent backend units. Read the prototype question in the approved spec. If a material choice is still open and the spec has no answer, use Loop to ask whether to compare journeys, visual treatments, or both.
2. Use Impeccable to shape the directions. For a new interface, show three or four distinct directions. For an existing interface, compare three to five variants when the options differ enough to help the decision. Follow a count the user already requested for that comparison. When comparing journeys, keep visual treatment consistent where possible. When comparing treatments, hold task steps and test data fixed. If both are open, compare them in separate rounds when that makes the trade-offs clearer.
3. Host the directions on a dev server with test data. For journey variants, give each option a route or direct link in a shared clickable preview. Make the links, controls, and transitions work through the journey under comparison. For visual-only variants, let reviewers switch among quick visual directions in one clickable preview with the same tasks and controls. Use fixtures for unfinished API work. Try each option's main action before sharing it. Build only the approved direction into the application.
4. Share the links with the user and any reviewers they name. Collect comments against a specific variant, screen, or step. Use Impeccable's in-browser feedback where available. Take labeled screenshots, recordings, or written notes when reviewers cannot annotate the preview. Revise the options and share the updated URLs. Use Loop to obtain the decision owner's approval for a specific version after feedback.

Keep implementation units that depend on the decision pending while the lead works on independent units. If the decision owner or a required reviewer cannot reach the clickable preview, report the access issue and keep approval pending. A prototype-only request ends with the preview and decision. Get build authorization before implementing the app if the user has not granted it.

## Put the approved version into CE

- Link the approved variant in the shared CE plan. Record its revision or saved runnable artifact, the approver, affected requirement IDs, and covered screens and states. In a unified spec and plan, record the approved choice under Key Decisions and close the matching Outstanding Question or blocker. Keep prototype files outside the plan. Preserve a version you can reopen for verification even if the dev server stops.
- Add frontend units, their owners, dependencies, and observable checks. If linked plans are needed for separate releases, reference the same design and API contract from each. Preserve completed backend units and approved requirements.
- If the approved flow changes a requirement or the API, confirm the change with the owner and update the plan and affected assignments before implementing them. Give the frontend worker fixtures for the agreed API. Keep files for concurrent writers separate until integration.

## Verify against the approved prototype

After connecting the frontend to the real API, exercise the same approved tasks and states in the integrated build. Compare the steps, outcomes, and visible feedback against the frozen prototype. Use comparable test data and viewport or device settings. Tie the result to the plan's acceptance checks. Resolve or get approval for material differences before calling the gate passed.

For web work, verify the main flow in a real browser at 1440 px and 390 px. Check keyboard operation, labels, visible focus, and applicable loading, empty, and error states. Use Chrome or Playwright for actions and screenshots. For native work, test the relevant iOS Simulator or Android Emulator build. Record the device and tested revision. Capture screenshots or recordings of the result. Record what could not run. Run Impeccable critique on changed UI before the PR and fix verified findings.

## Keep the preview available

Use the existing dev command or a local server for a standalone prototype. Confirm that the user and approved reviewers can reach the preview from their devices. Use a private forward when needed and authorized on a VPS. Check the installed Herdr browser commands before relying on them. Use a supported browser when the current client has no preview command.

Use test data and a separate dev port. Give the preview its own process and owner so it survives worker closeout. Keep it available through feedback and the integrated comparison. Record who will stop it and when.
