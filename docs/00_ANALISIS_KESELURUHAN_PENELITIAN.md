# Analisis keseluruhan penelitian EEG dan keputusan penyusunan tesis

## Fokus dan dasar bukti

Penelitian menanyakan dua hal berbeda: dapatkah urutan dan nilai EEG dipulihkan setelah dipetakan menjadi citra, dan apakah struktur tetangga pada citra mendukung pengurangan artefak? Kontribusi yang dapat ditelusuri adalah audit integritas representasi, perbandingan enam konfigurasi pada model spasial–temporal, serta pemisahan validasi dan pengujian. Bukan klaim penemuan kurva baru atau efek kausal satu komponen.

Pemindaian awal di luar Git dan cache mencatat 100 notebook (548 entri keluaran), 585 skrip Python, 549 CSV, 503 PNG, 198 PT, 90 JSON, 70 log, 42 Markdown, 11 BibTeX, empat PDF dan tujuh NPY. Salinan distribusi `pytorch_wavelets`, data uji pustaka, gambar, ekspor dan salinan notebook bukan penelitian independen. Isi notebook dan keluaran, fungsi Python, metadata, teks, CSV dan log disaring secara programatis. Pemeriksaan mendalam difokuskan pada sumber di bawah. Tidak semua gambar, pustaka dan bobot lama diperiksa manual. Tidak ditemukan pedoman institusi, RIS, atau BAB I final tersendiri. [Draf tesis Hilbert](DRAFT_TESIS_TRANSFORMASI_HILBERT_EEG.md) dan [draf pendahuluan](DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md) memberi konteks, bukan rumusan masalah final **[PERLU VERIFIKASI]**.

## Peta bukti dan batas antarversi

| Sumber lokal | Isi yang dapat ditelusuri | Kedudukan |
|---|---|---|
| [Konstruksi](../notebooks/syntetic-data-construction.ipynb), [NPY](../pipeline/Dataset/) | Z-score terpisah, pasangan acak, 10 SNR, keluaran matriks | Hulu seluruh uraian data |
| [Perbandingan umum](../notebooks/compare_signal_to_image_methods.ipynb), [sirkular](../notebooks/compare_circular_mapping_methods.ipynb), [hasil](../outputs/) | 12 dan 14 kandidat; sebagian menghasilkan fitur, bukan nilai pada piksel unik | Uji representasi, bukan 26 model denoising |
| [Codec](../src/hilbert_png_codec.py), [pipeline](../pipeline/), [draf lama](BAB_3_METODOLOGI_PENELITIAN_HILBERT.md) | Pengemasan Hilbert float32; demonstrasi satu kurva | Pembanding konversi langsung |
| [Audit arsip](reports/ANALISIS_CSV_KAGGLE_SEMUA_MAPPING.md), [draf](../experiments/draft/) | CAE, IsoUNet, PatchAttention, Base-256, klasifikasi byte, MiniDnCNN awal, normalisasi, V4–V5 | Jalur alternatif. PSNR, BER, PSD dan magnitudo FFT bukan metrik yang dapat dipertukarkan. |
| [Max-Abs](../experiments/final/), [V6](../experiments/bismillah%20final/mini-dncnn-v6-6-notebooks/) | Dua bagian Max-Abs; V6 memakai dua cabang, EMA, satu seed, kisi besar hanya untuk spiral EOG | Pembanding historis; tidak mewakili prosedur V7 |
| [Notebook V7](../experiments/bismillah-final-v7/), [konfigurasi contoh](../experiments/bismillah-final-v7/mini-dncnn-v7-01-raster/results/mini_dncnn_v7_raster_D_val/config.json) | Varian D, tiga seed, loss enam komponen, seleksi empat metrik, grid menurut geometri | Acuan utama karena ada kecocokan kode, hash, riwayat dan checkpoint |
| [Kaggle](../experiments/bismillah-final-v7/per_snr.csv), [inferensi lokal](data_bab4/inferensi_lokal.csv), [contoh](data_bab4/contoh.csv) | 360 validasi Kaggle; 360 validasi lokal untuk pemeriksaan dan 360 uji lokal | Gunakan satu sumber validasi saja. Arsip lokal memperbarui catatan lama yang menyatakan belum ada pengujian V7. |
| [Benchmark pembanding](../experiments/paper%20sejenis/benchmark_papers_outputs/), [kode](../experiments/paper%20sejenis/benchmark_paper_sejenis_denoiser.ipynb) | DuoCL, GCTNet dan U-Net STFT lokal | Skor uji dibandingkan dengan uji, bukan angka terbitan |

