# 04_figma_build/CONTEXT.md — Layer 2 (Stage Contract)

**Job:** Build the spec natively in Figma via a write-capable MCP server. This is the
only stage that writes to Figma. Build from the spec, not the source.

## Inputs

- Layer 4 (working): `../03_design_spec/output/design_spec.md`  (the source of truth)
- Layer 4 (working): `../01_intake/output/run_brief.md`  (Figma target only)
- Layer 3 (reference): `../../_config/figma-conventions.md`
- Layer 3 (reference): `../../_config/mcp-setup.md`

Do not re-open the original source. If the spec is missing something, that's a Stage 03
gap — note it, don't reverse-engineer from screenshots/code.

## Process

1. Confirm a **write-capable** Figma MCP server is connected (see `mcp-setup.md`). List
   its tools and map them to the actions in `figma-conventions.md`.
2. Confirm the **target file** from the run brief. Opening/creating a file and writing to
   it are actions — confirm the destination with the human before bulk writes.
3. Build in the required order: **variables → components → one full screen (proof) →
   PAUSE → remaining components → remaining screens.**
4. Bind every node to tokens/variables; use auto layout throughout; name every layer.
5. Resolve any leftover `needs-decision` with a sensible default and log it.
6. Write `build_report.md`.

## Outputs

- Native Figma content in the target file.
- `build_report.md` → `output/`  (file URL, inventory of what was created, every
  deviation/judgment call, items to verify).

## Review gate

PAUSE after the first complete screen so the human can confirm direction before you mass-
produce the rest. Then stop after the full build for final review (Stage 05 optional).
