# Analisis Komprehensif Benchmark 6 Pemetaan Sinyal EEG ke Citra 2D (`Pipeline Dosen + HilbertCAE`, 100 Epoch — GPU Tesla T4)

Dokumen ini merangkum hasil penarikan dan analisis lengkap dari dua eksperimen Kaggle GPU Tesla T4 pada protokol **Pipeline Dosen (`HilbertCAE`, `153.793` parameter, loss `MSE + 0.8 * L1(|rfft|)`, `100 Epoch`)**:
1. **`akipss/dosen-pipeline-cae-hilbert-denoiser`** (`01. Hilbert`): output di `D:\Tsaqib\experiments\kaggle_dosen_pipeline_cae\kaggle_100ep_results\dosen_pipeline_cae_outputs\`
2. **`akipss/dosen-pipeline-cae-5-mappings`** (`02. Square Spiral`, `03. Morton Z-Order`, `04. Raster Scan`, `05. Fermat Spiral`, `06. Vogel Spiral`): output di `D:\Tsaqib\experiments\kaggle_dosen_pipeline_cae\kaggle_100ep_results_5_mappings\dosen_pipeline_cae_5_mappings_outputs\`

Seluruh 6 pemetaan menggunakan **wadah *lossless* IEEE-754 RGBA PNG (`MaxDiff = 0.0`, `Bit-Exact = True`)**, arsitektur model yang persis sama (`HilbertCAE`), pembagian dataset **80% Train / 10% Val / 10% Test** (`3.400` uji EOG dan `4.520` uji EMG lintas 10 level SNR `-7` s.d. `+2 dB`), serta evaluasi akhir **wajib melewati berkas PNG fisik**.

---

## 1. Ringkasan Hasil Uji End-to-End Lintas 10 Level SNR (`-7` s.d. `+2 dB`)

### A. Kontaminasi EOG (`3.400` sampel uji — Artefak Kedipan Mata Frekuensi Rendah)
*Baseline Noisy EOG: `Mean RMSE = 1.4076`, `Mean CC = 0.5916`, `Mean SNR_in = -2.50 dB`.*

| Peringkat | Pemetaan Citra 2D | Grid PNG | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) | Latensi PNG / SNR (dtk) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | 8 | **0.4146** | **0.4002** | **0.2756** | **0.9110** | **8.31 dB** | **+10.81 dB** | **0.2715** |
| **2** | **03. Morton Z-Order** | `32×32×4` | 8 | 0.4237 | 0.4115 | 0.2804 | 0.9071 | 8.00 dB | +10.50 dB | 0.2761 |
| **3** | **06. Vogel Spiral** | `64×64×4` | 57 | 0.4286 | 0.4155 | 0.2890 | 0.9036 | 7.93 dB | +10.43 dB | 0.6251 |
| **4** | **01. Hilbert** | `32×32×4` | 11 | 0.4395 | 0.4291 | 0.2960 | 0.8999 | 7.59 dB | +10.09 dB | 0.3440 |
| **5** | **02. Square Spiral** | `32×32×4` | 11 | 0.4718 | 0.4624 | 0.3333 | 0.8842 | 6.91 dB | +9.41 dB | 0.3134 |
| **6** | **05. Fermat Spiral** | `64×64×4` | 17 | 0.5032 | 0.4953 | 0.3526 | 0.8656 | 6.26 dB | +8.76 dB | 0.6317 |
| *Pembanding* | *Baseline Dosen (`HilbertUNet`, 786K)* | `32×32×4` | — | *0.4429* | *0.4295* | *0.2823* | *0.8986* | *7.60 dB* | *+10.10 dB* | — |

### B. Kontaminasi EMG (`4.520` sampel uji — Artefak Otot Frekuensi Tinggi)
*Baseline Noisy EMG: `Mean RMSE = 1.4076`, `Mean CC = 0.5957`, `Mean SNR_in = -2.50 dB`.*

| Peringkat | Pemetaan Citra 2D | Grid PNG | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) | Latensi PNG / SNR (dtk) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | 15 | **0.5932** | **0.5863** | **0.3871** | **0.8038** | **4.87 dB** | **+7.37 dB** | **0.3589** |
| **2** | **03. Morton Z-Order** | `32×32×4` | 17 | 0.5981 | 0.5925 | 0.3951 | 0.7986 | 4.75 dB | +7.25 dB | 0.3686 |
| **3** | **05. Fermat Spiral** | `64×64×4` | 22 | 0.6124 | 0.6065 | 0.3999 | 0.7887 | 4.56 dB | +7.06 dB | 0.9026 |
| **4** | **01. Hilbert** | `32×32×4` | 31 | 0.6213 | 0.6160 | 0.4098 | 0.7809 | 4.40 dB | +6.90 dB | 0.4668 |
| **5** | **02. Square Spiral** | `32×32×4` | 37 | 0.6238 | 0.6191 | 0.4079 | 0.7763 | 4.37 dB | +6.87 dB | 0.4227 |
| **6 ⚠️** | **06. Vogel Spiral** | `64×64×4` | 14 | 0.7615 | 0.7593 | 0.6014 | **0.6395** | **2.48 dB** | **+4.98 dB** | 0.8180 |
| *Pembanding* | *Baseline Dosen (`HilbertUNet`, 786K)* | `32×32×4` | — | *0.6364* | *0.6266* | *0.4203* | *0.7728* | *4.20 dB* | *+6.70 dB* | — |

---

## 2. Rincian Performa Lintas Level SNR (`-7 dB`, `-5 dB`, `0 dB`, `+2 dB`)

### A. EOG — `CC_Denoised` dan `Delta_SNR_dB`
| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | **0.8812** | **0.8995** | **0.9248** | **0.9297** | **+13.90 dB** | **+12.71 dB** | **+9.01 dB** | **+7.27 dB** |
| **03. Morton Z-Order (32×32)** | 0.8787 | 0.8972 | 0.9193 | 0.9224 | +13.74 dB | +12.50 dB | +8.57 dB | +6.73 dB |
| **06. Vogel Spiral (64×64)** | 0.8694 | 0.8910 | 0.9189 | 0.9235 | +13.53 dB | +12.35 dB | +8.60 dB | +6.84 dB |
| **01. Hilbert (32×32)** | 0.8653 | 0.8865 | 0.9156 | 0.9221 | +13.20 dB | +11.99 dB | +8.25 dB | +6.59 dB |
| **02. Square Spiral (32×32)** | 0.8476 | 0.8709 | 0.8999 | 0.9063 | +12.57 dB | +11.38 dB | +7.51 dB | +5.75 dB |
| **05. Fermat Spiral (64×64)** | 0.8279 | 0.8502 | 0.8827 | 0.8931 | +12.15 dB | +10.78 dB | +6.79 dB | +5.14 dB |

### B. EMG — `CC_Denoised` dan `Delta_SNR_dB`
| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | **0.6806** | **0.7462** | **0.8662** | **0.8986** | **+9.61 dB** | **+8.58 dB** | **+6.15 dB** | **+5.26 dB** |
| **03. Morton Z-Order (32×32)** | 0.6728 | 0.7409 | 0.8616 | 0.8929 | +9.60 dB | +8.51 dB | +5.97 dB | +4.99 dB |
| **05. Fermat Spiral (64×64)** | 0.6501 | 0.7246 | 0.8584 | 0.8925 | +9.27 dB | +8.23 dB | +5.87 dB | +4.97 dB |
| **01. Hilbert (32×32)** | 0.6423 | 0.7178 | 0.8499 | 0.8845 | +9.20 dB | +8.15 dB | +5.64 dB | +4.68 dB |
| **02. Square Spiral (32×32)** | 0.6242 | 0.7083 | 0.8511 | 0.8874 | +9.03 dB | +8.04 dB | +5.68 dB | +4.79 dB |
| **06. Vogel Spiral (64×64)** | **0.4710** | **0.5488** | **0.7326** | **0.7944** | **+7.99 dB** | **+6.55 dB** | **+3.36 dB** | **+2.30 dB** |

---

## 3. Analisis Temuan Utama & Interpretasi Ilmiah

### 1. Konsistensi Peringkat Lintas Arsitektur (`Mini-DnCNN` vs `HilbertCAE`)
Pola peringkat antar-pemetaan pada `HilbertCAE` (`153.793` parameter) **konsisten dengan temuan sebelumnya pada `Mini-DnCNN` (`38.049` parameter)** (`docs/KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md`):
- **Kandidat #1 di EOG & EMG:** **`Raster Scan (32×32)`** unggul di kedua artefak (`EOG CC = 0.9110 / ΔSNR = +10.81 dB`; `EMG CC = 0.8038 / ΔSNR = +7.37 dB`), diikuti **`Morton Z-Order (32×32)`** di posisi #2 (`EOG CC = 0.9071`; `EMG CC = 0.7986`).
- **Peningkatan Arsitektur (`HilbertCAE` mengungguli `Mini-DnCNN` dan `HilbertUNet`):**
  - Pada hampir seluruh pemetaan, `HilbertCAE` (encoder–decoder `32→16→32` residual tanpa `GroupNorm` dan tanpa *attention*) mencatat hasil lebih baik daripada `Mini-DnCNN` maupun baseline dosen `HilbertUNet` (`786.241` parameter).
  - Bahkan pada pemetaan **`01. Hilbert`**, `HilbertCAE` (`CC = 0.8999` EOG, `0.7809` EMG) menyamai/melampaui `HilbertUNet` dosen (`CC = 0.8986` EOG, `0.7728` EMG) dengan jumlah parameter **5× lebih sedikit**.

### 2. Mengapa `Raster` dan `Morton` Mengungguli `Hilbert` pada Arsitektur Konvolusi 2D?
- **Struktur Periode Teratur pada `Raster (32×32)`:**
  Pada grid `32×32`, satu baris `Raster` berisi `32` sampel berurutan (`32 / 256 = 0,125 detik`), sedangkan piksel tepat di atas/bawahnya berjarak tetap `Δt = 32` sampel. Filter konvolusi 2D `3×3` sekaligus membaca tetangga temporal sangat dekat secara horizontal (`t ± 1`) dan korelasi antar-lag periodik secara vertikal (`t ± 32`) dengan arah pemindaian seragam dari baris ke baris.
- **Konsekuensi Pelipatan Arah pada `Hilbert`:**
  Kurva `Hilbert` menjamin jarak Manhattan selalu `1` piksel (`Max Jump = 1`), namun orientasi belokannya berubah-ubah di tiap sub-kuadran `2×2`/`4×4`. Filter konvolusi 2D yang bersifat *translation-equivariant* bekerja lebih optimal pada orientasi teratur milik `Raster` (dan blok kuadran terstruktur `Morton`) dibanding orientasi fraktal yang berputar-putar pada `Hilbert`.
- **Peran `Hilbert` Tetap Krusial Secara Topologi Umum:**
  Meskipun `Raster` dan `Morton` unggul dalam skor denoising `N = 512`, `Hilbert` tetap memiliki sifat koherensi tetangga 1D→2D terbaik (`Max Jump = 1` vs `16` pada `Morton` dan `32` pada `Raster`, $r_{2D} = 0.8228$) serta **tidak sensitif terhadap perubahan panjang sinyal $N$** ketika lebar grid berbeda dengan periode kelipatan $N$.

### 3. Mengapa `Vogel Spiral (64×64)` Anjlok Parah di EMG (`CC = 0.6395`) tetapi Kuat di EOG (`CC = 0.9036`)?
- **Anomali EMG (`ΔSNR = +4.98 dB`, tertinggal `2,39 dB` dari `Raster`):**
  Vogel menempatkan sampel berurutan menggunakan sudut emas $\phi_{\text{gold}} \approx 137.508^\circ$, sehingga sampel $t$ dan $t+1$ terlempar berjauhan (`Max Jump = 76 piksel`, $r_{2D} = -0.0001$). Untuk artefak **EMG** (osilasi frekuensi tinggi `>20 Hz` yang berubah sangat cepat antar-sampel), model membutuhkan konteks lokal tetangga waktu agar dapat membedakan sinyal EEG dari derau otot. Akibat penghamburan Vogel, `HilbertCAE` gagal menyaring EMG (pada `SNR = +2 dB`, `ΔSNR` hanya `+2.30 dB` dan `CC = 0.7944`, bahkan nyaris stagnan sejak epoch 1).
- **Mengapa EOG Masih Bagus (`ΔSNR = +10.43 dB`)?**
  Artefak **EOG** didominasi gelombang kedipan frekuensi rendah (`0,5–4 Hz`) yang bentuknya berubah lambat dan berulang secara global sepanjang `512` sampel. Karena cakupan kanvas `64×64` + blok *downsampling* `32→16` pada CAE menyerap fitur global setelah dilatih lebih lama (**`Best Epoch = 57`**, paling lambat dibanding 5 pemetaan lain yang konvergen di epoch `8–17`), `HilbertCAE` masih mampu menebak komponen tren lambat EOG meski titik-titik waktunya tersebar.

### 4. Kebalikan `Vogel`: Mengapa `Fermat Spiral (64×64)` Lebih Baik di EMG (`#3`) daripada EOG (`#6`)?
- **Pada EMG (`CC = 0.7887`, `#3`):** `Fermat Spiral` ($r = c\sqrt{\theta}$) menjaga laju pertambahan luas yang merata dengan lompatan kecil (`Max Jump = 3 piksel`), sehingga ketetanggaan lokal mikro tetap terjaga untuk meredam derau frekuensi tinggi EMG.
- **Pada EOG (`CC = 0.8656`, `#6`):** Kanvas `64×64` berisi `4.096` piksel, padahal sampel aktif hanya `512` (`12,5%` area) sehingga `87,5%` area adalah *padding* nol di sudut luar lingkaran. Akibatnya, medan reseptif konvolusi mengalami dilusi spasial terhadap tren EOG berfrekuensi rendah dibandingkan kisi padat `32×32` (`50%` area aktif).

