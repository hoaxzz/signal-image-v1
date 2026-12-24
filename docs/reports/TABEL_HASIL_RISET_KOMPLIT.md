# Kompilasi Seluruh Tabel Markdown Riset EEG

Dokumen ini menghimpun tabel Markdown dari dokumen `.md` di workspace, termasuk hasil benchmark, tabel metodologi, dan tabel literatur yang tercantum dalam laporan. Isi setiap tabel dipertahankan dari sumber. Tabel identik hanya ditampilkan sekali; seluruh sumber identik dicantumkan. Karena protokol eksperimen berbeda, angka dari studi berbeda tidak boleh dibandingkan langsung tanpa memeriksa protokolnya.

## Indeks sumber

- `BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`
- `docs/ANALISIS_6_MAPPING_ISO_UNET.md`
- `docs/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`
- `docs/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`
- `docs/BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`
- `docs/DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md`
- `docs/DRAFT_PAPER_SCOPUS_EN.md`
- `docs/DRAFT_PAPER_SCOPUS_ID.md`
- `docs/DRAFT_TESIS_TRANSFORMASI_HILBERT_EEG.md`
- `docs/HILBERT_TRANSFORMATION_PAPER_DRAFT.md`
- `docs/KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md`
- `docs/METODE_TRANSFORMASI_SINYAL_KE_CITRA.md`
- `docs/REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md`
- `docs/SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md`
- `docs/UJI_AWAL_11_MODEL_10_VARIABEL.md`
- `experiments/kaggle_dosen_pipeline_cae/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`
- `experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md`
- `experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`
- `TABEL_HASIL_KESELURUHAN_RISET.md`

**Jumlah tabel unik:** 55 (dari 76 kemunculan tabel).

## Tabel 1 — 3.2.1 Hasil Output Perbandingan 1: Benchmark 12 Metode Transformasi Sinyal 1D ke Citra 2D

Sumber: `BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`, `docs/BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`

| No    | Kandidat Metode Transformasi   | Rumpun Metode     | Dimensi Citra      | Sifat Rekonstruksi (*Bit-Exact*) | Galat Rekonstruksi (RMSE) | Galat Relatif (PRD %) | Korelasi Rekonstruksi ($r$) | Langkah Maksimum | Selisih Waktu Tetangga 2D (Mean) | Korelasi Spasial 2D ($r_{2D} \uparrow$) | Kehalusan Spasial (Norm TV $\downarrow$) | Ukuran Berkas per Sinyal | Waktu Round-Trip |
| :---: | :----------------------------- | :---------------- | :----------------: | :------------------------------: | :-----------------------: | :-------------------: | :-------------------------: | :--------------: | :------------------------------: | :-------------------------------------: | :--------------------------------------: | :----------------------: | :--------------: |
| **1** | **Hilbert RGBA PNG (Dipilih)** | **Space-Filling** | `32×32×4`          | **100% (Lossless)**              | **0,000000**              | **0,0000%**           | **1,0000**                  | **1 piksel**     | **12,75 sampel**                 | **0,8228**                              | **0,3572**                               | **2,10 KB**              | **0,375 ms**     |
| 2     | Square Spiral RGBA PNG         | Spiral Folding    | `32×32×4`          | 100% (Lossless)                  | 0,000000                  | 0,0000%               | 1,0000                      | 1 piksel         | 28,05 sampel                     | 0,5409                                  | 0,6020                                   | 2,12 KB                  | 0,311 ms         |
| 3     | Morton / Z-Order RGBA PNG      | Space-Filling     | `32×32×4`          | 100% (Lossless)                  | 0,000000                  | 0,0000%               | 1,0000                      | 16 piksel        | 11,16 sampel                     | 0,8172                                  | 0,3818                                   | 2,01 KB                  | 0,227 ms         |
| 4     | Raster RGBA PNG                | Spatial Folding   | `32×32×4`          | 100% (Lossless)                  | 0,000000                  | 0,0000%               | 1,0000                      | 32 piksel        | 16,25 sampel                     | 0,7205                                  | 0,4655                                   | 1,99 KB                  | 0,220 ms         |
| 5     | Raster Grayscale 8-bit PNG     | Spatial Folding   | `32×32`            | 0% (Lossy)                       | 0,010920                  | 0,5996%               | 0,99998                     | 32 piksel        | 16,25 sampel                     | 0,7205                                  | 0,4655                                   | 0,48 KB                  | 0,147 ms         |
| 6     | SWT 2D Coeffs (Haar 4L)        | Time-Frequency    | `5×512` (`.npy`)   | 0% (Lossy)*                      | 0,000000*                 | 0,00001%              | 1,0000                      | —                | —                                | 0,6782                                  | 0,3153                                   | 10,37 KB                 | 0,255 ms         |
| 7     | STFT Complex (R+I+L)           | Time-Frequency    | `3×33×33` (`.npy`) | 0% (Lossy)*                      | 0,000000*                 | 0,00001%              | 1,0000                      | —                | —                                | 0,8550                                  | 0,1627                                   | 13,20 KB                 | 0,537 ms         |
| 8     | STFT Mag + Griffin-Lim         | Time-Frequency    | `33×33` (`.npy`)   | 0% (Lossy)                       | 2,662886                  | 146,2180%             | -0,1349                     | —                | —                                | 0,8550                                  | 0,1627                                   | 4,48 KB                  | 13,546 ms        |
| 9     | CWT Scalogram (Morlet)         | Time-Frequency    | `32×512` (`.npy`)  | 0% (Lossy)                       | 1,512942                  | 83,0751%              | 0,5570                      | —                | —                                | 0,9625                                  | 0,1107                                   | 65,66 KB                 | 1,823 ms         |
| 10    | GASF ([0,1] Best-Case)         | Dynamic Field     | `512×512` (`.npy`) | 0% (Lossy)                       | 0,000002                  | 0,00009%              | 1,0000                      | —                | —                                | 0,9911                                  | 0,0883                                   | 1.048,70 KB              | 3,182 ms         |
| 11    | MTF (Markov Field)             | Dynamic Field     | `512×512` (`.npy`) | 0% (Non-Inv)                     | Tidak Dapat Dibalik       | Non-Inv               | Non-Inv                     | —                | —                                | 0,8260                                  | 0,2406                                   | 1.048,70 KB              | —                |
| 12    | Recurrence Plot (RP)           | Dynamic Field     | `512×512` (PNG)    | 0% (Non-Inv)                     | Tidak Dapat Dibalik       | Non-Inv               | Non-Inv                     | —                | —                                | 0,6431                                  | 0,2800                                   | 18,48 KB                 | —                |

## Tabel 2 — 3.2.2 Hasil Output Perbandingan 2: Benchmark 14 Varian Circular Mapping

Sumber: `BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`, `docs/BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`, `docs/DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md`, `docs/DRAFT_PAPER_SCOPUS_ID.md`, `docs/SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md`

| No | Kandidat Metode Transformasi | Kelompok Mekanisme | Dimensi Citra | Sifat Rekonstruksi (Bit-Exact) | Galat Rekonstruksi (RMSE) | Langkah Maksimum | Korelasi Spasial 2D | Ukuran Berkas per Sinyal |
|:---:|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| | **KELOMPOK 1: LANGSUNG VARIABEL** | | | | | | | |
| 1 | Direct Polar Plot | Langsung Variabel | `64x64` | 0% (Lossy) | 0,133059 | 4 piksel | 0,4741 | 1,42 KB |
| 2 | Archimedean Spiral | Langsung Variabel | `64x64` | 0% (Lossy) | 0,481926 | 5 piksel | 0,1637 | 2,40 KB |
| 3 | Fermat Spiral | Langsung Variabel | `64x64` | 100% (Lossless) | 0,000000 | 3 piksel | 0,1625 | 2,78 KB |
| 4 | Vogel / Golden Spiral | Langsung Variabel | `64x64` | 100% (Lossless) | 0,000000 | 76 piksel | -0,0001 | 2,88 KB |
| 5 | Symmetric Dot (SDP) | Langsung Variabel | `64x64` | 0% (Non-Invertible) | Tidak Dapat Dibalik | — | 0,7678 | 2,18 KB |
| 6 | Hilbert Polar Map | Langsung Variabel | `64x64` | 0% (Lossy) | 0,063951 | 10 piksel | 0,2607 | 1,64 KB |
| 7 | Poincaré Polar Map | Langsung Variabel | `64x64` | 0% (Non-Invertible) | Tidak Dapat Dibalik | — | 0,7295 | 0,67 KB |
| 8 | Complex FFT Polar | Langsung Variabel | `64x64` | 0% (Lossy) | 1,363625 | 50 piksel | 0,3285 | 1,06 KB |
| 9 | Learnable Polar Map | Langsung Variabel | `64x64` | 0% (Lossy) | 0,545156 | 9 piksel | 0,0776 | 2,61 KB |
| | **KELOMPOK 2: GRID TETAP** | | | | | | | |
| 10 | Polar Sector / Grid | Grid Tetap | `64x64` | 0% (Lossy) | 0,349102 | 8 piksel | 0,8105 | 4,96 KB |
| 11 | Concentric Ring | Grid Tetap | `64x64` | 0% (Lossy) | 0,295122 | 7 piksel | 0,1754 | 2,43 KB |
| 12 | Adaptive Polar-GAF | Grid Tetap | `64x64` | 0% (Lossy) | 2,691449 | — | 0,2601 | 2,07 KB |
| 13 | Polar Recurrence Plot | Grid Tetap | `64x64` | 0% (Non-Invertible) | Tidak Dapat Dibalik | — | 0,2000 | 0,25 KB |
| 14 | Polar Scalogram | Grid Tetap | `64x64` | 0% (Lossy) | 1,631531 | — | 0,4221 | 8,00 KB |

## Tabel 3 — 3.3.1 Pembuatan Kontaminasi Sinyal (EOG & EMG) dan Protokol Bebas Kebocoran Data

Sumber: `BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`, `docs/BAB_3_METODOLOGI_PENELITIAN_HILBERT.md`

