"""W1D4: exploratory data analysis - summary tables, plots and computed facts."""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files; no window needed
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def load_data(path: Path) -> pd.DataFrame:
    """Load a CSV file, failing with a clear message if it does not exist."""
    if not path.exists():
        raise FileNotFoundError(f"CSV not found: {path}")
    return pd.read_csv(path)


def print_overview(df: pd.DataFrame) -> None:
    """Print describe(), info() and the missing-value counts."""
    print("=== describe() ===\n", df.describe().round(2))
    print("\n=== info() ===")
    df.info()
    print("\n=== isnull().sum() ===\n", df.isnull().sum())


def numeric_columns(df: pd.DataFrame) -> list[str]:
    """Return the names of the numeric columns."""
    return list(df.select_dtypes(include="number").columns)


def plot_distributions(df: pd.DataFrame, out_dir: Path) -> Path:
    """Save one histogram for every numeric column in a single grid image."""
    columns = numeric_columns(df)
    rows = (len(columns) + 2) // 3
    fig, axes = plt.subplots(rows, 3, figsize=(14, 3.5 * rows))
    for axis, column in zip(axes.flat, columns):
        sns.histplot(df[column].dropna(), bins=30, ax=axis)
        axis.set_title(column)
    for axis in list(axes.flat)[len(columns):]:
        axis.set_visible(False)
    fig.tight_layout()
    path = out_dir / "distributions.png"
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def plot_correlation(df: pd.DataFrame, out_dir: Path) -> Path:
    """Save a correlation heatmap of the numeric columns."""
    fig, axis = plt.subplots(figsize=(8, 6))
    sns.heatmap(df[numeric_columns(df)].corr(), annot=True, fmt=".2f",
                cmap="coolwarm", vmin=-1, vmax=1, ax=axis)
    axis.set_title("Correlation heatmap")
    fig.tight_layout()
    path = out_dir / "correlation_heatmap.png"
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def plot_top_categories(df: pd.DataFrame, out_dir: Path, top_n: int = 10) -> list[Path]:
    """Save a bar chart of the top-N values for each repeating text column."""
    paths = []
    for column in df.select_dtypes(exclude="number"):
        # Columns where almost every value is unique (like names) make useless charts.
        if df[column].nunique() > 0.9 * len(df):
            continue
        fig, axis = plt.subplots(figsize=(8, 5))
        df[column].value_counts().head(top_n).sort_values().plot.barh(ax=axis)
        axis.set_title(f"Top {top_n} values of {column}")
        fig.tight_layout()
        paths.append(out_dir / f"top_{column}.png")
        fig.savefig(paths[-1], dpi=120)
        plt.close(fig)
    return paths


def outlier_count(values: pd.Series) -> int:
    """Count values outside 1.5 x IQR of the quartiles."""
    q1, q3 = np.percentile(values.dropna(), [25, 75])
    spread = q3 - q1
    return int(((values < q1 - 1.5 * spread) | (values > q3 + 1.5 * spread)).sum())


def compute_facts(df: pd.DataFrame) -> list[str]:
    """Compute facts to help write observations (missing, duplicates, skew, outliers, correlations)."""
    columns = numeric_columns(df)
    facts = [f"{len(df)} rows, {df.shape[1]} columns, {int(df.duplicated().sum())} duplicate rows"]
    missing = df.isnull().sum()
    facts.append("Missing values: " + (", ".join(f"{c}={n}" for c, n in missing.items() if n) or "none"))
    for column in columns:
        facts.append(f"{column}: skew={df[column].skew():.2f}, outliers={outlier_count(df[column])}")
    corr = df[columns].corr().where(np.triu(np.ones((len(columns),) * 2, dtype=bool), k=1))
    top = corr.stack().abs().sort_values(ascending=False).head(3).index
    facts += [f"Strong pair: {a} vs {b} = {corr.loc[a, b]:.2f}" for a, b in top]
    return facts


def parse_args() -> argparse.Namespace:
    """Read the CSV path and output folder from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--out-dir", type=Path, default=Path("output/eda"))
    return parser.parse_args()


def main() -> None:
    """Run the full EDA and save the plots and facts."""
    args = parse_args()
    df = load_data(args.csv_path)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    print_overview(df)
    saved = [plot_distributions(df, args.out_dir), plot_correlation(df, args.out_dir)]
    saved += plot_top_categories(df, args.out_dir)
    facts = compute_facts(df)
    (args.out_dir / "eda_facts.txt").write_text("\n".join(facts), encoding="utf-8")
    print("\n=== Facts to help write your observations ===")
    print("\n".join(facts))
    print("\nSaved:", *[p.as_posix() for p in saved], sep="\n  ")


if __name__ == "__main__":
    main()
