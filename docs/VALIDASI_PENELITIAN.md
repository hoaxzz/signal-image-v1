# VALIDASI PENELITIAN — BAB II, BAB III, DAN BAB IV

Dokumen ini memuat hasil audit pemisahan peran antar-bab, konsistensi **Daftar Persamaan BAB II** (`Persamaan (2.1)`–`(2.55)`), validitas rujukan silang di **BAB III** dan **BAB IV**, hasil verifikasi sifat *lossless* lintas **4 sumbu kandidat** di workspace (`44` baris audit otomatis), serta integritas seluruh berkas visualisasi dan tautan relatif.

---

## 1. Sumber Primer Audit

- **K:** `notebooks/syntetic-data-construction.ipynb` dan `Dataset/{EOG,EMG}/`.
- **E1:** `src/compare_signal_to_image_methods.py`, `src/hilbert_png_codec.py`, `notebooks/compare_signal_to_image_methods.ipynb`, `outputs/comparison_outputs/`.
- **E2:** `notebooks/compare_circular_mapping_methods.ipynb`, `outputs/circular_outputs/`.
- **V:** `experiments/bismillah-final-v7/mini-dncnn-v7-0{1..6}-*/*.ipynb` (identik kecuali variabel `MAPPING`).
- **R:** `experiments/bismillah-final-v7/{audit_grid,per_seed,per_snr,validasi,validasi_lintas_versi,vs_v6_seed42}.csv`, `results/*/config.json`, `results/*/history_*.csv`, `results/*/progress.log`.
- **U:** `docs/data_bab4/inferensi_lokal.csv` (720 baris), `docs/data_bab4/audit_reproduksi.csv` (44 baris keluaran `docs/scripts/validate_mapping.py` termasuk Base-256 RGBA & uji *straight-alpha* PNG), `contoh.csv`, `koordinat.csv`, `geometri.csv`, `konvolusi.json`, `riwayat.csv`, `lingkungan.json`.
- **P:** `experiments/paper sejenis/benchmark_paper_sejenis_denoiser.ipynb`, `experiments/paper sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv`, `experiments/draft/latex_eeg_mapping_paper/references.bib`, `docs/DRAFT_PAPER_SCOPUS_ID.md`, `docs/METODE_TRANSFORMASI_SINYAL_KE_CITRA.md`.

---

## 2. Tabel Pelacakan Sumber dan Audit Rujukan Persamaan

