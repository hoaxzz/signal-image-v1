# Analisis Komprehensif Benchmark 6 Pemetaan Sinyal EEG ke Citra 2D (`PatchAttentionDenoiser` 4×4, 100 Epoch — GPU Tesla T4)

Dokumen ini merangkum hasil penarikan dan analisis lengkap dari eksperimen Kaggle GPU Tesla T4 pada arsitektur baru **`PatchAttentionDenoiser`** (`285.249` parameter, `patch_size=4`, `d_model=96`, `2` Transformer Encoder layers, `4` attention heads, `2D Sinusoidal Positional Encoding`, loss `MSE + 0.8 * L1(|rfft|)`, `100 Epoch`):
- **Kernel Kaggle:** [`akipss/patch-attention-6-mappings-denoiser`](https://www.kaggle.com/code/akipss/patch-attention-6-mappings-denoiser)
- **Notebook Terisi Output Kaggle:** `D:\Tsaqib\experiments\kaggle_patch_attention\patch_attention_6_mappings_denoiser.ipynb`
- **Artefak Output Kaggle:** `D:\Tsaqib\experiments\kaggle_patch_attention\kaggle_100ep_results\patch_attention_6_mappings_outputs\`

Eksperimen ini dirancang khusus untuk menguji **Opsi 1**: mengganti konvolusi `3×3` murni (`HilbertCAE`) dengan **Patch-Embedding `4×4` + 2D Self-Attention**, di mana kurva *space-filling* (`Hilbert` dan `Morton`) memiliki **32/32 patch `4×4` (100%) berisi 16 sampel waktu yang utuh berurutan**, sedangkan `Raster Scan` memiliki **0/32 patch `4×4` yang utuh**. Seluruh 6 pemetaan dievaluasi end-to-end melewati berkas fisik **IEEE-754 RGBA PNG *lossless*** (`MaxDiff = 0.0`, `Bit-Exact = True`) pada `3.400` uji EOG dan `4.520` uji EMG (`SNR -7 s.d. +2 dB`).

---

## 1. Ringkasan Hasil Uji End-to-End Lintas 10 Level SNR (`-7` s.d. `+2 dB`)

### A. Kontaminasi EOG (`3.400` sampel uji — Artefak Kedipan Mata Frekuensi Rendah)
*Baseline Noisy EOG: `Mean RMSE = 1.4076`, `Mean CC = 0.5916`, `Mean SNR_in = -2.50 dB`.*

| Peringkat | Pemetaan Citra 2D | Grid PNG | Patch Utuh `4×4` | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | `0/32` | 4 | **0.4172** | **0.4030** | **0.2707** | **0.9093** | **8.26 dB** | **+10.76 dB** |
| **2** | **03. Morton Z-Order** | `32×32×4` | `32/32` | 6 | 0.4238 | 0.4111 | 0.2854 | 0.9063 | 8.02 dB | +10.52 dB |
| **3** | **05. Fermat Spiral** | `64×64×4` | — | 8 | 0.4241 | 0.4120 | 0.2847 | 0.9054 | 8.00 dB | +10.50 dB |
| **4** | **01. Hilbert** | `32×32×4` | `32/32` | 4 | 0.4324 | 0.4216 | 0.2946 | 0.9017 | 7.76 dB | +10.26 dB |
| **5** | **02. Square Spiral** | `32×32×4` | `0/21` | 10 | 0.4466 | 0.4333 | 0.2884 | 0.8966 | 7.56 dB | +10.06 dB |
| **6** | **06. Vogel Spiral** | `64×64×4` | — | 22 | 0.4494 | 0.4336 | 0.2919 | 0.8951 | 7.62 dB | +10.12 dB |

### B. Kontaminasi EMG (`4.520` sampel uji — Artefak Otot Frekuensi Tinggi)
*Baseline Noisy EMG: `Mean RMSE = 1.4076`, `Mean CC = 0.5957`, `Mean SNR_in = -2.50 dB`.*

| Peringkat | Pemetaan Citra 2D | Grid PNG | Patch Utuh `4×4` | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1 🥇** | **03. Morton Z-Order** | `32×32×4` | `32/32` | 7 | **0.5924** | **0.5857** | **0.3856** | **0.8017** | **4.87 dB** | **+7.37 dB** |
| **2** | **05. Fermat Spiral** | `64×64×4` | — | 12 | 0.6070 | 0.6015 | 0.4007 | 0.7904 | 4.61 dB | +7.11 dB |
| **3** | **04. Raster Scan** | `32×32×4` | `0/32` | 7 | 0.6093 | 0.6039 | 0.4041 | 0.7888 | 4.58 dB | +7.08 dB |
| **4** | **01. Hilbert** | `32×32×4` | `32/32` | 8 | 0.6128 | 0.6069 | 0.4069 | 0.7854 | 4.54 dB | +7.04 dB |
| **5** | **02. Square Spiral** | `32×32×4` | `0/21` | 12 | 0.6246 | 0.6201 | 0.4112 | 0.7767 | 4.34 dB | +6.84 dB |
| **6** | **06. Vogel Spiral** | `64×64×4` | — | 72 | 0.6424 | 0.6389 | 0.4341 | 0.7614 | 4.03 dB | +6.53 dB |

---

## 2. Rincian Performa Lintas Level SNR (`-7 dB`, `-5 dB`, `0 dB`, `+2 dB`)

### A. EOG — `CC_Denoised` dan `Delta_SNR_dB`
| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | 0.8718 | **0.8959** | **0.9258** | **0.9301** | +13.58 dB | **+12.56 dB** | **+9.05 dB** | **+7.31 dB** |
| **03. Morton Z-Order (32×32)** | **0.8794** | 0.8954 | 0.9190 | 0.9239 | **+13.83 dB** | +12.49 dB | +8.62 dB | +6.84 dB |
| **05. Fermat Spiral (64×64)** | 0.8662 | 0.8906 | 0.9234 | 0.9281 | +13.43 dB | +12.31 dB | +8.80 dB | +7.03 dB |
| **01. Hilbert (32×32)** | 0.8673 | 0.8874 | 0.9182 | 0.9248 | +13.41 dB | +12.14 dB | +8.45 dB | +6.75 dB |
| **02. Square Spiral (32×32)** | 0.8571 | 0.8823 | 0.9139 | 0.9207 | +13.05 dB | +11.93 dB | +8.28 dB | +6.61 dB |
| **06. Vogel Spiral (64×64)** | 0.8542 | 0.8778 | 0.9147 | 0.9237 | +13.10 dB | +11.90 dB | +8.40 dB | +6.85 dB |

### B. EMG — `CC_Denoised` dan `Delta_SNR_dB`
| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **03. Morton Z-Order (32×32)** | **0.6791** | **0.7445** | **0.8636** | **0.8965** | **+9.70 dB** | **+8.62 dB** | **+6.10 dB** | **+5.20 dB** |
| **05. Fermat Spiral (64×64)** | 0.6591 | 0.7298 | 0.8564 | 0.8896 | +9.48 dB | +8.37 dB | +5.83 dB | +4.88 dB |
| **04. Raster Scan (32×32)** | 0.6547 | 0.7269 | 0.8562 | 0.8901 | +9.40 dB | +8.32 dB | +5.82 dB | +4.89 dB |
| **01. Hilbert (32×32)** | 0.6549 | 0.7244 | 0.8515 | 0.8863 | +9.46 dB | +8.33 dB | +5.72 dB | +4.78 dB |
| **02. Square Spiral (32×32)** | 0.6324 | 0.7105 | 0.8489 | 0.8843 | +9.14 dB | +8.05 dB | +5.60 dB | +4.67 dB |
| **06. Vogel Spiral (64×64)** | 0.6203 | 0.6970 | 0.8319 | 0.8665 | +9.06 dB | +7.90 dB | +5.16 dB | +4.06 dB |

---

## 3. Perbandingan Langsung: `HilbertCAE` vs `PatchAttentionDenoiser` (6 Pemetaan)

| Pemetaan | EOG `HilbertCAE` (CC / ΔSNR) | EOG `PatchAttn` (CC / ΔSNR) | Perubahan EOG | EMG `HilbertCAE` (CC / ΔSNR) | EMG `PatchAttn` (CC / ΔSNR) | Perubahan EMG |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **01. Hilbert (32×32)** | 0.8999 / +10.09 | **0.9017 / +10.26** | **+0.0018 / +0.17 dB** | 0.7809 / +6.90 | **0.7854 / +7.04** | **+0.0045 / +0.14 dB** |
| **02. Square Spiral (32×32)** | 0.8842 / +9.41 | **0.8966 / +10.06** | **+0.0124 / +0.65 dB** | 0.7763 / +6.87 | **0.7767 / +6.84** | +0.0004 / -0.03 dB |
| **03. Morton Z-Order (32×32)** | **0.9071** / +10.50 | 0.9063 / **+10.52** | -0.0008 / +0.02 dB | 0.7986 / +7.25 | **0.8017 / +7.37** (#1!) | **+0.0031 / +0.12 dB** |
| **04. Raster Scan (32×32)** | **0.9110 / +10.81** | 0.9093 / +10.76 | -0.0017 / -0.05 dB | **0.8038 / +7.37** | 0.7888 / +7.08 (#3) | **-0.0150 / -0.29 dB** |
| **05. Fermat Spiral (64×64)** | 0.8656 / +8.76 | **0.9054 / +10.50** | **+0.0398 / +1.74 dB** | 0.7887 / +7.06 | **0.7904 / +7.11** (#2!) | **+0.0017 / +0.05 dB** |
| **06. Vogel Spiral (64×64)** | **0.9036 / +10.43** | 0.8951 / +10.12 | -0.0085 / -0.31 dB | 0.6395 / +4.98 | **0.7614 / +6.53** | **+0.1219 / +1.55 dB** |

---

## 4. Temuan Kunci & Penjelasan Matematis-Arsitektural

### 1. Hipotesis Kontiguitas Patch `4×4` Terbukti Nyata di EMG — `Morton Z-Order` Menjadi Juara #1 dan `Raster` Turun ke #3
- Pada kedua arsitektur konvolusi murni sebelumnya (`Mini-DnCNN` dan `HilbertCAE`), **`Raster Scan` selalu menjadi #1** di EOG maupun EMG.
- Begitu beralih ke `PatchAttentionDenoiser` (`patch_size=4`), **`Raster Scan` anjlok di EMG** dari `CC = 0.8038` (`+7.37 dB`) menjadi `CC = 0.7888` (`+7.08 dB`, turun ke peringkat #3), bahkan kalah dari `Morton` (`0.8017`) dan `Fermat` (`0.7904`).
- **Mengapa?** Untuk derau otot **EMG** (frekuensi tinggi `>20 Hz`), ketepatan tokenisasi lokal sangat menentukan. Pada `Raster (32×32)`, setiap patch `4×4` hanya memotong **4 potongan baris terpisah** (`0/32` patch kontinu), sehingga embedding `4×4` mencampur 4 segmen waktu yang terputus. Sebaliknya, **`Morton Z-Order (32×32)`** memetakan **32/32 patch `4×4` (100%) sebagai blok 16 sampel waktu yang utuh berurutan**, dan langsung melesat menjadi **juara #1 EMG di seluruh level SNR** (`-7, -5, 0, +2 dB`) serta mengalahkan `Raster` pada EOG kondisi paling berat (`SNR = -7 dB`: `Morton CC = 0.8794 / +13.83 dB` vs `Raster 0.8718 / +13.58 dB`).

### 2. Mengapa `Morton Z-Order` Tetap Mengungguli `Hilbert` di `PatchAttentionDenoiser`?
Meskipun `Hilbert` dan `Morton` sama-sama memiliki `32/32` patch `4×4` yang utuh secara temporal, audit struktur internal di dalam masing-masing patch `4×4` menemukan perbedaan geometris krusial:
- `PatchAttentionDenoiser` menggunakan satu layer bobot bersama `Conv2d(2, 96, kernel_size=4, stride=4)` untuk memproyeksikan setiap patch `4×4` menjadi token vektor `96`-dimensi.
- **Audit jumlah variasi urutan indeks waktu internal di dalam `32` patch `4×4` penuh:**
  - **`Morton Z-Order (32×32)`:** hanya memiliki **`1` variasi urutan internal** di seluruh `32/32` patch (setiap patch `4×4` selalu berpola huruf Z yang identik!). Akibatnya satu filter `4×4` bekerja dengan simetri 100% di seluruh token.
  - **`Hilbert (32×32)`:** memiliki **`4` variasi urutan internal berbeda** di dalam `32` patch `4×4` (pola huruf U menghadap atas, bawah, kiri, kanan akibat rotasi/refleksi kuadran Hilbert). Satu bobot `Conv2d 4×4` bersama tetap harus berkompromi mempelajari 4 orientasi rotasi sekaligus.
  - **`Square Spiral (32×32)`:** memiliki **`8` variasi urutan internal** di antara `21` patch penuh (dan `0` patch utuh kontinu).
- Inilah alasan mengapa **`Hilbert` naik performa dibanding `HilbertCAE`** (`EOG: 0.8999 → 0.9017`, `EMG: 0.7809 → 0.7854`, bahkan menyalip `Raster` pada EMG `-7 dB`: `0.6549` vs `0.6547`), namun **`Morton Z-Order`** memetik keuntungan paling bersih karena menggabungkan **100% kontiguitas patch `4×4`** *dan* **100% keseragaman orientasi Z di dalam setiap patch**.

### 3. Mengapa `Fermat Spiral` & `Vogel Spiral` (Kanvas `64×64`) Melonjak Drastis di `PatchAttentionDenoiser`?
- **Lonjakan `Fermat Spiral (64×64)` di EOG (`0.8656 → 0.9054`, `+1.74 dB`):**
  Pada `HilbertCAE` (konvolusi `3×3`), area aktif `512` sampel yang hanya mengisi `12,5%` kanvas `64×64` membuat medan reseptif konvolusi terpecah oleh piksel kosong (*zero padding*). Pada `PatchAttentionDenoiser`, *Self-Attention* menghubungkan seluruh `256` token `4×4` secara langsung dalam 1 langkah (`O(1)` jarak graf), sehingga `Fermat` naik dari posisi **#6 menjadi #3** di EOG dan **#2** di EMG (`0.7904`).
- **Lonjakan `Vogel Spiral (64×64)` di EMG (`0.6395 → 0.7614`, `+1.55 dB`):**
  Karena Vogel menghamburkan sampel berurutan hingga `Max Jump = 76 piksel`, konvolusi lokal `3×3` pada `HilbertCAE` lumpuh total di EMG (`0.6395`). Dengan *Global Self-Attention*, `PatchAttentionDenoiser` mampu mencocokkan pasangan sampel yang terpencar jauh across kanvas `64×64`, sehingga korelasi EMG naik drastis sebesar `+0.1219` (meski tetap di peringkat #6 karena hilangnya kontinuitas lokal mikro di dalam patch `4×4`).

### 4. Catatan Penting Konvergensi (`Best Epoch` vs `Epoch 100`) & Arah Lanjutan (Opsi 2)
- Pada seluruh pemetaan `32×32`, `Best Val RMSE` tercapai sangat cepat pada **Epoch `4–12`** sebelum mulai sedikit *overfitting* di epoch lanjut (karena seluruh eksperimen memakai `lr=1e-3`, `CosineAnnealingLR`, tanpa *early stopping* — dan model terbaik otomatis disimpan berdasarkan *checkpoint* `Best Val RMSE`).
- **Pelajaran langsung untuk eksperimen lanjutan jika ingin menguji `Hilbert` menjadi #1 mutlak:**
  - Di arsitektur `PatchAttentionDenoiser`, `Hilbert` kalah dari `Morton` murni karena `Hilbert` punya **4 orientasi rotasi internal `4×4`** sedangkan `Morton` hanya **1 orientasi Z**.
  - Jika menggunakan **Opsi 2 (*Hilbert-Indexed Tokenization* / *Graph-Pixel Attention*)** atau menyelaraskan orientasi kanonik di dalam token `16`-sampel (atau `1D Conv + Hilbert 2D-PE`), ketidakseragaman `4` orientasi rotasi internal `Hilbert` akan hilang sama sekali sambil mempertahankan `Max Jump = 1` milik Hilbert (yang tidak dimiliki `Morton` karena `Morton` punya `Max Jump = 16`).