### 5. Efisiensi Komputasi & *Overfitting*
- **Kecepatan & Ukuran Grid:**
  Pemetaan **`32×32`** (`Raster`, `Morton`, `Hilbert`, `Square Spiral`) **2,2× hingga 3,8× lebih cepat** saat pelatihan (`~9,5–12,8 menit` per artefak) dan **2× lebih cepat** pada pipeline PNG fisik (`0,27–0,47 dtk` per batch SNR) dibanding **`64×64`** (`Fermat`, `Vogel`: `~36,5–48,5 menit` training; `0,63–0,90 dtk` pipeline PNG).
- **Titik Konvergensi Validasi (*Early Stopping*):**
  Pada seluruh pemetaan padat `32×32`, `Val RMSE` terbaik tercapai sangat cepat di **epoch `8–11`** (EOG) dan **epoch `15–37`** (EMG). Setelahnya `train_loss` terus menurun namun `val_rmse` perlahan naik, membuktikan bahwa seleksi checkpoint terbaik berbasis validasi wajib dipertahankan (dan training `30–40` epoch dengan *early stopping* sudah memadai untuk eksperimen lanjutan).

---

## 4. Kesimpulan untuk Bahan Paparan / Bab Pembahasan

1. **Kesetaraan Wadah (*Ceteris Paribus*):** Keenam pemetaan berhasil diuji secara adil di atas wadah *100% Bit-Exact IEEE-754 RGBA PNG* dan model identik `HilbertCAE` (`153.793` parameter), tanpa ada bias perbedaan presisi maupun arsitektur.
2. **Keunggulan Kisi Padat Kartesius (`32×32`):** Pemetaan padat `32×32` (`Raster`, `Morton`, `Hilbert`) secara konsisten memberikan rasio akurasi-dan-kecepatan terbaik untuk artefak frekuensi rendah (**EOG**) maupun frekuensi tinggi (**EMG**).
3. **Bukti Empiris Pentingnya Lokalitas Temporal:** Perbandingan kontras antara **`Vogel Spiral`** (anjlok di EMG `CC = 0.6395` akibat sudut emas `137.5°` yang menghancurkan ketetanggaan waktu) dengan **`Raster` (`CC = 0.8038`)**, **`Morton` (`CC = 0.7986`)**, **`Fermat` (`CC = 0.7887`)**, dan **`Hilbert` (`CC = 0.7809`)** membuktikan secara empiris bahwa **lokalitas ketetanggaan waktu pada grid 2D merupakan faktor penentu dalam denoising sinyal biosinyal berfrekuensi tinggi menggunakan konvolusi 2D**.
4. **Efektivitas `HilbertCAE`:** Mengganti `HilbertUNet` dosen (`786.241` param) dengan `HilbertCAE` (`153.793` param) memperkecil ukuran model sebesar **80,4%** sekaligus meningkatkan performa di kedua artefak (dan pada `Raster`/`Morton` bahkan melampaui `HilbertUNet` hingga `CC = 0.9110` di EOG dan `CC = 0.8038` di EMG).

