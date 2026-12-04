# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/layerport/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/layerport/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A newspaper front page summing up the world's news of Friday, 4 December 2026.
`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, deterministic output.

## The day's stories

- **Iran vows to break the U.S. blockade in the Strait of Hormuz** — Tehran
  says it will defy the naval blockade on its oil exports as Gulf tensions rise.
- **Kyiv mall hit, four killed** — Russian strikes hit a Kyiv shopping mall;
  Estonia closes its border with Russia over alleged sabotage plots.
- **Kim ends state visit to China** — Kim Jong Un concludes talks with
  Xi Jinping in Beijing.
- **NVIDIA chief grilled by Senate** — Jensen Huang testifies before the U.S.
  Senate Banking Committee on China chip export rules.
- **Strongest El Nino on record** — the UN says the strongest El Nino ever
  recorded will peak this winter.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png` (1024x1024 PNG, 226,745 bytes).
