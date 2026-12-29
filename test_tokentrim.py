import tempfile
import unittest
from pathlib import Path

import tokentrim


class TestTokenTrim(unittest.TestCase):
    def test_dedupe_and_ansi_strip(self):
        raw = (
            "\x1b[32mOK\x1b[0m\n"
            "2026-12-29 10:00:00 ERROR timeout\n"
            "2026-12-29 10:00:01 ERROR timeout\n"
            "2026-12-29 10:00:02 ERROR timeout\n"
            "\n\n\n"
            "done\n"
        )
        cleaned, st = tokentrim.trim_text(raw, strip_ansi=True, strip_timestamps=True)
        self.assertNotIn("\x1b[", cleaned)
        self.assertIn("2 repeated line(s) omitted", cleaned)
        self.assertGreater(st["saved_pct"], 0)
        self.assertLess(st["new_lines"], st["orig_lines"])

    def test_pack_directory_ignores_junk(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "app.py").write_text("print('hi')\n\n\n\nprint('bye')\n", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "skip.js").write_text("ignored", encoding="utf-8")
            bundle, st = tokentrim.pack_directory(root, extensions=["py", "js"])
            self.assertEqual(st["files"], 1)
            self.assertIn("app.py", bundle)
            self.assertNotIn("skip.js", bundle)


if __name__ == "__main__":
    unittest.main()
