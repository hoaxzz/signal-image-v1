# Simpulan Hasil Running Kaggle `mini_dncnn_dualpath_6mappings_v5_final` (`v5 Final`)

Dokumen ini merangkum seluruh hasil eksekusi Kaggle yang telah di-*pull* ke lokal pada folder [`draft/mini_dncnn_dualpath_6mappings_v5_final`](.), mencakup konfigurasi arsitektur & pelatihan, rekap performa 6 pemetaan tunggal + 2 skema *Multi-Mapping Ensemble* pada artefak **EOG** dan **EMG**, rincian performa lintas 10 level SNR (`-7` s.d. `+2 dB`), audit dinamika konvergensi (`history`), perbandingan terhadap `v4`, serta inventaris artefak lokal.

---

## 1. Identitas Run, Lingkungan Eksekusi, & Spesifikasi Pipeline

| Komponen | Spesifikasi Terverifikasi dari Notebook & Metadata Pulled |
| :--- | :--- |
| **Kernel Kaggle** | `akipss/mini-dncnn-dualpath-6mappings-v5-final` (`id_no: 152231695`) |
| **Sumber Dataset** | `akipss/syntetic-data-construction` (`N = 512` sampel/segmen, SNR `-7` s.d. `+2 dB`) |
| **Split Data (*Zero Leakage*)** | **EOG:** `27.200` Train / `3.400` Val / `3.400` Test • **EMG:** `36.110` Train / `4.510` Val / `4.520` Test |
| **Perangkat Keras & Presisi** | `Tesla T4 x2` (`nn.DataParallel`, `AMP FP16 = True`, `SEED = 42`) |
| **Total Waktu Eksekusi** | **275,2 menit** (~4 jam 35 menit) untuk seluruh 12 sesi training + evaluasi ensemble |
| **Representasi & Codec** | **RGBA PNG Lossless IEEE-754** (`Max Err = 4.77e-07` pada `32×32` & `64×64` di seluruh 6 mapping) |
| **Normalisasi** | `noisy_std` (`scale = std(y)` dihitung dari sinyal berderau saja, tertanam di slot padding PNG) |
| **Kanal Input Model (5 Kanal)** | `[Amplitudo Ternormalisasi, Masker Aktif, tau, sin(pi*tau), cos(pi*tau)]` |
| **Kebijakan Grid (`adaptive`)** | **EOG:** `64×64` untuk `Fermat` & `Vogel`, `32×32` untuk 4 lainnya • **EMG:** `32×32` untuk seluruh 6 mapping |
| **Arsitektur** | `Dual-Path Topology-Aware MiniDnCNN`: Head `3×3` → 6× `DualPathDilatedBlock2D` (dilasi `[1, 2, 4, 8, 4, 2]`, `3×3` dilated + `1×1` local + `GroupNorm` + `GELU`) → `SEBlock2D` → Tail `3×3` |
| **Kapasitas Parameter** | Cell 5 demo mencetak `120.126` param (`hidden=44`); model aktual yang dilatih di Cell 9 memakai `hidden=48` (**`142.663` parameter**, ~`557,3 KB`) |
| **Kriteria Checkpoint & Early Stop** | `val_composite = val_rrmse_t + val_rrmse_s - 0.25 * val_cc` (`epoch >= 20`, `ReduceLROnPlateau` factor `0.5`, patience `4`) |

### Hyperparameter & Bobot Loss Hibrida Per-Artefak

| Parameter | EOG | EMG |
| :--- | :---: | :---: |
| `epochs` / `warmup` / `patience` | `55` / `3` / `14` | `60` / `4` / `16` |
| `batch_size` / `lr` / `min_lr` | `256` / `2.0e-3` / `5.0e-5` | `256` / `9.0e-4` / `3.0e-5` |
| `weight_decay` / `dropout` (`Dropout2d`) | `2.0e-4` / `0.0` | `1.2e-3` / `0.10` |
| Bobot Loss `(RRMSE_t, RRMSE_s, STFT, CC, ImgMSE, Pad)` | `(1.00, 0.55, 0.15, 0.35, 0.20, 0.05)` | `(1.00, 0.60, 0.05, 0.30, 0.20, 0.05)` |

