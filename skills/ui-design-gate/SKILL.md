---
name: ui-design-gate
description: "When an agent builds or redesigns a UI surface on web, iOS, or Android: ground the design in real product references, build it with Impeccable, and pass a screenshot and detector gate before the pull request."
---

# UI design gate

Use this skill for a new UI surface or a redesign. It adds reference grounding and a pull request gate around Impeccable. It does not replace Impeccable.

- Impeccable is the main design skill. It shapes directions, builds, critiques, audits, and polishes.
- Refero finds real product screens, styles, and flows to copy or emulate.
- The sources in [references/inspiration-sources.md](references/inspiration-sources.md) supplement Refero.

Use the installed Impeccable and Refero commands by name. Do not copy or reimplement their steps. If Impeccable is not loaded, stop and report it.

Design for web, iOS, and Android from one token source. React Native with React Native Web is the usual cross-platform starting point. Ask before assuming a single platform or a native client.

## 1. Ground the design before code

1. Read `PRODUCT.md` and `DESIGN.md`. If either is missing, ask the user before you create it. Use `/impeccable init` or `/impeccable document` to create it.
2. Find two or three real product references for the surface with Refero. Use the Refero MCP server when it is connected. Otherwise use the `refero-design` skill without the MCP server.
3. If Refero is unavailable or has no good match, use [references/inspiration-sources.md](references/inspiration-sources.md). Record which sources you used and which you could not open.
4. For each reference, record its source link and the exact element to emulate. Examples: the navigation pattern, the density of a list, or a transition. Do not copy a brand's logo, illustrations, or text.
5. Describe the target with concrete facts: layout, components, data, and states. Do not use vague words such as "premium" or "modern" as the design brief.

Keep one token source in code for fonts, type scale, colors, spacing, radii, shadows, motion, and the grid. Document it in `DESIGN.md`. Use one spacing scale, such as 4 px or 8 px. Do not mix scales. The official design systems in the sources file are references for tokens and accessibility. The project's tokens and `DESIGN.md` win when they differ.

## 2. Pick a direction with Impeccable

Use `/impeccable` for new work. The `craft` command is a deprecated alias. Do not use it.

Follow Impeccable's direction round. Show three or four distinct directions for a new interface. For a redesign, compare three to five variants when the options differ enough to help the decision. Cite the references behind each direction. When the user is in the loop, wait for a pick before the full build.

## 3. Build and refine with Impeccable

Build the picked direction with `/impeccable`. Then run `/impeccable critique`, `/impeccable audit`, and `/impeccable polish` on the changed surfaces. Fix the verified findings.

Before the gate, check the three items in [references/anti-slop-checklist.md](references/anti-slop-checklist.md). Impeccable's detector does not catch them.

## 4. Pass the gate before the pull request

Do not open the pull request until every check below passes or has a recorded reason.

### Detector

For web UI, run Impeccable's detector on the changed files and on the running page at both sizes. Use the detector that ships with the installed Impeccable skill, at `<impeccable skill folder>/scripts/impeccable`. `npx impeccable` downloads the npm release, which can be a different version.

```bash
impeccable detect --json <changed UI files>
impeccable detect --json --viewport 390x844 <running page URL>
impeccable detect --json --viewport 1440x900 <running page URL>
```

List the changed UI files with `git diff --name-only <base branch>...HEAD`. The `--changed` option scans only uncommitted files, so it returns nothing after a commit. The `--viewport` option applies only to a URL scan.

Each run must exit 0 with no findings. Advisory findings do not count. An ignore needs a written reason in the pull request.

The detector does not scan native iOS or Android code. For native surfaces, use the `/impeccable audit` result as the check. If a React Native app has a React Native Web build, also run the URL scans on that build.

### Real device check

- Web: load each changed page in a real browser at 390x844 and 1440x900. Confirm that the scripts and styles load and the console shows no errors.
- iOS: run the change in the iOS Simulator.
- Android: run the change in the Android Emulator.
- Exercise the main flow and each applicable state. Record the device, viewport, and tested revision. Record what could not run.

### Screenshots in the pull request

Take a mobile and a desktop screenshot of each changed screen. For a native surface, take one per platform that changed. Use test data only. Do not show secrets, tokens, or personal data.

Save the screenshots in the pull request branch under `docs/work/<feature-slug>/screenshots/`. Embed them in the pull request body with GitHub links that name the commit SHA, in the form `blob/<sha>/<path>?raw=true`. A branch link breaks when closeout archives the feature folder. Label each screenshot with the screen, platform, and viewport.

### Pull request body

List the references used, the picked direction, the detector results, the devices tested, and any recorded ignores or gaps.
