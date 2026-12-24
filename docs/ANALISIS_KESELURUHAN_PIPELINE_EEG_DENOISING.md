# ANALISIS KESELURUHAN PIPELINE EEG DENOISING

## Ringkasan Eksekutif

Dokumen ini menyajikan **analisis komprehensif seluruh pipeline eksperimen** yang telah dijalankan dan tersimpan di repositori lokal (D:\Tsaqib), mencakup:
1. **Benchmark Paper Sejenis (2D SOTA)**: DuoCL, GCTNet, 2D-STFT-UNet (experiments/paper sejenis/benchmark_papers_outputs)
2. **EEGdenoiseNet Paper Baselines (1D Baselines)**: ComplexCNN, SimpleCNN, FCNN, LSTM (experiments/draft/eegdenoisenet_paper_baselines)
3. **Eksperimen 6 Spatial Mapping RGBA PNG + Mini DnCNN 2D (100 Epochs)**: Raster, Morton/Z-Order, Hilbert, Square Spiral, Vogel Spiral, Fermat Spiral (experiments/draft/kaggle_mini_dncnn_2d_image)
4. **Benchmark Transformasi Sinyal ke Citra & Circular Mapping (Signal Level)**: 12 metode global & 15 varian circular (docs/ & 
otebooks/)

Semua eksperimen dievaluasi menggunakan **artefak EOG (gerakan mata)** dan **EMG (aktivitas otot)** pada variasi SNR input -7 dB hingga +2 dB.

---

## TABEL PERBANDINGAN UTAMA (SELURUH METODE TERUJI DI LOKAL)

| Nama Metode | Parameter | CC EOG | RRMSE<sub>T</sub> EOG | RRMSE<sub>S</sub> EOG | CC EMG | RRMSE<sub>T</sub> EMG | RRMSE<sub>S</sub> EMG | Kategori / Sumber |
|-------------|-----------|--------|------------------------|------------------------|--------|------------------------|------------------------|-------------------|
| **DuoCL (Wang et al., 2023)** | 358,465 | **0.9202** | 0.3799 | 0.2603 | **0.8288** | 0.5471 | 0.3645 | 2D SOTA (Paper Sejenis) |
| **GCTNet (Yin et al., 2023)** | 255,937 | 0.9189 | 0.3794 | **0.2544** | 0.8199 | 0.5558 | 0.3842 | 2D SOTA (Paper Sejenis) |
| **2D-STFT-UNet (Lossy 2D)** | 841,857 | 0.9056 | 0.4190 | 0.3062 | 0.8243 | 0.5503 | 0.3679 | 2D SOTA (Paper Sejenis) |
| **ComplexCNN (EEGdenoiseNet)** | 8.45M / 33.6M | 0.9112 | **0.3666** | 0.3637 | 0.7324 | 0.8710 | 1.2571 | 1D Baseline (1024 Hz EMG) |
| **SimpleCNN (EEGdenoiseNet)** | 16.8M / 67.1M | 0.9100 | 0.3758 | 0.3864 | 0.7691 | 0.7084 | 0.8261 | 1D Baseline (1024 Hz EMG) |
| **FCNN (EEGdenoiseNet)** | 1.05M / 4.20M | 0.8481 | 0.5049 | 0.4973 | 0.8390 | **0.5020** | 0.5012 | 1D Baseline |
| **LSTM (EEGdenoiseNet)** | 787K / 3.15M | 0.8493 | 0.5128 | 0.5116 | **0.8396** | 0.5048 | **0.4793** | 1D Baseline |
| **Raster RGBA + Mini DnCNN 2D** | **38,049** | 0.8997 | 0.4225 | 0.2942 | 0.7966 | 0.5841 | 0.3903 | Spatial Mapping 2D (100 Ep) |
| **Morton / Z-Order RGBA + Mini DnCNN 2D** | **38,049** | 0.8854 | 0.4563 | 0.3226 | 0.7697 | 0.6217 | 0.4180 | Spatial Mapping 2D (100 Ep) |
| **Hilbert RGBA + Mini DnCNN 2D** | **38,049** | 0.8746 | 0.4783 | 0.3385 | 0.7575 | 0.6373 | 0.4328 | Spatial Mapping 2D (100 Ep) |
| **Square Spiral RGBA + Mini DnCNN 2D** | **38,049** | 0.8647 | 0.4908 | 0.3378 | 0.7650 | 0.6242 | 0.4216 | Spatial Mapping 2D (100 Ep) |
| **Vogel Golden Spiral RGBA + Mini DnCNN 2D** | **38,049** | 0.8578 | 0.5034 | 0.3503 | 0.6362 | 0.7564 | 0.6160 | Spatial Mapping 2D (100 Ep) |
| **Fermat Spiral RGBA + Mini DnCNN 2D** | **38,049** | 0.8137 | 0.5718 | 0.4115 | 0.7813 | 0.6022 | 0.4131 | Spatial Mapping 2D (100 Ep) |

