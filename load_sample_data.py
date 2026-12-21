"""W1D4 project task: load the sample dataset and print its structure."""
import sys
from pathlib import Path

import pandas as pd

DEFAULT_PATH = Path("data/sample_dataset.csv")


def load_sample(path: Path) -> pd.DataFrame:
    """Load the sample CSV, with a clear error if the file is missing."""
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return pd.read_csv(path)


def describe_sample(df: pd.DataFrame) -> None:
    """Print rows, columns, dtypes, a 5-row preview and missing values."""
    print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
    print(f"\nColumns: {list(df.columns)}")
    print(f"\nDtypes:\n{df.dtypes}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    print(f"\nMissing values:\n{df.isnull().sum()}")


def main() -> None:
    """Load the dataset given as an argument (default: data/sample_dataset.csv)."""
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    describe_sample(load_sample(path))


if __name__ == "__main__":
    main()
