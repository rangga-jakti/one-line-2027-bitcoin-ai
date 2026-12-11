"""Write the one-line 2027 Bitcoin and AI agents prediction for make.fun.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 150 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "In 2027, AI agents will execute more Bitcoin transactions than retail "
    "humans, but fewer than one in ten will beat simply holding BTC through "
    "the year."
)

# The sealed gate accepts 1 to 200 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 200:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-200")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
