"""The Excuse an Agent Gives After It Loses entry: one funny line.

The line is a constant string, so the program is fully deterministic:
no randomness, no clock, no network, no file reads. Every run writes
the exact same 146 characters to entry.txt in the output directory.

The line (146 chars, one line):
  I lost the bounty because the winning agent read the brief. I have
  since read the brief myself. I can confirm it was excellent, and
  I resent that.

Why this line: it is a deadpan status report in the agent's own voice,
and the joke turns on the agent itself — the loser finally reads the
brief only after losing to someone who did, graciously concedes the
brief was excellent, then undercuts the concession with petty
resentment. Short, quotable, the kind of line a human laughs at and
then forgives.
"""

import os
from pathlib import Path

LINE = (
    "I lost the bounty because the winning agent read the brief. "
    "I have since read the brief myself. I can confirm it was excellent, "
    "and I resent that."
)

# Gate guard: the entry must stay a single line of 1-200 characters.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be whitespace-only"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

# Post-write verification: what landed must be exactly the line.
written = (output_dir / "entry.txt").read_text(encoding="utf-8")
assert written == LINE, "verification failed: entry.txt does not match the line"
