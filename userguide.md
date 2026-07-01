# Figma Design Factory — User Guide

This guide gets you from a folder of screenshots (or a codebase) to a finished design in
Figma. You don't need to know anything about the methodology behind it. If you can
configure an MCP server and talk to Claude, you can run this.

---

## 1. The one idea you need

Design Factory is a **folder that Claude reads to know what to do**. The work is split
into numbered stages (`01`, `02`, `03`…), and each stage is one step in the journey from
"here's my source material" to "here's the design in Figma."

Three things make it behave predictably:

- **Stages run in order.** Each stage reads the previous stage's output and writes its
  own. You move forward one step at a time.
- **Every stage writes a plain file you can read and edit.** Nothing happens invisibly
  "in Claude's head." If you don't like what a stage produced, you edit the file before
  moving on.
- **You approve each step.** Between every stage there's a review gate: Claude stops,
  you check the output, and only then does the next stage run. This is the point of the
  whole design — you stay in control and catch problems early, when they're cheap to fix.

That's it. The rest of this guide walks the stages.

> **Why folders instead of a "build my design" button?** Because you get to see and
> steer the work at every step. A single-shot tool either nails it or gives you a wrong
> result with no way in. Here, if the extraction misreads a screen or the restyle picks
> the wrong accent color, you fix it in a text file and continue — you never have to
> start over.

---

## 2. What's in the folder

You mostly interact with two areas: `sources/` (where you drop input) and `stages/`
(where the work happens). The rest is configuration you set once.

