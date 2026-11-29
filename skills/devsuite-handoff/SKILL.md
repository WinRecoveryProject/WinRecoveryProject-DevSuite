---
name: devsuite-handoff
description: "Use when development was interrupted and must resume, or when the user requests an evidence-based session handoff and precise next step; or when ending a session, transferring work to another agent, switching workspaces or preparing a resume point, so context, decisions, evidence and next actions must be compacted into a portable markdown handoff for a fresh session (even if the user just says \"save progress\"). Do NOT use for committing code to git or creating branch PRs (use devsuite-git), or for automatic compaction-lifecycle transfers to a new thread (the Zilvereyes Context Handoff plugin owns those)."
---

# Resume or hand over actual state

<a id="policy"></a>
Read [the policy](../../references/policy.md). Producing a local handoff never automatically sends it.

Pick one mode and read only its file.

| Mode | Use when | Read |
|---|---|---|
| <a id="mode-resume"></a>resume | Resume interrupted work from evidence, or write an evidence-based handoff: recover goal and scope, separate done from unfinished, preserve user changes, continue the smallest milestone | [modes/resume.md](modes/resume.md) |
| <a id="mode-handoff"></a>handoff | Write a portable markdown handoff for a fresh session: temp or scratch storage, pointers instead of copies, Suggested Skills, secret redaction, exact next command | [modes/handoff.md](modes/handoff.md) |

<a id="src-devsuite-handoff-jobs"></a>
Use the integrated [process jobs](../devsuite-jobs/SKILL.md) for local workload lifecycle and [Codex Tasks](../devsuite-tasks/SKILL.md) for registered remote tasks. Discover actual capabilities and retain existing handles; never restart from a missing receipt alone.

<a id="boundary"></a>
Automatic transfer to a new thread when the host reports context compaction belongs to the Zilvereyes Context Handoff plugin, when it is installed. These modes cover handoffs the user asks for and resuming from evidence.

In this package, plan execution and the spec-run mode are [devsuite-implement](../devsuite-implement/SKILL.md), durable state files are devsuite-implement (durable mode), and branch work is [devsuite-git](../devsuite-git/SKILL.md).

The mode files are shared byte-for-byte with Plugin-Skill-Studio `studio-handoff`. Change them only together with Studio, and update `references/consolidation/shared-handoff-modes.json` in both packages.
