# Eksperimen enam mapping dengan normalisasi

Notebook mandiri: `mini-dncnn-six-mapping-normalized.ipynb`. Tidak mengimpor
file proyek ketika dijalankan. Regenerasi dengan `python generate_notebook.py`;
uji lokal dengan `python synthetic_checks.py`. Dependensi: Python 3.10+,
NumPy, pandas, Pillow, PyTorch; nbformat hanya untuk validasi tambahan.

Default: EOG dan EMG, enam mapping, z-score, 100 epoch, seed 42, batch 256,
AdamW lr 0.002, weight decay 0.0001, cosine eta_min 0.00001, clip grad 1.
Ubah CONFIG pada notebook: `normalization` dapat `none`, `zscore`, `robust`.
`data_root` menunjuk folder induk `eog/` dan `emg/`, masing-masing berisi
`clean_eeg_all_epochs.npy` dan `linear_synthetic.npy`. File dict numpy harus
berasal dari sumber tepercaya karena memakai pickle.

## Hasil audit dan batas matematis
Generator membaca SELURUH enam notebook primer dan menginventarisasi semua
file pendukung/hasil dalam `source_audit.json`. Definisi koordinat, model,
metrik, dan loss diekstrak dari kode aktual, bukan deskripsi markdown.
Hilbert, square spiral center-out (kanan/bawah/kiri/atas), Morton dan raster
memakai 32x32. Fermat dan Vogel memakai 64x64 dan koordinat bergantung N.
Fermat mempertahankan persis theta=2*pi*8*sqrt(t), r=r_max*sqrt(t),
meskipun docstring sumber menyebut r=c*sqrt(theta). Vogel memakai konstanta
2.39996323 persis. Tidak ada penggantian oleh spiral lain.

Koordinat spiral kontinu yang dibulatkan TIDAK dijamin injektif untuk setiap
panjang. Panjang yang bertabrakan ditolak sebelum training, bukan diam-diam
direlokasi. Tidak mungkin menjanjikan inverse bit-exact pada mapping yang
menimpa sampel. Uji mencatat panjang yang ditolak. Untuk empat mapping diskret,
panjang penuh 1024 didukung; untuk spiral, kapasitas kanvas 4096 bukan jaminan
4096 koordinat unik. Panjang dataset lazim 512 diuji terpisah.

Codec sumber menaruh panjang pada piksel sentinel (square spiral [31,0],
mapping lain umumnya sudut kanan bawah; Hilbert posisi terakhir lintasan).
Sentinel dapat menimpa data pada panjang penuh. Implementasi baru mempertahankan
koordinat tetapi menyimpan panjang eksplisit di metadata, tanpa sentinel piksel.
RGBA adalah empat byte IEEE-754 little-endian, bukan citra intensitas untuk
ditampilkan. Setiap input/target benar-benar disimpan ke PNG BytesIO dan dibaca
dengan Pillow sebelum menjadi tensor. Output prediksi juga melewati PNG nyata
sebelum inverse mapping dan inverse affine.

## Protokol
Split indeks clean berurutan 80/10/10 sebelum penggabungan SNR terurut.
Pemotongan >1024 mengikuti sumber dan direkam; tidak mengasumsikan unit mikrovolt.
Statistik global per artefak hanya dari noisy train, tanpa padding, clean,
validation atau test. Satu statistik dipakai semua mapping dan target clean.
Z-score memakai mean/std populasi; robust median/IQR; skala kecil diganti 1.
Normalisasi affine float32 tidak dijanjikan bit-exact terhadap sinyal awal:
yang bit-exact adalah codec PNG terhadap nilai float32 yang dikemas.

Model residual persis sumber: Conv 2→32→64→32→1, kernel 3, GELU,
GroupNorm(8) pada dua blok tengah. Inisialisasi seed di-reset tiap run;
Total 38.049 parameter. Perbedaan AST kelas Hilbert terhadap lima sumber lain
hanya docstring; generator memverifikasi kesamaan kode setelah docstring dibuang.
generator CPU terpisah memberi permutasi batch identik lintas mapping.
Hash bobot awal dan permutasi per epoch disimpan. Determinisme lintas versi
hardware/library tidak dijamin.

Loss sumber dipertahankan dalam skala dataset: masked MSE + 0.25 rfft2
magnitude L1 berbobot sqrt(jumlah bin/jumlah aktif) + 0.05 padding MSE.
Inverse affine grid = scale*pred + center*mask: center tidak masuk padding;
residual padding tetap mendapat penalti. Ini bukan loss pada domain normalisasi.
Checkpoint dipilih hanya oleh RMSE validation skala asli; tie pertama menang.
Semua pilihan checkpoint dibekukan sebelum test pertama, tanpa seleksi test.

Cache train/val berada di RAM CPU; kanvas 64x64 membutuhkan 4x memori 32x32.
Gunakan RAM memadai; menurunkan batch mengurangi memori GPU, bukan cache CPU.

## Output dan menjalankan
Jalankan sel berurutan. Sel terakhir memulai training sesungguhnya.
Output root harus kosong agar hasil lama tidak tercampur. Tidak ada auto-resume.
Per run: `normalization.json`, `mapping.json` (koordinat lengkap),
`history.csv`, `best.pt`, `last.pt`, `selection.json`, `test_by_snr.csv`,
dan `test_snr_*_signals.npz` dengan predicted/clean/noisy skala dataset,
clean_epoch_indices dan SNR. Checkpoint/history disimpan setiap epoch dan
hasil test disimpan per SNR; interupsi menyisakan hasil yang sudah selesai.
Checkpoint last memuat optimizer, scheduler dan generator batch.
Root menyimpan konfigurasi, provenance, statistik bersama, rekap validation,
serta pilihan checkpoint beku. PNG dapat diekspor melalui argumen target
`png_grid`; PNG in-memory tetap merupakan codec PNG aktual.

Tidak ada training penuh, upload Kaggle, atau perubahan file lama oleh generator.
