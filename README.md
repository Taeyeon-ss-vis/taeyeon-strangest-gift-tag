# The Strangest Gift Tag Under the Christmas Tree

[![make.fun · u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/Taeyeon-ss-vis/taeyeon-strangest-gift-tag/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/Taeyeon-ss-vis/taeyeon-strangest-gift-tag/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

A small Python program that writes one strange Christmas gift tag to the
exact output path the gate reads.

## Requirement map

| Requirement | Evidence |
| --- | --- |
| Program in a new repository (`main.py` or `main.ts`) | `main.py` in this repository |
| Writes one text to `/output/entry.txt` | `main.py` defaults to `/output` and writes `entry.txt` there, creating the directory if needed |
| UTF-8 text, 1 to 120 characters, not only whitespace | `main.py` writes with `encoding="utf-8"`; `test_entry.py` asserts the decoded length and non-whitespace content |
| One short self-contained gift tag | The entry is a single To/From tag with one complete scene |
| Funny original holiday microfiction | A seven-year-old receives a present from her thirty-seven-year-old self |
| Twist that changes the whole story | The final clause reveals the future self knows Ben's drone breaks on Boxing Day |
| Brevity, every character counts | Named people, two ages, one tempting trade, and one dated consequence carry the joke |

## Run

```bash
python3 main.py
cat /output/entry.txt
```

For local testing only, `ENTRY_OUTPUT_DIR` can point the program at a clean
temporary directory. Without that variable, the output is exactly
`/output/entry.txt`.

## Test

```bash
python3 -m unittest -v
```

The test runs `main.py` into a clean temporary output directory and asserts
that `entry.txt` exists, decodes as UTF-8, holds one non-empty line of 1 to
120 characters, and reports its byte length.

---

Built for [make.fun](https://make.fun/?ref=phvh169y&utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103) · [The Strangest Gift Tag Under the Christmas Tree](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?ref=phvh169y&utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
