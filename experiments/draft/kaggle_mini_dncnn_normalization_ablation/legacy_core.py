import os, math
from pathlib import Path
from functools import lru_cache
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
def get_dataset_dir(ARTIFACT_TYPE: str) -> Path:
    possible_paths = [
        os.path.abspath(os.path.join(os.getcwd(), "Dataset", ARTIFACT_TYPE.upper())),
        os.path.abspath(os.path.join(os.getcwd(), "Dataset", ARTIFACT_TYPE)),
        os.path.abspath(os.path.join(os.getcwd(), "..", "Dataset", ARTIFACT_TYPE.upper())),
        f"/kaggle/input/syntetic-data-construction/processed/{ARTIFACT_TYPE}",
        f"/kaggle/input/syntetic-data-constructionprocessed/{ARTIFACT_TYPE}",
        f"/kaggle/input/notebooks/akipss/syntetic-data-construction/processed/{ARTIFACT_TYPE}",
        f"/kaggle/input/synthetic-data-construction/processed/{ARTIFACT_TYPE}",
        os.path.join(r"D:\riset", "data", "kaggle-ds", "processed", ARTIFACT_TYPE),
        os.path.abspath(os.path.join(os.getcwd(), "processed", ARTIFACT_TYPE)),
        os.path.abspath(os.path.join(os.getcwd(), "..", "processed", ARTIFACT_TYPE)),
        os.path.abspath(os.path.join(os.getcwd(), "..", "..", "processed", ARTIFACT_TYPE)),
        os.path.join(r"D:\Signal Image Denoising", "processed", ARTIFACT_TYPE),
    ]
    base_dir = next(
        (p for p in possible_paths if os.path.exists(os.path.join(p, "clean_eeg_all_epochs.npy"))),
        None,
    )
    if base_dir is None and os.path.exists("/kaggle/input"):
        for root, _, files in os.walk("/kaggle/input"):
            if "clean_eeg_all_epochs.npy" in files and os.path.basename(root).lower() == ARTIFACT_TYPE.lower():
                base_dir = root
                break
    if base_dir is None:
        raise FileNotFoundError(f"Dataset untuk ARTIFACT_TYPE='{ARTIFACT_TYPE}' tidak ditemukan di possible_paths.")
    return Path(base_dir)

def _rot(n: int, x: int, y: int, rx: int, ry: int) -> tuple[int, int]:
    if ry == 0:
        if rx == 1:
            x = n - 1 - x
            y = n - 1 - y
        x, y = y, x
    return x, y

