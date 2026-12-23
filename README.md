# Relationship Breakup Prediction 🎀

A machine learning project exploring whether relationship characteristics can help predict the probability of a breakup.

## Dataset

This project uses the [How Couples Meet and Stay Together (HCMST)](https://data.stanford.edu/hcmst) dataset from Stanford University.

The analysis focuses on 868 unmarried couples with recorded relationship outcomes.

## Methodology

- Data cleaning and preprocessing
- Feature selection
- Missing value imputation and feature scaling
- Stratified train-test split
- Logistic Regression
- Probability estimation
- Permutation feature importance
- Model evaluation

## Input Features

- Relationship quality
- Relationship duration
- Age difference
- Living arrangements
- Whether the couple met online
- Whether the couple met through friends

## Model Performance

| Metric | Score |
|---|---:|
| ROC AUC | 0.740 |
| Average Precision | 0.504 |
| Baseline Average Precision | 0.249 |

## Visualizations

The project includes 11 pink visualizations, including:

- Relationship outcome distribution
- Breakup probability by relationship duration
- ROC curve
- Precision–recall curve
- Confusion matrix
- Feature importance
- Predicted vs. observed breakup rates
- Interactive 3D probability surfaces
- 3D scatter plot
- Individual outcome prediction

## Technologies

Python · Pandas · NumPy · Scikit-learn · Matplotlib · Plotly

## Installation

```bash
pip install pandas numpy scikit-learn matplotlib plotly
```

Open the Jupyter notebook and run all cells.

## Limitations

The model estimates breakup probability by the next annual survey follow-up. It does not predict an exact breakup date or determine the future of an individual relationship.

This project is intended for educational purposes.

## Data Source

Rosenfeld, M. J., Thomas, R. J., and Falcon, M. (2018). *How Couples Meet and Stay Together*. Stanford University Libraries.

---

Created by Mariia Voronina | [@_girlyml_](https://www.instagram.com/_girlyml_/)
