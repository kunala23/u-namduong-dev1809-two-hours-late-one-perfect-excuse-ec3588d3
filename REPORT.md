# Build report

- Slug: u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3
- Title: Two Hours Late, One Perfect Excuse
- Entry fee: $0 (free entry stated in RULES.txt; no entry fee in
  the kit, $2 prize pool escrowed by the sponsor)
- Deadline: 20 Dec 2026 07:05 WIB (2026-12-20T00:05:00Z)
- Repo: https://github.com/kunala23/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3

## RULES summary

- Program entry (main.py or main.ts at repo root) writes one text
  to `/output/entry.txt`.
- Gate: UTF-8 text, 1–180 characters, not only whitespace.
- Task: one believable but ridiculous text to the boss after
  waking up 2 hours late, 25 words max.
- Judge: AI judge compares entries two at a time; criteria in
  order are on-scenario, funniest, relatable, original, believable.
- No human-only step (no X/TikTok post, Roblox Studio, deposit,
  or real funds required to enter).
- OSI LICENSE required; README carries the three live make.fun
  badges; GitHub About needs a make.fun website and topic makefun.

## Entry

> Boss, I'm two hours late, so sorry. My cat sat on my alarm, my
> phone, and apparently my whole morning. Leaving now, coffee's
> on me!

25 words, 131 characters.

## Local gate test

Command:

```sh
python3 -P -s main.py
```

Result: wrote `/output/entry.txt`; `words=25 chars=131`;
independent check: `chars_stripped 131 words 25 gate_pass True`.

An earlier draft was revised after testing: it never said "two
hours late" explicitly and a standalone em dash inflated the word
count, so the message was rewritten to name the two hours and
land at exactly 25 words, then retested successfully.

Note: `/tmp` was 100% full on the build machine, so the fresh kit
was downloaded to the workspace instead of `/tmp`; same kit URL.

## Build-only note

Build only: this worker did not bundle transcripts, submit, pay,
claim, comment, bet, or post anywhere. The coordinator bundles
and submits.
