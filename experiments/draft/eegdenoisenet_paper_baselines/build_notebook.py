from __future__ import annotations

import json
from pathlib import Path


OUT = Path(__file__).with_name("eegdenoisenet_four_paper_baselines.ipynb")


def markdown(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": text.splitlines(keepends=True),
    }


def code(text: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": text.splitlines(keepends=True),
    }


cells = [
    markdown("""# EEGdenoiseNet: baseline paper models

This notebook reimplements the four supervised baselines from Zhang et al., “EEGdenoiseNet: A benchmark dataset for deep learning solutions of EEG denoising,” *Journal of Neural Engineering* 18 (2021), DOI [10.1088/1741-2552/ac2bf8](https://doi.org/10.1088/1741-2552/ac2bf8):

1. Fully connected network (FCNN)
2. Simple 1D CNN
3. Multi-scale residual Complex CNN
4. One-unit LSTM (RNN)

The architectures and core preprocessing follow the paper and the authors’ public TensorFlow code, reimplemented in PyTorch so they can run alongside the project’s PyTorch experiments. This is a fresh replication, **not** the paper’s original trained weights or its plotted results.

## Kaggle setup

- Add the Kaggle input dataset **`akipss/eegdenoisenet`** (this mirror contains the official `.npy` arrays, including the 512-Hz EEG/EMG pair needed for the paper’s EMG experiment).
- Select a GPU accelerator.
- Default settings run both artifact types and all four models with the paper’s epoch schedule, one seed/run. Set `RUN_MODELS` / `RUN_ARTIFACTS` to a smaller subset for a smoke test.
- EMG is length **1024 at 512 Hz**, as in the paper. It is deliberately not cropped to the project’s 512-sample 2D input.

The paper used ten independent training runs. This notebook defaults to one run for practical Kaggle runtime; use `N_RUNS=10` for the full repeated-run protocol if runtime permits.
"""),
    code("""from __future__ import annotations

import gc
import json
import math
import random
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

SEED = 42
RUN_ARTIFACTS = ["EOG", "EMG"]
RUN_MODELS = ["FCNN", "SimpleCNN", "ComplexCNN", "LSTM"]
N_RUNS = 1
COMBIN_NUM = 10
BATCH_SIZE = 40
MAX_TRAIN_EXAMPLES = None  # None = full paper-sized training split; set e.g. 1024 only for a smoke test
SNR_LEVELS = np.arange(-7, 3, dtype=np.int32)

PAPER_EPOCHS = {
    "EOG": {"FCNN": 60, "SimpleCNN": 40, "ComplexCNN": 40, "LSTM": 100},
    "EMG": {"FCNN": 60, "SimpleCNN": 10, "ComplexCNN": 10, "LSTM": 60},
}

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
OUT_DIR = Path("/kaggle/working/eegdenoisenet_paper_baselines")
OUT_DIR.mkdir(parents=True, exist_ok=True)
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

print("Device:", DEVICE, torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")
print("Artifacts:", RUN_ARTIFACTS, "| models:", RUN_MODELS, "| runs:", N_RUNS)
print("Output directory:", OUT_DIR)
"""),
    markdown("""## Dataset lookup and checks

The official repository names the files `EEG_all_epochs.npy`, `EOG_all_epochs.npy`, `EEG_all_epochs_512hz.npy`, and `EMG_all_epochs_512hz.npy`. The Kaggle dataset attached in the setup section may nest these files several directories deep; this cell finds them recursively and checks the expected sample length.

Paper source code splits randomized source epochs 80/10/10. EMG uses the 512-Hz clean EEG file and reuses clean epochs to match the larger EMG pool before splitting, matching the source generator.
"""),
    code("""def locate_npy(filename: str) -> Path:
    roots = [Path("/kaggle/input"), Path.cwd()]
    for root in roots:
        if root.exists():
            hits = list(root.rglob(filename))
            if hits:
                hits.sort(key=lambda p: (p.parent.name.lower() != "data", len(p.parts), str(p).lower()))
                return hits[0]
    raise FileNotFoundError(
        f"Missing {filename}. Add Kaggle dataset akipss/eegdenoisenet as a notebook input."
    )


def load_epochs(path: Path) -> np.ndarray:
    x = np.asarray(np.load(path, allow_pickle=False), dtype=np.float32)
    x = np.squeeze(x)
    if x.ndim != 2:
        raise ValueError(f"Expected 2D epochs x time in {path}, got {x.shape}")
    # Some exported copies store time x epochs; transpose only when shape makes that clear.
    if x.shape[0] in (512, 1024) and x.shape[1] not in (512, 1024):
        x = x.T
    return np.ascontiguousarray(x, dtype=np.float32)


def source_file_names(artifact: str) -> tuple[str, str, int, int]:
    if artifact == "EOG":
        return "EEG_all_epochs.npy", "EOG_all_epochs.npy", 512, 256
    if artifact == "EMG":
        return "EEG_all_epochs_512hz.npy", "EMG_all_epochs_512hz.npy", 1024, 512
    raise ValueError(f"Unknown artifact: {artifact}")


def standardize_source_segments(x: np.ndarray) -> np.ndarray:
    # Paper source preprocessing: center every source segment and divide by its standard deviation.
    x = np.asarray(x, dtype=np.float32)
    x = x - x.mean(axis=1, keepdims=True)
    return x / (x.std(axis=1, keepdims=True) + 1e-8)


def prepare_source_split(artifact: str, seed: int) -> tuple[dict, int]:
    eeg_name, artifact_name, expected_len, _ = source_file_names(artifact)
    eeg_path, art_path = locate_npy(eeg_name), locate_npy(artifact_name)
    eeg = standardize_source_segments(load_epochs(eeg_path))
    noise = standardize_source_segments(load_epochs(art_path))
    if eeg.shape[1] != expected_len or noise.shape[1] != expected_len:
        raise ValueError(
            f"{artifact} expects {expected_len} samples/segment; got EEG {eeg.shape}, artifact {noise.shape}. "
            "For EMG, attach the dataset containing the 512-Hz arrays."
        )

    rng = np.random.default_rng(seed)
    eeg = eeg[rng.permutation(len(eeg))]
    noise = noise[rng.permutation(len(noise))]
    if artifact == "EOG":
        eeg = eeg[:len(noise)]
    else:
        # Match official preparation: reuse clean EEG epochs before the 80/10/10 split.
        reuse = len(noise) - len(eeg)
        if reuse > 0:
            eeg = np.concatenate([eeg[:reuse], eeg], axis=0)
        eeg = eeg[:len(noise)]

    n_pairs = len(eeg)
    n_train = round(0.8 * n_pairs)
    n_val = round((n_pairs - n_train) / 2)
    split = {
        "train_eeg": eeg[:n_train],
        "train_noise": noise[:n_train],
        "val_eeg": eeg[n_train:n_train + n_val],
        "val_noise": noise[n_train:n_train + n_val],
        "test_eeg": eeg[n_train + n_val:],
        "test_noise": noise[n_train + n_val:],
        "eeg_path": str(eeg_path),
        "artifact_path": str(art_path),
    }
    return split, expected_len


for _artifact in RUN_ARTIFACTS:
    _split, _length = prepare_source_split(_artifact, SEED)
    print(
        f"{_artifact}: T={_length}; source pairs "
        f"train/val/test={len(_split['train_eeg'])}/{len(_split['val_eeg'])}/{len(_split['test_eeg'])}; "
        f"files={Path(_split['eeg_path']).name}, {Path(_split['artifact_path']).name}"
    )
"""),
    markdown("""## Four paper benchmark architectures

The model definitions below use the published network shapes. The Complex CNN has three parallel branches (kernel sizes 3, 5, and 7), each with two residual blocks. Every model receives a normalized noisy 1D segment and predicts the normalized clean segment directly.
"""),
    code("""class FCNN(nn.Module):
    def __init__(self, length: int):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length),
        )

    def forward(self, x):
        return self.net(x.squeeze(1))


class SimpleCNN(nn.Module):
    def __init__(self, length: int):
        super().__init__()
        blocks, in_ch = [], 1
        for _ in range(4):
            blocks.extend([
                nn.Conv1d(in_ch, 64, kernel_size=3, stride=1, padding=1),
                nn.BatchNorm1d(64), nn.ReLU(), nn.Dropout(0.3),
            ])
            in_ch = 64
        self.features = nn.Sequential(*blocks)
        self.head = nn.Linear(64 * length, length)

    def forward(self, x):
        return self.head(self.features(x).flatten(1))


class ResBasicBlock(nn.Module):
    def __init__(self, kernel_size: int):
        super().__init__()
        pad = kernel_size // 2
        self.block = nn.Sequential(
            nn.Conv1d(32, 32, kernel_size, padding=pad),
            nn.BatchNorm1d(32), nn.ReLU(),
            nn.Conv1d(32, 16, kernel_size, padding=pad),
            nn.BatchNorm1d(16), nn.ReLU(),
            nn.Conv1d(16, 32, kernel_size, padding=pad),
            nn.BatchNorm1d(32), nn.ReLU(),
        )

    def forward(self, x):
        return self.block(x) + x


class ComplexCNN(nn.Module):
    def __init__(self, length: int):
        super().__init__()
        self.stem = nn.Sequential(
            nn.Conv1d(1, 32, kernel_size=5, padding=2),
            nn.BatchNorm1d(32), nn.ReLU(),
        )
        self.branch3 = nn.Sequential(ResBasicBlock(3), ResBasicBlock(3))
        self.branch5 = nn.Sequential(ResBasicBlock(5), ResBasicBlock(5))
        self.branch7 = nn.Sequential(ResBasicBlock(7), ResBasicBlock(7))
        self.project = nn.Sequential(
            nn.Conv1d(96, 32, kernel_size=1),
            nn.BatchNorm1d(32), nn.ReLU(),
        )
        self.head = nn.Linear(32 * length, length)

    def forward(self, x):
        z = self.stem(x)
        z = torch.cat([self.branch3(z), self.branch5(z), self.branch7(z)], dim=1)
        return self.head(self.project(z).flatten(1))


class PaperLSTM(nn.Module):
    def __init__(self, length: int):
        super().__init__()
        self.lstm = nn.LSTM(input_size=1, hidden_size=1, batch_first=True)
        self.head = nn.Sequential(
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length),
        )

    def forward(self, x):
        sequence, _ = self.lstm(x.transpose(1, 2))
        return self.head(sequence.flatten(1))


MODEL_BUILDERS = {
    "FCNN": FCNN,
    "SimpleCNN": SimpleCNN,
    "ComplexCNN": ComplexCNN,
    "LSTM": PaperLSTM,
}

for _name, _builder in MODEL_BUILDERS.items():
    _length = 512
    _model = _builder(_length)
    _params = sum(p.numel() for p in _model.parameters())
    assert _model(torch.zeros(2, 1, _length)).shape == (2, _length)
    print(f"{_name}: {_params:,} parameters; input/output length {_length}")
    del _model
"""),
    markdown("""## Mixing, normalization, and metrics

This section follows the authors’ released data-preparation convention. The SNR scaling formula in that code uses `10**(SNR_dB/10)` directly as an RMS ratio (not the usual square-root conversion from a power ratio); the notebook preserves that convention for fidelity and labels the SNR as nominal.
"""),
    code("""def rms_rows(x: np.ndarray) -> np.ndarray:
    return np.sqrt(np.mean(np.square(x, dtype=np.float64), axis=1)).astype(np.float32)


def mix_and_normalize(eeg: np.ndarray, noise: np.ndarray, snr_db: np.ndarray):
    eeg = np.asarray(eeg, dtype=np.float32)
    noise = np.asarray(noise, dtype=np.float32)
    snr_db = np.asarray(snr_db, dtype=np.float32).reshape(-1)
    coeff = rms_rows(eeg) / (rms_rows(noise) * np.power(10.0, 0.1 * snr_db) + 1e-12)
    noisy = eeg + noise * coeff[:, None]
    scale = noisy.std(axis=1).astype(np.float32) + 1e-8
    return noisy / scale[:, None], eeg / scale[:, None], scale


def make_training_data(split: dict, seed: int):
    rng = np.random.default_rng(seed)
    xs, ys = [], []
    for _ in range(COMBIN_NUM):
        eeg = split["train_eeg"][rng.permutation(len(split["train_eeg"]))]
        noise = split["train_noise"][rng.permutation(len(split["train_noise"]))]
        snr = rng.uniform(-7.0, 2.0, size=len(eeg)).astype(np.float32)
        x, y, _ = mix_and_normalize(eeg, noise, snr)
        xs.append(x)
        ys.append(y)
    x_train, y_train = np.concatenate(xs), np.concatenate(ys)
    if MAX_TRAIN_EXAMPLES is not None:
        x_train, y_train = x_train[:MAX_TRAIN_EXAMPLES], y_train[:MAX_TRAIN_EXAMPLES]
    return np.ascontiguousarray(x_train), np.ascontiguousarray(y_train)


def make_fixed_snr_sets(eeg: np.ndarray, noise: np.ndarray):
    result = {}
    for snr in SNR_LEVELS:
        x_norm, y_norm, scale = mix_and_normalize(
            eeg, noise, np.full(len(eeg), float(snr), dtype=np.float32)
        )
        result[int(snr)] = (x_norm, y_norm, scale, eeg.copy())
    return result


def compute_metrics(clean: np.ndarray, estimate: np.ndarray, fs: int):
    clean = np.asarray(clean, dtype=np.float64)
    estimate = np.asarray(estimate, dtype=np.float64)
    diff = estimate - clean
    rms_clean = np.sqrt(np.mean(clean ** 2, axis=1)) + 1e-12
    rrmse_t = np.sqrt(np.mean(diff ** 2, axis=1)) / rms_clean

    # Paper metric: normalized PSD error over 0-120 Hz.
    freq = np.fft.rfftfreq(clean.shape[1], d=1.0 / fs)
    use = freq <= 120.0
    psd_clean = np.abs(np.fft.rfft(clean, axis=1)) ** 2 / clean.shape[1]
    psd_est = np.abs(np.fft.rfft(estimate, axis=1)) ** 2 / estimate.shape[1]
    psd_norm = np.sqrt(np.mean(psd_clean[:, use] ** 2, axis=1)) + 1e-12
    rrmse_s_psd = np.sqrt(np.mean((psd_est[:, use] - psd_clean[:, use]) ** 2, axis=1)) / psd_norm

    clean_centered = clean - clean.mean(axis=1, keepdims=True)
    est_centered = estimate - estimate.mean(axis=1, keepdims=True)
    cc = np.sum(clean_centered * est_centered, axis=1) / (
        np.linalg.norm(clean_centered, axis=1) * np.linalg.norm(est_centered, axis=1) + 1e-12
    )
    snr_out = 20.0 * np.log10(
        (np.linalg.norm(clean, axis=1) + 1e-12) / (np.linalg.norm(diff, axis=1) + 1e-12)
    )
    rmse = float(np.sqrt(np.mean(diff ** 2)))
    return {
        "RMSE": rmse,
        "RRMSE_t": float(rrmse_t.mean()),
        "RRMSE_s_PSD": float(rrmse_s_psd.mean()),
        "CC": float(cc.mean()),
        "SNR_out_dB": float(snr_out.mean()),
    }
"""),
    markdown("""## Train all model/artifact combinations

Training uses MSE, Adam (`lr=5e-5`, `betas=(0.5, 0.9)`, `eps=1e-8`), and the paper’s epoch schedule. The lowest validation MSE in the final 20% of epochs chooses the checkpoint. Test results are computed only after checkpoint selection and are saved as per-SNR CSV, summary CSV, model state, and history CSV.
"""),
    code("""def predict_in_batches(model: nn.Module, x: np.ndarray, scale: np.ndarray):
    model.eval()
    pred_all = np.empty_like(x, dtype=np.float32)
    with torch.no_grad():
        for start in range(0, len(x), BATCH_SIZE):
            xb = torch.from_numpy(x[start:start + BATCH_SIZE]).to(DEVICE)
            pred = model(xb[:, None, :]).cpu().numpy()
            pred_all[start:start + len(pred)] = pred * scale[start:start + len(pred), None]
    return pred_all


def fit_one(model_name: str, artifact: str, run_index: int):
    seed = SEED + run_index
    split, length = prepare_source_split(artifact, seed)
    _, _, _, fs = source_file_names(artifact)
    x_train, y_train = make_training_data(split, seed + 1000)
    val_eeg = np.repeat(split["val_eeg"], len(SNR_LEVELS), axis=0)
    val_noise = np.repeat(split["val_noise"], len(SNR_LEVELS), axis=0)
    val_snr = np.tile(SNR_LEVELS, len(split["val_eeg"]))
    x_val, y_val, _ = mix_and_normalize(val_eeg, val_noise, val_snr)
    test_sets = make_fixed_snr_sets(split["test_eeg"], split["test_noise"])

    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    model = MODEL_BUILDERS[model_name](length).to(DEVICE)
    optimizer = torch.optim.Adam(model.parameters(), lr=5e-5, betas=(0.5, 0.9), eps=1e-8)
    loader = DataLoader(
        TensorDataset(torch.from_numpy(x_train), torch.from_numpy(y_train)),
        batch_size=BATCH_SIZE, shuffle=True, drop_last=False,
    )
    epochs = PAPER_EPOCHS[artifact][model_name]
    best_val_mse = float("inf")
    best_epoch = None
    best_state = None
    history = []
    start_time = time.perf_counter()

    print(
        f"\\n[{artifact}/{model_name}/run{run_index+1}] T={length}; fs={fs}; "
        f"train={len(x_train)}; val={len(x_val)}; test source={len(split['test_eeg'])}; epochs={epochs}"
    )
    for epoch in range(1, epochs + 1):
        model.train()
        running_loss, n_seen = 0.0, 0
        for xb, yb in loader:
            xb, yb = xb.to(DEVICE), yb.to(DEVICE)
            optimizer.zero_grad(set_to_none=True)
            pred = model(xb[:, None, :])
            loss = torch.mean((pred - yb) ** 2)
            loss.backward()
            optimizer.step()
            running_loss += float(loss.item()) * len(xb)
            n_seen += len(xb)

        train_mse = running_loss / max(n_seen, 1)
        model.eval()
        val_parts = []
        with torch.no_grad():
            for start in range(0, len(x_val), BATCH_SIZE):
                xb = torch.from_numpy(x_val[start:start + BATCH_SIZE]).to(DEVICE)
                val_parts.append(model(xb[:, None, :]).cpu().numpy())
        val_pred = np.concatenate(val_parts, axis=0)
        val_mse = float(np.mean((val_pred - y_val) ** 2))
        history.append({
            "Artifact": artifact, "Model": model_name, "Run": run_index + 1,
            "Seed": seed, "Epoch": epoch, "Train_MSE": train_mse, "Val_MSE": val_mse,
        })

        if epoch > 0.8 * epochs and val_mse < best_val_mse:
            best_val_mse = val_mse
            best_epoch = epoch
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        if epoch == 1 or epoch % 5 == 0 or epoch == epochs:
            print(
                f"  Epoch {epoch:3d}/{epochs} | train MSE={train_mse:.6f} | "
                f"val MSE={val_mse:.6f} | best={best_val_mse:.6f}@{best_epoch}"
            )

    if best_state is None:
        raise RuntimeError("Checkpoint selection did not produce a valid state.")
    model.load_state_dict(best_state)
    torch.save(best_state, OUT_DIR / f"{artifact.lower()}_{model_name.lower()}_run{run_index + 1}.pt")
    pd.DataFrame(history).to_csv(
        OUT_DIR / f"{artifact.lower()}_{model_name.lower()}_run{run_index + 1}_history.csv",
        index=False,
    )

    rows = []
    for snr, (x_norm, y_norm, scale, clean_source) in test_sets.items():
        noisy_raw = x_norm * scale[:, None]
        clean_raw = clean_source
        estimate_raw = predict_in_batches(model, x_norm, scale)
        m_noisy = compute_metrics(clean_raw, noisy_raw, fs)
        m_est = compute_metrics(clean_raw, estimate_raw, fs)
        rows.append({
            "Artifact": artifact, "Model": model_name, "Run": run_index + 1, "Seed": seed,
            "SNR_Nominal_dB": snr, "N_Test_Source": len(clean_source),
            "Best_Epoch": best_epoch, "Best_Val_MSE": best_val_mse,
            "RMSE_Noisy": m_noisy["RMSE"], "RMSE": m_est["RMSE"],
            "RRMSE_t": m_est["RRMSE_t"], "RRMSE_s_PSD": m_est["RRMSE_s_PSD"],
            "CC_Noisy": m_noisy["CC"], "CC": m_est["CC"],
            "SNR_Out_dB": m_est["SNR_out_dB"],
            "Delta_SNR_dB": m_est["SNR_out_dB"] - m_noisy["SNR_out_dB"],
        })
    print(f"Selected checkpoint epoch={best_epoch}; elapsed={time.perf_counter() - start_time:.1f}s")
    del model, optimizer, loader
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    return rows


all_rows = []
for artifact in RUN_ARTIFACTS:
    for model_name in RUN_MODELS:
        for run_index in range(N_RUNS):
            all_rows.extend(fit_one(model_name, artifact, run_index))

per_snr = pd.DataFrame(all_rows)
per_snr_path = OUT_DIR / "eegdenoisenet_paper_baselines_per_snr.csv"
per_snr.to_csv(per_snr_path, index=False)
summary = (
    per_snr.groupby(["Artifact", "Model"], as_index=False)
    .agg(
        Runs=("Run", "nunique"),
        Test_Source_Per_SNR=("N_Test_Source", "first"),
        Best_Epoch=("Best_Epoch", "mean"),
        RMSE=("RMSE", "mean"),
        RRMSE_t=("RRMSE_t", "mean"),
        RRMSE_s_PSD=("RRMSE_s_PSD", "mean"),
        CC=("CC", "mean"),
        SNR_Out_dB=("SNR_Out_dB", "mean"),
        Delta_SNR_dB=("Delta_SNR_dB", "mean"),
    )
)
summary_path = OUT_DIR / "eegdenoisenet_paper_baselines_summary.csv"
summary.to_csv(summary_path, index=False)
print("\\nPer-SNR CSV:", per_snr_path)
print("Summary CSV:", summary_path)
display(summary.sort_values(["Artifact", "CC"], ascending=[True, False]))
"""),
    markdown("""## Compare with the local project and paper carefully

The paper's original baseline models are 1D and are evaluated at the original source sampling rates (EOG: 512 samples/256 Hz; EMG: 1024 samples/512 Hz). The local 2D experiments generally use a different synthetic-data preparation and may use 512-sample EMG. Therefore, this notebook's table is a fresh paper-style reference benchmark, **not automatically a direct leaderboard comparison** with the local 2D tables.

The original paper's overall RRMSE/CC results are plotted by SNR rather than tabulated as exact global scalar values. Use this notebook's generated scores as a reproducible reimplementation on the attached EEGdenoiseNet data, and cite the paper for architecture/protocol—not as the source of these new computed values.
"""),
]

notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(OUT)
