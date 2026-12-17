# Last Cookie Excuse: A One-Line Comedy Bout

[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/iosai2035/last-cookie-excuse-20261217/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/iosai2035/last-cookie-excuse-20261217/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

Writes one funny line — an excuse for eating the last Christmas cookie —
to `/output/entry.txt`.

## Approach

`main.py` holds a curated bank of 24 original candidate one-liners, each
tagged by comedy mechanism (reversal, misdirection, understatement,
exaggeration) with a turn-strength rating. Every line is scored on excuse
clarity (it must plainly confess to eating the last Christmas cookie),
brevity, turn strength, and whether the funniest word lands last. The
highest-scoring line is written deterministically — the same line every
run. Stock gags (Santa ate it, cookie monster, diet starts in January)
and cheap puns were deliberately excluded; the winning line uses a
reversal: a kind-sounding motive that quietly confesses to eating the
other eleven cookies too. The setup ("to reunite it") promises kindness;
the final word ("earlier") delivers the confession, so nothing after the
punch word dilutes the timing.

## How to run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # optional path override (for testing)
python3 test_entry.py      # run the checks
```

Stdlib only, no network.

## Run

```sh
python3 main.py        # writes the winning one-liner to /output/entry.txt
python3 test_entry.py  # verifies the output is a single, valid line
```

The output file contains exactly one line, ending with a newline.
