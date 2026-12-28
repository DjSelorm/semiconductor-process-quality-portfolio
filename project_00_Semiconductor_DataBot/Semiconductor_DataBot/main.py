import sys
import matplotlib  # type: ignore[import-unresolved]
matplotlib.use("Agg")

import pandas as pd   # type: ignore[import-unresolved]
from stats import *   # type: ignore[import-unresolved]
from matplotlib import pyplot as plt # type: ignore[import-unresolved]


def load_data(file_path):
    return pd.read_csv(file_path)  # Load CSV into a DataFrame


def print_report(file_content):
    print("============ WAFER ANALYSIS REPORT ============")

    print(f"Found {len(file_content)} wafers")
    print(f"Missing values: {get_missing(file_content)}")
    print(f"Overall defect rate: {get_defect_rate(file_content):.2f}%")

    print("\n--- Numeric summary ---")
    print(get_numeric_summary(file_content))

    print("\n--- Wafers per process step ---")
    for step, n in get_category_counts(file_content).items():
        print(f"{step}: {n}")

    print("\n--- Defect rate by step (%) ---")
    print(defect_rate_by_step(file_content))

    print("\n--- Correlation with defect_label (strongest first) ---")
    print(sort_correlations(file_content))

    print("\n--- Feature means: good (0) vs defective (1) ---")
    print(feature_means_by_label(file_content))

    print("\n--- Temperature outliers (|z|>3) ---")
    print(find_outliers(file_content, "temperature_c"))

    print("===============================================")


def save_charts(file_content):
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))

    # Plot defect rate by manufacturing process
    defect_rate_by_step(file_content).plot.bar(
        ax=ax[0], title="Defect rate by step (%)"
    )

    # Compare temperature distributions
    file_content.boxplot(
        column="temperature_c",
        by="defect_label",
        ax=ax[1]
    )

    ax[1].set_title("Temperature by defect label")

    plt.suptitle("")
    plt.tight_layout()
    plt.savefig("report.png", dpi=150)
    plt.close(fig)  # Release memory after saving


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_data_file>")
        sys.exit(1)

    try:
        file_content = load_data(sys.argv[1])
    except FileNotFoundError:
        print(f"Error: File not found: {sys.argv[1]}")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        print("Error: CSV file is empty.")
        sys.exit(1)

    print_report(file_content)
    save_charts(file_content)


if __name__ == "__main__":
    main()










