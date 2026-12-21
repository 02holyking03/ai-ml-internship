"""W1D2: Pandas data manipulation - load, filter, groupby, merge, pivot, export."""
import argparse
from pathlib import Path

import pandas as pd


def numeric_candidates(df: pd.DataFrame) -> list[str]:
    """Return numeric columns, skipping ones that look like years, ids or codes."""
    skip = ("year", "id", "code", "pin", "latitude", "longitude")
    return [c for c in df.select_dtypes(include="number")
            if not any(word in c.lower() for word in skip)]


def pick_columns(df: pd.DataFrame) -> tuple[str, str | None, str]:
    """Choose a group column, an optional pivot column and a numeric value column."""
    text_cols = [c for c in df.select_dtypes(exclude="number") if df[c].nunique() > 1]
    text_cols.sort(key=lambda c: df[c].nunique())
    # A pivot column with more than 20 categories would give an unreadable table.
    small = [c for c in text_cols[1:] if df[c].nunique() <= 20]
    return text_cols[0], (small[0] if small else None), numeric_candidates(df)[0]


def add_band(df: pd.DataFrame, band_col: str) -> pd.DataFrame:
    """Add a Low/Medium/High column by splitting a numeric column into three equal groups."""
    labels = ["Low", "Medium", "High"]
    band = pd.qcut(df[band_col].rank(method="first"), 3, labels=labels)
    return df.assign(**{f"{band_col}_band": band})


def describe_data(df: pd.DataFrame) -> None:
    """Print shape, dtypes and the first 10 rows."""
    print("Shape:", df.shape)
    print("\nDtypes:\n", df.dtypes)
    print("\nHead(10):\n", df.head(10))


def clean_data(df: pd.DataFrame, value_col: str) -> pd.DataFrame:
    """Drop duplicate rows and rows with a missing value in the main numeric column."""
    return df.drop_duplicates().dropna(subset=[value_col])


def filter_rows(df: pd.DataFrame, value_col: str) -> pd.DataFrame:
    """Filter: keep rows whose value is above the column median."""
    return df[df[value_col] > df[value_col].median()]


def group_summary(df: pd.DataFrame, group_col: str, value_col: str) -> pd.DataFrame:
    """Groupby: count, mean and total of the value column for each group."""
    summary = df.groupby(group_col)[value_col].agg(["count", "mean", "sum"])
    return summary.round(2).reset_index()


def merge_summary(df: pd.DataFrame, summary: pd.DataFrame, group_col: str) -> pd.DataFrame:
    """Merge: attach each group's mean back onto the original rows (left join)."""
    lookup = summary[[group_col, "mean"]].rename(columns={"mean": "group_mean"})
    return df.merge(lookup, on=group_col, how="left")


def make_pivot(df: pd.DataFrame, group_col: str, pivot_col: str, value_col: str) -> pd.DataFrame:
    """Pivot table: mean value with groups as rows and the second category as columns."""
    return pd.pivot_table(df, index=group_col, columns=pivot_col, values=value_col,
                          aggfunc="mean", observed=True).round(2)


def export_files(df: pd.DataFrame, out_dir: Path) -> None:
    """Export to CSV and Parquet, then compare file sizes."""
    out_dir.mkdir(exist_ok=True)
    csv_path, parquet_path = out_dir / "cleaned.csv", out_dir / "cleaned.parquet"
    df.to_csv(csv_path, index=False)
    df.to_parquet(parquet_path, index=False)
    csv_kb, parquet_kb = csv_path.stat().st_size / 1024, parquet_path.stat().st_size / 1024
    print(f"CSV: {csv_kb:.1f} KB | Parquet: {parquet_kb:.1f} KB | ratio: {csv_kb / parquet_kb:.1f}x")


def parse_args() -> argparse.Namespace:
    """Read the CSV path and optional column overrides from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--group-col")
    parser.add_argument("--pivot-col")
    parser.add_argument("--value-col")
    parser.add_argument("--band-col", help="numeric column to split into Low/Medium/High")
    return parser.parse_args()


def prepare_pivot_column(df, pivot_col, value_col, band_col):
    """Return the data and pivot column, creating a Low/Medium/High column if needed."""
    if pivot_col:
        return df, pivot_col
    others = [c for c in numeric_candidates(df) if c != value_col]
    band_col = band_col or (others[0] if others else None)
    if band_col is None:
        return df, None
    return add_band(df, band_col), f"{band_col}_band"


def main() -> None:
    """Run every Day 2 task on the chosen dataset."""
    args = parse_args()
    df = pd.read_csv(args.csv_path)
    group_col, pivot_col, value_col = pick_columns(df)
    group_col = args.group_col or group_col
    pivot_col = args.pivot_col or pivot_col
    value_col = args.value_col or value_col
    describe_data(df)
    cleaned = clean_data(df, value_col)
    cleaned, pivot_col = prepare_pivot_column(cleaned, pivot_col, value_col, args.band_col)
    print(f"\nUsing group={group_col}, pivot={pivot_col}, value={value_col}")
    print("Filtered rows:", len(filter_rows(cleaned, value_col)))
    summary = group_summary(cleaned, group_col, value_col)
    print("\nGroupby summary:\n", summary.head(10))
    print("\nMerged head:\n", merge_summary(cleaned, summary, group_col).head())
    if pivot_col:
        print("\nPivot table:\n", make_pivot(cleaned, group_col, pivot_col, value_col).head())
    export_files(cleaned, Path("output"))


if __name__ == "__main__":
    main()
