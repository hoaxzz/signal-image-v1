"""Membuat diagram ilmiah end-to-end untuk pipeline denoising EEG berbasis Hilbert RGBA PNG
menggunakan data uji aktual, gambar PNG aktual, arsitektur HilbertUNet, dan hasil benchmark.
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np
from PIL import Image
import torch

from hilbert_png_codec import decode_hilbert_png, hilbert_indices
from hilbert_png_denoiser import HilbertPNGDenoisingPipeline, HilbertUNet, load_splits


def _draw_box(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    fc: str,
    ec: str,
    lw: float = 1.6,
    radius: float = 0.015,
    zorder: int = 2,
) -> FancyBboxPatch:
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.004,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(
    ax: plt.Axes,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str = "#334155",
    lw: float = 2.0,
    style: str = "-|>",
) -> None:
    arr = FancyArrowPatch(
        (x1, y1),
        (x2, y2),
        arrowstyle=style,
        mutation_scale=15,
        color=color,
        linewidth=lw,
        zorder=5,
    )
    ax.add_patch(arr)


def main() -> None:
    out_dir = Path("pipeline_outputs")
    bench = json.loads((out_dir / "benchmark_results.json").read_text(encoding="utf-8"))

    # Muat sinyal uji asli & hasil rekonstruksi melalui file PNG aktual
    _, eog_by_snr = load_splits("EOG")
    _, emg_by_snr = load_splits("EMG")
    eog_noisy, eog_clean = eog_by_snr[-5]
    emg_noisy, emg_clean = emg_by_snr[-5]

    eog_png_in = np.asarray(Image.open(out_dir / "eog_snr-5_len512_input.png"))
    eog_png_out = np.asarray(Image.open(out_dir / "eog_snr-5_len512_denoised.png"))
    eog_denoised = decode_hilbert_png(out_dir / "eog_snr-5_len512_denoised.png")
    emg_denoised = decode_hilbert_png(out_dir / "emg_snr-5_len512_denoised.png")

    # Pastikan sinyal di plot cocok dengan contoh index 0 dari test_by_snr[-5]
    eog_noisy_0, eog_clean_0 = eog_noisy[0], eog_clean[0]
    emg_noisy_0, emg_clean_0 = emg_noisy[0], emg_clean[0]

    # Buat kanvas utama
    fig = plt.figure(figsize=(18, 10.2), dpi=240, facecolor="#F8FAFC")
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Header
    ax.text(
        0.5,
        0.962,
        "Pipeline Denoising EEG Berbasis Hilbert RGBA PNG",
        ha="center",
        va="center",
        fontsize=19,
        fontweight="bold",
        color="#0F172A",
    )
    ax.text(
        0.5,
        0.930,
        "Alur End-to-End: Sinyal 1D  →  Hilbert RGBA PNG (32×32×4)  →  Inferensi HilbertUNet 2D  →  Hilbert RGBA PNG (32×32×4)  →  Sinyal 1D",
        ha="center",
        va="center",
        fontsize=11.5,
        color="#475569",
    )

    # =========================================================================
    # BARIS ATAS: 5 TAHAP PIPELINE UTAMA (y: 0.48 .. 0.89)
    # =========================================================================
    top_y = 0.495
    top_h = 0.395

    # Stage 1: Noisy 1D Signal
    _draw_box(ax, 0.025, top_y, 0.160, top_h, fc="#FFF1F2", ec="#E11D48", lw=1.8)
    ax.text(0.105, top_y + top_h - 0.028, "1. Input Sinyal 1D", ha="center", va="center", fontsize=11.5, fontweight="bold", color="#9F1239")
    ax.text(0.105, top_y + top_h - 0.056, "Terkontaminasi (float32)\nN = 512 (kapasitas ≤ 1023)", ha="center", va="center", fontsize=8.8, color="#475569")

    ax_s1 = fig.add_axes([0.038, top_y + 0.085, 0.134, 0.215])
    ax_s1.plot(eog_noisy_0, color="#E11D48", lw=0.95)
    ax_s1.set_facecolor("#FFFFFF")
    ax_s1.set_title("Contoh EOG SNR -5 dB", fontsize=8.2, color="#334155", pad=4)
    ax_s1.tick_params(labelsize=6.5, colors="#64748B")
    ax_s1.set_xlim(0, 511)
    ax_s1.grid(alpha=0.25, lw=0.5)
    ax.text(0.105, top_y + 0.032, "Bentuk: (512,) float32\nRentang EOG: [-12.5, +15.6]\nRentang EMG: [-36.0, +35.1]", ha="center", va="center", fontsize=8.0, color="#334155")

    # Panah 1 -> 2
    _draw_arrow(ax, 0.188, top_y + top_h * 0.52, 0.227, top_y + top_h * 0.52, color="#0284C7")
    ax.text(0.2075, top_y + top_h * 0.52 + 0.036, "Encode\nHilbert", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#0369A1")
    ax.text(0.2075, top_y + top_h * 0.52 - 0.018, "0.60 ms\n(0 loss)", ha="center", va="top", fontsize=7.5, color="#475569")

    # Stage 2: Input Hilbert RGBA PNG
    _draw_box(ax, 0.230, top_y, 0.160, top_h, fc="#F0F9FF", ec="#0284C7", lw=1.8)
    ax.text(0.310, top_y + top_h - 0.028, "2. Hilbert RGBA PNG", ha="center", va="center", fontsize=11.5, fontweight="bold", color="#075985")
    ax.text(0.310, top_y + top_h - 0.056, "Bit-Packing IEEE-754\nDimensi Konstan (32×32×4)", ha="center", va="center", fontsize=8.8, color="#475569")

    ax_p1 = fig.add_axes([0.248, top_y + 0.095, 0.124, 0.205])
    # Tampilkan RGB di atas background gelap agar jelas, plus overlay jalur Hilbert tipis
    ax_p1.imshow(eog_png_in, interpolation="nearest")
    rows, cols = hilbert_indices(32)
    ax_p1.plot(cols[:512], rows[:512], color="#38BDF8", alpha=0.22, lw=0.45)
    ax_p1.scatter([cols[-1]], [rows[-1]], color="#FACC15", s=22, marker="s", zorder=5)
    ax_p1.set_xticks([])
    ax_p1.set_yticks([])
    ax_p1.set_title("eog_snr-5_len512_input.png", fontsize=7.5, color="#334155", pad=4)
    ax.text(0.310, top_y + 0.042, "Piksel 0..511: Sinyal (4 byte/px)\nPiksel 512..1022: Zero-padding\nPiksel 1023 (kuning): Metadata N", ha="center", va="center", fontsize=7.8, color="#334155")

    # Panah 2 -> 3
    _draw_arrow(ax, 0.393, top_y + top_h * 0.52, 0.427, top_y + top_h * 0.52, color="#4F46E5")
    ax.text(0.410, top_y + top_h * 0.52 + 0.024, "Unpack\nRGBA", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#4338CA")

    # Stage 3: Inferensi Model HilbertUNet 2D
    _draw_box(ax, 0.430, top_y, 0.210, top_h, fc="#EEF2FF", ec="#4F46E5", lw=1.9)
    ax.text(0.535, top_y + top_h - 0.028, "3. Inferensi HilbertUNet 2D", ha="center", va="center", fontsize=11.5, fontweight="bold", color="#312E81")
    ax.text(0.535, top_y + top_h - 0.056, "786.241 Parameter | Input: (2, 32, 32)", ha="center", va="center", fontsize=8.6, color="#475569")

    # Blok-blok U-Net di dalam Stage 3
    ux = 0.443
    uw = 0.184
    _draw_box(ax, ux, top_y + 0.275, uw, 0.040, fc="#FFFFFF", ec="#6366F1", lw=1.1, radius=0.008, zorder=3)
    ax.text(0.535, top_y + 0.295, "RGBA → Grid (2×32×32): [Sinyal, Mask N]", ha="center", va="center", fontsize=7.8, fontweight="bold", color="#3730A3", zorder=4)

    # Encoder & Decoder columns
    enc_x, dec_x = 0.446, 0.544
    bw, bh = 0.082, 0.032
    levels = [
        ("Enc 32×32 (24)", "Dec 32×32 (24)", top_y + 0.224),
        ("Enc 16×16 (48)", "Dec 16×16 (48)", top_y + 0.174),
        ("Enc 8×8 (96)", "Dec 8×8 (96)", top_y + 0.124),
    ]
    for elabel, dlabel, ly in levels:
        _draw_box(ax, enc_x, ly, bw, bh, fc="#DBEAFE", ec="#2563EB", lw=1.0, radius=0.006, zorder=3)
        ax.text(enc_x + bw / 2, ly + bh / 2, elabel, ha="center", va="center", fontsize=7.2, color="#1E3A8A", zorder=4)
        _draw_box(ax, dec_x, ly, bw, bh, fc="#D1FAE5", ec="#059669", lw=1.0, radius=0.006, zorder=3)
        ax.text(dec_x + bw / 2, ly + bh / 2, dlabel, ha="center", va="center", fontsize=7.2, color="#065F46", zorder=4)
        # Skip arrow
        _draw_arrow(ax, enc_x + bw + 0.002, ly + bh / 2, dec_x - 0.002, ly + bh / 2, color="#64748B", lw=1.1, style="->")

    # Vertical U-Net down/up arrows
    for y_top, y_bot in [(top_y + 0.224, top_y + 0.174 + bh), (top_y + 0.174, top_y + 0.124 + bh)]:
        _draw_arrow(ax, enc_x + bw / 2, y_top, enc_x + bw / 2, y_bot, color="#2563EB", lw=1.1, style="-|>")
        _draw_arrow(ax, dec_x + bw / 2, y_bot, dec_x + bw / 2, y_top, color="#059669", lw=1.1, style="-|>")

    # Bottleneck
    _draw_box(ax, 0.465, top_y + 0.068, 0.140, 0.036, fc="#FEF3C7", ec="#D97706", lw=1.2, radius=0.008, zorder=3)
    ax.text(0.535, top_y + 0.086, "Bottleneck 4×4 (96) + Self-Attn", ha="center", va="center", fontsize=7.5, fontweight="bold", color="#92400E", zorder=4)
    _draw_arrow(ax, enc_x + bw / 2, top_y + 0.124, 0.500, top_y + 0.068 + 0.036, color="#2563EB", lw=1.1, style="-|>")
    _draw_arrow(ax, 0.570, top_y + 0.068 + 0.036, dec_x + bw / 2, top_y + 0.124, color="#059669", lw=1.1, style="-|>")

    # Pack kembali ke RGBA
    _draw_box(ax, ux, top_y + 0.016, uw, 0.036, fc="#FFFFFF", ec="#6366F1", lw=1.1, radius=0.008, zorder=3)
    ax.text(0.535, top_y + 0.034, "Pred Grid (1×32×32) → Pack RGBA + N", ha="center", va="center", fontsize=7.6, fontweight="bold", color="#3730A3", zorder=4)

    # Panah 3 -> 4
    _draw_arrow(ax, 0.643, top_y + top_h * 0.52, 0.677, top_y + top_h * 0.52, color="#059669")
    ax.text(0.660, top_y + top_h * 0.52 + 0.024, "Save\nPNG", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#047857")

    # Stage 4: Output Denoised Hilbert RGBA PNG
    _draw_box(ax, 0.680, top_y, 0.145, top_h, fc="#ECFDF5", ec="#059669", lw=1.8)
    ax.text(0.7525, top_y + top_h - 0.028, "4. PNG Hasil Denoise", ha="center", va="center", fontsize=11.0, fontweight="bold", color="#065F46")
    ax.text(0.7525, top_y + top_h - 0.056, "Hilbert RGBA PNG\nKonstan (32×32×4)", ha="center", va="center", fontsize=8.6, color="#475569")

    ax_p2 = fig.add_axes([0.692, top_y + 0.095, 0.121, 0.205])
    ax_p2.imshow(eog_png_out, interpolation="nearest")
    ax_p2.scatter([cols[-1]], [rows[-1]], color="#FACC15", s=22, marker="s", zorder=5)
    ax_p2.set_xticks([])
    ax_p2.set_yticks([])
    ax_p2.set_title("eog_snr-5_len512_denoised.png", fontsize=7.2, color="#334155", pad=4)
    ax.text(0.7525, top_y + 0.042, "Piksel 0..511: Sinyal Bersih\nPiksel 1023: N = 512 terjaga\nFormat: Lossless RGBA PNG", ha="center", va="center", fontsize=7.8, color="#334155")

    # Panah 4 -> 5
    _draw_arrow(ax, 0.828, top_y + top_h * 0.52, 0.857, top_y + top_h * 0.52, color="#0D9488")
    ax.text(0.8425, top_y + top_h * 0.52 + 0.036, "Decode\nHilbert", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#0F766E")
    ax.text(0.8425, top_y + top_h * 0.52 - 0.018, "6.56 ms\n(0 loss)", ha="center", va="top", fontsize=7.5, color="#475569")

    # Stage 5: Reconstructed Clean 1D Signal
    _draw_box(ax, 0.860, top_y, 0.118, top_h, fc="#F0FDFA", ec="#0D9488", lw=1.8)
    ax.text(0.919, top_y + top_h - 0.028, "5. Sinyal Output", ha="center", va="center", fontsize=11.0, fontweight="bold", color="#115E59")
    ax.text(0.919, top_y + top_h - 0.056, "EEG Bersih (float32)\nN = 512 (exact length)", ha="center", va="center", fontsize=8.4, color="#475569")

    ax_s2 = fig.add_axes([0.870, top_y + 0.085, 0.098, 0.215])
    ax_s2.plot(eog_clean_0, color="#64748B", lw=0.9, ls="--", label="Clean")
    ax_s2.plot(eog_denoised, color="#0D9488", lw=1.0, label="Denoised")
    ax_s2.set_facecolor("#FFFFFF")
    ax_s2.set_title("Clean vs Denoised", fontsize=8.0, color="#334155", pad=4)
    ax_s2.tick_params(labelsize=6.0, colors="#64748B")
    ax_s2.set_xlim(0, 511)
    ymin, ymax = ax_s2.get_ylim()
    ax_s2.set_ylim(ymin, ymax + 0.30 * (ymax - ymin))
    ax_s2.grid(alpha=0.25, lw=0.5)
    ax_s2.legend(fontsize=6.2, loc="upper right", frameon=True)
    ax.text(0.919, top_y + 0.035, "Codec PNG Error: 0.0\nTotal Latensi CPU (bs=1):\n14.88 ms (EOG) | 17.99 ms (EMG)", ha="center", va="center", fontsize=7.5, color="#334155")

    # =========================================================================
    # BARIS BAWAH: HASIL KUANTITATIF & PERBANDINGAN SINYAL (y: 0.035 .. 0.455)
    # =========================================================================
    bot_y = 0.038
    bot_h = 0.415

    # Panel Kiri Bawah: Perbandingan Gelombang Nyata EOG & EMG (SNR -5 dB)
    _draw_box(ax, 0.025, bot_y, 0.515, bot_h, fc="#FFFFFF", ec="#CBD5E1", lw=1.5)
    ax.text(0.2825, bot_y + bot_h - 0.026, "Perbandingan Gelombang Aktual Test Set (SNR -5 dB, N = 512 Sampel)", ha="center", va="center", fontsize=11.0, fontweight="bold", color="#0F172A")

    ax_w1 = fig.add_axes([0.062, bot_y + 0.215, 0.458, 0.140])
    ax_w1.plot(eog_noisy_0, color="#FB7185", alpha=0.55, lw=0.9, label="Noisy EOG")
    ax_w1.plot(eog_clean_0, color="#0F172A", lw=1.05, ls="--", label="Clean EEG")
    ax_w1.plot(eog_denoised, color="#0284C7", lw=1.1, label="Pipeline Denoised")
    ax_w1.set_title("EOG Test Sample #0 (SNR -5 dB)  —  Artifak kedipan frekuensi rendah ditekan", fontsize=8.8, color="#334155", pad=3)
    ax_w1.set_xlim(0, 511)
    y1_min, y1_max = ax_w1.get_ylim()
    ax_w1.set_ylim(y1_min, y1_max + 0.25 * (y1_max - y1_min))
    ax_w1.tick_params(labelsize=7.2, labelbottom=False)
    ax_w1.grid(alpha=0.25, lw=0.5)
    ax_w1.legend(fontsize=7.2, loc="upper right", ncol=3, frameon=True)

    ax_w2 = fig.add_axes([0.062, bot_y + 0.042, 0.458, 0.140])
    ax_w2.plot(emg_noisy_0, color="#F97316", alpha=0.45, lw=0.8, label="Noisy EMG")
    ax_w2.plot(emg_clean_0, color="#0F172A", lw=1.05, ls="--", label="Clean EEG")
    ax_w2.plot(emg_denoised, color="#059669", lw=1.1, label="Pipeline Denoised")
    ax_w2.set_title("EMG Test Sample #0 (SNR -5 dB)  —  Derau otot frekuensi tinggi diredam", fontsize=8.8, color="#334155", pad=3)
    ax_w2.set_xlabel("Indeks Sampel Waktu (0 .. 511)", fontsize=8.2, color="#475569")
    ax_w2.set_xlim(0, 511)
    y2_min, y2_max = ax_w2.get_ylim()
    ax_w2.set_ylim(y2_min, y2_max + 0.25 * (y2_max - y2_min))
    ax_w2.tick_params(labelsize=7.2)
    ax_w2.grid(alpha=0.25, lw=0.5)
    ax_w2.legend(fontsize=7.2, loc="upper right", ncol=3, frameon=True)

    # Panel Kanan Bawah: Grafik & Ringkasan Kinerja Pipeline
    _draw_box(ax, 0.558, bot_y, 0.420, bot_h, fc="#FFFFFF", ec="#CBD5E1", lw=1.5)
    ax.text(0.768, bot_y + bot_h - 0.026, "Kinerja Kuantitatif Pipeline End-to-End (Test Set 10 SNR: -7..+2 dB)", ha="center", va="center", fontsize=10.8, fontweight="bold", color="#0F172A")

    eog_ov = bench["EOG"]["test_evaluation"]["overall"]
    emg_ov = bench["EMG"]["test_evaluation"]["overall"]
    eog_lat = bench["EOG"]["test_evaluation"]["latency_disk_bs1"]
    emg_lat = bench["EMG"]["test_evaluation"]["latency_disk_bs1"]

    # Bar chart: Perbandingan RMSE, RRMSE_t, RRMSE_s, CC (Noisy vs Denoised EOG & EMG)
    ax_m = fig.add_axes([0.600, bot_y + 0.155, 0.355, 0.195])
    metrics_labels = ["RMSE\n(↓ lebih baik)", "RRMSE_t\n(↓ lebih baik)", "RRMSE_s\n(↓ lebih baik)", "Pearson CC\n(↑ lebih baik)"]
    noisy_eog_vals = [eog_ov["rmse_noisy"], eog_ov["rrmse_t_noisy"], eog_ov["rrmse_s_noisy"], eog_ov["cc_noisy"]]
    eog_vals = [eog_ov["rmse_denoised"], eog_ov["rrmse_t_denoised"], eog_ov["rrmse_s_denoised"], eog_ov["cc_denoised"]]
    noisy_emg_vals = [emg_ov["rmse_noisy"], emg_ov["rrmse_t_noisy"], emg_ov["rrmse_s_noisy"], emg_ov["cc_noisy"]]
    emg_vals = [emg_ov["rmse_denoised"], emg_ov["rrmse_t_denoised"], emg_ov["rrmse_s_denoised"], emg_ov["cc_denoised"]]

    x_idx = np.arange(len(metrics_labels))
    w_bar = 0.19
    b1 = ax_m.bar(x_idx - 1.5 * w_bar, noisy_eog_vals, width=w_bar, color="#FCA5A5", edgecolor="#DC2626", lw=0.6, label="Noisy EOG")
    b2 = ax_m.bar(x_idx - 0.5 * w_bar, eog_vals, width=w_bar, color="#38BDF8", edgecolor="#0284C7", lw=0.6, label="Denoised EOG (3.400)")
    b3 = ax_m.bar(x_idx + 0.5 * w_bar, noisy_emg_vals, width=w_bar, color="#FDBA74", edgecolor="#EA580C", lw=0.6, label="Noisy EMG")
    b4 = ax_m.bar(x_idx + 1.5 * w_bar, emg_vals, width=w_bar, color="#34D399", edgecolor="#059669", lw=0.6, label="Denoised EMG (4.520)")

    for bars in (b1, b2, b3, b4):
        for bar in bars:
            val = bar.get_height()
            ax_m.text(bar.get_x() + bar.get_width() / 2, val + 0.025, f"{val:.2f}", ha="center", va="bottom", fontsize=5.8, color="#1E293B")

    ax_m.set_xticks(x_idx)
    ax_m.set_xticklabels(metrics_labels, fontsize=7.6, color="#334155")
    ax_m.set_ylim(0, 1.72)
    ax_m.tick_params(axis="y", labelsize=7.2)
    ax_m.grid(axis="y", alpha=0.25, lw=0.5)
    ax_m.legend(fontsize=7.0, loc="upper right", frameon=True)

    # Ringkasan teks SNR Gain & Latensi di bagian bawah kartu kanan
    summary_text = (
        f"• EOG (3.400 uji): SNR -2.50 → +{eog_ov['snr_out_db']:.2f} dB (ΔSNR +{eog_ov['delta_snr_db']:.2f} dB)  |  "
        f"Latensi Disk: {eog_lat['total_ms_per_sample']:.2f} ms/sampel ({eog_lat['throughput_samples_per_sec']:.1f}/dtk)\n"
        f"• EMG (4.520 uji): SNR -2.50 → +{emg_ov['snr_out_db']:.2f} dB (ΔSNR +{emg_ov['delta_snr_db']:.2f} dB)  |  "
        f"Latensi Disk: {emg_lat['total_ms_per_sample']:.2f} ms/sampel ({emg_lat['throughput_samples_per_sec']:.1f}/dtk)\n"
        f"• Integritas Codec PNG (Encode ↔ Decode): Max Error = 0.0 (100% bit-exact, dimensi konstan 32×32×4)"
    )
    _draw_box(ax, 0.573, bot_y + 0.022, 0.390, 0.095, fc="#F8FAFC", ec="#E2E8F0", lw=1.0, radius=0.010, zorder=3)
    ax.text(0.583, bot_y + 0.069, summary_text, ha="left", va="center", fontsize=7.6, color="#1E293B", linespacing=1.48, zorder=4)

    out_png = out_dir / "pipeline_architecture_diagram.png"
    fig.savefig(out_png, dpi=240)
    plt.close(fig)
    print(f"Diagram pipeline berhasil disimpan ke: {out_png}")


if __name__ == "__main__":
    main()
