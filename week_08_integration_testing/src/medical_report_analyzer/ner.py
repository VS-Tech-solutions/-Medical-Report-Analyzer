import re


ENTITY_PATTERNS = {
    "disease": [
        "pneumonia",
        "hypertension",
        "diabetes",
    ],
    "symptom": [
        "chest pain",
        "shortness of breath",
        "fever",
        "breathing difficulty",
    ],
    "medicine": [
        "metformin",
        "azithromycin",
        "paracetamol",
    ],
    "lab_test": [
        "blood glucose",
        "white blood cell count",
        "wbc count",
        "temperature",
        "oxygen saturation",
    ],
}


def _add_unique(entities: list[dict], text: str, label: str, confidence: float) -> None:
    key = (text.lower(), label)
    existing = {(item["text"].lower(), item["label"]) for item in entities}
    if key not in existing:
        entities.append({"text": text, "label": label, "confidence": confidence})


def extract_entities(text: str) -> list[dict]:
    entities: list[dict] = []
    lowered = text.lower()

    for label, terms in ENTITY_PATTERNS.items():
        for term in terms:
            if term in lowered:
                _add_unique(entities, term, label, 0.90)

    lab_value_pattern = re.compile(
        r"(?P<name>Blood Glucose|WBC Count|white blood cell Count|Temperature|Oxygen Saturation):\s*"
        r"(?P<value>\d+(?:\.\d+)?)\s*(?P<unit>mg/dL|cells/uL|cells/microliter|F|%)",
        re.IGNORECASE,
    )
    for match in lab_value_pattern.finditer(text):
        value_text = f"{match.group('name')}: {match.group('value')} {match.group('unit')}"
        _add_unique(entities, value_text, "lab_result", 0.95)

    return entities
