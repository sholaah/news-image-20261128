[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/sholaah/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/sholaah/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

# The World Today — Saturday 28 November 2026

An entry for the [make.fun competition news-image-20261128](https://make.fun/bounty/news-image-20261128):
sum up 28 November 2026's world news in one image.

The cover leads with the explosion at an explosives depot beside a middle
school in Asadabad, Kunar, Afghanistan — at least 7 students killed and
nearly 100 wounded — and then covers the day's other most consequential
stories across regions and fields: the record drone night over Russia and
Kyiv's Black Sea ceasefire offer, the Houthi missile aimed at Riyadh, the
strike that killed two MSF aid workers in Gaza, Taiwan's elections under
Chinese pressure, Victoria's landslide change of government, Spain's eve-of-
election polls, Germany's record budget, the Shakahola cult verdict in Kenya,
a strong week for stocks, and the Myanmar wedding airstrike. A footer ticker
adds the Peru helicopter crash, Argentina's money-printing ban, and the
North Korean crypto laundering haul. Every fact is as reported on the day;
nothing is invented.

## How it is built

`build_image.py` renders the cover with Pillow into `entry.png`
(1024x1024, deterministic — two runs are byte-identical). `main.py` is
standard-library-only Python and simply copies the pre-rendered `entry.png`
to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

```sh
python3 build_image.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
