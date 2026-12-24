"""Audit all six originals and generate the self-contained notebook (stdlib only)."""
import ast
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "kaggle_mini_dncnn"
NAMES = ("hilbert", "square_spiral", "morton", "raster", "fermat", "vogel")
SLUG = "mini-dncnn-six-mapping-normalized"
TITLE = "Mini DnCNN Six Mapping Normalized"


def audit_and_extract():
    files = sorted(p for p in SOURCE.glob("*/*.ipynb")
                   if p.parent.name[:2].isdigit() and p.name != "mini_dncnn_morton_denoiser.ipynb")
    if len(files) != 6:
        raise RuntimeError(f"Expected six primary notebooks, got {files}")
    records, sections, parity = [], [], {}
    for name, path in zip(NAMES, files):
        notebook = json.loads(path.read_text(encoding="utf-8"))
        code = "\n\n".join("".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "code")
        tree = ast.parse(code)
        definitions = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        common = ("MiniDnCNN", "compute_metrics", "compute_2d_image_loss", "load_splits")
        fingerprints = {k: hashlib.sha256(ast.dump(definitions[k], include_attributes=False).encode()).hexdigest() for k in common}
        executable_model = ast.parse(ast.unparse(definitions["MiniDnCNN"]))
        for node in ast.walk(executable_model):
            if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and ast.get_docstring(node):
                node.body.pop(0)
        fingerprints["MiniDnCNN_without_docstrings"] = hashlib.sha256(
            ast.dump(executable_model, include_attributes=False).encode()).hexdigest()
        parity[name] = fingerprints
        selected = ("_rot", "_d2xy", "hilbert_indices") if name == "hilbert" else (
            ("_morton_d2xy", "mapping_indices") if name == "morton" else ("mapping_indices",))
        chunks = []
        for key in selected:
            node = definitions[key]
            text = ast.unparse(node)
            if key == "mapping_indices":
                text = text.replace("def mapping_indices(", f"def {name}_indices(")
            chunks.append(text)
        sections.append("\n\n".join(chunks))
        records.append(dict(mapping=name, source=str(path.relative_to(SOURCE)),
                            sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                            cells=len(notebook["cells"]), definitions=list(definitions),
                            common_ast_sha256=fingerprints))
    # Preserve executable source definitions, not the approximate prose architecture.
    first = json.loads(files[0].read_text(encoding="utf-8"))
    tree = ast.parse("\n\n".join("".join(c["source"]) for c in first["cells"] if c["cell_type"] == "code"))
    definitions = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    sections.extend(ast.unparse(definitions[k]) for k in ("MiniDnCNN", "compute_metrics", "compute_2d_image_loss"))
    header = "from functools import lru_cache\nimport math\nimport numpy as np\nimport torch\nimport torch.nn as nn\nimport torch.nn.functional as F\n\n"
    (HERE / "source_core.py").write_text(header + "\n\n".join(sections) + "\n", encoding="utf-8")
    report = dict(notebooks=records, common_definitions_identical={
        key: len({p[key] for p in parity.values()}) == 1 for key in parity["hilbert"]},
        supporting_files=[str(p.relative_to(SOURCE)) for p in sorted(SOURCE.rglob("*")) if p.is_file()])
    (HERE / "source_audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")


def generate():
    audit_and_extract()
    cells = []

    def add(kind, text):
        cell = dict(cell_type=kind, metadata={}, source=text.splitlines(keepends=True),
                    id=f"cell-{len(cells):02d}")
        if kind == "code":
            cell.update(execution_count=None, outputs=[])
        cells.append(cell)

    add("markdown", "# " + TITLE + "\n\n" + (HERE / "README.md").read_text(encoding="utf-8"))
    add("markdown", "## 1. Definisi sumber: enam koordinat, arsitektur, metrik dan loss\nDiekstrak dari enam notebook primer; tidak membutuhkan file lokal saat dijalankan.")
    add("code", (HERE / "source_core.py").read_text(encoding="utf-8"))
    experiment = (HERE / "experiment.py").read_text(encoding="utf-8")
    experiment = experiment.replace("from source_core import *  # noqa: F403\n", "")
    for section in experiment.split("# %% "):
        if section.strip():
            lines = section.splitlines()
            if section is not experiment and lines[0].startswith("SECTION:"):
                add("markdown", "## " + lines.pop(0).removeprefix("SECTION:"))
            add("code", "\n".join(lines) + "\n")
    add("markdown", "## Jalankan pemeriksaan sintetis sebelum eksperimen")
    test_source = (HERE / "synthetic_checks.py").read_text(encoding="utf-8").replace("from experiment import *  # noqa: F403\n", "")
    add("code", test_source + "\nrun_synthetic_checks()\n")
    add("markdown", "## Jalankan 12 eksperimen yang sudah ditentukan\nSel ini menjalankan training sungguhan. Ubah CONFIG terlebih dahulu bila diperlukan. Tidak ada pemilihan berdasarkan test.")
    add("code", "run_all(CONFIG)\n")
    notebook = dict(cells=cells, metadata=dict(
        kernelspec=dict(display_name="Python 3", language="python", name="python3"),
        language_info=dict(name="python", version="3.11"),
        title=TITLE), nbformat=4, nbformat_minor=5)
    (HERE / f"{SLUG}.ipynb").write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated {SLUG}.ipynb; {len(cells)} organized cells")


if __name__ == "__main__":
    generate()