**Temuan penentu.** Pada validasi tiga seed, RMSE terendah dicapai Fermat untuk EOG dan Vogel untuk EMG. Pada pengujian lokal, urutannya berubah menjadi Morton dan Fermat. Pengamatan ini harus ditafsirkan sebagai hasil konfigurasi, bukan efek kurva saja. Rekap seluruh versi dan hasil per keluarga tersedia dalam [arsip lintas versi](reports/ANALISIS_AKHIR_EEG_VERSI_LAMA_V7_DAN_PENELITIAN_TERKAIT.md); keterangan ketiadaan uji V7 di arsip itu hanya sesuai untuk folder Kaggle.

## Rantai data, parameter dan risiko

1. `z_score`, `generate_dataset`, `compute_alpha` dan `save_outputs` menggunakan 4.514 EEG, 3.400 EOG, 5.598 EMG. Setiap segmen memiliki 512 titik. Pasangan tetap untuk −7 hingga +2 dB. Pada masing-masing tugas, `load_splits` mengiris indeks bersih berurutan sesudah pencampuran. Latih/validasi/uji: 2.720/340/340 dan 3.611/451/452. Sepuluh versi SNR bukan pengamatan independen.
2. Hash dan potensi kebocoran dirinci dalam [audit sebelumnya](ANALISIS_PENELITIAN.md). Referensi EOG juga ada di awal EEG tugas EMG. Model terpisah; jangan mengklaim pemisahan subjek. Keterangan EMG 1.024 titik bertentangan dengan matriks. Frekuensi EMG, durasi asli, ID subjek dan satuan alat **[PERLU VERIFIKASI]**.
3. `noisy_std` sesudah pencampuran tidak sama dengan Z-score sebelum pencampuran. Faktor dari sinyal berderau disimpan dalam PNG dan dikalikan kembali sebelum loss. Target sudah terstandardisasi, bukan mikrovolt. Kisi 32 untuk empat lintasan diskret, 64 untuk dua spiral sudut emas. Dua slot metadata bukan masukan aktif.
4. Sel kode 2–5 V7: pemetaan, codec, 5 kanal spasial, temporal 1D, gerbang, 155.726 parameter, AdamW, EMA. EOG/EMG: laju puncak 0,001/0,0009; pemanasan 3/4; maksimum 100/120; dropout 0/0,05; batch efektif 128; kesabaran 20. Data validasi memilih parameter. V7 tidak menggabungkan prediksi antarpemetaan. Grid dan microbatch adalah faktor perancu.
5. Alias `Vogel Spiral` dan `Vogel / Golden Spiral` harus diseragamkan sebelum penggabungan. Berkas inferensi adalah bukti numerik lokal; identitas program inferensi asli dan waktu persisnya **[PERLU VERIFIKASI]**. Jangan menyatakan data uji tersebut sebagai kohor eksternal baru.

## Inventaris 4 sumbu kandidat 1D ke citra dan referensi

