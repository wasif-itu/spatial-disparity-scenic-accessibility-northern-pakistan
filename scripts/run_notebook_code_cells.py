import json
import sys
from pathlib import Path


DEFAULT_NOTEBOOK_PATH = Path("notebooks/final_spi_ai_submission.ipynb")


def main() -> None:
    notebook_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_NOTEBOOK_PATH
    nb = json.loads(notebook_path.read_text(encoding="utf-8"))
    ns: dict[str, object] = {"__name__": "__main__"}

    for idx, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        source = "".join(cell.get("source", []))
        print(f"\n--- Running code cell {idx} ---")
        exec(compile(source, f"{notebook_path.name}#cell{idx}", "exec"), ns)


if __name__ == "__main__":
    main()
