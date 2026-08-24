# Week 9 - Security and Optimization

This week contains all Week 8 code and adds basic security helpers. Students learn how to anonymize patient information and create audit logs.

## Goal

Handle medical text more responsibly before displaying or storing it.

## New Files in Week 9

```text
src/medical_report_analyzer/security.py
logs/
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

All tests should pass. API results should include `anonymized_text` instead of exposing patient names directly.

## What You Learned

- Why healthcare projects need privacy controls
- How simple de-identification works
- How audit logs help track access
