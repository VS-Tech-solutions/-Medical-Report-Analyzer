from pathlib import Path

from medical_report_analyzer.text_cleaner import clean_text
from medical_report_analyzer.preprocessing import preprocess_report
from medical_report_analyzer.ner import extract_entities


def load_report(path: str | Path) -> dict:
    report_path = Path(path)
    raw_text = report_path.read_text(encoding="utf-8")
    cleaned_text = clean_text(raw_text)

    preprocessed = preprocess_report(cleaned_text)
    entities = extract_entities(preprocessed["expanded_text"])

    return {
        "file_name": report_path.name,
        "raw_text": raw_text,
        "cleaned_text": cleaned_text,
        "preprocessed": preprocessed,
        "entities": entities,
        "character_count": len(cleaned_text),
        "line_count": len(cleaned_text.splitlines()),
    }
