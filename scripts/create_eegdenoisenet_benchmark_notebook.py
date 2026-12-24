from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"D:\Tsaqib")
OUT = ROOT / "experiments" / "draft" / "eegdenoisenet_paper_baselines" / "eegdenoisenet_four_paper_baselines.ipynb"


def md(source: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": source.splitlines(keepends=True),
    }


def code(source: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": source.splitlines(keepends=True),
    }


cells = [
    md(r"""# EEGdenoiseNet paper baselines: FCNN, CNNs, and LSTM

This notebook implements the four supervised signal-to-signal benchmark models in Zhang et al., *EEGdenoiseNet: A benchmark dataset for deep learning solutions of EEG denoising*, Journal of Neural Engineering (2021), DOI: [10.1088/1741-2552/ac2bf8](https://doi.org/10.1088/1741-2552/ac2bf8).

Models are implemented in PyTorch with the layer shapes, activations, dropout, multi-scale residual branches, data mixing/normalization, MSE loss, Adam settings, and artifact-specific epoch schedules from the paper and authors' public code. This is an architecture/protocol reimplementation, not the original TensorFlow checkpoint or weights.

## Before running on Kaggle

1. In Kaggle, attach the EEGdenoiseNet data input, preferably `akipss/eegdenoisenet` (the mirror that includes the 512-Hz EEG/EMG arrays). This notebook searches recursively under `/kaggle/input` for:
   - EOG: `EEG_all_epochs.npy`, `EOG_all_epochs.npy`
   - EMG: `EEG_all_epochs_512hz.npy`, `EMG_all_epochs_512hz.npy`
2. Select a GPU accelerator. The Complex CNN and Simple CNN include flattened dense reconstruction heads, so they use substantial memory.
3. The paper reports ten independent runs. `N_RUNS=1` is the initial reproducible run; set it to 10 for the paper's repeated-run protocol if Kaggle runtime allows.

The official paper uses segment lengths 512 (EOG) and 1024 (EMG); they are not forced into the workspace's 512-sample 2D image pipeline. The notebook reports per-SNR and overall results for this replication. The paper's plotted benchmark does not provide a tabulated numerical RRMSE/CC score for direct copying, so do not describe the new scores as the paper's published numbers.

Primary sources: [paper](https://doi.org/10.1088/1741-2552/ac2bf8), [official benchmark architecture code](https://github.com/ncclabsustech/EEGdenoiseNet/blob/master/code/benchmark_networks/Network_structure.py), [official data preparation](https://github.com/ncclabsustech/EEGdenoiseNet/blob/master/code/benchmark_networks/data_prepare.py), [official training code](https://github.com/ncclabsustech/EEGdenoiseNet/blob/master/code/benchmark_networks/train_method.py)."""),
    code(r"""from __future__ import annotations

import json
import math
import os
import random
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

# Paper-style complete run. Narrow these lists or set MAX_TRAIN_EXAMPLES for a smoke run.
ARTIFACTS = ["EOG", "EMG"]
MODELS = ["FCNN", "SimpleCNN", "ComplexCNN", "LSTM"]
N_RUNS = 1
COMBIN_NUM = 10
BATCH_SIZE = 40
SEED = 42
MAX_TRAIN_EXAMPLES = None  # e.g. 1024 for a short smoke test; None uses the complete set

PAPER_EPOCHS = {
    "EOG": {"FCNN": 60, "SimpleCNN": 40, "ComplexCNN": 40, "LSTM": 100},
    "EMG": {"FCNN": 60, "SimpleCNN": 10, "ComplexCNN": 10, "LSTM": 60},
}
SNR_GRID = np.arange(-7, 3, dtype=np.int32)
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
OUT_DIR = Path("/kaggle/working/eegdenoisenet_paper_baselines")
OUT_DIR.mkdir(parents=True, exist_ok=True)

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

print("Device:", DEVICE, torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")
print("Artifacts:", ARTIFACTS, "| models:", MODELS, "| runs:", N_RUNS, "| batch:", BATCH_SIZE)
print("Output:", OUT_DIR)"""),
    md(r"""## Protocol notes and controlled deviations

- Source-segment pairing is randomized, source pairs are split 80/10/10 before SNR expansion, and each training source pair is augmented ten times.
- Training SNR is sampled uniformly from -7 to +2 dB. Validation and test use all ten fixed integer SNR values.
- To reproduce the authors' provided generator, the artifact scale coefficient is `RMS(clean) / (RMS(artifact) * 10**(SNR_dB/10))`, then both contaminated input and clean target are divided by the contaminated segment's standard deviation. The original paper's SNR convention is unusual relative to standard power-ratio definitions; we retain its code convention and report nominal SNR separately.
- Original schedules: FCNN 60 epochs for both artifact types; Simple CNN and Complex CNN 40 (EOG) / 10 (EMG); LSTM 100 (EOG) / 60 (EMG). Optimizer: Adam with lr 5e-5, betas (0.5, 0.9), epsilon 1e-8. MSE objective.
- The official code trains ten independent runs. `N_RUNS=1` keeps the first Kaggle execution practical; output records each run and seed.
- Validation checkpoint: retain the lowest validation MSE after the final 20% of epochs, following the provided training script. No test data is used for checkpoint selection.
- The source paper uses EEG/EOG at 256 Hz and EMG at 512 Hz, hence EOG length 512 and EMG length 1024. Keep the source-specific shapes; do not trim EMG to 512 for this benchmark."""),
    code(r"""def locate_npy(filename: str) -> Path:
    roots = [Path("/kaggle/input"), Path.cwd()]
    for root in roots:
        if not root.exists():
            continue
        hits = list(root.rglob(filename))
        if hits:
            # Prefer the directory named data, then a deterministic lexical order.
            hits.sort(key=lambda p: (p.parent.name.lower() != "data", len(p.parts), str(p).lower()))
            return hits[0]
    raise FileNotFoundError(
        f"Could not find {filename}. Attach the Kaggle dataset containing official EEGdenoiseNet arrays."
    )


def load_epochs(path: Path) -> np.ndarray:
    arr = np.asarray(np.load(path, allow_pickle=False), dtype=np.float32)
    arr = np.squeeze(arr)
    if arr.ndim != 2:
        raise ValueError(f"Expected 2D (epochs, samples) array in {path}, got {arr.shape}")
    # Dataset files are stored as epochs x samples. Correct transpose only when clear.
    if arr.shape[0] < arr.shape[1] and arr.shape[0] in (512, 1024):
        arr = arr.T
    return np.ascontiguousarray(arr, dtype=np.float32)


def get_source_paths(artifact: str) -> tuple[Path, Path]:
    if artifact == "EOG":
        eeg_name, noise_name = "EEG_all_epochs.npy", "EOG_all_epochs.npy"
    elif artifact == "EMG":
        eeg_name, noise_name = "EEG_all_epochs_512hz.npy", "EMG_all_epochs_512hz.npy"
    else:
        raise ValueError(artifact)
    return locate_npy(eeg_name), locate_npy(noise_name)


for _artifact in ARTIFACTS:
    _eeg_path, _noise_path = get_source_paths(_artifact)
    _eeg, _noise = load_epochs(_eeg_path), load_epochs(_noise_path)
    expected = 512 if _artifact == "EOG" else 1024
    assert _eeg.shape[1] == expected and _noise.shape[1] == expected, (
        f"{_artifact} expected length {expected}; got EEG={_eeg.shape}, artifact={_noise.shape}"
    )
    print(f"{_artifact}: EEG {_eeg.shape} <- {_eeg_path}; artifact {_noise.shape} <- {_noise_path}")"""),
    md(r"""## Paper benchmark architectures

The final layer predicts the clean segment directly. All models preserve the segment length. The three CNN baselines consume `(batch, time, 1)` conceptually; PyTorch Conv1d uses `(batch, 1, time)` internally."""),
    code(r"""class FCNN(nn.Module):
    """Four dense transforms of width T; dropout after the first three hidden transforms."""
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
    """Four 1D Conv(k=3, 64 filters) + BN + ReLU + dropout, Flatten, Dense(T)."""
    def __init__(self, length: int):
        super().__init__()
        blocks = []
        in_ch = 1
        for _ in range(4):
            blocks += [
                nn.Conv1d(in_ch, 64, kernel_size=3, stride=1, padding=1),
                nn.BatchNorm1d(64),
                nn.ReLU(),
                nn.Dropout(0.3),
            ]
            in_ch = 64
        self.features = nn.Sequential(*blocks)
        self.head = nn.Linear(64 * length, length)

    def forward(self, x):
        return self.head(self.features(x).flatten(1))


class ResBasicBlock(nn.Module):
    def __init__(self, kernel_size: int):
        super().__init__()
        self.block = nn.Sequential(
            nn.Conv1d(32, 32, kernel_size, padding=kernel_size // 2),
            nn.BatchNorm1d(32), nn.ReLU(),
            nn.Conv1d(32, 16, kernel_size, padding=kernel_size // 2),
            nn.BatchNorm1d(16), nn.ReLU(),
            nn.Conv1d(16, 32, kernel_size, padding=kernel_size // 2),
            nn.BatchNorm1d(32), nn.ReLU(),
        )

    def forward(self, x):
        return self.block(x) + x


class ComplexCNN(nn.Module):
    """Paper's parallel multi-scale ResCNN branches (kernels 3, 5, 7; two blocks each)."""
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
    """One-unit sequence LSTM, flatten, three dense transforms with dropout on first two."""
    def __init__(self, length: int):
        super().__init__()
        self.lstm = nn.LSTM(input_size=1, hidden_size=1, batch_first=True)
        self.head = nn.Sequential(
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(length, length),
        )

    def forward(self, x):
        z, _ = self.lstm(x.transpose(1, 2))
        return self.head(z.flatten(1))


MODEL_BUILDERS = {
    "FCNN": FCNN,
    "SimpleCNN": SimpleCNN,
    "ComplexCNN": ComplexCNN,
    "LSTM": PaperLSTM,
}

for _model_name, _builder in MODEL_BUILDERS.items():
    _model = _builder(512)
    _nparams = sum(p.numel() for p in _model.parameters())
    print(f"{_model_name:10s} | params={_nparams:,} | output={tuple(_model(torch.zeros(2, 1, 512)).shape)}")"""),
    code(r"""def rms_rows(x: np.ndarray) -> np.ndarray:
    return np.sqrt(np.mean(np.square(x, dtype=np.float64), axis=1)).astype(np.float32)


def standardize_source_segments(x: np.ndarray) -> np.ndarray:
    # Paper preprocessing: center each source epoch and scale to unit standard deviation.
    x = np.asarray(x, dtype=np.float32)
    x = x - x.mean(axis=1, keepdims=True)
    return x / (x.std(axis=1, keepdims=True) + 1e-8)


def prepare_source_split(artifact: str, seed: int):
    eeg_path, noise_path = get_source_paths(artifact)
    eeg = standardize_source_segments(load_epochs(eeg_path))
    noise = standardize_source_segments(load_epochs(noise_path))
    if eeg.shape[1] != noise.shape[1]:
        raise ValueError(f"Length mismatch: EEG={eeg.shape}, noise={noise.shape}")

    rng = np.random.default_rng(seed)
    eeg = eeg[rng.permutation(len(eeg))]
    noise = noise[rng.permutation(len(noise))]
    if artifact == "EOG":
        eeg = eeg[:len(noise)]
    else:
        # Authors reuse EEG epochs to pair with the larger 512-Hz EMG pool.
        reuse = len(noise) - len(eeg)
        if reuse > 0:
            eeg = np.concatenate([eeg[:reuse], eeg], axis=0)
        eeg = eeg[:len(noise)]
    assert len(eeg) == len(noise)

    n = len(eeg)
    n_train = round(0.8 * n)
    n_val = round((n - n_train) / 2)
    split = {
        "train_eeg": eeg[:n_train],
        "train_noise": noise[:n_train],
        "val_eeg": eeg[n_train:n_train+n_val],
        "val_noise": noise[n_train:n_train+n_val],
        "test_eeg": eeg[n_train+n_val:],
        "test_noise": noise[n_train+n_val:],
    }
    return split, eeg.shape[1]


def mix_and_normalize(eeg: np.ndarray, noise: np.ndarray, snr_db: np.ndarray):
    """Reproduce the authors' RMS-based mixing and divide each pair by noisy-input std."""
    eeg = np.asarray(eeg, dtype=np.float32)
    noise = np.asarray(noise, dtype=np.float32)
    snr_db = np.asarray(snr_db, dtype=np.float32).reshape(-1)
    coeff = rms_rows(eeg) / (rms_rows(noise) * np.power(10.0, 0.1 * snr_db) + 1e-12)
    artifact = noise * coeff[:, None]
    noisy = eeg + artifact
    scale = noisy.std(axis=1).astype(np.float32) + 1e-8
    return np.ascontiguousarray(noisy / scale[:, None]), np.ascontiguousarray(eeg / scale[:, None]), scale


def make_training_data(split: dict, seed: int):
    rng = np.random.default_rng(seed)
    xs, ys = [], []
    eeg0, noise0 = split["train_eeg"], split["train_noise"]
    for _ in range(COMBIN_NUM):
        # The reference generator independently permutes EEG and artifact epochs per augmentation.
        eeg = eeg0[rng.permutation(len(eeg0))]
        noise = noise0[rng.permutation(len(noise0))]
        snr = rng.uniform(-7.0, 2.0, size=len(eeg)).astype(np.float32)
        x, y, _ = mix_and_normalize(eeg, noise, snr)
        xs.append(x)
        ys.append(y)
    x_train = np.concatenate(xs, axis=0)
    y_train = np.concatenate(ys, axis=0)
    if MAX_TRAIN_EXAMPLES is not None:
        x_train, y_train = x_train[:MAX_TRAIN_EXAMPLES], y_train[:MAX_TRAIN_EXAMPLES]
    return x_train, y_train


def make_fixed_snr_sets(eeg: np.ndarray, noise: np.ndarray):
    sets = {}
    for snr in SNR_GRID:
        values = np.full(len(eeg), float(snr), dtype=np.float32)
        sets[int(snr)] = (*mix_and_normalize(eeg, noise, values), eeg.copy())
    return sets


def compute_metrics(clean: np.ndarray, estimate: np.ndarray, fs: int) -> dict[str, float]:
    clean = np.asarray(clean, dtype=np.float64)
    estimate = np.asarray(estimate, dtype=np.float64)
    diff = estimate - clean
    per_rmse = np.sqrt(np.mean(diff**2, axis=1))
    rms_clean = np.sqrt(np.mean(clean**2, axis=1)) + 1e-12
    rrmse_t = np.sqrt(np.mean(diff**2, axis=1)) / rms_clean

    # Paper's spectral metric: normalized periodogram PSD, evaluated from 0 to 120 Hz.
    freq = np.fft.rfftfreq(clean.shape[1], d=1.0 / fs)
    use = freq <= 120.0
    psd_clean = np.abs(np.fft.rfft(clean, axis=1))**2 / clean.shape[1]
    psd_est = np.abs(np.fft.rfft(estimate, axis=1))**2 / estimate.shape[1]
    psd_den = np.sqrt(np.mean(psd_clean[:, use]**2, axis=1)) + 1e-12
    rrmse_s = np.sqrt(np.mean((psd_est[:, use] - psd_clean[:, use])**2, axis=1)) / psd_den

    clean_centered = clean - clean.mean(axis=1, keepdims=True)
    est_centered = estimate - estimate.mean(axis=1, keepdims=True)
    cc = np.sum(clean_centered * est_centered, axis=1) / (
        np.linalg.norm(clean_centered, axis=1) * np.linalg.norm(est_centered, axis=1) + 1e-12
    )
    snr_out = 20.0 * np.log10(
        (np.linalg.norm(clean, axis=1) + 1e-12) / (np.linalg.norm(diff, axis=1) + 1e-12)
    )
    return {
        "RMSE": float(np.sqrt(np.mean(diff**2))),
        "RRMSE_t": float(rrmse_t.mean()),
        "RRMSE_s_PSD": float(rrmse_s.mean()),
        "CC": float(cc.mean()),
        "SNR_out_dB": float(snr_out.mean()),
    }"""),
    md(r"""## Train, select checkpoints on validation, and test once

For every model/artifact pair: generate the 10-SNR test set, train using training SNR sampled uniformly, select the checkpoint using validation MSE only after 80% of the configured epochs, then evaluate the held-out test split. The per-SNR CSV and overall CSV retain run/seed identifiers."""),
    code(r"""def build_model(name: str, length: int) -> nn.Module:
    return MODEL_BUILDERS[name](length).to(DEVICE)


def predict_in_batches(model: nn.Module, x: np.ndarray, scale: np.ndarray) -> np.ndarray:
    model.eval()
    result = np.empty_like(x, dtype=np.float32)
    with torch.no_grad():
        for start in range(0, len(x), BATCH_SIZE):
            xb = torch.from_numpy(x[start:start+BATCH_SIZE]).to(DEVICE)
            pred = model(xb[:, None, :]).cpu().numpy()
            # Restore original amplitude scale; test target is the clean source epoch.
            result[start:start+len(pred)] = pred * scale[start:start+len(pred), None]
    return result


def fit_one(model_name: str, artifact: str, run_index: int):
    run_seed = SEED + run_index
    split, length = prepare_source_split(artifact, run_seed)
    fs = 256 if artifact == "EOG" else 512
    train_x, train_y = make_training_data(split, run_seed + 1000)
    val_snr = np.tile(SNR_GRID, len(split["val_eeg"]))
    val_eeg = np.repeat(split["val_eeg"], len(SNR_GRID), axis=0)
    val_noise = np.repeat(split["val_noise"], len(SNR_GRID), axis=0)
    val_x, val_y, val_scale = mix_and_normalize(val_eeg, val_noise, val_snr)
    test_sets = make_fixed_snr_sets(split["test_eeg"], split["test_noise"])

    torch.manual_seed(run_seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(run_seed)
    model = build_model(model_name, length)
    optimizer = torch.optim.Adam(model.parameters(), lr=5e-5, betas=(0.5, 0.9), eps=1e-8)
    train_loader = DataLoader(
        TensorDataset(torch.from_numpy(train_x), torch.from_numpy(train_y)),
        batch_size=BATCH_SIZE, shuffle=True, drop_last=False,
    )
    epochs = PAPER_EPOCHS[artifact][model_name]
    best_val = float("inf")
    best_epoch = epochs
    best_state = None
    history = []
    started = time.perf_counter()
    print(f"\n[{artifact} / {model_name} / run {run_index+1}/{N_RUNS}] T={length}, train={len(train_x)}, val={len(val_x)}, test/source={len(split['test_eeg'])}, epochs={epochs}")

    for epoch in range(1, epochs + 1):
        model.train()
        loss_sum = 0.0
        count = 0
        for xb, yb in train_loader:
            xb = xb.to(DEVICE)
            yb = yb.to(DEVICE)
            optimizer.zero_grad(set_to_none=True)
            pred = model(xb[:, None, :])
            loss = torch.mean((pred - yb) ** 2)
            loss.backward()
            optimizer.step()
            loss_sum += float(loss.item()) * len(xb)
            count += len(xb)

        train_mse = loss_sum / max(count, 1)
        model.eval()
        val_pred = []
        with torch.no_grad():
            for start in range(0, len(val_x), BATCH_SIZE):
                xb = torch.from_numpy(val_x[start:start+BATCH_SIZE]).to(DEVICE)
                val_pred.append(model(xb[:, None, :]).cpu().numpy())
        val_pred = np.concatenate(val_pred, axis=0)
        val_mse = float(np.mean((val_pred - val_y) ** 2))
        history.append({"artifact": artifact, "model": model_name, "run": run_index + 1,
                        "seed": run_seed, "epoch": epoch, "train_mse": train_mse, "val_mse": val_mse})

        # Match the released trainer's late-epoch checkpoint window (last 20%).
        if epoch > 0.8 * epochs and val_mse < best_val:
            best_val = val_mse
            best_epoch = epoch
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        if epoch == 1 or epoch % 5 == 0 or epoch == epochs:
            print(f"  epoch {epoch:3d}/{epochs} train_mse={train_mse:.6f} val_mse={val_mse:.6f} best={best_val:.6f}@{best_epoch}")

    if best_state is None:
        raise RuntimeError("No validation-selected checkpoint was saved.")
    model.load_state_dict(best_state)
    per_snr_rows = []
    for snr, (test_x_norm, test_y_norm, test_scale, clean_raw) in test_sets.items():
        test_pred = predict_in_batches(model, test_x_norm, test_scale)
        metrics = compute_metrics(clean_raw, test_pred, fs=fs)
        noisy_raw = test_x_norm * test_scale[:, None]
        noisy_metrics = compute_metrics(clean_raw, noisy_raw, fs=fs)
        per_snr_rows.append({
            "Artifact": artifact, "Model": model_name, "Run": run_index + 1, "Seed": run_seed,
            "SNR_Nominal_dB": snr, "N_Test": len(clean_raw), "Best_Epoch": best_epoch,
            **metrics,
            "RMSE_Noisy": noisy_metrics["RMSE"],
            "CC_Noisy": noisy_metrics["CC"],
            "Delta_SNR_dB": metrics["SNR_out_dB"] - noisy_metrics["SNR_out_dB"],
        })

    model_path = OUT_DIR / f"{artifact.lower()}_{model_name.lower()}_run{run_index+1}_best.pt"
    torch.save(best_state, model_path)
    pd.DataFrame(history).to_csv(OUT_DIR / f"{artifact.lower()}_{model_name.lower()}_run{run_index+1}_history.csv", index=False)
    print(f"  selected checkpoint: epoch {best_epoch}, validation MSE={best_val:.6f}; elapsed={time.perf_counter()-started:.1f}s")
    return per_snr_rows


all_rows = []
for artifact in ARTIFACTS:
    for model_name in MODELS:
        for run_index in range(N_RUNS):
            all_rows.extend(fit_one(model_name, artifact, run_index))

per_snr = pd.DataFrame(all_rows)
per_snr_path = OUT_DIR / "eegdenoisenet_paper_baselines_per_snr.csv"
per_snr.to_csv(per_snr_path, index=False)

metric_cols = ["RMSE", "RRMSE_t", "RRMSE_s_PSD", "CC", "SNR_out_dB", "RMSE_Noisy", "CC_Noisy", "Delta_SNR_dB"]
summary = (
    per_snr.groupby(["Artifact", "Model"], as_index=False)[metric_cols]
    .mean()
)
best_epoch_summary = per_snr.groupby(["Artifact", "Model"], as_index=False)["Best_Epoch"].first()
summary = summary.merge(best_epoch_summary, on=["Artifact", "Model"], how="left")
summary_path = OUT_DIR / "eegdenoisenet_paper_baselines_summary.csv"
summary.to_csv(summary_path, index=False)
print("\nPer-SNR CSV:", per_snr_path)
print("Summary CSV:", summary_path)
display(summary.sort_values(["Artifact", "CC"], ascending=[True, False]))"""),
    md(r"""## Reading results correctly

- This notebook's outputs are a new PyTorch replication on the official EEGdenoiseNet source arrays attached as Kaggle input; they are not the paper's exact historical scores.
- The published paper says it ran ten independent trials, and its input EMG segments are 1024 samples. Compare with local 512-sample EMG tables only as context, never as a direct leaderboard.
- The current upstream `main.py` has defaults that differ from the paper (including optimizer/epoch defaults). This notebook intentionally uses paper-listed schedules and Adam hyperparameters. The generation formula follows the released `data_prepare.py`.
- The paper describes RRMSE spectral using PSD, whereas many local project tables use FFT-magnitude RRMSE. This notebook labels the matched paper-style metric `RRMSE_s_PSD`; compare only when formula matches.
- Results include seed/run fields, model checkpoint, per-SNR metrics, and overall means. For a stable publication comparison, run `N_RUNS=10` and report mean and standard deviation across runs.
"""),
]

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.11"},
        "kaggle": {"accelerator": "nvidiaTeslaT4", "isInternetEnabled": False},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(OUT)
