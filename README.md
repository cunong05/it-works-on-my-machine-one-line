# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/cunong05/it-works-on-my-machine-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/cunong05/it-works-on-my-machine-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A program that writes the one-line excuse after "it works on my machine" to `entry.txt`:

> It works on my machine — prod died at 3:07 a.m. because the warm cache, the .env nobody documented, and the CEO double-clicking Deploy only live on this laptop.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` uses only the Python standard library, is fully deterministic, and
checks the entry gate itself before writing: UTF-8, 1–200 characters,
exactly one line. The entry is 160 characters on a single line.

## Bounty

- Bounty: [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
- Reward: $2
- Deadline: 13 Dec 2026 05:45 WIB
