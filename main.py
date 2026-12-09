"""A Dog's One-Line Yelp Review — make.fun entry.

Writes the winning review to /output/entry.txt (or $OUTPUT_PATH),
then reads it back and self-checks: exactly one line, 1-200 chars.

MOCK-JUDGE (scored 0-5 on the judge's five criteria, in order):
  1. Yelp review by a dog about an everyday place/person/object
  2. Dog logic: smells, snacks, squirrels, doorbells, belly rubs
  3. Ending lands as a punchline that re-reads the whole review funnier
  4. Stays one line, no wasted clauses
  5. Subject + star rating reinforce each other; the star count is part of the joke

Candidates (all one line, char counts include the stars):
  A (vet, 140 chars) — "The vet sniffed my butt, charged my human $200, and
     called it 'preventative care.' I prevented nothing and paid in treats
     I never got."  Scores: 5, 4, 3, 3, 3 = 18/25. The "$200 / preventative
     care" framing is a human's priority, and the ending explains the joke
     instead of landing it.
  B (mailman, 116 chars) — "The mailman comes EVERY day, I bark, he leaves,
     I win — five stars for the only man who respects the doorbell."
     Scores: 5, 5, 4, 4, 4 = 22/25. Strong dog logic ("I win"), but the
     punchline is a compliment, not a re-reading twist.
  C (vacuum, 117 chars) — WINNER. "The vacuum eats crumbs, screams, and
     chases me — one star because it never once shared the cheese it
     swallowed."  Scores: 5, 5, 5, 4, 5 = 24/25. One concrete detail (the
     swallowed cheese) reframes the vacuum as a rival eater; the single
     star IS the joke (it never shared); deadpan, no wasted clause.
  D (dropped cheese, 122 chars) — "Dropped cheese: five stars, would eat
     again — the human cried over 'the five-second rule' while I finished
     in three."  Scores: 5, 4, 4, 4, 4 = 21/25. The "five-second rule" is
     a human concept; a dog would not care about it.
  E (bath time, 94 chars) — "Bath time smelled like lavender and betrayal
     — one star, would hide under the bed again."  Scores: 5, 4, 3, 5, 3
     = 20/25. Tight, but the ending is mild and the star count is not
     part of the joke.
  F (doorbell, 107 chars) — "The doorbell rang, I barked, the squirrel
     left, the pizza stayed — five stars, best shift of my life."
     Scores: 5, 5, 4, 5, 4 = 23/25. Close second: great dog logic and
     tight, but "best shift of my life" is a tagline, not a twist that
     re-reads the setup; C's cheese punchline lands harder.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 The vacuum eats crumbs, screams, and chases me "
    "\u2014 one star because it never once shared the cheese it swallowed."
)


def main() -> None:
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "output differs from ENTRY"
    assert ENTRY.startswith("\u2605"), "entry must start with one star"
    assert ENTRY.endswith("swallowed."), "entry must end with 'swallowed.'"
    text = content.rstrip("\n")
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    print(f"Wrote {len(text)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
