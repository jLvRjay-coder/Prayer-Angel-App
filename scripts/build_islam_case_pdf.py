"""Render Islam Cases 001–012 and their closing guide from canonical Markdown.

Review/build dependency: reportlab. The app reads checked-in PDFs.
The manuscripts remain canonical.
"""
from __future__ import annotations

from html import escape
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    KeepTogether, LongTable, Paragraph, SimpleDocTemplate, Spacer, TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
CASE_ID = "001"
CASE_TITLE = "Muhammad and the Prophetic Claim"
SOURCE = ROOT / "belief_case_islam_001.md"
OUTPUT = ROOT / "belief_case_islam_001.pdf"

FONT_ROOT = Path("/usr/share/fonts/truetype/dejavu")
for name, file in (
    ("BtM-Sans", "DejaVuSans.ttf"),
    ("BtM-Sans-Bold", "DejaVuSans-Bold.ttf"),
    ("BtM-Sans-Oblique", "DejaVuSans-Oblique.ttf"),
    ("BtM-Serif", "DejaVuSerif.ttf"),
    ("BtM-Serif-Bold", "DejaVuSerif-Bold.ttf"),
):
    pdfmetrics.registerFont(TTFont(name, str(FONT_ROOT / file)))
pdfmetrics.registerFontFamily(
    "BtM-Sans", normal="BtM-Sans", bold="BtM-Sans-Bold",
    italic="BtM-Sans-Oblique", boldItalic="BtM-Sans-Bold",
)
pdfmetrics.registerFontFamily(
    "BtM-Serif", normal="BtM-Serif", bold="BtM-Serif-Bold",
    italic="BtM-Serif", boldItalic="BtM-Serif-Bold",
)

INK = colors.HexColor("#17283b")
GOLD = colors.HexColor("#846239")
BORDER = colors.HexColor("#dedbd3")
PALE = colors.HexColor("#f6f2e9")
WHITE = colors.white

STYLES = {
    "title": ParagraphStyle(
        "CaseTitle", fontName="BtM-Serif-Bold", fontSize=25, leading=32,
        textColor=INK, spaceAfter=22, keepWithNext=True,
    ),
    "h2": ParagraphStyle(
        "CaseHeading", fontName="BtM-Serif-Bold", fontSize=16.5, leading=22,
        textColor=INK, spaceBefore=16, spaceAfter=11, keepWithNext=True,
    ),
    "h3": ParagraphStyle(
        "CaseSubheading", fontName="BtM-Sans-Bold", fontSize=11.5, leading=17,
        textColor=INK, spaceBefore=12, spaceAfter=8, keepWithNext=True,
    ),
    "body": ParagraphStyle(
        "CaseBody", fontName="BtM-Sans", fontSize=9.2, leading=15.2,
        textColor=INK, spaceAfter=9, allowWidows=0, allowOrphans=0,
    ),
    "small": ParagraphStyle(
        "CaseSmall", fontName="BtM-Sans", fontSize=7.7, leading=12,
        textColor=INK, spaceAfter=8,
    ),
    "passage": ParagraphStyle(
        "CasePassage", fontName="BtM-Serif", fontSize=9.5, leading=16,
        textColor=INK, leftIndent=14, rightIndent=10, backColor=PALE,
        borderColor=GOLD, borderWidth=0.6, borderPadding=8, spaceAfter=5,
    ),
    "table": ParagraphStyle(
        "CaseTable", fontName="BtM-Sans", fontSize=7.3, leading=11.5,
        textColor=INK, spaceAfter=0, wordWrap="CJK",
    ),
    "tablehead": ParagraphStyle(
        "CaseTableHeader", fontName="BtM-Sans-Bold", fontSize=7.3, leading=11,
        textColor=WHITE, spaceAfter=0, wordWrap="CJK",
    ),
}

LINK_PATTERN = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
SOURCE_CODES = re.compile(r"\[((?:[A-Z]+\d+)(?:\s*[;,]\s*[A-Z]+\d+)*)\]")
BOLD = re.compile(r"\*\*([^*]+)\*\*")
ITALIC = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")

def inline(text: str) -> str:
    text = escape(text)
    text = LINK_PATTERN.sub(
        lambda m: '<link href="' + m.group(2).replace("&amp;", "&") +
                  '" color="#846239"><u>' + m.group(1) + '</u></link>', text
    )
    text = BOLD.sub(r"<b>\1</b>", text)
    text = ITALIC.sub(r"<i>\1</i>", text)
    text = SOURCE_CODES.sub(r'<font color="#846239">[\1]</font>', text)
    return text