### Skema Multi-Mapping Ensemble (Domain Sinyal Hasil Dekode PNG)
1. **Ensemble Top-3 (`Raster + Morton + Hilbert`)**: rata-rata aritmetika seragam (`1/3` per model) dari sinyal 1D hasil dekode PNG ketiga pemetaan `32×32`.
2. **Ensemble All-6 (`Weighted`)**: rata-rata berbobot seluruh 6 pemetaan dengan bobot $w_i \propto 1 / \text{Mean\_RRMSE\_t}_i^4$:
   - **EOG:** `Raster` (`0.2111`), `Morton` (`0.2070`), `Hilbert` (`0.1691`), `Vogel` (`0.1514`), `Fermat` (`0.1477`), `Square Spiral` (`0.1137`).
   - **EMG:** `Raster` (`0.2383`), `Morton` (`0.2095`), `Hilbert` (`0.1942`), `Square Spiral` (`0.1807`), `Fermat` (`0.0889`), `Vogel` (`0.0884`).

---

## 2. Ringkasan Hasil Uji & Audit Target Internal Ketat

Sumber: [`ringkasan_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) dan log output [`mini-dncnn-dualpath-6mappings-v5-final.ipynb`](pulled/mini-dncnn-dualpath-6mappings-v5-final.ipynb). Angka merupakan rata-rata lintas 10 level SNR (`-7` s.d. `+2 dB`).

### A. Kontaminasi EOG (`3.400` sampel uji)
*Baseline Noisy EOG: `Mean RMSE = 1.4076`, `Mean CC = 0.5916`, `Mean SNR_in = -2.50 dB`.*
*Target Internal Ketat EOG: `RRMSE_t < 0.4002`, `RRMSE_s < 0.2707`, `CC > 0.9110`.*

| Peringkat | Konfigurasi | Grid | Best Ep | Mean RMSE (↓) | Mean RRMSE_t (↓) | Mean RRMSE_s (↓) | Mean CC (↑) | Mean SNR Out (↑) | Mean ΔSNR (↑) | Target Lolos |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Ensemble Top-3 (`Raster+Morton+Hilbert`)** | `32×32 (×3)` | — | **0.3811** | **0.3644** | **0.2443** | **0.9252** | 9.2099 dB | +11.7099 dB | **3/3 (UNGGUL)** |
| **2** | **Ensemble All-6 (`Weighted`)** | `Multi-Grid (×6)` | — | 0.3817 | 0.3646 | 0.2467 | 0.9249 | **9.2132 dB** | **+11.7132 dB** | **3/3 (UNGGUL)** |
| **3** | **Raster** *(Pemetaan Tunggal #1)* | `32×32` | 9 | 0.4053 | 0.3886 | 0.2600 | 0.9165 | 8.6183 dB | +11.1183 dB | **3/3 (UNGGUL)** |
| **4** | **Morton / Z-Order** | `32×32` | 8 | 0.4053 | 0.3905 | 0.2612 | 0.9159 | 8.5512 dB | +11.0512 dB | **3/3 (UNGGUL)** |
| **5** | **Hilbert** | `32×32` | 14 | 0.4259 | 0.4108 | 0.2718 | 0.9074 | 8.0827 dB | +10.5827 dB | 0/3 |
| **6** | **Vogel / Golden Spiral** | `64×64` | 26 | 0.4372 | 0.4223 | 0.2897 | 0.9019 | 7.8224 dB | +10.3224 dB | 0/3 |
| **7** | **Fermat Spiral** | `64×64` | 28 | 0.4402 | 0.4249 | 0.2908 | 0.9006 | 7.7766 dB | +10.2766 dB | 0/3 |
| **8** | **Square Spiral** | `32×32` | 13 | 0.4676 | 0.4536 | 0.3011 | 0.8883 | 7.1679 dB | +9.6679 dB | 0/3 |

**Poin Kunci EOG:**
- **4 konfigurasi lolos penuh 3/3 target internal:** `Ensemble Top-3`, `Ensemble All-6`, `Raster`, dan `Morton / Z-Order`.
- `Ensemble Top-3` menjadi konfigurasi terbaik pada `RRMSE_t` (`0.3644`), `RRMSE_s` (`0.2443`), dan `CC` (`0.9252`), menurunkan `RRMSE_t` sebesar `-0.0242` (`-6,2%`) dan menaikkan `CC` sebesar `+0.0087` dibanding `Raster` tunggal.
- Menambahkan 3 pemetaan spiral (`Ensemble All-6`) tidak mengalahkan `Ensemble Top-3` pada `RRMSE_t`, `RRMSE_s`, atau `CC`, tetapi mencatat `Mean SNR Out` / `ΔSNR` sedikit lebih tinggi (`+11.7132 dB` vs `+11.7099 dB`).

### B. Kontaminasi EMG (`4.520` sampel uji)
*Baseline Noisy EMG: `Mean RMSE = 1.4076`, `Mean CC = 0.5957`, `Mean SNR_in = -2.50 dB`.*
*Target Internal Ketat EMG: `RRMSE_t < 0.5841`, `RRMSE_s < 0.3856`, `CC > 0.8038`.*

| Peringkat | Konfigurasi | Grid | Best Ep | Mean RMSE (↓) | Mean RRMSE_t (↓) | Mean RRMSE_s (↓) | Mean CC (↑) | Mean SNR Out (↑) | Mean ΔSNR (↑) | Target Lolos |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Ensemble Top-3 (`Raster+Morton+Hilbert`)** | `32×32 (×3)` | — | **0.5772** | **0.5693** | 0.3916 | **0.8211** | **5.1232 dB** | **+7.6232 dB** | 2/3 *(MISS RRMSE_s)* |
| **2** | **Ensemble All-6 (`Weighted`)** | `Multi-Grid (×6)` | — | 0.5814 | 0.5747 | 0.4012 | 0.8180 | 5.0113 dB | +7.5113 dB | 2/3 *(MISS RRMSE_s)* |
| **3** | **Raster** *(Satu-satunya 3/3)* | `32×32` | 16 | 0.5839 | 0.5750 | **0.3839** | 0.8181 | 5.0614 dB | +7.5614 dB | **3/3 (UNGGUL)** |
| **4** | **Morton / Z-Order** | `32×32` | 17 | 0.6007 | 0.5938 | 0.4035 | 0.8054 | 4.7316 dB | +7.2316 dB | 1/3 *(OK CC)* |
| **5** | **Hilbert** | `32×32` | 31 | 0.6116 | 0.6052 | 0.4068 | 0.7982 | 4.5587 dB | +7.0587 dB | 0/3 |
| **6** | **Square Spiral** | `32×32` | 16 | 0.6223 | 0.6162 | 0.4090 | 0.7941 | 4.4166 dB | +6.9166 dB | 0/3 |
| **7** | **Fermat Spiral** | `32×32` | 60 | 0.7383 | 0.7358 | 0.5532 | 0.6890 | 2.7768 dB | +5.2768 dB | 0/3 |
| **8** | **Vogel / Golden Spiral** | `32×32` | 56 | 0.7392 | 0.7367 | 0.5539 | 0.6887 | 2.7631 dB | +5.2631 dB | 0/3 |

*(Catatan pemeringkatan: pada tabel log notebook yang diurutkan berdasarkan `Mean_RRMSE_t`, `Ensemble Top-3` menempati baris ke-1 dan `Raster` baris ke-3; jika diurutkan berdasarkan jumlah target internal yang lolos `3/3`, **`Raster` berada di peringkat #1 EMG**.)*

**Poin Kunci EMG:**
- **`Raster` adalah satu-satunya konfigurasi yang lolos 3/3 target internal pada EMG** (`RRMSE_t = 0.5750 < 0.5841`, `RRMSE_s = 0.3839 < 0.3856`, `CC = 0.8181 > 0.8038`), sekaligus menjaga `RRMSE_s` terbaik di seluruh 8 konfigurasi.
- `Ensemble Top-3` mencetak `RRMSE_t` (`0.5693`), `CC` (`0.8211`), `RMSE` (`0.5772`), dan `ΔSNR` (`+7.6232 dB`) terbaik, namun gagal tipis di `RRMSE_s` (`0.3916` vs batas `0.3856`) karena pencampuran sinyal prediksi dengan `Morton` (`0.4035`) dan `Hilbert` (`0.4068`) sedikit meredam komponen spektral frekuensi tinggi EMG.
- `Fermat Spiral` dan `Vogel Spiral` meskipun sudah dipadatkan ke `32×32` tetap tertinggal jauh dari 4 pemetaan lain (`RRMSE_t ≈ 0.736`, `CC ≈ 0.689`).

---

## 3. Rincian Performa Lintas Level SNR (`-7`, `-5`, `-2`, `0`, `+2 dB`)

Sumber: [`rekap_detail_per_snr_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv).

