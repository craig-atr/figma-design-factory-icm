# Figma Design Factory

An **Interpretable Context Methodology (ICM)** workspace that turns a *source* —
screenshots or a codebase — into a design **built natively in Figma** via an MCP server,
one reviewable stage at a time.

Based on *Interpretable Context Methodology: Folder Structure as Agent Architecture*
(Van Clief & McDermott, 2026, arXiv:2603.16021). The folder structure IS the
orchestration: no framework, no server. One agent reads the right files at the right
moment; local scripts handle the mechanical work; you review and edit the output at each
stage boundary.

## What it does

- **Input mode A — screenshots:** drop images in `sources/screenshots/`.
- **Input mode B — codebase:** put (or symlink) a repo in `sources/codebase/`.
- **Style override:** produce the design in your own design system even when it differs
  from the source (`mirror` / `retheme` / `hybrid` / `inspire`).
- **Output:** native Figma variables, components, and screens — plus a build report and
  an optional audit.

## The pipeline (run in order, review between each)

```
sources/  →  01_intake  →  02_extract  →  03_design_spec  →  04_figma_build  →  05_audit
             run brief     inventory      build-ready spec    Figma + report     drift check
```

Each stage reads only what its `CONTEXT.md` declares, writes one file to its `output/`,
and stops so you can inspect/edit before the next stage runs. Stage 02's output is
identical in shape whether the source was screenshots or code, so 03–05 never care where
the design came from.

## Requirements

- An MCP client (Claude Code, Cursor, VS Code, etc.).
- A **write-capable Figma MCP server** for Stage 04. The official remote Figma MCP server
  supports writing to the canvas (variables, components, auto layout) on Full/Dev seats of
  paid plans; community servers like `figma-console-mcp` are alternatives. See
  `_config/mcp-setup.md`. Read-only servers can still power Stage 05.
- Fonts used by your design system available in your Figma account.

## First-time setup (once)

1. Open the workspace in your MCP client and point the agent at `CLAUDE.md`.
2. Run `setup/questionnaire.md` to fill in `_config/` (design system, MCP connection,
   default override).
3. Do a tiny test run to confirm variables + one component + one screen build in Figma.

## Each run

1. `python scripts/new_run.py` — archives the last run and clears outputs.
2. Put your source in `sources/` (screenshots or a repo).
3. Tell the agent what you want (e.g. *"retheme these screenshots into our dark brand"*).
   It routes via `CONTEXT.md` and starts at Stage 01.
4. Review/edit each stage's output; approve to continue.

`python scripts/scan_sources.py` can pre-inventory the source and flag design-token files.

## Why folders instead of a framework

- **Change the pipeline** by renaming/adding/deleting stage folders — no code.
- **Change a prompt** by editing a `CONTEXT.md` — no redeploy.
- **Inspect state** by opening `output/` files — no dashboard.
- **Hand it off** by copying the folder — it carries its own prompts and context.
- **Version it** with Git — every prompt edit and every run output is diffable.

## Layout

```
CLAUDE.md            Layer 0 — identity ("where am I")
CONTEXT.md           Layer 1 — task routing
_config/             Layer 3 — the factory (design system, Figma + MCP conventions, override policy)
shared/CONTEXT.md    Layer 3 — reference navigation
sources/             Layer 4 — this run's input (screenshots / codebase)
stages/NN_*/         numbered stages; each has CONTEXT.md (Layer 2), references/ (L3), output/ (L4)
setup/               one-time configuration questionnaire
scripts/             mechanical helpers (scan_sources.py, new_run.py) — no AI
runs/                archived outputs of previous runs
```

MIT-spirited, like ICM itself. Duplicate the folder to make a factory for another brand
or output format.
