# Semiconductor Process & Quality Portfolio

This repository is a semiconductor manufacturing analytics portfolio focused on process understanding, wafer quality, defect analysis, and data-driven process improvement. It combines semiconductor process concepts with Python-based exploratory analysis and statistical methods to demonstrate skills relevant to manufacturing engineering, process engineering, quality engineering, and semiconductor data analysis.

## Background

I am a Materials Engineering graduate student transitioning into semiconductor manufacturing and process engineering. My interests include process conditions, material properties, wafer fabrication, defect mechanisms, and the use of data analysis to evaluate manufacturing quality and process variation.

The projects in this repository are educational applications of semiconductor engineering concepts. Simulated datasets and representative process descriptions are not presented as industrial manufacturing records or experimental results.

## Technical focus

- Semiconductor manufacturing and process integration
- Wafer process parameters and defect monitoring
- Process quality and manufacturing variation
- Defect analysis and correlation analysis
- Python-based data analysis
- Pandas, NumPy, and Matplotlib
- Statistical summaries and Z-score-based outlier detection

## Project directory

| Project | Description | README |
|---|---|---|
| [Project 00 · Semi Manufacturing Analytics](project_00_Semiconductor_DataBot/) | Python analysis of a synthetic wafer dataset, including defect rates, process distributions, parameter comparisons, correlations, and temperature outliers | [Project README](project_00_Semiconductor_DataBot/Semiconductor_DataBot/README.md) |
| [Project 01 · Process integration](project_01_process_integration/) | Representative planar nMOS process flow and process–structure–property–performance discussion | [Project README](project_01_process_integration/README.md) |
| [Project 02 · SPC and quality analysis](project_02_spc_quality_analysis/) | Planned project scaffold for process variation, control charts, Pareto analysis, and quality investigation | [Project README](project_02_spc_quality_analysis/README.md) |
| [Project 03 · DOE and process improvement](project_03_doe_process_improvement/) | Planned project scaffold for factorial studies, process optimization, and evidence-based improvement | [Project README](project_03_doe_process_improvement/README.md) |

## Technologies and tools

| Category | Tools and methods |
|---|---|
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Visualisation | Matplotlib |
| Statistical analysis | Descriptive statistics, correlation analysis, Z-scores |
| Manufacturing analysis | Process-step distributions, defect rates, parameter comparisons |
| Environment | Python virtual environments, pip, Conda environment configuration |
| Engineering topics | Semiconductor process integration, defect mechanisms, SPC concepts, DOE concepts |

Additional analytical dependencies are listed in [`requirements.txt`](requirements.txt).

## Engineering and analytical skills demonstrated

- Relating wafer process parameters to defect indicators
- Inspecting and summarising structured manufacturing data
- Evaluating missing values and numeric distributions
- Comparing process outcomes across manufacturing steps
- Identifying relationships between process variables and defect labels
- Comparing process parameter distributions for defective and non-defective wafers
- Producing clear tables and charts for technical interpretation
- Applying basic statistical checks, including Z-score outlier detection
- Separating verified analysis from assumptions and limitations
- Documenting reproducible workflows for technical review

## Repository guide

- [`docs/portfolio_overview.md`](docs/portfolio_overview.md) — portfolio scope and evidence boundaries.
- [`docs/skills_and_tools.md`](docs/skills_and_tools.md) — engineering competencies represented by the portfolio.
- [`docs/technical_references.md`](docs/technical_references.md) — technical references for future project work.
- [`requirements.txt`](requirements.txt) — Python dependencies.
- [`environment.yml`](environment.yml) — Conda environment configuration.

## Data and evidence policy

No industrial dataset, proprietary process recipe, fab yield result, certification, or professional manufacturing experience is claimed in this repository unless separately and explicitly documented. Where synthetic data are used, they are identified as generated examples rather than observed manufacturing outcomes.

The process descriptions and demonstrations are educational. Engineering decisions must be validated with qualified domain experts, approved process documentation, appropriate safety controls, and experimental or production data.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).
