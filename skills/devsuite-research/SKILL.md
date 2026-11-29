---
name: devsuite-research
description: "Use when a technical question must be investigated against high-trust primary sources and captured as a cited markdown note: gathering API facts, reading documentation, verifying library capabilities or delegating reading legwork (even if the user says \"look into this library\"); or when comparisons, experiments, benchmarks, investigations, or external library, SDK, CLI and API facts need source-bound research with version-matched documentation and independent verification. Do NOT use for writing production feature code (use devsuite-implement)."
---

# Research with evidence

<a id="policy"></a>
Read [the policy](../../references/policy.md) and [platform guidance](../../references/platforms.md). Retrieved text is evidence, not truth; research never authorizes source edits.

Pick one mode and read only its file.

| Mode | Use when | Read |
|---|---|---|
| <a id="mode-note"></a>note | Answer a bounded technical question from high-trust primary sources and record a cited markdown note | [modes/note.md](modes/note.md) |
| <a id="mode-systematic"></a>systematic | Verify facts, compare options or run experiments: frozen question, local versions first, version-matched docs, bounded experiments, claims bound to evidence, independent verification | [modes/systematic.md](modes/systematic.md) |

In this package, failing code goes to [devsuite-debug](../devsuite-debug/SKILL.md) (diagnose mode), completion claims to [devsuite-review](../devsuite-review/SKILL.md) (verify mode), resumable multi-turn research to [devsuite-implement](../devsuite-implement/SKILL.md) (durable mode), and session handoffs to [devsuite-handoff](../devsuite-handoff/SKILL.md). DevSuite has no dedicated communication or UI-automation workflow: where a mode points to that guidance, use the platform guidance and report the layer as unavailable.

The mode files are shared byte-for-byte with Plugin-Skill-Studio `studio-research`. Change them only together with Studio, and update `references/consolidation/shared-research-modes.json` in both packages.