| Jenis Kontaminasi | Jumlah Pasangan Unik | Jumlah Tingkat SNR | Total Sampel Kontaminasi | Partisi Latih (80%) | Partisi Validasi (10%) | Partisi Uji (10%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kontaminasi EOG** | 3.400 | 10 ($-7\text{ dB}$ s.d. $+2\text{ dB}$) | 34.000 | 27.200 | 3.400 | 3.400 |
| **Kontaminasi EMG** | 4.514 | 10 ($-7\text{ dB}$ s.d. $+2\text{ dB}$) | 45.140 | 36.110 | 4.510 | 4.520 |

## Tabel 4 — A. Kontaminasi EOG (`3.400` sampel uji)

Sumber: `docs/ANALISIS_6_MAPPING_ISO_UNET.md`, `experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md`

| Peringkat | Pemetaan Citra 2D | Grid PNG | Best Val Ep | Status Training | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | 41 | Stabil | **0.4945** | **0.4779** | **0.3300** | **0.8703** | **6.77 dB** | **+9.27 dB** |
| **2** | **03. Morton Z-Order** | `32×32×4` | 94 | Stabil | 0.5781 | 0.5725 | 0.3954 | 0.8152 | 4.97 dB | +7.47 dB |
| **3** | **01. Hilbert** | `32×32×4` | 49 | NaN di Ep 61 | 0.5851 | 0.5799 | 0.4062 | 0.8116 | 4.86 dB | +7.36 dB |
| **4** | **05. Fermat Spiral** | `64×64×4` | 3 | Divergen (Ep 60) | 0.7086 | 0.7037 | 0.5616 | 0.7149 | 3.16 dB | +5.66 dB |
| **5** | **06. Vogel Spiral** | `64×64×4` | 8 | Divergen (Ep 20) | 0.7891 | 0.7838 | 0.5696 | 0.6558 | 2.27 dB | +4.77 dB |
| **6 ⚠️** | **02. Square Spiral** | `32×32×4` | 3 | NaN di Ep 7 | 1.1753 | 1.1695 | 0.8843 | 0.5803 | -0.94 dB | +1.56 dB |

## Tabel 5 — B. Kontaminasi EMG (`4.520` sampel uji)

Sumber: `docs/ANALISIS_6_MAPPING_ISO_UNET.md`, `experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md`

| Peringkat | Pemetaan Citra 2D | Grid PNG | Best Val Ep | Status Training | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | 89 | Stabil | **0.6214** | **0.6155** | **0.4216** | **0.7750** | **4.43 dB** | **+6.93 dB** |
| **2** | **05. Fermat Spiral** | `64×64×4` | 79 | Stabil | 0.6341 | 0.6279 | 0.4424 | 0.7732 | 4.26 dB | +6.76 dB |
| **3** | **01. Hilbert** | `32×32×4` | 100 | Stabil | 0.6573 | 0.6529 | 0.4528 | 0.7477 | 3.86 dB | +6.36 dB |
| **4** | **03. Morton Z-Order** | `32×32×4` | 14 | NaN di Ep 63 | 0.6942 | 0.6906 | 0.5185 | 0.7139 | 3.35 dB | +5.85 dB |
| **5** | **02. Square Spiral** | `32×32×4` | 16 | Stabil (Stagnan) | 0.7003 | 0.6977 | 0.5181 | 0.7104 | 3.25 dB | +5.75 dB |
| **6** | **06. Vogel Spiral** | `64×64×4` | 73 | Stabil | 0.7791 | 0.7772 | 0.6468 | 0.6200 | 2.26 dB | +4.76 dB |

## Tabel 6 — A. EOG — `CC_Denoised` dan `Delta_SNR_dB`

Sumber: `docs/ANALISIS_6_MAPPING_ISO_UNET.md`, `experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md`

| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | **0.8188** | **0.8465** | **0.8980** | **0.9058** | **+12.26 dB** | **+10.99 dB** | **+7.66 dB** | **+5.99 dB** |
| **03. Morton Z-Order (32×32)** | 0.7450 | 0.7825 | 0.8503 | 0.8723 | +10.61 dB | +9.24 dB | +5.71 dB | +4.35 dB |
| **01. Hilbert (32×32)** | 0.7283 | 0.7751 | 0.8515 | 0.8741 | +10.28 dB | +9.04 dB | +5.69 dB | +4.36 dB |
| **05. Fermat Spiral (64×64)** | 0.5998 | 0.6581 | 0.7744 | 0.8150 | +8.74 dB | +7.41 dB | +3.91 dB | +2.56 dB |
| **06. Vogel Spiral (64×64)** | 0.5023 | 0.5771 | 0.7375 | 0.7952 | +7.14 dB | +6.21 dB | +3.38 dB | +2.28 dB |
| **02. Square Spiral (32×32)** | 0.3961 | 0.4769 | 0.6853 | 0.7555 | +1.97 dB | +1.86 dB | +1.30 dB | +0.85 dB |

## Tabel 7 — B. EMG — `CC_Denoised` dan `Delta_SNR_dB`

Sumber: `docs/ANALISIS_6_MAPPING_ISO_UNET.md`, `experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md`

| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | 0.6254 | **0.7049** | **0.8507** | 0.8881 | **+9.23 dB** | **+8.11 dB** | **+5.72 dB** | **+4.86 dB** |
| **05. Fermat Spiral (64×64)** | **0.6255** | 0.7013 | 0.8499 | **0.8897** | +9.02 dB | +7.94 dB | +5.55 dB | +4.63 dB |
| **01. Hilbert (32×32)** | 0.6045 | 0.6760 | 0.8236 | 0.8655 | +9.00 dB | +7.71 dB | +4.97 dB | +4.01 dB |
| **03. Morton Z-Order (32×32)** | 0.5551 | 0.6338 | 0.7984 | 0.8459 | +8.60 dB | +7.28 dB | +4.38 dB | +3.34 dB |
| **02. Square Spiral (32×32)** | 0.5342 | 0.6234 | 0.8029 | 0.8524 | +8.36 dB | +7.14 dB | +4.35 dB | +3.23 dB |
| **06. Vogel Spiral (64×64)** | 0.4506 | 0.5254 | 0.7158 | 0.7824 | +7.94 dB | +6.40 dB | +3.08 dB | +1.88 dB |

## Tabel 8 — 4. Rekap Lintas 4 Arsitektur (`Mini-DnCNN`, `HilbertCAE`, `PatchAttention`, `IsoUNet`)

Sumber: `docs/ANALISIS_6_MAPPING_ISO_UNET.md`, `experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md`

| Arsitektur Model                                   | Parameter | Peringkat #1 EOG         | Peringkat #1 EMG         | Posisi `01. Hilbert` (EOG / EMG) |
| :------------------------------------------------- | :-------: | :----------------------- | :----------------------- | :------------------------------- |
| `Mini-DnCNN` (`3×3` CNN)                           | `38.049`  | **Raster** (`CC=0.8906`) | **Raster** (`CC=0.7852`) | #3 (`0.8766`) / #5 (`0.7597`)    |
| `HilbertCAE` (`3×3` CAE)                           | `153.793` | **Raster** (`CC=0.9110`) | **Raster** (`CC=0.8038`) | #4 (`0.8999`) / #4 (`0.7809`)    |
| `PatchAttentionDenoiser` (`4×4` Patch + Attention) | `285.249` | **Raster** (`CC=0.9093`) | **Morton** (`CC=0.8017`) | #4 (`0.9017`) / #4 (`0.7854`)    |
| `IsoUNet` (`3×3` Simetris + `AvgPool2d`)           | `280.737` | **Raster** (`CC=0.8703`) | **Raster** (`CC=0.7750`) | #3 (`0.8116`) / #3 (`0.7477`)    |

## Tabel 9 — A. Kontaminasi EOG (`3.400` sampel uji — Artefak Kedipan Mata Frekuensi Rendah)

Sumber: `docs/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`, `experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`

| Peringkat | Pemetaan Citra 2D | Grid PNG | Patch Utuh `4×4` | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **04. Raster Scan** | `32×32×4` | `0/32` | 4 | **0.4172** | **0.4030** | **0.2707** | **0.9093** | **8.26 dB** | **+10.76 dB** |
| **2** | **03. Morton Z-Order** | `32×32×4` | `32/32` | 6 | 0.4238 | 0.4111 | 0.2854 | 0.9063 | 8.02 dB | +10.52 dB |
| **3** | **05. Fermat Spiral** | `64×64×4` | — | 8 | 0.4241 | 0.4120 | 0.2847 | 0.9054 | 8.00 dB | +10.50 dB |
| **4** | **01. Hilbert** | `32×32×4` | `32/32` | 4 | 0.4324 | 0.4216 | 0.2946 | 0.9017 | 7.76 dB | +10.26 dB |
| **5** | **02. Square Spiral** | `32×32×4` | `0/21` | 10 | 0.4466 | 0.4333 | 0.2884 | 0.8966 | 7.56 dB | +10.06 dB |
| **6** | **06. Vogel Spiral** | `64×64×4` | — | 22 | 0.4494 | 0.4336 | 0.2919 | 0.8951 | 7.62 dB | +10.12 dB |

## Tabel 10 — B. Kontaminasi EMG (`4.520` sampel uji — Artefak Otot Frekuensi Tinggi)

Sumber: `docs/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`, `experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`

| Peringkat | Pemetaan Citra 2D | Grid PNG | Patch Utuh `4×4` | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1 🥇** | **03. Morton Z-Order** | `32×32×4` | `32/32` | 7 | **0.5924** | **0.5857** | **0.3856** | **0.8017** | **4.87 dB** | **+7.37 dB** |
| **2** | **05. Fermat Spiral** | `64×64×4` | — | 12 | 0.6070 | 0.6015 | 0.4007 | 0.7904 | 4.61 dB | +7.11 dB |
| **3** | **04. Raster Scan** | `32×32×4` | `0/32` | 7 | 0.6093 | 0.6039 | 0.4041 | 0.7888 | 4.58 dB | +7.08 dB |
| **4** | **01. Hilbert** | `32×32×4` | `32/32` | 8 | 0.6128 | 0.6069 | 0.4069 | 0.7854 | 4.54 dB | +7.04 dB |
| **5** | **02. Square Spiral** | `32×32×4` | `0/21` | 12 | 0.6246 | 0.6201 | 0.4112 | 0.7767 | 4.34 dB | +6.84 dB |
| **6** | **06. Vogel Spiral** | `64×64×4` | — | 72 | 0.6424 | 0.6389 | 0.4341 | 0.7614 | 4.03 dB | +6.53 dB |

## Tabel 11 — A. EOG — `CC_Denoised` dan `Delta_SNR_dB`

Sumber: `docs/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`, `experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`

| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | 0.8718 | **0.8959** | **0.9258** | **0.9301** | +13.58 dB | **+12.56 dB** | **+9.05 dB** | **+7.31 dB** |
| **03. Morton Z-Order (32×32)** | **0.8794** | 0.8954 | 0.9190 | 0.9239 | **+13.83 dB** | +12.49 dB | +8.62 dB | +6.84 dB |
| **05. Fermat Spiral (64×64)** | 0.8662 | 0.8906 | 0.9234 | 0.9281 | +13.43 dB | +12.31 dB | +8.80 dB | +7.03 dB |
| **01. Hilbert (32×32)** | 0.8673 | 0.8874 | 0.9182 | 0.9248 | +13.41 dB | +12.14 dB | +8.45 dB | +6.75 dB |
| **02. Square Spiral (32×32)** | 0.8571 | 0.8823 | 0.9139 | 0.9207 | +13.05 dB | +11.93 dB | +8.28 dB | +6.61 dB |
| **06. Vogel Spiral (64×64)** | 0.8542 | 0.8778 | 0.9147 | 0.9237 | +13.10 dB | +11.90 dB | +8.40 dB | +6.85 dB |

## Tabel 12 — B. EMG — `CC_Denoised` dan `Delta_SNR_dB`

Sumber: `docs/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`, `experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`

| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **03. Morton Z-Order (32×32)** | **0.6791** | **0.7445** | **0.8636** | **0.8965** | **+9.70 dB** | **+8.62 dB** | **+6.10 dB** | **+5.20 dB** |
| **05. Fermat Spiral (64×64)** | 0.6591 | 0.7298 | 0.8564 | 0.8896 | +9.48 dB | +8.37 dB | +5.83 dB | +4.88 dB |
| **04. Raster Scan (32×32)** | 0.6547 | 0.7269 | 0.8562 | 0.8901 | +9.40 dB | +8.32 dB | +5.82 dB | +4.89 dB |
| **01. Hilbert (32×32)** | 0.6549 | 0.7244 | 0.8515 | 0.8863 | +9.46 dB | +8.33 dB | +5.72 dB | +4.78 dB |
| **02. Square Spiral (32×32)** | 0.6324 | 0.7105 | 0.8489 | 0.8843 | +9.14 dB | +8.05 dB | +5.60 dB | +4.67 dB |
| **06. Vogel Spiral (64×64)** | 0.6203 | 0.6970 | 0.8319 | 0.8665 | +9.06 dB | +7.90 dB | +5.16 dB | +4.06 dB |

## Tabel 13 — 3. Perbandingan Langsung: `HilbertCAE` vs `PatchAttentionDenoiser` (6 Pemetaan)

Sumber: `docs/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`, `experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md`

| Pemetaan | EOG `HilbertCAE` (CC / ΔSNR) | EOG `PatchAttn` (CC / ΔSNR) | Perubahan EOG | EMG `HilbertCAE` (CC / ΔSNR) | EMG `PatchAttn` (CC / ΔSNR) | Perubahan EMG |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **01. Hilbert (32×32)** | 0.8999 / +10.09 | **0.9017 / +10.26** | **+0.0018 / +0.17 dB** | 0.7809 / +6.90 | **0.7854 / +7.04** | **+0.0045 / +0.14 dB** |
| **02. Square Spiral (32×32)** | 0.8842 / +9.41 | **0.8966 / +10.06** | **+0.0124 / +0.65 dB** | 0.7763 / +6.87 | **0.7767 / +6.84** | +0.0004 / -0.03 dB |
| **03. Morton Z-Order (32×32)** | **0.9071** / +10.50 | 0.9063 / **+10.52** | -0.0008 / +0.02 dB | 0.7986 / +7.25 | **0.8017 / +7.37** (#1!) | **+0.0031 / +0.12 dB** |
| **04. Raster Scan (32×32)** | **0.9110 / +10.81** | 0.9093 / +10.76 | -0.0017 / -0.05 dB | **0.8038 / +7.37** | 0.7888 / +7.08 (#3) | **-0.0150 / -0.29 dB** |
| **05. Fermat Spiral (64×64)** | 0.8656 / +8.76 | **0.9054 / +10.50** | **+0.0398 / +1.74 dB** | 0.7887 / +7.06 | **0.7904 / +7.11** (#2!) | **+0.0017 / +0.05 dB** |
| **06. Vogel Spiral (64×64)** | **0.9036 / +10.43** | 0.8951 / +10.12 | -0.0085 / -0.31 dB | 0.6395 / +4.98 | **0.7614 / +6.53** | **+0.1219 / +1.55 dB** |

## Tabel 14 — A. Kontaminasi EOG (`3.400` sampel uji — Artefak Kedipan Mata Frekuensi Rendah)

Sumber: `docs/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`, `experiments/kaggle_dosen_pipeline_cae/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`

| Peringkat    | Pemetaan Citra 2D                        | Grid PNG  | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) | Latensi PNG / SNR (dtk) |
| :----------: | :--------------------------------------- | :-------: | :------------: | :----------------------: | :-------------------------: | :-------------------------: | :------------------: | :-----------------------: | :---------------------------: | :---------------------: |
| **1**        | **04. Raster Scan**                      | `32×32×4` | 8              | **0.4146**               | **0.4002**                  | **0.2756**                  | **0.9110**           | **8.31 dB**               | **+10.81 dB**                 | **0.2715**              |
| **2**        | **03. Morton Z-Order**                   | `32×32×4` | 8              | 0.4237                   | 0.4115                      | 0.2804                      | 0.9071               | 8.00 dB                   | +10.50 dB                     | 0.2761                  |
| **3**        | **06. Vogel Spiral**                     | `64×64×4` | 57             | 0.4286                   | 0.4155                      | 0.2890                      | 0.9036               | 7.93 dB                   | +10.43 dB                     | 0.6251                  |
| **4**        | **01. Hilbert**                          | `32×32×4` | 11             | 0.4395                   | 0.4291                      | 0.2960                      | 0.8999               | 7.59 dB                   | +10.09 dB                     | 0.3440                  |
| **5**        | **02. Square Spiral**                    | `32×32×4` | 11             | 0.4718                   | 0.4624                      | 0.3333                      | 0.8842               | 6.91 dB                   | +9.41 dB                      | 0.3134                  |
| **6**        | **05. Fermat Spiral**                    | `64×64×4` | 17             | 0.5032                   | 0.4953                      | 0.3526                      | 0.8656               | 6.26 dB                   | +8.76 dB                      | 0.6317                  |
| *Pembanding* | *Baseline Dosen (*`HilbertUNet`*, 786K)* | `32×32×4` | —              | *0.4429*                 | *0.4295*                    | *0.2823*                    | *0.8986*             | *7.60 dB*                 | *+10.10 dB*                   | —                       |

## Tabel 15 — B. Kontaminasi EMG (`4.520` sampel uji — Artefak Otot Frekuensi Tinggi)

Sumber: `docs/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`, `experiments/kaggle_dosen_pipeline_cae/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`

| Peringkat    | Pemetaan Citra 2D                        | Grid PNG  | Best Val Epoch | Mean RMSE ($\downarrow$) | Mean RRMSE_t ($\downarrow$) | Mean RRMSE_s ($\downarrow$) | Mean CC ($\uparrow$) | Mean SNR_Out ($\uparrow$) | Mean $\Delta$SNR ($\uparrow$) | Latensi PNG / SNR (dtk) |
| :----------: | :--------------------------------------- | :-------: | :------------: | :----------------------: | :-------------------------: | :-------------------------: | :------------------: | :-----------------------: | :---------------------------: | :---------------------: |
| **1**        | **04. Raster Scan**                      | `32×32×4` | 15             | **0.5932**               | **0.5863**                  | **0.3871**                  | **0.8038**           | **4.87 dB**               | **+7.37 dB**                  | **0.3589**              |
| **2**        | **03. Morton Z-Order**                   | `32×32×4` | 17             | 0.5981                   | 0.5925                      | 0.3951                      | 0.7986               | 4.75 dB                   | +7.25 dB                      | 0.3686                  |
| **3**        | **05. Fermat Spiral**                    | `64×64×4` | 22             | 0.6124                   | 0.6065                      | 0.3999                      | 0.7887               | 4.56 dB                   | +7.06 dB                      | 0.9026                  |
| **4**        | **01. Hilbert**                          | `32×32×4` | 31             | 0.6213                   | 0.6160                      | 0.4098                      | 0.7809               | 4.40 dB                   | +6.90 dB                      | 0.4668                  |
| **5**        | **02. Square Spiral**                    | `32×32×4` | 37             | 0.6238                   | 0.6191                      | 0.4079                      | 0.7763               | 4.37 dB                   | +6.87 dB                      | 0.4227                  |
| **6 ⚠️**     | **06. Vogel Spiral**                     | `64×64×4` | 14             | 0.7615                   | 0.7593                      | 0.6014                      | **0.6395**           | **2.48 dB**               | **+4.98 dB**                  | 0.8180                  |
| *Pembanding* | *Baseline Dosen (*`HilbertUNet`*, 786K)* | `32×32×4` | —              | *0.6364*                 | *0.6266*                    | *0.4203*                    | *0.7728*             | *4.20 dB*                 | *+6.70 dB*                    | —                       |

## Tabel 16 — A. EOG — `CC_Denoised` dan `Delta_SNR_dB`

Sumber: `docs/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`, `experiments/kaggle_dosen_pipeline_cae/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`

| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | **0.8812** | **0.8995** | **0.9248** | **0.9297** | **+13.90 dB** | **+12.71 dB** | **+9.01 dB** | **+7.27 dB** |
| **03. Morton Z-Order (32×32)** | 0.8787 | 0.8972 | 0.9193 | 0.9224 | +13.74 dB | +12.50 dB | +8.57 dB | +6.73 dB |
| **06. Vogel Spiral (64×64)** | 0.8694 | 0.8910 | 0.9189 | 0.9235 | +13.53 dB | +12.35 dB | +8.60 dB | +6.84 dB |
| **01. Hilbert (32×32)** | 0.8653 | 0.8865 | 0.9156 | 0.9221 | +13.20 dB | +11.99 dB | +8.25 dB | +6.59 dB |
| **02. Square Spiral (32×32)** | 0.8476 | 0.8709 | 0.8999 | 0.9063 | +12.57 dB | +11.38 dB | +7.51 dB | +5.75 dB |
| **05. Fermat Spiral (64×64)** | 0.8279 | 0.8502 | 0.8827 | 0.8931 | +12.15 dB | +10.78 dB | +6.79 dB | +5.14 dB |

## Tabel 17 — B. EMG — `CC_Denoised` dan `Delta_SNR_dB`

Sumber: `docs/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`, `experiments/kaggle_dosen_pipeline_cae/ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md`

| Pemetaan | `CC @ -7 dB` | `CC @ -5 dB` | `CC @ 0 dB` | `CC @ +2 dB` | `ΔSNR @ -7 dB` | `ΔSNR @ -5 dB` | `ΔSNR @ 0 dB` | `ΔSNR @ +2 dB` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. Raster Scan (32×32)** | **0.6806** | **0.7462** | **0.8662** | **0.8986** | **+9.61 dB** | **+8.58 dB** | **+6.15 dB** | **+5.26 dB** |
| **03. Morton Z-Order (32×32)** | 0.6728 | 0.7409 | 0.8616 | 0.8929 | +9.60 dB | +8.51 dB | +5.97 dB | +4.99 dB |
| **05. Fermat Spiral (64×64)** | 0.6501 | 0.7246 | 0.8584 | 0.8925 | +9.27 dB | +8.23 dB | +5.87 dB | +4.97 dB |
| **01. Hilbert (32×32)** | 0.6423 | 0.7178 | 0.8499 | 0.8845 | +9.20 dB | +8.15 dB | +5.64 dB | +4.68 dB |
| **02. Square Spiral (32×32)** | 0.6242 | 0.7083 | 0.8511 | 0.8874 | +9.03 dB | +8.04 dB | +5.68 dB | +4.79 dB |
| **06. Vogel Spiral (64×64)** | **0.4710** | **0.5488** | **0.7326** | **0.7944** | **+7.99 dB** | **+6.55 dB** | **+3.36 dB** | **+2.30 dB** |

## Tabel 18 — 2.2.3 Protokol Partisi Bebas Kebocoran Data (*Zero Data Leakage*)

Sumber: `docs/DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md`

| Jenis Kontaminasi | Jumlah Pasangan Dasar Unik | Variasi Level $\text{SNR}_{\text{in}}$ | Total Sampel Sinyal | Himpunan Latih (80% Epoch) | Himpunan Validasi (10% Epoch) | Himpunan Uji (10% Epoch) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Artefak EOG** | $3.400$ pasang | $10$ level ($-7\text{ s.d. }+2\text{ dB}$) | $34.000$ | $27.200$ (Epoch $0\text{--}2.719$) | $3.400$ (Epoch $2.720\text{--}3.059$) | $3.400$ (Epoch $3.060\text{--}3.399$) |
| **Artefak EMG** | $4.514$ pasang | $10$ level ($-7\text{ s.d. }+2\text{ dB}$) | $45.140$ | $36.110$ (Epoch $0\text{--}3.610$) | $4.510$ (Epoch $3.611\text{--}4.061$) | $4.520$ (Epoch $4.062\text{--}4.513$) |

## Tabel 19 — 2.3.3 Hasil Seleksi Empiris dan Penetapan Representasi Pemenang

Sumber: `docs/DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md`, `docs/DRAFT_PAPER_SCOPUS_ID.md`

| No    | Kandidat Metode Transformasi   | Rumpun Metode     | Dimensi Citra      | Sifat Rekonstruksi (Bit-Exact) | Galat Rekonstruksi (RMSE) | Langkah Maksimum | Korelasi Spasial 2D | Ukuran Berkas per Sinyal |
| :---: | :----------------------------- | :---------------- | :----------------: | :----------------------------: | :-----------------------: | :--------------: | :-----------------: | :----------------------: |
| **1** | **Hilbert RGBA PNG (Dipilih)** | **Space-Filling** | `32x32x4`          | **100% (Lossless)**            | **0,000000**              | **1 piksel**     | **0,8228**          | **2,10 KB**              |
| 2     | Square Spiral RGBA PNG         | Spiral Folding    | `32x32x4`          | 100% (Lossless)                | 0,000000                  | 1 piksel         | 0,5409              | 2,12 KB                  |
| 3     | Morton / Z-Order RGBA PNG      | Space-Filling     | `32x32x4`          | 100% (Lossless)                | 0,000000                  | 16 piksel        | 0,8172              | 2,01 KB                  |
| 4     | Raster RGBA PNG                | Spatial Folding   | `32x32x4`          | 100% (Lossless)                | 0,000000                  | 32 piksel        | 0,7205              | 1,99 KB                  |
| 5     | Raster Grayscale 8-bit PNG [7] | Spatial Folding   | `32x32`            | 0% (Lossy)                     | 0,010920                  | 32 piksel        | 0,7205              | 0,48 KB                  |
| 6     | SWT 2D Coeffs (Haar 4L) [13]   | Time-Frequency    | `5x512` (`.npy`)   | 0% (Lossy)*                    | 0,000000*                 | —                | 0,6782              | 10,37 KB                 |
| 7     | STFT Complex (R+I+L)           | Time-Frequency    | `3x33x33` (`.npy`) | 0% (Lossy)*                    | 0,000000*                 | —                | 0,8550              | 13,20 KB                 |
| 8     | STFT Mag + Griffin-Lim         | Time-Frequency    | `33x33` (`.npy`)   | 0% (Lossy)                     | 2,662886                  | —                | 0,8550              | 4,48 KB                  |
| 9     | CWT Scalogram (Morlet)         | Time-Frequency    | `32x512` (`.npy`)  | 0% (Lossy)                     | 1,512942                  | —                | 0,9625              | 65,66 KB                 |
| 10    | GASF ([0,1] Best-Case)         | Dynamic Field     | `512x512` (`.npy`) | 0% (Lossy)                     | 0,000002                  | —                | 0,9911              | 1.048,70 KB              |
| 11    | MTF (Markov Field)             | Dynamic Field     | `512x512` (`.npy`) | 0% (Non-Invertible)            | Tidak Dapat Dibalik       | —                | 0,8260              | 1.048,70 KB              |
| 12    | Recurrence Plot (RP)           | Dynamic Field     | `512x512` (PNG)    | 0% (Non-Invertible)            | Tidak Dapat Dibalik       | —                | 0,6431              | 18,48 KB                 |

## Tabel 20 — 2.5.2 Rancangan Arsitektur `HilbertUNet` 2D dan Penanganan *False Neighbors*

Sumber: `docs/DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md`

| Tahap / Modul    | Operasi Lapisan Utama                                                 | Dimensi Tensor Masukan | Dimensi Tensor Keluaran                                                       | Fungsi Fisis & Arsitektural                                   |
| :--------------- | :-------------------------------------------------------------------- | :--------------------: | :---------------------------------------------------------------------------: | :------------------------------------------------------------ |
| **Input & Stem** | `Conv2d(2, 24, k=3, s=1, p=1)`                                        | $(B, 2, 32, 32)$       | $(B, 24, 32, 32)$                                                             | Ekstraksi fitur awal amplitudo & masker aktif                 |
| **Encoder 1**    | `ResBlock2D(24)` + `DownConv(24→48, k=2, s=2)`                        | $(B, 24, 32, 32)$      | Skip $h_1: (B, 24, 32, 32)$ Down: $(B, 48, 16, 16)$                           | Pemfilteran morfologi skala halus ($32 \times 32$)            |
| **Encoder 2**    | `ResBlock2D(48)` + `DownConv(48→96, k=2, s=2)`                        | $(B, 48, 16, 16)$      | Skip $h_2: (B, 48, 16, 16)$ Down: $(B, 96, 8, 8)$                             | Abstraksi pola artefak skala menengah ($16 \times 16$)        |
| **Encoder 3**    | `ResBlock2D(96)` + `DownConv(96→96, k=2, s=2)`                        | $(B, 96, 8, 8)$        | Skip $h_3: (B, 96, 8, 8)$ Down: $(B, 96, 4, 4)$                               | Abstraksi struktur makro gelombang ($8 \times 8$)             |
| **Bottleneck**   | `ResBlock2D(96)` + `MultiheadAttention(96, heads=4)`                  | $(B, 96, 4, 4)$        | $(B, 96, 4, 4)$                                                               | Korelasi global 16 kuadran & koreksi *false neighbors*        |
| **Decoder 3**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h3)` + `Conv1×1` + `ResBlock2D(96)` | $(B, 96, 4, 4)$        | $(B, 96, 8, 8)$                                                               | Restorasi spasi $8 \times 8$ dengan fusi jalur pintas $h_3$   |
| **Decoder 2**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h2)` + `Conv1×1` + `ResBlock2D(48)` | $(B, 96, 8, 8)$        | $(B, 48, 16, 16)$                                                             | Restorasi spasi $16 \times 16$ dengan fusi jalur pintas $h_2$ |
| **Decoder 1**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h1)` + `Conv1×1` + `ResBlock2D(24)` | $(B, 48, 16, 16)$      | $(B, 24, 32, 32)$                                                             | Pemulihan ketajaman puncak gelombang ($32 \times 32$)         |
| **Output Head**  | `Conv2d(24, 1, k=1, s=1)` + *Hilbert 1D Unfolding*                    | $(B, 24, 32, 32)$      | Grid: $(B, 1, 32, 32)$ Sinyal: $\hat{\mathbf{x}} \in \mathbb{R}^{B \times N}$ | Proyeksi amplitudo bersih & rekonstruksi deret 1D             |

## Tabel 21 — 2.2.3. Epoch-Index Partitioning Protocol for Zero Data Leakage

Sumber: `docs/DRAFT_PAPER_SCOPUS_EN.md`

| Artifact Type | Unique Base Pairs | $\text{SNR}_{\text{in}}$ Levels (10 Steps) | Total Mixed Epochs | Training Set (80% Epochs) | Validation Set (10% Epochs) | Testing Set (10% Epochs) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **EOG (Ocular)** | $3,400$ | $-7\text{ dB}$ to $+2\text{ dB}$ | $34,000$ | $27,200$ (Indices $0\text{--}2,719$) | $3,400$ (Indices $2,720\text{--}3,059$) | $3,400$ (Indices $3,060\text{--}3,399$) |
| **EMG (Muscular)** | $4,514$ | $-7\text{ dB}$ to $+2\text{ dB}$ | $45,140$ | $36,110$ (Indices $0\text{--}3,610$) | $4,510$ (Indices $3,611\text{--}4,061$) | $4,520$ (Indices $4,062\text{--}4,513$) |

## Tabel 22 — 2.3.3. Empirical Selection Results and Justification of the Winning Representation

Sumber: `docs/DRAFT_PAPER_SCOPUS_EN.md`

| No    | Transformation Method           | Paradigm / Family | Image Dimensions   | Reconstruction Property (Bit-Exact) | Reconstruction Error (RMSE) | Maximum Step | 2D Spatial Correlation | File Size per Signal |
| :---: | :------------------------------ | :---------------- | :----------------: | :---------------------------------: | :-------------------------: | :----------: | :--------------------: | :------------------: |
| **1** | **Hilbert RGBA PNG (Selected)** | **Space-Filling** | `32x32x4`          | **100% (Lossless)**                 | **0.000000**                | **1 pixel**  | **0.8228**             | **2.10 KB**          |
| 2     | Square Spiral RGBA PNG          | Spiral Folding    | `32x32x4`          | 100% (Lossless)                     | 0.000000                    | 1 pixel      | 0.5409                 | 2.12 KB              |
| 3     | Morton / Z-Order RGBA PNG       | Space-Filling     | `32x32x4`          | 100% (Lossless)                     | 0.000000                    | 16 pixels    | 0.8172                 | 2.01 KB              |
| 4     | Raster RGBA PNG                 | Spatial Folding   | `32x32x4`          | 100% (Lossless)                     | 0.000000                    | 32 pixels    | 0.7205                 | 1.99 KB              |
| 5     | Raster Grayscale 8-bit PNG [7]  | Spatial Folding   | `32x32`            | 0% (Lossy)                          | 0.010920                    | 32 pixels    | 0.7205                 | 0.48 KB              |
| 6     | SWT 2D Coeffs (Haar 4L) [13]    | Time-Frequency    | `5x512` (`.npy`)   | 0% (Lossy)*                         | 0.000000*                   | —            | 0.6782                 | 10.37 KB             |
| 7     | STFT Complex (R+I+L)            | Time-Frequency    | `3x33x33` (`.npy`) | 0% (Lossy)*                         | 0.000000*                   | —            | 0.8550                 | 13.20 KB             |
| 8     | STFT Mag + Griffin-Lim          | Time-Frequency    | `33x33` (`.npy`)   | 0% (Lossy)                          | 2.662886                    | —            | 0.8550                 | 4.48 KB              |
| 9     | CWT Scalogram (Morlet)          | Time-Frequency    | `32x512` (`.npy`)  | 0% (Lossy)                          | 1.512942                    | —            | 0.9625                 | 65.66 KB             |
| 10    | GASF ([0,1] Best-Case)          | Dynamic Field     | `512x512` (`.npy`) | 0% (Lossy)                          | 0.000002                    | —            | 0.9911                 | 1048.70 KB           |
| 11    | MTF (Markov Field)              | Dynamic Field     | `512x512` (`.npy`) | 0% (Non-Invertible)                 | Non-Invertible              | —            | 0.8260                 | 1048.70 KB           |
| 12    | Recurrence Plot (RP)            | Dynamic Field     | `512x512` (PNG)    | 0% (Non-Invertible)                 | Non-Invertible              | —            | 0.6431                 | 18.48 KB             |

## Tabel 23 — 2.3.3. Empirical Selection Results and Justification of the Winning Representation

Sumber: `docs/DRAFT_PAPER_SCOPUS_EN.md`

| No | Candidate Transformation Method | Mechanism Group | Image Dimensions | Reconstruction Property (Bit-Exact) | Reconstruction Error (RMSE) | Maximum Step | 2D Spatial Correlation | File Size per Signal |
|:---:|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| | **GROUP 1: NATIVE VARIABLE-LENGTH** | | | | | | | |
| 1 | Direct Polar Plot | Variable-Length | `64x64` | 0% (Lossy) | 0.133059 | 4 pixels | 0.4741 | 1.42 KB |
| 2 | Archimedean Spiral | Variable-Length | `64x64` | 0% (Lossy) | 0.481926 | 5 pixels | 0.1637 | 2.40 KB |
| 3 | Fermat Spiral | Variable-Length | `64x64` | 100% (Lossless) | 0.000000 | 3 pixels | 0.1625 | 2.78 KB |
| 4 | Vogel / Golden Spiral | Variable-Length | `64x64` | 100% (Lossless) | 0.000000 | 76 pixels | -0.0001 | 2.88 KB |
| 5 | Symmetric Dot (SDP) | Variable-Length | `64x64` | 0% (Non-Invertible) | Non-Invertible | — | 0.7678 | 2.18 KB |
| 6 | Hilbert Polar Map | Variable-Length | `64x64` | 0% (Lossy) | 0.063951 | 10 pixels | 0.2607 | 1.64 KB |
| 7 | Poincaré Polar Map | Variable-Length | `64x64` | 0% (Non-Invertible) | Non-Invertible | — | 0.7295 | 0.67 KB |
| 8 | Complex FFT Polar | Variable-Length | `64x64` | 0% (Lossy) | 1.363625 | 50 pixels | 0.3285 | 1.06 KB |
| 9 | Learnable Polar Map | Variable-Length | `64x64` | 0% (Lossy) | 0.545156 | 9 pixels | 0.0776 | 2.61 KB |
| | **GROUP 2: FIXED-GRID** | | | | | | | |
| 10 | Polar Sector / Grid | Fixed-Grid | `64x64` | 0% (Lossy) | 0.349102 | 8 pixels | 0.8105 | 4.96 KB |
| 11 | Concentric Ring | Fixed-Grid | `64x64` | 0% (Lossy) | 0.295122 | 7 pixels | 0.1754 | 2.43 KB |
| 12 | Adaptive Polar-GAF | Fixed-Grid | `64x64` | 0% (Lossy) | 2.691449 | — | 0.2601 | 2.07 KB |
| 13 | Polar Recurrence Plot | Fixed-Grid | `64x64` | 0% (Non-Invertible) | Non-Invertible | — | 0.2000 | 0.25 KB |
| 14 | Polar Scalogram | Fixed-Grid | `64x64` | 0% (Lossy) | 1.631531 | — | 0.4221 | 8.00 KB |

## Tabel 24 — 2.5.2. 2D Hilbert Residual U-Net (`HilbertUNet`) and False-Neighbor Mitigation

Sumber: `docs/DRAFT_PAPER_SCOPUS_EN.md`

| Module / Stage   | Layer Configuration & Operators                                       | Input Tensor Shape | Output Tensor Shape                                                       | Physical & Architectural Role                                  |
| :--------------- | :-------------------------------------------------------------------- | :----------------: | :-----------------------------------------------------------------------: | :------------------------------------------------------------- |
| **Input & Stem** | `Conv2d(2, 24, k=3, s=1, p=1)`                                        | $(B, 2, 32, 32)$   | $(B, 24, 32, 32)$                                                         | Joint feature projection of amplitude & active mask            |
| **Encoder 1**    | `ResBlock2D(24)` + `Conv2d(24, 48, k=2, s=2)`                         | $(B, 24, 32, 32)$  | Skip $h_1: (B, 24, 32, 32)$ Down: $(B, 48, 16, 16)$                       | Fine-scale local waveform morphology extraction                |
| **Encoder 2**    | `ResBlock2D(48)` + `Conv2d(48, 96, k=2, s=2)`                         | $(B, 48, 16, 16)$  | Skip $h_2: (B, 48, 16, 16)$ Down: $(B, 96, 8, 8)$                         | Intermediate-scale artifact pattern isolation                  |
| **Encoder 3**    | `ResBlock2D(96)` + `Conv2d(96, 96, k=2, s=2)`                         | $(B, 96, 8, 8)$    | Skip $h_3: (B, 96, 8, 8)$ Down: $(B, 96, 4, 4)$                           | Macro-scale sub-quadrant feature abstraction                   |
| **Bottleneck**   | `ResBlock2D(96)` + `MultiheadAttention(96, H=4)`                      | $(B, 96, 4, 4)$    | $(B, 96, 4, 4)$                                                           | Global 16-quadrant context & false-neighbor mitigation         |
| **Decoder 3**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h3)` + `Conv1×1` + `ResBlock2D(96)` | $(B, 96, 4, 4)$    | $(B, 96, 8, 8)$                                                           | Coarse $8 \times 8$ spatial restoration with skip fusion $h_3$ |
| **Decoder 2**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h2)` + `Conv1×1` + `ResBlock2D(48)` | $(B, 96, 8, 8)$    | $(B, 48, 16, 16)$                                                         | Mid-level $16 \times 16$ restoration with skip fusion $h_2$    |
| **Decoder 1**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h1)` + `Conv1×1` + `ResBlock2D(24)` | $(B, 48, 16, 16)$  | $(B, 24, 32, 32)$                                                         | Full-resolution peak sharpness recovery ($32 \times 32$)       |
| **Output Head**  | `Conv2d(24, 1, k=1, s=1)` + *Hilbert Path Unfolding*                  | $(B, 24, 32, 32)$  | Grid: $(B, 1, 32, 32)$ 1D: $\hat{\mathbf{x}} \in \mathbb{R}^{B \times N}$ | Clean amplitude projection & 1D sequence unfolding             |

