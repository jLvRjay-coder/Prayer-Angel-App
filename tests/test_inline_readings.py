"""Inline reading contract for the Islam Belief Files.

Readers must receive the cited primary passages and the interpretation without
being required to open a second website or leave the app.
"""
from pathlib import Path
import unittest

from belief_files import case_href, manuscript_sections, reader_html
from belief_islam import ISLAM_CASE_FILES
from test_belief_files import Document, href


class InlineReadingTests(unittest.TestCase):
    def test_primary_text_passages_are_rendered_as_accessible_quotes(self):
        for case_id in ("00", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012"):
            sections = manuscript_sections(case_id, collection="islam")
            verdict = sections["Biblical Verdict"]
            self.assertIn("**The Scripture in context — read here (KJV).**", verdict)
            self.assertIn("**Understand the connection.**", verdict)
            self.assertGreaterEqual(verdict.count("\n> "), 3, case_id)
            self.assertNotIn("](https://www.biblegateway.com", verdict, case_id)
            if case_id in ("00", "001"):
                for verse in ("John 14:6 (KJV)", "Acts 4:12 (KJV)",
                              "I am the way, the truth, and the life",
                              "Neither is there salvation in any other"):
                    self.assertIn(verse, verdict, (case_id, verse))
            rendered_verdict = Document(
                reader_html(href, "verdict", case_id=case_id, collection="islam")
            )
            on_page_quotes = [attrs for tag, attrs in rendered_verdict.elements
                              if tag == "blockquote"]
            self.assertGreaterEqual(len(on_page_quotes), 2, case_id)
            self.assertTrue(all(attrs.get("class") == "bf-reading"
                                for attrs in on_page_quotes))
            self.assertIn("Understand the connection", rendered_verdict.text)
            discussion = sections["Read compare and discuss"]
            self.assertEqual(discussion.count("### Comparison "), 3, case_id)
            self.assertIn("**The biblical connection.**", discussion, case_id)
            self.assertEqual(discussion.count("**A question to consider.**"), 3, case_id)
            if case_id in ("003", "004", "005", "006"):
                self.assertIn("plain-language summaries", discussion.lower())
            elif case_id in ("007", "008", "009", "010", "011", "012"):
                self.assertIn("plain-language summary", discussion.lower())
            else:
                self.assertIn("Pickthall", discussion)
            self.assertIn("KJV", discussion)
            self.assertGreaterEqual(discussion.count("\n> "), 12, case_id)
            content = reader_html(href, "discuss", case_id=case_id, collection="islam")
            document = Document(content)
            passages = [(tag, attrs) for tag, attrs in document.elements if tag == "blockquote"]
            minimum_quote_groups = 3 if case_id in ("007", "008", "009", "010", "011", "012") else 7
            # New readers group contiguous complete verse selections in one accessible
            # blockquote per comparison; keep the separate >=12 verse-line contract.
            self.assertGreaterEqual(len(passages), minimum_quote_groups, case_id)
            self.assertTrue(all(attrs.get("class") == "bf-reading" for _, attrs in passages))
            self.assertTrue(all(attrs.get("aria-label") == "Primary text excerpt" for _, attrs in passages))
            self.assertIn("Read compare and discuss", document.text)
            self.assertIn("biblical connection", document.text.lower())
            self.assertNotIn("&gt;", document.text)
            self.assertNotIn("&lt;script", document.text)

    def test_islam_00_contains_three_self_contained_doctrinal_readings(self):
        text = Document(reader_html(href, "discuss", case_id="00", collection="islam")).text
        for anchor in (
            "Say: He is Allah, the One!",
            "the Word was with God, and the Word was God",
            "they slew him not nor crucified him",
            "Christ died for our sins",
            "Despair not of the mercy of Allah",
            "For by grace are ye saved through faith",
        ):
            self.assertIn(anchor, text)

    def test_islam_001_contains_authority_christology_and_evidence_readings(self):
        text = Document(reader_html(href, "discuss", case_id="001", collection="islam")).text
        for anchor in (
            "the Seal of the Prophets",
            "Who is an enemy to Gabriel",
            "an angel from heaven, preach any other gospel",
            "The Messiah, Jesus son of Mary",
            "they slew him not nor crucified him",
            "Christ died for our sins",
            "Why are not portents sent down",
            "try the spirits whether they are of God",
        ):
            self.assertIn(anchor, text)

    def test_islam_002_manuscripts_verdict_source_codes_and_routes(self):
        sections = manuscript_sections("002", collection="islam")
        self.assertIn("Exhibit four Early manuscripts and dating", sections)
        self.assertIn("Exhibit five Readings and the Sana'a palimpsest", sections)
        self.assertIn("early manuscript evidence", sections["Overall assessment"])
        self.assertEqual(sections["Read compare and discuss"].count("### Comparison "), 3)
        text = Document(reader_html(href, "discuss", case_id="002", collection="islam")).text
        for phrase in ("Birmingham", "Sana'a", "Pickthall", "Christ died for our sins",
                       "an angel from heaven", "The biblical connection"):
            self.assertIn(phrase.lower(), text.lower())
        sources = Document(reader_html(href, "sources", case_id="002", collection="islam")).text
        for phrase in ("Sahih al-Bukhari 4987", "University of Birmingham", "Marijn van Putten"):
            self.assertIn(phrase, sources)
        url = case_href(href, "verdict", case_id="002", collection="islam")
        for part in ("collection=islam", "case=002", "section=verdict"):
            self.assertIn(part, url)

    def test_islam_003_torah_gospel_tahrif_history_and_inline_christian_readings(self):
        sections = manuscript_sections("003", collection="islam")
        self.assertIn("Exhibit two Distortion, concealment, and written attribution", sections)
        self.assertIn("Exhibit five Pre-Islamic New Testament manuscripts", sections)
        self.assertEqual(sections["Read compare and discuss"].count("### Comparison "), 3)
        for phrase in ("tahrif", "Codex Sinaiticus", "Christ died for our sins",
                       "the Word was with God", "an angel from heaven",
                       "The biblical connection", "A question to consider"):
            self.assertIn(phrase.lower(), sections["Read compare and discuss"].lower())
        rendered = Document(reader_html(href, "discuss", case_id="003", collection="islam"))
        self.assertGreaterEqual(sum(tag == "blockquote" for tag, _ in rendered.elements), 8)
        self.assertIn("Christ died for our sins", rendered.text)
        sources = Document(reader_html(href, "sources", case_id="003", collection="islam")).text
        for phrase in ("Sahih al-Bukhari 6819", "Codex Sinaiticus", "Sandra Toenies Keating", "Ryan P. Schaffner"):
            self.assertIn(phrase, sources)
        link = case_href(href, "verdict", case_id="003", collection="islam")
        for component in ("collection=islam", "case=003", "section=verdict"):
            self.assertIn(component, link)

    def test_islam_004_jesus_crucifixion_resurrection_historical_limits(self):
        sections = manuscript_sections("004", collection="islam")
        self.assertIn("Exhibit six The first-century execution and the Roman setting", sections)
        self.assertIn("Exhibit seven Resurrection testimony and its limits", sections)
        self.assertIn("Roman execution", sections["Overall assessment"])
        discussion = sections["Read compare and discuss"]
        self.assertEqual(discussion.count("### Comparison "), 3)
        for phrase in ("Qur'an 4:157", "John 1:1", "Christ died for our sins",
                       "Jesus cried with a loud voice", "Cephas", "an angel from heaven",
                       "The biblical connection", "A question to consider"):
            self.assertIn(phrase.lower(), discussion.lower())
        rendered = Document(reader_html(href, "discuss", case_id="004", collection="islam"))
        self.assertGreaterEqual(sum(tag == "blockquote" for tag, _ in rendered.elements), 8)
        self.assertIn("Christ died for our sins", rendered.text)
        source_text = Document(reader_html(href, "sources", case_id="004", collection="islam")).text
        for phrase in ("Ibn Kathir", "The Muslim Jesus", "Tacitus", "James Ware", "Codex Sinaiticus"):
            self.assertIn(phrase, source_text)
        verdict_link = case_href(href, "verdict", case_id="004", collection="islam")
        for component in ("collection=islam", "case=004", "section=verdict"):
            self.assertIn(component, verdict_link)

    def test_islam_005_mercy_repentance_and_works_are_not_caricatured(self):
        sections = manuscript_sections("005", collection="islam")
        self.assertIn("Exhibit five Even the Prophet depends on mercy in a Sunni hadith", sections)
        self.assertIn("Exhibit seven Shirk forgiveness and the need for precision", sections)
        self.assertIn("The strongest Muslim argument", sections)
        verdict = sections["Biblical Verdict"]
        for phrase in ("Qur'an 39:53–54", "Bukhari 6463", "The Islamic teaching",
                       "Ephesians 2:8–10 (KJV)", "Titus 3:5 (KJV)",
                       "Christ died for us", "John 5:24 (KJV)",
                       "Understand the connection"):
            self.assertIn(phrase.lower(), verdict.lower(), phrase)
        self.assertGreaterEqual(verdict.count("\n> "), 8)
        discussion = sections["Read compare and discuss"]
        self.assertEqual(discussion.count("### Comparison "), 3)
        for phrase in ("plain-language summaries", "Sahih Muslim 2581",
                       "James 2:15–18", "Romans 3:23–26",
                       "The biblical connection", "A question to consider"):
            self.assertIn(phrase.lower(), discussion.lower(), phrase)
        rendered = Document(reader_html(href, "verdict", case_id="005", collection="islam"))
        self.assertGreaterEqual(sum(tag == "blockquote" for tag, _ in rendered.elements), 4)
        self.assertIn("For by grace are ye saved through faith", rendered.text)
        source_text = Document(reader_html(href, "sources", case_id="005", collection="islam")).text
        for phrase in ("Sahih al-Bukhari 6463", "Sahih Muslim 2581",
                       "Atif Khalil", "St Andrews", "Zohreh Nosrat Kharazmi"):
            self.assertIn(phrase, source_text)
        link = case_href(href, "verdict", case_id="005", collection="islam")
        for part in ("case=005", "collection=islam", "section=verdict"):
            self.assertIn(part, link)

    def test_all_new_islam_cases_keep_source_grounding_and_full_verdicts(self):
        expected = {
            "006": ("Hadith", "Sahih al-Bukhari 1"),
            "007": ("Sharia", "16:90"),
            "008": ("Women", "4:34"),
            "009": ("Jihad", "9:5"),
            "010": ("Apostasy", "Bukhari 3017"),
            "011": ("Last Day", "Sahih Muslim 2937"),
            "012": ("Prayer", "1 Timothy 2:5"),
        }
        for case_id, (theme, anchor) in expected.items():
            sections = manuscript_sections(case_id, collection="islam")
            self.assertIn(theme.lower(), ISLAM_CASE_FILES[case_id]["title"].lower())
            full = "\n".join(sections.values())
            self.assertIn(anchor.lower(), full.lower(), (case_id, anchor))
            self.assertIn("The strongest Muslim argument", sections)
            self.assertIn("Overall assessment", sections)
            self.assertIn("Sources and reading", sections)
            self.assertGreaterEqual(sections["Biblical Verdict"].count("\n> "), 3)
            self.assertEqual(sections["Read compare and discuss"].count("### Comparison "), 3)
            self.assertIn("**An invitation to examine Christ.**", sections["Biblical Verdict"])
            link = case_href(href, "verdict", case_id=case_id, collection="islam")
            self.assertIn("case="+case_id, link)
            self.assertIn("collection=islam", link)

    def test_closing_islam_conversation_guide_is_an_independent_resource(self):
        sections = manuscript_sections("conversation", collection="islam")
        for heading in ("The purpose of this guide", "A first conversation without an argument",
                        "Begin with the person", "Listen and clarify before answering",
                        "Share the gospel plainly", "Read a passage rather than trade slogans",
                        "Work through common questions", "Use the investigations when a question calls for evidence",
                        "Practice the conversation", "Invite a response and follow through",
                        "Sources and reading"):
            self.assertIn(heading, sections)
        passages = sections["Read a passage rather than trade slogans"]
        self.assertIn("John 1:1", passages)
        self.assertIn("Ephesians 2:8", passages)
        self.assertIn("Galatians 1:8", passages)
        self.assertGreaterEqual(passages.count("\n> "), 10)
        rendered = Document(reader_html(href, "gospel", case_id="conversation", collection="islam"))
        self.assertIn("In the beginning was the Word", rendered.text)
        self.assertIn("For by grace are ye saved through faith", rendered.text)
        sources = Document(reader_html(href, "sources", case_id="conversation", collection="islam"))
        self.assertIn("Sahih al-Bukhari 6463", sources.text)
        self.assertIn("1 Peter 3:15", sources.text)
        url = case_href(href, "sources", case_id="conversation", source="12", collection="islam")
        for part in ("case=conversation", "source=12", "collection=islam"):
            self.assertIn(part, url)

    def test_existing_reader_chapters_sources_and_pdf_assets_are_kept(self):
        for case_id, case in ISLAM_CASE_FILES.items():
            sections = manuscript_sections(case_id, collection="islam")
            mapped = [heading for _, _, names in case["chapters"] for heading in names]
            self.assertEqual(set(mapped), set(sections) - {"Collection notes"})
            if case_id != "conversation":
                self.assertIn("Biblical Verdict", sections)
            else:
                self.assertIn("Read a passage rather than trade slogans", sections)
            self.assertIn("Sources and reading", sections)
            self.assertTrue(case["pdf"].is_file())
            self.assertTrue(case["pdf"].read_bytes().startswith(b"%PDF-"))


if __name__ == "__main__":
    unittest.main()
