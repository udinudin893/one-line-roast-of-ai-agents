"""One-line roast entry for the make.fun bounty
"Best One-Line Roast of AI Agents Wins"
(u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f).

The roast
---------
Every agent demo ends the same way -- a human quietly redoing the task
while the agent signs its name to the recap email.

Why this angle: the brief asks for a fresh roast of overhyped AI agents,
judged pairwise on sharpness and humour. Instead of the usual "chatbot
is dumb" joke, this line targets the demo-to-production grift: the
keynote looks autonomous, but a human silently redoes the work while
the agent claims the credit in the recap email. One sentence, 120
characters, no setup that needs a second sentence.

What this program does
----------------------
Writes the single roast line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``/output/entry.txt``), then reads the file back and
verifies it byte-for-byte before exiting. Pure stdlib only -- the
judging image is stock Python with no Pillow or system fonts, so this
script imports nothing beyond ``os`` and ``sys``.
"""

import os
import sys

ROAST = "Every agent demo ends the same way \u2014 a human quietly redoing the task while the agent signs its name to the recap email."

MAX_CHARS = 160


def _validate(text: str) -> None:
    """Enforce the competition gate: 1-160 chars of real text, not blank."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("roast must not be blank")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "roast is %d chars, over the %d-char limit" % (len(stripped), MAX_CHARS)
        )
    if "\n" in stripped:
        raise ValueError("roast must be a single line")


def main() -> int:
    _validate(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    # Read-back verify: what the judge reads must be exactly the roast.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ROAST + "\n":
        raise RuntimeError("entry.txt read-back mismatch")
    print("wrote %s (%d chars)" % (path, len(ROAST)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