## Tabel 25 — 2.2.3. Epoch-Index Partitioning Protocol for Zero Data Leakage

Sumber: `docs/DRAFT_PAPER_SCOPUS_ID.md`

| Jenis Artefak | Pasangan Dasar Unik | Rentang $\text{SNR}_{\text{in}}$ (10 Level) | Total Sampel Sinyal | Himpunan Latih (80% Epoch) | Himpunan Validasi (10% Epoch) | Himpunan Uji (10% Epoch) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **EOG (Okular)** | $3.400$ | $-7\text{ dB}$ s.d. $+2\text{ dB}$ | $34.000$ | $27.200$ (Indeks $0\text{--}2.719$) | $3.400$ (Indeks $2.720\text{--}3.059$) | $3.400$ (Indeks $3.060\text{--}3.399$) |
| **EMG (Muskular)** | $4.514$ | $-7\text{ dB}$ s.d. $+2\text{ dB}$ | $45.140$ | $36.110$ (Indeks $0\text{--}3.610$) | $4.510$ (Indeks $3.611\text{--}4.061$) | $4.520$ (Indeks $4.062\text{--}4.513$) |

## Tabel 26 — 2.5.2. 2D Hilbert Residual U-Net (`HilbertUNet`) and False-Neighbor Mitigation

