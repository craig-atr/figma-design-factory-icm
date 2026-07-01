# extraction-codebase.md — Layer 3 (Stage 02 reference, Mode B)

How to extract a normalized design inventory from a codebase. Prefer authoritative source
files (design tokens, theme config, component definitions) over guessing from rendered
output.

## Orient first

Run `../../scripts/scan_sources.py` (or inspect manually) to get the file tree and the
candidate style/config files it flags. Identify the framework and styling approach:
- **Framework:** React/Next, Vue/Nuxt, Svelte, Angular, plain HTML, etc.
- **Styling:** Tailwind, CSS/SCSS, CSS-in-JS (styled-components/emotion), CSS Modules,
  design-token files (`tokens.json`, DTCG, Style Dictionary), UI kit (MUI, shadcn, etc.).

## STYLE to capture (from the most authoritative source available)

Priority order:
1. **Design token / theme files** — `tailwind.config.*`, `theme.*`, `tokens.json`,
   CSS custom properties (`:root { --color-… }`), Style Dictionary output. These are
   ground truth; capture exact values and token names.
2. **Global stylesheets** — base typography, spacing utilities, resets.
3. **Component styles** — for values not defined centrally.

Capture: color tokens (with names), type scale (family/size/line-height/weight), spacing
scale, radius scale, shadows, breakpoints. Because these are exact, mark them `exact`
(unlike screenshots).

## STRUCTURE to capture

- **Routes / pages** in scope (from router config or `pages/`/`app/` dirs).
- **Component inventory**: reusable components, their props/variants, and where they're
  composed. Map prop-driven variants (e.g. `<Button variant="primary" size="sm">`) to
  Figma component variants.
- **Per-screen composition tree**: which components compose each in-scope screen, in DOM
  order, with layout containers (flex/grid) and their direction/gap/padding.
- **States**: hover/focus/disabled/loading/empty/error where defined in code.
- **Content**: use real copy from the source where present; note dynamic/placeholder data.
- **Responsive behavior**: breakpoint-specific layout changes from media queries or
  responsive utility classes.

## Don't

- Don't run or build the project; read it statically.
- Don't apply the style override; record the codebase's actual style.
- Don't dump whole files into the inventory — extract the design-relevant facts with a
  file/line reference so it's auditable.

## Write into the normalized inventory format

Match the section order in `../03_design_spec/references/spec-format.md`:
`Screens → per-screen structure tree → component inventory → observed style facts (mark
exact vs approx) → gaps/ambiguities`.
