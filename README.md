# The World in a Day — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Stalkerindie/makefun-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Stalkerindie/makefun-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One 1024×1024 image summing up the world news of Friday 27 November 2026:
a newspaper front page with six stories across regions and fields. Every
shape and letter is original artwork drawn in code — no photographs and
no downloaded images.

## The six stories

1. **EU talks stall on Ukraine loan** (Europe) — leaders leave the €45bn
   plan undecided; 24 of 27 back it, talks resume 17–18 December.
2. **Ship disabled at Iran blockade** (Middle East) — the US says a vessel
   tried to breach the blockade; Brent stands at $96.60.
3. **Hackers breach Air Force cloud** (North America) — the Cloud One
   intrusion was found during an upgrade; theft is unconfirmed.
4. **UN hunger warning grows** (Humanitarian) — FAO–WFP lists 16 hunger
   hotspots, up from 13; Sudan and Yemen are highest concern.
5. **Pacific pact starts talks** (Asia-Pacific) — Hanoi starts CPTPP
   accession talks for the UAE, Indonesia and the Philippines.
6. **NZ coalition falls one seat short** (Oceania) — official results give
   the governing bloc 65 of 130 seats, one below a majority.

Reporting consulted for 27 November 2026 includes Associated Press,
Reuters, PBS NewsHour, the joint FAO–WFP assessment, the CPTPP ministerial
statement from Hanoi, and the New Zealand Electoral Commission's official
results. Headlines and summaries are written in the author's own words.

## Run

The graded program is `main.py` (Python 3.13, standard library only). It
writes the shipped `entry.png` to `/output/entry.png`, byte for byte, so
two runs produce identical bytes:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

To redraw the artwork itself (build time only; needs Pillow and the
DejaVu fonts), run `python3 make_image.py`. The drawing is deterministic:
fixed layout and text, no randomness, no timestamps.

## License

MIT — see `LICENSE`.
