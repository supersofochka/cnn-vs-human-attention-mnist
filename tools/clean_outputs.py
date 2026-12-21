"""Keep only the outputs of selected notebook cells before committing.

A code cell keeps its outputs only if its first line is the marker ``# [show-output]``.
All other cells are cleared. In the kept cells, warnings printed to stderr are removed.

Usage (from the repository root):
    python tools/clean_outputs.py notebooks/*.ipynb
"""
import sys

import nbformat

MARKER = "# [show-output]"


def clean(path):
    nb = nbformat.read(path, as_version=4)
    kept = 0
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        cell.execution_count = None
        first_line = cell.source.splitlines()[0].strip() if cell.source else ""
        if first_line == MARKER:
            # Keep figures, tables and printed results, drop warnings
            cell.outputs = [o for o in cell.outputs
                            if not (o.output_type == "stream" and o.get("name") == "stderr")]
            for o in cell.outputs:
                if "execution_count" in o:
                    o.execution_count = None
            kept += 1
        else:
            cell.outputs = []
        cell.metadata.pop("outputId", None)
        cell.metadata.pop("executionInfo", None)
    # Colab widget state is not rendered on GitHub and can break the preview
    nb.metadata.pop("widgets", None)
    nbformat.write(nb, path)
    print(f"{path}: outputs kept in {kept} cell(s)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        clean(p)
