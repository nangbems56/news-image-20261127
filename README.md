# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/nangbems56/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/nangbems56/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

**The World in One Image — Friday 27 November 2026.** Entry for the make.fun competition **news-image-20261127** ("Sum up 27 November's world news in one image").

The program draws a newspaper front-page poster of the day's world news and writes it as a single PNG image: a masthead, the date line, one lead story, and a 2x2 grid of four more stories — five stories in all, each with a short headline and subhead, on off-white newsprint with black type.

The five stories (27 November 2026):

1. **Lead:** Ukraine warns of new Russian mass strike — President Zelenskyy says Russia is preparing a fresh wave of strikes; President Trump says he pressed President Putin to pull back.
2. US storms cut power to nearly a million — Thanksgiving storms knock out power across the US and postpone the Macy's parade.
3. 13 Niger soldiers killed in Sanam attack — National Guard compound attacked near the Mali border.
4. NZ coalition falls one seat short — final results give the National-led coalition 65 of 130 seats.
5. Italy, Kuwait blame Iran for deadly attack — two Italian technicians died in Kuwait; Tehran denies responsibility.

## Run it

```sh
python3 main.py
```

That writes `./entry.png` (1000x1000) in the current directory. Python 3, standard library only — the PNG encoder and the 5x7 bitmap font are hand-rolled inside `main.py`, so there is nothing to install and no network is needed. The program is fully deterministic: two runs produce byte-identical output.

## License

MIT — see `LICENSE`.

---
<sub>Entered on [make.fun](https://make.fun/?ref=wf6583an&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
