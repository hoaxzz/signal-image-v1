# Analisis penelitian dan pemilihan metode acuan

## Pertanyaan dan keputusan

Bagaimana perubahan susunan 512 titik EEG menjadi citra memengaruhi kemampuan sistem memulihkan EEG dari kontaminasi mata (EOG) dan otot (EMG)? Kontribusi yang dapat dipertanggungjawabkan ialah perbandingan enam representasi pada sistem yang sama, pemeriksaan pelestarian informasi pada konversi, serta evaluasi terpisah menurut artefak, seed dan SNR. Tidak ada bukti bahwa satu algoritma pemetaan baru ditemukan atau bahwa peningkatan berasal dari normalisasi saja.

**Acuan utama: MiniDnCNN V7 varian D.** Bukti pemilihan bukan tanggal berkas. Keenam notebook mempunyai fungsi pemetaan dan model yang sama, konfigurasi terarsip, input latih/validasi yang dapat dicocokkan ke data lokal, enam riwayat per pemetaan, bobot terbaik dan terakhir, serta keluaran lengkap untuk tiga seed. [Rekap per seed](../experiments/bismillah-final-v7/per_seed.csv) dan [rincian SNR](../experiments/bismillah-final-v7/per_snr.csv) seluruhnya bertanda `val`. V6 dipertahankan sebagai pembanding yang memiliki data uji, bukan sumber hasil uji V7.

## Inventaris dan batas penelusuran

Penelusuran rekursif awal di luar Git, cache dan lingkungan paket menemukan 100 notebook, 584 berkas Python, 543 CSV, 88 JSON, 70 log, 460 PNG, 4 PDF, 7 NPY dan 198 PT. Angka ini bukan jumlah eksperimen. Salinan notebook, ekspor hasil dan pustaka ikut terhitung. Di luar `experiments/draft/sota_outputs`, pemeriksaan programatis mencakup isi 90 notebook, 34 skrip Python, 523 CSV, 88 JSON, 60 log, 37 Markdown, lima sumber TeX, satu bibliografi dan struktur 390 PNG. Pemeriksaan mendalam dipusatkan pada rantai pembentukan data, implementasi enam pemetaan dan jejak pelatihan. Tidak semua salinan pustaka atau gambar ditelaah manual.

| Kelompok dan lokasi | Peran dalam penelitian | Keputusan |
|---|---|---|
| [Konstruksi sintetis](../notebooks/syntetic-data-construction.ipynb), [Dataset](../Dataset/) | Pasangan referensi dan derau menurut SNR | Sumber hulu |
| [Kode awal](../src/), [pipeline](../pipeline/), [versi dosen](../clear%20pipeline%20dari%20dosen%20saya/), [notebook awal](../notebooks/), [keluaran awal](../outputs/) | Transformasi Hilbert, codec, demonstrasi dan pembanding awal | Bukan model akhir |
| [CAE](../experiments/kaggle_dosen_pipeline_cae/), [PatchAttention](../experiments/kaggle_patch_attention/), [IsoUNet](../experiments/kaggle_iso_unet/) | Perbandingan keluarga arsitektur pada citra | Eksperimen terpisah |
| [Arsip eksperimen](../experiments/draft/) | Plain CNN, MiniDnCNN awal, citra 2D, RGBA, Base-256, klasifikasi byte, bit-flip dan ablasi normalisasi | PSNR/BER/akurasi byte tidak menggantikan galat sinyal |
| [V4](../experiments/draft/new_1/), [V5](../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/), [Max-Abs](../experiments/final/) | Koordinat topologi, jalur spasial ganda, variasi grid dan skala | Gabungan prediksi V5 tidak digunakan. `experiments/final/v1` dan `experiments/final/v2` adalah dua bagian Max-Abs, bukan V6 dan V7. |
| [V6](../experiments/bismillah%20final/mini-dncnn-v6-6-notebooks/) | Cabang temporal, gerbang dan EMA; grid 64 hanya untuk Fermat/Vogel EOG; seleksi RMSE validasi; seed 42 | Pembanding internal |
| [V7](../experiments/bismillah-final-v7/) | Grid mengikuti geometri pada kedua artefak; akumulasi gradien, STFT multiresolusi, beda pertama, skor gabungan | Acuan BAB III |
| [Pembanding](../experiments/paper%20sejenis/benchmark_paper_sejenis_denoiser.ipynb), [baseline dataset](../experiments/draft/eegdenoisenet_paper_baselines/) | DuoCL, GCTNet, U-Net STFT, FCNN, LSTM, CNN | Implementasi lokal; metrik spektrum PSD tidak disamakan dengan magnitudo FFT |
| [Naskah lama](../experiments/draft/latex_eeg_mapping_paper/), [draf Hilbert](BAB_3_METODOLOGI_PENELITIAN_HILBERT.md) | Empat PDF lokal adalah figur arsitektur, alur, perbandingan dan SNR, bukan artikel lengkap. Figur lama memakai dua kanal. | Jangan mengambil tabel model lama sebagai V7 |

