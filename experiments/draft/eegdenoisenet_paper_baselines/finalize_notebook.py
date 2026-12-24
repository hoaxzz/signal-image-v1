import json
from pathlib import Path

notebook_path = Path(__file__).with_name("eegdenoisenet_four_paper_baselines.ipynb")
notebook = json.loads(notebook_path.read_text(encoding="utf-8"))

notebook["metadata"].setdefault("kaggle", {}).update(
    {
        "accelerator": "nvidiaTeslaT4",
        "isInternetEnabled": False,
        "dataset_sources": ["akipss/eegdenoisenet"],
    }
)

notebook["cells"].append(
    {
        "cell_type": "markdown",
        "id": "local_context",
        "metadata": {},
        "source": [
            "## Context against the project models (not a head-to-head comparison)\n",
            "\n",
            "The cells above re-run the four EEGdenoiseNet benchmark architectures on EEGdenoiseNet data. For context, the project’s currently reported best mappings are listed below; these are from a different local synthetic-data protocol and must not be ranked directly against this notebook’s output. In particular, this project evaluates 512-sample EMG, while the paper benchmark uses 1024 samples at 512 Hz, and the project’s `RRMSE_s` is FFT-magnitude based whereas the paper-style metric here is PSD based.\n",
            "\n",
            "| Local project model | EOG mapping (CC / ΔSNR) | EMG mapping (CC / ΔSNR) |\n",
            "| :--- | :--- | :--- |\n",
            "| Mini-DnCNN | Raster (0.8997 / +10.28 dB) | Raster (0.7966 / +7.43 dB) |\n",
            "| HilbertCAE | Raster (0.9110 / +10.81 dB) | Raster (0.8038 / +7.37 dB) |\n",
            "| PatchAttentionDenoiser | Raster (0.9093 / +10.76 dB) | Morton (0.8017 / +7.37 dB) |\n",
            "| IsoUNet | Raster (0.8703 / +9.27 dB) | Raster (0.7750 / +6.93 dB) |\n",
            "\n",
            "Source for these local numbers: `TABEL_HASIL_KESELURUHAN_RISET.md`. The EEGdenoiseNet paper does not publish a numerical table of overall RRMSE/CC scores by model; its reported benchmark comparisons are figures and qualitative rankings. This notebook’s output is a new replication, not a reproduction of the paper’s historical scores.\n",
        ],
    }
)

notebook_path.write_text(
    json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
    encoding="utf-8",
)
print(notebook_path)
