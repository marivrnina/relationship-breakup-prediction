# Relationship Breakup Prediction 🎀

Estimates the chance that an unmarried couple will report a breakup at the next yearly follow-up, using real survey data. Includes a notebook with the full analysis and a small web app.

> **For learning only.** Please don't make relationship decisions with this.

This is a fork of [Mariia Voronina's project](https://github.com/marivrnina/relationship-breakup-prediction). See [what this fork adds](#what-this-fork-adds).

## Main findings

- Couples who rated their relationship **"excellent"** broke up far less often (13%) than those who rated it **"fair"** (51%).
- Half of the couples together for **a year or less** had broken up by the follow-up, compared with 12% of couples together for more than 8 years.
- **Three questions are enough:** relationship quality, years together and living together. Age difference, meeting online and meeting through friends did not improve the score.

![Breakup rate by relationship duration](images/breakup_by_duration.png)

## Results

Average over 50 test splits (5-fold cross-validation, repeated 10 times):

| Model | ROC AUC | Average precision | Brier score (lower is better) |
|---|---:|---:|---:|
| Always predict the average risk | 0.500 | 0.251 | 0.188 |
| Logistic regression, 6 questions | 0.771 ± 0.044 | 0.546 | 0.154 |
| **Logistic regression, 3 questions (used in the app)** | **0.782 ± 0.042** | **0.560** | **0.153** |
| Random forest | 0.782 ± 0.034 | 0.549 | 0.152 |
| Gradient boosting | 0.776 ± 0.031 | 0.525 | 0.155 |

The models score about the same, so the app uses the simplest one, which is also the easiest to explain.

On the notebook's single test split, the 6-question model has a ROC AUC of 0.740. With a 50% cut-off it finds only 16 of 54 breakups, so the app shows a **risk percentage** instead of a yes/no answer.

![Predicted and observed breakup rates by risk group](images/predicted_vs_observed.png)

## Run it

You need Python 3.11 or newer.

```bash
git clone https://github.com/rahulns86/relationship-breakup-prediction.git
cd relationship-breakup-prediction
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS or Linux
```

Install the packages and start the app:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The trained model is included, so the app works without the survey data.

To repeat the analysis, open `Relationship_Prediction.ipynb` and run all cells. The notebook looks for the data in `data/`, then in your Downloads folder, and otherwise tries to download it. If the download fails, get the Stata file from [Stanford](https://data.stanford.edu/hcmst) and put the `.dta` file in `data/`.

## Files

| File | Purpose |
|---|---|
| `Relationship_Prediction.ipynb` | Data preparation, model comparison and charts |
| `app.py` | Streamlit web app |
| `model.joblib` | Trained model used by the app |
| `requirements.txt` | Python packages |
| `images/` | Charts shown in this README |

## How it works

1. Keep unmarried couples whose follow-up result is known: **868 couples, 25.1% broke up**.
2. Treat negative survey codes as missing and fill gaps with the median.
3. Compare the models with repeated cross-validation.
4. Train the chosen model on all 868 couples and save it for the app.

## Limitations

- The data is from US couples surveyed in **2009–2010** and may not fit couples today.
- More than half of the unmarried respondents (1,196 of 2,071) have no recorded follow-up result. If they differ from the others, the results are biased.
- Survey weights are not used, so 25.1% is not the breakup rate of the whole population.
- The results show patterns, not causes. Moving in together will not necessarily prevent a breakup.
- The model has not been tested on a second dataset.

## What this fork adds

The original project by Mariia Voronina includes the idea, the dataset choice, the logistic regression model and the pink charts. This fork adds:

- repeated cross-validation and a comparison of models
- a check of the relationship quality scale
- a data loader that uses a local copy of the file before trying the download
- a saved model and a Streamlit web app
- `requirements.txt` and setup instructions

## Data source

Rosenfeld, Michael J., Reuben J. Thomas and Maja Falcon (2018). *How Couples Meet and Stay Together*. Stanford Libraries. https://data.stanford.edu/hcmst

The survey data is not included in this repository. Please follow Stanford's terms of use.

## Credits

- Original project: Mariia Voronina, [GitHub](https://github.com/marivrnina) · [@_girlyml_](https://www.instagram.com/_girlyml_/)
- This fork: Rahul N Sagar, [GitHub](https://github.com/rahulns86) · [LinkedIn](https://www.linkedin.com/in/rahul-n-sagar-340032b)
