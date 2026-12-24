# Tabel Hasil Keseluruhan Riset

Dokumen ini mengumpulkan tabel hasil kuantitatif yang dilaporkan dalam dokumen riset workspace. Nilai dipertahankan sesuai sumber masing-masing; protokol eksperimen berbeda, sehingga tabel antar-arsitektur tidak boleh dianggap sebagai satu benchmark langsung kecuali dinyatakan demikian.

**Cakupan audit ini:** selain enam-pemetaan Mini-DnCNN, HilbertCAE, PatchAttention, dan IsoUNet, tabel tambahan di bawah merangkum run eksperimen lain yang memiliki CSV hasil di workspace. Run dengan format target, decode, jumlah epoch, atau metode metrik berbeda dipisah sebagai ablation, bukan dicampur sebagai ranking langsung. Angka ringkasan yang dihitung dari CSV dirata-ratakan lintas 10 level SNR yang tersedia.

## 1. Benchmark transformasi sinyal 1D ke citra 2D

Hasil pada satu sinyal contoh `N=512`, SNR `-5 dB`. Sumber: [Rekap Komprehensif Pembahasan Riset](../REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md).

| Metode | Ukuran representasi | Rekonstruksi | RMSE | Max Jump | Korelasi tetangga 2D | Norm TV 2D | Ukuran berkas |
| :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: |
| Hilbert RGBA PNG | `32×32×4` | Bit-exact | 0 | 1 | 0.8228 | 0.3572 | 2.10 KB |
| Square Spiral RGBA PNG | `32×32×4` | Bit-exact | 0 | 1 | 0.5409 | 0.6020 | 2.12 KB |
| Morton/Z-Order RGBA PNG | `32×32×4` | Bit-exact | 0 | 16 | 0.8172 | 0.3818 | 2.01 KB |
| Raster RGBA PNG | `32×32×4` | Bit-exact | 0 | 32 | 0.7205 | 0.4655 | 1.99 KB |
| Raster Gray8 PNG | `32×32` | Lossy | 0.010920 | 32 | 0.7205 | 0.4655 | 0.48 KB |
| SWT 2D Coefficients (Haar 4L) | `5×512` | Dilaporkan lossy* | 0.000000* | — | 0.6782 | 0.3153 | 10.37 KB |
| STFT Complex (R+I+L) | `3×33×33` | Dilaporkan lossy* | 0.000000* | — | 0.8550 | 0.1627 | 13.20 KB |
| STFT Magnitude + Griffin-Lim | `33×33` | Lossy | 2.662886 | — | 0.8550 | 0.1627 | 4.48 KB |
| CWT Scalogram (Morlet) | `32×512` | Lossy | 1.512942 | — | 0.9625 | 0.1107 | 65.66 KB |
| GASF `[0,1]` | `512×512` | Lossy | 0.000002 | — | 0.9911 | 0.0883 | 1,048.7 KB |
| MTF | `512×512` | Tidak invertibel | — | — | 0.8260 | 0.2406 | 1,048.7 KB |
| Recurrence Plot | `512×512` | Tidak invertibel | — | — | 0.6431 | 0.2800 | 18.48 KB |

`*` Status dan RMSE sebagaimana tercantum dalam laporan sumber; perlu diperiksa kembali pada artefak benchmark sebelum publikasi.

## 2. Mini-DnCNN — enam pemetaan

Rata-rata test set pada 10 level SNR (`-7` hingga `+2 dB`). Sumber: [Kesimpulan RGBA PNG dan Benchmark Mapping](../KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md).

Angka bagian ini berasal dari seri benchmark enam pemetaan `experiments/draft/kaggle_mini_dncnn/`. Run Mini-DnCNN Hilbert terpisah dengan loss citra 2D dan output yang tersimpan di `experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/` diringkas tersendiri pada Bagian 8; jangan anggap kedua run sebagai satu baris hasil.

### EOG