def _d2xy(n: int, d: int) -> tuple[int, int]:
    t, x, y, s = d, 0, 0, 1
    while s < n:
        rx = 1 & (t // 2)
        ry = 1 & (t ^ rx)
        x, y = _rot(s, x, y, rx, ry)
        x += s * rx
        y += s * ry
        t //= 4
        s *= 2
    return x, y

def hilbert_indices(img_size: int = 32) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan tabel koordinat baris dan kolom (rows, cols) kurva Hilbert sepanjang img_size^2."""
    total = img_size * img_size
    rows = np.empty(total, dtype=np.int32)
    cols = np.empty(total, dtype=np.int32)
    for d in range(total):
        x, y = _d2xy(img_size, d)
        rows[d], cols[d] = y, x
    return rows, cols

class MiniDnCNN(nn.Module):
    """
    Arsitektur Mini-DnCNN (Zhang et al., 2017) pada kisi Hilbert 32x32.
    Blok konvolusi memprediksi peta artefak/derau (noise_pred), lalu sinyal bersih
    diperoleh melalui pengurangan residual: clean_pred = noisy_signal - noise_pred.
    """

    def __init__(self, in_channels: int = 2, hidden: int = 32) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(in_channels, hidden, kernel_size=3, padding=1),
            nn.GELU(),
            nn.Conv2d(hidden, hidden * 2, kernel_size=3, padding=1),
            nn.GroupNorm(8, hidden * 2),
            nn.GELU(),
            nn.Conv2d(hidden * 2, hidden, kernel_size=3, padding=1),
            nn.GroupNorm(8, hidden),
            nn.GELU(),
            nn.Conv2d(hidden, 1, kernel_size=3, padding=1),
        )

    def predict_noise(self, x: torch.Tensor) -> torch.Tensor:
        """Mengembalikan peta derau 2D yang diprediksi oleh blok konvolusi."""
        return self.net(x)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        noisy_signal = x[:, 0:1, :, :]   # Kanal 0: Sinyal berderau (Y)
        noise_pred = self.net(x)         # Estimasi derau oleh CNN (V_hat)
        return noisy_signal - noise_pred

def load_splits(ARTIFACT_TYPE: str = "eog"):
    """Memuat dataset EOG/EMG dan membagi 80% Train, 10% Val, 10% Test berdasarkan indeks epoch bersih."""
    data_dir = get_dataset_dir(ARTIFACT_TYPE)
    clean = np.load(data_dir / "clean_eeg_all_epochs.npy").astype(np.float32)
    raw_syn = np.load(data_dir / "linear_synthetic.npy", allow_pickle=True).item()
    syn = {int(k): v.astype(np.float32) for k, v in raw_syn.items()}
    snrs = sorted(syn.keys())

    if clean.shape[1] > 1024:
        clean = clean[:, :1024]
        syn = {s: arr[:, :1024] for s, arr in syn.items()}

    n_epochs = clean.shape[0]
    n_train = int(0.8 * n_epochs)
    n_val = int(0.1 * n_epochs)

    def _gather(sl: slice):
        xs = [syn[s][sl].astype(np.float32) for s in snrs]
        ys = [clean[sl].astype(np.float32) for _ in snrs]
        return np.concatenate(xs, axis=0), np.concatenate(ys, axis=0)

    splits = {
        "train": _gather(slice(0, n_train)),
        "val": _gather(slice(n_train, n_train + n_val)),
        "test": _gather(slice(n_train + n_val, n_epochs)),
    }
    test_by_snr = {
        int(s): (syn[s][n_train + n_val:].astype(np.float32), clean[n_train + n_val:].astype(np.float32))
        for s in snrs
    }
    return splits, test_by_snr, data_dir

def compute_metrics(clean: np.ndarray, est: np.ndarray) -> dict[str, float]:
    """Menghitung RMSE, RRMSE_t, RRMSE_s, CC, dan SNR (dB)."""
    clean = np.asarray(clean, dtype=np.float64)
    est = np.asarray(est, dtype=np.float64)
    if clean.ndim == 1:
        clean = clean[np.newaxis, :]
    if est.ndim == 1:
        est = est[np.newaxis, :]

    diff = est - clean
    rmse = float(np.sqrt(np.mean(diff ** 2)))
    norm_clean = np.linalg.norm(clean, axis=1) + 1e-8
    norm_diff = np.linalg.norm(diff, axis=1)
    rrmse_t = float(np.mean(norm_diff / norm_clean))

    fft_clean = np.abs(np.fft.rfft(clean, axis=1))
    fft_est = np.abs(np.fft.rfft(est, axis=1))
    rrmse_s = float(np.mean(np.linalg.norm(fft_est - fft_clean, axis=1) / (np.linalg.norm(fft_clean, axis=1) + 1e-8)))

    c_cen = clean - clean.mean(axis=1, keepdims=True)
    e_cen = est - est.mean(axis=1, keepdims=True)
    cc = float(np.mean(np.sum(c_cen * e_cen, axis=1) / (np.linalg.norm(c_cen, axis=1) * np.linalg.norm(e_cen, axis=1) + 1e-8)))
    snr_db = float(np.mean(20.0 * np.log10(norm_clean / (norm_diff + 1e-8))))
    return {"rmse": rmse, "rrmse_t": rrmse_t, "rrmse_s": rrmse_s, "cc": cc, "snr_db": snr_db}

def compute_2d_image_loss(pred_2d: torch.Tensor, target_2d: torch.Tensor, mask_2d: torch.Tensor) -> torch.Tensor:
    """Loss Murni Domain Citra 2D (tanpa unwrap ke 1D): 2D Spatial Pixel MSE + 2D Spectral rfft2 L1 + Padding Consistency."""
    sq_err = (pred_2d - target_2d) ** 2
    loss_img_mse = (sq_err * mask_2d).sum() / mask_2d.sum().clamp_min(1.0)
    loss_img_pad = ((pred_2d * (1.0 - mask_2d)) ** 2).mean()

    fft_pred_2d = torch.fft.rfft2(pred_2d * mask_2d, norm="ortho").abs()
    fft_targ_2d = torch.fft.rfft2(target_2d * mask_2d, norm="ortho").abs()
    n_bins_2d = fft_pred_2d.shape[-2] * fft_pred_2d.shape[-1]
    n_act_per_sample = mask_2d.sum(dim=(1, 2, 3)).mean().clamp_min(1.0)
    loss_img_fft2 = F.l1_loss(fft_pred_2d, fft_targ_2d) * math.sqrt(n_bins_2d / float(n_act_per_sample.item()))
    return loss_img_mse + 0.25 * loss_img_fft2 + 0.05 * loss_img_pad
