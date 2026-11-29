"""Union guarantee for devsuite-handoff and its modes shared with Plugin-Skill-Studio studio-handoff."""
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
SKILL = ROOT / "skills" / "devsuite-handoff"
MODES = SKILL / "modes"


class HandoffConsolidationTests(unittest.TestCase):
    def test_shared_handoff_modes_match_hashes(self):
        pinned = read_json(CONSOLIDATION / "shared-handoff-modes.json")["files"]
        self.assertEqual(set(pinned), {"handoff.md", "resume.md"})
        for name, digest in pinned.items():
            data = (MODES / name).read_text(encoding="utf-8").replace("\r\n", "\n").encode("utf-8")
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)

    def test_shared_handoff_modes_have_no_package_links(self):
        for name in read_json(CONSOLIDATION / "shared-handoff-modes.json")["files"]:
            text = re.sub(r'<a id="[^"]*"></a>', "", (MODES / name).read_text(encoding="utf-8"))
            self.assertNotRegex(text, r"\]\(\.\./|skills/|studio-|devsuite-|policy\.md", name)

    def test_handoff_matrix_union(self):
        matrix = read_json(CONSOLIDATION / "handoff-matrix.json")
        self.assertEqual(check_matrix(matrix), [])
        self.assertFalse([e["id"] for e in matrix["entries"] if e.get("status") == "dropped"])
        self.assertEqual({s["id"] for s in matrix["sources"]},
                         {"studio.handoff", "devsuite.devsuite-handoff",
                          "codex-dev-workflows.session-handoff", "codex-dev-workflows.resume-interrupted-task"})

    def test_handoff_triggers_route_to_their_mode(self):
        matrix = read_json(CONSOLIDATION / "handoff-matrix.json")
        misses = []
        for entry in matrix["entries"]:
            target = entry.get("target") or ""
            if entry["kind"] != "trigger" or "skills/devsuite-handoff/SKILL.md#mode-" not in target:
                continue
            want = target.split("#mode-", 1)[1]
            result = route(entry["text"])
            if (result["skill"], result["mode"]) != ("devsuite-handoff", want):
                misses.append(f"{entry['id']}: got {result['skill']}/{result['mode']}, want devsuite-handoff/{want}")
        self.assertEqual(misses, [])

    def test_handoff_requests_route_to_devsuite_handoff(self):
        for request, mode in (("save progress", "handoff"), ("write a portable markdown handoff", "handoff"),
                              ("resume the interrupted work", "resume"), ("genoptag det afbrudte arbejde", "resume")):
            result = route(request)
            self.assertEqual((result["skill"], result["mode"]), ("devsuite-handoff", mode), request)

    def test_guide_keeps_package_specific_contract(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for phrase in ("[process jobs](../devsuite-jobs/SKILL.md)", "[Codex Tasks](../devsuite-tasks/SKILL.md)",
                       "never restart from a missing receipt alone", "Zilvereyes Context Handoff"):
            self.assertIn(phrase, text)
        for mode in ("handoff", "resume"):
            self.assertIn(f'<a id="mode-{mode}"></a>', text)


if __name__ == "__main__":
    unittest.main()