| Peringkat | Pemetaan | Grid | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster RGBA PNG | `32×32` | 0.4363 | 0.4225 | 0.2942 | 0.8997 | 7.78 dB | +10.28 dB |
| 2 | Morton/Z-Order RGBA | `32×32` | 0.4650 | 0.4563 | 0.3226 | 0.8854 | 7.00 dB | +9.50 dB |
| 3 | Hilbert RGBA PNG | `32×32` | 0.4811 | 0.4743 | 0.3428 | 0.8766 | 6.62 dB | +9.12 dB |
| 4 | Square Spiral RGBA | `32×32` | 0.5022 | 0.4908 | 0.3378 | 0.8647 | 6.40 dB | +8.90 dB |
| 5 | Vogel/Golden Spiral | `64×64` | 0.5136 | 0.5034 | 0.3503 | 0.8578 | 6.15 dB | +8.65 dB |
| 6 | Fermat Spiral RGBA | `64×64` | 0.5802 | 0.5718 | 0.4115 | 0.8137 | 5.00 dB | +7.50 dB |
| Baseline | Noisy (tanpa denoising) | — | 1.4076 | 1.0000 | 1.0000 | 0.5916 | -2.50 dB | +0.00 dB |

### EMG

| Peringkat | Pemetaan | Grid | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster RGBA PNG | `32×32` | 0.5925 | 0.5841 | 0.3903 | 0.7966 | 4.93 dB | +7.43 dB |
| 2 | Fermat Spiral RGBA | `64×64` | 0.6101 | 0.6022 | 0.4131 | 0.7813 | 4.66 dB | +7.16 dB |
| 3 | Morton/Z-Order RGBA | `32×32` | 0.6266 | 0.6217 | 0.4180 | 0.7697 | 4.32 dB | +6.82 dB |
| 4 | Square Spiral RGBA | `32×32` | 0.6297 | 0.6242 | 0.4216 | 0.7650 | 4.31 dB | +6.81 dB |
| 5 | Hilbert RGBA PNG | `32×32` | 0.6398 | 0.6354 | 0.4424 | 0.7597 | 4.11 dB | +6.61 dB |
| 6 | Vogel/Golden Spiral | `64×64` | 0.7587 | 0.7564 | 0.6160 | 0.6362 | 2.52 dB | +5.02 dB |
| Baseline | Noisy (tanpa denoising) | — | 1.4076 | 1.0000 | 1.0000 | 0.5957 | -2.50 dB | +0.00 dB |

## 3. Pipeline Dosen + HilbertCAE — enam pemetaan

Rata-rata test set: EOG `3.400` sampel, EMG `4.520` sampel, 10 level SNR (`-7` hingga `+2 dB`). Sumber: [Analisis Pipeline Dosen + HilbertCAE](../ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md).

### EOG

| Peringkat | Pemetaan | Grid | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR | Latensi PNG/SNR (dtk) |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 8 | 0.4146 | 0.4002 | 0.2756 | 0.9110 | 8.31 dB | +10.81 dB | 0.2715 |
| 2 | Morton Z-Order | `32×32×4` | 8 | 0.4237 | 0.4115 | 0.2804 | 0.9071 | 8.00 dB | +10.50 dB | 0.2761 |
| 3 | Vogel Spiral | `64×64×4` | 57 | 0.4286 | 0.4155 | 0.2890 | 0.9036 | 7.93 dB | +10.43 dB | 0.6251 |
| 4 | Hilbert | `32×32×4` | 11 | 0.4395 | 0.4291 | 0.2960 | 0.8999 | 7.59 dB | +10.09 dB | 0.3440 |
| 5 | Square Spiral | `32×32×4` | 11 | 0.4718 | 0.4624 | 0.3333 | 0.8842 | 6.91 dB | +9.41 dB | 0.3134 |
| 6 | Fermat Spiral | `64×64×4` | 17 | 0.5032 | 0.4953 | 0.3526 | 0.8656 | 6.26 dB | +8.76 dB | 0.6317 |
| Pembanding | HilbertUNet dosen | `32×32×4` | — | 0.4429 | 0.4295 | 0.2823 | 0.8986 | 7.60 dB | +10.10 dB | — |

