"""A cat's one-line review of its human's life choices.

Entry for the make.fun bounty "Your Cat's One-Line Review of Your Life
Choices": a small program that writes the review — one line, in the cat's
own voice, judging the career, the hours and the relationships — to
/output/entry.txt.

The line is fixed and deterministic on purpose: the judge compares the
text itself, so the program's only job is to deliver the cat's verdict
exactly as written, byte for byte, on every run. The cat has reached its
verdict and sees no reason to reconsider it.
"""

import os

LINE = (
    "You traded sunbeams for spreadsheets, come home smelling of other "
    "people's meetings, and date a partner who sneezes at me. "
    "I am not your pet. I am your performance review."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: /output/entry.txt must hold UTF-8 text of 1 to 199
    # characters, and not only white space. Check before writing so a
    # bad line fails here, loudly, instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "the review must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
