# The World Today — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/pasukangaming/news-4-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/pasukangaming/news-4-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world news of Friday 4 December 2026, drawn as a
newspaper front page. Entry for the make.fun bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204)
($100 shared by the top 50 entries).

## The image

`entry.png` (1024×1024, under 1 MiB) is a front page of **THE WORLD TODAY**
for Friday 4 December 2026:

- **Lead story — "GONZÁLEZ COMES HOME":** exiled opposition leader Edmundo
  González Urrutia lands in Caracas after two years in Spain, greeted by
  crowds chanting "elections now" and by Nobel laureate María Corina Machado,
  who is pushing for elections next year. Illustrated with a schematic scene
  of the plane landing beneath the Venezuelan flag.
- **Six more stories:** attacks surging on the vital Gulf shipping lane;
  a 500-strong international force set for Gaza within two months; Nvidia
  chief Jensen Huang grilled by the Senate over chips smuggled to China;
  Trump signing the permitting overhaul and touting Keystone XL; Kyiv
  mourning 13 dead as Berlin summons Russia's envoy; and Serbia's ruling
  party boycotting the presidential vote.
- **Ticker:** India's surprise half-point rate hike, Bitcoin's sharpest
  daily sell-off in four years, Gaia's exoplanet haul, Kim's dawn return
  by train, the EU's cut asylum pledges, and Tiger Woods' return.

## How it works

- `draw_image.py` — build-time renderer (Python + Pillow, DejaVu fonts).
  Run it once to produce `entry.png`.
- `main.ts` — the graded entrypoint (Node 22, stdlib only). It copies the
  pre-drawn `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output`). It draws nothing, uses no network and needs no
  fonts, so repeated runs write byte-identical output. It checks the PNG
  signature, the 1 MiB size limit and the 1024×1024 pixel limit before
  copying.

## Reproduce

```sh
python3 draw_image.py        # renders entry.png (1024x1024)
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
