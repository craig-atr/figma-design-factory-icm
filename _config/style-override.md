# style-override.md — Layer 3 (Reference: reconciling source style vs. target style)

Used by **Stage 03** when the run brief requests a target style that differs from the
source. Extraction (Stage 02) never applies these rules — it records the source as-is.

## The core distinction

Every extracted design fact belongs to one of two buckets:

- **STRUCTURE** — layout, hierarchy, component inventory, content, information density,
  interaction affordances, responsive behavior. *Usually preserved* across a restyle.
- **STYLE** — color, typography, spacing scale, radius, elevation, iconography, texture.
  *Replaced by the target design system* when an override is active.

Default policy: **keep structure, replace style.** The user's brief can override any
specific decision.

## The override modes (set in the run brief)

| Mode | Meaning | Stage 03 behavior |
|------|---------|-------------------|
| `mirror` | Reproduce the source faithfully | Keep source style; snap values to nearest token only if a design system exists |
| `retheme` | Same structure, our design system | Preserve structure; replace all style with `design-system.md` tokens |
| `hybrid` | Retheme but keep specific source traits | Retheme, except honor the "keep" list in the brief (e.g. "keep their layout grid and spacing") |
| `inspire` | Loose reference, our system leads | Treat source as inspiration for structure only; make confident design-system-native choices |

## Reconciliation procedure (retheme / hybrid / inspire)

1. **Classify** every extracted fact as STRUCTURE or STYLE.
2. **Preserve** all STRUCTURE unless the brief says otherwise.
3. **Map** each source STYLE value to the nearest semantic token in
   `design-system.md` (e.g. source `#3b82f6` primary → `color/accent/default`). Record
   the mapping so it's auditable.
4. **Fill gaps.** If the source has no equivalent for a target token (or vice versa),
   make a design-system-native choice and mark it `needs-decision` for the review gate.
5. **Resolve conflicts** in favor of the target design system, and note the conflict.
6. **Never** carry a raw source value into the spec when a token exists for it.

## Contrast & accessibility

When retheming, re-check text/background pairings against the target palette. If a source
pairing was accessible but the naive token swap is not, adjust to the nearest accessible
token pair and note it. Flag anything below WCAG AA as `needs-decision`.

## Output expectations

The spec Stage 03 produces must make the override explicit: for each screen/component,
show what structure was preserved and what style was mapped, so a human reviewing the
spec can see exactly how the source became the target.