def build() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    if CASE_ID == "Guide":
        if source.count("## Read a passage rather than trade slogans") != 1 or source.count("### Guided Reading ") != 3:
            raise ValueError("The conversation guide must contain three self-contained guided readings")
    elif source.count("## Biblical Verdict") != 1:
        raise ValueError("The canonical case must contain exactly one Biblical Verdict")
    story = []
    lines = source.splitlines()
    i = 0
    sources = False

    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue

        if line.startswith("## "):
            sources = line == "## Sources and reading" or sources
            story.append(Paragraph(inline(line[3:]), STYLES["h2"]))
            i += 1
            continue
        if line.startswith("### "):
            story.append(Paragraph(inline(line[4:]), STYLES["h3"]))
            i += 1
            continue
        if line.startswith("# "):
            story.append(Paragraph(inline(line[2:]), STYLES["title"]))
            i += 1
            continue

        if line.startswith("> "):
            while i < len(lines) and lines[i].strip().startswith("> "):
                story.append(Paragraph(inline(lines[i].strip()[2:]), STYLES["passage"]))
                i += 1
            story.append(Spacer(1, 8))
            continue

        if line.startswith("|"):
            raw_rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [cell.strip() for cell in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", cell) for cell in row):
                    raw_rows.append(row)
                i += 1
            if raw_rows:
                columns = len(raw_rows[0])
                if any(len(row) != columns for row in raw_rows):
                    raise ValueError("Irregular Markdown table")
                width = 468 / columns
                cells = [
                    [Paragraph(inline(cell), STYLES["tablehead"] if row_index == 0 else STYLES["table"])
                     for cell in row]
                    for row_index, row in enumerate(raw_rows)
                ]
                table = LongTable(cells, colWidths=[width] * columns, repeatRows=1, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), INK),
                    ("BACKGROUND", (0, 1), (-1, -1), PALE),
                    ("GRID", (0, 0), (-1, -1), .4, BORDER),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 7),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ]))
                story.extend([table, Spacer(1, 10)])
            continue

        # List item gets its own paragraph; ordinary lines form one paragraph.
        is_list = bool(re.match(r"^(?:[-*] |\d+\. )", line))
        parts = [line]
        if not is_list:
            while i + 1 < len(lines):
                next_line = lines[i + 1].strip()
                if not next_line or next_line.startswith(("#", "|", "> ")) or re.match(r"^(?:[-*] |\d+\. )", next_line):
                    break
                i += 1
                parts.append(next_line)
        text = " ".join(parts)
        if is_list:
            text = "  " + text
        story.append(Paragraph(inline(text), STYLES["small"] if sources else STYLES["body"]))
        i += 1

    def page(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(BORDER)
        canvas.line(72, 745, 540, 745)
        canvas.setFont("BtM-Sans-Bold", 8)
        canvas.setFillColor(GOLD)
        canvas.drawString(72, 755, "BEYOND THE MESSAGE  /  THE BELIEF FILES")
        canvas.setFont("BtM-Sans", 7)
        canvas.setFillColor(INK)
        canvas.drawString(72, 40, "Islam " + CASE_ID + " · " + CASE_TITLE[:49])
        canvas.drawRightString(540, 40, str(doc.page))
        canvas.restoreState()

    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=letter, topMargin=65, bottomMargin=65,
        leftMargin=72, rightMargin=72,
        title="Islam " + CASE_ID + " | " + CASE_TITLE,
        author="Beyond the Message",
    )
    doc.build(story, onFirstPage=page, onLaterPages=page)
    print(f"Generated {OUTPUT.name}: {OUTPUT.stat().st_size} bytes")

if __name__ == "__main__":
    for number, title in (
        ("001", "Muhammad and the Prophetic Claim"),
        ("002", "The Qur'an: Revelation, Collection, and Transmission"),
        ("003", "The Qur'an and Earlier Scripture: Torah, Gospel, and the Claim of Corruption"),
        ("004", "Jesus in the Qur'an and the New Testament: Identity, Crucifixion, and Resurrection"),
        ("005", "Sin, Mercy, Grace, and Salvation in Islam and Biblical Christianity"),
        ("006", "Hadith, Sunnah, and Religious Authority: How Prophetic Reports Shape Islam"),
        ("007", "Sharia, Fiqh, and the Schools of Islamic Law"),
        ("008", "Women, Marriage, and Family in Islamic Scripture and Law"),
        ("009", "Jihad, War, Peace, and the Ethics of Religious Violence"),
        ("010", "Apostasy, Religious Freedom, and the Right of Conscience in Islam"),
        ("011", "The Last Day, Jesus' Return, and Judgment in Islamic and Christian Teaching"),
        ("012", "Prayer, Worship, Intercession, and Access to God in Islam and Christianity"),
        ("conversation", "A Christian Conversation Guide for Muslim Friends"),
    ):
        CASE_ID = "Guide" if number == "conversation" else number
        CASE_TITLE = title
        if number == "conversation":
            SOURCE = ROOT / "belief_conversation_islam.md"
            OUTPUT = ROOT / "belief_conversation_islam.pdf"
        else:
            SOURCE = ROOT / f"belief_case_islam_{number}.md"
            OUTPUT = ROOT / f"belief_case_islam_{number}.pdf"
        build()