### EMG

| Peringkat | Pemetaan | Grid | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR | Latensi PNG/SNR (dtk) |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 15 | 0.5932 | 0.5863 | 0.3871 | 0.8038 | 4.87 dB | +7.37 dB | 0.3589 |
| 2 | Morton Z-Order | `32×32×4` | 17 | 0.5981 | 0.5925 | 0.3951 | 0.7986 | 4.75 dB | +7.25 dB | 0.3686 |
| 3 | Fermat Spiral | `64×64×4` | 22 | 0.6124 | 0.6065 | 0.3999 | 0.7887 | 4.56 dB | +7.06 dB | 0.9026 |
| 4 | Hilbert | `32×32×4` | 31 | 0.6213 | 0.6160 | 0.4098 | 0.7809 | 4.40 dB | +6.90 dB | 0.4668 |
| 5 | Square Spiral | `32×32×4` | 37 | 0.6238 | 0.6191 | 0.4079 | 0.7763 | 4.37 dB | +6.87 dB | 0.4227 |
| 6 | Vogel Spiral | `64×64×4` | 14 | 0.7615 | 0.7593 | 0.6014 | 0.6395 | 2.48 dB | +4.98 dB | 0.8180 |
| Pembanding | HilbertUNet dosen | `32×32×4` | — | 0.6364 | 0.6266 | 0.4203 | 0.7728 | 4.20 dB | +6.70 dB | — |

## 4. PatchAttentionDenoiser — enam pemetaan

Model patch `4×4`, `100` epoch. Sumber: [Analisis Patch Attention](../ANALISIS_6_MAPPING_PATCH_ATTENTION.md).

### EOG

| Peringkat | Pemetaan | Grid | Patch utuh `4×4` | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 0/32 | 4 | 0.4172 | 0.4030 | 0.2707 | 0.9093 | 8.26 dB | +10.76 dB |
| 2 | Morton Z-Order | `32×32×4` | 32/32 | 6 | 0.4238 | 0.4111 | 0.2854 | 0.9063 | 8.02 dB | +10.52 dB |
| 3 | Fermat Spiral | `64×64×4` | — | 8 | 0.4241 | 0.4120 | 0.2847 | 0.9054 | 8.00 dB | +10.50 dB |
| 4 | Hilbert | `32×32×4` | 32/32 | 4 | 0.4324 | 0.4216 | 0.2946 | 0.9017 | 7.76 dB | +10.26 dB |
| 5 | Square Spiral | `32×32×4` | 0/21 | 10 | 0.4466 | 0.4333 | 0.2884 | 0.8966 | 7.56 dB | +10.06 dB |
| 6 | Vogel Spiral | `64×64×4` | — | 22 | 0.4494 | 0.4336 | 0.2919 | 0.8951 | 7.62 dB | +10.12 dB |

### EMG

| Peringkat | Pemetaan | Grid | Patch utuh `4×4` | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Morton Z-Order | `32×32×4` | 32/32 | 7 | 0.5924 | 0.5857 | 0.3856 | 0.8017 | 4.87 dB | +7.37 dB |
| 2 | Fermat Spiral | `64×64×4` | — | 12 | 0.6070 | 0.6015 | 0.4007 | 0.7904 | 4.61 dB | +7.11 dB |
| 3 | Raster Scan | `32×32×4` | 0/32 | 7 | 0.6093 | 0.6039 | 0.4041 | 0.7888 | 4.58 dB | +7.08 dB |
| 4 | Hilbert | `32×32×4` | 32/32 | 8 | 0.6128 | 0.6069 | 0.4069 | 0.7854 | 4.54 dB | +7.04 dB |
| 5 | Square Spiral | `32×32×4` | 0/21 | 12 | 0.6246 | 0.6201 | 0.4112 | 0.7767 | 4.34 dB | +6.84 dB |
| 6 | Vogel Spiral | `64×64×4` | — | 72 | 0.6424 | 0.6389 | 0.4341 | 0.7614 | 4.03 dB | +6.53 dB |

