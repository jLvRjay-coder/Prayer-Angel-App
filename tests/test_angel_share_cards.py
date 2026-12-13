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
         "_extract_plain_text", "_strip_json_fences", "_angel_ref_key",
         "_extract_angel_card_refs", "_select_angel_card_ref"}
constants = {"_ANGEL_CARD_BOOKS", "_ANGEL_CARD_REF_PATTERN"}
subset = ast.Module(body=[
    n for n in tree.body
    if (isinstance(n, ast.FunctionDef) and n.name in names)
    or (isinstance(n, ast.Assign) and any(
        isinstance(target, ast.Name) and target.id in constants for target in n.targets
    ))
], type_ignores=[])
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

    def test_source_reference_extraction_and_selection(self):
        extract = ns["_extract_angel_card_refs"]
        select = ns["_select_angel_card_ref"]
        refs = extract("Jesus offers rest (**Matthew 11:28–30**). See 2 Corinthians 12:9.")
        self.assertEqual(refs, ["Matthew 11:28–30", "2 Corinthians 12:9"])
        self.assertEqual(select("Matthew 11:28-30", refs), "Matthew 11:28–30")
        self.assertEqual(select("Psalm 46:10", refs, "Matthew 11:28–30"), "Matthew 11:28–30")
        self.assertEqual(select("Psalm 46:10", refs), "")
        self.assertEqual(select("", ["Matthew 11:28"]), "Matthew 11:28")
        self.assertEqual(select("", [], "Psalm 46:10"), "")
        self.assertEqual(extract("Siehe 2. Korinther 12,9 und Matthäus 11,28."), ["2. Korinther 12,9", "Matthäus 11,28"])
        self.assertEqual(extract("Read Psalm 13."), ["Psalm 13"])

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
