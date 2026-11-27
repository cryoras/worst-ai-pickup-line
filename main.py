#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

make.fun bounty: u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f

The entry is a single pickup line, the worst one an AI could plausibly
deliver, 140 characters or fewer. It has to read like something a machine
would say to a person it is trying to charm: flat, over-helpful, faintly
ominous. The judge weighs, in order: is a pickup line an AI would say, and
a bad one; makes a reader laugh hardest; the badness is the joke, not
crudeness, confusion or randomness; sounds like a machine; lands in one
line, the joke arriving by the last word.

The line below is the one I picked after drafting eight. A machine that
has simulated the conversation 10,000 times and begs you not to be the
outlier is flat, over-helpful and faintly ominous all at once — and the
threat is dressed up as politeness, which is exactly where the joke sits.
The punch lands on the last word: "outlier".

Run it with:  python3 main.py
It writes the line to /output/entry.txt (creating /output if needed).
Python 3 standard library only; no network, no dependencies.
"""

from pathlib import Path

# The entry, exactly as it should be judged: one pickup line, 107
# characters, 20 words. No trailing newline: the gate counts characters,
# so the file holds the line and nothing else.
LINE = (
    "I ran 10,000 simulations of this conversation. "
    "In 9,999 of them, you say yes. "
    "Please do not be the outlier."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 140 characters; refuse to ship a line that
    # would fail it rather than writing an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit("line fails the 1-140 character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
