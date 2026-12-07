#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single excuse for being late to work to /output/entry.txt.

Candidate duel (judged against the brief's rubric, most important first:
on-subject excuse, twist that lands a laugh, sounds said at the office
door with one concrete detail, tight single line, fresh angle):

  A. "Sorry I'm late — my neighbour's parrot learned my alarm sound
     and has been cancelling it since Tuesday." (103 chars)
     Twist: the pet is actively sabotaging the alarm. Concrete detail:
     neighbour's parrot, "since Tuesday". Deadpan, fresh, spoken.
  B. "Sorry I'm late — a goose claimed the zebra crossing outside and
     I wasn't going to argue with a goose." (101 chars)
     Vivid and deadpan, but the twist is milder than A's sabotage.
  C. "Sorry I'm late — my smart fridge locked me out of the house
     until it finished updating its terms of service." (108 chars)
     Tech-absurd, but a fridge locking someone out of a house strains
     the "sounds like something a person would actually say" test.
  D. "Sorry I'm late — the lift stopped on floor 13, opened for
     nobody, and I took the stairs out of respect." (103 chars)
     Nice payoff, but "out of respect" for an empty lift is muddled.
  E. "Sorry I'm late — my cat sat on my laptop through the whole
     stand-up and I had to wait for her review to end." (108 chars)
     Cat-on-keyboard is a well-worn trope; weakest on freshness.
  F. "Sorry I'm late — I got stuck behind a man walking a tortoise
     on a lead, and he was not in a hurry." (98 chars)
     Good image, but "stuck behind" sits close to the traffic cliché.
  G. "Sorry I'm late — my building's lift only goes up on odd days
     now, and today is very much an even day." (101 chars)
     Clever, but reads like a puzzle rather than something said aloud.

Winner: A. It is the only candidate that scores on every criterion at
once — a real lateness excuse, an absurd escalation (the parrot is not
an accident, it is a saboteur), one concrete detail that sells it, a
tight single breath, and an angle no other entry is likely to share.
"""

import os

ENTRY = (
    "Sorry I'm late — my neighbour's parrot learned my alarm sound "
    "and has been cancelling it since Tuesday."
)


def main() -> None:
    # The gate: 1 to 120 characters, UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must be exactly the 103-character
    # line, so the gate counts nothing beyond the entry itself.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read it back and prove the artifact is byte-identical to the
    # entry this program intends to ship.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), written


if __name__ == "__main__":
    main()
