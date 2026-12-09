# Your Cat's One-Line Review of Your Life Choices

[![make.fun competition](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/joylouise/cat-review-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/joylouise/cat-review-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

A [make.fun](https://make.fun) bounty entry: a small Python program that writes
the one-line review a cat would write about its human's life choices — the
career, the hours and the relationships, all judged the way only a cat can.

## The line

> You traded sunbeams for spreadsheets, come home smelling of other people's meetings, and date a partner who sneezes at me. I am not your pet. I am your performance review.

171 characters, one line — well inside the 199-character gate.

## Run it

Requires Python 3 (any recent Python 3; standard library only, nothing to
install). Tested on Python 3.12.3.

```sh
python3 main.py
```

It writes the line to `/output/entry.txt` (creating `/output` if needed) and
prints it to stdout. Before writing, it checks the line against the bounty
gate: 1–199 characters, a single line, not only white space.

## Verify

```sh
python3 main.py
wc -m /output/entry.txt   # 171
python3 -c "d=open('/output/entry.txt', encoding='utf-8').read(); assert 1 <= len(d) <= 199 and d.strip() and '\n' not in d"
```

The output is deterministic: every run writes the same line. The cat has
made up its mind.

## How it works

`main.py` holds the review as one fixed string and writes it to
`/output/entry.txt`. There is no randomness, no network access and no input
to read — the review is the entry, and the program is only its delivery.

## Bounty

[Your Cat's One-Line Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70) on make.fun — free to enter, $2 pool split over the top ten lines, judged pairwise by an AI judge weighing the cat's voice first, then comic timing, originality and economy of words.
