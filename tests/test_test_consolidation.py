"""Union guarantee for devsuite-test and its modes shared with Plugin-Skill-Studio studio-test."""
from __future__ import annotations

import hashlib
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.routing import route  # noqa: E402
from tests.test_review_consolidation import check_matrix, read_json  # noqa: E402

CONSOLIDATION = ROOT / "references" / "consolidation"
SKILL = ROOT / "skills" / "devsuite-test"
MODES = SKILL / "modes"
SHARED = ("tdd.md", "cycle.md", "qa.md", "tdd/mocking.md", "tdd/tests.md", "cycle/writing-good-tests.md")


class TestConsolidationTests(unittest.TestCase):
    def test_shared_test_modes_match_hashes(self):
        pinned = read_json(CONSOLIDATION / "shared-test-modes.json")["files"]
        self.assertEqual(set(pinned), set(SHARED))
        for name, digest in pinned.items():
            data = (MODES / name).read_text(encoding="utf-8").replace("\r\n", "\n").encode("utf-8")
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)

    def test_shared_test_modes_have_no_package_links(self):
        for name in read_json(CONSOLIDATION / "shared-test-modes.json")["files"]:
            text = re.sub(r'<a id="[^"]*"></a>', "", (MODES / name).read_text(encoding="utf-8"))
            self.assertNotRegex(text, r"\]\(\.\./|skills/|studio-|devsuite-|policy\.md|codebase-design", name)

    def test_test_matrix_union(self):
        matrix = read_json(CONSOLIDATION / "test-matrix.json")
        self.assertEqual(check_matrix(matrix), [])
        self.assertFalse([e["id"] for e in matrix["entries"] if e.get("status") == "dropped"])
        self.assertEqual({s["id"] for s in matrix["sources"]},
                         {"studio.tdd", "studio.test-driven-development", "devsuite.devsuite-test",
                          "codex-dev-workflows.feature-testing", "codex-dev-workflows.comprehensive-qa"})

    def test_test_triggers_route_to_their_mode(self):
        matrix = read_json(CONSOLIDATION / "test-matrix.json")
        misses = []
        for entry in matrix["entries"]:
            target = entry.get("target") or ""
            if entry["kind"] != "trigger" or "skills/devsuite-test/SKILL.md#mode-" not in target:
                continue
            want = target.split("#mode-", 1)[1]
            result = route(entry["text"])
            if (result["skill"], result["mode"]) != ("devsuite-test", want):
                misses.append(f"{entry['id']}: got {result['skill']}/{result['mode']}, want devsuite-test/{want}")
        self.assertEqual(misses, [])

    def test_test_requests_route_to_devsuite_test(self):
        for request, mode in (("write tests for this", "tdd"), ("run a recorded red-green-refactor cycle", "cycle"),
                              ("do a broad QA pass of the user journeys", "qa"), ("Plan the test approach", "qa")):
            result = route(request)
            self.assertEqual((result["skill"], result["mode"]), ("devsuite-test", mode), request)

    def test_guide_keeps_package_specific_contract(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for phrase in ("[the policy](../../references/policy.md)", "[platform guidance](../../references/platforms.md)",
                       " [Environment](../devsuite-environment/SKILL.md) handles desktop and handoffs."):
            self.assertIn(phrase, text)
        for mode in ("tdd", "cycle", "qa"):
            self.assertIn(f'<a id="mode-{mode}"></a>', text)


if __name__ == "__main__":
    unittest.main()
