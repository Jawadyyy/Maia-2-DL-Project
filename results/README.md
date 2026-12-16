# Results

Every number in the reports comes from the files in this folder. Nothing is entered by hand.

## `maia2-results-full/`: Assignment 2

| File | Contents |
|---|---|
| `environment.json`, `pip-freeze.txt` | software and GPU used |
| `data_summary.json` | test and train counts, skill-group sizes, leakage check |
| `training_overrides.json` | settings changed from the official config |
| `train.log`, `training_curve.csv` | log and loss values of the official trainer |
| `table1_reproduction.csv` | paper vs reproduced Table 1 |
| `own_training_by_epoch.csv` | own-trained model accuracy per epoch |
| `final_comparison.csv`, `summary.json` | all models with the difference to the paper |
| `predictions_*.csv` | every prediction on the test set |
| `figures/*.png` | all plots |

## `smoke_test/`: Assignment 2 pipeline check

Outputs of `SMOKE_TEST = True` (1,998 test positions, 300 training games, 1 epoch, 25 Oct 2026). **They are not the reported results**;
they only show that every step runs. Executed notebook: `notebooks/maia2_reproduction_smoke_run.ipynb`.

## `maia2-enhanced/`: lab project

First full run of `notebooks/maia2_enhanced_project.ipynb` (13 Dec 2026, configuration fingerprint `d7e77c4449`):
metrics (`evaluation_metrics.json`, `final_comparison.csv`, `accuracy_by_rating_band.csv`), every test prediction (`predictions.csv`),
statistical tests, training history, pilot runs, data report, environment and figures.

- `run2/`: second full run of `notebooks/maia2_enhanced_project_v2.ipynb` (December 2026). `extra_experiments.json` holds Experiments 7 to 9
  (temperature scaling, recipe on the Assignment 2 data, fine-tuning for players below 1200).
- `addendum/`: `addendum_metrics.py` computes precision, recall and F1 from `predictions.csv` (results in `prf1.csv`, `prf1_bootstrap.json`);
  `addendum.tex` builds `docs/report/Maia2_Enhanced_Project_Addendum.pdf`.
