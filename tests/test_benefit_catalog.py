import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("id", "title", "provider", "summary", "eligibility", "action_label", "claim_url",
            "verification_url", "source_url", "checked_on", "steps")
TRANSLATED = {"title", "summary", "eligibility", "action_label", "comparison", "steps",
              "plan_unit", "plan_values", "quota_note", "expiry_note", "new_headline", "new_summary"}


class BenefitCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "benefits.json").read_text(encoding="utf-8"))
        self.english = json.loads((ROOT / "web" / "benefits.en.json").read_text(encoding="utf-8"))
        self.by_id = {row["id"]: row for row in self.catalog}

    def test_every_entry_has_an_english_counterpart_and_no_extras(self):
        self.assertEqual(len(self.by_id), len(self.catalog), "duplicate ids")
        self.assertEqual(set(self.by_id), set(self.english))

    def test_english_entries_only_translate_known_fields(self):
        for key, patch in self.english.items():
            self.assertLessEqual(set(patch), TRANSLATED, key)
            if "steps" in patch:
                self.assertEqual(len(patch["steps"]), len(self.by_id[key]["steps"]), key)
            if "plan_values" in patch:
                self.assertLessEqual(set(patch["plan_values"]), set(self.by_id[key].get("plan_values", {})), key)

    def test_third_party_agents_entry_is_complete(self):
        row = self.by_id["third-party-agents"]
        for name in REQUIRED:
            self.assertTrue(row.get(name), name)
        self.assertEqual(row["checked_on"], "2026-12-10")
        self.assertTrue(row["source_url"].startswith("https://blog.google/"))
        self.assertTrue(row["independent_quota"])
        self.assertEqual(row["expires_on"], "2027-01-09")
        self.assertEqual(set(row["plan_values"]), {"pro", "ultra-5x", "ultra-20x"})
        self.assertEqual(row["plan_values"]["pro"], "不可用")
        translated = self.english["third-party-agents"]
        self.assertEqual(translated["plan_values"]["pro"], "Not available")
        for name in ("quota_note", "expiry_note"):
            self.assertTrue(row[name] and translated[name], name)
        text = " ".join(row["steps"]) + row["summary"]
        for tool in ("Pi", "Hermes Agent", "OpenCode", "OpenClaw", "Amp", "omp", "fx from Vercel"):
            self.assertIn(tool, text)
        self.assertIn("待核实", " ".join(row["steps"]))

    def test_neighbours_state_the_allowance_is_not_shared(self):
        for key in ("ai-studio", "gemini", "antigravity"):
            self.assertIn("第三方编码工具通道", self.by_id[key]["eligibility"], key)
            self.assertIn("third-party coding tool channel", self.english[key]["eligibility"], key)
        self.assertNotIn("全部互相独立", json.dumps(self.catalog, ensure_ascii=False))

    def test_top_table_leads_with_the_four_allowance_pools(self):
        ranked = sorted((x for x in self.catalog if x.get("table_rank")), key=lambda x: x["table_rank"])
        self.assertEqual([x["id"] for x in ranked[:4]], ["third-party-agents", "antigravity", "gemini", "ai-studio"])
        for row in ranked:
            self.assertTrue(row["comparison"] and row["plan_values"], row["id"])
            self.assertTrue(self.english[row["id"]]["comparison"], row["id"])
        new = self.by_id["third-party-agents"]
        self.assertEqual(new["new_on"], "2026-12-10")
        for name in ("new_headline", "new_summary"):
            self.assertTrue(new[name] and self.english["third-party-agents"][name], name)


if __name__ == "__main__":
    unittest.main()
