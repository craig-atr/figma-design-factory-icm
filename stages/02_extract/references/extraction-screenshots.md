# extraction-screenshots.md — Layer 3 (Stage 02 reference, Mode A)

How to extract a normalized design inventory from screenshots.

## Read every image

For each file in `sources/screenshots/`, view it and identify what screen/state it shows.
If filenames encode order or state (e.g. `02-dashboard-empty.png`), use that. Group
multiple shots of the same screen (states, breakpoints).

## STRUCTURE to capture (per screen)

- **Frame role & breakpoint** (guess device width from aspect ratio; note it's inferred).
- **Layout regions** top-to-bottom: header, nav, hero, content grid, sidebar, footer, etc.
- **Hierarchy tree**: nested regions → components → elements, with approximate order and
  alignment. Describe as an indented list, not pixel coordinates.
- **Component instances**: buttons, inputs, cards, tables, tabs, modals — with visible
  variants and states (default/hover/active/disabled/empty/error if shown).
- **Content**: real text where legible; mark placeholders otherwise.
- **Repetition**: note where an element repeats (list items, cards) so Stage 04 can make
  it a component.

## STYLE to capture (record as observed — do NOT restyle)

- **Colors**: sample the dominant hexes per role (bg, surface, text, accent, border).
  Approximate is fine; mark `approx`.
- **Typography**: relative sizes and weights (display > h1 > body…), apparent families
  (serif/sans/mono), casing.
- **Spacing rhythm**: apparent base unit and gaps (e.g. "≈8px grid").
- **Radius / elevation**: corner rounding, shadows, borders.
- **Iconography & imagery**: style (line/filled), presence of photos/illustrations.

## Confidence

Screenshots are lossy. Mark every measured value `approx` and every inferred structural
choice `inferred`. Do not fabricate exact tokens — Stage 03 will snap approximations to
real tokens.

## Write into the normalized inventory format

Use the same section order as `../03_design_spec/references/spec-format.md` expects:
`Screens → per-screen structure tree → component inventory → observed style facts →
gaps/ambiguities`.
