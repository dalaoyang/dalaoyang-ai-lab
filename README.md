# DaLaoYang AI Lab

[English](README_EN.md) · [个人博客](https://www.dalaoyang.cn/) · [反馈与讨论](https://github.com/dalaoyang/dalaoyang-ai-lab/issues)

我把自己用 AI 写代码时反复用到的做法整理成了可以单独安装的 Skills。每次遇到一个坑，我会留下一份能重试的例子，写明它在什么情况下会失效。

**第一组实验围绕一个问题展开：多找一个 Agent，什么时候值得？**

从 [为什么我把专家模式改成按需开启](practices/expert-mode.md) 开始，或者直接选一个眼前的问题。

## 按任务选 Skill

| 你遇到的情况 | Skill | 会得到什么 |
|---|---|---|
| 想并行开发，又担心相互覆盖 | [expert-mode](skills/expert-mode/SKILL.md) | 分工、资源冲突和退出条件，显式启用 |
| 实现者说测试通过了，想找人再看一眼 | [independent-review](skills/independent-review/SKILL.md) | 有复现条件和证据的初审意见 |
| 修复只有几行，担心影响其他模块 | [incremental-review](skills/incremental-review/SKILL.md) | 逐项复审结果和需要扩查的范围 |
| 会话太长，换人后担心重复执行 | [session-handoff](skills/session-handoff/SKILL.md) | 一屏交接记录和恢复检查 |
| 想知道新会话首次读取占了多少输入 | [token-audit](skills/token-audit/SKILL.md) | 可复算的数据和统计限制 |

## 在 Codex 中试用

将所需的完整技能目录放入目标项目的 `.agents/skills/`。下面只安装交接技能，适合在目标 Git 仓库根目录执行。已有同名目录时会停止。运行前可先阅读上表中的指令。

~~~sh
(
  set -eu
  dest=.agents/skills/session-handoff
  tmp=$(mktemp -d)
  git clone --depth 1 https://github.com/dalaoyang/dalaoyang-ai-lab.git "$tmp/lab"
  mkdir -p .agents/skills
  mkdir "$dest"
  cp -R "$tmp/lab/skills/session-handoff/." "$dest/"
  echo "临时副本保留在 $tmp/lab"
)
~~~

在目标项目里打开 Codex，必要时重启会话，输入以下请求。

> $session-handoff 把当前工作整理成一屏交接摘要。列出未提交的变更、仍在执行的动作，以及接手后第一项只读检查。只回复文本。

安装其他技能时将命令中两处 `session-handoff` 换成对应目录名。技能提供执行步骤，实际可用的工具、权限和会话续接能力取决于客户端。独立评审需要独立的评审者。

## 动手验证

[修完一个问题，下一轮该看多少代码？](practices/review.md) 提供一段复审请求。[电脑唤醒后，先别重跑上一条命令](practices/handoff.md) 提供三个交接练习。

在本仓库根目录用 Python 3 运行以下命令，无需安装依赖。

~~~sh
python3 skills/token-audit/scripts/audit.py skills/token-audit/examples/calls.csv
python3 -m unittest discover -s tests -v
~~~

样例包含 4 次调用，非缓存输入共 600，两个会话首次出现的非缓存输入共 450，占 75%。这个数字来自合成数据，不能解释为能节省 75% 的费用。

## 分享一次失败

欢迎在 Issue 中附上最小复现、预期结果、实际结果和已尝试的方法。请用虚构数据替换真实记录，省略私人路径、原始对话、项目标识和凭据。
