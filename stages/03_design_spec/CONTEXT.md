# 03_design_spec/CONTEXT.md — Layer 2 (Stage Contract)

**Job:** Turn the raw inventory into a build-ready design spec, applying the style
override against the target design system. This is where source style becomes target
style. The spec is the single source of truth for Stage 04.

## Inputs

- Layer 4 (working): `../02_extract/output/design_inventory.md`
- Layer 4 (working): `../01_intake/output/run_brief.md` (for the override mode)
- Layer 3 (reference): `../../_config/design-system.md`
- Layer 3 (reference): `../../_config/style-override.md`
- Layer 3 (reference): `references/spec-format.md`

Do not load Figma conventions or touch Figma here.

## Process

1. Read the override mode from the run brief.
2. Apply `style-override.md`: classify each inventory fact as STRUCTURE or STYLE;
   preserve structure; map style to design-system tokens per the chosen mode.
3. Resolve every `approx` source value to a real token; resolve conflicts toward the
   target system; flag genuine choices as `needs-decision`.
4. Re-check contrast/accessibility for retheme/hybrid/inspire.
5. Produce a spec that is unambiguous enough to build without re-reading the source:
   token tables, component definitions (variants/states), and per-screen layouts
   expressed in tokens and auto-layout terms.
6. Include a **style-mapping table** showing source → target for auditability.

## Outputs

- `design_spec.md` → `output/`  (structure per `references/spec-format.md`)

## Review gate

Stop. This is the highest-leverage review point: getting the spec right makes the Figma
build mechanical. The human confirms token mappings and resolves `needs-decision` items
before Stage 04 runs.