### A. EOG — `RRMSE_t` / `RRMSE_s` / `CC` / `ΔSNR`
*Baseline Noisy EOG: `CC @ -7 dB = 0.3977`, `CC @ -5 dB = 0.4810`, `CC @ -2 dB = 0.6156`, `CC @ 0 dB = 0.7030`, `CC @ +2 dB = 0.7810`.*

| Konfigurasi | `-7 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `-5 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `-2 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `0 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `+2 dB` (`RRMSE_t` / `CC` / `ΔSNR`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Ensemble Top-3** | **0.4407** / **0.8934** / **+14.56** | **0.3920** / **0.9140** / +13.56 | 0.3470 / 0.9324 / +11.58 | 0.3311 / 0.9389 / **+9.97** | **0.3225** / 0.9425 / **+8.17** |
| **Ensemble All-6** | 0.4422 / 0.8917 / **+14.56** | 0.3923 / 0.9133 / **+13.57** | **0.3467** / **0.9325** / **+11.60** | **0.3309** / **0.9392** / **+9.97** | 0.3228 / **0.9428** / +8.16 |
| **Raster** (`32×32`) | 0.4677 / 0.8829 / +14.06 | 0.4160 / 0.9050 / +13.04 | 0.3695 / 0.9246 / +11.00 | 0.3549 / 0.9307 / +9.32 | 0.3487 / 0.9335 / +7.43 |
| **Morton** (`32×32`) | 0.4862 / 0.8757 / +13.61 | 0.4254 / 0.9018 / +12.76 | 0.3688 / 0.9251 / +10.99 | 0.3486 / 0.9332 / +9.46 | 0.3377 / 0.9377 / +7.72 |
| **Hilbert** (`32×32`) | 0.4941 / 0.8715 / +13.45 | 0.4408 / 0.8947 / +12.44 | 0.3922 / 0.9154 / +10.45 | 0.3746 / 0.9229 / +8.83 | 0.3645 / 0.9273 / +7.05 |
| **Vogel** (`64×64`) | 0.5113 / 0.8613 / +13.21 | 0.4519 / 0.8883 / +12.24 | 0.4003 / 0.9118 / +10.23 | 0.3850 / 0.9189 / +8.53 | 0.3797 / 0.9217 / +6.62 |
| **Fermat** (`64×64`) | 0.5160 / 0.8591 / +13.14 | 0.4559 / 0.8863 / +12.17 | 0.4027 / 0.9106 / +10.19 | 0.3864 / 0.9183 / +8.51 | 0.3802 / 0.9214 / +6.61 |
| **Square Spiral** (`32×32`) | 0.5465 / 0.8453 / +12.59 | 0.4854 / 0.8732 / +11.59 | 0.4323 / 0.8979 / +9.54 | 0.4147 / 0.9066 / +7.86 | 0.4045 / 0.9119 / +6.04 |

**Temuan Per-SNR EOG:**
- Terjadi *crossover* menarik antara `Raster` dan `Morton` pada EOG: **`Raster` unggul di SNR sangat rendah (`-7` s.d. `-3 dB`)**, sedangkan **`Morton` menyalip `Raster` mulai `-2 dB` hingga `+2 dB`** (`CC @ +2 dB`: `0.9377` vs `0.9335`; `RRMSE_t @ +2 dB`: `0.3377` vs `0.3487`). Hal ini menunjukkan sifat saling melengkapi antar-representasi saat digabungkan ke dalam `Ensemble Top-3`.

### B. EMG — `RRMSE_t` / `RRMSE_s` / `CC` / `ΔSNR`
*Baseline Noisy EMG: `CC @ -7 dB = 0.4041`, `CC @ -5 dB = 0.4868`, `CC @ -2 dB = 0.6196`, `CC @ 0 dB = 0.7055`, `CC @ +2 dB = 0.7821`.*

| Konfigurasi | `-7 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `-5 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `-2 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `0 dB` (`RRMSE_t` / `CC` / `ΔSNR`) | `+2 dB` (`RRMSE_t` / `CC` / `ΔSNR`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Ensemble Top-3** | **0.7258** / **0.7185** / **+9.97** | **0.6414** / **0.7737** / **+9.01** | **0.5450** / **0.8391** / **+7.38** | **0.4916** / **0.8725** / **+6.26** | 0.4431 / **0.8995** / +5.15 |
| **Ensemble All-6** | 0.7287 / 0.7119 / +9.91 | 0.6449 / 0.7691 / +8.94 | 0.5503 / 0.8367 / +7.28 | 0.4988 / 0.8712 / +6.12 | 0.4528 / 0.8987 / +4.95 |
| **Raster** (`32×32`) | 0.7398 / 0.7151 / +9.82 | 0.6506 / 0.7701 / +8.90 | 0.5500 / 0.8356 / +7.32 | 0.4937 / 0.8699 / +6.24 | **0.4413** / 0.8983 / **+5.20** |
| **Morton** (`32×32`) | 0.7592 / 0.6952 / +9.54 | 0.6685 / 0.7546 / +8.62 | 0.5670 / 0.8250 / +7.02 | 0.5127 / 0.8606 / +5.88 | 0.4648 / 0.8887 / +4.72 |
| **Hilbert** (`32×32`) | 0.7736 / 0.6866 / +9.36 | 0.6814 / 0.7467 / +8.44 | 0.5774 / 0.8181 / +6.85 | 0.5222 / 0.8541 / +5.71 | 0.4745 / 0.8823 / +4.54 |
| **Square Spiral** (`32×32`) | 0.8094 / 0.6760 / +8.98 | 0.7006 / 0.7397 / +8.20 | 0.5821 / 0.8156 / +6.77 | 0.5228 / 0.8533 / +5.69 | 0.4741 / 0.8825 / +4.53 |
| **Fermat** (`32×32`) | 0.9234 / 0.5434 / +7.73 | 0.8161 / 0.6158 / +6.80 | 0.7018 / 0.7126 / +5.10 | 0.6461 / 0.7662 / +3.82 | 0.6015 / 0.8100 / +2.45 |
| **Vogel** (`32×32`) | 0.9247 / 0.5445 / +7.71 | 0.8152 / 0.6168 / +6.81 | 0.7014 / 0.7125 / +5.11 | 0.6481 / 0.7647 / +3.79 | 0.6068 / 0.8069 / +2.37 |

**Temuan Per-SNR EMG:**
- Di antara 6 pemetaan tunggal, **`Raster` memimpin di seluruh 10 level SNR (`-7` s.d. `+2 dB`)** tanpa satu pun pengecualian.
- Di SNR `+2 dB`, `Raster` tunggal bahkan melampaui `Ensemble Top-3` pada `RRMSE_t` (`0.4413` vs `0.4431`), `RRMSE_s` (`0.3181` vs `0.3354`), dan `ΔSNR` (`+5.20 dB` vs `+5.15 dB`), sementara `Ensemble Top-3` tetap memegang `CC` tertinggi (`0.8995` vs `0.8983`).

---

## 4. Audit Dinamika Training & Stabilitas (`history_*.csv`)

Seluruh 12 pelatihan (6 mapping × 2 artefak) berjalan **100% stabil tanpa `NaN` maupun divergensi**.

| Artefak | Pemetaan | Grid | Epoch Run | Best Ep | Durasi Run | Final Train Loss | Val RRMSE_t @ Best | Val RRMSE_s @ Best | Val CC @ Best | Final LR |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **EOG** | Raster | `32×32` | 23 / 55 | 9 | ~10,0 mnt | 0.3513 | 0.4001 | 0.2688 | 0.9115 | `5.00e-04` |
| **EOG** | Morton / Z-Order | `32×32` | 22 / 55 | 8 | ~9,1 mnt | 0.3843 | 0.4056 | 0.2737 | 0.9091 | `5.00e-04` |
| **EOG** | Hilbert | `32×32` | 28 / 55 | 14 | ~11,3 mnt | 0.3633 | 0.4138 | 0.2777 | 0.9060 | `5.00e-04` |
| **EOG** | Square Spiral | `32×32` | 27 / 55 | 13 | ~11,0 mnt | 0.4329 | 0.4675 | 0.3172 | 0.8814 | `5.00e-04` |
| **EOG** | Fermat Spiral | `64×64` | 42 / 55 | 28 | ~46,4 mnt | 0.5585 | 0.4328 | 0.2977 | 0.8970 | `2.50e-04` |
| **EOG** | Vogel Spiral | `64×64` | 40 / 55 | 26 | ~44,2 mnt | 0.5633 | 0.4322 | 0.2979 | 0.8972 | `2.50e-04` |
| **EMG** | Raster | `32×32` | 32 / 60 | 16 | ~17,0 mnt | 0.8016 | 0.5669 | 0.3751 | 0.8240 | `5.62e-05` |
| **EMG** | Morton / Z-Order | `32×32` | 33 / 60 | 17 | ~17,9 mnt | 0.8173 | 0.5795 | 0.3922 | 0.8161 | `1.12e-04` |
| **EMG** | Hilbert | `32×32` | 47 / 60 | 31 | ~24,8 mnt | 0.8278 | 0.5903 | 0.3957 | 0.8095 | `3.00e-05` |
| **EMG** | Square Spiral | `32×32` | 32 / 60 | 16 | ~17,3 mnt | 0.8338 | 0.6085 | 0.4020 | 0.8007 | `1.12e-04` |
| **EMG** | Fermat Spiral | `32×32` | 60 / 60 | 60 | ~31,4 mnt | 1.1258 | 0.7291 | 0.5486 | 0.6969 | `9.00e-04` |
| **EMG** | Vogel Spiral | `32×32` | 60 / 60 | 56 | ~31,6 mnt | 1.1243 | 0.7301 | 0.5488 | 0.6965 | `4.50e-04` |

**Analisis Konvergensi:**
1. **Regime Anti-Overfitting EMG Berjalan Efektif:** Dibanding `v4` (di mana model EMG mengalami *early stopping* terlalu dini di Epoch 4–8), model EMG utama di `v5` (`Raster`, `Morton`, `Hilbert`, `Square Spiral`) berkonvergensi stabil di **Epoch 16–31** dengan `ReduceLROnPlateau` menurunkan LR secara halus hingga `3e-5`–`1.12e-4`.
2. **Hambatan Struktural Spiral Sudut Emas pada EMG:** `Fermat` dan `Vogel` di EMG (`32×32`) tetap membutuhkan penuh 60 epoch dengan *training loss* tertahan di `~1.12` (dibanding `0.80–0.83` pada 4 mapping lainnya). Karena sudut emas memetakan sampel waktu berurutan secara radial dan menyebar ke seluruh kanvas, ketetanggaan 2D di sekitar satu piksel tidak merepresentasikan keterurutan waktu yang konsisten sehingga filter `3×3` kesulitan menangkap fluktuasi frekuensi tinggi EMG.

---

## 5. Perbandingan Perkembangan dari `v4` (`draft/new_1`) ke `v5 Final`

Perbandingan langsung antara `v4` ([`ringkasan_6_mapping_topo_v4_eog_emg.csv`](../new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv)) dan `v5` ([`ringkasan_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv)) untuk ke-6 pemetaan tunggal:

