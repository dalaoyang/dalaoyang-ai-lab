# DaLaoYang AI Lab

[中文](README.md) · [Blog](https://www.dalaoyang.cn/)

A collection of reusable AI coding skills and field notes. The first set explores when a second reviewer earns the time spent loading context. The instructions and field notes are in Chinese.

| Skill | Try it when… |
|---|---|
| [expert-mode](skills/expert-mode/SKILL.md) | You explicitly want help coordinating work across agents. |
| [independent-review](skills/independent-review/SKILL.md) | A fresh reviewer needs to check the version, evidence and counterexamples. |
| [incremental-review](skills/incremental-review/SKILL.md) | You want to verify a fix and decide whether shared code warrants a wider review. |
| [session-handoff](skills/session-handoff/SKILL.md) | A session ended without confirming whether an action completed. |
| [token-audit](skills/token-audit/SKILL.md) | You have per-call usage data and want to measure first-call input. |

Copy a complete skill folder into the target project's `.agents/skills/` directory. Start a Codex session there and try this request.

> $session-handoff Summarize unfinished work and identify the first read-only check. Reply in English without editing files.

Try the synthetic example from the repository root with Python 3.

~~~sh
python3 skills/token-audit/scripts/audit.py skills/token-audit/examples/calls.csv
~~~

First observations account for 450 of 600 uncached input tokens in this sample. This fraction includes necessary context. It does not measure potential savings.

[When to add a reviewer](practices/expert-mode.md) · [Reviewing a fix](practices/review.md) · [Resuming after sleep](practices/handoff.md)
