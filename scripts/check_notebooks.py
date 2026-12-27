"""Check notebook JSON and execute code cells top to bottom in isolated namespaces.

This is a sequential Python execution check, not a Jupyter kernel/rendering test.
"""

import ast
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import warnings

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    paths = sorted((ROOT / "notebooks").glob("*.ipynb"))
    if not paths:
        raise RuntimeError("No notebooks found")
    total = 0
    for path in paths:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        assert notebook["nbformat"] == 4
        ids = set()
        namespace = {"__name__": "__main__"}
        count = 0
        with tempfile.TemporaryDirectory() as directory:
            previous = Path.cwd()
            try:
                os.chdir(directory)
                with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()):
                    warnings.simplefilter("error", FutureWarning)
                    warnings.simplefilter("error", DeprecationWarning)
                    for index, cell in enumerate(notebook["cells"], start=1):
                        cell_id = cell.get("id")
                        if not cell_id or cell_id in ids:
                            raise ValueError(f"{path.name}: missing or duplicate cell ID")
                        ids.add(cell_id)
                        if cell["cell_type"] != "code":
                            continue
                        source = "".join(cell["source"])
                        if not source.strip():
                            raise ValueError(f"{path.name}: empty code cell")
                        label = f"{path.name}:cell-{index}"
                        tree = ast.parse(source, filename=label)
                        exec(compile(tree, label, "exec"), namespace)
                        count += 1
            finally:
                os.chdir(previous)
        total += count
        print(f"{path.name}: {count} code cells passed")
    print(f"Sequential notebook execution passed: {total} code cells.")


if __name__ == "__main__":
    main()