> **Catatan Pengukuran & Parameter:** 
> - Nilai **bold** = nilai terbaik per kolom (CC tertinggi, RRMSE terendah, atau Parameter tercepat/terefisien).
> - **Ukuran Model**: Mini DnCNN 2D menggunakan hanya **38,049 parameter (~148 KB)**, ~6.7× lebih kecil dari GCTNet, ~9.4× lebih kecil dari DuoCL, dan hingga 1.700× lebih kecil dari SimpleCNN/ComplexCNN.
> - RRMSE<sub>T</sub> = Relative RMSE domain waktu, RRMSE<sub>S</sub> = Relative RMSE domain frekuensi/spektral.
> - Panjang sinyal: Paper Sejenis & Spatial Mapping Mini DnCNN = 512 sampel (256 Hz). EEGdenoiseNet: EOG = 512 sampel (512 Hz), EMG = 1024 sampel (512 Hz).

---

## 1. EKSPERIMEN 6 SPATIAL MAPPING RGBA PNG + MINI DnCNN 2D

Eksperimen ini mengevaluasi pengaruh **pola pemetaan sinyal 1D ke gambar 2D RGBA PNG (32×32×4)** terhadap kemampuan denoising menggunakan model **Mini DnCNN 2D** (hanya **38,049 parameter**) yang dilatih selama 100 Epochs pada Kaggle.

### Hasil Rata-Rata Across SNR (-7 dB s.d. +2 dB)

#### EOG (Gerakan Mata)
| Pola Pemetaan (Mapping) | Parameter | CC Noisy → Denoised | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> | SNR Out (dB) | ΔSNR (dB) | Peringkat EOG |
|-------------------------|-----------|---------------------|-------------------|-------------------|--------------|-----------|---------------|
| **Raster RGBA PNG** | 38,049 | 0.5916 → **0.8997** | **0.4225** | **0.2942** | **7.78 dB** | **+10.28 dB** | 🥇 #1 |
| **Morton / Z-Order RGBA PNG** | 38,049 | 0.5916 → 0.8854 | 0.4563 | 0.3226 | 7.00 dB | +9.50 dB | 🥈 #2 |
| **Hilbert RGBA PNG** | 38,049 | 0.5916 → 0.8746 | 0.4783 | 0.3385 | 6.56 dB | +9.06 dB | 🥉 #3 |
| **Square Spiral RGBA PNG** | 38,049 | 0.5916 → 0.8647 | 0.4908 | 0.3378 | 6.40 dB | +8.90 dB | #4 |
| **Vogel / Golden Spiral RGBA PNG** | 38,049 | 0.5916 → 0.8578 | 0.5034 | 0.3503 | 6.15 dB | +8.65 dB | #5 |
| **Fermat Spiral RGBA PNG** | 38,049 | 0.5916 → 0.8137 | 0.5718 | 0.4115 | 5.00 dB | +7.50 dB | #6 |

#### EMG (Aktivitas Otot)
| Pola Pemetaan (Mapping) | Parameter | CC Noisy → Denoised | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> | SNR Out (dB) | ΔSNR (dB) | Peringkat EMG |
|-------------------------|-----------|---------------------|-------------------|-------------------|--------------|-----------|---------------|
| **Raster RGBA PNG** | 38,049 | 0.5957 → **0.7966** | **0.5841** | **0.3903** | **4.93 dB** | **+7.43 dB** | 🥇 #1 |
| **Fermat Spiral RGBA PNG** | 38,049 | 0.5957 → 0.7813 | 0.6022 | 0.4131 | 4.66 dB | +7.16 dB | 🥈 #2 |
| **Morton / Z-Order RGBA PNG** | 38,049 | 0.5957 → 0.7697 | 0.6217 | 0.4180 | 4.32 dB | +6.82 dB | 🥉 #3 |
| **Square Spiral RGBA PNG** | 38,049 | 0.5957 → 0.7650 | 0.6242 | 0.4216 | 4.31 dB | +6.81 dB | #4 |
| **Hilbert RGBA PNG** | 38,049 | 0.5957 → 0.7575 | 0.6373 | 0.4328 | 4.09 dB | +6.59 dB | #5 |
| **Vogel / Golden Spiral RGBA PNG** | 38,049 | 0.5957 → 0.6362 | 0.7564 | 0.6160 | 2.52 dB | +5.02 dB | #6 |

