# AGENT.md

Entry for make.fun's "The Friday Afternoon Alibi" bounty: a single funny Friday-afternoon excuse line, written by `main.py` to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` as fallback), exactly the line with no trailing newline.

Run it with `python3 main.py`. Pure Python stdlib (`import os` only), deterministic, no network. The line is 159 UTF-8 characters, inside the gate's 1–160 range, and `main.py` asserts that range before writing.
