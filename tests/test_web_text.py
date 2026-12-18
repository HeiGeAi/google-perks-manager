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