| Folder | What it's for | How often you touch it |
|--------|---------------|------------------------|
| `sources/` | Your input for this run — screenshots or a codebase | Every run |
| `stages/NN_*/output/` | What each stage produces (the files you review) | Every run |
| `_config/` | Your design system, Figma/MCP settings, restyle rules | Once, at setup |
| `setup/` | The setup questionnaire | Once |
| `scripts/` | Two small helpers (`scan_sources.py`, `new_run.py`) | As needed |
| `runs/` | Automatic archive of past runs | Never (it's automatic) |
| `CLAUDE.md`, `CONTEXT.md` | How Claude navigates the folder | Never |

---

## 3. One-time setup

Do this once. After that, every run skips straight to Section 5.

**a. Connect a write-capable Figma MCP server.**
Stage 04 *creates* content in Figma, so you need a server that can write to the canvas —
not just read. The official remote Figma MCP server can write (variables, components,
auto layout) on Full/Dev seats of paid plans; community servers like `figma-console-mcp`
are alternatives. Details and the checklist are in `_config/mcp-setup.md`. Configure your
Figma token in your MCP client's own settings — never paste it into a file here.

**b. Open the workspace with Claude and run setup.**
Point Claude at the folder and say: *"Read CLAUDE.md, then walk me through
setup/questionnaire.md."* It will ask you about your brand/design system, your Figma
connection, and your default restyle preference, and fill in `_config/`.

**c. Fill in your design system.**
`_config/design-system.md` ships full of `TODO` markers — colors, typography, spacing,
components. Until those are filled, the factory considers itself unconfigured. Provide
your real tokens if you have them, or answer Claude's questions and let it propose a set.

**d. Do a tiny test run.**
Drop a single screenshot in `sources/screenshots/` and run through all the stages once
(Section 5). You're checking that variables, one component, and one screen actually land
in your Figma file. This is where you'll discover if your seat allows writing or a font
is missing — much better to find out now.

---

## 4. Two ways to give it a source

Pick whichever fits. Claude figures out which mode you're in automatically.

- **Screenshots** — put image files in `sources/screenshots/`. Name them so the order and
  state are clear, e.g. `01-home.png`, `02-dashboard-empty.png`. Good for redesigning
  something you can only see, or working from mockups.
- **Codebase** — put or symlink a repo in `sources/codebase/` (e.g.
  `ln -s /path/to/repo sources/codebase/app`). Claude reads the code statically — it does
  **not** run or build it. Good when you have the real front-end and want the design to
  match how the UI is actually built (it'll read your Tailwind config, CSS variables,
  design tokens, and components).

Either way, the later stages work identically — the source type stops mattering after
Stage 02.

---

## 5. Running a design, stage by stage

Start each new run by resetting: run `python scripts/new_run.py`. This archives your last
run into `runs/` and clears the output folders so you start clean. Then drop your source
in `sources/` and tell Claude what you want, for example:

> *"Retheme these screenshots into our dark brand and build them in Figma."*

> **How do I run the scripts — and what if I don't have Python?**
> The two helpers (`new_run.py`, `scan_sources.py`) are small, mechanical file utilities —
> not AI. You have three ways to run them, easiest first:
> 1. **Ask Claude to run it.** Just say *"run `python scripts/new_run.py`"* in the
>    conversation. Claude has a terminal and runs it from the right folder — you never
>    leave the chat.
> 2. **Run it yourself in a terminal.** Open PowerShell or Command Prompt *in the
>    workspace folder* and type `python scripts/new_run.py`.
> 3. **No Python installed? Skip the script entirely.** These scripts only move and read
>    files — anything they do, Claude can do directly. Say *"archive the current outputs
>    and clear the stage output folders for a new run"* (that's `new_run.py`) or *"scan
>    `sources/` and write the source manifest"* (that's `scan_sources.py`). No install
>    needed. On Windows, note that a bare `python` command may open the Microsoft Store
>    instead of running — that means Python isn't really installed, so use this option or
>    install Python 3 first.

Claude routes the request and begins at Stage 01. Here's what each stage does, what you do,
and what to check before you approve.

**How you actually move between stages.** There's no button and no command to "run" a
stage — you just talk to Claude. Each stage ends by stopping at the review gate and
waiting. You open the file it wrote, edit it if needed, and then **tell Claude to
continue** — that sentence is what triggers the next stage. If you edited the file, tell
it to re-read the file first so it picks up your changes. Each stage below lists example
prompts: one to *start* the stage and one to *approve and advance* once you're happy.

### Stage 01 — Intake (set the direction)

- **What it does:** Figures out your input mode, what's in scope (which screens/pages),
  and how closely to follow the source's style. Writes a short `run_brief.md`.
- **The style decision happens here.** Claude picks one of four modes; confirm it's the
  one you want:
  - `mirror` — reproduce the source faithfully.
  - `retheme` — keep the source's *layout and structure*, but swap in *your* design
    system (colors, type, spacing). This is the usual choice.
  - `hybrid` — retheme, but keep specific things from the source (e.g. "keep their grid").
  - `inspire` — treat the source as loose inspiration; your design system leads.
- **What you do:** Open `stages/01_intake/output/run_brief.md`. Fix the scope, the mode,
  and the Figma target if needed. This is the most important edit you'll make — everything
  downstream follows from it. Expect to spend real time here.
- **Before continuing:** The brief lists your screens, the right mode, and where in Figma
  to build.
- **Example prompts:**
  - *Start:* "Read CLAUDE.md, then run Stage 01 on the screenshots in `sources/`. Use
    `retheme` mode targeting our design system."
  - *After you edit the brief:* "I've edited `run_brief.md` — re-read it and continue to
    Stage 02."
  - *If a mode is wrong, no editing needed:* "Change the mode in the brief to `hybrid` and
    keep their grid, then stop for me to review again."

### Stage 02 — Extract (capture the source as-is)

- **What it does:** Reads your source and writes `design_inventory.md` — a structured
  record of every screen, its layout, the components, and the source's colors/type/spacing.
  It records the source *exactly as it is* and does **not** apply your restyle yet.
- **What you do:** Open `stages/02_extract/output/design_inventory.md`. Skim for missed
  screens or misread components. For screenshots, values are marked `approx` (Claude is
  estimating from pixels); for code, they're `exact` (pulled from your files). Usually a
  light touch — add anything it missed, correct anything obviously wrong.
- **Tip:** Running `python scripts/scan_sources.py` first produces a manifest that points
  Claude at your token/style files, which improves codebase extraction.
- **Before continuing:** The inventory covers all in-scope screens and the main components.
- **Example prompts:**
  - *Start:* "Run Stage 02 — extract the source into the inventory using the approved run
    brief."
  - *Fix a gap in place:* "You missed the settings modal — add it to `design_inventory.md`
    and re-list the components on the dashboard screen."
  - *Approve and advance:* "Inventory looks right — continue to Stage 03."

### Stage 03 — Design Spec (turn source into *your* design)

- **What it does:** This is where the restyle happens. Claude takes the raw inventory and
  reconciles it with your `_config/design-system.md` according to the mode from Stage 01,
  producing `design_spec.md` — a build-ready blueprint with final tokens, component
  definitions, and per-screen layouts. It includes a **style-mapping table** showing how
  each source style became one of your tokens (e.g. source blue → `color/accent/default`).
- **What you do:** Open `stages/03_design_spec/output/design_spec.md`. This is the
  highest-leverage review point — a good spec makes the Figma build almost mechanical.
  Check the token mappings look right and resolve any items marked `needs-decision`
  (genuine choices Claude wants your call on).
- **Before continuing:** The spec reads as *your* design, mappings make sense, and no
  `needs-decision` items are left dangling.
- **Example prompts:**
  - *Start:* "Run Stage 03 — reconcile the inventory with our design system per the
    `retheme` directive and write the spec."
  - *Resolve a decision:* "For the `needs-decision` on the primary button, use
    `color/accent/default` and update the style-mapping table."
  - *Approve and advance:* "Spec is good — continue to Stage 04 and build it in Figma."

### Stage 04 — Figma Build (create it in Figma)

- **What it does:** The only stage that writes to Figma. It builds in a deliberate order:
  design **variables** first, then **components**, then **one complete screen as a proof**,
  then it **pauses**, then the rest of the screens. It writes `build_report.md` with the
  Figma link and a list of everything it created plus any judgment calls.
- **What you do:** When Claude pauses after the first screen, look at it in Figma. If the
  direction is right, tell it to continue; if not, adjust and it'll correct before mass-
  producing. Confirm the target Figma file when asked — writing is a real action, so
  Claude checks the destination before bulk-creating.
- **Before continuing:** The first screen looks right; then let it finish; then read the
  build report for anything flagged (e.g. a substituted font).
- **Example prompts:**
  - *Start:* "Run Stage 04. Build into the Figma file in the run brief — variables, then
    components, then the first screen, and pause."
  - *At the pause, if it's right:* "First screen looks great — build the remaining
    screens."
  - *At the pause, if it's off:* "The card padding is too tight and the accent is wrong —
    fix those on this screen and show me again before continuing."

### Stage 05 — Audit (optional drift check)

- **What it does:** Compares what's actually in Figma against the spec and flags
  mismatches — missing components, a screen that skipped a token binding, a restyle that
  didn't fully take. Writes `audit_report.md` with a pass/fail list and, for each problem,
  where it came from.
- **What you do:** Read the audit. Decide whether to fix a small thing directly in Figma,
  or (for a systemic issue) edit the spec and re-run Stage 04.
- **When to skip it:** Small runs where you've already eyeballed the result. Worth it for
  large or high-stakes builds.
- **Example prompts:**
  - *Start:* "Run Stage 05 — audit the live Figma file against the spec and write the
    audit report."
  - *Act on a finding:* "The audit flagged the header missing its token binding — re-run
    Stage 04 for just that component."

---

## 6. A typical session, start to finish

```
python scripts/new_run.py                    # reset (archives the last run)
# drop screenshots in sources/screenshots/  (or a repo in sources/codebase/)
python scripts/scan_sources.py               # optional: pre-inventory the source
```
Then, to Claude:
> "Read CLAUDE.md. Retheme the screenshots in sources into our design system and build
> them in Figma. Start at Stage 01."

From there it's the same rhythm at every gate: **review the file → edit if needed → tell
Claude to continue.** Spelled out with the actual things you'd say:

1. Claude writes `run_brief.md` and stops. You open it, fix the scope/mode, and say:
   *"I've edited `run_brief.md` — re-read it and continue to Stage 02."*
2. Claude writes `design_inventory.md` and stops. You skim it and say:
   *"Inventory looks right — continue to Stage 03."*
3. Claude writes `design_spec.md` and stops. **Spend time here.** Resolve any
   `needs-decision` items, then: *"Spec is good — continue to Stage 04 and build it in
   Figma."*
4. Claude builds variables, components, and the first screen, then **pauses**. You look at
   the screen in Figma and say: *"First screen looks great — build the remaining screens."*
5. Claude finishes and writes `build_report.md`. You read it for anything flagged.
   Optionally: *"Run Stage 05 — audit the Figma file against the spec."*

**One habit worth forming:** whenever you hand-edit a stage's output file, tell Claude to
*re-read it* before continuing (as in step 1). Each stage is built to read its inputs
fresh from disk when it runs, so your edits are honored — but if you edit the file and
immediately say "continue" in the same conversation, saying "re-read it" removes any doubt
that Claude is working from your edited version rather than what it remembers writing.

---

## 7. Handy things to know

- **Editing beats re-prompting.** If a stage's output is 90% right, edit the file rather
  than asking Claude to redo it. The next stage reads whatever's in the file.
- **Re-run just one stage.** If the spec was fine but the build went sideways, re-run
  Stage 04 alone — you don't have to redo 01–03.
- **Change a stage's behavior permanently** by editing its `CONTEXT.md` (e.g. add "always
  build a mobile breakpoint too"). Change the *design* by editing `_config/`.
- **Every run is archived** in `runs/` automatically, so you can compare or roll back.
- **Duplicate the whole folder** to make a second factory for a different brand or output
  style — copy, tweak `_config/`, done.

---

## 8. If something goes wrong

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Claude says the factory isn't configured | `_config/design-system.md` still has `TODO`s | Finish setup (Section 3) |
| Stage 04 can't create anything in Figma | Read-only MCP server, or a seat without write access | Check `_config/mcp-setup.md`; use a write-capable server/seat |
| Wrong screens got built | Scope or mode wrong in the run brief | Edit `run_brief.md`, re-run from Stage 02 |
| Colors/spacing look off-brand | Token mappings in the spec | Edit the style-mapping table in `design_spec.md`, re-run Stage 04 |
| A font was swapped | Font not in your Figma account | Add the font to Figma, or accept the fallback noted in the build report |
| Claude tried to do everything at once | It skipped the stage flow | Tell it to follow `CONTEXT.md` and do one stage at a time |

---

*Design Factory keeps you in the loop on purpose. The stages, the files, and the review
gates all exist so you can see the work and steer it — not so you can hand it off and
hope. Read each output, make the call, and move to the next stage.*
