# Week 3 - NLP Core: Text Extraction and Preprocessing

This week contains all Week 2 code and adds NLP preprocessing. Students learn how to split reports into sections, sentences, and tokens.

## Goal

Prepare report text for NLP analysis.

## New Files in Week 3

```text
src/medical_report_analyzer/preprocessing.py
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

- Detected sections such as `history`, `diagnosis`, `medications`, and `lab_results`
- Sentence count
- Token count
- Expanded abbreviations where possible

## What You Learned

- How to prepare text before entity extraction
- Why sections are useful in medical reports
- How simple rules can solve early NLP tasks
