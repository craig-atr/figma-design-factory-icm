# 01_intake/CONTEXT.md — Layer 2 (Stage Contract)

**Job:** Decide the input mode, capture the style directive, and write a run brief that
the rest of the pipeline depends on. This is the direction-setting stage — expect the
human to edit its output heavily.

## Inputs

- Layer 4 (working): the user's request (from chat)
- Layer 4 (working): `../../sources/screenshots/` and `../../sources/codebase/` — check
  which contains material (run `../../scripts/scan_sources.py` if helpful)
- Layer 3 (reference): `../../_config/style-override.md` — the override modes only

Do **not** load the full design system or Figma conventions here.

## Process

1. Determine the **input mode**:
   - Mode A (screenshots) if `sources/screenshots/` has images.
   - Mode B (codebase) if `sources/codebase/` has a repo.
   - If both or neither, ask the human which to use.
2. Determine the **scope**: which screens/pages/flows are in scope for this run.
3. Determine the **style override**: pick a mode from `style-override.md`
   (`mirror` / `retheme` / `hybrid` / `inspire`) based on the user's request. For
   `hybrid`, record the explicit "keep" list.
4. Determine the **Figma target**: existing file URL/key, or "new file".
5. Ask the human only for what you cannot infer. Keep it to a few questions.
6. Write `run_brief.md`. Do not extract or design anything yet.

## Outputs

- `run_brief.md` → `output/`  (use `output/run_brief.template.md` as the shape)

## Review gate

Stop after writing the brief. The human confirms mode, scope, and override before
Stage 02 runs. If they edit the brief, Stage 02 uses the edited version.
