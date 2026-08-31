# Medical Report Analyzer - Week-Wise Student Project

This repository contains a 10-week learning path for building a Medical Report Analyzer with Python, NLP, FastAPI, a simple frontend, testing, security helpers, and Docker.

Each week is self-contained. Week 2 includes Week 1 files, Week 3 includes Week 2 files, and this continues until the final project in Week 10.

## Weekly Folders

| Folder | Topic |
| --- | --- |
| `week_01_research_planning` | Research and planning |
| `week_02_data_pipeline` | Environment setup and data pipeline |
| `week_03_preprocessing` | Text preprocessing and section detection |
| `week_04_ner` | Rule-based named entity recognition |
| `week_05_classification_summarization` | Classification and summarization |
| `week_06_backend_api` | FastAPI backend |
| `week_07_frontend` | Browser frontend |
| `week_08_integration_testing` | Unit and API tests |
| `week_09_security_optimization` | Anonymization and audit logging |
| `week_10_deployment_documentation` | Docker and final documentation |

## Recommended Learning Method

Start with Week 1 and complete each README step by step. Do not jump directly to Week 10 unless you only want the final version.

## Run the Final Project

```bash
cd week_10_deployment_documentation
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
uvicorn api_app:app --app-dir src --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```

For the frontend, open:

```text
week_10_deployment_documentation/frontend/index.html
```

## Disclaimer

This is an educational project only. It is not approved for clinical use.