Sumber: `docs/DRAFT_PAPER_SCOPUS_ID.md`

| Modul / Tahap    | Konfigurasi Lapisan & Operator                                        | Tensor Masukan    | Tensor Keluaran                                                           | Peran Fisis pada Restorasi Sinyal                            |
| :--------------- | :-------------------------------------------------------------------- | :---------------: | :-----------------------------------------------------------------------: | :----------------------------------------------------------- |
| **Input & Stem** | `Conv2d(2, 24, k=3, s=1, p=1)`                                        | $(B, 2, 32, 32)$  | $(B, 24, 32, 32)$                                                         | Proyeksi awal bidang amplitudo & masker aktif                |
| **Encoder 1**    | `ResBlock2D(24)` + `Conv2d(24, 48, k=2, s=2)`                         | $(B, 24, 32, 32)$ | Skip $h_1: (B, 24, 32, 32)$ Down: $(B, 48, 16, 16)$                       | Ekstraksi morfologi lokal skala halus ($32 \times 32$)       |
| **Encoder 2**    | `ResBlock2D(48)` + `Conv2d(48, 96, k=2, s=2)`                         | $(B, 48, 16, 16)$ | Skip $h_2: (B, 48, 16, 16)$ Down: $(B, 96, 8, 8)$                         | Isolasi pola artefak skala menengah ($16 \times 16$)         |
| **Encoder 3**    | `ResBlock2D(96)` + `Conv2d(96, 96, k=2, s=2)`                         | $(B, 96, 8, 8)$   | Skip $h_3: (B, 96, 8, 8)$ Down: $(B, 96, 4, 4)$                           | Abstraksi fitur makro lintas sub-kuadran ($8 \times 8$)      |
| **Bottleneck**   | `ResBlock2D(96)` + `MultiheadAttention(96, H=4)`                      | $(B, 96, 4, 4)$   | $(B, 96, 4, 4)$                                                           | Konteks global 16 kuadran & mitigasi *false neighbors*       |
| **Decoder 3**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h3)` + `Conv1×1` + `ResBlock2D(96)` | $(B, 96, 4, 4)$   | $(B, 96, 8, 8)$                                                           | Rekonstruksi fitur $8 \times 8$ dengan fusi *skip* $h_3$     |
| **Decoder 2**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h2)` + `Conv1×1` + `ResBlock2D(48)` | $(B, 96, 8, 8)$   | $(B, 48, 16, 16)$                                                         | Rekonstruksi fitur $16 \times 16$ dengan fusi *skip* $h_2$   |
| **Decoder 1**    | `ConvTranspose2d(k=2,s=2)` + `Cat(h1)` + `Conv1×1` + `ResBlock2D(24)` | $(B, 48, 16, 16)$ | $(B, 24, 32, 32)$                                                         | Pemulihan resolusi penuh & ketajaman puncak ($32 \times 32$) |
| **Output Head**  | `Conv2d(24, 1, k=1, s=1)` + *Hilbert Path Unfolding*                  | $(B, 24, 32, 32)$ | Grid: $(B, 1, 32, 32)$ 1D: $\hat{\mathbf{x}} \in \mathbb{R}^{B \times N}$ | Estimasi amplitudo bersih & pengembalian ke 1D               |

## Tabel 27 — 4.2 Perbandingan terhadap Pendekatan Konvensional

Sumber: `docs/DRAFT_TESIS_TRANSFORMASI_HILBERT_EEG.md`

| Parameter Uji | Proposed Hilbert Bit-Packing | Complex STFT ($N_{\text{fft}}=64$) | CWT (Morlet Wavelet) | Citra Terkuantisasi 8-Bit |
| :--- | :---: | :---: | :---: | :---: |
| **Max Absolute Error** | **0.000 (Exact Zero)** | $9.537 \times 10^{-7}$ | $4.483 \times 10^{0}$ | $1.868 \times 10^{-2}$ |
| **RMSE Rekonstruksi** | **0.000 (Exact Zero)** | $1.456 \times 10^{-7}$ | $1.513 \times 10^{0}$ | $1.092 \times 10^{-2}$ |
| **Korelasi Pearson ($r$)** | **1.0000000000** | $0.9999999812$ | $0.9942103401$ | $0.9981204512$ |
| **Inversi Bit-Exact** | **Ya (100% Identik)** | Tidak | Tidak | Tidak |
| **Preservasi Fase Sinyal** | **Lengkap (Bit-Level)** | Perlu Real + Imag | Terdistorsi | Tidak Ada Fase |
| **Ekspansi Dimensi** | **Konstan ($32 \times 32$)** | $33 \times 33 \times 3$ | $64 \times 512$ | $32 \times 32 \times 1$ |
| **Penanganan Panjang Dinamis** | **Intrinsik (Piksel Terminal)** | Tergantung Hop | Skala Tetap | Butuh Metadata Luar |

## Tabel 28 — 4.3 Analisis Komputasi, Latensi Disk I/O, dan Throughput Sistem

Sumber: `docs/DRAFT_TESIS_TRANSFORMASI_HILBERT_EEG.md`

| Komponen Eksekusi | Waktu Rata-rata per Sampel (ms) | Throughput (sampel/detik) |
| :--- | :---: | :---: |
| **Encode Sinyal 1D $\to$ PNG Buffer Memori** | $0.18\text{ ms}$ | $5.550\text{ samples/s}$ |
| **Decode PNG Buffer Memori $\to$ Sinyal 1D** | $0.14\text{ ms}$ | $7.140\text{ samples/s}$ |
| **Inferensi Model AI Murni (GPU PyTorch)** | $4.92\text{ ms}$ | $203.2\text{ samples/s}$ |
| **Penulisan Berkas PNG ke Disk Fisik** | $1.00\text{ ms}$ | - |
| **Pembacaan Berkas PNG dari Disk Fisik** | $6.38\text{ ms}$ | - |
| **Total Pipeline End-to-End (Disk I/O Fisik, $bs=1$)** | $20.05\text{ ms}$ | $49.9\text{ samples/s}$ |