## 5. IsoUNet — enam pemetaan

Model simetris `3×3`, `100` epoch. Tabel memuat hasil test set lintas 10 level SNR; status training disertakan karena beberapa run mengalami NaN atau divergensi. Sumber: [Analisis IsoUNet](../ANALISIS_6_MAPPING_ISO_UNET.md).

### EOG

| Peringkat | Pemetaan | Grid | Best Epoch | Status | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 41 | Stabil | 0.4945 | 0.4779 | 0.3300 | 0.8703 | 6.77 dB | +9.27 dB |
| 2 | Morton Z-Order | `32×32×4` | 94 | Stabil | 0.5781 | 0.5725 | 0.3954 | 0.8152 | 4.97 dB | +7.47 dB |
| 3 | Hilbert | `32×32×4` | 49 | NaN epoch 61 | 0.5851 | 0.5799 | 0.4062 | 0.8116 | 4.86 dB | +7.36 dB |
| 4 | Fermat Spiral | `64×64×4` | 3 | Divergen epoch 60 | 0.7086 | 0.7037 | 0.5616 | 0.7149 | 3.16 dB | +5.66 dB |
| 5 | Vogel Spiral | `64×64×4` | 8 | Divergen epoch 20 | 0.7891 | 0.7838 | 0.5696 | 0.6558 | 2.27 dB | +4.77 dB |
| 6 | Square Spiral | `32×32×4` | 3 | NaN epoch 7 | 1.1753 | 1.1695 | 0.8843 | 0.5803 | -0.94 dB | +1.56 dB |

### EMG

| Peringkat | Pemetaan | Grid | Best Epoch | Status | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 89 | Stabil | 0.6214 | 0.6155 | 0.4216 | 0.7750 | 4.43 dB | +6.93 dB |
| 2 | Fermat Spiral | `64×64×4` | 79 | Stabil | 0.6341 | 0.6279 | 0.4424 | 0.7732 | 4.26 dB | +6.76 dB |
| 3 | Hilbert | `32×32×4` | 100 | Stabil | 0.6573 | 0.6529 | 0.4528 | 0.7477 | 3.86 dB | +6.36 dB |
| 4 | Morton Z-Order | `32×32×4` | 14 | NaN epoch 63 | 0.6942 | 0.6906 | 0.5185 | 0.7139 | 3.35 dB | +5.85 dB |
| 5 | Square Spiral | `32×32×4` | 16 | Stabil (stagnan) | 0.7003 | 0.6977 | 0.5181 | 0.7104 | 3.25 dB | +5.75 dB |
| 6 | Vogel Spiral | `64×64×4` | 73 | Stabil | 0.7791 | 0.7772 | 0.6468 | 0.6200 | 2.26 dB | +4.76 dB |

## 6. PureRGBA Mini-DnCNN — masukan langsung 4-kanal RGBA PNG

Eksperimen ini berbeda dari tabel-tabel sebelumnya: model menerima langsung empat kanal piksel `R,G,B,A` hasil PNG Hilbert sebagai nilai citra `[0,1]`, lalu memprediksi keluaran RGBA. Angka berikut adalah rata-rata lintas 10 level SNR (`-7` hingga `+2 dB`) dari [ringkasan hasil PureRGBA](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv). Evaluasi sinyal menggunakan keluaran yang telah disanitasi sesuai laporan eksperimen.

| Artefak | Model | PSNR citra noisy (dB) | PSNR citra denoised (dB) | Non-finite (%) | Spike `|x|>100` (%) | CC sinyal tersanitasi | SNR sinyal tersanitasi (dB) | ΔSNR tersanitasi (dB) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | PureRGBA Mini-DnCNN (`4→4`) | 11.6299 | 14.4196 | 0.0419 | 48.8830 | 0.5074 | -36.8230 | -34.3230 |
| EMG | PureRGBA Mini-DnCNN (`4→4`) | 11.4817 | 14.3648 | 0.0109 | 47.1001 | 0.5081 | -36.6877 | -34.1877 |

