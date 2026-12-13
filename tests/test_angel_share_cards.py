"""Offline smoke tests for the share-card helpers; no app startup or API calls."""
import ast
import html
import io
import json
import re
import unittest
from pathlib import Path
from types import SimpleNamespace
from PIL import Image
from angel_i18n import DEFAULT_LANGUAGE, language_instruction, normalize_language

source = Path(__file__).resolve().parents[1] / "app.py"
tree = ast.parse(source.read_text(encoding="utf-8"))
names = {"_angel_card_text", "_angel_card_labels", "build_angel_share_card_from_text",
         "render_angel_share_card_preview", "build_angel_share_image_png",
         "_extract_plain_text", "_strip_json_fences"}
subset = ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names], type_ignores=[])
warnings, previews = [], []
ns = dict(re=re, json=json, html=html, DEFAULT_LANGUAGE=DEFAULT_LANGUAGE,
          language_instruction=language_instruction, normalize_language=normalize_language,
          st=SimpleNamespace(warning=warnings.append, markdown=lambda text, **kw: previews.append(text)))
exec(compile(subset, str(source), "exec"), ns)

class Cards(unittest.TestCase):
    def test_sanitize(self):
        self.assertEqual(ns["_angel_card_text"]("  Hope #Faith #Trust today ", 240), "Hope today")

    def test_no_raw_fallback(self):
        ns["_openai_client"] = lambda: None
        self.assertFalse(ns["build_angel_share_card_from_text"]("Private details")["caption"])

    def test_model_response(self):
        data = {"title":"When God feels silent", "caption":"Trust Him. #Faith",
                "hashtags":"#Hope", "kjv_ref":"Psalm 13:5"}
        ns["_openai_client"] = lambda: SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(
            create=lambda **kw: SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps(data)))])
        )))
        card = ns["build_angel_share_card_from_text"]("Read Psalm 13:5.", "de")
        self.assertEqual(card["caption"], "Trust Him.")
        self.assertEqual(card["language"], "de")
        self.assertEqual(card["kjv_ref"], "Psalm 13:5")
        self.assertEqual(ns["build_angel_share_card_from_text"]("No reference")["kjv_ref"], "")

    def test_html_escape(self):
        ns["render_angel_share_card_preview"]("<script>", "Peace & hope", "Psalm 13:5", "en")
        self.assertIn("&lt;script&gt;", previews[-1])
        self.assertIn("Peace &amp; hope", previews[-1])

    def test_png(self):
        for lang, title, caption in [
            ("en", "When God feels silent", "Trust God's character even when the answers are not clear."),
            ("de", "Wenn Gott schweigt", "Gottes Gegenwart hängt nicht davon ab, ob du sie gerade spürst."),
            ("en", "A season of waiting and learning to trust God", "Faith is not certainty about every detail of life. " * 4),
        ]:
            with self.subTest(lang=lang, title=title):
                data = ns["build_angel_share_image_png"](title, caption, "Psalm 13:5", lang)
                self.assertIsNotNone(data)
                with Image.open(io.BytesIO(data)) as im:
                    self.assertEqual(im.size, (1080, 1350))
                    self.assertEqual(im.format, "PNG")
                    im.verify()

if __name__ == "__main__":
    unittest.main()
