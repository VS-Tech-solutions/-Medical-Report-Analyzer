from src.medical_report_analyzer.analysis import classify_report, score_severity


def test_classify_report_critical() -> None:
    assert classify_report(6) == "critical"


def test_score_severity_detects_abnormal_values() -> None:
    text = "Blood Glucose: 245 mg/dL\nOxygen Saturation: 92%\n"
    score, findings = score_severity(text)

    assert score == 5
    assert len(findings) == 2

