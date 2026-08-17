# Week 8 - Integration and Testing

This week contains all Week 7 code and adds automated tests. Students verify the analyzer and API using pytest.

## Goal

Test the pipeline from individual functions to API responses.

## New Files in Week 8

```text
tests/
├── test_analysis.py
└── test_api.py
```

## Step-by-Step Instructions

1. Open a terminal in this `week_02_data_pipeline` folder.
2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the command-line pipeline:

```bash
python src/run_pipeline.py sample_reports/sample_report.txt
```

6. Run tests:

```bash
pytest
```

7. Start the API:

```bash
uvicorn api_app:app --app-dir src --reload
```

8. Open this URL in your browser:

```text
http://127.0.0.1:8000/docs
```

9. Open `frontend/index.html` in your browser.
10. Paste the sample report text.
11. Click `Analyze Report`.

## Expected Output

You should see:

- Report classification: `normal`, `abnormal`, or `critical`
- Severity score
- Key findings
- Short summary

All tests should pass. The browser page should still show classification, summary, findings, and entities.

## What You Learned

- How unit tests verify small functions
- How integration tests verify API behavior
- How testing protects earlier weeks from breaking
