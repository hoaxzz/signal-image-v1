from functools import lru_cache
import math
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

def _rot(n: int, x: int, y: int, rx: int, ry: int) -> tuple[int, int]:
    if ry == 0:
        if rx == 1:
            x = n - 1 - x
            y = n - 1 - y
        x, y = (y, x)
    return (x, y)

def _d2xy(n: int, d: int) -> tuple[int, int]:
    t, x, y, s = (d, 0, 0, 1)
    while s < n:
        rx = 1 & t // 2
        ry = 1 & (t ^ rx)
        x, y = _rot(s, x, y, rx, ry)
        x += s * rx
        y += s * ry
        t //= 4
        s *= 2
    return (x, y)

@lru_cache(maxsize=8)
def hilbert_indices(img_size: int=32) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan tabel koordinat baris dan kolom (rows, cols) kurva Hilbert sepanjang img_size^2."""
    total = img_size * img_size
    rows = np.empty(total, dtype=np.int32)
    cols = np.empty(total, dtype=np.int32)
    for d in range(total):
        x, y = _d2xy(img_size, d)
        rows[d], cols[d] = (y, x)
    return (rows, cols)

@lru_cache(maxsize=8)
def square_spiral_indices(n_samples: int=512, img_size: int=32) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan koordinat (rows, cols) Square Spiral Center-Out searah jarum jam."""
    total = img_size * img_size
    row = col = (img_size - 1) // 2
    coords = [(row, col)]
    directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
    direction = 0
    step_len = 1
    while len(coords) < total:
        for _ in range(2):
            dr, dc = directions[direction % 4]
            for _ in range(step_len):
                row += dr
                col += dc
                if 0 <= row < img_size and 0 <= col < img_size:
                    coords.append((row, col))
                if len(coords) == total:
                    break
            direction += 1
            if len(coords) == total:
                break
        step_len += 1
    coords_arr = np.asarray(coords, dtype=np.int32)
    return (coords_arr[:n_samples, 0], coords_arr[:n_samples, 1])

def _morton_d2xy(d: int) -> tuple[int, int]:
    """Memisahkan bit genap/ganjil dari indeks Morton (Z-Order) ke koordinat (x, y)."""
    x = 0
    y = 0
    for bit in range(16):
        x |= (d >> 2 * bit & 1) << bit
        y |= (d >> 2 * bit + 1 & 1) << bit
    return (x, y)

@lru_cache(maxsize=8)
def morton_indices(n_samples: int=512, img_size: int=32) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan koordinat (rows, cols) kurva Morton / Z-Order."""
    coords = [_morton_d2xy(d) for d in range(img_size * img_size)]
    xs, ys = zip(*coords)
    rows = np.asarray(ys, dtype=np.int32)
    cols = np.asarray(xs, dtype=np.int32)
    return (rows[:n_samples], cols[:n_samples])

@lru_cache(maxsize=8)
def raster_indices(n_samples: int=512, img_size: int=32) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan koordinat (rows, cols) pemindaian Raster baris demi baris."""
    idx = np.arange(img_size * img_size, dtype=np.int32)
    rows = idx // img_size
    cols = idx % img_size
    return (rows[:n_samples], cols[:n_samples])

