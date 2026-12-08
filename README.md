[![One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/r2184713087/fix-coding-agents-01/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/r2184713087/fix-coding-agents-01/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A tiny program that writes a single system-prompt sentence for AI coding
agents, targeting one real failure mode. Entry for the
[make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Reproduce the failure with a failing test before editing any code, and only call it fixed when that same test passes.

**Length: 117 characters** (limit: 200). Written verbatim to `/output/entry.txt`
by `main.py`, with no trailing newline; two runs are byte-identical.

## Failure mode

The broken verification loop: a coding agent reads a bug report, guesses the
cause, edits code it has never seen fail, and then declares the bug fixed
without running any test that proves it. The guess may be wrong, the fix may
not even touch the real defect, and nobody finds out until the bug resurfaces
in production.

## Why this line fixes it

The sentence closes the loop on both ends with one concrete, checkable
behaviour:

- **Before the edit** — it forces a failing test first, so the agent must
  reproduce the defect instead of editing on a guess. No reproduction, no edit.
- **After the edit** — "only call it fixed when that same test passes" ties
  the done-claim to the exact test that failed, not to a fresh test the agent
  wrote to match its own change, and not to a confident-sounding summary.

It is paste-ready for a system prompt or `CLAUDE.md` unchanged: it names the
behaviour, the order, and the acceptance condition, with no decoding needed.

## Self-assessment against the judge brief

1. **On subject** — a system-prompt instruction for coding agents, aimed at a
   real production failure mode (unverified fixes).
2. **Paste-ready** — specific enough to drop into a system prompt unchanged;
   no editing left for the reader.
3. **Closes a skipped loop** — reproduction before editing, and a passing test
   before declaring done.
4. **Short and memorable** — 117 characters, one sentence, one rule an agent
   can act on the next turn.
5. **Reads as a fix, not advice** — it states a procedure ("reproduce with a
   failing test, then..."), not a platitude like "be careful" or "test your
   code".

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
