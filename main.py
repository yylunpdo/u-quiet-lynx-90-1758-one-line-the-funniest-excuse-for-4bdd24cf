#!/usr/bin/env python3
"""The Parrot Who Snoozed Me in My Own Voice: One Line, the
Funniest Excuse for Being Late to Work.

Pure-stdlib program: writes a single excuse line (1-140
characters, the gate) to /output/entry.txt, or to a path given
as argv[1] for local tests.

The twist avoids the generic alarm-clock and traffic flood: a
neighbour's parrot has learned both the alarm and the owner's
voice, so the snooze button was never the problem -- the bird
was. Ridiculous, just believable enough, and sayable out loud
to a manager in one breath.
"""
import os
import sys

LINE = (
    "Sorry I'm late -- my neighbour's parrot learned my alarm, "
    "then kept snoozing me in my own voice for twenty minutes."
)


def main() -> int:
    text = LINE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 140, len(text.strip())
    assert "\n" not in text.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
