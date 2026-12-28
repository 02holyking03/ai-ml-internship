"""W1D5: build a one-page dashboard (charts + summary table) from the sample dataset."""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save to a file; no window needed
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REQUIRED = ["State", "literacy_rate", "Population", "Households_with_Internet"]


def load_sample(path: Path) -> pd.DataFrame:
    """Load the sample CSV and check that the columns the dashboard needs exist."""
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return df


def state_summary(df: pd.DataFrame, min_districts: int) -> pd.DataFrame:
    """Mean literacy and district count per state, keeping states with enough districts."""
    summary = df.groupby("State").agg(
        districts=("State", "size"), mean_literacy=("literacy_rate", "mean"),
        total_population=("Population", "sum"))
    summary = summary[summary["districts"] >= min_districts]
    return summary.sort_values("mean_literacy", ascending=False).round(1)


def build_dashboard(df: pd.DataFrame, summary: pd.DataFrame, out_path: Path) -> None:
    """Draw four panels on one figure and save it as an image."""
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    top = summary.head(10).sort_values("mean_literacy")
    axes[0, 0].barh(top.index, top["mean_literacy"], color="#2a7f62")
    axes[0, 0].set_title("Top states by mean literacy rate (%)")
    sns.histplot(df["literacy_rate"], bins=25, ax=axes[0, 1], color="#3b6ea5")
    axes[0, 1].axvline(df["literacy_rate"].mean(), color="red", linestyle="--", label="mean")
    axes[0, 1].set_title("Distribution of literacy rate")
    axes[0, 1].legend()
    sns.scatterplot(data=df, x="Population", y="Households_with_Internet", ax=axes[1, 0], alpha=0.6)
    axes[1, 0].set(xscale="log", yscale="log", title="Population vs internet households (log scale)")
    busiest = df["State"].value_counts().head(8).index
    sns.boxplot(data=df[df["State"].isin(busiest)], y="State", x="literacy_rate", ax=axes[1, 1])
    axes[1, 1].set_title("Literacy rate by state (8 states with most districts)")
    fig.suptitle("Week 1 output: Indian district dashboard", fontsize=16)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=130)
    plt.close(fig)


def print_facts(df: pd.DataFrame, summary: pd.DataFrame) -> None:
    """Print facts that help you write 3 observations about the dashboard."""
    corr = df["Population"].corr(df["Households_with_Internet"])
    print(f"Districts: {len(df)} | mean literacy: {df['literacy_rate'].mean():.1f}% "
          f"| median: {df['literacy_rate'].median():.1f}%")
    print(f"Highest state mean literacy: {summary.index[0]} ({summary['mean_literacy'].iloc[0]}%)")
    print(f"Lowest state mean literacy:  {summary.index[-1]} ({summary['mean_literacy'].iloc[-1]}%)")
    print(f"Population vs internet households correlation: {corr:.2f}")


def parse_args() -> argparse.Namespace:
    """Read paths and the minimum district count from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, nargs="?", default=Path("data/sample_dataset.csv"))
    parser.add_argument("--out", type=Path, default=Path("docs/week1_output.png"))
    parser.add_argument("--min-districts", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    """Load the data, print the summary table and facts, and save the dashboard."""
    args = parse_args()
    df = load_sample(args.csv_path)
    summary = state_summary(df, args.min_districts)
    print("=== State summary (top 10) ===\n", summary.head(10).to_string())
    print()
    print_facts(df, summary)
    build_dashboard(df, summary, args.out)
    print("\nDashboard saved:", args.out.as_posix())


if __name__ == "__main__":
    main()
