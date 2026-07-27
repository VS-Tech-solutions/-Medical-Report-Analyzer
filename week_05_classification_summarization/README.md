# Week 5 - Classification and Summarization

This week contains all Week 4 code and adds report classification, severity scoring, key finding extraction, and summarization.

## Goal

Convert extracted information into useful report insights.

## New Files in Week 5

```text
src/medical_report_analyzer/analysis.py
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

5. Run the preprocessing pipeline:

```bash
python src/run_pipeline.py sample_reports/sample_report.txt
```

## Expected Output

You should see:

- Report classification: `normal`, `abnormal`, or `critical`
- Severity score
- Key findings
- Short summary

## What You Learned

- How classification rules can be designed
- How lab values affect severity
- How extractive summaries are created
