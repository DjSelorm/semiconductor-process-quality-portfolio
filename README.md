# Semiconductor Process & Quality Engineering Portfolio

A practical, reproducible portfolio connecting semiconductor manufacturing fundamentals with statistical quality analysis and process improvement. The case studies are designed for entry-level process, integration, equipment, yield, quality, and failure-analysis roles.

> **Data integrity:** The wafer and DOE datasets in this repository are synthetic examples generated for learning. They are not fab data, customer data, or experimental measurements. No industrial experience, certification, or JMP license is claimed.

## Engineering focus

I am building capability in semiconductor process integration, materials engineering, manufacturing quality, and evidence-based process improvement. The portfolio emphasizes the chain from **process conditions → material/device structure → measured properties → manufacturing performance**. These projects are learning demonstrations, not claims of production-fab qualification.

## Portfolio objectives and competencies

- Describe a baseline silicon MOSFET flow and identify interfaces, materials, equipment, critical-to-quality characteristics, and common defect mechanisms.
- Assess variation and stability using subgroup control charts, descriptive statistics, Pareto analysis, and disciplined root-cause reasoning.
- Design and analyze a simulated factorial experiment, interpret interactions, fit regression/ANOVA models, and recommend a constrained process window.
- Keep analysis reproducible with versioned CSV data, Python scripts, notebooks, data dictionaries, and explicit assumptions.

## Project progression

| Project | Question | Deliverables |
|---|---|---|
| [01 · Process integration](project_01_process_integration/README.md) | How do unit processes build a planar nMOS device, and where do process/material choices influence electrical behavior? | Flow diagram, process-step reference, integration report, characterization matrix |
| [02 · SPC and quality](project_02_spc_quality_analysis/README.md) | Is a simulated etch-thickness process stable, and what signals deserve investigation? | Synthetic wafer dataset, X̄-R and Pareto plots, reproducible Python analysis, quality report |
| [03 · DOE and improvement](project_03_doe_process_improvement/README.md) | Which etch factors influence rate, selectivity, and uniformity in a simulated experiment? | Factorial dataset, regression/ANOVA and plots, constrained recommendation, FMEA |

## Methods and tools

**Methods:** process integration, process–structure–property–performance analysis, SPC, X̄-R charts, Pareto prioritization, cause-and-effect investigation, factorial DOE, main effects and interactions, ANOVA, regression, FMEA, corrective/preventive action, ISO 9001 principles, and Lean Six Sigma problem-solving concepts.

**Tools:** Python 3.10+, pandas, NumPy, Matplotlib, SciPy, statsmodels, Jupyter, Git, and CSV/Markdown. JMP is discussed as an equivalent commercial analysis workflow; the included work does not require JMP and does not imply access to or use of licensed JMP software.

## Repository guide

- [`docs/portfolio_overview.md`](docs/portfolio_overview.md) — scope, intended audience, and evidence boundaries.
- [`docs/technical_references.md`](docs/technical_references.md) — standards, textbooks, and technical references.
- [`docs/skills_and_tools.md`](docs/skills_and_tools.md) — skills demonstrated and tool mapping.
- Each project README contains run instructions and links to its data, analysis, figures, and report.
- [`requirements.txt`](requirements.txt) and [`environment.yml`](environment.yml) define the Python environment.

## Findings and deliverables

The project reports describe what the example analyses calculate; numeric outcomes are generated from the included synthetic data, not presented as measured manufacturing findings. The SPC script computes subgroup control limits and flags points outside them. The DOE script fits a model with factor main effects and two-factor interactions and reports model statistics. Re-run the scripts to reproduce the figures and tables; use the reports as interpretation guides, not as evidence of real process capability.

## Reproduce the analyses

From the repository root:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python project_02_spc_quality_analysis/scripts/analyze_spc.py
python project_03_doe_process_improvement/scripts/analyze_doe.py
```

Outputs are written to each project's `figures/` directory. Open the corresponding notebook with Jupyter if you prefer an interactive walkthrough. Scripts validate required columns and report missing input files rather than silently substituting data.

## References and acknowledgements

Technical references and external source notes are collected in [`docs/technical_references.md`](docs/technical_references.md). No external wafer dataset is used. Synthetic datasets were created specifically for this portfolio and are labeled in their data dictionaries. ISO 9001 references are descriptive; this repository does not assert certification or conformity assessment.

## Disclaimer

This educational portfolio contains **synthetic data only**. It does not contain experimentally obtained, public-fab, or proprietary production data. Any simulated process relationships are illustrative and simplified; actual recipes, safety constraints, equipment behavior, and device performance depend on technology, materials, chamber configuration, and validated process integration. Validate all engineering decisions with qualified personnel and appropriate experiments.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).
