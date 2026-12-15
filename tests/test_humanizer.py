import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "watermark"))
sys.path.insert(0, str(ROOT / "scripts"))

import clean_watermarks
import check_wikipedia_updates


class TestWatermarkCleaner(unittest.TestCase):
    def test_strips_zero_width_and_leakage(self):
        raw = "Hello\u200b world\u00a0test oaicite :contentReference[oaicite:0]{index=0}"
        cleaned, report = clean_watermarks.clean_text(raw)
        self.assertEqual(cleaned, "Hello world test  ")
        self.assertGreaterEqual(report["total_removed_or_normalized"], 4)

    def test_preserves_persian_zwnj_when_enabled(self):
        raw = "می\u200cخواهم\u200b بروم"
        cleaned, report = clean_watermarks.clean_text(raw, keep_persian_zwnj=True)
        self.assertEqual(cleaned, "می\u200cخواهم بروم")
        self.assertEqual(report["total_removed_or_normalized"], 1)


class TestWikipediaSyncRenderer(unittest.TestCase):
    def test_renders_sections_markdown(self):
        md = check_wikipedia_updates.render_sections_md({
            "source_url": "https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing",
            "revid": 12345,
            "checked_at_utc": "2026-12-15T00:00:00Z",
            "section_count": 1,
            "sections": [{"level": "2", "line": "Content", "anchor": "Content"}],
        })
        self.assertIn("12345", md)
        self.assertIn("Content", md)


if __name__ == "__main__":
    unittest.main()