## Tabel 29 — 1.2 Struktur Piksel Grid Hilbert ($32 \times 32$)

Sumber: `docs/HILBERT_TRANSFORMATION_PAPER_DRAFT.md`

| Koordinat 2D | Indeks Hilbert ($d$) | Muatan Piksel RGBA | Keterangan & Peran |
| :--- | :---: | :--- | :--- |
| $(0, 0)$ | $d = 0$ | Byte 0..3 dari $x_0$ (`float32`) | Titik awal sinyal ($t = 0$) |
| $(0, 1)$ | $d = 1$ | Byte 0..3 dari $x_1$ (`float32`) | Sampel kedua ($t = 1$) |
| $\dots$ | $\dots$ | $\dots$ | $\dots$ |
| $(r_d, c_d)$ | $d = t$ | Byte 0..3 dari $x_t$ (`float32`) | Sampel aktif ($0 \le t < N$), Mask Channel = $1.0$ |
| $\dots$ | $\dots$ | `[0, 0, 0, 0]` | Zero-padding ($N \le d < 1023$), Mask Channel = $0.0$ |
| $(0, 31)$ | $d = 1023$ | Byte 0..3 dari $N$ (`uint32`) | **Terminal Metadata Pixel** (Menyimpan panjang $N$) |

## Tabel 30 — A. Numerical Reconstruction Fidelity (Zero-Loss Verification)

Sumber: `docs/HILBERT_TRANSFORMATION_PAPER_DRAFT.md`

| Metric                                        | Proposed Hilbert-RGBA PNG | Complex STFT ($N_{\text{fft}}=64$) | CWT (Morlet)          | 8-bit Normalized PNG   |
| :-------------------------------------------- | :-----------------------: | :--------------------------------: | :-------------------: | :--------------------: |
| **Max Absolute Error ($\max |x - \hat{x}|$)** | **$0.000 \times 10^0$**   | $9.537 \times 10^{-7}$             | $4.483 \times 10^{0}$ | $1.868 \times 10^{-2}$ |
| **Root Mean Squared Error (RMSE)**            | **$0.000$**               | $1.456 \times 10^{-7}$             | $1.513 \times 10^{0}$ | $1.092 \times 10^{-2}$ |
| **Pearson Correlation ($r$)**                 | **$1.0000000000$**        | $0.9999999812$                     | $0.9942103401$        | $0.9981204512$         |
| **Bit-Exact Identity (**`x == x̂`**)**        | **TRUE (100%)**           | FALSE                              | FALSE                 | FALSE                  |
| **Dynamic Length Retrievability**             | **Intrinsic (Exact)**     | Window Dependent                   | Fixed                 | Header Required        |

## Tabel 31 — 📐 4. KARAKTERISTIK GEOMETRIS & KONSISTENSI DATASET

Sumber: `docs/KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md`

| No    | Nama Pemetaan Citra        | Rumpun Trajektori          | Dimensi Kanvas | Sifat Rekonstruksi 1D | Galat Konstruksi (RMSE) | Langkah Maksimum (Max Jump) | Korelasi Spasial 2D ($r_{2D}$) | Ukuran Berkas PNG |
| :---: | :------------------------- | :------------------------- | :------------: | :-------------------: | :---------------------: | :-------------------------: | :----------------------------: | :---------------: |
| **1** | **Hilbert RGBA PNG**       | **Space-Filling Curve**    | `32×32×4`      | **100% Bit-Exact**    | **0,000000**            | **1 piksel**                | **0,8228**                     | **2,10 KB**       |
| 2     | Square Spiral RGBA PNG     | Spiral Spatial Folding     | `32×32×4`      | 100% Bit-Exact        | 0,000000                | 1 piksel                    | 0,5409                         | 2,12 KB           |
| 3     | Morton / Z-Order RGBA PNG  | Space-Filling Curve        | `32×32×4`      | 100% Bit-Exact        | 0,000000                | 16 piksel                   | 0,8172                         | 2,01 KB           |
| 4     | Raster RGBA PNG            | Spatial Folding (Row-Scan) | `32×32×4`      | 100% Bit-Exact        | 0,000000                | 32 piksel                   | 0,7205                         | 1,99 KB           |
| 5     | Fermat Spiral RGBA PNG     | Circular Area-Preserving   | `64×64×4`      | 100% Bit-Exact        | 0,000000                | 3 piksel                    | 0,1625                         | 2,78 KB           |
| 6     | Vogel / Golden Spiral RGBA | Circular Phyllotaxis       | `64×64×4`      | 100% Bit-Exact        | 0,000000                | 76 piksel                   | -0,0001                        | 2,88 KB           |

## Tabel 32 — A. Tabel Hasil Evaluasi: Kontaminasi EOG (100 Epoch)

Sumber: `docs/KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md`

| Peringkat | Pemetaan Citra 2D | Dimensi | Mean RMSE (Denoised) | Mean RRMSE_t | Mean RRMSE_s | Mean CC (Denoised) | Mean SNR Out (dB) | Peningkatan SNR ($\Delta\text{SNR}$) |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 🥇 1 | **Raster RGBA PNG** | `32×32` | **0,4363** | **0,4225** | **0,2942** | **0,8997** | **7,78 dB** | **+10,28 dB** |
| 🥈 2 | **Morton / Z-Order RGBA** | `32×32` | 0,4650 | 0,4563 | 0,3226 | 0,8854 | 7,00 dB | **+9,50 dB** |
| 🥉 3 | **Hilbert RGBA PNG** | `32×32` | 0,4811 | 0,4743 | 0,3428 | 0,8766 | 6,62 dB | **+9,12 dB** |
| 4 | Square Spiral RGBA | `32×32` | 0,5022 | 0,4908 | 0,3378 | 0,8647 | 6,40 dB | **+8,90 dB** |
| 5 | Vogel / Golden Spiral | `64×64` | 0,5136 | 0,5034 | 0,3503 | 0,8578 | 6,15 dB | **+8,65 dB** |
| 6 | Fermat Spiral RGBA | `64×64` | 0,5802 | 0,5718 | 0,4115 | 0,8137 | 5,00 dB | **+7,50 dB** |
| — | *Baseline Tanpa Denoising (Noisy)* | — | *1,4076* | *1,0000* | *1,0000* | *0,5916* | *-2,50 dB* | *+0,00 dB* |

## Tabel 33 — B. Tabel Hasil Evaluasi: Kontaminasi EMG (100 Epoch)

Sumber: `docs/KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md`

| Peringkat | Pemetaan Citra 2D | Dimensi | Mean RMSE (Denoised) | Mean RRMSE_t | Mean RRMSE_s | Mean CC (Denoised) | Mean SNR Out (dB) | Peningkatan SNR ($\Delta\text{SNR}$) |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 🥇 1 | **Raster RGBA PNG** | `32×32` | **0,5925** | **0,5841** | **0,3903** | **0,7966** | **4,93 dB** | **+7,43 dB** |
| 🥈 2 | **Fermat Spiral RGBA** | `64×64` | 0,6101 | 0,6022 | 0,4131 | 0,7813 | 4,66 dB | **+7,16 dB** |
| 🥉 3 | **Morton / Z-Order RGBA** | `32×32` | 0,6266 | 0,6217 | 0,4180 | 0,7697 | 4,32 dB | **+6,82 dB** |
| 4 | Square Spiral RGBA | `32×32` | 0,6297 | 0,6242 | 0,4216 | 0,7650 | 4,31 dB | **+6,81 dB** |
| 5 | **Hilbert RGBA PNG** | `32×32` | 0,6398 | 0,6354 | 0,4424 | 0,7597 | 4,11 dB | **+6,61 dB** |
| ⚠️ 6 | **Vogel / Golden Spiral** | `64×64` | 0,7587 | 0,7564 | 0,6160 | **0,6362** | **2,52 dB** | **+5,02 dB** |
| — | *Baseline Tanpa Denoising (Noisy)* | — | *1,4076* | *1,0000* | *1,0000* | *0,5957* | *-2,50 dB* | *+0,00 dB* |

## Tabel 34 — 7. RUMPUN 5: METODE HILBERT RGBA PNG LOSSLESS BIT-PACKING (METODE ANDA)

Sumber: `docs/METODE_TRANSFORMASI_SINYAL_KE_CITRA.md`

|               PIPELINE HILBERT RGBA PNG & DUAL-CHANNEL RES-UNET               |
|                                                                               |
| Sinyal 1D (float32) ──► IEEE 754 Bit-Packing ──► Hilbert RGBA PNG (32x32x4)    |
|                                                          │                    |
|                                                    Decode ke Grid             |
|                                                          ▼                    |
| Estimasi 1D Bersih  ◄── Inversi Hilbert ◄── Model 2D Res-UNet (32x32x2)       |
|    (Bit-Exact)                                 [Ch 0: Signal, Ch 1: Mask]     |

## Tabel 35 — 8. TABEL PERBANDINGAN KOMPREHENSIF ANTAR SELURUH METODE

Sumber: `docs/METODE_TRANSFORMASI_SINYAL_KE_CITRA.md`

| Metode Transformasi | Dimensi Citra | Sifat Inversi | Preservasi Fase & Waktu | Beban Komputasi | Cocok untuk EEG Denoising? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **STFT (Spektrogram)** | $F \times T$ | *Lossy* (Fase hilang/perlu GLA) | Rendah (Heisenberg-Gabor limit) | Sedang | Kurang Ideal (Fase sinyal terdistorsi) |
| **CWT (Skalogram)** | $S \times T$ | *Lossy* (Batas tepi numerik) | Sedang | Tinggi | Kurang Ideal (Inversi berat) |
| **SWT / WPD 2D Grid** | $B \times T$ | Eksak Numerik | Tinggi (Time-aligned) | Sedang | Cukup Baik (Dipakai pada SWTT 2026) |
| **GASF / GADF** | $N \times N$ | Semi-*Lossy* (Ambiguitas sudut) | Sedang | Sangat Berat ($O(N^2)$) | Tidak (Dimensi meledak) |
| **Markov Field (MTF)** | $N \times N$ | Tidak Reversibel | Rendah (Probabilistik) | Sangat Berat ($O(N^2)$) | Tidak (Hanya untuk klasifikasi) |
| **Recurrence Plot (RP)** | $N \times N$ | Tidak Reversibel | Sangat Rendah | Sangat Berat ($O(N^2)$) | Tidak (Hanya untuk analisis dinamika) |
| **EEG Topomap** | $H \times W \times 3$ | Tidak Reversibel | Tidak Ada (Hanya spasial kepala) | Sedang | Tidak (Hanya untuk klasifikasi BCI) |
| **Raster Reshaping Naif** | $M \times M$ | *Bit-Exact* | Rusak pada batas baris (*edge jump*) | Ringan ($O(N)$) | Sub-optimal (Model bingung di ujung baris) |
| **Hilbert RGBA PNG (Metode Anda)** | **$32 \times 32 \times 4$** | **100% Bit-Exact ($E=0.0$)** | **Sangat Tinggi ($\|\Delta p\|_1 = 1$)** | **Paling Ringan ($O(N)$)** | **Sangat Ideal (Preservasi lokalitas + Nol Error)** |

## Tabel 36 — BAGIAN 4: PEMETAAN LITERATUR AKADEMIS TERKAIT

Sumber: `docs/REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md`

| No | Paper / Peneliti | Forum / Jurnal | Representasi Citra 2D | Arsitektur 2D yang Digunakan | Rekonstruksi ke 1D | Keterbatasan yang Diatasi oleh Metode Anda |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Mashhadi et al. (2020)** | arXiv:2009.08809 (UC Santa Cruz) | Grayscale Image ($80\times80$ / $512\times256$) via reshape langsung | **2D U-Net** (adaptasi dari segmentasi medis) | Matriks Flatten ke deret 1D | Reshape naif memicu robekan batas baris (*edge cut*); kuantisasi 8-bit *lossy*. |
| **2** | **Yan & Wu (2022)** | *Frontiers in Neuroscience*, 16:991136 | Bidimensional Time-Frequency (STFT Spectrogram) | **Non-Local Means (NLM)** Image Filter | **Inverse STFT (ISTFT)** | Kerusakan informasi fase (*phase loss*); ukuran matriks tidak bit-exact. |
| **3** | **Pei et al. (DTP-Net, 2024)** | *IEEE JBHI*, Vol. 28, No. 5 | 2D Time-Frequency Feature Map | **Densely Connected Temporal Pyramid (DTP)** | Learnable 2D Decoder ke sinyal 1D | Parameter model besar; proses inversi tidak bit-exact sempurna. |
| **4** | **Liu et al. (E2CAR, 2026)** | arXiv:2602.09035 (Manchester & Edinburgh) | Matriks Citra 2D ($1 \times 800$ atau kisi 2D) | **2D-CNN** terakselerasi hardware edge (TPU/DSP) | Proyeksi balik ke sinyal 1D | Menyusun deret waktu tanpa pelipatan fraktal; tidak memanfaatkan korelasi spasial multi-skala. |
| **5** | **SWTT Framework (2026)** | *MDPI Electronics* | Matriks Koefisien 2D Wavelet (SWT) | **TCN + Transformer Self-Attention** | **Inverse SWT (ISWT)** | Rentan galat numerik pada titik batas (*boundary effects*); ukuran file besar. |
| **6** | **Chuang et al. (IC-U-Net, 2022)** | *NeuroImage*, Vol. 263 | Citra Matriks Komponen Independen (ICA) | **U-Net Denoising Autoencoder (DDAE)** | Rekonstruksi deret waktu bersih | Membutuhkan dekomposisi ICA multi-kanal di awal yang lambat. |
| **7** | **Huang et al. (2023)** | *Journal of Network Intelligence*, 8(4) | Kisi Citra 2D EEG | **2D GCANet** (algoritma *image dehazing*) | Rekonstruksi ke 1D | Mengadopsi filter citra berkabut; tidak mempertahankan lokalitas fraktal. |

