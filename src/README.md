# src

## `data_preparation/`

| File | What it does |
|---|---|
| `synthetic_data_generator.py` | Generates the synthetic dataset (seeded) and its causal graph, written to `data/` |
| `synthetic_data_analysis.ipynb` | Explores the synthetic dataset: distributions and relationships |
| `pima_data_exploration.ipynb` | Explores the raw Pima data, handles missing values, and writes `data/pima-cleaned.csv` and figures to `report/figures/` |

## `discovery/`

| File | What it does |
|---|---|
| `PC_peter_clark.ipynb` | Runs PC on both datasets, compares the synthetic result with the known graph, and adds background knowledge for Pima |
| `assumption_checks.ipynb` | Checks the method assumptions on the data and chooses the second discovery method (FCI) |
| `FCI_fast_causal_inference.ipynb` | Runs FCI on both datasets, compares the synthetic result with the known graph, and adds background knowledge for Pima |

## `estimation/`

| File | What it does |
|---|---|
| `effect_estimation.ipynb` | Estimates average treatment effects with DoWhy: BMI on glucose (synthetic, checked against the true effect) and glucose, age and BMI on diabetes (Pima) |

Run scripts from the project root and notebooks with the `causal-project` kernel (see the main README for setup).
