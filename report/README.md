# report

LaTeX report template and logos. 
Max 9 pages excluding references and appendices.

Can use this readme for easier drafting maybe. 

## Planned report structure

### 1. Introduction (~0.75 page)
- Aim: separate correlation from causation in diabetes-related variables.
- Clinical significance: why causal (not only predictive) questions matter for diabetes.
- Short overview of the two datasets and the pipeline (discovery, then effect estimation).
- Expected effects / hypothesis for the treatments (needed for "do the results support the hypothesis?").

### 2. Related Work (~0.75 page)
- Causal discovery methods (PC, GES, LiNGAM) and their assumptions.
- Adjustment sets and effect estimation (back-door, DoWhy).
- Prior work on the Pima dataset and diabetes risk factors.
- Where our work fits.

### 3. Methods (~2.5 pages)
- **Datasets:** Pima (inspection, invalid values, missing-data strategy, preprocessing, final number of observations) and synthetic (structural equations, known graph, true effects).
- **Discovery:** the two algorithms, why they suit the variable types, preprocessing their assumptions require.
- **Estimation:** graph choice, treatment contrasts, adjustment set identification, ATE estimation (DoWhy).
- Optional: workflow figure.

### 4. Results (~2.5 pages)
- **Synthetic:** discovered graphs vs. ground truth (adjacency and orientation errors explained); estimated ATE vs. true effect.
- **Pima:** the two graphs, how and why they differ, the chosen graph.
- **Three treatment-outcome questions:** contrasts, adjustment sets, ATEs (direction, size, uncertainty such as confidence intervals), ideally in one summary table.
- Commentary: statistical significance, interesting patterns.

### 5. Discussion (~1.25 pages)
- Relate findings to the aim and hypothesis; plausibility against known diabetes literature.
- Assumptions needed for a causal reading (e.g. no hidden confounding, correct graph).
- Limitations the dataset cannot resolve; future work.

### 6. Conclusion (~0.25 page)
- Key findings and implications.

### References and appendices (do not count towards page limit)
- References
- AI usage statement, extra figures, details cut for space.