## Tabel 37 — Tabel Hasil Komparasi Kuantitatif 12 Metode Global

Sumber: `docs/REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md`

| No | Kandidat Metode Transformasi | Dimensi Citra | Sifat Rekonstruksi (Bit-Exact) | Galat Rekonstruksi (RMSE) | Langkah Maksimum | Korelasi Spasial 2D ($\uparrow$) | Norm TV 2D ($\downarrow$) | Ukuran Berkas | Round-Trip (ms) |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | **Hilbert RGBA PNG (Anda)** | `32×32×4` | **100% (Lossless)** | **0,000000** | **1 piksel** | **0,8228** | **0,3572** | **2,10 KB** | 0,375 ms |
| **2** | **Square Spiral RGBA PNG** | `32×32×4` | **100% (Lossless)** | **0,000000** | **1 piksel** | 0,5409 | 0,6020 | 2,12 KB | 0,311 ms |
| **3** | **Morton/Z-Order RGBA PNG** | `32×32×4` | **100% (Lossless)** | **0,000000** | 16 piksel | 0,8172 | 0,3818 | 2,01 KB | 0,227 ms |
| **4** | **Raster RGBA PNG** | `32×32×4` | **100% (Lossless)** | **0,000000** | 32 piksel | 0,7205 | 0,4655 | 1,99 KB | 0,220 ms |
| **5** | **Raster Gray8 PNG (Mashhadi)** | `32×32` | 0% (Lossy) | 0,010920 | 32 piksel | 0,7205 | 0,4655 | 0,48 KB | **0,147 ms** |
| **6** | **SWT 2D Coeffs (Haar 4L)** | `5×512` | 0% (Lossy)* | 0,000000* | — | 0,6782 | 0,3153 | 10,37 KB | 0,255 ms |
| **7** | **STFT Complex (R+I+L)** | `3×33×33` | 0% (Lossy)* | 0,000000* | — | 0,8550 | 0,1627 | 13,20 KB | 0,537 ms |
| **8** | **STFT Mag + Griffin-Lim** | `33×33` | 0% (Lossy) | 2,662886 | — | 0,8550 | 0,1627 | 4,48 KB | 13,546 ms |
| **9** | **CWT Scalogram (Morlet)** | `32×512` | 0% (Lossy) | 1,512942 | — | 0,9625 | 0,1107 | 65,66 KB | 1,823 ms |
| **10** | **GASF ([0,1] Best-Case)** | `512×512` | 0% (Lossy) | 0,000002 | — | **0,9911** | **0,0883** | 1.048,7 KB | 3,182 ms |
| **11** | **MTF (Markov Field)** | `512×512` | 0% (Non-Invertible) | Tidak Dapat Dibalik | — | 0,8260 | 0,2406 | 1.048,7 KB | — |
| **12** | **Recurrence Plot (RP)** | `512×512` | 0% (Non-Invertible) | Tidak Dapat Dibalik | — | 0,6431 | 0,2800 | 18,48 KB | — |

## Tabel 38 — 7.2 Tabel 15 Varian Circular Mapping Lengkap

Sumber: `docs/REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md`

| No | Nama Teknik | Kelompok | Yang Berubah-ubah (Variabel) | Yang Tetap (Terkunci) | Sifat Inversi ke 1D | Kompatibilitas CNN 2D ($3\times3$) | Tugas Optimal |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| **1** | **Direct Polar Plot** | Langsung Variabel | Panjang $N$, sudut $\Delta\theta=2\pi/N$, radius $r=x_i$ | Kanvas $W\times W$, putaran $360^\circ$ | Rendah (Lossy di $r=0$) | Rendah (Skala sudut terdistorsi) | Deteksi Amplitudo Ekstrem |
| **2** | **Archimedean Spiral** | Langsung Variabel | Panjang $N$, kerapatan jalur spiral | Kanvas $W\times W$, jumlah lilitan $K$ | Sedang | Sedang (Searah spiral) | Klasifikasi EEG Ringan |
| **3** | **Fermat Spiral** | Langsung Variabel | Panjang $N$, jarak antar-sampel | Kanvas $W\times W$, kerapatan area konstan | Tinggi | Cukup Baik (Kerapatan merata) | Restorasi / Denoising |
| **4** | **Vogel / Golden Spiral**| Langsung Variabel | Panjang $N$, posisi hamburan titik | Kanvas $W\times W$, sudut emas $\approx 137.5^\circ$| Tinggi (Matematis) | **Sangat Buruk** (Lompatan $137.5^\circ$) | Scatter Plot Estetik |
| **5** | **Symmetric Dot (SDP)** | Langsung Variabel | Panjang $N$, koordinat $(x_i, x_{i+\tau})$ | Kanvas $W\times W$, 6 sumbu simetri | **Tidak Bisa** | Baik (Pola visual simetris) | **Klasifikasi Aritmia/Kejang** |
| **6** | **Hilbert Polar Map** | Langsung Variabel | Panjang $N$, radius energi $A(t)$, fase $\psi(t)$ | Kanvas $W\times W$, rentang $2\pi$ | Parsial | Sedang | Analisis Fase & Ritme Otak |
| **7** | **Poincaré Polar Map** | Langsung Variabel | Panjang $N$, densitas titik lokal | Kanvas $W\times W$ (peta densitas) | **Tidak Bisa** | Baik (Pola tekstur densitas) | Analisis Variabilitas (HRV) |
| **8** | **Complex FFT Polar** | Langsung Variabel | Panjang $N$, spektrum Real-Imaginer | Kanvas $W\times W$, frekuensi sudut | Tinggi (via IFFT) | Rendah (Waktu hilang jika global) | Spektral Global |
| **9** | **Learnable Polar Map** | Langsung Variabel | Panjang $N$, parameter skala terpelajar | Kanvas $W\times W$ | Tinggi (via Decoder) | Adaptif | Autoencoder End-to-End |
| **10**| **Polar Sector / Grid** | Grid Tetap | Panjang $N$ (diinterpolasi), intensitas sel | Kanvas $W\times W$, cincin $R$, sudut $\Theta$ | **Sangat Tinggi** | **Tinggi** (Menyerupai matriks) | **Denoising / U-Net** |
| **11**| **Concentric Ring** | Grid Tetap | Panjang $N$, intensitas energi cincin | Kanvas $W\times W$, jumlah lapisan cincin | Tinggi | Sedang | Analisis Pita Sub-band |
| **12**| **Adaptive Polar-GAF** | Grid Tetap | Panjang $N$ (PAA), korelasi kosinus | Kanvas $W\times W$, resolusi segmen $M\times M$ | Tinggi (via Diagonal) | Tinggi (Korelasi kuasi-sudut) | Klasifikasi Deret Waktu |
| **13**| **Polar Recurrence Plot**| Grid Tetap | Panjang $N$ (diseragamkan), matriks jarak | Kanvas $W\times W$, grid melingkar | Rendah / Sulit | Tinggi untuk tekstur fraktal | Deteksi Dinamika Kaotik |
| **14**| **Polar Scalogram** | Grid Tetap | Panjang $N$ (hop adaptif), energi skala | Kanvas $W\times W$, sudut waktu, pita Hz | Tinggi (jika ada fase)| Sangat Baik (Waktu-Frekuensi) | Denoising Berbasis Frekuensi|
| **15**| **Topographic Map (AEP)**| Khusus Spasial | Tegangan kanal terhadap waktu | Kanvas $W\times W$, koordinat sensor kepala | Parsial / Semi-Lossy | Sangat Baik (Peta spasial kepala) | BCI Multi-Kanal |

## Tabel 39 — 2.1 Hasil Benchmark Notebook 1: 12 Metode Global Sinyal ke Citra

Sumber: `docs/SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md`

| No    | Kandidat Metode Transformasi | Dimensi Citra | Sifat Rekonstruksi (Bit-Exact) | Galat Rekonstruksi (RMSE) | Langkah Maksimum | Korelasi Spasial 2D ($r_{2D}$) | Norm TV 2D | Ukuran Berkas | Round-Trip (ms) |
| :---: | :--------------------------- | :-----------: | :----------------------------: | :-----------------------: | :--------------: | :----------------------------: | :--------: | :-----------: | :-------------: |
| **1** | **Hilbert RGBA PNG**         | `32×32×4`     | **100% (Lossless)**            | **0,000000**              | **1 piksel**     | **0,8228**                     | **0,3572** | **2,10 KB**   | **0,375 ms**    |
| 2     | Square Spiral RGBA PNG       | `32×32×4`     | 100% (Lossless)                | 0,000000                  | 1 piksel         | 0,5409                         | 0,6020     | 2,12 KB       | 0,311 ms        |
| 3     | Morton / Z-Order RGBA PNG    | `32×32×4`     | 100% (Lossless)                | 0,000000                  | 16 piksel        | 0,8172                         | 0,3818     | 2,01 KB       | 0,227 ms        |
| 4     | Raster RGBA PNG              | `32×32×4`     | 100% (Lossless)                | 0,000000                  | 32 piksel        | 0,7205                         | 0,4655     | 1,99 KB       | 0,220 ms        |
| 5     | Raster Grayscale 8-bit PNG   | `32×32`       | 0% (Lossy)                     | 0,010920                  | 32 piksel        | 0,7205                         | 0,4655     | 0,48 KB       | 0,147 ms        |
| 6     | SWT 2D Coeffs (Haar 4L)      | `5×512`       | 0% (Lossy)*                    | 0,000000*                 | —                | 0,6782                         | 0,3153     | 10,37 KB      | 0,255 ms        |
| 7     | STFT Complex (R+I+L)         | `3×33×33`     | 0% (Lossy)*                    | 0,000000*                 | —                | 0,8550                         | 0,1627     | 13,20 KB      | 0,537 ms        |
| 8     | STFT Mag + Griffin-Lim       | `33×33`       | 0% (Lossy)                     | 2,662886                  | —                | 0,8550                         | 0,1627     | 4,48 KB       | 13,546 ms       |
| 9     | CWT Scalogram (Morlet)       | `32×512`      | 0% (Lossy)                     | 1,512942                  | —                | 0,9625                         | 0,1107     | 65,66 KB      | 1,823 ms        |
| 10    | GASF ([0,1] Best-Case)       | `512×512`     | 0% (Lossy)                     | 0,000002                  | —                | 0,9911                         | 0,0883     | 1.048,70 KB   | 3,182 ms        |
| 11    | MTF (Markov Field)           | `512×512`     | 0% (Non-Invertible)            | Tidak Dapat Dibalik       | —                | 0,8260                         | 0,2406     | 1.048,70 KB   | —               |
| 12    | Recurrence Plot (RP)         | `512×512`     | 0% (Non-Invertible)            | Tidak Dapat Dibalik       | —                | 0,6431                         | 0,2800     | 18,48 KB      | —               |

## Tabel 40 — 4. MATRIKS SINTESIS AKHIR (PERBANDINGAN HEAD-TO-HEAD)

Sumber: `docs/SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md`

| Dimensi Parameter                         | Rumpun Time-Frequency (STFT / CWT)             | Rumpun Dynamic Field (GASF / RP)                   | Rumpun Circular Mapping (Polar / Spiral)                          | Metode Usulan: Hilbert RGBA PNG                                                 |
| :---------------------------------------- | :--------------------------------------------- | :------------------------------------------------- | :---------------------------------------------------------------- | :------------------------------------------------------------------------------ |
| **Fidelitas Rekonstruksi**                | Rendah (Lossy, fase hilang, $\text{PRD} > 23$) | Sangat Buruk / Non-Invertible ($\text{PRD} > 100$) | Sedang pada raster, Bit-exact hanya jika simpan koordinat         | **Sempurna: 100% Bit-Exact Lossless ($\text{PRD} = 0.0$, $\text{RMSE} = 0.0$)** |
| **Kesesuaian dengan CNN 2D ($3\times3$)** | Baik pada spektrogram, buruk pada rekonstruksi | Baik untuk tekstur, namun komputasi meledak        | Buruk pada spiral acak ($r_{2D} \approx 0$), tinggi pada Topomap  | **Sangat Baik: $r_{2D} = 0.8228$, Max Jump = 1**                                |
| **Dimensi Matriks**                       | Membengkak jika hop kecil                      | Kuadratik $N \times N$ ($512^2 = 262.144$)         | Menengah ($64 \times 64 = 4.096$)                                 | **Sangat Ringkas: $32 \times 32 = 1.024$ piksel**                               |
| **Anomali Geometri**                      | Galat batas jendela (*edge leakage*)           | Redundansi simetri cermin                          | **Singularitas kutub ($r \to 0$) & Patahan sudut ($2\pi \to 0$)** | **Nol Anomali: Kisi kartesius ortogonal penuh**                                 |
| **Portabilitas Format Citra**             | Memerlukan file array `.npy` ganda             | Memerlukan float `.npy` besar                      | Citra polar memerlukan masking lingkaran                          | **Format Standar PNG RGBA 8-bit (Portable)**                                    |
| **Panjang Sinyal Dinamis ($N$)**          | Memerlukan padding / zero-filling eksternal    | Matriks berubah ukuran secara kuadratik            | Kelompok 1 adaptif sudut, Kelompok 2 wajib PAA                    | **Self-Contained Header via Piksel Terminal**                                   |
| **Efisiensi Komputasi**                   | Lambat ($14 - 18\text{ ms}$ via Griffin-Lim)   | Menengah ($1.1\text{ ms}$)                         | Cepat ($0.15 - 0.30\text{ ms}$)                                   | **Sangat Cepat ($0.55\text{ ms}$ round-trip)**                                  |

## Tabel 41 — 2. TABEL 1: PEMETAAN 11 MODEL DEEP LEARNING 2D PADA KISI HILBERT

Sumber: `docs/UJI_AWAL_11_MODEL_10_VARIABEL.md`

