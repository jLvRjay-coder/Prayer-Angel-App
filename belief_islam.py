"""Published Islam collection metadata; research packets are a separate layer."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESEARCH_PDF = ROOT / "belief_case_islam_001_research.pdf"
RESEARCH_URL = (
    "https://raw.githubusercontent.com/jLvRjay-coder/Prayer-Angel-App/"
    "main/belief_case_islam_001_research.pdf"
)

INTRO_CHAPTERS = (
    ("overview", "Start Here", ("Begin with the central question", "How to use this collection")),
    ("identity", "God and Jesus", ("God and the identity of Jesus",)),
    ("salvation", "Cross and grace", ("The cross resurrection and salvation",)),
    ("authority", "Scripture and authority", ("Scripture revelation and authority",)),
    ("history", "History and sources", ("Origins and the evidence we examine",)),
    ("verdict", "Biblical Verdict", ("Biblical Verdict",)),
    ("discuss", "Read and discuss", ("Read compare and discuss",)),
    ("next", "Your next step", ("Continue the investigation",)),
    ("sources", "Sources", ("Sources and reading",)),
)

CASE_CHAPTERS = (
    ("overview", "Overview", ("Investigation summary", "The claim under investigation", "How this investigation weighs evidence")),
    ("evidence", "Evidence", ("The historical timeline", "Exhibit one The public claim and the historical person", "Exhibit two The reported first calling", "Exhibit three A related account and the problem of transmission", "Exhibit four Character and recognition", "Exhibit five The message as its own proposed sign")),
    ("witnesses", "Witnesses", ("Assessing the witnesses and sources",)),
    ("explanations", "Explanations", ("The strongest Muslim argument", "Competing explanations", "Motives benefits and costs")),
    ("scripture", "Scripture", ("A biblical assessment",)),
    ("assessment", "Assessment", ("Findings and confidence", "Overall assessment")),
    ("verdict", "Biblical Verdict", ("Biblical Verdict",)),
    ("discuss", "Discuss", ("Read compare and discuss", "Accuracy notes and further research")),
    ("sources", "Sources", ("Sources and reading",)),
)

QURAN_CHAPTERS = (
    ("overview", "Overview", ("Investigation summary", "The claim under investigation", "How this investigation weighs evidence")),
    ("evidence", "Evidence", ("The historical timeline", "Exhibit one The Qur'an's own preservation claim", "Exhibit two Reported collection under Abu Bakr", "Exhibit three The Uthmanic standardization", "Exhibit four Early manuscripts and dating", "Exhibit five Readings and the Sana'a palimpsest")),
    ("witnesses", "Sources & Witnesses", ("Assessing the witnesses and sources",)),
    ("explanations", "Explanations", ("The strongest Muslim argument", "Competing explanations", "Motives benefits and costs")),
    ("scripture", "Scripture", ("A biblical assessment",)),
    ("assessment", "Assessment", ("Findings and confidence", "Overall assessment")),
    ("verdict", "Biblical Verdict", ("Biblical Verdict",)),
    ("discuss", "Discuss", ("Read compare and discuss", "Accuracy notes and further research")),
    ("sources", "Sources", ("Sources and reading",)),
)

EARLIER_SCRIPTURE_CHAPTERS = (
    ("overview", "Overview", ("Investigation summary", "The claim under investigation", "How this investigation weighs evidence")),
    ("evidence", "Evidence", ("The historical timeline", "Exhibit one The Torah and Gospel are affirmed", "Exhibit two Distortion, concealment, and written attribution", "Exhibit three The Injil and the four Gospels", "Exhibit four A Torah that could be read", "Exhibit five Pre-Islamic New Testament manuscripts", "Exhibit six Predictions, authority and Christ's identity")),
    ("witnesses", "Sources & Witnesses", ("Assessing the witnesses and sources",)),
    ("explanations", "Explanations", ("The strongest Muslim argument", "Competing explanations", "Motives benefits and costs")),
    ("scripture", "Scripture", ("A biblical assessment",)),
    ("assessment", "Assessment", ("Findings and confidence", "Overall assessment")),
    ("verdict", "Biblical Verdict", ("Biblical Verdict",)),
    ("discuss", "Discuss", ("Read compare and discuss", "Accuracy notes and further research")),
    ("sources", "Sources", ("Sources and reading",)),
)

JESUS_CHAPTERS = (
    ("overview", "Overview", ("Investigation summary", "The claim under investigation", "How this investigation weighs evidence")),
    ("evidence", "Evidence", ("The historical timeline", "Exhibit one Messiah, Mary and the miraculous birth", "Exhibit two Miracles by God's permission", "Exhibit three Qur'anic opposition to divine sonship", "Exhibit four What Qur'an 4:157–158 says—and does not say", "Exhibit five Taking, death, and raising in Qur'anic interpretation", "Exhibit six The first-century execution and the Roman setting", "Exhibit seven Resurrection testimony and its limits")),
    ("witnesses", "Sources & Witnesses", ("Assessing the witnesses and sources",)),
    ("explanations", "Explanations", ("The strongest Muslim argument", "Competing explanations", "Motives benefits and costs")),
    ("scripture", "Scripture", ("A biblical assessment",)),
    ("assessment", "Assessment", ("Findings and confidence", "Overall assessment")),
    ("verdict", "Biblical Verdict", ("Biblical Verdict",)),
    ("discuss", "Discuss", ("Read compare and discuss", "Accuracy notes and further research")),
    ("sources", "Sources", ("Sources and reading",)),
)

SALVATION_CHAPTERS = (
    ("overview", "Overview", ("Investigation summary", "The claim under investigation", "How this investigation weighs evidence")),
    ("evidence", "Evidence", ("The historical timeline", "Exhibit one Mercy is not missing from Islam", "Exhibit two Tawba repentance and repairing harms", "Exhibit three Faith and righteous deeds belong together", "Exhibit four The scales and the limits of a simple points model", "Exhibit five Even the Prophet depends on mercy in a Sunni hadith", "Exhibit six Adam personal responsibility and sin", "Exhibit seven Shirk forgiveness and the need for precision", "Exhibit eight Hope assurance and humility in both traditions", "Exhibit nine Christian grace and the work of Jesus")),
    ("witnesses", "Sources & Witnesses", ("Assessing the witnesses and sources",)),
    ("explanations", "Explanations", ("The strongest Muslim argument", "Competing explanations", "Motives benefits and costs")),
    ("scripture", "Scripture", ("A biblical assessment",)),
    ("assessment", "Assessment", ("Findings and confidence", "Overall assessment")),
    ("verdict", "Biblical Verdict", ("Biblical Verdict",)),
    ("discuss", "Discuss", ("Read compare and discuss", "Accuracy notes and further research")),
    ("sources", "Sources", ("Sources and reading",)),
)

ISLAM_CASE_FILES = {
    "00": {
        "title": "Islam & biblical Christianity",
        "label": "00 · Start Here",
        "topic": "Foundational comparison",
        "description": "God, Jesus, salvation, Scripture, and authority",
        "reading_time": "About 10 minutes in full",
        "markdown": ROOT / "belief_case_islam_00.md",
        "pdf": ROOT / "belief_case_islam_00.pdf",
        "chapters": INTRO_CHAPTERS,
        "sources": 18,
        "source_ids": ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "H1", "H2", "H3", "B1", "B2", "B3", "B4", "B5", "B6", "M1", "A1"),
        "download_name": "Islam_and_Biblical_Christianity_Start_Here.pdf",
        "download_label": "Download the introduction PDF",
        "perspective": "A comparison from an evangelical and Trinitarian Christian perspective. Muslim sources are identified separately from the Christian assessment.",
    },
    "001": {
        "title": "Muhammad and the Prophetic Claim",
        "topic": "Islam origins and authority",
        "description": "Historical investigation and biblical assessment",
        "reading_time": "About 35 minutes in full",
        "markdown": ROOT / "belief_case_islam_001.md",
        "pdf": ROOT / "belief_case_islam_001.pdf",
        "chapters": CASE_CHAPTERS,
        "sources": 39,
        "source_ids": ("P1", "Q1", "Q2", "Q4", "Q5", "Q6", "Q8", "Q10", "Q14", "Q17", "Q18", "Q19", "Q95", "H1", "H2", "H3", "H4", "H5", "H95", "A1", "A2", "A3", "A4", "A5", "A9", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12", "B95", "B96"),
        "download_name": "Islam_Case_File_001_Muhammad_and_the_Prophetic_Claim.pdf",
    },
    "002": {
        "title": "The Qur'an: Revelation, Collection, and Transmission",
        "topic": "Qur'anic revelation, compilation and early manuscripts",
        "description": "The reported collections, Uthmanic archetype, reading traditions and Christian assessment",
        "reading_time": "About 35–45 minutes in full",
        "markdown": ROOT / "belief_case_islam_002.md",
        "pdf": ROOT / "belief_case_islam_002.pdf",
        "chapters": QURAN_CHAPTERS,
        "sources": 21,
        "source_ids": ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7",
                       "H1", "H2", "H3", "M1", "M2", "M3", "M4", "M5",
                       "B1", "B2", "B3", "B4", "B5", "B6"),
        "download_name": "Islam_Case_File_002_Quran_Revelation_Collection_and_Transmission.pdf",
        "perspective": "Early manuscript evidence, transmitted Sunni reports and evangelical Christian theological conclusions are distinguished.",
    },
    "003": {
        "title": "The Qur'an and Earlier Scripture: Torah, Gospel, and the Claim of Corruption",
        "topic": "The Torah, Injil, tahrif and the New Testament",
        "description": "Islamic affirmation and criticism of earlier scripture, the manuscript record, and the Christian gospel",
        "reading_time": "About 40–50 minutes in full",
        "markdown": ROOT / "belief_case_islam_003.md",
        "pdf": ROOT / "belief_case_islam_003.pdf",
        "chapters": EARLIER_SCRIPTURE_CHAPTERS,
        "sources": 24,
        "source_ids": ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11", "Q12",
                       "H1", "M1", "M2", "M3", "M4", "M5",
                       "B1", "B2", "B3", "B4", "B5", "B6"),
        "download_name": "Islam_Case_File_003_Torah_Gospel_and_the_Claim_of_Corruption.pdf",
        "perspective": "The manuscript history and Islamic interpretations are distinguished from Beyond the Message's Trinitarian Christian verdict.",
    },
    "004": {
        "title": "Jesus in the Qur'an and the New Testament: Identity, Crucifixion, and Resurrection",
        "topic": "Christology, Roman crucifixion and resurrection testimony",
        "description": "Historical sources, Muslim interpretations and the Christian gospel of Jesus' death and resurrection",
        "reading_time": "About 45–60 minutes in full",
        "markdown": ROOT / "belief_case_islam_004.md",
        "pdf": ROOT / "belief_case_islam_004.pdf",
        "chapters": JESUS_CHAPTERS,
        "sources": 25,
        "source_ids": ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11", "Q12",
                       "I1", "M1", "M2", "M3", "M4", "M5", "M6",
                       "B1", "B2", "B3", "B4", "B5", "B6"),
        "download_name": "Islam_Case_File_004_Jesus_Identity_Crucifixion_and_Resurrection.pdf",
        "perspective": "A historically bounded comparison of Muslim and Christian sources with an explicitly labeled evangelical Trinitarian verdict.",
    },
    "005": {
        "title": "Sin, Mercy, Grace, and Salvation in Islam and Biblical Christianity",
        "topic": "Divine mercy, repentance, faith and deeds, judgment and reconciliation",
        "description": "Muslim mercy and tawba, moral accountability, and the biblical account of grace through Jesus Christ",
        "reading_time": "About 50–60 minutes in full",
        "markdown": ROOT / "belief_case_islam_005.md",
        "pdf": ROOT / "belief_case_islam_005.pdf",
        "chapters": SALVATION_CHAPTERS,
        "sources": 31,
        "source_ids": ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8",
                       "Q9", "Q10", "Q11", "Q12", "Q13", "Q14", "Q15", "Q16",
                       "H1", "H2", "I1", "M1", "M2", "M3",
                       "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9"),
        "download_name": "Islam_Case_File_005_Sin_Mercy_Grace_and_Salvation.pdf",
        "perspective": "A fair comparison of Islamic divine mercy and moral accountability with an explicitly Christian verdict centered on Christ's saving work.",
    },
}