| Artefak | SNR input (dB) | PSNR citra noisy (dB) | PSNR citra denoised (dB) | Spike `|x|>100` (%) | CC sinyal tersanitasi | SNR sinyal tersanitasi (dB) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | -7 | 11.4821 | 14.3082 | 49.4238 | 0.4305 | -36.8545 |
| EOG | -5 | 11.5286 | 14.3545 | 49.3463 | 0.4653 | -36.8548 |
| EOG | 0 | 11.7178 | 14.4823 | 48.4794 | 0.5487 | -36.7963 |
| EOG | +2 | 11.8215 | 14.5370 | 47.8694 | 0.5797 | -36.7509 |
| EMG | -7 | 11.3352 | 14.2218 | 47.7975 | 0.4048 | -36.7523 |
| EMG | -5 | 11.3865 | 14.2836 | 47.5854 | 0.4595 | -36.7326 |
| EMG | 0 | 11.5741 | 14.4466 | 46.5561 | 0.5589 | -36.6371 |
| EMG | +2 | 11.6588 | 14.5088 | 46.1339 | 0.5863 | -36.5974 |

## 7. Ringkasan pemenang per arsitektur

Angka di bawah adalah hasil yang dilaporkan pada dokumen tiap eksperimen; konfigurasi dan protokol tidak identik.

| Arsitektur/eksperimen | Pemenang EOG (CC / ΔSNR) | Pemenang EMG (CC / ΔSNR) |
| :--- | :--- | :--- |
| Mini-DnCNN | Raster (`0.8997` / `+10.28 dB`) | Raster (`0.7966` / `+7.43 dB`) |
| Pipeline Dosen + HilbertCAE | Raster (`0.9110` / `+10.81 dB`) | Raster (`0.8038` / `+7.37 dB`) |
| PatchAttentionDenoiser | Raster (`0.9093` / `+10.76 dB`) | Morton (`0.8017` / `+7.37 dB`) |
| IsoUNet | Raster (`0.8703` / `+9.27 dB`) | Raster (`0.7750` / `+6.93 dB`) |

## 8. Run tambahan Mini-DnCNN Hilbert — loss citra 2D

Run ini menggunakan notebook `experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/mini_dncnn_hilbert_denoiser.ipynb`, 38.049 parameter, 100 epoch, mapping Hilbert, dan evaluasi sinyal setelah pipeline PNG. Nilai berikut dihitung dari CSV output run tersebut; protokol/run ini berbeda dari benchmark enam pemetaan pada Bagian 2.

| Artefak | Mapping | Grid/input | Epoch terbaik | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR out | Mean ΔSNR |
| :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | Hilbert | `32×32`, amplitudo + mask | 13 | 0.4854 | 0.4783 | 0.3385 | 0.8746 | 6.56 dB | +9.06 dB |
| EMG | Hilbert | `32×32`, amplitudo + mask | 20 | 0.6418 | 0.6373 | 0.4328 | 0.7575 | 4.09 dB | +6.59 dB |

Sumber: [`ringkasan_rata_rata_eog_emg_100ep.csv`](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv). Run ini tidak sama dengan angka Hilbert Mini-DnCNN pada Bagian 2 (`CC=0.8766` EOG dan `0.7597` EMG); angka Bagian 2 dipertahankan sebagai hasil run mapping benchmarknya sendiri.

## 9. Ablation citra Base-256 — CAE, DnCNN, U-Net

Model menerima citra Hilbert fixed-point Base-256 RGBA 4-kanal (`4→4`), rentang konfigurasi `[-40,+40] µV`, dan mengoptimalkan loss citra 2D. Notebook yang tersedia menetapkan **5 epoch**, bukan 100. RMSE/CC/SNR adalah metrik sinyal setelah decode; composite PSNR adalah metrik citra khusus representasi Base-256 dan tidak boleh dibandingkan langsung dengan PSNR RGBA IEEE-754 mentah.