| No | Model Arsitektur 2D (Input Hilbert $32\times32$) | Paradigma / Rumpun Desain 2D | Fokus Hipotesis Ilmiah yang Diuji |
| :---: | :--- | :--- | :--- |
| **1** | **2D Plain CNN (Autoencoder)** | *Vanilla Convolutional Encoder-Decoder* | Menguji kemampuan kompresi-rekonstruksi laten murni **tanpa** *skip connection* dan tanpa koneksi residual. |
| **2** | **2D ResNet (Residual Network)** | *Deep Residual Learning 2D* | Menguji efektivitas tumpukan blok residual murni bertingkat tanpa mekanisme reduksi piramidal U-Net. |
| **3** | **2D DenseNet** | *Densely Connected Convolutional Network* | Menguji konsep penggunaan ulang fitur secara padat (*dense feature reuse*) antar-lapisan pada kisi Hilbert. |
| **4** | **2D MobileNet (Separable CNN)** | *Depthwise Separable Convolution* | Menguji model konvolusi berbobot ultra-ringan untuk meminimalkan beban FLOPs dan jumlah parameter. |
| **5** | **2D Vanilla U-Net (Ronneberger)** | *Classic U-Net (Standard Conv + ReLU)* | Menguji peran murni *Skip Connection* simetris standar konvensional tanpa modifikasi residual. |
| **6** | **2D Hilbert Res-UNet (1-Kanal)** | *Residual U-Net (Tanpa Masker Biner)* | Menguji arsitektur Res-UNet yang hanya menerima 1 kanal amplitudo (Uji ablasi: dampak ketiadaan masker biner). |
| **7** | **2D Hilbert Res-UNet (Tanpa Attention)** | *Residual U-Net (Dual-Channel, No Attn)* | Menguji Res-UNet masukan 2-kanal lengkap namun di bottleneck terdalam **tanpa** lapisan *Self-Attention*. |
| **8** | **2D Attention U-Net (Oktay et al.)** | *Additive Attention Gate U-Net* | Menguji pemasangan gerbang atensi (*Attention Gates*) pada setiap saluran *skip connection* lateral. |
| **9** | **2D Vision Transformer (ViT Hilbert)** | *Pure Patch-based Spatial Transformer* | Menguji mekanisme atensi global murni berbasis *patch tokens* $4\times4$ tanpa operasi konvolusi lokal. |
| **10** | **2D ConvNeXt-Style Hilbert** | *Modernized Large-Kernel 2D CNN* | Menguji arsitektur konvolusi modern dengan kernel besar ($7\times7$) dan *inverted bottleneck design*. |
| **11** | **2D Hilbert Res-UNet + Self-Attention** | **Model Usulan Penelitian (Anda)** | **Menguji integrasi utuh: ResBlock 2D (GroupNorm+GELU), Dual-Channel Mask, dan Bottleneck Self-Attention.** |

## Tabel 42 — 3. TABEL 2: DEFINISI OPERASIONAL 10 VARIABEL EVALUASI (FOKUS PADA KONVERGENSI & REKONSTRUKSI)

Sumber: `docs/UJI_AWAL_11_MODEL_10_VARIABEL.md`

| No     | Variabel Uji Awal                            | Parameter / Cara Pengukuran di Kode                                                                                                                                                                                                                      | Target Hasil yang Bagus                                                                                                                     |
| :----: | :------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------ |
| **1**  | **Kecepatan & Stabilitas Konvergensi**       | • **Kecepatan Konvergensi:** *Epoch* saat *loss* mencapai 90% penurunan stabil. • **Stabilitas Konvergensi:** Simpangan baku fluktuasi *loss* pada 3 epoch terakhir ($\sigma_{\text{loss}}$). • **Nilai Akhir:** Nilai *Validation Loss* di Epoch ke-10. | Penurunan kurva *loss* melengkung mulus tanpa osilasi tajam, mencapai konvergensi stabil sebelum epoch ke-7, dan nilai *Val Loss* terendah. |
| **2**  | **Presisi Amplitudo & Morfologi**            | Nilai galat akar kuadrat rata-rata (RMSE) antara gelombang hasil prediksi dengan sinyal bersih pada data uji                                                                                                                                             | Nilai RMSE paling kecil mendekati 0,0 (amplitudo mikrovolt terpulihkan secara presisi).                                                     |
| **3**  | **Preservasi Sinyal Bersih (Transparansi)**  | Memasukkan sinyal EEG bersih (tanpa derau) sebagai input model, lalu mengukur RMSE output terhadap input                                                                                                                                                 | Nilai RMSE $\approx 0$ (model bersifat transparan, tidak memotong gelombang otak asli saat derau tidak ada).                                |
| **4**  | **Retensi Puncak (*Anti Over-Smoothing*)**   | Rasio amplitudo puncak-ke-puncak (*Peak-to-Peak*): $\text{Rasio P2P} = \frac{\text{P2P}_{\text{prediksi}}}{\text{P2P}_{\text{asli}}} \times 100$                                                                                                         | Rasio mendekati $100$ (puncak gelombang tajam otak tidak terpotong menjadi tumpul atau gepeng).                                             |
| **5**  | **Kontinuitas Rekonstruksi 1D**              | Rata-rata selisih diferensial titik waktu berurutan setelah dikembalikan ke 1D: $\text{Mean } |\Delta x|$                                                                                                                                                | Nilai diferensial selaras dengan sinyal asli (tidak ada lonjakan tajam semu di titik perlipatan kurva).                                     |
| **6**  | **Integritas Batas Sinyal & Padding**        | Nilai RMSE khusus pada 30 titik sampel terakhir sebelum batas *padding* (sampel ke-482 hingga ke-512)                                                                                                                                                    | RMSE di area batas tetap rendah (bebas dari distorsi getaran palsu / *ringing artifact* akibat *padding* nol).                              |
| **7**  | **Efek Masker Biner (*Dual-Channel Gain*)**  | Perbandingan nilai metrik RMSE antara model masukan dua kanal (sinyal + masker) vs model satu kanal                                                                                                                                                      | Model dua kanal menghasilkan galat lebih rendah karena area *padding* diisolasi dari statistik fitur.                                       |
| **8**  | **Ketahanan Derau Ekstrem ($-7\text{ dB}$)** | Koefisien Korelasi Pearson ($CC$) dan simpangan baku output pada kondisi kontaminasi terparah $-7\text{ dB}$                                                                                                                                             | $CC > 0,80$ dan sinyal tetap berosilasi dinamis (bebas dari gejala *model collapse* / garis nol datar).                                     |
| **9**  | **Daya Generalisasi Awal**                   | Jarak selisih antara *Validation Loss* dan *Training Loss* di Epoch ke-10 ($\text{Loss}_{\text{val}} - \text{Loss}_{\text{train}}$)                                                                                                                      | Selisih *loss gap* paling kecil dan konvergen (menandakan model tidak mengalami *overfitting*).                                             |
| **10** | **Efisiensi Komputasi & Latensi GPU**        | Jumlah parameter bobot, ukuran berkas *checkpoint* (MB), dan waktu inferensi per sampel di GPU (ms)                                                                                                                                                      | Parameter $\le 1\text{ juta}$, berkas $\le 3\text{ MB}$, dan latensi inferensi GPU murni $< 5\text{ ms}$ per sampel.                        |

## Tabel 43 — 4. TABEL 3: MATRIKS EVALUASI KOMPARATIF (11 MODEL 2D × 10 VARIABEL UJI AWAL)

Sumber: `docs/UJI_AWAL_11_MODEL_10_VARIABEL.md`

| No | Model Arsitektur 2D (Input Hilbert $32\times32$) | 1. Konvergensi (Val Loss / Epoch) | 2. RMSE Test ($\mu\text{V}$) | 3. Clean RMSE | 4. P2P Ratio (%) | 5. Cont. Gap | 6. Edge RMSE | 7. Mask Gain | 8. SNR -7dB CC | 9. Loss Gap (Val-Tr) | 10. GPU Latency |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 2D Plain CNN (Autoencoder) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 2 | 2D ResNet | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 3 | 2D DenseNet | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 4 | 2D MobileNet (Separable) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 5 | 2D Vanilla U-Net (Ronneberger) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 6 | 2D Hilbert Res-UNet (1-Kanal) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | Baseline | *pending* | *pending* | *pending* |
| 7 | 2D Hilbert Res-UNet (No Attn) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | + Gain | *pending* | *pending* | *pending* |
| 8 | 2D Attention U-Net (Gate Attn) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | + Gain | *pending* | *pending* | *pending* |
| 9 | 2D Vision Transformer (ViT) | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 10 | 2D ConvNeXt-Style Hilbert | *pending* | *pending* | *pending* | *pending* | *pending* | *pending* | — | *pending* | *pending* | *pending* |
| 11 | **2D Hilbert Res-UNet + Self-Attn (Usulan)** | **Terkonvergen Cepat** | **Target Min** | **≈ 0** | **≈ 100%** | **Sempurna** | **Bebas Artifak** | **Unggul** | **> 0.85** | **Minimal** | **< 5 ms** |

## Tabel 44 — 1. Benchmark transformasi sinyal 1D ke citra 2D

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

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

## Tabel 45 — EOG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster RGBA PNG | `32×32` | 0.4363 | 0.4225 | 0.2942 | 0.8997 | 7.78 dB | +10.28 dB |
| 2 | Morton/Z-Order RGBA | `32×32` | 0.4650 | 0.4563 | 0.3226 | 0.8854 | 7.00 dB | +9.50 dB |
| 3 | Hilbert RGBA PNG | `32×32` | 0.4811 | 0.4743 | 0.3428 | 0.8766 | 6.62 dB | +9.12 dB |
| 4 | Square Spiral RGBA | `32×32` | 0.5022 | 0.4908 | 0.3378 | 0.8647 | 6.40 dB | +8.90 dB |
| 5 | Vogel/Golden Spiral | `64×64` | 0.5136 | 0.5034 | 0.3503 | 0.8578 | 6.15 dB | +8.65 dB |
| 6 | Fermat Spiral RGBA | `64×64` | 0.5802 | 0.5718 | 0.4115 | 0.8137 | 5.00 dB | +7.50 dB |
| Baseline | Noisy (tanpa denoising) | — | 1.4076 | 1.0000 | 1.0000 | 0.5916 | -2.50 dB | +0.00 dB |

## Tabel 46 — EMG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | Mean SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster RGBA PNG | `32×32` | 0.5925 | 0.5841 | 0.3903 | 0.7966 | 4.93 dB | +7.43 dB |
| 2 | Fermat Spiral RGBA | `64×64` | 0.6101 | 0.6022 | 0.4131 | 0.7813 | 4.66 dB | +7.16 dB |
| 3 | Morton/Z-Order RGBA | `32×32` | 0.6266 | 0.6217 | 0.4180 | 0.7697 | 4.32 dB | +6.82 dB |
| 4 | Square Spiral RGBA | `32×32` | 0.6297 | 0.6242 | 0.4216 | 0.7650 | 4.31 dB | +6.81 dB |
| 5 | Hilbert RGBA PNG | `32×32` | 0.6398 | 0.6354 | 0.4424 | 0.7597 | 4.11 dB | +6.61 dB |
| 6 | Vogel/Golden Spiral | `64×64` | 0.7587 | 0.7564 | 0.6160 | 0.6362 | 2.52 dB | +5.02 dB |
| Baseline | Noisy (tanpa denoising) | — | 1.4076 | 1.0000 | 1.0000 | 0.5957 | -2.50 dB | +0.00 dB |

## Tabel 47 — EOG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR | Latensi PNG/SNR (dtk) |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 8 | 0.4146 | 0.4002 | 0.2756 | 0.9110 | 8.31 dB | +10.81 dB | 0.2715 |
| 2 | Morton Z-Order | `32×32×4` | 8 | 0.4237 | 0.4115 | 0.2804 | 0.9071 | 8.00 dB | +10.50 dB | 0.2761 |
| 3 | Vogel Spiral | `64×64×4` | 57 | 0.4286 | 0.4155 | 0.2890 | 0.9036 | 7.93 dB | +10.43 dB | 0.6251 |
| 4 | Hilbert | `32×32×4` | 11 | 0.4395 | 0.4291 | 0.2960 | 0.8999 | 7.59 dB | +10.09 dB | 0.3440 |
| 5 | Square Spiral | `32×32×4` | 11 | 0.4718 | 0.4624 | 0.3333 | 0.8842 | 6.91 dB | +9.41 dB | 0.3134 |
| 6 | Fermat Spiral | `64×64×4` | 17 | 0.5032 | 0.4953 | 0.3526 | 0.8656 | 6.26 dB | +8.76 dB | 0.6317 |
| Pembanding | HilbertUNet dosen | `32×32×4` | — | 0.4429 | 0.4295 | 0.2823 | 0.8986 | 7.60 dB | +10.10 dB | — |

## Tabel 48 — EMG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR | Latensi PNG/SNR (dtk) |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 15 | 0.5932 | 0.5863 | 0.3871 | 0.8038 | 4.87 dB | +7.37 dB | 0.3589 |
| 2 | Morton Z-Order | `32×32×4` | 17 | 0.5981 | 0.5925 | 0.3951 | 0.7986 | 4.75 dB | +7.25 dB | 0.3686 |
| 3 | Fermat Spiral | `64×64×4` | 22 | 0.6124 | 0.6065 | 0.3999 | 0.7887 | 4.56 dB | +7.06 dB | 0.9026 |
| 4 | Hilbert | `32×32×4` | 31 | 0.6213 | 0.6160 | 0.4098 | 0.7809 | 4.40 dB | +6.90 dB | 0.4668 |
| 5 | Square Spiral | `32×32×4` | 37 | 0.6238 | 0.6191 | 0.4079 | 0.7763 | 4.37 dB | +6.87 dB | 0.4227 |
| 6 | Vogel Spiral | `64×64×4` | 14 | 0.7615 | 0.7593 | 0.6014 | 0.6395 | 2.48 dB | +4.98 dB | 0.8180 |
| Pembanding | HilbertUNet dosen | `32×32×4` | — | 0.6364 | 0.6266 | 0.4203 | 0.7728 | 4.20 dB | +6.70 dB | — |

## Tabel 49 — EOG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Patch utuh `4×4` | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 0/32 | 4 | 0.4172 | 0.4030 | 0.2707 | 0.9093 | 8.26 dB | +10.76 dB |
| 2 | Morton Z-Order | `32×32×4` | 32/32 | 6 | 0.4238 | 0.4111 | 0.2854 | 0.9063 | 8.02 dB | +10.52 dB |
| 3 | Fermat Spiral | `64×64×4` | — | 8 | 0.4241 | 0.4120 | 0.2847 | 0.9054 | 8.00 dB | +10.50 dB |
| 4 | Hilbert | `32×32×4` | 32/32 | 4 | 0.4324 | 0.4216 | 0.2946 | 0.9017 | 7.76 dB | +10.26 dB |
| 5 | Square Spiral | `32×32×4` | 0/21 | 10 | 0.4466 | 0.4333 | 0.2884 | 0.8966 | 7.56 dB | +10.06 dB |
| 6 | Vogel Spiral | `64×64×4` | — | 22 | 0.4494 | 0.4336 | 0.2919 | 0.8951 | 7.62 dB | +10.12 dB |

