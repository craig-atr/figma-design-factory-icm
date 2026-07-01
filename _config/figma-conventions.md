# figma-conventions.md — Layer 3 (Reference: how to build in Figma)

Rules for constructing designs natively in Figma via MCP. Loaded only by **Stage 04**.
These are conventions, not tool signatures — discover exact tool names from the connected
server (see `mcp-setup.md`).

## Build order (always)

1. **Variables first.** Create color/typography/spacing/radius variables from
   `design_spec.md` before drawing anything, so every node binds to a token, not a raw
   value. Create modes (e.g. Light / Dark) up front if the spec defines them.
2. **Primitives / components next.** Build reusable components (Button, Input, Card,
   etc.) as Figma components with variants + auto layout. If a team library is set in
   `design-system.md`, reuse those instead of recreating.
3. **Screens last.** Assemble each screen/frame from components and bound variables.

## Layout

- Every container uses **auto layout**. Do not hand-position with absolute x/y unless the
  spec explicitly calls for free-form placement.
- Map the spec's spacing tokens to auto-layout padding and item spacing. Never type raw
  pixel values that exist as a token.
- Build one **frame per screen per breakpoint** listed in the spec. Name frames
  `Screen/<Name> — <breakpoint>` (e.g. `Screen/Dashboard — 1440`).

## Naming

- Layers get semantic names, never "Frame 217". Use the spec's element names.
- Components: `Category/Name`; variants via properties (e.g. `Type=Primary, Size=md`).
- Variable collections: `Color`, `Typography`, `Spacing`, `Radius`, `Effect`.

## Fidelity vs. tokens

- The spec is the source of truth, not the source screenshots/code. If the source used
  an off-token value, Stage 03 will already have snapped it to the nearest token; build
  what the spec says.
- If the spec marks something `approx` or `needs-decision`, build a reasonable default
  and record it in the build report for the human to confirm at the review gate.

## Batching & cost

- Group related creates into as few tool calls as the server allows; creating hundreds of
  nodes one call at a time is slow and can hit rate limits.
- Build in this order so partial progress is still reviewable: variables → one screen
  end-to-end (proof) → remaining components → remaining screens.
- After the first complete screen, PAUSE and summarize before mass-producing the rest —
  this is a natural mini review gate.

## Fonts

- Only use fonts available to the Figma account. If a spec font is unavailable, do not
  silently substitute — flag it in the build report and use the spec's fallback.

## What to write to `output/build_report.md`

- Figma file URL / key and the top-level frame/page created.
- Inventory of variables, components, and screens created (counts + names).
- Every place you deviated from the spec or made a judgment call, with the reason.
- Anything the human should verify (fonts substituted, `needs-decision` items resolved).

## Never

- Never create designs from any stage other than this one.
- Never edit `_config/` while building. Config changes are a setup task.
- Never invent a tool name; if a needed capability is missing from the server, say so in
  the build report instead of faking it.
