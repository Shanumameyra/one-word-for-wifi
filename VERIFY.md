# Verification — One Word for Your Wi-Fi

- Entry word: `Catfish` (7 bytes, no trailing newline)
- Gate: UTF-8, 1–20 chars, not only whitespace — PASS (7 chars, non-whitespace)

## Fresh runs (27 Nov 2026 ~12:25 WIB)

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/verify-wifi-a python3 main.py` → exit 0, `/tmp/verify-wifi-a/entry.txt` = `Catfish`, 7 bytes
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/verify-wifi-b python3 main.py` → exit 0, byte-identical to run 1 (`cmp` clean)

## Read-only simulation (code dir chmod 555, main.py chmod 444)

- `MAKEFUN_OUTPUT_DIR=/tmp/verify-wifi-ro/out python3 main.py` from the read-only dir → exit 0
- Output byte-identical to the fresh runs (`cmp` clean; `od -c` shows exactly `C a t f i s h`)

## Output-path determination (from kit harness source)

- Harness runs `python3 main.py` in /bot with `MAKEFUN_OUTPUT_DIR=/output`
  (`grader/scrape/launch.ts`, `grader/sandbox/types.ts` MOUNT_POINTS,
  `grader/sandbox/k8s.ts:3481`, `docker.ts:652-653`).
- `main.py` reads `MAKEFUN_OUTPUT_DIR` with fallback `/output`, writes
  only there, guarded by try/except OSError with fallback to literal
  `/output`. No argv[1] is used — the harness passes none.

## Top-1 calibration (honest)

- Bounty is blind, no leaderboard: no top-1 entry can be compared.
- Field at build time: 3,930 submissions; only 1st place pays ($2).
- Common already-seen words in the field include Gaslighting, Ghosting,
  Liar, Peekaboo, Wi-Fickle — "Catfish" is none of those and is not
  byte-identical to any entry title seen in the API sample.
- Against the published brief, in order: (1) on-subject — a metaphor for
  Wi-Fi that promises connection and delivers nothing; (2) funny at once —
  "catfish" is a widely understood word, no explanation needed; (3) true —
  full bars, nothing loads, is the most recognisable home Wi-Fi behaviour;
  (4) fresh angle — a dating-scam metaphor applied to a router, not the
  usual "slow/unreliable/moody" reach; (5) single common word, instantly
  readable, and works as a network name (the winning word becomes the
  sponsor's network name).
- No claim of winning: this is a single $2 blind pairwise judged bounty;
  the word is calibrated to the brief's winner standard as far as a blind
  field allows.
