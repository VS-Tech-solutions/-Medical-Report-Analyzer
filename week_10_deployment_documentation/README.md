# Week 10 - Deployment and Documentation

This final week contains all Week 9 code and adds deployment files plus final documentation. Students can run the project locally or with Docker.

## Goal

Package the Medical Report Analyzer as a final project.

## New Files in Week 10

```text
Dockerfile
docker-compose.yml
docs/final_project_guide.md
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

7. Start the API locally:

```bash
uvicorn api_app:app --app-dir src --reload
```

8. Or run with Docker:

```bash
docker compose up --build
```

9. Open this URL in your browser:

```text
http://127.0.0.1:8000/docs
```

10. Open `frontend/index.html` in your browser.
11. Paste the sample report text.
12. Click `Analyze Report`.

## Expected Output

You should see:

- Report classification: `normal`, `abnormal`, or `critical`
- Severity score
- Key findings
- Short summary

The API, frontend, tests, anonymization, audit log, and Docker setup should all be ready.

## What You Learned

- How to package a Python API
- How to prepare final documentation
- How to present the full project
