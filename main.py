"""Route A — "The Certification Queue" entry for "One Line, One Excuse".

Line (150 characters, 150 bytes UTF-8):
    Our certification slot expired at 9:04 a.m. after 41 days in the
    queue, so the game goes back to the end of a 6-month line behind
    a farming simulator.

Reasoning: the register is the deadpan literalist — a studio statement
that treats the delay as an inevitable administrative fact. The story-
shaped mechanism: 41 days in the queue, and the slot expires at 9:04
a.m. — nine minutes past the hour, a bureaucratic miss by minutes —
so the game does not just wait, it goes to the BACK of a 6-month line,
and the line's company is the punch: a farming simulator. The number
is the consequence (41 days waited, 6 months more), the time anchor is
minute-level (9:04 a.m.), and the causal loop closes (slot expired →
rejoin at the back → 6 months behind a farming simulator). The voice is
flat and factual, a real studio statement quietly falling apart.

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os

LINE = "Our certification slot expired at 9:04 a.m. after 41 days in the queue, so the game goes back to the end of a 6-month line behind a farming simulator."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Competition hard gate: the entry must be 1-200 chars, non-blank,
    # with no trailing newline. Verify our own output before writing it.
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200 chars"
    assert LINE.strip(), "entry must not be blank"
    assert not LINE.endswith("\n"), "entry must not end with a newline"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
