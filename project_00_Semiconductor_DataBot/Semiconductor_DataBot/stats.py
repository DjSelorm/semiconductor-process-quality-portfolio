
import pandas as pd  # type: ignore[import-unresolved]


def load_data(path):
    return pd.read_csv(path)  # Load CSV dataset


def get_num_rows(file_content):
    return len(file_content)  # Count wafers


def get_missing(file_content):
    return file_content.isna().sum().to_dict()  # Count missing values per column


def get_numeric_summary(file_content):
    cols = file_content.select_dtypes("number").drop(
        columns=["wafer_id", "defect_label"], errors="ignore"
    )
    return cols.describe().T[["mean", "std", "min", "50%", "max"]].round(2)


def get_category_counts(file_content, col="process_step"):
    return file_content[col].value_counts().to_dict()  # Count wafers per process


def get_defect_rate(file_content):
    return file_content["defect_label"].mean() * 100  # Calculate defect percentage


def defect_rate_by_step(file_content):
    return (
        file_content.groupby("process_step")["defect_label"]
        .mean().mul(100).sort_values(ascending=False).round(2)
    )  # Calculate defect rate for each process


def sort_correlations(file_content):
    cols = file_content.select_dtypes("number").drop(
        columns=["wafer_id"], errors="ignore"
    )
    corr = cols.corr()["defect_label"].drop("defect_label")
    return corr.reindex(corr.abs().sort_values(ascending=False).index).round(3)


def feature_means_by_label(file_content):
    cols = file_content.select_dtypes("number").drop(
        columns=["wafer_id", "defect_label"], errors="ignore"
    ).columns
    return file_content.groupby("defect_label")[cols].mean().T.round(2)


def find_outliers(file_content, col, k=3):
    std = file_content[col].std()

    if pd.isna(std) or std == 0:
        return file_content.iloc[0:0][["wafer_id", col]]

    z = (file_content[col] - file_content[col].mean()) / std
    return file_content.loc[z.abs() > k, ["wafer_id", col]]
