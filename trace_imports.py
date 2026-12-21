"""W1D3 project task: find which project files import the key data/ML libraries."""
import ast
from pathlib import Path

PACKAGES = ["numpy", "pandas", "torch", "sklearn", "transformers", "langchain", "chromadb"]
SKIPPED_FOLDERS = {"venv", ".venv", ".git", "__pycache__"}


def imported_packages(path: Path) -> set[str]:
    """Return the top-level package names imported by one Python file."""
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module.split(".")[0])
    return names


def project_files(root: Path) -> list[Path]:
    """List the project's Python files, skipping virtual environments."""
    return [p for p in root.rglob("*.py") if not SKIPPED_FOLDERS & set(p.parts)]


def main() -> None:
    """Print which files use each key package."""
    files = {path: imported_packages(path) for path in project_files(Path("."))}
    for package in PACKAGES:
        users = sorted(p.name for p, names in files.items() if package in names)
        if users:
            print(f"{package} used in {len(users)} files: {', '.join(users)}")


if __name__ == "__main__":
    main()
