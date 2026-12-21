"""W1D3: load, inspect and clean a CSV dataset."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def load_data(path: Path) -> pd.DataFrame:
    """Load a CSV file, failing with a clear message if it does not exist."""
    if not path.exists():
        raise FileNotFoundError(f"CSV not found: {path}")
    return pd.read_csv(path)


def inspect_data(df: pd.DataFrame) -> None:
    """Print shape, dtypes, missing values, duplicates and summary statistics."""
    print("Shape:", df.shape)
    print("\nDtypes:\n", df.dtypes)
    print("\nMissing values per column:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nSummary statistics:\n", df.describe().round(2))


def strip_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Remove leading/trailing spaces from every text column."""
    cleaned = df.copy()
    for column in cleaned.columns:
        if pd.api.types.is_string_dtype(cleaned[column]):
            cleaned[column] = cleaned[column].str.strip()
    return cleaned


def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing numbers with the column median and missing text with 'Unknown'."""
    cleaned = df.copy()
    for column in cleaned.columns:
        if pd.api.types.is_numeric_dtype(cleaned[column]):
            cleaned[column] = cleaned[column].fillna(cleaned[column].median())
        else:
            cleaned[column] = cleaned[column].fillna("Unknown")
    return cleaned


def outlier_mask(values: pd.Series) -> pd.Series:
    """Flag values outside 1.5 x IQR of the quartiles (True means outlier)."""
    q1, q3 = np.percentile(values.dropna(), [25, 75])
    spread = q3 - q1
    return (values < q1 - 1.5 * spread) | (values > q3 + 1.5 * spread)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Strip text, drop duplicate rows and fill missing values."""
    return fill_missing(strip_text_columns(df).drop_duplicates())


def parse_args() -> argparse.Namespace:
    """Read the CSV path and options from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--outlier-col", help="numeric column to check for outliers")
    parser.add_argument("--drop-outliers", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("output/cleaned_data.csv"))
    return parser.parse_args()


def main() -> None:
    """Load, inspect, clean and save a dataset."""
    args = parse_args()
    raw = load_data(args.csv_path)
    print("=== BEFORE CLEANING ===")
    inspect_data(raw)
    cleaned = clean_data(raw)
    if args.outlier_col:
        flagged = outlier_mask(cleaned[args.outlier_col])
        print(f"\nOutliers in {args.outlier_col}: {int(flagged.sum())}")
        if args.drop_outliers:
            cleaned = cleaned[~flagged]
    print(f"\n=== AFTER CLEANING === rows: {len(raw)} -> {len(cleaned)}")
    args.output.parent.mkdir(exist_ok=True)
    cleaned.to_csv(args.output, index=False)
    print("Saved:", args.output)


if __name__ == "__main__":
    main()
