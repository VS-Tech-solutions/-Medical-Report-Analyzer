from fastapi.testclient import TestClient

from src.api_app import app


def test_health_endpoint() -> None:
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analyze_text_endpoint() -> None:
    client = TestClient(app)
    response = client.post(
        "/analyze-text",
        json={"text": "Diagnosis:\nPossible pneumonia.\nLab Results:\nOxygen Saturation: 92%"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["analysis"]["classification"] in {"abnormal", "critical"}
    assert body["entities"]