| Subbab | File Sumber | Cell / Fungsi / Ref | Rujukan Persamaan (2.x) | Bukti | Status |
|---|---|---|---|---|---|
| **2.1.1–2.1.3** | `references.bib`, P, `DRAFT_PAPER_SCOPUS_ID.md` | BibTeX, Tabel 2.1 (18 entri) | — | Zhang 2021/2017 & Wu–He 2018 terverifikasi lokal; entri tak lengkap ditandai `PV` | Sesuai (`[PERLU VERIFIKASI]` sumber primer untuk entri PV) |
| **2.2–2.3** | K, V | `z_score`, `compute_alpha`, `contaminate_signal`, `compute_norm_scale` | `(2.1)`–`(2.6)` | Definisi simbolik lengkap & terpusat di BAB II | Sesuai |
| **2.4.1–2.4.6** | V, E1, E2, `experiments/draft/kaggle_base256_rgba_dncnn/` | `get_mapping_indices`, `_hilbert_d2xy`, `_hilbert_rot`, `_resolve_unique_coords`, `m1`–`m14`, `encode_hilbert_base256_png`, `decode_mapping_png` | `(2.7)`–`(2.33)` | Kerangka 4 sumbu: `2.4.3` *spatial mapping* (Sumbu 1), `2.4.4` *encoding*/kuantisasi/format (Sumbu 2 & 3), `2.4.5` resolusi grid (Sumbu 4) & TF pembanding, `2.4.6` invers | Sesuai |
| **2.5.1–2.5.2** | V | `get_topology_coord_channels`, `MiniDnCNN`, `DualPathDilatedBlock2D`, `SEBlock2D`, `TemporalCNN`, `MiniDnCNNV7`, `loss_v7`, `fit`, `validation_metrics` | `(2.34)`–`(2.45)` | Rumus konvolusi, aktivasi, GroupNorm, residual, SE, cabang temporal, gate, loss 6 suku, AdamW, warmup–cosine, EMA, skor validasi | Sesuai |
| **2.6.1–2.6.2** | V, `validate_mapping.py` | `compute_metrics`, audit geometri & *round-trip* | `(2.46)`–`(2.55)` | 5 metrik denoising + indikator *lossless* (`U, C, O, C_clip, Coverage, Fill, MaxAE, MAE, RMSE_balik, J_spasial`) | Sesuai |
| **2.7** | `BAB_II_TINJAUAN_PUSTAKA.md` | Kerangka pemikiran, Tabel 2.2 | `(2.1)`–`(2.55)` | Mermaid + `04_kerangka.png`; 55 indeks persamaan cocok 1-ke-1 | Sesuai |
| **3.1** | K, `Dataset/` | `clean_eeg_all_epochs.npy` | — | `4.514` EEG, `3.400` EOG, `5.598` EMG (512 titik) | Sesuai (`fs` EMG & subjek `[PERLU VERIFIKASI]`) |
| **3.2.1–3.2.3** | K, V | `z_score`, `compute_alpha`, `contaminate_signal`, `load_splits` | `(2.1)`–`(2.5)` | Pairing → 10 SNR → split `80/10/10`; 0 blok `$$`; tanpa kebocoran hasil | Sesuai |
| **3.3.1–3.3.2** | V, U | `encode_mapping_png`, `decode_mapping_png`, `tesis_03_transformasi.png`, `tesis_04_invers.png` | `(2.7)`–`(2.10)`, `(2.20)`, `(2.27)`, `(2.33)` | Pipeline umum 1D→citra→1D dengan cabang cek *collision* | Sesuai |
| **3.4.1–3.4.3** | V, E1, E2, `experiments/draft/` | Tabel 3.2 (Sumbu 1) & Tabel 3.3 (Sumbu 2–4); protokol 2 tahap | `(2.8)`–`(2.32)`, `(2.53)` | Protokol penyaringan *lossless* tanpa mengumumkan pemenang | Sesuai |
| **3.5.1–3.5.3** | V | `compute_norm_scale`, `MiniDnCNNV7`, `loss_v7`, AdamW, EMA, `tesis_05`–`tesis_06` | `(2.6)`, `(2.34)`–`(2.45)` | Ringkas & tingkat tinggi (tanpa bedah per baris); tanpa ReVIN di workspace | Sesuai |
| **3.6.1–3.6.2** | V, U | Tabel 3.5 (*lossless*) & Tabel 3.6 (denoising) | `(2.29)`, `(2.46)`–`(2.55)` | Dua kelompok metrik terpisah; 0 rumus ulang | Sesuai |
| **4.1–4.2** | R, U, K, `Dataset/` | `config.json`, `lingkungan.json`, `contoh.csv`, `tesis_01`–`tesis_02` | `(2.1)`–`(2.5)` | Jawab 3.1–3.2; GPU Kaggle `[PERLU VERIFIKASI]`; substitusi `−7 dB` (`alpha=2,23872`) tepat | Sesuai |
| **4.3.1–4.3.2** | V, U | `tesis_04`, `tesis_13`, Tabel 4.6 | `(2.6)`–`(2.10)`, `(2.27)`, `(2.33)` | Jawab 3.3; payload `float32` *bit-exact*; pasca-skala `RMSE=3,56e-8` | Sesuai |
| **4.4.1–4.4.10** | V, E1, E2, U, `experiments/draft/` | `koordinat.csv`, `geometri.csv`, `audit_reproduksi.csv`, `tesis_05`–`tesis_12`, `tesis_22`–`tesis_23` | `(2.11)`–`(2.32)`, `(2.51)`–`(2.55)` | Jawab 3.4; format A–H lengkap 6 mapping, analisis 4 sumbu, 44 baris audit, penetapan kandidat lolos | Sesuai |
| **4.5.1–4.5.3** | R, U, V | `konvolusi.json`, `riwayat.csv`, `tesis_03`, `tesis_14`–`tesis_17` | `(2.6)`, `(2.34)`–`(2.45)` | Jawab 3.5 (ringkas & proporsional); `155.726` param; 36/36 EMA | Sesuai |
| **4.6.1–4.6.7** | P, R, U | `per_snr.csv`, `inferensi_lokal.csv`, `ringkasan_paper_sejenis.csv`, `tesis_18`–`tesis_21`, `tesis_24` | `(2.46)`–`(2.50)` | Jawab 3.6: EOG (`4.6.1`), EMG (`4.6.2`), per-SNR (`4.6.3`), visualisasi denoising (`4.6.4`), analisis & pembahasan (`4.6.5`), perbandingan Tabel 2.1 (`4.6.6`), dan ringkasan hasil (`4.6.7`) | Sesuai (hash lintas notebook `[PERLU VERIFIKASI]`) |

---

## 3. Hasil Audit Pemisahan Rumus, Visualisasi, dan Tautan

