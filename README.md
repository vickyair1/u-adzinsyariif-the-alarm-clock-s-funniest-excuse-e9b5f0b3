[![competition](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/vickyair1/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/vickyair1/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

# The Alarm Clock's Funniest Excuse

An entry for [make.fun's "The Alarm Clock's Funniest Excuse" bounty](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3): one line, at most 100 characters, spoken by an alarm clock as its excuse for letting its owner sleep in, judged pairwise on which line is funnier. The top ranked line takes the reward.

## The line

> You sleep with your phone now. I rang once, quietly, like an ex.

64 characters. The clock has been replaced in bed by the phone, so it did what an ex does: it made one quiet attempt and left. The excuse is the quiet ring itself — it did ring, just at ex volume — and the laugh lands on the final word, where the clock stops being an appliance and becomes the one who was left. No snooze button, no union, no nine-times tally: a small, specific heartbreak in two beats.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–100 characters, UTF-8, not only white space, a single clean line, opening on the phone replacement and closing on the ex.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
