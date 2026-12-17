# Leukemia Drug Reactions: Initial Report and EDA

Capstone Assignment 20.1

**Notebook:** [notebooks/02_eda_and_baseline_model_concise.ipynb](notebooks/02_eda_and_baseline_model_concise.ipynb)

## Research question
- When a leukemia patient on several drugs has a bad reaction, can a model tell which drug, or pair of drugs, is the most likely cause?
- Why it matters: care teams can spend days guessing. Stopping the wrong drug removes a needed treatment; waiting lets the reaction get worse.
- Original proposal: [docs/assignment_16_proposal.md](docs/assignment_16_proposal.md)

## Data
- Source: FDA FAERS adverse event reports via the openFDA API
- Selection: reports where at least one drug had a leukemia indication
- Size: 99,003 raw reports (2004 to 2017), 86,809 after cleaning
- Changes since Assignment 16:
  - Report count is 99,003 through 2017, not the ~300,000 first stated
  - Baseline model built for one reaction (liver injury, 6.3% of reports); the decision tree and other models are planned for Module 24

## Methods
- **Cleaning**
  - Kept the latest version of each report and removed the same case sent by two sources (about 12% of rows)
  - Converted ages to years; ages below 0 or above 110 set to missing
  - Mapped brand names to generic drug names (e.g. GLEEVEC = IMATINIB) and removed salts
  - Labelled each drug as suspect or concomitant
  - Age missing in 41%: median imputed in the model plus a missing flag
- **Outliers:** IQR rule on age, drugs per report, reactions per report. Long drug lists are real, so they were kept and capped at 23 drugs for modelling
- **Feature engineering:** 7 reaction groups, age bands, drug counts, leukemia type, suspect/concomitant flags for the 40 most common drugs
- **Model:** logistic regression, 80/20 stratified split, target = report mentions liver injury

## Findings
- **More drugs, more liver injury:** 3.5% with 1 drug, 17.3% with 21 or more
- **Younger patients:** 11.7% for ages 0 to 17, 3.7% for 75 and over
- **Sex:** no difference
- **Highest-rate suspect drugs:** mercaptopurine 19.6%, pegaspargase 18.9%, methotrexate about 14% (overall rate 6.3%). These are known liver-toxic drugs
- **Lowest:** ibrutinib 2.4%, dasatinib 2.8%, imatinib 4.0%
- **Drugs travel in packs:** methotrexate and vincristine correlate at 0.62, so a drug can look toxic only because it is given with a toxic partner

![Liver injury rate by suspect drug](figures/08_liver_rate_by_drug.png)
![Liver injury rate by patient group](figures/09_liver_rate_by_patient.png)
![Drug correlation](figures/07_drug_correlation.png)

## Baseline model results
| Metric (test set, 17,362 reports) | No-skill baseline | Logistic regression |
|---|---|---|
| PR-AUC (main metric) | 0.063 | 0.163 |
| Recall | 0 | 0.61 |
| Precision | n/a | 0.11 |
| ROC-AUC | 0.50 | 0.71 |

- **Metric choice:** only 6% of reports are positive, so always predicting "no" is 94% accurate. PR-AUC ignores the large negative group; recall measures missed liver injuries; precision measures false alarms
- **Interpretation:**
  - PR-AUC is about 2.6 times the no-skill score
  - Cross-validated PR-AUC is 0.156 ± 0.005, close to the test score
  - 667 of 1,099 liver injury reports caught, with 5,237 false alarms
  - Top 10% of scores contain 19.5% true liver injury, about 3 times the base rate
- **Model coefficients:** suspect pegaspargase (odds ratio 1.5), mercaptopurine (1.4) and nilotinib (1.6) raise the odds of liver injury
- **Conclusion:** there is a real signal, but this is a baseline, not a clinical tool

![Model performance](figures/10_model_performance.png)

## Limits
- Voluntary reporting, so rates are not true risk
- Association, not cause; the suspect label is the reporter's opinion
- No dose, timing or lab values
- Age missing in 41%; data covers 2004 to 2017 only

## Next steps (Module 24)
- Add decision tree, random forest and gradient boosting
- Add drug-pair features and tune the cut-off
- Model by leukemia type and age group
- Repeat for the other reaction groups

## Repository layout
- `notebooks/` analysis notebook
- `src/` download and data-flattening scripts
- `data/processed/` cleaned input table for the notebook
- `figures/` charts used above
- `docs/` assignment prompts, proposal, initial thoughts
- `requirements.txt` packages

Raw data (about 580 MB) is not included. To rebuild: `python src/download_faers.py`, then `python src/build_dataset.py`, then run the notebook.
