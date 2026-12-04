#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (a single sentence, 141 chars)
to /output/entry.txt. Stdlib only, no network, no external reads.
"""

import os

JOKE = ("Our printer replied-all to the whole company 214 times, so IT "
        "gave it a parking spot, a name badge, and its own inbox - "
        "it now outranks Dave.")


def main():
    os.makedirs("/output", exist_ok=True)
    text = JOKE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print("chars:", len(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Joke construction (winners-study section 6 bar):
#   setup      -> the office printer reply-alls to the whole company
#   violation  -> IT rewards the disaster instead of fixing it
#   number     -> 214 reply-alls (specific, concrete, absurd)
#   punchline  -> parking spot + name badge + its own inbox, and the
#                 kicker: it now outranks Dave, a named coworker.
# Single sentence, 141 characters, ASCII only, plainly about office
# life (inbox, IT, coworkers). No cliche, no reused line.
