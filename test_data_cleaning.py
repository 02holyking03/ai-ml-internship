"""Tests for data_cleaning.py (run with: pytest)."""
from pathlib import Path

import pandas as pd
import pytest

from data_cleaning import clean_data, fill_missing, load_data, outlier_mask, strip_text_columns


def test_strip_text_columns_removes_spaces() -> None:
    df = pd.DataFrame({"state": ["  Bihar ", "Kerala"]})
    assert list(strip_text_columns(df)["state"]) == ["Bihar", "Kerala"]


def test_clean_data_removes_duplicates() -> None:
    df = pd.DataFrame({"state": ["Bihar", "Bihar", "Goa"], "value": [1.0, 1.0, 2.0]})
    assert len(clean_data(df)) == 2


def test_fill_missing_uses_median_and_unknown() -> None:
    df = pd.DataFrame({"state": ["Bihar", None], "value": [1.0, None]})
    result = fill_missing(df)
    assert result["state"][1] == "Unknown"
    assert result["value"][1] == 1.0


def test_outlier_mask_flags_extreme_value() -> None:
    values = pd.Series([10, 11, 12, 13, 14, 500])
    assert list(outlier_mask(values)) == [False] * 5 + [True]


def test_load_data_missing_file_raises() -> None:
    with pytest.raises(FileNotFoundError):
        load_data(Path("does_not_exist.csv"))
