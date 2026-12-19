# Project 02 · SPC and quality analysis

A reproducible, synthetic wafer-etch thickness example demonstrates descriptive statistics, subgroup X̄-R charts, a defect Pareto summary, and evidence-led investigation. All data are synthetic; no production dataset or JMP output is represented.

## Run

From the repository root after installing `requirements.txt`:

```bash
python project_02_spc_quality_analysis/scripts/analyze_spc.py
```

The script reads `data/wafer_etch_spc.csv`, validates the required fields, prints summary/control-limit/signal output, and writes `xbar_r_chart.png` and `defect_pareto.png` to `figures/`. To reproduce interactively, open [`notebooks/spc_analysis.ipynb`](notebooks/spc_analysis.ipynb).

## Dataset and method

- Dataset: [wafer_etch_spc.csv](data/wafer_etch_spc.csv), 60 records in 12 chronological subgroups of five.
- Dictionary and generation caveats: [data_dictionary.md](data/data_dictionary.md).
- Measurement: illustrative post-etch film thickness in nm; defect label is an assigned simulated category.
- Method: descriptive summaries, classical subgroup X̄-R limits using standard constants for n=5, and frequency-based Pareto ranking. Control limits are estimated from the complete sequence for demonstration. A production analysis would establish a rational baseline, investigate special causes, and recalculate limits only under documented rules.

JMP-oriented equivalent: import the CSV, use Distribution for summaries, Control Chart Builder with subgroup size five and X-bar/R chart, and a frequency/Pareto report for the category field. Exact menu labels depend on JMP version. Python is the executable reference analysis here.

## Interpretation and quality response

See the [technical report](reports/spc_report.md). A point beyond an estimated limit is a signal to investigate, not proof of a cause or automatic evidence of an out-of-spec product. Pareto frequency is a prioritization aid, not causal evidence. Follow containment and documented corrective action as appropriate, verify measurement systems, stratify by tool/chamber/recipe/time, investigate plausible mechanisms, and verify effectiveness. These are consistent with ISO 9001 quality-management concepts; this project does not claim certification or conformity.