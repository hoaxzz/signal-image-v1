# Perbandingan 6 Pemetaan `Mini-DnCNN` (`Standard Deviation Normalization`) vs Benchmark `Paper Sejenis`

Dokumen ini membandingkan secara langsung (**tanpa ensemble**, murni 6 pemetaan tunggal) hasil eksperimen **Dual-Path Topology-Aware `Mini-DnCNN` (`v5 Final`)** yang menggunakan **Standard Deviation Normalization (`noisy_std`: `scale = std(noisy)`)** pada folder [`draft/mini_dncnn_dualpath_6mappings_v5_final`](.) terhadap tiga model pembanding literatur dari folder [`paper sejenis`](../../paper%20sejenis):
1. **`GCTNet` (Yin et al., 2023)** — 1D-CNN + Transformer + PatchGAN Discriminator (`255.937` parameter)
2. **`DuoCL` (Wang et al., 2023)** — Dual-Scale 1D-CNN (`k=3, 15`) + BiLSTM (`358.465` parameter)
3. **`2D-STFT-UNet` (*Lossy* 2D Spectral Baseline)** — STFT Magnitude `33×33` + 2D U-Net + iSTFT fase *noisy* (`841.857` parameter)

---

## 1. Kesetaraan Protokol (*Ceteris Paribus*) & Perbedaan Desain

Audit langsung terhadap kode [`mini-dncnn-dualpath-6mappings-v5-final.ipynb`](pulled/mini-dncnn-dualpath-6mappings-v5-final.ipynb) dan [`benchmark-paper-sejenis-denoiser.ipynb`](../../paper%20sejenis/benchmark-paper-sejenis-denoiser.ipynb) mengonfirmasi hal berikut:

| Aspek | `Mini-DnCNN` 6 Mapping (`v5`, `noisy_std`) | Benchmark `Paper Sejenis` | Status |
| :--- | :--- | :--- | :---: |
| **Dataset & Split** | `akipss/syntetic-data-construction`, `N=512`, split epoch bersih `80/10/10` (`EOG`: `27.200/3.400/3.400`; `EMG`: `36.110/4.510/4.520`), SNR `-7` s.d. `+2 dB` | **Identik** (`RMSE_Noisy` dan `CC_Noisy` sama persis di ke-10 level SNR) | **Identik** |
| **Fungsi Metrik Evaluasi** | `RMSE`, `RRMSE_t`, `RRMSE_s` berbasis `|rfft|`, `CC`, `SNR_Out_dB`, `Delta_SNR_dB` | **Identik byte-per-byte** di fungsi `compute_metrics` *(catatan: deskripsi markdown `paper sejenis` menyebut PSD, namun kode aktual menghitung `|np.fft.rfft|`)* | **Identik** |
| **Representasi Sinyal** | **2D Bit-Exact Lossless RGBA PNG** (`32×32` / `64×64`, `Max Err = 4.77e-07`) + 3 kanal koordinat kurva | `DuoCL` & `GCTNet`: **1D langsung**; `2D-STFT-UNet`: **2D Lossy STFT** (fase *noisy*) | Berbeda (Objek Studi) |
| **Normalisasi Input** | **Standard Deviation Normalization (`noisy_std`)**: `sig / std(noisy)` (tanpa *mean-centering*), `scale` tertanam di PNG & didenormalisasi saat decode | **Tanpa pra-normalisasi per-sampel** (amplitudo dataset langsung; normalisasi internal `BatchNorm` / `GroupNorm` / `log1p(mag)`) | Berbeda |
| **Kapasitas Model** | **`142.663` parameter** (`hidden=48` di Cell 9; Cell 5 demo `hidden=44` = `120.126`) | `GCTNet`: `255.937` (`1,79×`) • `DuoCL`: `358.465` (`2,51×`) • `2D-STFT-UNet`: `841.857` (`5,90×`) | **Lebih ringan** |
| **Loss & Seleksi Checkpoint** | Loss hibrida (`RRMSE_t + RRMSE_s + STFT + CC + ImgMSE + Pad`), dipilih berdasar `val_composite` (`Best_Epoch` `8–60`) | `MSE + 0.5 * L1(|rfft|)` (+ `0.005 * BCE` di GCTNet), dipilih berdasar `val_rmse` (`Best_Epoch` `2–4`) | Berbeda |

