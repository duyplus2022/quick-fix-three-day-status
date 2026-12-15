# Five-Minute Fix, Three-Day Victory

[![Quick Fix, Three Days Later](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![Rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/duyplus2022/quick-fix-three-day-status/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![Reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/duyplus2022/quick-fix-three-day-status/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

An entry for the make.fun bounty
[Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3):
the funniest one-line status an AI agent posts when its quick fix turned
into a three-day rewrite.

## How it works

`main.py` deterministically writes one status line to `entry.txt` in the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable
(default `/output`). The line is UTF-8 text within the 1 to 280 character
gate, with no clock, randomness, or network access involved.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
