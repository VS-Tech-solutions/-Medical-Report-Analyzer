# Week 4 - NLP Core: Named Entity Recognition

This week contains all Week 3 code and adds rule-based Named Entity Recognition. Students extract diseases, symptoms, medicines, lab tests, and vital signs from the report.

## Goal

Find important medical entities in cleaned report text.

## New Files in Week 4

```text
src/medical_report_analyzer/ner.py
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

- Detected report sections
- Extracted medical entities
- Entity labels such as `disease`, `medicine`, `symptom`, and `lab_result`

## What You Learned

- What NER means
- How rule-based extraction works
- Why confidence scores are useful
