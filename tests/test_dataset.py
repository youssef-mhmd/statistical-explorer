import pandas as pd

from statistical_explorer.core.dataset import categorical_columns, load_dataset, numeric_columns


def test_bundled_dataset_loads_from_any_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    df = load_dataset()
    assert len(df) == 500
    assert list(df.columns) == [
        "student_id", "gender", "age", "study_hours_per_week", "attendance_rate", "parent_education",
        "internet_access", "extracurricular", "previous_score", "final_score", "passed",
    ]


def test_numeric_columns():
    assert numeric_columns(load_dataset()) == [
        "age", "study_hours_per_week", "attendance_rate", "previous_score", "final_score"]


def test_categorical_columns_include_text_and_few_valued_numbers():
    cats = categorical_columns(load_dataset())
    for col in ("gender", "parent_education", "internet_access", "extracurricular", "passed", "age"):
        assert col in cats
    assert "final_score" not in cats


def test_booleans_are_not_numeric():
    df = pd.DataFrame({"flag": [True, False, True], "n": [1, 2, 3]})
    assert numeric_columns(df) == ["n"]


def test_identifier_column_is_not_a_category():
    df = load_dataset()
    cats = categorical_columns(df)
    assert "student_id" not in cats
    assert cats[0] == "gender"  # the charts' default grouping


def test_small_all_unique_text_column_is_still_a_category():
    df = pd.DataFrame({"g": ["a", "b", "c"]})
    assert categorical_columns(df) == ["g"]