| Artefak | Model | Parameter | Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR out | Mean ΔSNR | Composite PSNR denoised |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | PureImageCAE | 163,460 | 5 | 0.5052 | 0.4984 | 0.3531 | 0.8635 | 6.19 dB | +8.69 dB | 44.02 dB |
| EOG | PureImageDnCNN | 47,716 | 5 | 0.5643 | 0.5595 | 0.3919 | 0.8255 | 5.16 dB | +7.66 dB | 43.07 dB |
| EOG | PureImageUNet | 664,676 | 5 | 0.4658 | 0.4560 | 0.3169 | 0.8849 | 7.05 dB | +9.55 dB | 44.74 dB |
| EMG | PureImageCAE | 163,460 | 5 | 0.6203 | 0.6160 | 0.4267 | 0.7805 | 4.36 dB | +6.86 dB | 42.30 dB |
| EMG | PureImageDnCNN | 47,716 | 5 | 0.6820 | 0.6789 | 0.4788 | 0.7295 | 3.49 dB | +5.99 dB | 41.48 dB |
| EMG | PureImageUNet | 664,676 | 5 | 0.6266 | 0.6215 | 0.4234 | 0.7737 | 4.30 dB | +6.80 dB | 42.22 dB |

Nilai metrik sinyal dihitung dengan merata-ratakan baris SNR dalam [`rekap_semua_model_eog_emg_base256.csv`](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv); hitungan parameter dan konfigurasi berada di [`pure_image_base256_rgba_denoiser.ipynb`](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_rgba_denoiser.ipynb).

## 10. Ablation Base-256 RGBA — FixedPoint Mini-DnCNN

Model fixed-point Base-256 RGBA `4→4`, 47.716 parameter, 100 epoch. Nilai sinyal berasal dari ringkasan sepuluh level SNR; composite PSNR citra menurun setelah denoising pada kedua artefak, walaupun metrik sinyal membaik. Karena itu, interpretasikan hasil ini menurut domain metriknya, bukan sebagai kemenangan kualitas citra.

| Artefak | Mapping | Grid | Parameter | Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR out | Mean ΔSNR | Composite PSNR noisy → denoised |
| :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | Hilbert Base-256 | `32×32×4` | 47,716 | 100 | 0.5029 | 0.4961 | 0.3512 | 0.8643 | 6.23 dB | +8.73 dB | 13.78 → 11.23 dB |
| EMG | Hilbert Base-256 | `32×32×4` | 47,716 | 100 | 0.6449 | 0.6408 | 0.4413 | 0.7559 | 4.03 dB | +6.53 dB | 13.76 → 11.45 dB |

Sumber: [`ringkasan_rata_rata_base256_rgba_100ep.csv`](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) dan [`base256_rgba_mini_dncnn_hilbert_denoiser.ipynb`](../../experiments/draft/kaggle_base256_rgba_dncnn/base256_rgba_mini_dncnn_hilbert_denoiser.ipynb).

## 11. PureImageUNet — perbandingan domain citra model 4-kanal

Run Hilbert fixed-point Base-256 `4→4`, 664.676 parameter. Ringkasan adalah rata-rata lintas sepuluh SNR dan sama dengan baris PureImageUNet pada Bagian 9, tetapi ditampilkan lagi sebagai ringkasan model karena tabel eksperimen ini juga membandingkan CAE dan DnCNN. Jangan menghitung bagian ini sebagai run independen tambahan.

| Artefak | PSNR composite noisy → denoised | RMSE noisy → denoised | RRMSE_t | RRMSE_s | CC noisy → denoised | SNR out | ΔSNR |
| :--- | :---: | :---: | ---: | ---: | :---: | ---: | ---: |
| EOG | 35.56 → 44.74 dB | 1.4076 → 0.4658 | 0.4560 | 0.3169 | 0.5916 → 0.8849 | 7.05 dB | +9.55 dB |
| EMG | 35.56 → 42.22 dB | 1.4076 → 0.6266 | 0.6215 | 0.4234 | 0.5957 → 0.7737 | 4.30 dB | +6.80 dB |

## 12. Pure-image Byte-Classifier CAE/UNet — ringkasan test

