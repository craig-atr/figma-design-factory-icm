# design-system.md — Layer 3 (Reference: the target design system)

This is the **factory configuration**. It defines the design language every run should
produce, and it is the authority Stage 03 uses when a style override is requested. Fill
it in once during setup. It stays stable across runs.

> While any value below still reads `TODO`, the factory is unconfigured. Run
> `setup/questionnaire.md`.

## 1. Brand intent

- **Product / brand name:** TODO
- **Personality (3–5 adjectives):** TODO (e.g. calm, precise, editorial)
- **Reference products we admire:** TODO
- **Explicitly avoid:** TODO

## 2. Color tokens

Define semantic tokens, not just raw hex. Stage 04 creates these as Figma variables.

| Token | Light | Dark | Usage |
|-------|-------|------|-------|
| `color/bg/base` | TODO | TODO | page background |
| `color/bg/surface` | TODO | TODO | cards, panels |
| `color/bg/elevated` | TODO | TODO | popovers, modals |
| `color/fg/default` | TODO | TODO | primary text |
| `color/fg/muted` | TODO | TODO | secondary text |
| `color/border/default` | TODO | TODO | dividers, input borders |
| `color/accent/default` | TODO | TODO | primary actions |
| `color/accent/hover` | TODO | TODO | hover state |
| `color/feedback/success` | TODO | TODO | |
| `color/feedback/warning` | TODO | TODO | |
| `color/feedback/danger` | TODO | TODO | |

## 3. Typography

| Token | Family | Size | Line height | Weight | Usage |
|-------|--------|------|-------------|--------|-------|
| `type/display` | TODO | TODO | TODO | TODO | hero headings |
| `type/h1` | TODO | TODO | TODO | TODO | |
| `type/h2` | TODO | TODO | TODO | TODO | |
| `type/h3` | TODO | TODO | TODO | TODO | |
| `type/body` | TODO | TODO | TODO | TODO | default paragraph |
| `type/small` | TODO | TODO | TODO | TODO | captions, meta |
| `type/mono` | TODO | TODO | TODO | TODO | code, data |

Fonts must exist in the Figma account (see `figma-conventions.md` on font handling).

## 4. Spacing & radius scale

- **Spacing scale (px):** TODO (e.g. 4, 8, 12, 16, 24, 32, 48, 64)
- **Radius scale (px):** TODO (e.g. 0, 4, 8, 12, 999 for pills)
- **Grid / container:** TODO (e.g. 12-col, 1200px max, 24px gutter)
- **Default breakpoints:** TODO (e.g. 390 mobile, 768 tablet, 1440 desktop)

## 5. Elevation / effects

- **Shadow scale:** TODO (e.g. sm / md / lg with x,y,blur,spread,color)
- **Focus ring:** TODO

## 6. Component conventions

- **Buttons:** variants TODO (primary/secondary/ghost), sizes TODO, states TODO.
- **Inputs:** TODO
- **Cards:** TODO
- **Naming:** components use `Category/Name` (e.g. `Button/Primary`), matching the
  Figma layer-naming rules in `figma-conventions.md`.

## 7. Existing Figma library (if any)

- **Team library file / key:** TODO (leave blank to build from scratch)
- **Prefer reusing existing components:** TODO (yes/no)

If a library is set, Stage 04 reuses those components instead of recreating primitives.