| Artefak | Pemetaan | `RRMSE_t`: `v4` → `v5` (Δ) | `RRMSE_s`: `v4` → `v5` (Δ) | `CC`: `v4` → `v5` (Δ) | `ΔSNR`: `v4` → `v5` (Δ) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **EOG** | Raster | `0.3918` → `0.3886` (`-0.0032`) | `0.2580` → `0.2600` (`+0.0020`) | `0.9152` → `0.9165` (`+0.0013`) | `+11.08` → `+11.12` (`+0.04 dB`) |
| **EOG** | Morton / Z-Order | `0.3971` → `0.3905` (`-0.0066`) | `0.2671` → `0.2612` (`-0.0058`) | `0.9134` → `0.9159` (`+0.0025`) | `+10.88` → `+11.05` (`+0.17 dB`) |
| **EOG** | Hilbert | `0.4080` → `0.4108` (`+0.0028`) | `0.2736` → `0.2718` (`-0.0018`) | `0.9086` → `0.9074` (`-0.0012`) | `+10.68` → `+10.58` (`-0.10 dB`) |
| **EOG** | Square Spiral | `0.4621` → `0.4536` (`-0.0085`) | `0.3077` → `0.3011` (`-0.0066`) | `0.8855` → `0.8883` (`+0.0028`) | `+9.50` → `+9.67` (`+0.17 dB`) |
| **EOG** | Fermat Spiral | `0.4208` → `0.4249` (`+0.0041`) | `0.2900` → `0.2908` (`+0.0008`) | `0.9032` → `0.9006` (`-0.0026`) | `+10.36` → `+10.28` (`-0.08 dB`) |
| **EOG** | Vogel Spiral | `0.4243` → `0.4223` (`-0.0020`) | `0.2898` → `0.2897` (`-0.0001`) | `0.9013` → `0.9019` (`+0.0006`) | `+10.29` → `+10.32` (`+0.03 dB`) |
| **EMG** | **Raster** | `0.5907` → **`0.5750`** (`-0.0157`) | `0.3874` → **`0.3839`** (`-0.0035`) | `0.8105` → **`0.8181`** (`+0.0076`) | `+7.35` → **`+7.56`** (`+0.21 dB`) |
| **EMG** | **Morton / Z-Order** | `0.6097` → **`0.5938`** (`-0.0158`) | `0.4048` → **`0.4035`** (`-0.0013`) | `0.7982` → **`0.8054`** (`+0.0072`) | `+7.02` → **`+7.23`** (`+0.21 dB`) |
| **EMG** | **Hilbert** | `0.6310` → **`0.6052`** (`-0.0259`) | `0.4108` → **`0.4068`** (`-0.0040`) | `0.7902` → **`0.7982`** (`+0.0079`) | `+6.74` → **`+7.06`** (`+0.32 dB`) |
| **EMG** | **Square Spiral** | `0.6400` → **`0.6162`** (`-0.0238`) | `0.4147` → **`0.4090`** (`-0.0058`) | `0.7827` → **`0.7941`** (`+0.0115`) | `+6.61` → **`+6.92`** (`+0.31 dB`) |
| **EMG** | **Fermat Spiral** | `0.7867` → **`0.7358`** (`-0.0510`) | `0.6056` → **`0.5532`** (`-0.0524`) | `0.6468` → **`0.6890`** (`+0.0422`) | `+4.69` → **`+5.28`** (`+0.59 dB`) |
| **EMG** | **Vogel Spiral** | `0.7877` → **`0.7367`** (`-0.0510`) | `0.6040` → **`0.5539`** (`-0.0501`) | `0.6464` → **`0.6887`** (`+0.0423`) | `+4.68` → **`+5.26`** (`+0.58 dB`) |

