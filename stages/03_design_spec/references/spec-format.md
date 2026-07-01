# spec-format.md — Layer 3 (Stage 03 reference: the spec contract)

The normalized format that connects extraction (02) → spec (03) → build (04). Stage 02
fills the descriptive sections with source facts; Stage 03 resolves them into tokens and
adds the build detail. Keeping one format means later stages never care about the source
type. Sections, in order:

## 1. Run summary
- Override mode, target file, breakpoints, screens in scope.

## 2. Design tokens (final, tokenized)
Tables mirroring `design-system.md`: colors (with modes), typography, spacing, radius,
effects. Every value here is a real token — no `approx`. Stage 04 creates these as Figma
variables first.

## 3. Style-mapping table (audit trail)
| Source fact | Bucket | Target token | Mode rule applied | Note |
|-------------|--------|--------------|-------------------|------|
| `#3b82f6` primary btn | STYLE | `color/accent/default` | retheme | nearest accent |
| 3-col card grid | STRUCTURE | (preserved) | — | kept as-is |

## 4. Component library
For each reusable component:
- Name (`Category/Name`), purpose.
- Variants (as Figma component properties) and states.
- Anatomy: child elements, auto-layout direction, padding/gap tokens, bound color/type
  tokens.
- Reuse note: "reuse existing library component" vs "build new".

## 5. Screens
For each screen × breakpoint:
- Frame name (`Screen/<Name> — <bp>`), size.
- Layout tree: nested regions → component instances → elements, each with auto-layout
  settings and token bindings. Express spacing/color/type as tokens, never raw values.
- Content: real copy or explicit placeholders.
- States/variants of the screen if any (empty, loading, error).

## 6. Open decisions (`needs-decision`)
Anything the human must resolve before/at the Stage 03 review gate. Stage 04 must not
silently resolve these — if unresolved, it builds a default and re-flags in the build
report.

## Rule
If a value cannot be expressed as a token, that's a signal the design system is missing a
token — note it as `needs-decision`, don't inline a raw value.
