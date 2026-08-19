# march-machine-learning-mania-2026

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>

Forecast the outcomes of the 2026 NCAA Division I Men's and Women's basketball
tournaments for the [Kaggle March Machine Learning Mania 2026](https://www.kaggle.com/competitions/march-machine-learning-mania-2026)
competition. Submissions are scored with the Brier score between predicted
win probabilities and actual game outcomes.

## Project Organization

```
├── Makefile              <- Convenience commands, e.g. `make data` or `make train`
├── README.md             <- The top-level README for developers using this project.
├── TODO.md                <- Problem framing and evaluation notes.
├── data_instructions.md  <- Data dictionary for the Kaggle competition files.
├── data
│   ├── external          <- Data from third party sources.
│   ├── interim            <- Intermediate data that has been transformed.
│   ├── processed          <- The final, canonical data sets for modeling.
│   └── raw                <- The original, immutable data dump (from Kaggle).
│
├── docs                  <- Scripts for loading competition data into PostgreSQL.
│   ├── dataset.py
│   ├── get_data.py
│   └── send_data.py
│
├── models                <- Trained and serialized models, model predictions, or model summaries.
│
├── notebooks             <- Jupyter notebooks, e.g. `data_explore.ipynb`.
│
├── pyproject.toml        <- Project configuration file with package metadata.
│
├── references            <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports               <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures            <- Generated graphics and figures to be used in reporting.
│
└── requirements.txt      <- The requirements file for reproducing the analysis environment.
```

--------

