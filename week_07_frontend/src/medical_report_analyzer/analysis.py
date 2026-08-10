import re


def _read_number(text: str, label: str) -> float | None:
    pattern = re.compile(rf"{label}:\s*(\d+(?:\.\d+)?)", re.IGNORECASE)
    match = pattern.search(text)
    return float(match.group(1)) if match else None


def score_severity(expanded_text: str) -> tuple[int, list[str]]:
    score = 0
    findings: list[str] = []

    glucose = _read_number(expanded_text, "Blood Glucose")
    if glucose and glucose > 180:
        score += 2
        findings.append(f"High blood glucose detected: {glucose:g} mg/dL")

    wbc = _read_number(expanded_text, r"(?:WBC|white blood cell) Count")
    if wbc and wbc > 11000:
        score += 2
        findings.append(f"High WBC count detected: {wbc:g} cells/uL")

    temperature = _read_number(expanded_text, "Temperature")
    if temperature and temperature >= 100.4:
        score += 1
        findings.append(f"Fever detected: {temperature:g} F")

    oxygen = _read_number(expanded_text, "Oxygen Saturation")
    if oxygen and oxygen < 94:
        score += 3
        findings.append(f"Low oxygen saturation detected: {oxygen:g}%")

    if "chest pain" in expanded_text.lower():
        score += 2
        findings.append("Chest pain mentioned in history")

    return score, findings


def classify_report(score: int) -> str:
    if score >= 6:
        return "critical"
    if score >= 2:
        return "abnormal"
    return "normal"


def summarize(preprocessed: dict, key_findings: list[str]) -> str:
    diagnosis = preprocessed["sections"].get("diagnosis", "No diagnosis section found.")
    first_finding = key_findings[0] if key_findings else "No critical findings detected."
    return f"Diagnosis: {diagnosis} Key finding: {first_finding}"


def analyze_report(preprocessed: dict, entities: list[dict]) -> dict:
    score, findings = score_severity(preprocessed["expanded_text"])
    return {
        "classification": classify_report(score),
        "severity_score": score,
        "key_findings": findings,
        "summary": summarize(preprocessed, findings),
        "entity_count": len(entities),
    }
