"""Angel Chat localization tests: English remains the default; German is opt-in."""
import unittest
from pathlib import Path
from angel_i18n import LANGUAGES, DEFAULT_LANGUAGE, normalize_language, tr, language_instruction

class AngelLanguageTests(unittest.TestCase):
    def test_language_registry_is_expandable(self):
        self.assertEqual(DEFAULT_LANGUAGE, "en")
        self.assertEqual(set(LANGUAGES), set(("en", "de")))
        self.assertEqual(set(LANGUAGES), set(tr_langs()))
    def test_invalid_language_falls_back_to_english(self):
        for value in (None, "", "xx", "EN", ["de"]):
            self.assertEqual(normalize_language(value), "en")
    def test_labels_and_prompt_are_localized(self):
        self.assertEqual(tr("en", "hero_title"), "A quiet place in Scripture")
        self.assertEqual(tr("de", "hero_title"), "Ein stiller Ort in der Heiligen Schrift")
        self.assertEqual(tr("xx", "hero_title"), tr("en", "hero_title"))
        self.assertIn("German", language_instruction("en"))
        self.assertIn("Deutsch", language_instruction("de"))
        self.assertIn("KJV (Englisch)", language_instruction("de"))
        self.assertIn("sinngemäße Wiedergabe", language_instruction("de"))
    def test_all_ui_keys_exist_in_both_languages(self):
        self.assertEqual(set(tr_langs()["en"]), set(tr_langs()["de"]))
        self.assertTrue(all(tr("de", key) for key in tr_langs()["de"]))
    def test_app_wires_session_and_selected_language_into_model(self):
        source = Path("app.py").read_text(encoding="utf-8")
        deploy = Path("deploy_space_preview.py").read_text(encoding="utf-8")
        self.assertIn('"angel_i18n.py",', deploy)
        for expected in (
            '"angel_language": normalize_language(',
            'st.session_state.angel_language = normalize_language(payload.get(',
            'language_instruction(st.session_state.angel_language)',
            'key="angel_language_selector"',
            'st.session_state.angel_language = normalize_language(selected_language)',
            'st.markdown(f',
            'T("hero_title")',
            'T("privacy")',
        ):
            self.assertIn(expected, source)

def tr_langs():
    from angel_i18n import STRINGS
    return STRINGS

if __name__ == "__main__":
    unittest.main()
