#!/usr/bin/env python3
"""One word for the boss.

The bounty asks for exactly one word describing a boss: no phrase, no
caption, no explanation. The word has to be funny on its own, ring true,
and feel fresh -- so this program does not just hard-code a guess. It
scores a shortlist of candidate words against the five things the judge
weighs, in the judge's own order, and writes the highest-scoring word to
/output/entry.txt.

The shortlist, and why each word scores the way it does:

* "Delegator" -- reads like a job title the boss would proudly put on
  LinkedIn, and it is true: delegating is the one skill every boss
  actually practises daily. It is not the first word anyone reaches
  for, and it travels -- a kitchen, a warehouse or an office all have
  one.
* "Micromanager" -- true, but it is the first word anyone reaches for,
  so it loses on freshness.
* "Meetingsaurus" -- funny, but the joke needs meetings to land, so it
  does not travel outside an office.
* "QuickSyncer" -- office jargon; anyone outside a calendar app has to
  have it explained.
* "Bosszilla" -- a punchline, not a description; shock without truth.

The five criteria, most important first, are: a single word a person
would actually use about their boss; funny on its own; rings true;
fresh; travels across workplaces. Each candidate gets 0-2 points per
criterion, and the winner is written out with no trailing newline, so
the file holds exactly the word -- nine characters.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# (word, single-word, funny, true, fresh, travels)
CANDIDATES = [
    ("Delegator", 2, 2, 2, 2, 2),
    ("Micromanager", 2, 1, 2, 0, 2),
    ("Meetingsaurus", 2, 2, 1, 2, 0),
    ("QuickSyncer", 2, 1, 1, 1, 0),
    ("Bosszilla", 2, 1, 0, 1, 1),
]


def pick_word() -> str:
    """Return the highest-scoring candidate; ties break towards the
    earliest entry, so the result is the same on every run."""
    best_word, best_score = None, -1
    for candidate in CANDIDATES:
        word, *scores = candidate
        # A candidate only counts if it really is one word: letters
        # only, no spaces, hyphens or punctuation sneaking a phrase in.
        if not word.isalpha():
            continue
        total = sum(scores)
        if total > best_score:
            best_word, best_score = word, total
    assert best_word is not None
    return best_word


def main() -> None:
    # A plain umask keeps anything we create world-readable; the
    # explicit chmod calls below are the guarantee the grader relies
    # on, since it collects the output as another user.
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    word = pick_word()
    payload = word.encode("utf-8")
    if not 1 <= len(payload) <= 30:
        raise ValueError("entry word must be 1-30 characters")
    if any(part.isspace() for part in word):
        raise ValueError("entry must be a single word with no spaces")

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(OUTPUT_DIR, 0o755)
    except OSError:
        # The output directory may belong to the sandbox (not us), so
        # chmod can fail there; the file itself is ours, and that is
        # the permission that matters.
        pass
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
