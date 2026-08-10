from __future__ import annotations

import argparse
import builtins
import json
import os
import traceback
from pathlib import Path
from pprint import pprint


def display(value) -> None:
    pprint(value)


def execute_notebook(notebook_path: Path) -> None:
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    project_root = notebook_path.resolve().parents[1]
    os.environ.setdefault("MPLCONFIGDIR", str(project_root / ".mplconfig"))
    namespace = {
        "__name__": "__main__",
        "__file__": str(notebook_path),
        "display": display,
        "print": builtins.print,
    }

    original_cwd = Path.cwd()
    notebook_dir = notebook_path.parent.resolve()

    try:
        os.chdir(notebook_dir)
        for index, cell in enumerate(notebook["cells"]):
            if cell["cell_type"] != "code":
                continue
            source = "".join(cell.get("source", []))
            if not source.strip():
                continue
            try:
                exec(compile(source, f"{notebook_path}::cell_{index}", "exec"), namespace)
            except Exception as exc:
                traceback.print_exc()
                raise RuntimeError(
                    f"Notebook execution failed at code cell {index}: {exc}"
                ) from exc
    finally:
        os.chdir(original_cwd)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Execute a notebook sequentially as Python code.")
    parser.add_argument("notebook", type=Path)
    execute_notebook(parser.parse_args().notebook.resolve())
