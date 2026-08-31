from datetime import datetime, timezone
from pathlib import Path
import re


PROJECT_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = PROJECT_ROOT / "logs"


def anonymize_text(text: str) -> str:
    anonymized = re.sub(r"Patient Name:\s*.+", "Patient Name: [REDACTED]", text)
    anonymized = re.sub(r"\b[A-Z][a-z]+\s+[A-Z][a-z]+\b", "[NAME]", anonymized)
    return anonymized


def write_audit_log(message: str) -> None:
    LOG_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now(timezone.utc).isoformat()
    with (LOG_DIR / "audit.log").open("a", encoding="utf-8") as log_file:
        log_file.write(f"{timestamp} {message}\n")
