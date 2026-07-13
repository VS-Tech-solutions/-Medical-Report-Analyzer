# Week 2 - Environment Setup and Data Pipeline

This week contains all Week 1 files and adds the first runnable Python code. Students create a virtual environment, install requirements, and run a simple data ingestion pipeline.

## Goal

Read a text medical report from `sample_reports/`, clean extra spaces, and display basic report information.

## New Files in Week 2

```text
src/
├── medical_report_analyzer/
│   ├── __init__.py
│   ├── data_pipeline.py
│   └── text_cleaner.py
└── run_pipeline.py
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

5. Run the pipeline:

```bash
python src/run_pipeline.py sample_reports/sample_report.txt
```

## Expected Output

You should see:

- The report file name
- Total character count
- Total line count
- A cleaned text preview

## What You Learned

- How to set up a Python project
- How to read a report file
- How to separate code into small modules
- How a data pipeline begins
