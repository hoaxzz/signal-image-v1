# Riset Restorasi Sinyal EEG Berbasis Transformasi Spasial 1D-ke-2D & IEEE 754 Bit-Packing

Repositori ini memuat metodologi, eksperimen komparasi representasi 1D-ke-2D (Raster, Morton, Hilbert, Square Spiral, Fermat Spiral, Vogel Spiral), serta implementasi **Transformasi Sinyal EEG 1D ke Citra 2D Lossless berbasis Bit-Packing IEEE 754 (`float32` ↔ `RGBA PNG`)** dan model *denoising* (MiniDnCNN V6/V7/V7-ENH/V8-ENH, 2D Hilbert Res-UNet + Self-Attention, CAE, Iso-UNet, Patch Attention, dan benchmark paper sejenis).

---

## Struktur Direktori Workspace

```text
D:\Tsaqib\
├── README.md                                  # Dokumentasi struktur folder & peta workspace
├── .gitignore / .gitattributes                # Konfigurasi Git
│
├── experiments/                               # [SEMUA EKSPERIMEN] Acuan laporan, pembanding & arsip draft
│   ├── README.md                              # Indeks pemisahan eksperimen laporan vs draft
│   ├── bismillah-final-v7/                    # [ACUAN UTAMA] MiniDnCNN V7 (6 mapping, 3 seed, rekap_v7.py)
│   ├── bismillah-final-v7-enh/                # Iterasi V7-ENH (asinh + MaskedConv2d, + kaggle_pull/)
│   ├── bismillah-final-v8-enh/                # Iterasi terbaru V8-ENH
│   ├── bismillah final/                       # Pembanding historis MiniDnCNN V6 (6 notebook & hasil)
│   ├── final/                                 # Pembanding historis Max-Abs Joint (v1, v2, versi1)
│   ├── paper sejenis/                         # Benchmark paper sejenis (DuoCL, GCTNet, 2D-STFT-UNet)
│   ├── kaggle_dosen_pipeline_cae/             # Perbandingan arsitektur CAE & Hilbert UNet (6 mapping)
│   ├── kaggle_iso_unet/                       # Perbandingan arsitektur Iso-UNet (6 mapping)
│   ├── kaggle_patch_attention/                # Perbandingan arsitektur Patch Attention (6 mapping)
│   └── draft/                                 # Arsip eksplorasi awal, ablasi, V4–V5, & draft LaTeX
│
├── docs/                                      # Bab tesis (II, III, IV), analisis, figur, & data_bab4/
│   ├── reports/                               # Laporan rekap lintas versi, tabel hasil, & peringkat Kaggle
│   ├── figures/                               # Gambar metodologi, hasil (bab2/bab3/bab4), & diagram inferensi
│   ├── data_bab4/                             # Data CSV/JSON pendukung Bab IV
│   └── scripts/                               # Skrip generate figur & validasi mapping (generate_*.py)
│
├── src/                                       # Modul Python inti (codec Hilbert PNG, denoiser, benchmark)
├── scripts/                                   # Skrip utilitas generator notebook (EEGdenoiseNet baselines)
├── notebooks/                                 # Notebook eksperimen & benchmark representasi lokal awal
├── pipeline/                                  # Salinan pipeline Hilbert denoising terbaru (+ notebook)
├── clear pipeline dari dosen saya/            # Snapshot referensi asli dari dosen (di-gitignore)
│
├── Dataset/                                   # Dataset EEG semi-sintetis (EOG & EMG)
├── checkpoints/                               # Bobot model terlatih lokal (EOG & EMG Hilbert Res-UNet)
├── outputs/                                   # Keluaran benchmark representasi awal
├── kaggle_6_mappings_cache/                   # Cache 6 mapping EEG untuk Kaggle + lossless_audit
└── archive/                                   # Skrip migrasi sekali pakai (_audit_iv.py, _migrate_iv.py) & scratch
```

---

## Catatan Tata Letak

- Seluruh folder eksperimen telah dikumpulkan di dalam [`experiments/`](experiments/) (lihat [`experiments/README.md`](experiments/README.md) untuk daftar mana yang menjadi bahan utama laporan vs arsip draft).
- Jalur di [`docs/scripts/generate_mapping_figures.py`](docs/scripts/generate_mapping_figures.py), [`scripts/create_eegdenoisenet_benchmark_notebook.py`](scripts/create_eegdenoisenet_benchmark_notebook.py), serta seluruh tautan Markdown di `docs/` dan `docs/reports/` telah diperbarui ke `experiments/...`.
- `experiments/bismillah-final-v7/rekap_v7.py` mengakses folder saudaranya via `root.parent`, sehingga tetap berfungsi tanpa perubahan.
- Folder kosong dan duplikat identik (`dosen_pipeline_cae_outputs/`, `pure_image_base256_outputs/`, `kernel_output/`, `kernel_output_full/`, log duplikat, dan salinan `BAB_3_...md` di root) telah dibersihkan.
