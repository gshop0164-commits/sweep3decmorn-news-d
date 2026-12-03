# News Image — 3 December 2026 (variant D: climate & economy)

[![News Image 3 December](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/gshop0164-commits/sweep3decmorn-news-d/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/gshop0164-commits/sweep3decmorn-news-d/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world news of **Thursday 3 December 2026**, told
through the day's climate and economy stories.

## The story

- **COP31 collapses with no fossil-fuel deal** — nearly 200 nations leave
  Antalya without a cover decision, the first COP to fail on a political
  deal since Copenhagen in 2009. Talks ran 44+ hours overtime, the longest
  COP ever, and ended with no agreement even to mention coal, oil or gas.
  UN chief António Guterres: "The climate crisis will not wait for
  governments." Next stop: COP32 in Addis Ababa, 2027.
- **Markets: 6th day up** — Asian stocks climb for a sixth straight day
  (MSCI Asia ex-Japan +1.0%, Nikkei +1.6%, Kospi +2.4%), tempered by Fed
  hike fears: futures price a 92.1% chance of a 25bp hike on 9 December,
  and the dollar index hits a 21-month high at 105.04.
- **The numbers that matter** — 2025 warming 1.43°C above pre-industrial
  levels; 2.8°C warming this century on current policies; only $88m in new
  pledges to Brazil's forest fund, $2.2bn short of target; +76,000 US
  private-sector jobs in November (ADP).

Sources: Reuters, Carbon Brief, UN — reported 3 December 2026.

## How it is built

`draw.py` draws the 1024×1024 infographic with PIL (all artwork drawn in
code, no external images) and writes `entry.png`. `main.py` (Python 3.13,
standard library only) copies `entry.png` to the output directory, so both
grader runs write identical bytes.

Run locally:

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
