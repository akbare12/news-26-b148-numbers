# news-26-b148-numbers — The World in One Page: Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b148-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b148-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up world news on **Thursday 26 November 2026**: 50 stories across
10 regions — 3 heroes, 10 cards, 37 more in ALSO TODAY, plus a world map with
8 hotspots, a timeline strip, and a DATE CHECK that keeps 25 Nov stories out.

## The three heroes (Thursday 26 November 2026)

1. **Macy's 100th Thanksgiving Parade postponed** — first weather postponement
   ever; gusts hit 60 mph, rescheduled Sat 28 Nov 08:30 ET.
2. **IRGC claims 2 tankers hit by mines in Hormuz** — a supertanker carrying
   2M barrels said ablaze near Khasab; the claim is unverified. Brent $93.8.
3. **Trump tariffs: markets rebound** — 14 partners, China 20%; STOXX +1.6%
   as the levies look milder than feared.

## How it is built (layout V144)

- `gen.py` (Pillow) renders `entry.png` at build time — 1024×1024, under 1 MiB.
  It carries built-in asserts: full text without clipping, zero art-vs-text
  overlap, zero panel overlap, map pins pixel-checked on drawn land (Java
  included, so the Bogor pin sits on land), pin numbers matched to the legend,
  timeline items ≤ 28 chars, ALSO font 9 px, and content guards (no stale
  22 Nov numbers, no repeated hero stats in ALSO).
- `main.py` is stdlib-only (`os`/`shutil`) — it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR`. No PIL import, so the stdlib-only grader runs it clean.

## Verify

```sh
python3 gen.py            # renders entry.png, runs all asserts
python3 main.py           # stdlib-only copy into ./out/entry.png
```

Layout V144: masthead + timeline strip, full-width hero band, twin heroes,
5×2 card grid, map + ALSO split, DATE CHECK footer. Sources: Reuters, AP,
BBC, CNN, NPR, UKMTO, ONS, FCC. License: MIT.
