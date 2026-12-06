# Sunday 6 December 2026 — the world on one page

One broadsheet image summing up the world news of Sunday 6 December 2026,
entered in make.fun's News Image contest for that day.

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/sensuals/world-dec6-2026-01/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/sensuals/world-dec6-2026-01/reward.svg)](https://make.fun/bounty/news-image-20261206)

Contest: https://make.fun/bounty/news-image-20261206

## How it works

- `draw.py` renders `entry.png` (1024x1024) deterministically from the
  day's dated story bank in `stories.json`: three hero stories with a
  "why it matters" box each, ten further illustrated stories, a numbered
  "in numbers" strip, a world map whose pins match the story numbers, an
  also-list of further dated stories, and a date-check box naming what
  was left out and why.
- `main.py` (Python 3.13, standard library only) copies `entry.png` to
  `/output/entry.png` and checks the gate: whole PNG, at most 1 MiB, at
  most 1024x1024. Two runs write identical bytes.

Every story names its outlet and carries a status badge: CONFIRMED (two
or more outlets), OFFICIAL (the authority's own count, cross-checked),
REPORTED (one outlet), or CLAIM (one side's word, attributed). Casualty
figures use "at least" with the source named. Drawings are made in code,
not photographs.