---

## 5. Daftar Berkas Artefak Hasil Eksperimen

- **Notebook & Hasil `01. Hilbert`:**
  - `D:\Tsaqib\experiments\kaggle_dosen_pipeline_cae\dosen_pipeline_cae_hilbert_denoiser.ipynb`
  - `D:\Tsaqib\experiments\kaggle_dosen_pipeline_cae\kaggle_100ep_results\dosen_pipeline_cae_outputs\`
- **Notebook & Hasil `02–06` (5 Pemetaan Pembanding):**
  - `D:\Tsaqib\experiments\kaggle_dosen_pipeline_cae\dosen_pipeline_cae_5_mappings.ipynb`
  - `D:\Tsaqib\experiments\kaggle_dosen_pipeline_cae\kaggle_100ep_results_5_mappings\dosen_pipeline_cae_5_mappings_outputs\`
  - Tabel Rekap 6 Pemetaan: `ringkasan_6_mappings_lengkap_dosen_cae.csv`
  - Grafik Perbandingan 6 Pemetaan: `perbandingan_6_mappings_eog_dosen_cae.png`, `perbandingan_6_mappings_emg_dosen_cae.png`
  - Galeri PNG 5 Pemetaan: `galeri_5_mappings_eog_png.png`, `galeri_5_mappings_emg_png.png`
