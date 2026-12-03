"""Load the dataset and classify its columns. No Tkinter here, so it is testable on its own."""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path

import pandas as pd
from pandas.api import types

# Bundled with the package, so the app finds it whatever the working directory is.
DATASET_PATH = Path(str(files("statistical_explorer") / "data" / "mid_term_grades.csv"))
DATASET_NAME = "mid_term_grades.csv"

# A column with fewer distinct values than this can be grouped on, even if it is numeric.
MAX_CATEGORIES = 15


def load_dataset(path: str | Path | None = None) -> pd.DataFrame:
    """Read the CSV at ``path`` (default: the bundled student grades)."""
    return pd.read_csv(path if path is not None else DATASET_PATH)


def numeric_columns(df: pd.DataFrame) -> list[str]:
    """Columns holding numbers (booleans excluded)."""
    return [c for c in df.columns if types.is_numeric_dtype(df[c]) and not types.is_bool_dtype(df[c])]


def categorical_columns(df: pd.DataFrame) -> list[str]:
    """Columns that make sensible groups: text, categories, or few distinct values.

    Identifier columns (every value different, e.g. student_id) are left out: grouping
    on them gives one bar or slice per row.
    """
    return [
        c for c in df.columns
        if not _is_identifier(df[c])
        and (isinstance(df[c].dtype, pd.CategoricalDtype)
             or types.is_object_dtype(df[c])
             or types.is_string_dtype(df[c])
             or df[c].nunique() < MAX_CATEGORIES)
    ]


def _is_identifier(column: pd.Series) -> bool:
    return len(column) > MAX_CATEGORIES and column.nunique() == len(column)
