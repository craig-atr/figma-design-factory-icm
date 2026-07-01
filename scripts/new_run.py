#!/usr/bin/env python3
"""
new_run.py — mechanical (non-AI) run management for the Figma Design Factory.

Archives the current stage outputs into runs/<timestamp>/ (so every run is versioned),
then clears the stage output/ folders for a fresh run. Sources are left untouched.

Usage:
    python scripts/new_run.py                 # archive + reset
    python scripts/new_run.py --label redesign-v2
    python scripts/new_run.py --no-archive    # just clear outputs (careful)
    python scripts/new_run.py --keep-sources  # (default) leave sources/ alone
"""
from __future__ import annotations
import argparse, shutil, sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = ROOT / "stages"
RUNS = ROOT / "runs"

OUTPUT_DIRS = [
    STAGES / "01_intake" / "output",
    STAGES / "02_extract" / "output",
    STAGES / "03_design_spec" / "output",
    STAGES / "04_figma_build" / "output",
    STAGES / "05_audit" / "output",
]

# Files that are templates/scaffolding and must survive a reset.
KEEP = {"run_brief.template.md", ".gitkeep"}


def has_outputs() -> bool:
    for d in OUTPUT_DIRS:
        if d.exists():
            for f in d.iterdir():
                if f.name not in KEEP:
                    return True
    return False


def archive(label: str | None) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    name = f"{stamp}-{label}" if label else stamp
    dest = RUNS / name
    for d in OUTPUT_DIRS:
        if not d.exists():
            continue
        stage = d.parent.name
        for f in d.iterdir():
            if f.name in KEEP or not f.is_file():
                continue
            target = dest / stage
            target.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target / f.name)
    return dest


def clear_outputs() -> int:
    removed = 0
    for d in OUTPUT_DIRS:
        if not d.exists():
            continue
        for f in d.iterdir():
            if f.name in KEEP:
                continue
            if f.is_file():
                f.unlink(); removed += 1
            elif f.is_dir():
                shutil.rmtree(f); removed += 1
    return removed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", help="optional label for the archived run folder")
    ap.add_argument("--no-archive", action="store_true", help="skip archiving")
    ap.add_argument("--keep-sources", action="store_true", default=True,
                    help="leave sources/ untouched (default)")
    args = ap.parse_args()

    if not args.no_archive and has_outputs():
        dest = archive(args.label)
        print(f"Archived previous outputs -> {dest.relative_to(ROOT)}")
    elif not has_outputs():
        print("No previous outputs to archive.")

    removed = clear_outputs()
    print(f"Cleared {removed} output item(s). Ready for a new run.")
    print("Drop your source in sources/ and start at Stage 01.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
