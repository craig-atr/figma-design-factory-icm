# mcp-setup.md — Layer 3 (Reference: Figma MCP connection)

The workspace needs an MCP server that can **write to the Figma canvas** (create frames,
components, variables, auto layout). Read-only servers can power Stage 05 verification but
cannot do Stage 04.

> This describes options as of mid-2026. MCP servers change fast — confirm the current
> tool list from the connected server at run time rather than trusting names below.

## Option 1 — Official Figma MCP server (recommended)

- Figma's remote MCP server supports **write to canvas**: creating/updating frames,
  components, variables, and auto layout, using your design system as the source of truth.
- **Requirements:** write-to-canvas is available to **Full or Dev seats on paid plans**
  (Dev seats are read-only outside drafts). Read tools are rate-limited; some write tools
  are exempt. Confirm current plan/seat rules in Figma's docs.
- Install per your client's instructions (VS Code, Cursor, Claude Code, etc.). Figma ships
  **skills** that teach the agent the correct write workflow — install them; they
  materially improve reliability. Example invocation style: `/figma-use ...`.
- Some capabilities (e.g. capturing live UI into Figma, `generate_diagram`) exist on the
  remote server; check what's exposed in your session.

## Option 2 — Community write-capable server

- e.g. `figma-console-mcp` (broad tool set incl. design creation + variable/token sync)
  or other plugin-bridge servers. These typically run via `npx` with a `FIGMA_ACCESS_TOKEN`
  and a Desktop Bridge plugin running in Figma Desktop.
- Useful if you're not on a plan/seat that unlocks official write access, or you want
  token round-tripping (Figma variables ⇄ DTCG JSON / CSS).

## At the start of Stage 04, the agent must

1. Confirm a write-capable Figma MCP server is connected.
2. List the server's available tools and map them to the actions in
   `figma-conventions.md` (create variable, create component, create frame, set auto
   layout, etc.). Record the mapping in the build report.
3. Confirm the target: an existing Figma file URL/key from the run brief, or create a new
   file if permitted. **Creating/opening a file and writing to it are actions** — confirm
   the target with the human before mass-writing.

## Connection details for THIS workspace

- **Server in use:** TODO (official remote / figma-console-mcp / other)
- **Target Figma file (URL or key):** TODO (blank = create new per run)
- **Seat/plan confirmed for write:** TODO (yes/no)
- **Fonts confirmed available:** TODO

## Safety notes

- Writing to Figma is a side-effecting action. The human confirms the destination file
  before Stage 04 does bulk creation.
- Never enter Figma tokens/credentials into chat or files. Configure them in the MCP
  client's own secure settings.