Eksperimen byte-classifier ini mengklasifikasikan byte IEEE-754 teratas dan mengemas kembali output setara bfloat16; ia bukan prediksi amplitudo float kontinu seperti Mini-DnCNN. Nilai dirata-ratakan atas sepuluh level SNR, dengan mean atas baris SNR dan fallback noisy untuk posisi non-finite seperti yang diterapkan pipeline. Karena itu, interpretasikan sebagai ablation presisi/representasi, bukan ranking langsung melawan model continuous-float. ByteClassifierCAE hanya memiliki hasil EOG; hasil EMG tidak ditemukan pada artefak yang diaudit.

| Artefak | Model/konfigurasi | Parameter | Epoch | Sampel test | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR out | Mean ΔSNR | Akurasi byte-3 / byte-2 | Non-finite sampel |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| EOG | ByteClassifierCAE small; median decode | 490,080 | 5 | 3,400 | 0.8367 | 0.8340 | 0.5232 | 0.5910 | 1.61 dB | +4.11 dB | 0.3950 / 0.0054 | 0.00% |
| EOG | ByteClassifierUNet small; argmax decode (dipilih pada validasi) | 536,160 | 100 | 3,400 | 0.6683 | 0.6623 | 0.4523 | 0.7575 | 3.68 dB | +6.18 dB | 0.5102 / 0.0068 | 0.00% |
| EMG | ByteClassifierUNet small; median decode (dipilih pada validasi) | 536,160 | 100 | 4,520 | 0.8063 | 0.8037 | 0.5183 | 0.6280 | 1.96 dB | +4.46 dB | 0.4181 / 0.0055 | 0.00% |

Sumber: CSV ringkasan dan CSV test per artefak di `experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/` dan `experiments/draft/kaggle_byteclf_unet*/kaggle_100ep_results/byteclf_outputs/`; konfigurasi parameter di notebook dan log ByteClassifierUNet. Metric `Acc_B3/B2` mengukur klasifikasi byte, bukan akurasi denoising sinyal.

## 13. Base-256 per-image metrics — semua model × artefak

Tabel tambahan ini memperlihatkan metrik PSNR citra (composite dan raw RGBA) bersama metrik sinyal per artefak dan arsitektur. Run memakai Hilbert fixed-point Base-256 `32×32×4`, rentang ±40 µV, dan **5 epoch**; seluruh angka dirata-ratakan lintas SNR `-7…+2 dB`. Composite PSNR menilai proyeksi intensitas Base-256; raw RGBA PSNR menilai kanal byte mentah. Keduanya bukan pengganti metrik sinyal dan tidak dapat dibandingkan langsung dengan PSNR eksperimen IEEE-754.

| Artefak | Model | RMSE sinyal | RRMSE_t | RRMSE_s | CC | ΔSNR | Composite PSNR citra | Raw RGBA PSNR citra |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | PureImageCAE | 0.5052 | 0.4984 | 0.3531 | 0.8635 | +8.69 dB | 44.02 dB | 8.11 dB |
| EOG | PureImageDnCNN | 0.5643 | 0.5595 | 0.3919 | 0.8255 | +7.66 dB | 43.07 dB | 9.19 dB |
| EOG | PureImageUNet | 0.4658 | 0.4560 | 0.3169 | 0.8849 | +9.55 dB | 44.74 dB | 8.91 dB |
| EMG | PureImageCAE | 0.6203 | 0.6160 | 0.4267 | 0.7805 | +6.86 dB | 42.30 dB | 8.30 dB |
| EMG | PureImageDnCNN | 0.6820 | 0.6789 | 0.4788 | 0.7295 | +5.99 dB | 41.48 dB | 12.09 dB |
| EMG | PureImageUNet | 0.6266 | 0.6215 | 0.4234 | 0.7737 | +6.80 dB | 42.22 dB | 8.99 dB |

Sumber per-SNR: [`rekap_semua_model_eog_emg_base256.csv`](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv). Parameter: CAE 163,460; DnCNN 47,716; U-Net 664,676. Ringkasan parameter/epoch tersedia pada [notebook PureImage Base-256](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_rgba_denoiser.ipynb).