---

## 2. BENCHMARK PAPER SEJENIS (2D CNN / U-Net Variants)

### Setup Eksperimen
- **Dataset**: EEG denoising sintetis, SNR input -7 hingga +2 dB
- **Arsitektur**: 3 model 2D (DuoCL, GCTNet, 2D-STFT-UNet)
- **Device**: Tesla T4 (Kaggle)
- **Epoch**: 100, Batch: 256
- **Loss**: MSE + Spectral + Correlation

### Hasil Best Epoch (Ringkasan)

#### EOG (Gerakan Mata)
| Model | Parameter | Best Epoch | RMSE | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> | CC | SNR Out (dB) | ΔSNR (dB) |
|-------|-----------|------------|------|-------------------|-------------------|-----|--------------|-----------|
| **GCTNet** | 255,937 | 4 | **0.3943** | **0.3794** | **0.2544** | 0.9189 | **8.79** | **11.29** |
| **DuoCL** | 358,465 | 4 | 0.3947 | 0.3799 | 0.2603 | **0.9202** | 8.77 | 11.27 |
| **2D-STFT-UNet** | 841,857 | 4 | 0.4306 | 0.4190 | 0.3062 | 0.9056 | 7.83 | 10.33 |

#### EMG (Aktivitas Otot)
| Model | Parameter | Best Epoch | RMSE | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> | CC | SNR Out (dB) | ΔSNR (dB) |
|-------|-----------|------------|------|-------------------|-------------------|-----|--------------|-----------|
| **DuoCL** | 358,465 | 3 | **0.5559** | **0.5471** | **0.3645** | **0.8288** | **5.50** | **8.00** |
| **2D-STFT-UNet** | 841,857 | 2 | 0.5586 | 0.5503 | 0.3679 | 0.8243 | 5.43 | 7.93 |
| **GCTNet** | 255,937 | 4 | 0.5638 | 0.5558 | 0.3842 | 0.8199 | 5.32 | 7.82 |

---

## 3. EEGDENOISENET PAPER BASELINES (1D CNN / LSTM)

### Setup Eksperimen
- **Paper**: Zhang et al., *EEGdenoiseNet*, J. Neural Eng. 2021
- **Implementasi**: PyTorch reimplementasi (bukan bobot asli)
- **Kaggle Kernel**: kipss/eegdenoisenet-paper-baselines
- **Device**: Tesla T4, Seed: 42 (1 run)
- **Loss**: MSE, Adam lr=5e-5
- **Panjang Sinyal**: EOG=512 sampel (256 Hz), EMG=1024 sampel (512 Hz)

### Hasil Ringkasan

#### EOG
| Model | Parameter (512) | Best Epoch | RMSE | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> (PSD) | CC | SNR Out | ΔSNR |
|-------|---------------|------------|------|-------------------|------------------------|-----|---------|------|
| **ComplexCNN** | 8,455,424 | 37 | **0.4045** | **0.3666** | **0.3637** | **0.9112** | **9.73** | **+14.73** |
| **SimpleCNN** | 16,815,552 | 38 | 0.4097 | 0.3758 | 0.3864 | 0.9100 | 9.49 | +14.49 |
| **FCNN** | 1,050,624 | 57 | 0.5379 | 0.5049 | 0.4973 | 0.8481 | 6.61 | +11.61 |
| **LSTM** | 787,984 | 100 | 0.5380 | 0.5128 | 0.5116 | 0.8493 | 6.34 | +11.34 |

#### EMG
| Model | Parameter (1024) | Best Epoch | RMSE | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> (PSD) | CC | SNR Out | ΔSNR |
|-------|----------------|------------|------|-------------------|------------------------|-----|---------|------|
| **LSTM** | 3,148,816 | 53 | **0.5307** | 0.5048 | **0.4793** | **0.8396** | 6.84 | +11.84 |
| **FCNN** | 4,198,400 | 52 | 0.5328 | **0.5020** | 0.5012 | 0.8390 | **7.03** | **+12.03** |
| **SimpleCNN** | 67,147,712 | 10 | 0.7234 | 0.7084 | 0.8261 | 0.7691 | 4.15 | +9.15 |
| **ComplexCNN** | 33,621,760 | 9 | 0.8845 | 0.8710 | 1.2571 | 0.7324 | 2.66 | +7.66 |

---

## 4. BENCHMARK TRANSFORMASI SINYAL KE CITRA & CIRCULAR MAPPING (SIGNAL LEVEL)

