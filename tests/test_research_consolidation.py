"""Union guarantee for the new devsuite-research skill (shared with Plugin-Skill-Studio studio-research)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.routing import LOCAL_WORKFLOWS, route  # noqa: E402
from tests.test_review_consolidation import check_matrix, read_json  # noqa: E402

CONSOLIDATION = ROOT / "references" / "consolidation"
SKILL = ROOT / "skills" / "devsuite-research"
MODES = SKILL / "modes"


class ResearchConsolidationTests(unittest.TestCase):
    def test_shared_research_modes_match_hashes(self):
        pinned = read_json(CONSOLIDATION / "shared-research-modes.json")["files"]
        self.assertEqual(set(pinned), {"note.md", "systematic.md"})
        for name, digest in pinned.items():
            data = (MODES / name).read_text(encoding="utf-8").replace("\r\n", "\n").encode("utf-8")
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)

    def test_shared_research_modes_have_no_package_links(self):
        for name in read_json(CONSOLIDATION / "shared-research-modes.json")["files"]:
            text = re.sub(r'<a id="[^"]*"></a>', "", (MODES / name).read_text(encoding="utf-8"))
            self.assertNotRegex(text, r"\]\(\.\./|skills/|studio-|devsuite-|policy\.md|communicate-clearly|automate-ui", name)

    def test_research_matrix_union(self):
        matrix = read_json(CONSOLIDATION / "research-matrix.json")
        self.assertEqual(check_matrix(matrix), [])
        self.assertFalse([e["id"] for e in matrix["entries"] if e.get("status") == "dropped"])
        self.assertEqual({s["id"] for s in matrix["sources"]}, {"studio.research", "studio.research-systematically"})

    def test_research_triggers_route_to_their_mode(self):
        matrix = read_json(CONSOLIDATION / "research-matrix.json")
        misses = []
        for entry in matrix["entries"]:
            target = entry.get("target") or ""
            if entry["kind"] != "trigger" or "skills/devsuite-research/SKILL.md#mode-" not in target:
                continue
            want = target.split("#mode-", 1)[1]
            result = route(entry["text"])
            if (result["skill"], result["mode"]) != ("devsuite-research", want):
                misses.append(f"{entry['id']}: got {result['skill']}/{result['mode']}, want devsuite-research/{want}")
        self.assertEqual(misses, [])

    def test_research_requests_route_to_devsuite_research(self):
        for request, mode in (("look into this library", "note"), ("research the third-party API docs", "note"),
                              ("verify the SDK facts against version-matched documentation", "systematic")):
            result = route(request)
            self.assertEqual((result["skill"], result["mode"]), ("devsuite-research", mode), request)

    def test_research_is_a_local_workflow_and_implement_points_to_it(self):
        self.assertIn("devsuite-research", LOCAL_WORKFLOWS)
        implement = (ROOT / "skills" / "devsuite-implement" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("[devsuite-research](../devsuite-research/SKILL.md)", implement)
        self.assertNotIn("refactoring, research or UI-automation", implement)

    def test_shared_execute_spec_run_names_no_research_skill(self):
        self.assertNotIn("(`research`)", (ROOT / "skills/devsuite-implement/modes/spec-run.md").read_text(encoding="utf-8"))
        pinned = json.loads((CONSOLIDATION / "shared-execute-modes.json").read_text(encoding="utf-8"))["files"]
        data = (ROOT / "skills/devsuite-implement/modes/spec-run.md").read_text(encoding="utf-8").replace("\r\n", "\n")
        self.assertEqual(hashlib.sha256(data.encode("utf-8")).hexdigest(), pinned["spec-run.md"])


if __name__ == "__main__":
    unittest.main()