## 14. Baseline Plain 2D CNN — EOG saja

Run ini adalah eksperimen EOG awal 5 epoch pada Hilbert RGBA IEEE-754, input amplitudo+mask, 38,049 parameter. CSV hanya berisi EOG; tidak ada hasil EMG di direktori keluaran. Nilai ringkasan dihitung dari sepuluh baris SNR.

| Artefak | Model | Epoch | RMSE | RRMSE_t | RRMSE_s | CC | SNR out | ΔSNR |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | Plain 2D CNN, Hilbert | 5 | 0.4973 | 0.4900 | 0.3424 | 0.8673 | 6.35 dB | +8.85 dB |

Sumber: [`hasil_test_eog_plain_2d_cnn.csv`](../../experiments/draft/kaggle_plain_2d_cnn/plain_cnn_outputs/hasil_test_eog_plain_2d_cnn.csv) dan [notebook Plain 2D CNN](../../experiments/draft/kaggle_plain_2d_cnn/plain_2d_cnn_hilbert_denoiser.ipynb).

## 15. Metrik tambahan per SNR yang tersedia

Bagian utama di atas melaporkan rata-rata per-SNR untuk ringkasan yang telah dipublikasikan. Beberapa CSV berisi tabel setiap level SNR secara lengkap. File tersebut dipertahankan sebagai sumber granular agar tabel root tidak dipenuhi salinan 10 baris per run:

- Plain 2D CNN EOG: `experiments/draft/kaggle_plain_2d_cnn/plain_cnn_outputs/hasil_test_eog_plain_2d_cnn.csv`
- PureImage Base-256: `experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv` (EOG/EMG × CAE/DnCNN/U-Net, 10 SNR per kombinasi)
- ByteClassifier: `experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae.csv`, `experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet.csv`, dan `experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet.csv`
- Run enam-pemetaan: CSV `hasil_test_*` per pemetaan/model berada di `experiments/draft/kaggle_mini_dncnn/`, `experiments/kaggle_dosen_pipeline_cae/`, `experiments/kaggle_patch_attention/`, dan `experiments/kaggle_iso_unet/`.

## Sumber tabel

- [Rekap Komprehensif Pembahasan Riset](../REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md)
- [Kesimpulan RGBA PNG dan Benchmark Mapping](../KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md)
- [Pipeline Dosen + HilbertCAE](../ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md)
- [PatchAttentionDenoiser](../ANALISIS_6_MAPPING_PATCH_ATTENTION.md)
- [IsoUNet](../ANALISIS_6_MAPPING_ISO_UNET.md)
- [PureRGBA Mini-DnCNN notebook](../../experiments/draft/kaggle_pure_rgba_dncnn/pure_rgba_mini_dncnn_hilbert_denoiser.ipynb) dan [CSV ringkasan hasil](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv)
- [PureImage Base-256 experiment](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_rgba_denoiser.ipynb)
- [Base-256 RGBA Mini-DnCNN experiment](../../experiments/draft/kaggle_base256_rgba_dncnn/base256_rgba_mini_dncnn_hilbert_denoiser.ipynb)
- [ByteClassifierCAE experiment](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_hilbert_rgba_denoiser.ipynb)
- [ByteClassifierUNet EOG](../../experiments/draft/kaggle_byteclf_unet/byteclf_unet_hilbert_rgba_denoiser.ipynb) and [ByteClassifierUNet EMG](../../experiments/draft/kaggle_byteclf_unet_emg/byteclf_unet_hilbert_rgba_emg_denoiser.ipynb)
- [Bitflip RGBA Mini-DnCNN experiment](../../experiments/draft/kaggle_bitflip_rgba_dncnn/bitflip_rgba_mini_dncnn_hilbert_denoiser.ipynb)
- [Plain 2D CNN EOG baseline](../../experiments/draft/kaggle_plain_2d_cnn/plain_2d_cnn_hilbert_denoiser.ipynb)
