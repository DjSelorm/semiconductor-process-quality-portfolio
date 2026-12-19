"""Factorial ANOVA/regression and plots for the synthetic etch DOE."""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / "project_03_doe_process_improvement"
DATA = PROJECT / "data" / "etch_doe.csv"
FIGURES = PROJECT / "figures"
FACTORS = ["rf_power_W", "pressure_mTorr", "gas_flow_sccm"]
RESPONSES = ["etch_rate_nm_min", "selectivity_ratio", "nonuniformity_pct"]
REQUIRED = {"run_order", "replicate", *FACTORS, *RESPONSES}


def main():
    if not DATA.is_file():
        raise FileNotFoundError(f"Required example dataset not found: {DATA}")
    data = pd.read_csv(DATA)
    missing = REQUIRED - set(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")
    if len(data) != 24 or data[list(REQUIRED)].isna().any().any():
        raise ValueError("Expected 24 complete factorial observations")
    # Coded values make the linear factorial terms interpretable and comparable.
    data = data.copy()
    for factor in FACTORS:
        levels = sorted(data[factor].unique())
        if len(levels) != 2:
            raise ValueError(f"Factor {factor} must have exactly two levels")
        data[f"{factor}_c"] = data[factor].map({levels[0]: -1, levels[1]: 1})
    a, b, c = [f"{name}_c" for name in FACTORS]
    formula = "{} ~ {} + {} + {} + {}:{} + {}:{} + {}:{}".format("{}", a, b, c, a, b, a, c, b, c)
    FIGURES.mkdir(parents=True, exist_ok=True)
    for response in RESPONSES:
        model_formula = formula.format(response)
        model = smf.ols(model_formula, data=data).fit()
        print(f"\n=== {response} ===")
        print(model.summary())
        print("ANOVA (Type II):")
        print(anova_lm(model, typ=2).round(5).to_string())
        means = data.groupby(FACTORS)[response].mean().reset_index()
        fig, ax = plt.subplots(figsize=(7, 4.5))
        for factor in FACTORS:
            other = [name for name in FACTORS if name != factor]
            for _, group in data.groupby(other, sort=True):
                level_means = group.groupby(factor)[response].mean()
                ax.plot(level_means.index, level_means.values, marker="o", label=" / ".join(str(group[name].iloc[0]) for name in other))
            ax.set_title(f"{response}: interaction profile by {factor}")
            ax.set_xlabel(factor)
            ax.set_ylabel(response)
            ax.legend(title="Other-factor settings", fontsize=7)
            fig.tight_layout()
            safe_factor = factor.replace("_", "")
            fig.savefig(FIGURES / f"{response}_{safe_factor}_interaction.png", dpi=150)
            ax.clear()
        plt.close(fig)
        print("Factorial cell means:")
        print(means.to_string(index=False))
    print(f"\nFigures saved under {FIGURES}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"Analysis failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
