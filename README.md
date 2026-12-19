# Semiconductor Process & Quality Engineering Portfolio

A portfolio scaffold for documenting semiconductor manufacturing, materials engineering, process integration, statistical process control, quality engineering, and design of experiments. Its intended audience includes recruiters and technical reviewers for entry-level process, integration, equipment, yield, quality, and failure-analysis roles.

## Engineering focus

The portfolio is organized around the engineering chain **process conditions → material/device structure → measured properties → manufacturing performance**. The project directories define a progression from process understanding to quality analysis and process improvement. Project-specific datasets, analyses, findings, and experience claims are intentionally left for the owner to add and verify.

> **Evidence integrity:** No experimental results, industrial experience, certifications, or JMP usage are claimed here. Add only data you are authorized to share, clearly state its source, and label simulated data as simulated.

## Portfolio objectives

- Describe a silicon MOSFET or diode manufacturing flow and connect unit processes to materials, structures, defects, and electrical behavior.
- Apply SPC and quality methods to a documented semiconductor manufacturing dataset.
- Plan and analyze a DOE with clear factors, responses, constraints, assumptions, and confirmation steps.
- Present evidence and limitations reproducibly without overstating conclusions.

## Project roadmap

| Project | Focus | Planned deliverables |
|---|---|---|
| [01 · Process integration](project_01_process_integration/README.md) | Representative planar nMOS flow, materials, process controls, and process–structure–property–performance links | Process-flow diagram, step reference, characterization matrix, technical report |
| [02 · SPC and quality](project_02_spc_quality_analysis/README.md) | Process variation, stability, control charts, Pareto analysis, and root-cause / corrective-action logic | Owner-supplied dataset, data dictionary, reproducible analysis, plots, conclusions |
| [03 · DOE and improvement](project_03_doe_process_improvement/README.md) | Factorial design, main effects, interactions, ANOVA/regression, optimization, and FMEA | Owner-supplied study data, analysis, process-window rationale, improvement actions |

Projects 02 and 03 currently contain organizational placeholders only: no datasets, analysis scripts, notebooks, figures, or results have been added.

## Methods and tools to document

Potential methods include JMP-oriented statistical workflows, SPC, ANOVA, regression, factorial DOE, ISO 9001 quality-management concepts, Lean Six Sigma problem-solving, and Python. The repository is prepared for Python-based analysis with pandas, NumPy, Matplotlib, SciPy, statsmodels, and Jupyter. Listing a tool here describes the intended toolkit, not proof of proficiency, certification, or access to commercial software.

## Repository guide

- [`docs/portfolio_overview.md`](docs/portfolio_overview.md) — scope and evidence boundaries.
- [`docs/technical_references.md`](docs/technical_references.md) — references for future technical write-ups.
- [`docs/skills_and_tools.md`](docs/skills_and_tools.md) — competencies the portfolio is intended to demonstrate.
- Project READMEs describe planned content and repository organization.
- [`requirements.txt`](requirements.txt) and [`environment.yml`](environment.yml) provide a starting Python environment.

## Results and provenance

No SPC or DOE findings are reported yet. Add results only after supplying and analyzing the underlying data. Each future project should document data provenance, units, sampling, assumptions, method, validation, limitations, and reproducibility instructions. Do not publish proprietary, confidential, or personally identifying information.

## References and data acknowledgement

General technical references are listed in [`docs/technical_references.md`](docs/technical_references.md). No external dataset is currently included. When adding public or experimental data, cite its source and terms; when adding simulated data, explain the generation method and mark it clearly as synthetic.

## Disclaimer

This repository is a portfolio scaffold and educational reference. The conceptual process descriptions are not qualified recipes, operating instructions, or process-of-record documentation. Any future data and conclusions must be interpreted within their stated provenance and limitations. Validate engineering decisions with appropriate domain experts, safety controls, and experiments.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).
