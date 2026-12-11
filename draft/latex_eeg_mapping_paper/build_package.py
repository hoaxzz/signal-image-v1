"""Collect archived CSVs, generate LaTeX tables, and package the manuscript.

Run from the original repository to refresh data; in the ZIP, run using the
bundled data. Standard library only. No model training is performed.
"""
from pathlib import Path
import csv
import hashlib
import json
import shutil
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DATA = HERE / "data"
TABLES = HERE / "tables"
MAPPINGS = [
    ("01_hilbert_rgba_png", "Hilbert"),
    ("02_square_spiral_rgba_png", "Square spiral"),
    ("03_morton_z_order_rgba_png", "Morton"),
    ("04_raster_rgba_png", "Raster"),
    ("05_fermat_spiral_rgba_png", "Fermat-labeled"),
    ("06_vogel_golden_spiral_rgba_png", "Vogel"),
]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def number(row, key):
    return f"{float(row[key]):.4f}"


def table(filename, caption, label, columns, header, rows):
    text = (
        "\\begin{table}[htbp]\n\\centering\\small\n"
        "\\setlength{\\tabcolsep}{4pt}\n"
        f"\\caption{{{caption}}}\\label{{{label}}}\n"
        f"\\begin{{tabular}}{{{columns}}}\\toprule\n"
        + header + r" \\" + "\n\\midrule\n"
        + "\n".join(" & ".join(row) + r" \\" for row in rows)
        + "\n\\bottomrule\\end{tabular}\n\\end{table}\n"
    )
    (TABLES / filename).write_text(text, encoding="utf-8")


