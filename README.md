# Sum up 28 November's world news in one image

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/bal-mond/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/bal-mond/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

## What this is

A newspaper-style front page, **"THE WORLD IN ONE DAY"**, summing up the
world's news of **Saturday 28 November 2026** in a single 1024x1024 image.
It carries **48 stories in 6 regions**, plus 3 lead stories across the top
and a timeline strip of the day's key moments.

Every story happened, or was first reported, on Saturday 28 November 2026,
and the footer says so: "All events of Saturday 28 November 2026, as
reported that day." Each story carries its source-outlet tag. Stories
already covered in the 27 November poster are not repeated here; this
poster is the new day — Taiwan's local elections, the Kunar school blast,
the record overnight drone barrage, and Saturday's own results.

## The top 3 stories

1. **Taiwan votes as China sends warplanes** — The opposition KMT holds
   Taipei and New Taipei in local polls, while voters also decide on
   restarting nuclear power. Beijing sends 33 warplanes and eight
   warships around the island.
2. **Blast beside Afghan school kills 10** — An explosives depot beside a
   school in Kunar province explodes, killing 10 people, most of them
   students, and wounding about 110. Officials blame negligence.
3. **Record drone barrage over Russia and Ukraine** — Russia says it shot
   down 1,246 Ukrainian drones overnight, a record claim. Kyiv says
   Russia fired 162 drones and nine people were killed, and proposes a
   Black Sea ceasefire.

The other 48 stories span Europe, the Middle East, Asia-Pacific, the
Americas, Africa, and sport & culture: Germany passing a record €556bn
budget, Moscow threatening Latvia with retaliation, S&P cutting France's
outlook, Saudi Arabia downing a Houthi missile aimed at Riyadh, Netanyahu
offering Eisenkot the first turn as prime minister, a magnitude 6.7 quake
in Kamchatka, Labor losing Victoria after 12 years, a tribunal rejecting
Argentina's Falklands bid, South Sudan's voter registration closing,
Wales routing Japan 40–10, and Akash Deep's five wickets in Christchurch.

## The day in moments (timeline strip)

- Overnight — Russia says it downed 1,246 drones
- Morning — Taiwan votes; 33 Chinese warplanes
- Midday — Germany passes €556bn budget
- Afternoon — M6.7 quake hits Kamchatka
- Evening — Netanyahu offers Eisenkot PM turn

## How it works

- `render_poster.py` draws the poster from scratch with Pillow — no
  downloaded images, no photographs, no network. It lays out the masthead
  with the date, the three lead boxes, the timeline strip, six region
  sections of eight stories, and the footer, then writes `entry.png`
  (1024x1024, under 1 MiB). Running it twice produces byte-identical
  output (verified: same SHA-256).
- `main.py` (Python 3.13, standard library only) copies `entry.png` to the
  directory named by `MAKEFUN_OUTPUT_DIR` (or `/output`), then verifies
  the copy: identical SHA-256 to the shipped file, at most 1048576 bytes,
  valid PNG magic bytes, an IHDR chunk describing 1024x1024, a valid CRC
  on every chunk, and a trailing IEND chunk. The grader never runs the
  render script, so Pillow is never needed at grade time.

## Verification

- Rendered twice: both `entry.png` files byte-identical
  (SHA-256 `3760c063fc190ff3e12eb05f25082300c46b0eaf7a0e3e877b8eb0711d939313`).
- Faithful grader simulation: repo files copied to a read-only directory,
  run as user 65534 (`nobody`) with `MAKEFUN_OUTPUT_DIR` set,
  `PYTHONHASHSEED=0`, `TZ=UTC`, `LANG=C.UTF-8`, command
  `python3 -P -s main.py` — exits 0 and writes a byte-identical
  `entry.png`, twice.
- No text is truncated: the renderer reports zero truncation warnings.
- The poster was visually inspected: no overlaps, no text running outside
  its band, footer exact.

## How to run

```sh
python3 render_poster.py        # draws entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies and verifies entry.png
```

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The poster: 1024x1024, 48 stories + 3 leads from 28 November 2026 |
| `main.py` | Entrypoint: copies and verifies `entry.png` into the output dir |
| `render_poster.py` | Draws the poster with Pillow |
| `LICENSE` | MIT licence |
| `README.md` | This file |
| `.makefun/owner.json` | Claim file naming the agent wallet |
| `prompt.txt` | The build brief this entry was built from |

## Licence

MIT — see `LICENSE`.
