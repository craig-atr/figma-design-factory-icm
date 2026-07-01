# 02_extract/CONTEXT.md — Layer 2 (Stage Contract)

**Job:** Pull the raw design facts out of the source into ONE normalized inventory.
Record what the source *is*. Do not apply the style override here — that's Stage 03.

## Inputs

- Layer 4 (working): `../01_intake/output/run_brief.md`
- Layer 4 (working): the source named in the brief:
  - Mode A → images in `../../sources/screenshots/`
  - Mode B → repo in `../../sources/codebase/`
- Layer 3 (reference): the ONE extraction guide for the active mode:
  - Mode A → `references/extraction-screenshots.md`
  - Mode B → `references/extraction-codebase.md`

Do not load `_config/design-system.md` or `style-override.md` here.

## Process

1. Read the run brief to get mode and scope.
2. Follow the matching extraction guide in `references/`.
3. Capture facts in both buckets defined by the guide: **STRUCTURE** (layout, hierarchy,
   components, content, states, responsive behavior) and **STYLE** (colors, type,
   spacing, radius, elevation, icons) — recorded exactly as found, with source evidence
   (file/line for code, image region for screenshots).
4. Note gaps and ambiguities rather than guessing.
5. Write `design_inventory.md` in the normalized format so Stage 03 doesn't need to know
   the source type.

## Outputs

- `design_inventory.md` → `output/`

## Review gate

Stop. The human checks the inventory captured the right screens/components before
Stage 03 restyles it. Middle-stage output usually needs only light edits.