def main():
    DATA.mkdir(exist_ok=True)
    TABLES.mkdir(exist_ok=True)
    manifest = []
    source = ROOT / "draft" / "kaggle_mini_dncnn_2d_image"
    if source.exists():
        def collect(path, name):
            target = DATA / name
            shutil.copy2(path, target)
            manifest.append({
                "source": path.relative_to(ROOT).as_posix(),
                "bundled": target.relative_to(HERE).as_posix(),
                "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            })
        for folder, _ in MAPPINGS:
            candidates = list((source / folder).glob("kaggle_100ep_results/*/ringkasan*.csv"))
            assert len(candidates) == 1, (folder, candidates)
            collect(candidates[0], folder[:2] + "_summary.csv")
            for artifact in ("eog", "emg"):
                paths = list((source / folder).glob(f"kaggle_100ep_results/*/hasil_test_{artifact}_*.csv"))
                assert len(paths) == 1, paths
                collect(paths[0], folder[:2] + "_" + artifact + ".csv")
        collect(ROOT / "paper sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv", "local_comparators.csv")
        collect(ROOT / "draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv", "reference.csv")
        (HERE / "source_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    mapping_rows = []
    snr_rows = []
    for folder, name in MAPPINGS:
        summaries = read_csv(DATA / (folder[:2] + "_summary.csv"))
        for row in summaries:
            artifact = row["Kontaminasi"].split()[0]
            mapping_rows.append([name, artifact] + [
                number(row, k) for k in ("Mean_RRMSE_t", "Mean_RRMSE_s", "Mean_CC_Denoised", "Mean_Delta_SNR_dB")
            ])
            detail = read_csv(DATA / (folder[:2] + "_" + artifact.lower() + ".csv"))
            assert len(detail) == 10
            assert sorted(float(r["SNR_Input_dB"]) for r in detail) == list(range(-7, 3))
            for summary_key, detail_key in [
                ("Mean_RRMSE_t", "RRMSE_t_Denoised"),
                ("Mean_RRMSE_s", "RRMSE_s_Denoised"),
                ("Mean_CC_Denoised", "CC_Denoised"),
                ("Mean_Delta_SNR_dB", "Delta_SNR_dB"),
            ]:
                mean = sum(float(r[detail_key]) for r in detail) / 10
                assert abs(mean - float(row[summary_key])) < 1e-9, (folder, summary_key)
            for r in detail:
                snr_rows.append([name, artifact, str(int(float(r["SNR_Input_dB"])))] + [
                    number(r, k) for k in ("RRMSE_t_Denoised", "RRMSE_s_Denoised", "CC_Denoised", "Delta_SNR_dB")
                ])
    table("mappings.tex",
          "Archived Mini-DnCNN mapping results, averaged over ten SNR conditions. All models have 38,049 parameters. Spectral error uses FFT magnitude. No across-seed uncertainty is available.",
          "tab:mappings", "llrrrr",
          r"Mapping & Artifact & RRMSE$_t$ & RRMSE$_{s,\mathrm{mag}}$ & CC & $\Delta$SNR (dB)", mapping_rows)
    rows = []
    for r in read_csv(DATA / "local_comparators.csv"):
        model = "STFT-UNet" if "STFT" in r["Model"].upper() else r["Model"]
        rows.append([model, r["Artefak"], f'{int(float(r["Parameter"])):,}',
                     number(r, "RRMSE_t"), number(r, "RRMSE_s"), number(r, "CC"), number(r, "Delta_SNR_dB")])
    table("local_comparators.tex", "Local adapted comparators; these are not original-paper scores. Different architectures and objectives prevent a representation-only interpretation.",
          "tab:local", "llrrrrr", r"Model & Artifact & Parameters & RRMSE$_t$ & RRMSE$_{s,\mathrm{mag}}$ & CC & $\Delta$SNR", rows)
    rows = [[r["Model"], r["Artifact"]] + [number(r, k) for k in ("RRMSE_t", "RRMSE_s_PSD", "CC", "Delta_SNR_dB")]
            for r in read_csv(DATA / "reference.csv")]
    table("reference.tex", "Separate EEGdenoiseNet-style reference suite (one run). PSD-based spectral error and different SNR mixing prevent direct comparison with Tables~\\ref{tab:mappings} and~\\ref{tab:local}.",
          "tab:reference", "llrrrr", r"Model & Artifact & RRMSE$_t$ & RRMSE$_{s,\mathrm{PSD}}$ & CC & $\Delta$SNR", rows)
    header = r"Mapping & Artifact & SNR & RRMSE$_t$ & RRMSE$_{s,\mathrm{mag}}$ & CC & $\Delta$SNR"
    text = "\\small\n\\setlength{\\tabcolsep}{4pt}\n\\begin{longtable}{llrrrrr}\n"
    text += "\\caption{Per-SNR archived mapping results. SNR quantities are in dB.}\\label{tab:persnr}\\\\\n\\toprule\n"
    text += header + " \\\\\n\\midrule\n\\endfirsthead\n\\toprule\n" + header + " \\\\\n\\midrule\n\\endhead\n\\bottomrule\\endfoot\n"
    text += "\n".join(" & ".join(r) + r" \\" for r in snr_rows)
    text += "\n\\end{longtable}\n\\normalsize\n"
    (TABLES / "per_snr.tex").write_text(text, encoding="utf-8")
    # Validate source includes and bibliography keys without requiring TeX.
    import re
    manuscript = (HERE / "main.tex").read_text(encoding="utf-8")
    for include in re.findall(r"\\input\{([^}]+)\}", manuscript):
        assert (HERE / include).is_file(), include
    for image in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", manuscript):
        assert (HERE / image).is_file(), image
    bib = (HERE / "references.bib").read_text(encoding="utf-8")
    for keys in re.findall(r"\\citep?\{([^}]+)\}", manuscript):
        for key in keys.split(","):
            assert re.search(r"@\w+\{" + re.escape(key) + ",", bib), key
    archive = HERE.parent / "eeg_mapping_paper_overleaf.zip"
    allowed = {".tex", ".bib", ".csv", ".json", ".md", ".py", ".pdf", ".png"}
    files = [p for p in HERE.rglob("*") if p.is_file() and p.suffix in allowed and "__pycache__" not in p.parts]
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zipped:
        for path in sorted(files):
            zipped.write(path, path.relative_to(HERE))
    with zipfile.ZipFile(archive) as zipped:
        assert zipped.testzip() is None
        assert "main.tex" in zipped.namelist()
    print(f"Validated 12 mapping summaries against 120 SNR rows; {len(files)} files packaged.")
    print(f"ZIP: {archive}")


if __name__ == "__main__":
    main()