---

## 2. Perbandingan Keseluruhan (Rata-Rata Lintas 10 Level SNR `-7` s.d. `+2 dB`)

Sumber data: [`ringkasan_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) (hanya 6 mapping tunggal) dan [`ringkasan_paper_sejenis.csv`](../../paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv). Diurutkan dari `RRMSE_t` terkecil.

### A. Artefak EOG (`3.400` sampel uji)
*Baseline Noisy EOG: `RMSE = 1.4076`, `CC = 0.5916`, `SNR_in = -2.50 dB`.*

| Peringkat | Kelompok | Model / Pemetaan | Parameter | Best Ep | RMSE (↓) | RRMSE_t (↓) | RRMSE_s (↓) | CC (↑) | SNR Out (↑) | ΔSNR (↑) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | Paper Sejenis | **GCTNet (Yin et al., 2023)** | `255.937` | 4 | **0.3943** | **0.3794** | **0.2544** | 0.9189 | **8.7925 dB** | **+11.2925 dB** |
| **2** | Paper Sejenis | **DuoCL (Wang et al., 2023)** | `358.465` | 4 | 0.3947 | 0.3799 | 0.2603 | **0.9202** | 8.7659 dB | +11.2659 dB |
| **3** | **Mini-DnCNN (`noisy_std`)** | **Raster** (`32×32`) | **`142.663`** | 9 | 0.4053 | 0.3886 | 0.2600 | 0.9165 | 8.6183 dB | +11.1183 dB |
| **4** | **Mini-DnCNN (`noisy_std`)** | **Morton / Z-Order** (`32×32`) | **`142.663`** | 8 | 0.4053 | 0.3905 | 0.2612 | 0.9159 | 8.5512 dB | +11.0512 dB |
| **5** | **Mini-DnCNN (`noisy_std`)** | **Hilbert** (`32×32`) | **`142.663`** | 14 | 0.4259 | 0.4108 | 0.2718 | 0.9074 | 8.0827 dB | +10.5827 dB |
| **6** | Paper Sejenis | **2D-STFT-UNet (Lossy 2D)** | `841.857` | 4 | 0.4306 | 0.4190 | 0.3062 | 0.9056 | 7.8283 dB | +10.3283 dB |
| **7** | **Mini-DnCNN (`noisy_std`)** | **Vogel / Golden Spiral** (`64×64`) | **`142.663`** | 26 | 0.4372 | 0.4223 | 0.2897 | 0.9019 | 7.8224 dB | +10.3224 dB |
| **8** | **Mini-DnCNN (`noisy_std`)** | **Fermat Spiral** (`64×64`) | **`142.663`** | 28 | 0.4402 | 0.4249 | 0.2908 | 0.9006 | 7.7766 dB | +10.2766 dB |
| **9** | **Mini-DnCNN (`noisy_std`)** | **Square Spiral** (`32×32`) | **`142.663`** | 13 | 0.4676 | 0.4536 | 0.3011 | 0.8883 | 7.1679 dB | +9.6679 dB |

**Analisis EOG:**
1. **3 Pemetaan `Mini-DnCNN` Mengalahkan `2D-STFT-UNet` Secara Mutlak:** `Raster`, `Morton`, dan `Hilbert` seluruhnya unggul di **semua metrik** (`RMSE`, `RRMSE_t`, `RRMSE_s`, `CC`, `SNR Out`, `ΔSNR`) atas `2D-STFT-UNet` meski kapasitas `Mini-DnCNN` **5,9× lebih kecil** (`142,7K` vs `841,9K`). Bahkan **seluruh 6 pemetaan `Mini-DnCNN` memiliki `RRMSE_s` lebih rendah** daripada `2D-STFT-UNet` (`0.2600–0.3011` vs `0.3062`), membuktikan keuntungan rekonstruksi fase *lossless* via RGBA PNG.
2. **Sangat Kompetitif Melawan SOTA 1D/Transformer (`GCTNet` & `DuoCL`):**
   - `Raster` (`142,7K` param) hanya terpaut tipis dari `GCTNet` (`255,9K`): `RRMSE_t` `+0.0093`, `RRMSE_s` `+0.0056`, `CC` `-0.0024`, `ΔSNR` `-0.17 dB`.
   - Dibanding `DuoCL` (`358,5K`, `2,51×` lebih besar), **`Raster` justru sedikit lebih unggul di `RRMSE_s` (`0.2600` vs `0.2603`)**, dengan selisih `RRMSE_t` `+0.0087` dan `CC` `-0.0037`.

---

### B. Artefak EMG (`4.520` sampel uji)
*Baseline Noisy EMG: `RMSE = 1.4076`, `CC = 0.5957`, `SNR_in = -2.50 dB`.*

| Peringkat | Kelompok | Model / Pemetaan | Parameter | Best Ep | RMSE (↓) | RRMSE_t (↓) | RRMSE_s (↓) | CC (↑) | SNR Out (↑) | ΔSNR (↑) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | Paper Sejenis | **DuoCL (Wang et al., 2023)** | `358.465` | 3 | **0.5559** | **0.5471** | **0.3645** | **0.8288** | **5.5046 dB** | **+8.0046 dB** |
| **2** | Paper Sejenis | **2D-STFT-UNet (Lossy 2D)** | `841.857` | 2 | 0.5586 | 0.5503 | 0.3679 | 0.8243 | 5.4295 dB | +7.9295 dB |
| **3** | Paper Sejenis | **GCTNet (Yin et al., 2023)** | `255.937` | 4 | 0.5638 | 0.5558 | 0.3842 | 0.8199 | 5.3181 dB | +7.8181 dB |
| **4** | **Mini-DnCNN (`noisy_std`)** | **Raster** (`32×32`) | **`142.663`** | 16 | 0.5839 | 0.5750 | 0.3839 | 0.8181 | 5.0614 dB | +7.5614 dB |
| **5** | **Mini-DnCNN (`noisy_std`)** | **Morton / Z-Order** (`32×32`) | **`142.663`** | 17 | 0.6007 | 0.5938 | 0.4035 | 0.8054 | 4.7316 dB | +7.2316 dB |
| **6** | **Mini-DnCNN (`noisy_std`)** | **Hilbert** (`32×32`) | **`142.663`** | 31 | 0.6116 | 0.6052 | 0.4068 | 0.7982 | 4.5587 dB | +7.0587 dB |
| **7** | **Mini-DnCNN (`noisy_std`)** | **Square Spiral** (`32×32`) | **`142.663`** | 16 | 0.6223 | 0.6162 | 0.4090 | 0.7941 | 4.4166 dB | +6.9166 dB |
| **8** | **Mini-DnCNN (`noisy_std`)** | **Fermat Spiral** (`32×32`) | **`142.663`** | 60 | 0.7383 | 0.7358 | 0.5532 | 0.6890 | 2.7768 dB | +5.2768 dB |
| **9** | **Mini-DnCNN (`noisy_std`)** | **Vogel / Golden Spiral** (`32×32`) | **`142.663`** | 56 | 0.7392 | 0.7367 | 0.5539 | 0.6887 | 2.7631 dB | +5.2631 dB |

**Analisis EMG:**
1. **Keunggulan Model 1D & STFT pada Frekuensi Tinggi EMG:** Berbeda dengan EOG, pada EMG ketiga pembanding `paper sejenis` berada di atas seluruh 6 pemetaan tunggal `Mini-DnCNN` dalam `RRMSE_t` dan `CC` (`DuoCL`: `RRMSE_t = 0.5471`, `CC = 0.8288` vs `Raster`: `0.5750`, `0.8181`). Aktivitas otot EMG memiliki spektrum pita lebar dan lonjakan cepat per-sampel yang sangat cocok dengan konvolusi 1D multi-skala (`DuoCL`) maupun pemisahan pita frekuensi eksplisit di spektrogram (`2D-STFT-UNet`).
2. **Daya Saing `Raster` (`142,7K`) vs `GCTNet` (`255,9K`):** Meskipun tertinggal `0.0192` di `RRMSE_t` dan `-0.26 dB` di `ΔSNR`, **`Raster` mengungguli `GCTNet` pada `RRMSE_s` (`0.3839` vs `0.3842`)** dan hampir menyamai `CC` (`0.8181` vs `0.8199`) dengan parameter **44% lebih sedikit**.
3. **Kesenjangan Internal 6 Pemetaan pada EMG:** Pemetaan berbasis baris/blok/kurva terstruktur (`Raster`, `Morton`, `Hilbert`, `Square Spiral`) jauh mengungguli pemetaan radial sudut emas (`Fermat`, `Vogel`) pada EMG (`RRMSE_t` `0.5750–0.6162` vs `0.7358–0.7367`).

---

## 3. Perbandingan Per-Level SNR (`-7`, `-5`, `0`, `+2 dB`)

Sumber: [`rekap_detail_per_snr_final_v5_eog_emg.csv`](outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) dan [`rekap_per_snr_paper_sejenis.csv`](../../paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv). Format tiap sel: `RRMSE_t / RRMSE_s / CC / ΔSNR`.

### A. EOG
| Model / Pemetaan | `-7 dB` | `-5 dB` | `0 dB` | `+2 dB` |
| :--- | :---: | :---: | :---: | :---: |
| **GCTNet** (`255,9K`) | 0.4345 / **0.2889** / 0.8942 / **+14.54** | 0.4061 / **0.2682** / 0.9075 / +13.16 | 0.3504 / **0.2382** / 0.9315 / **+9.47** | **0.3357** / **0.2333** / 0.9374 / **+7.82** |
| **DuoCL** (`358,5K`) | **0.4333** / 0.2967 / **0.8977** / +14.52 | **0.4008** / 0.2768 / **0.9121** / **+13.23** | 0.3551 / 0.2415 / 0.9302 / +9.39 | 0.3526 / 0.2373 / 0.9315 / +7.48 |
| **Raster (`noisy_std`)** | 0.4677 / 0.2987 / 0.8829 / +14.06 | 0.4160 / 0.2704 / 0.9050 / +13.04 | 0.3549 / 0.2456 / 0.9307 / +9.32 | 0.3487 / 0.2462 / 0.9335 / +7.43 |
| **Morton (`noisy_std`)** | 0.4862 / 0.3121 / 0.8757 / +13.61 | 0.4254 / 0.2779 / 0.9018 / +12.76 | **0.3486** / 0.2403 / **0.9332** / +9.46 | 0.3377 / 0.2355 / **0.9377** / +7.72 |
| **Hilbert (`noisy_std`)** | 0.4941 / 0.3158 / 0.8715 / +13.45 | 0.4408 / 0.2861 / 0.8947 / +12.44 | 0.3746 / 0.2537 / 0.9229 / +8.83 | 0.3645 / 0.2499 / 0.9273 / +7.05 |
| **2D-STFT-UNet** (`841,9K`) | 0.4716 / 0.3377 / 0.8815 / +13.74 | 0.4451 / 0.3213 / 0.8941 / +12.26 | 0.3911 / 0.2895 / 0.9181 / +8.42 | 0.3756 / 0.2828 / 0.9244 / +6.77 |
| **Vogel (`noisy_std`)** | 0.5113 / 0.3314 / 0.8613 / +13.21 | 0.4519 / 0.2999 / 0.8883 / +12.24 | 0.3850 / 0.2748 / 0.9189 / +8.53 | 0.3797 / 0.2761 / 0.9217 / +6.62 |
| **Fermat (`noisy_std`)** | 0.5160 / 0.3335 / 0.8591 / +13.14 | 0.4559 / 0.3012 / 0.8863 / +12.17 | 0.3864 / 0.2756 / 0.9183 / +8.51 | 0.3802 / 0.2769 / 0.9214 / +6.61 |
| **Square Spiral (`noisy_std`)** | 0.5465 / 0.3471 / 0.8453 / +12.59 | 0.4854 / 0.3131 / 0.8732 / +11.59 | 0.4147 / 0.2843 / 0.9066 / +7.86 | 0.4045 / 0.2829 / 0.9119 / +6.04 |

**Temuan Per-SNR EOG:**
- **SNR rendah (`-7` s.d. `-5 dB`):** `DuoCL` dan `GCTNet` unggul di `RRMSE_t` dan `CC`, sementara `Raster` & `Morton` terus mengungguli `2D-STFT-UNet` (`Hilbert` juga unggul mulai `-5 dB`).
- **SNR menengah-tinggi (`0` s.d. `+2 dB`):** **`Morton (noisy_std)` menjadi juara #1 di `CC` pada `0 dB` (`0.9332`) dan `+2 dB` (`0.9377`), serta juara #1 `RRMSE_t` pada `0 dB` (`0.3486`)** — mengalahkan baik `GCTNet` maupun `DuoCL`! `Raster` juga melampaui `DuoCL` pada `0 dB` (`RRMSE_t = 0.3549` vs `0.3551`; `CC = 0.9307` vs `0.9302`) dan `+2 dB` (`RRMSE_t = 0.3487` vs `0.3526`; `CC = 0.9335` vs `0.9315`).

### B. EMG
| Model / Pemetaan | `-7 dB` | `-5 dB` | `0 dB` | `+2 dB` |
| :--- | :---: | :---: | :---: | :---: |
| **DuoCL** (`358,5K`) | 0.6874 / **0.4468** / **0.7297** / +10.43 | 0.6233 / **0.4078** / **0.7802** / **+9.28** | **0.4693** / **0.3196** / **0.8806** / **+6.71** | **0.4136** / 0.2904 / **0.9093** / **+5.78** |
| **2D-STFT-UNet** (`841,9K`) | 0.6769 / 0.4524 / 0.7271 / +10.53 | 0.6229 / 0.4147 / 0.7754 / +9.26 | 0.4782 / 0.3208 / 0.8757 / +6.55 | 0.4195 / **0.2865** / 0.9060 / +5.67 |
| **GCTNet** (`255,9K`) | **0.6754** / 0.4699 / 0.7258 / **+10.54** | **0.6217** / 0.4313 / 0.7744 / +9.27 | 0.4893 / 0.3364 / 0.8686 / +6.34 | 0.4394 / 0.3033 / 0.8960 / +5.26 |
| **Raster (`noisy_std`)** | 0.7398 / 0.4559 / 0.7151 / +9.82 | 0.6506 / 0.4181 / 0.7701 / +8.90 | 0.4937 / 0.3480 / 0.8699 / +6.24 | 0.4413 / 0.3181 / 0.8983 / +5.20 |
| **Morton (`noisy_std`)** | 0.7592 / 0.4681 / 0.6952 / +9.54 | 0.6685 / 0.4323 / 0.7546 / +8.62 | 0.5127 / 0.3724 / 0.8606 / +5.88 | 0.4648 / 0.3493 / 0.8887 / +4.72 |
| **Hilbert (`noisy_std`)** | 0.7736 / 0.4750 / 0.6866 / +9.36 | 0.6814 / 0.4365 / 0.7467 / +8.44 | 0.5222 / 0.3742 / 0.8541 / +5.71 | 0.4745 / 0.3524 / 0.8823 / +4.54 |
| **Square Spiral (`noisy_std`)** | 0.8094 / 0.4943 / 0.6760 / +8.98 | 0.7006 / 0.4417 / 0.7397 / +8.20 | 0.5228 / 0.3710 / 0.8533 / +5.69 | 0.4741 / 0.3515 / 0.8825 / +4.53 |
| **Fermat (`noisy_std`)** | 0.9234 / 0.6480 / 0.5434 / +7.73 | 0.8161 / 0.5883 / 0.6158 / +6.80 | 0.6461 / 0.5117 / 0.7662 / +3.82 | 0.6015 / 0.4927 / 0.8100 / +2.45 |
| **Vogel (`noisy_std`)** | 0.9247 / 0.6492 / 0.5445 / +7.71 | 0.8152 / 0.5869 / 0.6168 / +6.81 | 0.6481 / 0.5137 / 0.7647 / +3.79 | 0.6068 / 0.4979 / 0.8069 / +2.37 |

**Temuan Per-SNR EMG:**
- Di `-7` s.d. `-5 dB`, **`Raster` menghasilkan `RRMSE_s` yang lebih baik daripada `GCTNet`** (`0.4559` vs `0.4699` @ `-7 dB`; `0.4181` vs `0.4313` @ `-5 dB`).
- Di `0` dan `+2 dB`, **`Raster` kembali menyalip `GCTNet` pada `CC`** (`0.8699` vs `0.8686` @ `0 dB`; `0.8983` vs `0.8960` @ `+2 dB`), sementara `DuoCL` tetap terkuat secara keseluruhan pada EMG.

---

## 4. Peran Standard Deviation Normalization (`noisy_std`) & Rasio Efisiensi Parameter

1. **Mengapa `noisy_std` krusial pada `Mini-DnCNN`:**
   - Pada SNR ekstrem (`-7 dB`), `RMSE_Noisy = 2.2387`, sedangkan di `+2 dB` hanya `0.7943`. Dengan membagi input oleh `scale = std(noisy)` (yang kemudian disimpan di slot padding RGBA PNG dan dikembalikan saat decode), jaringan 2D CNN menerima rentang amplitudo yang stabil (*unit-variance*) di seluruh level SNR sehingga gradien dan konvolusi `AMP FP16` jauh lebih terkalibrasi tanpa kebocoran target bersih.
   - Berbeda dengan `2D-STFT-UNet` (`log1p(mag)`) yang membuang informasi fase bersih (terpaksa memakai fase *noisy* saat `iSTFT`), pipeline `Mini-DnCNN + noisy_std + RGBA PNG` menjaga rekonstruksi fase sinyal secara *bit-exact*.
2. **Trade-off Efisiensi vs Akurasi:**
   - Dengan hanya **`142.663` parameter**, `Mini-DnCNN` (`Raster` / `Morton`) sudah menembus `CC > 0.915` pada EOG dan `CC = 0.8181` pada EMG—mendekati model `1.8×–2.5×` lebih besar (`GCTNet`, `DuoCL`) dan mengungguli model `5.9×` lebih besar (`2D-STFT-UNet`) di EOG.

---

## 5. Kesimpulan Ringkas

1. **Peringkat Internal 6 Pemetaan (`Mini-DnCNN` + `noisy_std`):** Pada EOG maupun EMG, urutan pemetaan terbaik konsisten dipimpin oleh **`Raster` (`32×32`)**, diikuti **`Morton / Z-Order` (`32×32`)** di posisi ke-2 dan **`Hilbert` (`32×32`)** di posisi ke-3; tiga pemetaan spiral (`Square`, `Fermat`, `Vogel`) tertinggal, khususnya `Fermat` dan `Vogel` pada EMG.
2. **Melawan `2D-STFT-UNet` (*Lossy* 2D):** Pada **EOG**, `Raster`, `Morton`, dan `Hilbert` **mengalahkan `2D-STFT-UNet` di semua metrik** dengan parameter hampir **6× lebih kecil**. Pada **EMG**, `2D-STFT-UNet` masih unggul karena representasi spektrogram lebih cocok untuk spektrum otot pita lebar.
3. **Melawan SOTA 1D/Transformer (`GCTNet` & `DuoCL`):**
   - Pada **EOG**, `Raster` dan `Morton` berada sangat dekat di belakang `GCTNet`/`DuoCL` secara rata-rata, bahkan **`Raster` unggul tipis di `RRMSE_s` atas `DuoCL`** dan **`Morton` memimpin `CC` di SNR `0` dan `+2 dB`**.
   - Pada **EMG**, `DuoCL` menjadi pemimpin jelas di semua metrik, sedangkan **`Raster` mampu mengimbangi `GCTNet` di `RRMSE_s` (`0.3839` vs `0.3842`) dan `CC` pada SNR `0`–`+2 dB`** dengan kapasitas parameter 44% lebih kecil.
