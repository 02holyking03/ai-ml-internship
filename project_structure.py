"""W1D2 project task: print the top-level folder structure of a project."""
import sys
from pathlib import Path

SKIPPED = {"venv", ".venv", "__pycache__", "output"}


def visible_items(folder: Path) -> list[Path]:
    """Return sorted non-hidden items, skipping virtual environments and caches."""
    items = (p for p in folder.iterdir() if not p.name.startswith("."))
    return sorted(p for p in items if p.name not in SKIPPED)


def describe_folder(path: Path) -> str:
    """Return one line describing a folder (with file count) or a file."""
    if path.is_dir():
        return f"[dir]  {path.name}/  ({len(visible_items(path))} items)"
    return f"[file] {path.name}"


def main() -> None:
    """Print the structure of the folder given as an argument (default: current)."""
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    print(f"=== Project Structure: {root.resolve().name} ===")
    for item in visible_items(root):
        print(describe_folder(item))


if __name__ == "__main__":
    main()
