# Project 03 · DOE and process improvement

A simulated 2³ factorial etch study demonstrates factor coding, main effects, interactions, ANOVA/regression, response trade-offs, constraints, and FMEA. The response data are constructed for teaching and must not be interpreted as physical etch performance.

## Run

From the repository root:

```bash
python project_03_doe_process_improvement/scripts/analyze_doe.py
```

Reads `data/etch_doe.csv`; prints model summaries and writes main-effects and interaction plots into `figures/`. Open [`notebooks/doe_analysis.ipynb`](notebooks/doe_analysis.ipynb) for an interactive run. The report gives the constrained example recommendation and caveats.

## Design

A full factorial crosses three coded factors at low/high settings with three replicates per combination (24 runs). Factors are RF power, chamber pressure, and gas flow. Responses are etch rate, selectivity, and across-wafer nonuniformity. The dataset dictionary contains units, factor ranges, synthetic-generation note, and the response constraints used solely for this case study.

The model includes main effects and all two-factor interactions. With only two levels, curvature is not estimable; the experiment cannot establish a continuous optimum or robustness beyond the tested region. A confirmation experiment and center points would be appropriate next steps in a real, approved study.

## Report and software

- [Dataset](data/etch_doe.csv) and [dictionary](data/data_dictionary.md)
- [Analysis script](scripts/analyze_doe.py)
- [DOE report, constraints, recommendation, and FMEA](reports/doe_report.md)

JMP equivalent: define a custom full factorial, randomize run order, fit a Standard Least Squares model with factor/interaction terms, inspect residuals and ANOVA, then use prediction/contour profilers subject to constraints. Python analysis is included for reproducibility; no JMP software is required or claimed.