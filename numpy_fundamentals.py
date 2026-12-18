"""W1D1: NumPy fundamentals - arrays, vectorised operations and CSV statistics."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def show_shapes() -> None:
    """Create 1D, 2D and 3D arrays and verify their shapes."""
    one_d = np.arange(4)
    two_d = np.arange(6).reshape(2, 3)
    three_d = np.arange(24).reshape(2, 3, 4)
    assert one_d.shape == (4,)
    assert two_d.shape == (2, 3)
    assert three_d.shape == (2, 3, 4)
    print("Shapes:", one_d.shape, two_d.shape, three_d.shape)


def show_operations() -> None:
    """Demonstrate broadcasting, vectorisation and matrix multiplication."""
    matrix = np.arange(6).reshape(2, 3)
    print("Broadcasting:\n", matrix + np.array([10, 20, 30]))
    print("Vectorised square:\n", matrix ** 2)
    print("Matrix product:\n", matrix @ matrix.T)


def csv_statistics(path: Path) -> None:
    """Print mean, sample std and correlation of the numeric CSV columns."""
    numeric = pd.read_csv(path).select_dtypes(include="number").dropna()
    values = numeric.to_numpy()
    print("Columns:", list(numeric.columns))
    print("Mean:", values.mean(axis=0).round(2))
    # ddof=1 gives the sample standard deviation.
    print("Std:", values.std(axis=0, ddof=1).round(2))
    print("Correlation:\n", np.corrcoef(values, rowvar=False).round(2))


def main() -> None:
    """Run all Day 1 tasks; the CSV path can be passed as an argument."""
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "aiml_student_performance.csv")
    show_shapes()
    show_operations()
    if not path.exists():
        sys.exit(f"CSV not found: {path}")
    csv_statistics(path)


if __name__ == "__main__":
    main()