1. **Konsolidasi rumus simbolik (`Persamaan (2.1)`–`(2.55)`):**
   - `BAB_II_TINJAUAN_PUSTAKA.md`: `55` blok `$$` ber-`\tag{2.1}` s.d. `\tag{2.55}` (kontigu 100%) dan `55` baris cocok pada **Tabel 2.2 (Daftar Persamaan BAB II)**.
   - `BAB_III_METODOLOGI_PENELITIAN.md`: **`0` tag, `0` blok `$$`, `0` rumus inline berat**, seluruh rujukan `Persamaan (2.x)` valid tanpa duplikasi rumus.
   - `BAB_IV_HASIL_DAN_PEMBAHASAN.md`: **`0` tag, `0` blok `$$`, `0` rumus inline berat**, seluruh rujukan `Persamaan (2.x)` valid dan diarahkan pada substitusi numerik atau pengukuran aktual.
2. **Audit hasil eksperimen pribadi di BAB II dan BAB III:** `0` kebocoran angka hasil uji/validasi/collision pribadi pada BAB II maupun BAB III.
3. **Audit skrip `docs/scripts/validate_mapping.py`:** telah diperbaiki agar mendukung lokasi dataset aktual `pipeline/Dataset/EOG/linear_synthetic.npy`, dijalankan ulang dengan **kode keluar `0`**, dan menghasilkan `44` baris verifikasi *lossless* lintas 4 sumbu (`V7`, `circular`, `global`, `src`, `draft base256`, `codec_probe straight-alpha`) pada `docs/data_bab4/audit_reproduksi.csv`.
4. **Audit gambar PNG (seluruhnya ≥300 DPI) dan penomoran:**
   - `BAB_II_TINJAUAN_PUSTAKA.md`: `4` PNG (`figures/bab2/`), `Gambar 2.1–2.4`, `Tabel 2.1–2.2`, `0` tautan rusak.
   - `BAB_III_METODOLOGI_PENELITIAN.md`: `6` PNG (`figures/bab3/tesis_*.png`), `Gambar 3.1–3.6`, `Tabel 3.1–3.6`, `0` tautan rusak.
   - `BAB_IV_HASIL_DAN_PEMBAHASAN.md`: `24` PNG (`figures/bab4/tesis_*.png`), `Gambar 4.1–4.24`, `Tabel 4.1–4.23`, `0` tautan rusak.
   - `00_ANALISIS_KESELURUHAN_PENELITIAN.md`: `0` tautan rusak (setelah file ini dibuat).
5. **Koreksi yang diterapkan dalam audit ini:** (a) memisahkan struktur Subbab `2.4` menjadi `2.4.1–2.4.6` dan melengkapi kolom `Sumbu / Komponen` pada Tabel 2.2; (b) memisahkan Subbab `4.6` menjadi `4.6.1–4.6.7` (memisahkan per-SNR `4.6.3` dari visualisasi `4.6.4`); (c) memperbaiki resolusi path dataset pada `docs/scripts/validate_mapping.py` ke `pipeline/Dataset/EOG/linear_synthetic.npy` dan memverifikasi ulang kode keluar `0`; serta (d) memperbaiki rujukan audit substitusi pengali SNR `−7 dB` menjadi **Subbab 4.2.2** (`√(0,999999997 ÷ 1,000000004) × 10^(7/20) = 2,23872`).

---

## 4. Informasi yang Masih Memerlukan Verifikasi (`[PERLU VERIFIKASI]`)

1. Dokumen BAB I final, pedoman penulisan tesis institusi, dan file `.ris` bila diwajibkan.
2. Frekuensi cuplik, durasi asli EMG mentah, satuan fisik tegangan mentah sebelum Z-score, dan pemisahan identitas subjek asli di EEGdenoiseNet.
3. Tipe GPU spesifik pada sesi pelatihan Kaggle V7 serta waktu pasti/skrip asal saat `docs/data_bab4/inferensi_lokal.csv` pertama kali dibangkitkan.
4. Alasan historis terdokumentasi di balik perubahan rumus sudut Fermat (dari eksplorasi `K=8` ke sudut emas V7) serta penghentian kandidat eksplorasi/Base-256/klasifikasi byte ke tahap V7.
5. Sumber artikel primer (judul lengkap, penulis, media terbit, DOI, protokol) untuk entri bertanda `PV` di Tabel 2.1 (terutama Chuang dkk. 2022, Wang dkk. 2023 DuoCL, Yin dkk. 2023 GCTNet, Pei dkk. 2024 DTP-Net).
6. Hash sumber data bersama lintas *notebook* pembanding lokal (`experiments/paper sejenis/benchmark_paper_sejenis_denoiser.ipynb`) dan dataset V7.
7. Referensi dan varian eksternal yang **tidak ditemukan** di berkas lokal workspace (`[PERLU VERIFIKASI]`): ReHA-Net (Francis & Vadivu, `10.1038/s41598-025-28855-0`), ReVIN, Mari & Salarian (`arXiv:2201.02805`), Tsinganos dkk., Cortesi/`binvis`, kurva Peano/Moore/Snake/Zigzag/Gray-code, kuantisasi `uint16`, format *lossy* JPEG/WebP, serta grid `16×16`/`23×23`/`24×24`/`128×128`.
