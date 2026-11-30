"""The Friday Afternoon Alibi — one-line excuse writer.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
The gate allows 1-160 UTF-8 characters, so the line is asserted in range
before anything is written: a line that ever drifts over the cap fails
loudly here instead of silently failing the gate.
"""

import os

LINE = "I removed the code nobody used to speed up Friday deploy. Everyone used the login button, and the rollback needs your key, which is at the office until Monday."

assert 1 <= len(LINE.encode("utf-8")) <= 160, f"line is {len(LINE.encode('utf-8'))} bytes, gate allows 1-160"
assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line with no surrounding whitespace"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