Inventaris eksperimen lama yang lebih rinci tersedia di [audit CSV](reports/ANALISIS_CSV_KAGGLE_SEMUA_MAPPING.md). Berkas contoh, pustaka wavelet dan duplikat di `experiments/draft/sota_outputs`, `checkpoints` dan folder keluaran tidak dijadikan sumber parameter V7.

## Hubungan antarsumber

| Urutan | Lokasi atau fungsi | Bukti yang digunakan |
|---|---|---|
| 1 | Notebook konstruksi, sel berjudul 2–8 | `akipss/eegdenoisenet`, tiga matriks mentah, `z_score`, `compute_alpha`, `generate_dataset`, `save_outputs` |
| 2 | `Dataset/{EOG,EMG}/clean_eeg_all_epochs.npy` dan `linear_synthetic.npy` | Referensi dan kamus sepuluh tingkat SNR. Metadata kernel menunjuk `akipss/syntetic-data-construction`. |
| 3 | [Notebook Raster](../experiments/bismillah-final-v7/mini-dncnn-v7-01-raster/mini-dncnn-v7-01-raster.ipynb), sel kode 1–2 | `get_grid_size`, `get_mapping_indices`, `_resolve_unique_coords`, `encode_mapping_png`, `rgba_to_grid`, `decode_mapping_png`, `audit_grid` |
| 4 | Sel kode 3–4 | `MiniDnCNNV7`, `MiniDnCNN`, `TemporalCNN`, `load_splits`, `compute_metrics` |
| 5 | Sel kode 5–7 | `pack_png`, `loss_v7`, `fit`, `predict`, `validation_metrics`, ringkasan, grafik |
| 6 | `results/mini_dncnn_v7_*_D_val/` di setiap folder | `config.json`, `progress.log`, `history_*.csv`, `*_best.pt`, `*_last.pt`, `detail_per_snr.csv`, `summary_per_seed.csv` |
| 7 | [Skrip rekap](../experiments/bismillah-final-v7/rekap_v7.py) dan [rekap lintas versi](../experiments/bismillah-final-v7/validasi_lintas_versi.csv) | Menggabungkan data, bukan melakukan pelatihan. Nomor eksekusi sel dipulihkan berdasarkan urutan; bukan waktu eksekusi asli. |

## Data dan pengendalian kebocoran

EEG (4.514), EOG (3.400) dan EMG (5.598) masing-masing 512 titik menurut keluaran sel pemuatan. Z-score per segmen mendahului pencampuran. Permutasi artefak tanpa pengembalian menggunakan `RandomState(42)` terpisah per jenis. Satu pasangan tetap pada sepuluh SNR. Setelah pencampuran, indeks bersih dibagi berurutan 80/10/sisa; baru kemudian tiap bagian ditumpuk menurut SNR. V7 tidak melatih model pada seluruh tingkat SNR lalu menguji tingkat SNR lain dari pasangan yang sama.

