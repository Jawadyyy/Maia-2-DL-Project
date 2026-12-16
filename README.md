# Maia-2 (NeurIPS 2024): reproduction, journal paper and improved training

CS-444 Deep Learning, Fall 2026, Air University. Group 8: Jawad Mansoor, Sardar Muhammad Ali Khan, Muhammad Waqas Siddique.

This repository holds all three parts of our work on *Maia-2: A Unified Model for Human-AI Alignment in Chess* (Tang et al., NeurIPS 2024),
a model that predicts the move a human chess player of a given rating will play.

| Part | What | Main files |
|---|---|---|
| Assignment 2 | Reproduction of Table 1 of the paper and training from scratch with the official code | `notebooks/maia2_reproduction.ipynb`, `results/maia2-results-full/`, `docs/report/Maia2_Reproduction_Report.pdf` |
| Assignment 3 | Short paper on the reproduction, submitted to IEEE Transactions on Games | `manuscript/` |
| Lab project | Limitations of Maia-2 and an improved training recipe, compared with the original model | `notebooks/maia2_enhanced_project*.ipynb`, `results/maia2-enhanced/`, `docs/report/Maia2_Enhanced_Lab_Project_Report.pdf` |

| | |
|---|---|
| Paper | https://openreview.net/forum?id=XWlkhRn14K · https://arxiv.org/abs/2409.20553 · local copy in [`paper/`](paper/) |
| Official code | https://github.com/CSSLab/maia2 (MIT), commit `67bee6ce7e2f264344fe6d2026a2e18c76a82efa` |
| Data | Lichess rated Rapid games (https://database.lichess.org/, CC0) and the official Maia test set (106,740 positions) |

## Repository structure

```
paper/                       the original research paper (PDF)
notebooks/
  maia2_reproduction.ipynb             Assignment 2, full run (executed)
  maia2_reproduction_smoke_run.ipynb   Assignment 2, pipeline check (executed)
  maia2_enhanced_project.ipynb         lab project, first full run (executed)
  maia2_enhanced_project_v2.ipynb      lab project, second full run with the extra experiments of Section 16 (executed)
results/
  maia2-results-full/        Assignment 2 outputs (tables, predictions, training log, figures)
  smoke_test/                Assignment 2 pipeline-check outputs (not reported results)
  maia2-enhanced/            lab project outputs of the first run (metrics, predictions, statistics, figures)
    run2/                    metrics of the second run, including extra_experiments.json (Experiments 7-9)
    addendum/                source of the project addendum: LaTeX and the precision/recall/F1 script
docs/
  report/                    Assignment 2 report, lab project report (.docx + .pdf) and the project addendum
  screenshots/               Assignment 2 execution screenshots
manuscript/                  Assignment 3: paper source, figures, submitted files, submission evidence
models/                      trained weights (*.pt, local only, not in git: too large for GitHub)
references.bib               citations for the paper, code and data
```

The trained models (`best_model.pt`, `final_model.pt`, `scratch_model.pt`) are also in the Google Drive folder `Maia2_Enhanced/results/maia2-enhanced/`.

## How to run (Google Colab, T4 GPU)

- **Assignment 2:** open `notebooks/maia2_reproduction.ipynb`, leave `SMOKE_TEST = True` for a 10-minute check, then set it to `False` for the full run.
- **Lab project:** open `notebooks/maia2_enhanced_project_v2.ipynb` and select **Runtime → Run all** (about 2 hours). Every finished stage is saved
  to Google Drive (`MyDrive/Maia2_Enhanced/`), so an interrupted run continues where it stopped.

No accounts or tokens are needed.

## Note on the paper PDF

`paper/` holds a copy for the team's convenience. arXiv distributes the paper under its non-exclusive licence, which does not explicitly
allow redistribution, so keep this repository private, or remove the PDF and link to arXiv if you make it public.
