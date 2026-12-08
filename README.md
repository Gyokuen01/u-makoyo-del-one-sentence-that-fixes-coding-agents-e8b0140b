# One Sentence That Fixes Coding Agents

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Gyokuen01/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Gyokuen01/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Bounty page: https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

A tiny program that writes one system-prompt line for AI coding agents —
a fix for the broken verification loop, the failure mode where an agent
declares a task done from reasoning alone without ever running the tests
that would prove the change works.

## The line (167 characters)

> After every change, run the affected tests and read the output; never call a task done until the tests pass — a passing test, not your reasoning, proves the fix works.

Paste it unchanged into a system prompt or `CLAUDE.md`. It names the exact
behaviour (run the affected tests, read the output, do not call the task
done until they pass), closes the loop the agent would otherwise skip, and
is short enough to remember after one read.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with `OUTPUT_PATH`).
Deterministic: the same bytes on every run. No network, no dependencies,
Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
