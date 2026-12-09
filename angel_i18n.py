"""Expandable localization for Angel Chat (not a separate AI model)."""
LANGUAGES = {"en": "English", "de": "Deutsch"}
DEFAULT_LANGUAGE = "en"

STRINGS = {
    "en": {
        "language": "Language / Sprache",
        "hero_title": "A quiet place in Scripture",
        "hero_subtitle": "Bring what is on your heart. The Word will meet you here.",
        "privacy_title": "A quiet promise",
        "privacy": "Conversation state is saved on our server to restore this session after a reload. Your messages are sent to OpenAI to generate replies. New conversation clears the saved conversation for this session. Keep your session link private and avoid sensitive personal details.",
        "continue": "Continue",
        "daily": "Read Daily Encouragement",
        "back_daily": "Return to this encouragement",
        "exploring": "Exploring",
        "anchor": "Scripture Anchor",
        "anchor_subtitle": "Verily, the Word is a lamp.",
        "placeholder": "What's on your heart? (e.g., I need peace today.)",
        "more": "More prompts",
        "more_intro": "The companion senses your intent. These are here if you want to steer it yourself.",
        "pin_mode": "Pin a mode (optional)",
        "auto": "Auto-sense",
        "scripture": "Scripture",
        "prayer": "Prayer",
        "leadership": "Leadership",
        "pinned": "Currently pinned",
        "auto_note": "Auto-sensing mode from what you share.",
        "quick": "Quick starts",
        "context": "Context of what I read",
        "week_plan": "7-Day plan from this passage",
        "leader_lens": "Leadership lens",
        "person": "The person in this chapter",
        "go_deeper": "Go deeper with the last response",
        "deeper_chapter": "Deeper into this chapter",
        "build_plan": "Build a weekly plan",
        "share": "Share",
        "share_card": "Create Share Card",
        "regenerate": "Regenerate",
        "share_friend": "Share with a Friend",
        "ready": "I'm ready. Start with the passage you read today, or tap one of the quick starts below.",
    },
    "de": {
        "language": "Sprache / Language",
        "hero_title": "Ein stiller Ort in der Heiligen Schrift",
        "hero_subtitle": "Bring mit, was dich bewegt. Hier kannst du Gottes Wort begegnen.",
        "privacy_title": "Ein stilles Versprechen",
        "privacy": "Dein Gespräch wird auf unserem Server gespeichert, damit du es nach dem Neuladen fortsetzen kannst. Deine Nachrichten werden zur Erstellung von Antworten an OpenAI übermittelt. „Neues Gespräch“ löscht den gespeicherten Verlauf dieser Sitzung. Halte deinen Sitzungslink privat und teile möglichst keine sensiblen persönlichen Daten.",
        "continue": "Weiter",
        "daily": "Tägliche Ermutigung lesen",
        "back_daily": "Zurück zur täglichen Ermutigung",
        "exploring": "Im Gespräch",
        "anchor": "Bibelstelle",
        "anchor_subtitle": "Dein Wort ist meines Fußes Leuchte.",
        "placeholder": "Was bewegt dich? (z. B. Ich brauche heute Frieden.)",
        "more": "Weitere Anregungen",
        "more_intro": "Der Begleiter erkennt dein Anliegen. Hier kannst du die Richtung selbst wählen.",
        "pin_mode": "Bereich auswählen (optional)",
        "auto": "Automatisch",
        "scripture": "Bibelstudium",
        "prayer": "Gebet",
        "leadership": "Führung",
        "pinned": "Ausgewählter Bereich",
        "auto_note": "Der Bereich wird anhand deiner Nachricht automatisch erkannt.",
        "quick": "Gesprächseinstiege",
        "context": "Hintergrund des Bibeltextes",
        "week_plan": "7-Tage-Bibelstudienplan",
        "leader_lens": "Führungsperspektive",
        "person": "Die Person in diesem Kapitel",
        "go_deeper": "Die letzte Antwort vertiefen",
        "deeper_chapter": "Dieses Kapitel vertiefen",
        "build_plan": "Wochenplan erstellen",
        "share": "Teilen",
        "share_card": "Karte zum Teilen erstellen",
        "regenerate": "Neu erstellen",
        "share_friend": "Mit einem Freund teilen",
        "ready": "Ich bin bereit. Beginne mit deinem heutigen Bibeltext oder wähle einen Gesprächseinstieg.",
    },
}

def normalize_language(value):
    return value if isinstance(value, str) and value in LANGUAGES else DEFAULT_LANGUAGE

def tr(language, key):
    language = normalize_language(language)
    return STRINGS[language].get(key, STRINGS[DEFAULT_LANGUAGE].get(key, key))

def language_instruction(language):
    language = normalize_language(language)
    if language == "en":
        return (
            "\nLANGUAGE: Respond in English. Keep Bible quotations in accurately attributed KJV English. "
            "Do not claim English KJV text is a German translation.\n"
        )
    if language == "de":
        return (
            "\nLANGUAGE: Respond naturally in German (Deutsch), including prayers, explanations, and follow-up questions. "
            "Keep the same pastoral warmth, context, and safety guidance. "
            "When quoting Scripture verbatim, preserve the exact English KJV wording and label it 'KJV (Englisch)'; "
            "explain its meaning in German. Never present a generated German paraphrase as an exact citation from "
            "a published German Bible translation. You may paraphrase Scripture in German only when plainly labeled "
            "as a sinngemäße Wiedergabe (paraphrase) and cite its book, chapter, and verse. "
            "Never invent verse text, translation names, or licensing rights.\n"
        )
    raise ValueError("Unsupported language")
