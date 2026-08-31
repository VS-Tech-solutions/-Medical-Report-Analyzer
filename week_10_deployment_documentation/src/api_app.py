from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from medical_report_analyzer.data_pipeline import load_report
from medical_report_analyzer.security import write_audit_log


app = FastAPI(title="Medical Report Analyzer", version="0.6.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TextReportRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/analyze-text")
def analyze_text(request: TextReportRequest) -> dict:
    write_audit_log("analyze-text request received")
    with NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as temp_file:
        temp_file.write(request.text)
        temp_path = temp_file.name

    try:
        result = load_report(temp_path)
        write_audit_log("analyze-text request completed")
        return result
    finally:
        Path(temp_path).unlink(missing_ok=True)
