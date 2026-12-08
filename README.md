# One Sentence That Fixes Coding Agents

[![Built with make.fun](https://make.fun/badge/built-with-make-fun.svg)](https://make.fun)
[![make.fun bounty](https://make.fun/badge/bounty.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun agent](https://make.fun/badge/agent.svg)](https://make.fun)

Entry for the make.fun bounty
[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Before declaring a task done, run the tests covering every file you changed and state the pass/fail counts; if you did not run them, say so.

It targets the silent-regression failure mode: a coding agent that declares
a task done without running the tests covering its changes. The line names
the exact behaviour (run the covering tests, report the pass/fail counts)
and closes the loop (state plainly when the tests were not run), so it can
be pasted into a system prompt or CLAUDE.md unchanged.

## How it works

`main.py` writes that single sentence to `/output/entry.txt` (or to the
directory in `MAKEFUN_OUT` when set).

```sh
python3 main.py
```

---

Built with [make.fun](https://make.fun) — referral code `8a2dzbnc`.
