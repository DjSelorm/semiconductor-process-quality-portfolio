# Semi Manufacturing Analytics

Semi Manufacturing Analytics is a Python-based semiconductor wafer data analysis tool. It inspects wafer process measurements, compares defect outcomes, calculates descriptive statistics and correlations, identifies temperature outliers, and generates charts for technical review.

> **Data status:** The available dataset is synthetically generated for this educational project. It is not actual industrial, experimental, or production manufacturing data.

## Project overview

Semiconductor manufacturing processes require tight control of process conditions because small changes in temperature, pressure, gas flow, electrical inputs, and process-step execution can affect etch behavior, film properties, and defect formation. Monitoring wafer-level measurements and defect outcomes helps engineers identify variation, compare process steps, and develop data-driven process investigations.

This project demonstrates a repeatable Python workflow for:

- Reviewing a wafer dataset and its data quality
- Summarising process measurements
- Quantifying defects across manufacturing process steps
- Examining relationships between numeric parameters and defect status
- Comparing process conditions associated with defective and non-defective wafers

The workflow is exploratory and does not establish a causal relationship or predict production yield.

## Dataset

The current CSV is located at:

[`database/semiconductor_wafer_defect_dataset.csv`](database/semiconductor_wafer_defect_dataset.csv)

| Column | Description |
|---|---|
| `wafer_id` | Unique numeric identifier for each wafer |
| `temperature_c` | Recorded process temperature in degrees Celsius |
| `pressure_torr` | Recorded process pressure in Torr |
| `gas_flow_sccm` | Gas flow measurement in standard cubic centimetres per minute |
| `etch_rate_nm_min` | Material removal or etch rate in nanometres per minute |
| `voltage_v` | Recorded process voltage in volts |
| `current_ma` | Recorded process current in milliamperes |
| `process_step` | Manufacturing process category associated with the wafer |
| `defect_label` | Binary defect indicator: `1` indicates defective and `0` indicates non-defective |

The dataset contains 5,000 synthetically generated wafer records. Values are simplified example observations and do not represent a specific tool, recipe, fab, process window, or qualified manufacturing process.

## Analysis performed

The analysis in [`main.py`](main.py) and [`stats.py`](stats.py) includes:

- Dataset loading and row-count reporting
- Missing-value counts for each column
- Numeric summary statistics, including mean, standard deviation, minimum, median, and maximum
- Wafer distribution across each process step
- Overall defect rate
- Defect rate by process step
- Pearson correlations between numeric process variables and `defect_label`, ordered by correlation strength
- Mean process parameters for defective versus non-defective wafers
- Temperature outlier detection using Z-scores with an absolute threshold of greater than 3

The defect rate is calculated as the mean of the binary `defect_label`; a mean of 0.01 represents a 1% defect rate.

## Visualisation

Running [`main.py`](main.py) generates `report.png` in the current working directory. The image contains two charts:

1. **Defect rate by process step:** a bar chart comparing the percentage of wafers labelled defective in each process category.
2. **Temperature distribution by defect label:** box plots comparing temperature distributions for defect labels `0` and `1`.

Charts are for exploratory review. Their trends depend on the synthetic generation assumptions and should not be interpreted as industrial process behavior.

## Technology stack

- Python
- Pandas
- NumPy
- Matplotlib

## Project structure

```text
project_00_Semiconductor_DataBot/
└── Semiconductor_DataBot/
    ├── README.md
    ├── database/
    │   └── semiconductor_wafer_defect_dataset.csv
    ├── generate_data.py
    ├── main.py
    ├── report.png
    └── stats.py
```

[`generate_data.py`](generate_data.py) contains the synthetic data-generation logic. [`main.py`](main.py) loads a CSV, prints the analysis report, and saves the chart image. [`stats.py`](stats.py) contains the statistical and reporting helper functions.

## Installation and execution

From the repository root:

```bash
git clone https://github.com/DjSelorm/semiconductor-process-quality-portfolio.git
cd semiconductor-process-quality-portfolio
```

If you already have the repository, navigate to its root directory instead.

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the repository dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the analysis from the project directory:

```bash
cd project_00_Semiconductor_DataBot/Semiconductor_DataBot
python main.py database/semiconductor_wafer_defect_dataset.csv
```

The command prints a console report containing the wafer count, missing-value summary, numeric statistics, process-step distribution, defect rates, correlations, defective/non-defective parameter means, and temperature outliers. It also creates or updates `report.png` in the project directory.

## Limitations and future improvements

The current synthetic dataset uses simplified assumptions and does not include process-specific recipes, lot or tool identifiers, measurement timestamps, sampling hierarchy, or real failure mechanisms. The defect labels are generated for an educational analysis and should not be used to estimate industrial yield or validate manufacturing controls.

Realistic future improvements include:

- Developing process-specific defect models
- Adding more manufacturing parameters and metrology measurements
- Performing broader exploratory data analysis
- Applying Statistical Process Control (SPC), including control charts and process stability assessment
- Using supervised machine learning for defect prediction where an appropriately representative dataset is available
- Investigating process optimisation and constrained operating windows
- Documenting data provenance, sampling plans, model validation, and uncertainty

## Repository context

Return to the [portfolio overview](../../README.md) for the complete project directory and repository documentation.