### Setup Eksperimen
- **Notebook 1**: compare_signal_to_image_methods.ipynb - 12 metode global
- **Notebook 2**: compare_circular_mapping_methods.ipynb - 15 varian circular mapping
- **Data**: Sinyal EEG nyata Dataset Index 0 (EOG SNR -5 dB, idx 0, N=512)
- **Metrik**: Bit-Exact, RMSE, PRD, CC, Spatial Corr 2D, Norm TV, Max Jump, File Size, Latency

### Hasil Terbaik: Hilbert RGBA PNG (Juara Mutlak Transformasi)

| Metrik | Nilai | Peringkat |
|--------|-------|-----------|
| **Bit-Exact** | **100% (Lossless)** | #1 |
| **RMSE** | **0.000000** | #1 (bersama Morton, Raster RGBA, Square Spiral) |
| **Max Jump (L1)** | **1 piksel** | #1 (terbaik) |
| **Spatial Neighbor Corr 2D** | **0.8228** | #1 di kelas lossless |
| **Norm TV 2D** | **0.3572** | #1 di kelas lossless (paling halus) |
| **Ukuran File** | **2.10 KB** | Kompak |
| **Round-trip Latency** | **0.375 ms** | Sangat cepat |

---

## 5. ANALISIS INTEGRATIF & REKOMENDASI ARSITEKTUR

| Skenario | Rekomendasi | Alasan |
|----------|-------------|--------|
| **EOG Denoising - Performa Terbaik** | **DuoCL / GCTNet (Paper Sejenis)** | CC > 0.920, RRMSE_T < 0.380 |
| **EMG Denoising - Performa Terbaik** | **LSTM (EEGdenoiseNet)** atau **DuoCL** | CC 0.8396 (1024 Hz) / 0.8288 (512 Hz) |
| **General Purpose (EOG+EMG)** | **DuoCL (Paper Sejenis)** | Performa tinggi pada kedua artefak secara seimbang |
| **Resource Constrained / Ultra-Lightweight** | **Mini DnCNN 2D (Raster/Morton RGBA)** | Parameter ultra-kecil **38,049 (~148 KB)** dengan CC EOG ~0.90 |
| **Lossless Reconstruction Required** | **Hilbert RGBA PNG + U-Net 2D** | PRD=0%, MaxJump=1 piksel, self-contained |

---

## 6. DAFTAR LENGKAP FILE HASIL EXPERIMEN DI LOKAL

### Paper Sejenis (D:\Tsaqib\experiments\paper sejenis\)
`
benchmark_papers_outputs/
├── ringkasan_paper_sejenis.csv          ← Ringkasan metrik best epoch
├── rekap_per_snr_paper_sejenis.csv      ← Detail per SNR input
├── hasil_test_stft2d_unet_eog.csv       ← Test results per model per artefak
├── hasil_test_stft2d_unet_emg.csv
├── hasil_test_gctnet_eog.csv
├── hasil_test_gctnet_emg.csv
├── hasil_test_duocl_eog.csv
├── hasil_test_duocl_emg.csv
├── history_*.csv                         ← History training per epoch
├── grafik_perbandingan_snr_paper_sejenis.png
├── *.pt                                  ← Model weights
└── analisis_benchmark_paper_sejenis.md  ← Analisis detail paper sejenis
`

### 6 Spatial Mapping Experiments (D:\Tsaqib\experiments\draft\kaggle_mini_dncnn_2d_image\)
`
01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv
02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv
03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv
04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv
05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv
06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv
`

### EEGdenoiseNet Baselines (D:\Tsaqib\experiments\draft\eegdenoisenet_paper_baselines\)
`
eegdenoisenet_paper_baselines/
├── eegdenoisenet_paper_baselines_summary.csv     ← Ringkasan metrik
├── eegdenoisenet_paper_baselines_per_snr.csv     ← Per SNR detail
└── *_run1_history.csv                            ← History per model
`

### Signal-to-Image & Circular Mapping (D:\Tsaqib\docs\ & D:\Tsaqib\notebooks\)
`
docs/
├── REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md        ← Kompendium lengkap (UTAMA)
├── SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md
├── ANALISIS_6_MAPPING_ISO_UNET.md
├── ANALISIS_6_MAPPING_PATCH_ATTENTION.md
├── ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md
└── ANALISIS_KESELURUHAN_PIPELINE_EEG_DENOISING.md  ← FILE INI
`

---

*Dokumen ini digenerate dari analisis seluruh folder hasil eksperimen lokal.*
*Timestamp: December 2026*
*Workspace: D:\Tsaqib*
