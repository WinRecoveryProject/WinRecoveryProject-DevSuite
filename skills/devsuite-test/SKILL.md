---
name: devsuite-test
description: "Use for feature testing, broad QA, user journeys, regression checks and evidence-based verification; when implementing features and bug fixes test-first with red-green-refactor cycles, adding regression tests or designing behavior through test assertions (even if the user says \"write tests for this\"); or when a feature, bug fix or behavior change should run as a recorded red-green-refactor cycle. Do NOT use for throwaway exploratory prototypes."
---

# Test behavior and state

<a id="policy"></a>
Read [the policy](../../references/policy.md) and [platform guidance](../../references/platforms.md). Avoid production purchases, account changes, messages and destructive tests without authority.

Pick one mode and read only its file. A green unit suite does not establish full QA.

| Mode | Use when | Read |
|---|---|---|
| <a id="mode-qa"></a>qa | Test a change or a whole product: acceptance criteria to checks, edge and failure cases, journeys, state, accessibility, and a PASS/PARTIAL/FAIL/INCONCLUSIVE verdict | [modes/qa.md](modes/qa.md) |
| <a id="mode-tdd"></a>tdd | Build a feature or fix test-first through a public seam: red, minimal green, verify, one vertical slice at a time | [modes/tdd.md](modes/tdd.md) |
| <a id="mode-cycle"></a>cycle | Run a recorded red-green-refactor cycle for a feature, bug fix or behavior change, with the evidence of each step | [modes/cycle.md](modes/cycle.md) |

Mode resources: `modes/tdd/` holds the mocking guidelines and test examples, and `modes/cycle/` holds the guide to writing good tests.

<a id="src-devsuite-test-environment"></a>
Visible flows use the named actual browser or session. [Environment](../devsuite-environment/SKILL.md) handles desktop and handoffs.

In this package, authorized implementation is [devsuite-implement](../devsuite-implement/SKILL.md), review is [devsuite-review](../devsuite-review/SKILL.md), and defects without a demonstrated cause go to [devsuite-debug](../devsuite-debug/SKILL.md). DevSuite has no dedicated module-design workflow: where a mode points to the package's module-design guidance, use the platform guidance instead.

The mode files and everything under `modes/` are shared byte-for-byte with Plugin-Skill-Studio `studio-test`. Change them only together with Studio, and update `references/consolidation/shared-test-modes.json` in both packages.
