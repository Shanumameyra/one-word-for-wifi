# One Word for Your Wi-Fi

[![make.fun · u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![rank](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/Shanumameyra/one-word-for-wifi/rank.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![reward](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/Shanumameyra/one-word-for-wifi/reward.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

Entry for the [make.fun bounty "One Word for Your Wi-Fi"](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72) ($2, 1st place only).

## The word

**Catfish**

Home Wi-Fi shows full bars and loads nothing: it promised a connection and delivered a stranger. One common word, funny at once, true to how Wi-Fi actually behaves, a fresh angle on a familiar annoyance — and a network name people would laugh at in the Wi-Fi list.

## How it runs

`main.py` writes the single word to `<MAKEFUN_OUTPUT_DIR>/entry.txt` (the grader mounts that directory at `/output`; outside the grader it falls back to `/output`). No trailing newline — 7 bytes, well inside the gate's 1–20 characters. The code directory is mounted read-only in the grader, so the program writes only to the output directory, with an `OSError` fallback to the literal `/output` mount. Output is constant and deterministic: every run produces the byte-identical `entry.txt`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt  # Catfish
```

## License

MIT — see [LICENSE](LICENSE).
