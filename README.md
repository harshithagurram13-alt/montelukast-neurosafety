# Montelukast NeuroSafety

## AI-Driven Detection and Evidence Prioritization of Neuropsychiatric Adverse Drug Reactions Using Biomedical Literature Mining

**Course:** CB4020 – AI in Pharmacovigilance  
**Drug:** Montelukast

## Project Overview

This project develops an NLP-based pipeline to identify, extract, classify and prioritize evidence of neuropsychiatric adverse drug reactions associated with montelukast from biomedical literature.

## Methodology

1. PubMed literature retrieval and screening.
2. Text preprocessing and ADR terminology identification.
3. spaCy-assisted drug–ADR relationship extraction.
4. Evidence context and direction classification.
5. Manual validation of extracted relationships.
6. Statistical evidence extraction.
7. Evidence prioritization and visualization.

## Project Structure

- `notebooks/Montelukast_NeuroSafety_Submission.ipynb` – Main analysis notebook.
- `data/raw/` – Retrieved literature and source datasets.
- `data/processed/` – Processed literature and extracted sentences.
- `results/` – Final extracted and ranked CSV datasets.
- `figures/` – Generated visualizations.
- `app/dashboard.py` – Interactive Streamlit dashboard.
- `app/assets/` – Dashboard image assets.
- `requirements.txt` – Python dependencies.

## Installation

Create and activate a Python environment, then install:

`pip install -r requirements.txt`

Download the spaCy language model:

`python -m spacy download en_core_web_sm`

## Running the Notebook

'jupyter notebook notebooks/Montelukast_NeuroSafety_Submission.ipynb'

## Running the Dashboard

`streamlit run app/dashboard.py`

## Main Outputs

- `results/final_extracted_relationships.csv`
- `results/final_montelukast_evidence_dataset.csv`
- `results/manual_validation_sample.csv`
- `results/ranked_montelukast_evidence.csv`

## Important Interpretation Note

The evidence-prioritization score is a project-defined heuristic and is not a clinically validated risk score. Literature associations and pharmacovigilance signals do not establish causality.
