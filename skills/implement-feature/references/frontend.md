# Frontend and prototype approval

Start one frontend worker for a meaningful UI change. Give it the confirmed feature behavior, affected routes, visual context, and intended file scope. Give it a separate worktree when it will write in parallel with the backend. Have it check the app, component library, tokens, `DESIGN.md`, and `PRODUCT.md`. Follow Impeccable's workflow for new visual work or for an established design system. Use existing application code as evidence when a design document is missing. Ask before creating a product vision document.

## Explore when the design is open

Launch the worker while the lead plans the independent backend units. Have the worker build clickable mockups or an HTML prototype on a dev server. Let the user try the main flow and give feedback directly to the worker. Revise the prototype and show the new version. Use Impeccable's existing direction rounds. For early exploration, offer five distinct directions when useful and go up to ten if more choices help. Honor the user's preferred number and stop when the decision is clear.

Ask the user to approve a specific preview version. Record the approved revision or artifact, screens, relevant states, and any requested changes. Keep feedback drafts distinct from approved design decisions. While approval is pending, continue independent backend planning and any backend work that CE can scope to ready units.

## Put approved decisions into CE

- With one plan, update the shared CE plan with the approved design, frontend units, and observable acceptance checks. Preserve completed backend units and approved requirements.
- With two plans, create or update the linked frontend CE plan and give it to the frontend worker. Link the same approved design and versioned contract from both plans.
- If the approved design affects product behavior or the API, reconcile both assignments before starting the affected implementation. Give the frontend worker fixtures for the agreed API. Keep the backend and frontend scopes separate until integration.

Record the approver, approval decision, and exact preview revision or artifact in the plan that owns frontend implementation.

Use the prototype as evidence of the approved behavior and appearance. Review prototype code before reusing it in the application. Check the integrated site with the real backend, including applicable empty, loading, error, narrow-screen, and keyboard states.

## Keep the preview available

Give the user a clickable dev-server URL for comps and new screens. Use an existing dev command or a local server for a standalone prototype. Confirm the URL, route, revision, and main interaction from the user's viewing host. For a VPS, use an approved private forward. Check the installed Herdr browser commands before relying on them. Use a supported browser when the current client has no preview command.

Use test data and a separate dev port. Give the preview its own process and owner so it survives worker closeout. Keep it available through feedback. Record who will stop it and when.