| Sumbu | Ditemukan & diuji di workspace | Tidak ditemukan / `[PERLU VERIFIKASI]` |
|---|---|---|
| **1. Spatial Mapping** | **Utama V7 (6):** Raster, Morton/Z-Order, Hilbert, Square Spiral, Fermat (sudut emas V7), Vogel (sudut emas V7). **Eksplorasi (26):** 12 umum (termasuk STFT, CWT, SWT, GASF, MTF, RP, Gray-8, 4 RGBA SFC) dan 14 sirkular (`m1`–`m14`, termasuk Fermat `K=8`). | Peano, Moore, Snake/Boustrophedon, Diagonal/Zigzag, Gray-code (`[PERLU VERIFIKASI]`). |
| **2. Channel Encoding** | Single-channel `uint8` (`L`), **4-kanal IEEE-754 `RGBA uint8`** (byte *little-endian*), **Fixed-Point 24-bit Base-256 RGBA** (`experiments/draft/kaggle_base256_rgba_dncnn/`), tensor **2-kanal float+mask** (awal), tensor **5-kanal float+mask+topologi** (V7), serta eksperimen eksplorasi `pure_rgba`, `bitflip`, `byteclf`. | Kanal *sign/magnitude* terpisah atau skema lain di luar daftar. |
| **3. Kuantisasi & Format** | `float32` dalam **PNG *lossless*** (`RGBA`, `compress_level=1`; **teruji empiris bebas *alpha premultiplication*** pada `alpha=0/128/255`), `float32` dalam `.npy`, **kuantisasi `uint8` 8-bit** (`raster_gray8`), dan **kuantisasi *fixed-point* 24-bit** (Base-256 RGBA, `[-40,+40]`). | `uint16`, `float64` sebagai penyimpanan PNG, serta benchmark format *lossy* JPEG/WebP (`[PERLU VERIFIKASI]`). |
| **4. Resolusi Grid** | **`32×32`** (`1.024` sel, *fill* 50% untuk `N=512`) dan **`64×64`** (`4.096` sel, *fill* 12,5% untuk `N=512`). Eksplorasi umum memakai `512×512` (GASF/MTF/RP), `33×33` (STFT), `32×512` (CWT), dan `5×512` (SWT). | `16×16`, `23×23`, `24×24`, `128×128` untuk sinyal 512 titik (`[PERLU VERIFIKASI]`). |

**Status referensi eksternal khusus:** nama **ReHA-Net** (Francis & Vadivu, *Scientific Reports* DOI `10.1038/s41598-025-28855-0`), **ReVIN**, **Mari & Salarian** (`arXiv:2201.02805`), **Tsinganos dkk.**, dan **Cortesi/`binvis`** **tidak ditemukan** di berkas lokal workspace, sehingga hanya dicatat sebagai `[PERLU VERIFIKASI]` dan tidak dijadikan sitasi terkonfirmasi.

Sumber bibliografis inti: [BibTeX](../experiments/draft/latex_eeg_mapping_paper/references.bib) memuat EEGdenoiseNet (2021), DnCNN (2017), Group Normalization (2018). [Daftar 16 entri draf](DRAFT_PAPER_SCOPUS_ID.md) mencakup ulasan, IC-U-Net, U-Net, perhatian, representasi waktu–frekuensi, Hilbert, Sagan, dan IEEE 754. [Draf bahasa Inggris](DRAFT_PAPER_SCOPUS_EN.md), [sintesis](SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md) dan [naskah lama](../experiments/draft/latex_eeg_mapping_paper/) ditelaah sebagai sumber sekunder. PDF lokal adalah empat ilustrasi draf, bukan artikel penuh. Metadata kandidat yang belum didukung artikel tidak diperlakukan sebagai fakta publikasi. Matriks studi, batas informasi dan daftar acuan dipusatkan di BAB II.

## Rancangan konsolidasi persamaan

| Nomor BAB II | Ruang lingkup |
|---|---|
| 2.1–2.6 | Z-score, daya dan RMS, SNR, koefisien, pencampuran, penskalaan dan pemulihan |
| 2.7–2.10 | Alamat, kapasitas, injektivitas dan integritas |
| 2.11–2.20 | Raster, Morton, penanda dan orientasi Hilbert, langkah persegi, sudut, radius, proyeksi dan koreksi |
| 2.21–2.26 | Kandidat sirkular, medan dinamis, dan kuantisasi 8 bit |
| 2.27–2.29 | Pengemasan byte IEEE-754 RGBA, kuantisasi *fixed-point* 24-bit Base-256, dan tingkat kesamaan bita (*bit-exact match*) |
| 2.30–2.33 | STFT, CWT Morlet, Haar stasioner, dan invers indeks |
| 2.34–2.45 | Kanal posisi, konvolusi, aktivasi, normalisasi, residual, atensi, jalur temporal, gerbang, loss, optimisasi, jadwal dan seleksi |
| 2.46–2.55 | RMSE, dua galat relatif, CC, SNR, keunikan, batas, cakupan, galat balik dan lompatan |

Nomor individual, arti simbol dan satuan ditetapkan dalam daftar persamaan BAB II. BAB III memakai prosedur tanpa persamaan baru. BAB IV memakai substitusi dan pengukuran, dengan audit terpisah pada [validasi](VALIDASI_PENELITIAN.md).
