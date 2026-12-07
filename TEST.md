# Test results

Bounty: What You'd Do With Your Last $100
Slug: u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 280 characters,
not only white space.

## Entry text (exact)

> I'd buy a used laptop, a month of internet, and a coffee — then build something and sell it before the money runs out.

- Characters: 118
- Bytes (UTF-8): 120
- Single line: yes, no trailing newline
- Gate 1–280 characters: PASS
- Exact match against specified text: yes

## Commands and results

- `python3 -m py_compile main.py` — OK
- `MAKEFUN_OUTPUT_DIR=/tmp/l100a python3 main.py` — wrote entry.txt
- `MAKEFUN_OUTPUT_DIR=/tmp/l100b python3 main.py` — wrote entry.txt
- `cmp /tmp/l100a/entry.txt /tmp/l100b/entry.txt` — BYTE-IDENTICAL: yes
- Default run `python3 main.py` — wrote /output/entry.txt, same hash
- SHA-256 of /output/entry.txt: d2341a9287df1157d320d07bb7e73912bd4c72d44967a5a7c25b380e3de6f9b9
- `main.py` uses stdlib only (`os`, `sys`, `pathlib`); no network, no
  randomness, no clock.
- Environment: Python 3.12.3 (target is Python 3.13; code uses nothing
  version-specific).

## Revision (thinking_revised)

- main.py revised in a second pass: after the text round-trip check, also
  verify the written bytes equal `ENTRY.encode("utf-8")`.
- Re-tested twice (`MAKEFUN_OUTPUT_DIR=/tmp/l100c` and `/tmp/l100d`):
  byte-identical, SHA-256 unchanged:
  d2341a9287df1157d320d07bb7e73912bd4c72d44967a5a7c25b380e3de6f9b9
  (118 chars, 120 bytes).

## Kit

Downloaded from https://make.fun/c/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/kit
(HTTP 200, 8,805,707 bytes) to ~/workspace/makefun/kit-last100/,
RULES.txt read in full (81,631 bytes). Kit deadline 2026-12-07T16:02:00Z
(= 2026-12-08 00:02 Asia/Shanghai; task states 2026-12-08 00:00).
No local grade for this bounty; the server grades every entry.
Local only: not submitted, pushed, registered, or signed in.
