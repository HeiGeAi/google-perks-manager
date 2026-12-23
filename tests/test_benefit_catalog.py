import json
import re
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
        self.assertGreaterEqual(row["checked_on"], "2026-12-10")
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
        steps, english_steps = " ".join(row["steps"]), " ".join(translated["steps"])
        self.assertIn("Gemini Helium", steps)
        self.assertIn("Gemini Helium", english_steps)
        self.assertIn("每 7 天重新连接", steps)
        self.assertIn("every 7 days", english_steps)
        self.assertNotIn("暂无用量仪表", row["eligibility"])
        self.assertNotIn("no usage meter", translated["eligibility"])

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

    def test_every_entry_has_a_checked_date_and_https_links(self):
        for row in self.catalog:
            for name in ("id", "title", "provider", "summary", "eligibility", "action_label", "claim_url",
                         "source_url", "checked_on"):
                self.assertTrue(row.get(name), (row["id"], name))
            self.assertRegex(row["checked_on"], r"^20\d{2}-\d{2}-\d{2}$", row["id"])
            for name in ("claim_url", "verification_url", "source_url"):
                if name in row:
                    self.assertTrue(row[name].startswith("https://"), (row["id"], name))

    def test_chinese_copy_has_no_doubled_or_spaced_full_stops(self):
        for row in self.catalog:
            text = json.dumps({k: row[k] for k in ("summary", "eligibility", "steps") if k in row}, ensure_ascii=False)
            self.assertNotIn("。。", text, row["id"])
            self.assertNotIn("。 ", text, row["id"])

    def test_plan_changes_verified_on_2026_12_18(self):
        self.assertEqual(set(self.by_id["project-genie"]["plan_values"]), {"ultra-5x", "ultra-20x"})
        self.assertEqual(set(self.by_id["antigravity-carbon"]["plan_values"]), {"pro", "ultra-5x", "ultra-20x"})
        pillowfort = self.by_id["pillowfort"]
        self.assertEqual(set(pillowfort["plan_values"]), {"ultra-5x", "ultra-20x"})
        self.assertIn("Pro", pillowfort["eligibility"])
        self.assertEqual(self.english["project-genie"]["plan_values"]["ultra-5x"], "Included")

    def test_latest_update_summarises_the_2026_12_18_changes(self):
        row, translated = self.by_id["pillowfort"], self.english["pillowfort"]
        self.assertEqual(row["new_on"], "2026-12-18")
        for text in (row["new_headline"], row["new_summary"]):
            for forbidden in ("——", "—", "--", "「", "」", "『", "』"):
                self.assertNotIn(forbidden, text)
        for name in ("Pillowfort", "Project Genie", "Ultra 5x", "Gemini 4 Carbon", "Antigravity"):
            self.assertIn(name, row["new_summary"])
            self.assertIn(name, translated["new_summary"])
        self.assertTrue(translated["new_headline"])
        # The pilot announcement stays listed until the pilot ends.
        self.assertGreater(self.by_id["third-party-agents"]["expires_on"], row["new_on"])

    def test_perks_added_on_2026_12_23(self):
        for key in ("student-offer", "antigravity-remote-agents", "gemini-agent", "flow-daily-credits"):
            row = self.by_id[key]
            for name in REQUIRED:
                if name != "verification_url":
                    self.assertTrue(row.get(name), (key, name))
            # Open to people without a paid plan, so every plan filter must list them.
            self.assertTrue(row["independent"], key)
            for name in ("title", "summary", "eligibility", "action_label", "steps"):
                self.assertTrue(self.english[key].get(name), (key, name))
        # App hosting and scheduled automations need a paid plan even though Remote Agents do not.
        self.assertIn("仅限 Pro 与 Ultra", self.by_id["antigravity-remote-agents"]["eligibility"])
        self.assertIn("require Pro or Ultra", self.english["antigravity-remote-agents"]["eligibility"])

    def test_student_offer_states_its_deadline_and_renewal(self):
        row, translated = self.by_id["student-offer"], self.english["student-offer"]
        self.assertEqual(row["expires_on"], "2026-12-31")
        self.assertIn("2026-12-31", row["new_headline"])
        self.assertIn("2026-12-31", translated["new_headline"])
        self.assertIn("自动按原价续费", " ".join(row["steps"]))
        self.assertIn("renews automatically", " ".join(translated["steps"]))
        self.assertTrue(row["expiry_note"] and translated["expiry_note"])
        for text in (row["new_headline"], row["new_summary"], self.by_id["antigravity-remote-agents"]["new_summary"]):
            for forbidden in ("——", "—", "--", "「", "」", "『", "』"):
                self.assertNotIn(forbidden, text)

    def test_documented_perk_count_matches_the_catalog(self):
        count = len(self.catalog)
        for name in ("README.md", "README.en.md", "llms.txt"):
            text = (ROOT / name).read_text(encoding="utf-8")
            stated = {int(n) for n in re.findall(r"(\d+)(?: 项| official| Official|-perk| items| official Google perks)", text)}
            self.assertEqual(stated, {count}, name)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"](#内置-{count}-项-google-官方权益速查)", readme)
        self.assertIn(f"## 内置 {count} 项 Google 官方权益速查", readme)
        english = (ROOT / "README.en.md").read_text(encoding="utf-8")
        self.assertIn(f"](#{count}-official-google-perks-reference)", english)
        self.assertIn(f"## {count} Official Google Perks Reference", english)


if __name__ == "__main__":
    unittest.main()
