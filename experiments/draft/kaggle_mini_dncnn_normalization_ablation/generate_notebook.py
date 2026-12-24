"""Build a standalone notebook and frozen core from the existing Hilbert notebook."""
import ast
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/mini_dncnn_hilbert_denoiser.ipynb"
NAMES = {"_rot", "_d2xy", "hilbert_indices", "MiniDnCNN", "compute_metrics",
         "compute_2d_image_loss", "get_dataset_dir", "load_splits"}


def main():
    nb = json.loads(OLD.read_text(encoding="utf-8"))
    chunks = []
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        text = "".join(cell["source"])
        for node in ast.parse(text).body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in NAMES:
                chunks.append(ast.get_source_segment(text, node))
    if len(chunks) != len(NAMES):
        raise RuntimeError("Missing or duplicate upstream definitions")
    imports = ("import os, math\nfrom pathlib import Path\nfrom functools import lru_cache\n"
               "import numpy as np\nimport torch\nimport torch.nn as nn\n"
               "import torch.nn.functional as F\n")
    core = imports + "\n\n".join(chunks) + "\n"
    (HERE / "legacy_core.py").write_text(core, encoding="utf-8")
    runner = (HERE / "experiment.py").read_text(encoding="utf-8")
    runner = runner.replace("from legacy_core import MiniDnCNN, compute_metrics, compute_2d_image_loss, hilbert_indices, load_splits", "")
    cells = [
        {"cell_type": "markdown", "metadata": {}, "source": [
            "# MiniDnCNN: bounded normalization screening\n",
            "12 predetermined runs: EOG/EMG × Hilbert/raster × none/zscore/robust. "
            "100 epochs each; seed 42 paired. No guarantee of improvement. "
            "Selection uses validation RMSE in input-dataset units; all runs are tested only after selection is frozen. "
            "See embedded source for complete protocol. No pip installation required.\n"]},
        {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
         "source": (core + "\n" + runner).splitlines(keepends=True)}]
    notebook = {"nbformat": 4, "nbformat_minor": 5, "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
        "cells": [dict(cell, id=f"cell-{i}") for i, cell in enumerate(cells)]}
    (HERE / "normalization_ablation.ipynb").write_text(json.dumps(notebook, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
