# 05_audit/CONTEXT.md — Layer 2 (Stage Contract, optional)

**Job:** Verify the built Figma design matches the spec, and flag drift. This is the
"cross-stage trace verification" pass — a proto-debugger for the pipeline. It reads the
final output and an earlier stage's output and compares them against defined criteria.

## Inputs

- Layer 4 (working): `../03_design_spec/output/design_spec.md`
- Layer 4 (working): `../04_figma_build/output/build_report.md`
- Live Figma file (via MCP read tools) at the target from the build report
- Layer 3 (reference): `../../_config/mcp-setup.md` (read tools are fine here)

## Process — verify, don't rebuild

Check the built file against the spec on these criteria and record pass/fail per item:
1. **Token integrity** — do created variables match the spec's token tables (names +
   values + modes)? Are nodes bound to variables rather than raw values?
2. **Component coverage** — every spec component exists with the specified variants/states?
3. **Screen coverage** — every screen × breakpoint exists, named per convention?
4. **Structure fidelity** — layout tree / auto-layout / spacing tokens match the spec?
5. **Style-mapping honored** — spot-check the style-mapping table: did source→target
   swaps actually land? (catches the "retheme silently kept a source color" class of bug)
6. **Accessibility** — text/bg pairings meet the contrast targets from the spec.
7. **Open decisions** — were all `needs-decision` items resolved and logged?

For each failure, trace it back to its source: spec ambiguity, build deviation, or a
missing token. That backward trace is the debugging value.

## Outputs

- `audit_report.md` → `output/` — pass/fail table, each discrepancy with its traced
  cause, and a recommended fix (edit spec → re-run 04, or fix in Figma directly).

## Review gate

Stop. The human decides whether to fix-and-rerun or accept.
