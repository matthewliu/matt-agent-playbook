# Checks the detector does not make

Impeccable's detector already flags common generic patterns. Examples are overused fonts, gradient text, AI color palettes, nested cards, dark glow, icon tile grids, eyebrow chips, numbered section labels, monotonous spacing, and colors outside the design system. Run it. Do not repeat its rules here. List its current rules with `npx impeccable detect --list-rules`.

Check these three items yourself before the pull request.

## 1. Every state exists

Each interactive element and each data view has the states that apply to it.

- Web: hover, focus, active, and disabled.
- iOS and Android: pressed, disabled, and accessibility focus.
- Data views: empty, loading, and error.

Show each state with the tokens from `DESIGN.md`. Do not leave a state as a browser or platform default unless the design calls for it.

## 2. No unrequested copy

Do not add interface text that the user or the spec did not request. This includes taglines, explanatory lines under headings, disclaimers, marketing claims, and filler empty-state text. Write requested copy in the voice that `PRODUCT.md` describes.

## 3. No one-off style values

Every font, size, color, spacing value, radius, shadow, and motion value comes from the project's token source. The detector checks colors, fonts, font sizes, and radii against `DESIGN.md`. Check spacing, shadows, and motion yourself, and check every value when `DESIGN.md` lists no tokens. Search the changed files for raw values such as hex colors and pixel sizes. Replace each with a token. If no token fits, add one to the token source on the same spacing scale, update `DESIGN.md`, and record why.
