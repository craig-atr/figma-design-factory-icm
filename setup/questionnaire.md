# setup/questionnaire.md — Configure the factory (run once)

ICM principle: *configure the factory, not the product.* Answer these once to populate
`_config/`. After that, each run just drops a source in and moves through the stages.

Work through the sections and write answers into the matching `_config/` file. Ask the
human the questions; don't invent brand decisions.

## 1. Target design system → `_config/design-system.md`
- Do you have an existing design system / brand? If yes, gather its tokens.
- If not, what personality should the output have, and any reference products?
- Fill color tokens (light + dark if applicable), typography scale, spacing/radius
  scales, elevation, and component conventions.
- Do you have an existing **Figma team library** to reuse components from? If so, record
  its file key and set "prefer reusing existing components".

## 2. Figma MCP connection → `_config/mcp-setup.md`
- Which MCP server will write to Figma? (official remote / community / other)
- Is your seat/plan write-capable? (official write-to-canvas needs a Full or Dev seat on
  a paid plan; confirm current rules.)
- Default target: build into a specific file each run, or create a new file per run?
- Confirm required fonts exist in the Figma account.
- Configure the Figma token in the MCP client's own settings — never in these files.

## 3. Style-override defaults → `_config/style-override.md`
- What's your usual intent — faithfully mirror sources, or retheme them into your system?
  (This sets the common default; each run can still override in its brief.)

## 4. Verify the pipeline runs end to end
- Put a tiny source in `sources/` (one screenshot or a small component).
- Run Stage 01 → 02 → 03 → 04, reviewing each output.
- Confirm variables + one component + one screen land correctly in Figma.

When `_config/design-system.md` has no remaining `TODO` markers and a test run has built
successfully, the factory is configured. Duplicate this whole folder to spin up a
variant factory for a different brand or output style.
