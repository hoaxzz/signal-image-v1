# Analisis Komprehensif Benchmark 6 Pemetaan Sinyal EEG ke Citra 2D (`IsoUNet` Simetris 3×3, 100 Epoch — GPU Tesla T4)

Dokumen ini merangkum hasil penarikan, audit konvergensi, dan analisis ilmiah dari eksperimen Kaggle GPU Tesla T4 pada arsitektur **`IsoUNet`** (*Isotropic Symmetric 3×3 U-Net* + `AvgPool2d`, `280.737` parameter, loss `MSE + 0.8 * L1(|rfft|)`, `100 Epoch`):
- **Kernel Kaggle:** [`akipss/isounet-6-mappings-denoiser`](https://www.kaggle.com/code/akipss/isounet-6-mappings-denoiser)
- **Notebook Terisi Output Kaggle:** `D:\Tsaqib\experiments\kaggle_iso_unet\iso_unet_6_mappings_denoiser.ipynb`
- **Artefak Output Kaggle:** `D:\Tsaqib\experiments\kaggle_iso_unet\kaggle_100ep_results\iso_unet_6_mappings_outputs\`

Seluruh 6 pemetaan dievaluasi *ceteris paribus* menggunakan wadah *lossless* IEEE-754 RGBA PNG (`MaxDiff = 0.0`, `Bit-Exact = True`) dan evaluasi akhir melewati berkas PNG fisik pada `3.400` sampel uji EOG serta `4.520` sampel uji EMG (`SNR -7 s.d. +2 dB`).

---

## 1. Ringkasan Hasil Uji End-to-End Lintas 10 Level SNR (`-7` s.d. `+2 dB`)

### A. Kontaminasi EOG (`3.400` sampel uji)
*Baseline Noisy EOG: `Mean RMSE = 1.4076`, `Mean CC = 0.5916`, `Mean SNR_in = -2.50 dB`.*

| Peringkat | Pemetaan Citra 2D | Grid PNG | Best Val Ep | Status Training | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | 41 | Stabil | **0.4945** | **0.4779** | **0.3300** | **0.8703** | **6.77 dB** | **+9.27 dB** |
| **2** | **03. Morton Z-Order** | `32×32×4` | 94 | Stabil | 0.5781 | 0.5725 | 0.3954 | 0.8152 | 4.97 dB | +7.47 dB |
| **3** | **01. Hilbert** | `32×32×4` | 49 | NaN di Ep 61 | 0.5851 | 0.5799 | 0.4062 | 0.8116 | 4.86 dB | +7.36 dB |
| **4** | **05. Fermat Spiral** | `64×64×4` | 3 | Divergen (Ep 60) | 0.7086 | 0.7037 | 0.5616 | 0.7149 | 3.16 dB | +5.66 dB |
| **5** | **06. Vogel Spiral** | `64×64×4` | 8 | Divergen (Ep 20) | 0.7891 | 0.7838 | 0.5696 | 0.6558 | 2.27 dB | +4.77 dB |
| **6 ⚠️** | **02. Square Spiral** | `32×32×4` | 3 | NaN di Ep 7 | 1.1753 | 1.1695 | 0.8843 | 0.5803 | -0.94 dB | +1.56 dB |

### B. Kontaminasi EMG (`4.520` sampel uji)
*Baseline Noisy EMG: `Mean RMSE = 1.4076`, `Mean CC = 0.5957`, `Mean SNR_in = -2.50 dB`.*

| Peringkat | Pemetaan Citra 2D | Grid PNG | Best Val Ep | Status Training | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | 89 | Stabil | **0.6214** | **0.6155** | **0.4216** | **0.7750** | **4.43 dB** | **+6.93 dB** |
| **2** | **05. Fermat Spiral** | `64×64×4` | 79 | Stabil | 0.6341 | 0.6279 | 0.4424 | 0.7732 | 4.26 dB | +6.76 dB |
| **3** | **01. Hilbert** | `32×32×4` | 100 | Stabil | 0.6573 | 0.6529 | 0.4528 | 0.7477 | 3.86 dB | +6.36 dB |
| **4** | **03. Morton Z-Order** | `32×32×4` | 14 | NaN di Ep 63 | 0.6942 | 0.6906 | 0.5185 | 0.7139 | 3.35 dB | +5.85 dB |
| **5** | **02. Square Spiral** | `32×32×4` | 16 | Stabil (Stagnan) | 0.7003 | 0.6977 | 0.5181 | 0.7104 | 3.25 dB | +5.75 dB |
| **6** | **06. Vogel Spiral** | `64×64×4` | 73 | Stabil | 0.7791 | 0.7772 | 0.6468 | 0.6200 | 2.26 dB | +4.76 dB |

---

## 2. Rincian Performa Lintas Level SNR (`-7 dB`, `-5 dB`, `0 dB`, `+2 dB`)

### A. EOG — `CC_Denoised` dan `Delta_SNR_dB`
| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | **0.8188** | **0.8465** | **0.8980** | **0.9058** | **+12.26 dB** | **+10.99 dB** | **+7.66 dB** | **+5.99 dB** |
| **03. Morton Z-Order (32×32)** | 0.7450 | 0.7825 | 0.8503 | 0.8723 | +10.61 dB | +9.24 dB | +5.71 dB | +4.35 dB |
| **01. Hilbert (32×32)** | 0.7283 | 0.7751 | 0.8515 | 0.8741 | +10.28 dB | +9.04 dB | +5.69 dB | +4.36 dB |
| **05. Fermat Spiral (64×64)** | 0.5998 | 0.6581 | 0.7744 | 0.8150 | +8.74 dB | +7.41 dB | +3.91 dB | +2.56 dB |
| **06. Vogel Spiral (64×64)** | 0.5023 | 0.5771 | 0.7375 | 0.7952 | +7.14 dB | +6.21 dB | +3.38 dB | +2.28 dB |
| **02. Square Spiral (32×32)** | 0.3961 | 0.4769 | 0.6853 | 0.7555 | +1.97 dB | +1.86 dB | +1.30 dB | +0.85 dB |

### B. EMG — `CC_Denoised` dan `Delta_SNR_dB`
| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | 0.6254 | **0.7049** | **0.8507** | 0.8881 | **+9.23 dB** | **+8.11 dB** | **+5.72 dB** | **+4.86 dB** |
| **05. Fermat Spiral (64×64)** | **0.6255** | 0.7013 | 0.8499 | **0.8897** | +9.02 dB | +7.94 dB | +5.55 dB | +4.63 dB |
| **01. Hilbert (32×32)** | 0.6045 | 0.6760 | 0.8236 | 0.8655 | +9.00 dB | +7.71 dB | +4.97 dB | +4.01 dB |
| **03. Morton Z-Order (32×32)** | 0.5551 | 0.6338 | 0.7984 | 0.8459 | +8.60 dB | +7.28 dB | +4.38 dB | +3.34 dB |
| **02. Square Spiral (32×32)** | 0.5342 | 0.6234 | 0.8029 | 0.8524 | +8.36 dB | +7.14 dB | +4.35 dB | +3.23 dB |
| **06. Vogel Spiral (64×64)** | 0.4506 | 0.5254 | 0.7158 | 0.7824 | +7.94 dB | +6.40 dB | +3.08 dB | +1.88 dB |

---

## 3. Audit Teknis & Temuan Matematis-Arsitektural

### 1. Mengapa `IsoUNet` Lebih Lemah dari `HilbertCAE` & Mengalami Ketidakstabilan (`NaN`/Divergensi)?
1. **Ketiadaan Lapisan Normalisasi di `fp16` (`AMP`):**
   `IsoUNet` memiliki 14 lapis `IsoConv2d` bertumpuk (`e1 → e2 → e3 → bot → d3 → d2 → d1`) **tanpa `GroupNorm`/`BatchNorm`** dengan `lr = 1.5e-3` di bawah `torch.amp.autocast` (`fp16`, batas maksimal `65.504`). Tanpa normalisasi, magnitudo aktivasi melonjak melewati batas `fp16` pada 5 eksperimen (`square_spiral_eog` epoch 7, `vogel_eog` epoch 20, `fermat_eog` epoch 60, `hilbert_eog` epoch 61, `morton_emg` epoch 63).
2. **Filter Simetris `IsoConv2d` Tidak Mampu Membaca Turunan Berarah (*Directional Derivative*):**
   Karena memaksa bobot `kiri == kanan == atas == bawah`, `IsoConv2d` hanya dapat membentuk filter simetris seperti *Laplacian* (`[1, -2, 1]`) dan **kehilangan kemampuan menghitung turunan pertama berarah** (`[-1, 0, +1]`, gradien waktu $dx/dt$). Padahal pemisahan fase/tepi gelombang EEG sangat bergantung pada operator berarah, sehingga skor EOG `Hilbert` turun dari `0.8999` (`HilbertCAE`) menjadi `0.8116` (`IsoUNet`).

### 2. Mengapa `Raster Scan` Tetap Mengungguli `Hilbert` Bahkan Pada Filter Simetris `IsoConv2d`?
Secara teori awal, filter simetris diharapkan menghapus keunggulan arah baris milik `Raster`. Eksperimen membuktikan sebaliknya (`Raster EOG = 0.8703` vs `Hilbert = 0.8116`; `Raster EMG = 0.7750` vs `Hilbert = 0.7477`) karena:
- Pada **`Raster (32×32)`**, ke-4 tetangga sisi di setiap piksel interior **selalu memiliki selisih waktu konstan `{±1, ±32}`** di seluruh `420` jendela interior. Jadi meskipun `w_kiri == w_kanan == w_atas == w_bawah`, kombinasi linear nilai tersebut tetap konsisten mewakili tren lokal dan periodisitas $125\text{ ms}$.
- Pada **`Hilbert (32×32)`**, 2 dari 4 tetangga sisi selalu `±1` (`t-1, t+1`), **tetapi 2 tetangga sisi lainnya berubah-ubah lag waktunya** dari satu piksel ke piksel berikutnya (`±6, ±14, ±30, ...`) tergantung belokan fraktal. Akibatnya filter simetris `IsoConv2d` mencampur dua sampel berurutan dengan dua tetangga non-sekuensial yang jarak waktunya tidak seragam.

---

## 4. Rekap Lintas 4 Arsitektur (`Mini-DnCNN`, `HilbertCAE`, `PatchAttention`, `IsoUNet`)

| Arsitektur Model | Parameter | Peringkat #1 EOG | Peringkat #1 EMG | Posisi `01. Hilbert` (EOG / EMG) |
| :--- | :---: | :--- | :--- | :--- |
| **`Mini-DnCNN`** (`3×3` CNN) | `38.049` | **Raster** (`CC=0.8906`) | **Raster** (`CC=0.7852`) | #3 (`0.8766`) / #5 (`0.7597`) |
| **`HilbertCAE`** (`3×3` CAE) | `153.793` | **Raster** (`CC=0.9110`) | **Raster** (`CC=0.8038`) | #4 (`0.8999`) / #4 (`0.7809`) |
| **`PatchAttentionDenoiser`** (`4×4` Patch + Attention) | `285.249` | **Raster** (`CC=0.9093`) | **Morton** (`CC=0.8017`) | #4 (`0.9017`) / #4 (`0.7854`) |
| **`IsoUNet`** (`3×3` Simetris + `AvgPool2d`) | `280.737` | **Raster** (`CC=0.8703`) | **Raster** (`CC=0.7750`) | #3 (`0.8116`) / #3 (`0.7477`) |

### Kesimpulan Ilmiah Final
1. **Model Terbaik Secara Keseluruhan & Paling Mudah Dijelaskan:** **`HilbertCAE`** (`153.793` parameter) tetap menjadi arsitektur paling optimal, paling stabil, dan paling kuat di kelas konvolusi sederhana—mengalahkan `HilbertUNet` milik dosen (`786K` parameter) maupun `IsoUNet`.
2. **Satu-Satunya Model di Mana Pemetaan *Space-Filling* Mengalahkan `Raster`:** **`PatchAttentionDenoiser` (`4×4` Patch + Attention)** pada artefak **EMG** (`Morton Z-Order` juara #1, `CC = 0.8017`, `ΔSNR = +7.37 dB`, menggeser `Raster` ke #3).
3. **Posisi Ilmiah `Hilbert RGBA PNG`:** Di ke-4 arsitektur berbasiskan grid 2D (`N = 512`), `Hilbert` selalu berada di posisi #3–#5 dalam metrik denoising mentah terhadap `Raster` (`N = 512 = 16 × 32`) dan `Morton`. Kekuatan sejati `Hilbert RGBA PNG` terletak pada **sifat universal tanpa lompatan (`Max Jump = 1`) dan kekebalannya terhadap perubahan panjang sinyal $N$**, bukan pada keunggulan skor denoising terhadap `Raster` di panjang tetap `N = 512`.
