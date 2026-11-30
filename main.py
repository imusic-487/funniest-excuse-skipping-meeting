#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest excuse for skipping
a meeting, in a person's own voice.

Candidates drafted and scored against the judge's order — (1) really an
excuse for skipping a meeting, (2) funniest, (3) sounds like a person
would say it, (4) fresh, (5) lands tightest:

1. "Sorry, I can't make it — my smartwatch just diagnosed me allergic to
   this meeting, and my doctor agrees."
   (1) yes (2) good twist (3) very human (4) fresh (5) a touch long.
2. "Can't make it — my phone autocorrected 'joining the call' to
   'joining the couch', and honestly, I have to respect its decision."
   (1) yes (2) big warm laugh (3) most spoken voice (4) fresh
   (5) 118 chars, slightly loose.
3. "Sorry, I can't make it — my calendar declined the meeting on my
   behalf, and I've never agreed with it more."
   (1) yes (2) mild (3) human (4) weak — calendar jokes already in
   the field (5) tight.
4. "Can't join — my laptop camera only works when I'm not in a meeting,
   and I'm not fixing a feature that good."
   (1) yes (2) mild (3) human (4) weak — tech-failure excuses crowd
   the field: Wi-Fi, laptop updates (5) tight.
5. "Sorry, I can't make it — my chair filed a complaint about how many
   meetings I sit through, and HR took its side."
   (1) yes (2) biggest laugh — double twist: the chair complains,
   then HR sides with the chair (3) exactly how someone texts a skip
   (4) freshest — no chair/HR angle in the ~100 latest submissions
   scanned (Wi-Fi, dog-ate-link, cat, toddler, Roomba, plumber, lift,
   dentist, laptop update, calendar, front door all taken)
   (5) tight at 112 chars, verified by running main.py.
6. "Can't make it — I tried to join, but the meeting link looked at the
   agenda and expired from embarrassment."
   (1) yes (2) mild (3) less spoken, more written joke (4) fairly
   fresh (5) tight.
7. "Sorry, I can't make it — I RSVP'd yes and no at the same time, and
   the no won on a coin toss."
   (1) yes (2) mild (3) human (4) middling (5) tight, but the coin
   toss punch is weak.
8. "Can't make it — my out-of-office reply answered the invite for me,
   so now we're both not coming."
   (1) yes (2) good laugh (3) human (4) fresh (5) tight — close
   second, but the chair/HR double twist in #5 lands harder.

Winner is #5: an explicit skip, the biggest laugh, spoken like a real
text, an angle nobody in the field used, and every word pulls toward
the punchline — the inanimate chair gets HR on its side against you.
"""

from pathlib import Path

ENTRY = "Sorry, I can't make it \u2014 my chair filed a complaint about how many meetings I sit through, and HR took its side."


def main() -> None:
    # Deterministic: a fixed string, no network, no randomness, no files
    # outside this repository are read, so the graded run produces exactly
    # the text tested here.
    # Gate self-check: the scorer requires UTF-8 text of 1 to 240
    # characters, not only white space, on a single line.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character, 1 to 240.
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
