# Validasi metodologi MiniDnCNN V7

**Objek:** [naskah BAB III](BAB_III_METODOLOGI_PENELITIAN.md). Pemeriksaan menggunakan data dan bobot yang sudah tersedia, tanpa optimisasi ulang. “Sesuai” berarti konsisten dengan implementasi dan artefak yang disebutkan, bukan sertifikasi klinis atau validasi eksternal.

## Sumber dan jejak pemeriksaan

- **K** — [konstruksi sinyal](../notebooks/syntetic-data-construction.ipynb); nomor mengikuti judul sel di notebook.
- **D** — [data EOG](../Dataset/EOG/) dan [data EMG](../Dataset/EMG/), masing-masing `clean_eeg_all_epochs.npy` dan `linear_synthetic.npy`.
- **V** — [enam notebook V7](../experiments/bismillah-final-v7/), contoh [Raster](../experiments/bismillah-final-v7/mini-dncnn-v7-01-raster/mini-dncnn-v7-01-raster.ipynb). Nomor adalah urutan sel kode mulai dari satu. Definisi fungsi dan kelas dibandingkan dengan pohon sintaks; hanya satu himpunan definisi ditemukan. Setiap notebook memakai nama pemetaan berbeda.
- **R** — `results/mini_dncnn_v7_*_D_val/` di enam folder V7, [per seed](../experiments/bismillah-final-v7/per_seed.csv), [per SNR](../experiments/bismillah-final-v7/per_snr.csv) dan [audit kisi](../experiments/bismillah-final-v7/audit_grid.csv).
- **G** — [pembuat gambar](scripts/generate_mapping_figures.py). Menjalankan `python docs/scripts/generate_mapping_figures.py` dari akar proyek tidak menjalankan sel pelatihan. Dependensi: Python, NumPy, Matplotlib, Pillow, enam notebook dan data lokal tepercaya. Program memuat kamus NPY yang menggunakan pickle; jangan mengganti sumber dengan berkas yang tidak dipercaya.

| Subbab | File Sumber | Fungsi/Cell | Status | Catatan |
|---|---|---|---|---|
| 3.1 | K, V, R | K 2–8; V 1–7 | Sesuai | Campuran sudah disimpan ketika pembagian dijalankan. Tidak ada evaluasi uji dalam alur pelaporan V7. |
| 3.2 | K, D | K 3, 7, 8, 10–11 | Sebagian | Dimensi terverifikasi. Frekuensi EEG/EOG mengikuti keterangan konstruksi, bukan pengukuran ulang. Frekuensi dan durasi EMG [PERLU VERIFIKASI]. |
| 3.3.1 | K, D | `z_score` | Sesuai | Rata-rata dan simpangan baku per baris, penyebut satu untuk simpangan baku nol. Tidak ditemukan resampling dalam jalur ini. |
| 3.3.2 | K, D | `compute_alpha`, `contaminate_signal`, `generate_dataset` | Sesuai | Persamaan 3.2–3.3 menggunakan daya per pasangan, bukan faktor global. Artefak dipermutasi sekali per tugas sebelum iterasi SNR. |
| 3.3.3 | V, D, R | `load_splits`, `fit`, `progress.log` | Sesuai pada tingkat segmen | Jumlah indeks dan 10 variasi per indeks cocok. Identitas subjek [PERLU VERIFIKASI]. |
| 3.3.4 | V | `compute_norm_scale`, `pack_png`, `fit`, `predict` | Sesuai | `noisy_std`, ambang 10⁻⁶. Target tetap terstandardisasi; skala campuran dikembalikan sebelum loss dan metrik. |
| 3.4.1–2 | V, G | `get_grid_size`, `encode_mapping_png`, `rgba_to_grid` | Sesuai | 512 titik, dua metadata, 510 atau 3.582 slot nol. Masker dan tiga kanal posisi dibentuk kembali di model. |
| 3.4.3 | V, G | `get_mapping_indices`: `raster` | Sesuai | Baris hasil bagi, kolom sisa pembagian. |
| 3.4.4 | V, G | `morton` | Sesuai | Bit ganjil untuk baris, genap untuk kolom, dihitung dari bit berbobot satu. |
| 3.4.5 | V, G | `_hilbert_d2xy`, `_hilbert_rot` | Sesuai | Urutan hasil akhir adalah baris Y lalu kolom X; orientasi awal bergantung pada orde kisi. |
| 3.4.6 | V, G | `square_spiral` | Sesuai | Awal (15,15) pada sisi 32; kanan, bawah, kiri, atas. |
| 3.4.7 | V, G | `fermat_spiral`, `_resolve_unique_coords` | Sesuai | Radius nol untuk k=0; penyebut N−1. |
| 3.4.8 | V, G | `vogel_spiral`, `_resolve_unique_coords` | Sesuai | Pergeseran 0,5 hanya pada indeks radial, bukan sudut. |
| 3.4.9 | V, R, G | `audit_grid`, `coords` | Sesuai | Perbedaan ukuran dan kepadatan dinyatakan sebagai faktor perancu. |
| 3.4.10 | V, G | `decode_mapping_png`, `MiniDnCNNV7.forward` | Sesuai | Pemeriksaan byte dan toleransi dipisahkan. Invers keluaran spasial dilakukan dengan indeks linear, tanpa PNG keluaran kedua. |
| 3.5 | V, R | Sel 3, `*_best.pt` | Sesuai | 36 bobot terbaik dimuat ketat pada CPU. Masukan nol menghasilkan nilai hingga; model tidak dilatih. |
| 3.6 | V, R | `loss_v7`, `validation_metrics`, `fit`, `config.json` | Sesuai | Enam komponen loss berbeda dari empat komponen pemilihan model. EMA atau bobot langsung dipilih dari validasi. |
| 3.7 | V, R | Sel 6, `history_*.csv` | Sesuai | 6 × 2 × 3 pelatihan. Epoch terpilih cocok dengan minimum `val_score` dalam 36 riwayat. |
| 3.8 | V, R | `compute_metrics`, `compute_metrics_torch`, sel 6 | Sesuai | Magnitudo rFFT 257 bin, bukan PSD. ΔSNR menggunakan SNR masukan aktual. Mean per SNR, SD sampel antar-seed. |

