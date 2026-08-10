import re


ABBREVIATIONS = {
    "BP": "blood pressure",
    "WBC": "white blood cell",
    "mg/dL": "milligrams per deciliter",
    "uL": "microliter",
}

SECTION_ALIASES = {
    "history": "history",
    "diagnosis": "diagnosis",
    "medications": "medications",
    "lab results": "lab_results",
    "recommendation": "recommendation",
}


def expand_abbreviations(text: str) -> str:
    expanded = text
    for short, long_form in ABBREVIATIONS.items():
        expanded = re.sub(rf"\b{re.escape(short)}\b", long_form, expanded)
    return expanded


def split_sentences(text: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def tokenize(text: str) -> list[str]:
    return re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)?|\d+(?:\.\d+)?|[%/]", text)


def detect_sections(text: str) -> dict[str, str]:
    sections: dict[str, list[str]] = {}
    current_section = "general"

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue

        heading = stripped.rstrip(":").lower()
        if heading in SECTION_ALIASES:
            current_section = SECTION_ALIASES[heading]
            sections.setdefault(current_section, [])
            continue

        sections.setdefault(current_section, []).append(stripped)

    return {name: "\n".join(lines) for name, lines in sections.items()}


def preprocess_report(text: str) -> dict:
    expanded_text = expand_abbreviations(text)
    return {
        "expanded_text": expanded_text,
        "sections": detect_sections(expanded_text),
        "sentences": split_sentences(expanded_text),
        "tokens": tokenize(expanded_text),
    }
