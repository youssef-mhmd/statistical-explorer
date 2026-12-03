"""Descriptive statistics behind the Analysis views, one results table per measure.

Each function returns the DataFrame the view shows, with a "Column" label column.
Variance and standard deviation are the sample versions (divide by n - 1), as pandas computes them.
"""

from __future__ import annotations

import pandas as pd

from .dataset import numeric_columns


def range_midrange(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for col in numeric_columns(df):
        lo, hi = df[col].min(), df[col].max()
        rows.append({"Column": col.upper(), "Range": round(float(hi - lo), 2),
                     "Mid Range": round(float((hi + lo) / 2), 2)})
    return pd.DataFrame(rows, columns=["Column", "Range", "Mid Range"])


def means(df: pd.DataFrame) -> pd.DataFrame:
    """Mean of every numeric column, largest first."""
    rows = [{"Column": col.upper(), "Mean": round(float(df[col].mean()), 2)} for col in numeric_columns(df)]
    out = pd.DataFrame(rows, columns=["Column", "Mean"])
    return out.sort_values(by="Mean", ascending=False, kind="stable").reset_index(drop=True)


def mean_median(df: pd.DataFrame) -> pd.DataFrame:
    rows = [{"Column": col.upper(), "Mean": round(float(df[col].mean()), 2),
             "Median": round(float(df[col].median()), 2)} for col in numeric_columns(df)]
    return pd.DataFrame(rows, columns=["Column", "Mean", "Median"])


def modes(df: pd.DataFrame) -> pd.DataFrame:
    """Most frequent value of every column, most frequent first.

    The index holds the original column names, so a view can find the column to chart.
    """
    rows, names = [], []
    for col in df.columns:
        counts = df[col].value_counts()
        if counts.empty:
            continue
        rows.append({"Column": col.title(), "Mode Value": str(counts.index[0]),
                     "Frequency": int(counts.iloc[0])})
        names.append(col)
    out = pd.DataFrame(rows, index=names, columns=["Column", "Mode Value", "Frequency"])
    return out.sort_values(by="Frequency", ascending=False, kind="stable")


def variance_std(df: pd.DataFrame) -> pd.DataFrame:
    rows = [{"Column": col.upper(), "Variance": round(float(df[col].var()), 2),
             "Std Dev": round(float(df[col].std()), 2)} for col in numeric_columns(df)]
    return pd.DataFrame(rows, columns=["Column", "Variance", "Std Dev"])