## Pemeriksaan numerik

1. **Data.** Matriks bersih EOG 3.400×512 dan EMG 4.514×512. Pada 10 tingkat, deviasi maksimum SNR aktual dari target di bawah 0,000006 dB. Ukuran pasangan dasar latih/validasi/cadangan adalah 2.720/340/340 dan 3.611/451/452. SHA-256 lokal atas gabungan latih dan validasi cocok dengan ketiga catatan per artefak pada semua log V7. Nilai lengkap tersedia di [analisis](ANALISIS_PENELITIAN.md).
2. **Pemisahan.** Tidak ada persilangan baris referensi identik secara byte atau residu campuran 0 dB identik antarbagian dalam setiap tugas. Seluruh referensi EOG juga ada di awal data EMG. Kedua model dipisahkan. Tidak ada dasar untuk mengklaim pemisahan subjek atau independensi antar-tugas.
3. **Koordinat.** Tiga puluh baris contoh Tabel 3.4–3.9 diperiksa terhadap keluaran fungsi. Seluruh 16 indeks setiap ilustrasi dan seluruh alamat setiap kisi aktual membentuk permutasi tanpa duplikasi atau alamat di luar batas. Ilustrasi 4×4 tidak digunakan untuk menyimpan metadata. Fermat dan Vogel menghasilkan susunan diskret yang sama pada ilustrasi ini; pada 64×64 indeks 1 berada di (32,31) dan (33,30).
4. **Tabrakan.** Sebelum koreksi, pada sisi 32 terdapat 6 alamat berlebih pada Fermat dan 8 pada Vogel. Pada sisi 64 keduanya nol. Seluruh uji menyisakan 512 posisi aktif berbeda. Jumlah pasangan bertetangga melalui sisi dari 511 transisi waktu pada ukuran eksperimen: Raster 496, Morton 256, Hilbert 511, Square Spiral 511, Fermat 1 dan Vogel 0. Ini sifat koordinat, bukan peringkat denoising.
5. **Codec.** Pengujian tambahan memakai segmen latih pertama EEG–EOG 0 dB untuk enam metode pada kedua ukuran. Deret ternormalisasi kembali sama per byte. Setelah pemulihan skala, uji `atol=1e-6`, `rtol=2e-6` lulus. Pada sinyal audit sintetis notebook, RMSE sekitar 7,24 × 10⁻⁹ dan galat maksimum sekitar 1,19 × 10⁻⁷; `Bit_Exact_Recovery=False`. Nilai ini bukan galat denoising.
6. **Dimensi.** Uji maju 2×512 menghasilkan 2×512 untuk enam pemetaan. Jumlah parameter: spasial 142.663, temporal 12.694, gerbang 369, total 155.726. Parameter tidak dihitung dua kali untuk EMA. Pemeriksaan bobot tidak mengukur kinerja pada cadangan uji.
7. **Metrik.** Pada sepuluh segmen latih pertama tiap tugas dengan campuran −3 dB, kelima keluaran NumPy dan PyTorch sesuai dalam toleransi absolut 10⁻⁵. Loss kedua tugas menghasilkan nilai hingga. Seluruh ringkasan V7 diperiksa terhadap detail 10 SNR dan semua baris teridentifikasi sebagai validasi.
8. **Dokumen.** Dua diagram Mermaid dan 12 PNG dengan latar putih pada 320 DPI. Tabel 3.1–3.13, Gambar 3.1–3.12 dan Persamaan 3.1–3.26 berurutan. Gambar 3.4–3.9 memuat ilustrasi dan kisi sebenarnya dalam satu berkas. Gambar 3.10 menggunakan tata letak 2×3. Tidak ada peringkat kinerja di BAB III. Untuk Word, PNG dapat digunakan sebagai pengganti diagram Mermaid, bukan sebagai gambar tambahan dengan nomor baru.

## Batas bukti

Nama sumber EEGdenoiseNet dan entri Zhang dkk. (2021) mengikuti [bibliografi lokal](../experiments/draft/latex_eeg_mapping_paper/references.bib). Empat PDF proyek adalah ilustrasi draf lama. Tidak ada verifikasi terhadap naskah jurnal lengkap melalui PDF tersebut. Berkas mentah sebelum standardisasi, satuan alat, frekuensi EMG, ID subjek dan asal potongan rekaman **[PERLU VERIFIKASI]**. Nilai kembali ke skala referensi terstandardisasi, bukan mikrovolt. Pemeriksaan konsistensi data dan kode tidak menggantikan evaluasi independen.
