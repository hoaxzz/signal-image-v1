# Indeks Eksperimen Riset EEG Denoising

Seluruh eksperimen yang dikerjakan pada penelitian ini dikumpulkan dalam satu folder `experiments/`. Tabel di bawah memisahkan **eksperimen yang menjadi bahan laporan/tesis** dari **arsip eksplorasi awal (draft)**.

---

## 1. Eksperimen Utama & Pembanding (Untuk Laporan / Tesis)

| Folder | Isi | Peran di Laporan |
|---|---|---|
| [`bismillah-final-v7/`](bismillah-final-v7/) | MiniDnCNN V7 (6 mapping, 3 seed, loss 6 komponen, `rekap_v7.py`, CSV validasi & `audit_grid.csv`) | **Acuan utama** (evaluasi & analisis utama Bab IV) |
| [`bismillah-final-v7-enh/`](bismillah-final-v7-enh/) | MiniDnCNN V7-ENH (`asinh` + `MaskedConv2d`, 6 mapping; hasil Raster & Morton sudah ada + `kaggle_pull/`) | Iterasi lanjutan / enhancement V7 |
| [`bismillah-final-v8-enh/`](bismillah-final-v8-enh/) | MiniDnCNN V8-ENH (Raster) | Iterasi eksperimen terbaru |
| [`bismillah final/`](bismillah%20final/) | MiniDnCNN V6 (6 notebook & hasil) | Pembanding historis lintas versi (V6 vs V7) |
| [`final/`](final/) | Max-Abs Joint (`v1`, `v2`, `versi1`) | Pembanding historis lintas versi (Max-Abs vs V7) |
| [`paper sejenis/`](paper%20sejenis/) | Benchmark 2D SOTA: DuoCL, GCTNet, 2D-STFT-UNet | Pembanding eksternal (model paper sejenis) |
| [`kaggle_dosen_pipeline_cae/`](kaggle_dosen_pipeline_cae/) | Pipeline Dosen CAE & Hilbert UNet (6 mapping) | Perbandingan keluarga arsitektur (CAE / Hilbert UNet) |
| [`kaggle_iso_unet/`](kaggle_iso_unet/) | Iso-UNet (6 mapping) | Perbandingan keluarga arsitektur (Iso-UNet) |
| [`kaggle_patch_attention/`](kaggle_patch_attention/) | Patch Attention (6 mapping) | Perbandingan keluarga arsitektur (Patch Attention) |

---

## 2. Eksplorasi Awal & Draft (Referensi / Arsip)

| Folder | Isi | Keterangan |
|---|---|---|
| [`draft/`](draft/) | Eksperimen awal (`kaggle_mini_dncnn`, `kaggle_base256_rgba_dncnn`, `kaggle_byteclf_*`, `kaggle_pure_rgba_dncnn`, ablasi normalisasi, V4–V5, `eegdenoisenet_paper_baselines`, `latex_eeg_mapping_paper`) | Arsip eksplorasi, ablasi, dan pembanding historis (termasuk V5 yang dibaca oleh `rekap_v7.py`) |

---

## Catatan Teknis

- Skrip `bismillah-final-v7/rekap_v7.py` mengakses `bismillah final/`, `final/`, dan `draft/` melalui `root.parent`, sehingga tetap berjalan normal selama seluruh folder ini berada berdampingan di dalam `experiments/`.
- Untuk peta hasil analisis lintas versi dan tabel lengkap, lihat [`../docs/reports/`](../docs/reports/).
