import json
import shutil
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from serverclaw_evolution_matrix.installer import merge_policy
from serverclaw_evolution_matrix.matrix import matrix_overview, preview_adaptive_limit


class TestMatrixPackage(unittest.TestCase):
    def setUp(self):
        self.tmp_root = ROOT / "data_test_tmp_matrix_package"
        self.tmp_root.mkdir(parents=True, exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.tmp_root, ignore_errors=True)

    def test_preview_limit_matches_documented_rule(self):
        payload = preview_adaptive_limit(high_score_count=12)
        self.assertEqual(payload["effective_limit"], 12)
        payload = preview_adaptive_limit(high_score_count=30)
        self.assertEqual(payload["effective_limit"], 20)

    def test_matrix_overview_contains_strategic_focus_terms(self):
        overview = matrix_overview()
        strategic = set(overview["strategic_focus_terms"])
        self.assertIn("marketing", strategic)
        self.assertIn("publishing", strategic)
        self.assertTrue(overview["scoring"]["duplicate_penalty_enabled"])

    def test_merge_policy_adds_new_scoring_fields_without_dropping_existing(self):
        merged = merge_policy(
            {
                "goal_tags": ["automation"],
                "strategic_focus_terms": ["analytics"],
                "allowed_domains": ["example.com"],
                "catalog_sources": [{"name": "local_only", "type": "local_catalog", "path": "x.json"}],
            }
        )
        self.assertIn("automation", merged["goal_tags"])
        self.assertIn("marketing", merged["strategic_focus_terms"])
        self.assertIn("analytics", merged["strategic_focus_terms"])
        self.assertIn("evomap.ai", merged["allowed_domains"])
        self.assertTrue(any(row.get("name") == "evomap_ranked_assets" for row in merged["catalog_sources"]))

    def test_repo_skeleton_contains_ci_and_quickstart(self):
        self.assertTrue((ROOT / ".github" / "workflows" / "ci.yml").exists())
        self.assertTrue((ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.md").exists())
        self.assertTrue((ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").exists())
        self.assertTrue((ROOT / "docs" / "publishing.md").exists())
        self.assertTrue((ROOT / "docs" / "release-plan-v0.1.0.md").exists())
        self.assertTrue((ROOT / "examples" / "quickstart.md").exists())
        self.assertTrue((ROOT / "examples" / "host_project_checklist.md").exists())
        self.assertTrue((ROOT / "MANIFEST.in").exists())
        self.assertTrue((ROOT / "SECURITY.md").exists())


if __name__ == "__main__":
    unittest.main()
