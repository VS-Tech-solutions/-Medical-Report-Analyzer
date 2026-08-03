# Week 6 - Backend API Development

This week contains all Week 5 code and adds a FastAPI backend. Students can analyze reports through HTTP endpoints.

## Goal

Expose the analyzer as a REST API.

## New Files in Week 6

```text
src/api_app.py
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

6. Start the API:

```bash
uvicorn api_app:app --app-dir src --reload
```

7. Open this URL in your browser:

```text
http://127.0.0.1:8000/docs
```

8. Try the `POST /analyze-text` endpoint with the sample report text.

## Expected Output

You should see:

- Report classification: `normal`, `abnormal`, or `critical`
- Severity score
- Key findings
- Short summary

In the API docs, you should also see JSON output with entities and analysis.

## What You Learned

- How to build a backend API
- How request and response JSON works
- How to reuse existing Python logic in an API
