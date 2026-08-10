# Week 7 - Frontend Development

This week contains all Week 6 code and adds a browser frontend. Students can paste a report, click Analyze, and view results from the API.

## Goal

Connect a simple web page to the backend API.

## New Files in Week 7

```text
frontend/
├── index.html
├── styles.css
└── app.js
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

8. Open `frontend/index.html` in your browser.
9. Paste the sample report text.
10. Click `Analyze Report`.

## Expected Output

You should see:

- Report classification: `normal`, `abnormal`, or `critical`
- Severity score
- Key findings
- Short summary

In the browser page, you should see classification, summary, findings, and entities.

## What You Learned

- How a frontend calls a backend API
- How JSON results are displayed to users
- How to keep the interface simple for early prototypes
