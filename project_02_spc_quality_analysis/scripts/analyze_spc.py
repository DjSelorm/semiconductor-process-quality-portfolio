"""Reproducible X-bar/R and Pareto analysis of the synthetic SPC example."""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / "project_02_spc_quality_analysis"
DATA = PROJECT / "data" / "wafer_etch_spc.csv"
FIGURES = PROJECT / "figures"
CONSTANTS_N5 = {"A2": 0.577, "D3": 0.0, "D4": 2.114}
REQUIRED = {"run_order", "subgroup", "wafer_in_subgroup", "thickness_nm", "defect_category"}


def main():
    if not DATA.is_file():
        raise FileNotFoundError(f"Required example dataset not found: {DATA}")
    data = pd.read_csv(DATA)
    missing = REQUIRED - set(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")
    if data.empty or data["thickness_nm"].isna().any():
        raise ValueError("Dataset must contain non-empty, non-missing thickness observations")
    grouped = data.groupby("subgroup", sort=False)
    sizes = grouped.size()
    if not (sizes == 5).all():
        raise ValueError("This example expects exactly five observations in each subgroup")
    summary = grouped["thickness_nm"].agg(["mean", lambda x: x.max() - x.min()])
    summary.columns = ["mean", "range"]
    xbarbar, rbar = summary["mean"].mean(), summary["range"].mean()
    limits = {
        "xbar_lcl": xbarbar - CONSTANTS_N5["A2"] * rbar,
        "xbar_center": xbarbar,
        "xbar_ucl": xbarbar + CONSTANTS_N5["A2"] * rbar,
        "r_lcl": CONSTANTS_N5["D3"] * rbar,
        "r_center": rbar,
        "r_ucl": CONSTANTS_N5["D4"] * rbar,
    }
    x_signals = summary.index[(summary["mean"] < limits["xbar_lcl"]) | (summary["mean"] > limits["xbar_ucl"])].tolist()
    r_signals = summary.index[(summary["range"] < limits["r_lcl"]) | (summary["range"] > limits["r_ucl"])].tolist()
    print("Synthetic dataset descriptive statistics (nm):")
    print(data["thickness_nm"].describe().round(4).to_string())
    print("\nEstimated X-bar/R limits (whole sequence; demonstration only):")
    for key, value in limits.items():
        print(f"{key}: {value:.4f}")
    print(f"X-bar points beyond limits: {x_signals or 'none'}")
    print(f"R points beyond limits: {r_signals or 'none'}")
    print("\nDefect-category counts:")
    print(data["defect_category"].value_counts().to_string())

    FIGURES.mkdir(parents=True, exist_ok=True)
    x = np.arange(1, len(summary) + 1)
    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    axes[0].plot(x, summary["mean"], marker="o", color="#1769aa")
    for key, style in [("xbar_lcl", "--"), ("xbar_center", "-"), ("xbar_ucl", "--")]:
        axes[0].axhline(limits[key], linestyle=style, color="#b33a3a" if key != "xbar_center" else "#333333", label=key)
    axes[0].set_ylabel("Subgroup mean (nm)")
    axes[0].legend(ncol=3, fontsize=8)
    axes[1].plot(x, summary["range"], marker="o", color="#7b4ab5")
    for key, style in [("r_lcl", "--"), ("r_center", "-"), ("r_ucl", "--")]:
        axes[1].axhline(limits[key], linestyle=style, color="#b33a3a" if key != "r_center" else "#333333", label=key)
    axes[1].set_ylabel("Subgroup range (nm)")
    axes[1].set_xlabel("Subgroup order")
    axes[1].set_xticks(x, summary.index)
    axes[1].legend(ncol=3, fontsize=8)
    fig.suptitle("Synthetic etch-thickness X-bar/R charts")
    fig.tight_layout()
    fig.savefig(FIGURES / "xbar_r_chart.png", dpi=160)
    plt.close(fig)

    counts = data.loc[data["defect_category"] != "none", "defect_category"].value_counts()
    if counts.empty:
        print("No non-none categories; skipping Pareto plot")
    else:
        pct = counts.cumsum() / counts.sum() * 100
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.bar(counts.index, counts.values, color="#e18b3b")
        ax.set_ylabel("Count")
        ax.set_title("Synthetic labeled defect categories (Pareto order)")
        ax2 = ax.twinx()
        ax2.plot(counts.index, pct.values, color="#315d9b", marker="o")
        ax2.set_ylabel("Cumulative percent")
        ax2.set_ylim(0, 110)
        fig.tight_layout()
        fig.savefig(FIGURES / "defect_pareto.png", dpi=160)
        plt.close(fig)
    print(f"\nFigures saved under {FIGURES}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"Analysis failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
