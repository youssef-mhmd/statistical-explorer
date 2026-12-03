import pandas as pd
import pytest

from statistical_explorer.core.dataset import load_dataset
from statistical_explorer.core import stats

DF = pd.DataFrame({"a": [1, 2, 2, 7], "b": [10.0, 20.0, 30.0, 40.0], "g": ["x", "y", "y", "y"]})


def row(table, column):
    return table.set_index("Column").loc[column]


def test_range_midrange():
    t = stats.range_midrange(DF)
    assert list(t["Column"]) == ["A", "B"]
    assert row(t, "A")["Range"] == 6 and row(t, "A")["Mid Range"] == 4
    assert row(t, "B")["Range"] == 30 and row(t, "B")["Mid Range"] == 25


def test_means_are_sorted_largest_first():
    t = stats.means(DF)
    assert list(t["Column"]) == ["B", "A"]
    assert list(t["Mean"]) == [25.0, 3.0]


def test_mean_median():
    assert row(stats.mean_median(DF), "A").tolist() == [3.0, 2.0]


def test_modes_cover_every_column_most_frequent_first():
    t = stats.modes(DF)
    assert t.index[0] == "g"  # "y" appears 3 times
    assert row(t, "G")["Mode Value"] == "y" and row(t, "G")["Frequency"] == 3
    assert row(t, "A")["Mode Value"] == "2"


def test_variance_is_the_sample_variance():
    t = stats.variance_std(DF)
    assert row(t, "B")["Variance"] == pytest.approx(166.67)  # Σ(x-x̄)²/(n-1) = 500/3
    assert row(t, "B")["Std Dev"] == pytest.approx(12.91)


def test_no_numeric_columns_gives_empty_tables():
    text = pd.DataFrame({"g": ["x", "y"]})
    for f in (stats.range_midrange, stats.means, stats.mean_median, stats.variance_std):
        assert f(text).empty


@pytest.mark.parametrize("column", ["final_score", "study_hours_per_week"])
def test_real_dataset_matches_pandas(column):
    df = load_dataset()
    label = column.upper()
    assert row(stats.means(df), label)["Mean"] == round(df[column].mean(), 2)
    assert row(stats.mean_median(df), label)["Median"] == round(df[column].median(), 2)
    assert row(stats.variance_std(df), label)["Std Dev"] == round(df[column].std(), 2)