| Artefak | Bentuk bersih lokal | Indeks latih / validasi / cadangan uji (batas kanan eksklusif) | SHA-256 gabungan input dan target latih lalu validasi, float32 |
|---|---|---|---|
| EOG | 3.400 × 512 | [0,2720), [2720,3060), [3060,3400) | `2f1e55d8d2c99c49c49264bd58fa79251f91716e1758fb059e465282e846fba1` |
| EMG | 4.514 × 512 | [0,3611), [3611,4062), [4062,4514) | `ea6abacecf266a3c315ccd52903ed9f0a0eff0b7c1d32b113d1305e471715dda` |

Hash lokal cocok dengan jejak Kaggle. Tidak ditemukan baris bersih identik secara byte atau residu identik pada 0 dB antarbagian dalam masing-masing tugas. Ini bukan bukti pemisahan subjek. **Seluruh 3.400 referensi EOG identik dengan 3.400 baris pertama EMG**, yang termasuk pelatihan EMG. Model dilatih terpisah; kedua tugas bukan dua kohor independen. Penggabungan data atau transfer bobot memerlukan pembagian ulang berdasarkan identitas sumber. Artefak mentah dan identitas subjek tidak tersedia untuk memeriksa kesamaan fisiologis atau tumpang tindih rekaman.

## Konfigurasi yang dipertahankan

- Sesudah pencampuran, `noisy_std` membagi masukan dengan simpangan bakunya tanpa mengurangi rata-rata. Target tetap pada skala EEG terstandardisasi. Denormalisasi bukan pemulihan mikrovolt rekaman awal.
- Raster, Morton, Hilbert dan Square Spiral: 32×32; Fermat dan Vogel: 64×64. PNG memuat byte float32, bukan citra intensitas EEG. Model membentuk ulang kisi dari vektor aktif, masker dan tiga koordinat topologi. Dua cabang dengan gerbang, 155.726 parameter; tidak ada ensemble antar-pemetaan.
- EOG/EMG: AdamW, laju awal sasaran 0,001/0,0009; pemanasan 3/4 epoch; batas 100/120; dropout 0/0,05; peluruhan bobot 0,0002/0,0001. Kesabaran 20; batch efektif 128. Seed 42, 123, 2026. Bobot enam komponen loss dan pemilihan model dijabarkan dalam BAB III.
- 36 pelatihan, 360 baris per SNR, 72 checkpoint. Seleksi memakai validasi, bukan uji. Evaluasi final pada data uji V7 belum terarsip. Hasil kinerja berada di [analisis hasil](reports/ANALISIS_AKHIR_EEG_VERSI_LAMA_V7_DAN_PENELITIAN_TERKAIT.md), bukan BAB III.

## Ketidaksesuaian dan batas verifikasi

1. Catatan sel EMG menyebut 1.024 titik, `EEG_c_512` dan 512 Hz. Kode memakai `EEG_c` yang sama, tanpa resampling. Berkas nyata dan pemeriksaan V7 mensyaratkan 512 titik. Frekuensi serta durasi EMG mentah **[PERLU VERIFIKASI]**; jangan menyamakan jumlah titik dan Hz.
2. Pernyataan lama tentang Max-Abs hanya sesuai eksperimen tertentu. Ada dua operasi skala pada V7, bukan satu. Satuan fisik asli **[PERLU VERIFIKASI]**.
3. Ukuran kisi dan microbatch berbeda. RMSE per kelompok dihitung sebelum gradien diakumulasi, sehingga pembaruan bukan padanan matematis persis dari batch penuh. Efek geometris murni tidak terisolasi.
4. Identitas subjek, urutan rekaman, kondisi akuisisi, penyaringan sebelum distribusi data dan versi pasti arsip mentah **[PERLU VERIFIKASI]**. Referensi Zhang dkk. berasal dari [bibliografi lokal](../experiments/draft/latex_eeg_mapping_paper/references.bib), bukan verifikasi langsung artikel lengkap.
5. Penyimpanan PNG tepat pada payload ternormalisasi. Perkalian balik float32 dapat menimbulkan pembulatan. Perubahan keluaran oleh model bukan galat codec.
