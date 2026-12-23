import ast
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERVICE_TEXT = ROOT / "web" / "service-text.js"
HAN = re.compile(r"[一-鿿]")
ERRORS = {"UserError", "ProviderError", "JobError"}


def translated_keys():
    return set(re.findall(r'^\s*"([^"]+)":', SERVICE_TEXT.read_text(encoding="utf-8"), re.M))


def raised_messages():
    sources = [*sorted((ROOT / "google_manager").glob("*.py")), ROOT / "recipes" / "run_job.py"]
    for source in sources:
        for node in ast.walk(ast.parse(source.read_text(encoding="utf-8"))):
            if not (isinstance(node, ast.Call) and node.args):
                continue
            name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
            message = node.args[0]
            if name in ERRORS and isinstance(message, ast.Constant) and isinstance(message.value, str) \
                    and HAN.search(message.value):
                yield f"{source.name}:{node.lineno}", message.value


class ServiceTextTests(unittest.TestCase):
    def test_every_chinese_service_error_has_an_english_translation(self):
        keys = translated_keys()
        missing = [f"{where} {text}" for where, text in raised_messages() if text not in keys]
        self.assertEqual(missing, [])

    def test_english_text_does_not_assume_a_mac(self):
        # Windows shares the web UI, so English copy must not say "this Mac".
        for script in (ROOT / "web").glob("*.js"):
            self.assertNotIn("this Mac", script.read_text(encoding="utf-8"), script.name)

    def test_current_chinese_text_does_not_assume_a_mac(self):
        # Shared backend and web text appears on Windows too. These two keys only translate
        # phases saved by macOS v0.7.0 and earlier; the Windows app was added after them.
        legacy = {"音画合成在此 Mac 上执行。", "作品已保存到这台 Mac"}
        found = []
        sources = [*sorted((ROOT / "google_manager").glob("*.py")), *sorted((ROOT / "recipes").glob("*.py"))]
        for source in sources:
            for node in ast.walk(ast.parse(source.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Constant) and isinstance(node.value, str) \
                        and HAN.search(node.value) and "Mac" in node.value:
                    found.append(f"{source.name}:{node.lineno}")
        for script in [*(ROOT / "web").glob("*.js"), *(ROOT / "windows").glob("*.cs")]:
            for number, line in enumerate(script.read_text(encoding="utf-8").splitlines(), 1):
                chinese = [text for text in re.findall(r'"([^"]*)"', line) if HAN.search(text) and "Mac" in text]
                found.extend(f"{script.name}:{number}" for text in chinese if text not in legacy)
        self.assertEqual(found, [])

    def render_perks(self, expression, today, language="zh-CN"):
        """Evaluate a web/benefits.js expression against the shipped catalog on a fixed date."""
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js is not installed")
        script = (
            f"const RealDate = Date; const fixed = RealDate.parse('{today}T12:00:00Z');\n"
            "globalThis.Date = class extends RealDate { constructor(...a) { super(...(a.length ? a : [fixed])); }"
            " static now() { return fixed; } };\n"
            "const appInfo = { effectiveLanguage: process.argv[2] };\n"
            "const t = (zh, en) => appInfo.effectiveLanguage === 'en' ? en : zh;\n"
            "const escapeHtml = value => String(value ?? '');\n"
            + (ROOT / "web" / "benefits.js").read_text(encoding="utf-8")
            + "\nconst catalog = JSON.parse(require('fs').readFileSync(process.argv[1], 'utf8'));"
            + "\nconst english = JSON.parse(require('fs').readFileSync(process.argv[3], 'utf8'));"
            + "\nbenefitEnglish = english;"
            + f"\nprocess.stdout.write({expression});"
        )
        result = subprocess.run(
            [node, "-e", script, str(ROOT / "benefits.json"), language, str(ROOT / "web" / "benefits.en.json")],
            capture_output=True, text=True, encoding="utf-8", timeout=30, check=True)
        return result.stdout

    def test_whats_new_lists_every_recent_update_newest_first(self):
        catalog = json.loads((ROOT / "benefits.json").read_text(encoding="utf-8"))
        english = json.loads((ROOT / "web" / "benefits.en.json").read_text(encoding="utf-8"))
        rows = {row["id"]: row for row in catalog}
        order = ("student-offer", "antigravity-remote-agents", "pillowfort", "third-party-agents")
        for language, source in (("zh-CN", rows), ("en", english)):
            html = self.render_perks("renderWhatsNew(catalog.map(localizedBenefit))", "2026-12-23", language)
            positions = [html.find(source[key]["new_headline"]) for key in order]
            self.assertTrue(all(position >= 0 for position in positions), (language, positions))
            self.assertEqual(positions, sorted(positions), language)
            for date in ("2026-12-23", "2026-12-18", "2026-12-10"):
                self.assertIn(f'datetime="{date}"', html)

    def test_student_offer_leaves_whats_new_after_its_deadline(self):
        headline = next(row["new_headline"] for row in json.loads((ROOT / "benefits.json").read_text(encoding="utf-8"))
                        if row["id"] == "student-offer")
        news = "renderWhatsNew(catalog.map(localizedBenefit))"
        notice = "renderQuotaNotice(localizedBenefit(catalog.find(item => item.id === 'student-offer')))"
        self.assertIn(headline, self.render_perks(news, "2026-12-31"))
        self.assertIn("兑换截止", self.render_perks(notice, "2026-12-31"))
        self.assertIn("Redeem by", self.render_perks(notice, "2026-12-31", "en"))
        self.assertNotIn(headline, self.render_perks(news, "2027-01-01"))
        self.assertIn("兑换已截止", self.render_perks(notice, "2027-01-01"))
        self.assertIn("Redemption closed", self.render_perks(notice, "2027-01-01", "en"))

    def test_pilot_and_undated_perks_keep_their_notices(self):
        pilot = "renderQuotaNotice(localizedBenefit(catalog.find(item => item.id === 'third-party-agents')))"
        self.assertIn("试点到期日", self.render_perks(pilot, "2026-12-23"))
        self.assertIn("试点期已过", self.render_perks(pilot, "2027-01-10"))
        undated = "renderQuotaNotice(catalog.find(item => item.id === 'flow'))"
        self.assertEqual(self.render_perks(undated, "2026-12-23"), "")

    def test_composed_messages_translate_in_english(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js is not installed")
        samples = {
            "已提交释放，实例列表尚未更新。算力费率待核对。":
                "The stop request was submitted. The instance list has not updated yet. The compute rate is unverified.",
            "已从当前列表确认实例释放。算力费率待核对。":
                "The current list confirms the instance was stopped. The compute rate is unverified.",
            "谷歌羊毛管理器只能通过本机地址访问。": "Google Perks Manager can only be accessed from this computer.",
            "ComfyUI 已启动，但节点 MiniMaxH3ImageToVideo 没有加载。":
                "ComfyUI started, but node MiniMaxH3ImageToVideo did not load.",
        }
        script = (
            "const appInfo = { effectiveLanguage: 'en' };\n"
            + SERVICE_TEXT.read_text(encoding="utf-8")
            + "\nconst samples = JSON.parse(process.argv[1]);"
            + "\nprocess.stdout.write(JSON.stringify(samples.map(text => serviceText(text, 'FALLBACK'))));"
        )
        result = subprocess.run([node, "-e", script, json.dumps(list(samples), ensure_ascii=False)],
                                capture_output=True, text=True, encoding="utf-8", timeout=30, check=True)
        self.assertEqual(json.loads(result.stdout), list(samples.values()))


if __name__ == "__main__":
    unittest.main()