## Tabel 50 — EMG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Patch utuh `4×4` | Best Epoch | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Morton Z-Order | `32×32×4` | 32/32 | 7 | 0.5924 | 0.5857 | 0.3856 | 0.8017 | 4.87 dB | +7.37 dB |
| 2 | Fermat Spiral | `64×64×4` | — | 12 | 0.6070 | 0.6015 | 0.4007 | 0.7904 | 4.61 dB | +7.11 dB |
| 3 | Raster Scan | `32×32×4` | 0/32 | 7 | 0.6093 | 0.6039 | 0.4041 | 0.7888 | 4.58 dB | +7.08 dB |
| 4 | Hilbert | `32×32×4` | 32/32 | 8 | 0.6128 | 0.6069 | 0.4069 | 0.7854 | 4.54 dB | +7.04 dB |
| 5 | Square Spiral | `32×32×4` | 0/21 | 12 | 0.6246 | 0.6201 | 0.4112 | 0.7767 | 4.34 dB | +6.84 dB |
| 6 | Vogel Spiral | `64×64×4` | — | 72 | 0.6424 | 0.6389 | 0.4341 | 0.7614 | 4.03 dB | +6.53 dB |

## Tabel 51 — EOG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Best Epoch | Status | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 41 | Stabil | 0.4945 | 0.4779 | 0.3300 | 0.8703 | 6.77 dB | +9.27 dB |
| 2 | Morton Z-Order | `32×32×4` | 94 | Stabil | 0.5781 | 0.5725 | 0.3954 | 0.8152 | 4.97 dB | +7.47 dB |
| 3 | Hilbert | `32×32×4` | 49 | NaN epoch 61 | 0.5851 | 0.5799 | 0.4062 | 0.8116 | 4.86 dB | +7.36 dB |
| 4 | Fermat Spiral | `64×64×4` | 3 | Divergen epoch 60 | 0.7086 | 0.7037 | 0.5616 | 0.7149 | 3.16 dB | +5.66 dB |
| 5 | Vogel Spiral | `64×64×4` | 8 | Divergen epoch 20 | 0.7891 | 0.7838 | 0.5696 | 0.6558 | 2.27 dB | +4.77 dB |
| 6 | Square Spiral | `32×32×4` | 3 | NaN epoch 7 | 1.1753 | 1.1695 | 0.8843 | 0.5803 | -0.94 dB | +1.56 dB |

## Tabel 52 — EMG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Peringkat | Pemetaan | Grid | Best Epoch | Status | Mean RMSE | Mean RRMSE_t | Mean RRMSE_s | Mean CC | SNR Out | ΔSNR |
| :---: | :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Raster Scan | `32×32×4` | 89 | Stabil | 0.6214 | 0.6155 | 0.4216 | 0.7750 | 4.43 dB | +6.93 dB |
| 2 | Fermat Spiral | `64×64×4` | 79 | Stabil | 0.6341 | 0.6279 | 0.4424 | 0.7732 | 4.26 dB | +6.76 dB |
| 3 | Hilbert | `32×32×4` | 100 | Stabil | 0.6573 | 0.6529 | 0.4528 | 0.7477 | 3.86 dB | +6.36 dB |
| 4 | Morton Z-Order | `32×32×4` | 14 | NaN epoch 63 | 0.6942 | 0.6906 | 0.5185 | 0.7139 | 3.35 dB | +5.85 dB |
| 5 | Square Spiral | `32×32×4` | 16 | Stabil (stagnan) | 0.7003 | 0.6977 | 0.5181 | 0.7104 | 3.25 dB | +5.75 dB |
| 6 | Vogel Spiral | `64×64×4` | 73 | Stabil | 0.7791 | 0.7772 | 0.6468 | 0.6200 | 2.26 dB | +4.76 dB |

## Tabel 53 — 6. PureRGBA Mini-DnCNN — masukan langsung 4-kanal RGBA PNG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Artefak | Model | PSNR citra noisy (dB) | PSNR citra denoised (dB) | Non-finite (%) | Spike `|x|>100` (%) | CC sinyal tersanitasi | SNR sinyal tersanitasi (dB) | ΔSNR tersanitasi (dB) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | PureRGBA Mini-DnCNN (`4→4`) | 11.6299 | 14.4196 | 0.0419 | 48.8830 | 0.5074 | -36.8230 | -34.3230 |
| EMG | PureRGBA Mini-DnCNN (`4→4`) | 11.4817 | 14.3648 | 0.0109 | 47.1001 | 0.5081 | -36.6877 | -34.1877 |

## Tabel 54 — 6. PureRGBA Mini-DnCNN — masukan langsung 4-kanal RGBA PNG

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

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

## Tabel 55 — 7. Ringkasan pemenang per arsitektur

Sumber: `TABEL_HASIL_KESELURUHAN_RISET.md`

| Arsitektur/eksperimen | Pemenang EOG (CC / ΔSNR) | Pemenang EMG (CC / ΔSNR) |
| :--- | :--- | :--- |
| Mini-DnCNN | Raster (`0.8997` / `+10.28 dB`) | Raster (`0.7966` / `+7.43 dB`) |
| Pipeline Dosen + HilbertCAE | Raster (`0.9110` / `+10.81 dB`) | Raster (`0.8038` / `+7.37 dB`) |
| PatchAttentionDenoiser | Raster (`0.9093` / `+10.76 dB`) | Morton (`0.8017` / `+7.37 dB`) |
| IsoUNet | Raster (`0.8703` / `+9.27 dB`) | Raster (`0.7750` / `+6.93 dB`) |

## Output Kaggle terbaru — PureRGBA, seluruh level SNR

Sumber: CSV yang baru ditarik dari run Kaggle `akipss/pure-rgba-mini-dncnn-hilbert-denoiser`; nilai dibulatkan 4 desimal. Metrik sinyal ialah versi sanitized sebagaimana didefinisikan oleh notebook.

### EOG — hasil per SNR input

| SNR input (dB) | PSNR citra noisy (dB) | PSNR citra denoised (dB) | Sampel non-finite (%) | Spike `|x|>100` (%) | CC sinyal sanitized | SNR sinyal sanitized (dB) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| -7 | 11.4821 | 14.3082 | 0.0609 | 49.4238 | 0.4305 | -36.8545 |
| -6 | 11.5026 | 14.3322 | 0.0615 | 49.3589 | 0.4495 | -36.8517 |
| -5 | 11.5286 | 14.3545 | 0.0574 | 49.3463 | 0.4653 | -36.8548 |
| -4 | 11.5682 | 14.3800 | 0.0506 | 49.3451 | 0.4831 | -36.8563 |
| -3 | 11.5922 | 14.4044 | 0.0448 | 49.0240 | 0.4991 | -36.8324 |
| -2 | 11.6408 | 14.4305 | 0.0322 | 48.9666 | 0.5167 | -36.8323 |
| -1 | 11.6767 | 14.4567 | 0.0316 | 48.8235 | 0.5352 | -36.8232 |
| 0 | 11.7178 | 14.4823 | 0.0310 | 48.4794 | 0.5487 | -36.7963 |
| 1 | 11.7689 | 14.5098 | 0.0236 | 48.1934 | 0.5663 | -36.7774 |
| 2 | 11.8215 | 14.5370 | 0.0259 | 47.8694 | 0.5797 | -36.7509 |

### EMG — hasil per SNR input

| SNR input (dB) | PSNR citra noisy (dB) | PSNR citra denoised (dB) | Sampel non-finite (%) | Spike `|x|>100` (%) | CC sinyal sanitized | SNR sinyal sanitized (dB) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| -7 | 11.3352 | 14.2218 | 0.0194 | 47.7975 | 0.4048 | -36.7523 |
| -6 | 11.3586 | 14.2523 | 0.0134 | 47.6584 | 0.4321 | -36.7409 |
| -5 | 11.3865 | 14.2836 | 0.0099 | 47.5854 | 0.4595 | -36.7326 |
| -4 | 11.4180 | 14.3150 | 0.0134 | 47.5422 | 0.4836 | -36.7284 |
| -3 | 11.4499 | 14.3483 | 0.0134 | 47.3257 | 0.5074 | -36.7086 |
| -2 | 11.4875 | 14.3806 | 0.0095 | 47.0859 | 0.5262 | -36.6870 |
| -1 | 11.5244 | 14.4126 | 0.0048 | 46.9061 | 0.5464 | -36.6700 |
| 0 | 11.5741 | 14.4466 | 0.0095 | 46.5561 | 0.5589 | -36.6371 |
| 1 | 11.6238 | 14.4782 | 0.0091 | 46.4096 | 0.5752 | -36.6227 |
| 2 | 11.6588 | 14.5088 | 0.0069 | 46.1339 | 0.5863 | -36.5974 |

## PureImageUNet — denoising citra Base-256 RGBA

Sumber: CSV output Kaggle di `experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/`. Model menerima citra RGBA `32×32` empat kanal sebagai piksel `[0,1]` dan menghasilkan RGBA hasil denoising. Rata-rata pada ringkasan dihitung lintas sepuluh SNR (`-7` hingga `+2 dB`); metrik sinyal dihitung sesudah citra hasil didekode menjadi sinyal 1D.

### Ringkasan EOG dan EMG

| Artefak | Arsitektur | PSNR citra noisy (dB) | PSNR citra denoised (dB) | RMSE sinyal noisy | RMSE sinyal denoised | RRMSE_t | RRMSE_s | CC noisy | CC denoised | SNR output (dB) | ΔSNR (dB) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EOG | PureImageUNet (`4→4`) | 35.5618 | 44.7405 | 1.4076 | 0.4658 | 0.4560 | 0.3169 | 0.5916 | 0.8849 | 7.0508 | +9.5508 |
| EMG | PureImageUNet (`4→4`) | 35.5618 | 42.2178 | 1.4076 | 0.6266 | 0.6215 | 0.4234 | 0.5957 | 0.7737 | 4.3001 | +6.8001 |

### EOG — hasil per SNR input

| SNR input (dB) | PSNR citra noisy (dB) | PSNR citra denoised (dB) | RMSE sinyal noisy | RMSE sinyal denoised | RRMSE_t | RRMSE_s | CC denoised | SNR output (dB) | ΔSNR (dB) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| -7 | 31.0618 | 43.2830 | 2.2387 | 0.5482 | 0.5375 | 0.3693 | 0.8394 | 5.5622 | +12.5622 |
| -6 | 32.0618 | 43.6603 | 1.9953 | 0.5249 | 0.5142 | 0.3549 | 0.8533 | 5.9538 | +11.9538 |
| -5 | 33.0618 | 44.0155 | 1.7783 | 0.5039 | 0.4933 | 0.3415 | 0.8654 | 6.3196 | +11.3196 |
| -4 | 34.0618 | 44.3536 | 1.5849 | 0.4846 | 0.4743 | 0.3290 | 0.8760 | 6.6641 | +10.6641 |
| -3 | 35.0618 | 44.6751 | 1.4125 | 0.4670 | 0.4570 | 0.3176 | 0.8853 | 6.9888 | +9.9888 |
| -2 | 36.0618 | 44.9791 | 1.2589 | 0.4510 | 0.4413 | 0.3074 | 0.8936 | 7.2939 | +9.2939 |
| -1 | 37.0618 | 45.2618 | 1.1220 | 0.4365 | 0.4272 | 0.2982 | 0.9008 | 7.5774 | +8.5774 |
| 0 | 38.0618 | 45.5155 | 1.0000 | 0.4239 | 0.4149 | 0.2902 | 0.9069 | 7.8330 | +7.8330 |
| +1 | 39.0618 | 45.7344 | 0.8913 | 0.4134 | 0.4045 | 0.2833 | 0.9119 | 8.0563 | +7.0563 |
| +2 | 40.0618 | 45.9266 | 0.7943 | 0.4044 | 0.3954 | 0.2774 | 0.9161 | 8.2592 | +6.2592 |

### EMG — hasil per SNR input

| SNR input (dB) | PSNR citra noisy (dB) | PSNR citra denoised (dB) | RMSE sinyal noisy | RMSE sinyal denoised | RRMSE_t | RRMSE_s | CC denoised | SNR output (dB) | ΔSNR (dB) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| -7 | 31.0618 | 40.2923 | 2.2387 | 0.7735 | 0.7674 | 0.5148 | 0.6437 | 2.3718 | +9.3718 |
| -6 | 32.0618 | 40.6752 | 1.9953 | 0.7402 | 0.7340 | 0.4927 | 0.6795 | 2.7628 | +8.7628 |
| -5 | 33.0618 | 41.0724 | 1.7783 | 0.7071 | 0.7010 | 0.4708 | 0.7124 | 3.1658 | +8.1658 |
| -4 | 34.0618 | 41.4883 | 1.5849 | 0.6740 | 0.6681 | 0.4494 | 0.7427 | 3.5844 | +7.5844 |
| -3 | 35.0618 | 41.9251 | 1.4125 | 0.6410 | 0.6354 | 0.4287 | 0.7706 | 4.0204 | +7.0204 |
| -2 | 36.0618 | 42.3821 | 1.2589 | 0.6081 | 0.6029 | 0.4093 | 0.7961 | 4.4733 | +6.4733 |
| -1 | 37.0618 | 42.8561 | 1.1220 | 0.5758 | 0.5711 | 0.3911 | 0.8192 | 4.9403 | +5.9403 |
| 0 | 38.0618 | 43.3408 | 1.0000 | 0.5446 | 0.5404 | 0.3743 | 0.8400 | 5.4160 | +5.4160 |
| +1 | 39.0618 | 43.8294 | 0.8913 | 0.5148 | 0.5111 | 0.3586 | 0.8584 | 5.8947 | +4.8947 |
| +2 | 40.0618 | 44.3162 | 0.7943 | 0.4867 | 0.4835 | 0.3438 | 0.8747 | 6.3717 | +4.3717 |
