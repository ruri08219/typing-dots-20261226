"""Write the typing-dots one-liner to /output/entry.txt.

Two candidates were drafted against the judge brief (funny thought
about typing-then-stopping, surprising turn on the dots, exactly one
believable personal detail, clean first-read punch, specific human):
  A) the line below — the silence becomes evidence about the writer:
     he ironed a shirt just to answer a text, and even that best
     version of him got left on read.
  B) "She typed for a minute, then vanished, so I drank the tea I'd
     made for her while it was still warm — evidence, gone before
     trial."
Candidate A won: B's tea is a prop, but A's ironed shirt shows who
was waiting, which the brief ranks above guessing at the message.
The punch lands in the last three words, and the single personal
detail (the ironed shirt) is woven into the turn, not bolted on.
"""

import os

LINE = (
    "Three dots, then nothing — I took off the shirt I'd ironed "
    "just to answer her 'ok'; even my best self got left on read."
)


MAX_CHARS = 140


def main() -> None:
    # Gate: UTF-8 text of 1-140 characters, not only whitespace, one line.
    assert LINE.strip() and "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
