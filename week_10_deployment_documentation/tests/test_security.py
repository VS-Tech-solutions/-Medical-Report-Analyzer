from src.medical_report_analyzer.security import anonymize_text


def test_anonymize_text_removes_patient_name() -> None:
    text = "Patient Name: John Doe\nDiagnosis:\nPossible pneumonia."

    anonymized = anonymize_text(text)

    assert "John Doe" not in anonymized
    assert "[REDACTED]" in anonymized