@lru_cache(maxsize=8)
def fermat_indices(n_samples: int=512, img_size: int=64, K: int=8) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan koordinat (rows, cols) Fermat Spiral r = c*sqrt(theta) pada kanvas 64x64."""
    c_canvas = (img_size - 1) / 2.0
    r_max = c_canvas * 0.92
    t_norm = (np.arange(n_samples, dtype=np.float64) + 1.0) / n_samples
    theta = 2.0 * np.pi * K * np.sqrt(t_norm)
    r = r_max * np.sqrt(t_norm)
    u = np.clip(np.round(c_canvas + r * np.cos(theta)).astype(np.int32), 0, img_size - 1)
    v = np.clip(np.round(c_canvas + r * np.sin(theta)).astype(np.int32), 0, img_size - 1)
    return (v, u)

@lru_cache(maxsize=8)
def vogel_indices(n_samples: int=512, img_size: int=64) -> tuple[np.ndarray, np.ndarray]:
    """Menghasilkan koordinat (rows, cols) Vogel / Golden Spiral (phi_gold = 137.507764 derajat) pada kanvas 64x64."""
    c_canvas = (img_size - 1) / 2.0
    r_max = c_canvas * 0.92
    phi_gold = 2.39996323
    idx = np.arange(n_samples, dtype=np.float64) + 1.0
    theta = idx * phi_gold
    r = r_max * np.sqrt(idx / n_samples)
    u = np.clip(np.round(c_canvas + r * np.cos(theta)).astype(np.int32), 0, img_size - 1)
    v = np.clip(np.round(c_canvas + r * np.sin(theta)).astype(np.int32), 0, img_size - 1)
    return (v, u)

class MiniDnCNN(nn.Module):
    """
    Arsitektur Mini-DnCNN (Zhang et al., 2017) pada kisi Hilbert 32x32.
    Blok konvolusi memprediksi peta artefak/derau (noise_pred), lalu sinyal bersih
    diperoleh melalui pengurangan residual: clean_pred = noisy_signal - noise_pred.
    """

    def __init__(self, in_channels: int=2, hidden: int=32) -> None:
        super().__init__()
        self.net = nn.Sequential(nn.Conv2d(in_channels, hidden, kernel_size=3, padding=1), nn.GELU(), nn.Conv2d(hidden, hidden * 2, kernel_size=3, padding=1), nn.GroupNorm(8, hidden * 2), nn.GELU(), nn.Conv2d(hidden * 2, hidden, kernel_size=3, padding=1), nn.GroupNorm(8, hidden), nn.GELU(), nn.Conv2d(hidden, 1, kernel_size=3, padding=1))

    def predict_noise(self, x: torch.Tensor) -> torch.Tensor:
        """Mengembalikan peta derau 2D yang diprediksi oleh blok konvolusi."""
        return self.net(x)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        noisy_signal = x[:, 0:1, :, :]
        noise_pred = self.net(x)
        return noisy_signal - noise_pred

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
    norm_clean = np.linalg.norm(clean, axis=1) + 1e-08
    norm_diff = np.linalg.norm(diff, axis=1)
    rrmse_t = float(np.mean(norm_diff / norm_clean))
    fft_clean = np.abs(np.fft.rfft(clean, axis=1))
    fft_est = np.abs(np.fft.rfft(est, axis=1))
    rrmse_s = float(np.mean(np.linalg.norm(fft_est - fft_clean, axis=1) / (np.linalg.norm(fft_clean, axis=1) + 1e-08)))
    c_cen = clean - clean.mean(axis=1, keepdims=True)
    e_cen = est - est.mean(axis=1, keepdims=True)
    cc = float(np.mean(np.sum(c_cen * e_cen, axis=1) / (np.linalg.norm(c_cen, axis=1) * np.linalg.norm(e_cen, axis=1) + 1e-08)))
    snr_db = float(np.mean(20.0 * np.log10(norm_clean / (norm_diff + 1e-08))))
    return {'rmse': rmse, 'rrmse_t': rrmse_t, 'rrmse_s': rrmse_s, 'cc': cc, 'snr_db': snr_db}

def compute_2d_image_loss(pred_2d: torch.Tensor, target_2d: torch.Tensor, mask_2d: torch.Tensor) -> torch.Tensor:
    """Loss Murni Domain Citra 2D (tanpa unwrap ke 1D): 2D Spatial Pixel MSE + 2D Spectral rfft2 L1 + Padding Consistency."""
    sq_err = (pred_2d - target_2d) ** 2
    loss_img_mse = (sq_err * mask_2d).sum() / mask_2d.sum().clamp_min(1.0)
    loss_img_pad = ((pred_2d * (1.0 - mask_2d)) ** 2).mean()
    fft_pred_2d = torch.fft.rfft2(pred_2d * mask_2d, norm='ortho').abs()
    fft_targ_2d = torch.fft.rfft2(target_2d * mask_2d, norm='ortho').abs()
    n_bins_2d = fft_pred_2d.shape[-2] * fft_pred_2d.shape[-1]
    n_act_per_sample = mask_2d.sum(dim=(1, 2, 3)).mean().clamp_min(1.0)
    loss_img_fft2 = F.l1_loss(fft_pred_2d, fft_targ_2d) * math.sqrt(n_bins_2d / float(n_act_per_sample.item()))
    return loss_img_mse + 0.25 * loss_img_fft2 + 0.05 * loss_img_pad
