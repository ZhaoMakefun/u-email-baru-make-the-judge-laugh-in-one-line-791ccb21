# Make the Judge Laugh in One Line — make.fun entry.
# Running it writes the one-liner below to entry.txt.
# The output folder is MAKEFUN_OUTPUT_DIR, or /output if unset.
# Stdlib only, no network, and the output never changes.

import os
from pathlib import Path

JOKE = "My smart fridge just emailed me about my midnight snacking, which is the first time a kitchen appliance has ever staged an intervention."

def emit():
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_folder.mkdir(parents=True, exist_ok=True)
    if JOKE.strip() == "" or "\n" in JOKE:
        raise SystemExit("one-liner must be exactly one non-empty line")
    out_folder.joinpath("entry.txt").write_text(JOKE, encoding="utf-8")

emit()
