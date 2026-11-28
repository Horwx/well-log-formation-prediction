
# WellLog AI – Geological Formation Prediction

## Project Overview

WellLog AI is a machine-learning application designed to
predict geological formations from well-log measurements.

The project uses a Random Forest classifier trained on
well-log data from well 15/9-14.

Users can upload a CSV file containing well-log measurements,
generate formation predictions, and download the results.

## Problem Statement

Identifying geological formations from well-log measurements
is an important task in subsurface evaluation.

This project explores how machine learning can support
formation identification using multiple well-log variables.

## Machine Learning Approach

- Problem type: Multiclass Classification
- Algorithm: Random Forest Classifier
- Imputation: Median imputation
- Imbalance handling: Class weighting
- Evaluation: Stratified random train-test split

## Input Features

The model uses 11 well-log measurements:

- GR – Gamma Ray
- RHOB – Bulk Density
- NPHI – Neutron Porosity
- RDEP – Deep Resistivity
- RMED – Medium Resistivity
- DTC – Compressional Sonic
- SP – Spontaneous Potential
- CALI – Caliper
- PEF – Photoelectric Factor
- ROP – Rate of Penetration
- MUDWEIGHT – Mud Weight

## Model Performance

Results on the stratified random test set:

| Metric | Result |
|---|---:|
| Accuracy | 98.13% |
| Balanced Accuracy | 94.77% |
| Macro F1-score | 95.01% |
| Baseline Accuracy | 55.36% |

These results represent evaluation within one well.
They should not be interpreted as performance on unseen wells.

## Application Features

- CSV upload
- Automated formation prediction
- Model probability estimates
- Results displayed in a table
- CSV download

## Project Structure

```text
well-log-formation-prediction/
│
├── app.py
├── predict.py
├── formation_prediction_model.joblib
├── requirements.txt
├── README.md
└── sample_well_logs.csv

Try WellLog AI here:

"Launch WellLog AI" (https://welllog-ai.streamlit.app/)

Upload your well-log CSV data and predict geological formations using our trained Random Forest machine-learning model.

Project Repository

Explore the source code, trained model, documentation, and implementation:

"View WellLog AI on GitHub" (https://github.com/Horwx/well-log-formation-prediction)
