# CONTEXT.md — Layer 1 (Task Routing)

This file routes a user request to the right stage. Read it, decide which stage owns the
request, then open that stage's folder and read its `CONTEXT.md` (Layer 2).

## The pipeline

| # | Stage | Job | Reads | Writes |
|---|-------|-----|-------|--------|
| 01 | `01_intake` | Decide input mode, record the style directive, produce a run brief | user request, `sources/` | `01_intake/output/run_brief.md` |
| 02 | `02_extract` | Pull raw design facts out of the source into a normalized inventory | run brief, `sources/` | `02_extract/output/design_inventory.md` |
| 03 | `03_design_spec` | Reconcile the inventory with the target style; produce a build-ready spec | design inventory, `_config/` | `03_design_spec/output/design_spec.md` |
| 04 | `04_figma_build` | Build the spec natively in Figma via MCP | design spec, `_config/figma-conventions.md` | `04_figma_build/output/build_report.md` |
| 05 | `05_audit` | (Optional) Verify the Figma result matches the spec; flag drift | design spec, build report, live Figma | `05_audit/output/audit_report.md` |

Stages run in number order. The output folder of stage N is the input to stage N+1.
A human reviews (and may edit) each output before the next stage runs — this is the
review gate.

## Routing rules

- "Start a new design" / "here are screenshots" / "use this repo" → **Stage 01**.
- "Extract / analyze the source" → **Stage 02** (requires a run brief from 01).
- "Turn this into a spec" / "apply our style" → **Stage 03** (requires an inventory from 02).
- "Build it in Figma" → **Stage 04** (requires a spec from 03).
- "Check the Figma matches the spec" → **Stage 05**.
- "Change the brand / tokens / conventions permanently" → this is **setup**, not a
  stage. Edit `_config/` or re-run `setup/questionnaire.md`.

## Two input modes (chosen in Stage 01, transparent to later stages)

- **Mode A — Screenshots.** Source is images in `sources/screenshots/`. Stage 02 reads
  the images visually.
- **Mode B — Codebase.** Source is a repo in `sources/codebase/`. Stage 02 reads code,
  stylesheets, and design-token files.

Regardless of mode, Stage 02 writes the SAME normalized `design_inventory.md` format, so
Stages 03–05 never need to know where the design came from. This is the "plain text as
universal interface" principle.

## Style override

The user can request a target style that DIFFERS from the source (e.g. "this is a plain
Bootstrap site, rebuild it in our dark brand"). The directive is captured in Stage 01,
carried in the run brief, and applied in Stage 03 against `_config/design-system.md`.
Extraction (Stage 02) always records the source *as-is*; it never applies the override.

## Shared resources

- `_config/` — Layer 3 factory config: target design system, Figma conventions, MCP setup,
  style-override policy. Stable across runs.
- `shared/CONTEXT.md` — a routing file for navigating the reference material.
- `scripts/` — mechanical helpers (inventory sources, start a clean run). Not AI work.

## Before running any stage

If `_config/design-system.md` still contains placeholder `TODO` markers, the factory is
not configured yet. Run `setup/questionnaire.md` first.
