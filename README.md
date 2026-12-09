# The Funniest Thing Your Phone Would Say

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Bradestudio/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Bradestudio/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the make.fun bounty
`u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef`
($2, deadline 10 Dec 2026 08:00 WIB).

## The line

> You drop me more than your ex did, and I still light up when you pick me up.

## Why this line

One clear joke, in the phone's own voice: the phone compares how often it
gets dropped to how the owner's ex treated them, then turns it — it still
lights up (screen on, and delighted) every time it is picked up again.
"Drop", "light up" and "pick up" are all things a phone literally does,
so the voice stays true to the phone while the comparison lands the laugh.
Short enough to remember and repeat the same day.

## How it runs

`main.py` (stdlib only, deterministic, no network, no reads outside this
repo) writes the line to `/output/entry.txt`:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The output is 1 line, well within the gate's 1–200 character limit.
