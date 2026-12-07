"""LDS 002–012: inline-source teaching and Biblical Verdict regression tests."""
from pathlib import Path
import unittest

from belief_files import CASE_FILES, manuscript_sections, reader_html, case_href
from test_belief_files import Document, href
from urllib.parse import parse_qs, urlsplit


class LdsVerdictAndReadingsTests(unittest.TestCase):
    def test_upgraded_cases_have_self_contained_comparisons(self):
        for id in ("002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012"):
            sections = manuscript_sections(id, collection="lds")
            self.assertIn("Biblical Verdict", sections)
            self.assertIn("Read compare and discuss", sections)
            verdict = sections["Biblical Verdict"]
            for question in (
                "What does this teaching claim?",
                "What does the New Testament teach?",
                "Where is the fundamental contradiction?",
                "Why does this matter for knowing Christ and salvation?",
                "What should the reader investigate next?",
                "An invitation to examine Christ.",
            ):
                self.assertIn(question, verdict, (id, question))
            # The Biblical Verdict is itself a complete reading experience:
            # do not send readers away to find the essential passages.
            self.assertIn("**The Scripture in context — read here (KJV).**", verdict, id)
            self.assertIn("**Understand the connection.**", verdict, id)
            self.assertGreaterEqual(verdict.count("\n> "), 3, id)
            self.assertNotIn("](https://www.biblegateway.com", verdict, id)
            if id in ("002", "003"):
                for verse in ("John 14:6 (KJV)", "Acts 4:12 (KJV)",
                              "I am the way, the truth, and the life",
                              "Neither is there salvation in any other"):
                    self.assertIn(verse, verdict, (id, verse))
            if id == "002":
                self.assertIn("Moroni 10:3–5 (LDS text, summarized)", verdict)
            discuss = sections["Read compare and discuss"]
            self.assertEqual(discuss.count("### Comparison "), 3, id)
            self.assertEqual(discuss.count("**The biblical connection.**"), 3, id)
            self.assertEqual(discuss.count("**A question to consider.**"), 3, id)
            self.assertIn("KJV", discuss)
            self.assertIn("summar", discuss.lower())
            self.assertGreaterEqual(discuss.count("\n> "), 7, id)

            chapters = CASE_FILES[id]["chapters"]
            labels = [section for section, _, _ in chapters]
            self.assertIn("verdict", labels)
            self.assertEqual(labels.index("verdict"), labels.index("assessment") + 1)
            self.assertEqual(labels.index("discuss"), labels.index("verdict") + 1)
            self.assertEqual(
                set(h for _, _, headings in chapters for h in headings),
                set(sections) - {"Collection notes"},
            )
            for section in ("verdict", "discuss"):
                markup = reader_html(href, section, case_id=id, collection="lds")
                doc = Document(markup)
                self.assertIn("id=\"belief-files\"", markup)
                self.assertIn("Biblical Verdict", markup)
                self.assertEqual(sum(attrs.get("aria-current") == "page" for _, attrs in doc.elements), 1)
                if section == "verdict":
                    excerpts = [attr for tag, attr in doc.elements if tag == "blockquote"]
                    self.assertGreaterEqual(len(excerpts), 2, id)
                    self.assertTrue(all(e.get("class") == "bf-reading" for e in excerpts))
                    self.assertIn("Understand the connection", doc.text)
                if section == "discuss":
                    excerpts = [attr for tag, attr in doc.elements if tag == "blockquote"]
                    self.assertGreaterEqual(len(excerpts), 5, id)
                    self.assertTrue(all(e.get("class") == "bf-reading" for e in excerpts))
                    self.assertIn("The biblical connection", doc.text)
            self.assertTrue(CASE_FILES[id]["pdf"].is_file())
            self.assertTrue(CASE_FILES[id]["pdf"].read_bytes().startswith(b"%PDF-"))

    def test_primary_text_and_latter_day_saint_claims_are_not_confused(self):
        for id, phrases in {
            "002": ("Moroni 10:3–5", "Beloved, believe not every spirit",
                    "Christ died for our sins", "For by grace are ye saved through faith"),
            "003": ("Book of Abraham", "In the beginning was the Word",
                    "beside me there is no God", "In thee shall all nations be blessed"),
            "004": ("Doctrine and Covenants", "partakers of the divine nature",
                    "before me there was no God formed", "For by grace are ye saved through faith"),
            "005": ("Moroni 10", "Forasmuch as many have taken in hand",
                    "He that answereth a matter", "Christ died for our sins"),
            "006": ("Doctrine and Covenants", "an unchangeable priesthood",
                    "Phebe our sister", "For by grace are ye saved through faith"),
            "007": ("Mother in Heaven", "male and female created he them",
                    "we are also his offspring", "eternal life, and this life is in his Son"),
            "008": ("Mountain Meadows", "Blessed are the peacemakers",
                    "one sacrifice for sins", "Love worketh no ill to his neighbour"),
            "009": ("Helen Mar Kimball", "they twain shall be one flesh",
                    "believe not every spirit", "this life is in his Son"),
            "010": ("Emmeline B. Wells", "Let the husband render unto the wife",
                    "But if any provide not for his own", "this life is in his Son"),
            "011": ("Woodruff", "let your communication be",
                    "But if any provide not for his own", "an unchangeable priesthood"),
            "012": ("Jane Manning James", "male and female created he them",
                    "For ye are all the children of God by faith in Christ Jesus", "one mediator between God and men"),
        }.items():
            discuss = Document(reader_html(href, "discuss", case_id=id)).text
            for phrase in phrases:
                self.assertIn(phrase, discuss, (id, phrase))

    def test_closing_conversation_guide_inline_readings(self):
        sections = manuscript_sections("conversation")
        reading = sections["Read a passage rather than trade slogans"]
        self.assertEqual(reading.count("### Guided Reading "), 3)
        self.assertGreaterEqual(reading.count("\n> "), 20)
        self.assertIn("Ephesians 2:1–10 (KJV), complete passage", reading)
        self.assertIn("selected complete verses from the chapter", reading)
        self.assertNotIn("Biblical Verdict", sections)
        self.assertEqual(len(CASE_FILES["conversation"]["chapters"]), 8)
        self.assertNotIn("verdict", [k for k, _, _ in CASE_FILES["conversation"]["chapters"]])

        markup = reader_html(href, "gospel", case_id="conversation")
        rendered = Document(markup)
        blocks = [attrs for tag, attrs in rendered.elements if tag == "blockquote"]
        self.assertGreaterEqual(len(blocks), 8)  # Consecutive KJV verses share a reading block.
        self.assertTrue(all(attrs.get("class") == "bf-reading" for attrs in blocks))
        for quote in ("And you hath he quickened", "For by grace are ye saved through faith",
                      "the Word was made flesh", "Christ died for our sins",
                      "searched the scriptures daily"):
            self.assertIn(quote, rendered.text)
        guide_use = Document(reader_html(href, "evidence", case_id="conversation")).text
        self.assertIn("Using the upgraded case files", guide_use)
        self.assertTrue(CASE_FILES["conversation"]["pdf"].read_bytes().startswith(b"%PDF-"))

    def test_unchanged_cases_and_legacy_bookmarks(self):
        for id in ("conversation",):
            case = CASE_FILES[id]
            sections = manuscript_sections(id)
            chapters = {h for _, _, names in case["chapters"] for h in names}
            self.assertEqual(chapters, set(sections) - {"Collection notes"})
            self.assertNotIn("verdict", [k for k, _, _ in case["chapters"]])
        for id in ("002", "003"):
            url = case_href(href, "verdict", case_id=id)
            q = parse_qs(urlsplit(url).query)
            self.assertEqual(q["case"], [id])
            self.assertEqual(q["section"], ["verdict"])
            self.assertNotIn("collection", q)
            self.assertNotIn("token", q)
            self.assertNotIn("message", q)


if __name__ == "__main__":
    unittest.main()
