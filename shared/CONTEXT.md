# shared/CONTEXT.md — Layer 3 routing (reference navigation)

A small map so a stage can find the right reference file without loading all of them.
Load only what your stage's Inputs table names.

| Need | File | Loaded by |
|------|------|-----------|
| Target design tokens (color, type, spacing, components) | `../_config/design-system.md` | Stage 03, Stage 04 |
| How to build natively in Figma via MCP | `../_config/figma-conventions.md` | Stage 04 |
| Which MCP server, connection, seat/plan rules | `../_config/mcp-setup.md` | Stage 04, Stage 05 |
| How to reconcile source style vs. target style | `../_config/style-override.md` | Stage 03 |

Reference material (this collection) is the **factory**: stable across runs. Working
artifacts (each stage's `output/`, and `sources/`) are the **product**: new every run.
Never edit the factory from inside a pipeline stage — that's a setup task.
