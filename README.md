# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ljy13392272268-wq/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ljy13392272268-wq/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A program that writes one front-page image summing up the world news of Saturday 28 November 2026: 32 stories across 8 regions and fields, with a world map, a UTC timeline, a date check and a confidence label on every card. render.py draws it from stories.py; main.py writes the pre-rendered image to the output directory.

## Run it

```sh
mkdir -p out && python3 main.py out
```

## How it was checked

Every story was verified against a wire or official source for 28 November 2026 (UTC); the two wrong-date stories from the previous day's edition are named in the DATE CHECK box instead of being used as news. The program runs twice and writes byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=s2zezgk9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