**Kesimpulan Evolusi `v4 → v5`:**
- **EMG meningkat secara menyeluruh pada ke-6 pemetaan dan di seluruh 4 metrik** (`Raster` berhasil menembus seluruh target internal 3/3 setelah di `v4` baru lolos 1/3).
- **Pada EOG terdapat *trade-off* minor:** `Morton`, `Square Spiral`, dan `Vogel` membaik di seluruh metrik; `Raster` membaik di `RRMSE_t`, `CC`, dan `ΔSNR` dengan sedikit kenaikan `RRMSE_s` (`0.2580 → 0.2600`); sementara `Hilbert` dan `Fermat` sedikit bergeser turun pada `RRMSE_t` & `CC`.

---

## 6. Catatan Metodologis & Batasan Penting

1. **Perbedaan `hidden` di Cell Demo vs Cell Training:** Cell 5 memverifikasi `_demo_model` dengan `hidden=44` (`120.126` parameter), sedangkan fungsi `train_and_evaluate_mapping` di Cell 9 menginisialisasi `MiniDnCNN(in_channels=5, hidden=48)` (**`142.663` parameter**). Seluruh hasil uji yang tersimpan berasal dari model `hidden=48`.
2. **Skema Pembobotan `Ensemble All-6`:** Bobot $w_i \propto 1 / \text{Mean\_RRMSE\_t}_i^4$ di Cell 11 dihitung menggunakan `Mean_RRMSE_t` dari ringkasan evaluasi *test set* (`summary_rows`). Sebaliknya, **`Ensemble Top-3` menggunakan bobot tetap seragam (`1/3`)** untuk kombinasi tetap `Raster + Morton + Hilbert`, sehingga bebas dari ketergantungan bobot pada *test set*.
3. **Sifat Evaluasi:** Seluruh metrik dilaporkan pada *single seed* (`SEED = 42`) sebagai rata-rata lintas 10 level SNR (`-7` s.d. `+2 dB`).
4. **Konsistensi File Lokal:** Seluruh 12 file [`hasil_test_*.csv`](outputs/mini_dncnn_final_v5_outputs/) telah diverifikasi identik baris demi baris dengan [`rekap_detail_per_snr_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv), dan kode sumber notebook lokal [`mini_dncnn_dualpath_6mappings_v5_final.ipynb`](mini_dncnn_dualpath_6mappings_v5_final.ipynb) identik 100% di seluruh 14 sel dengan versi *pulled* dari Kaggle.

---

## 7. Simpulan Akhir & Rekomendasi Penggunaan

1. **Pilihan Satu Pemetaan Terbaik (EOG & EMG):** Gunakan **`Raster` (`32×32`)**. `Raster` adalah **satu-satunya pemetaan tunggal** yang lulus **3/3 target internal pada EOG maupun EMG** (`EOG`: `RRMSE_t = 0.3886`, `RRMSE_s = 0.2600`, `CC = 0.9165`; `EMG`: `RRMSE_t = 0.5750`, `RRMSE_s = 0.3839`, `CC = 0.8181`).
2. **Pilihan Performa Puncak EOG & Morfologi Temporal EMG:** Gunakan **`Ensemble Top-3 (Raster + Morton + Hilbert)`**. Pada EOG, ensemble ini menjadi peringkat #1 mutlak (`RRMSE_t = 0.3644`, `RRMSE_s = 0.2443`, `CC = 0.9252`, `ΔSNR = +11.71 dB`). Pada EMG, ia unggul di `RRMSE_t` (`0.5693`) dan `CC` (`0.8211`), namun mengalami penalti spektral ringan (`RRMSE_s = 0.3916`) dibanding `Raster` tunggal (`0.3839`).
3. **Nilai Ilmiah Multi-Mapping:** Keenam pemetaan tidak setara secara tunggal (`Raster` dan `Morton` jauh lebih efektif daripada pemetaan spiral pada grid konvolusi `3×3`), namun keragaman representasi pada `Raster + Morton + Hilbert` memberikan keuntungan nyata ketika digabungkan pada level sinyal terdekode.

---

## 8. Inventaris Artefak Hasil Pull Lokal

- Notebook sumber lokal: [`mini_dncnn_dualpath_6mappings_v5_final.ipynb`](mini_dncnn_dualpath_6mappings_v5_final.ipynb)
- Notebook *pulled* dengan output Kaggle: [`pulled/mini-dncnn-dualpath-6mappings-v5-final.ipynb`](pulled/mini-dncnn-dualpath-6mappings-v5-final.ipynb)
- Metadata kernel Kaggle: [`pulled/kernel-metadata.json`](pulled/kernel-metadata.json) & [`kernel-metadata.json`](kernel-metadata.json)
- Ringkasan akhir EOG & EMG (16 baris): [`outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv)
- Rekap detail per-SNR lengkap (160 baris): [`outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv)
- 12 file hasil uji per-SNR per-mapping (`hasil_test_{eog,emg}_{mapping}_final_v5.csv`) di [`outputs/mini_dncnn_final_v5_outputs/`](outputs/mini_dncnn_final_v5_outputs/)
- 12 file log training per-epoch (`history_{eog,emg}_{mapping}_final_v5.csv`) di [`outputs/mini_dncnn_final_v5_outputs/`](outputs/mini_dncnn_final_v5_outputs/)
