# Denoising EEG: perkembangan MiniDnCNN, enam pemetaan, dan penelitian terkait

**Kesimpulan per 21 Desember 2026.** V7 mencatat hasil validasi terbaik dalam seri MiniDnCNN yang dibandingkan. V6 masih menjadi versi internal dengan bukti **uji** terbaik di antara eksperimen enam pemetaan yang dirangkum di sini. Tidak ada hasil uji V7 di folder eksperimen. Karena itu, kedua pernyataan tersebut tidak bertentangan.

- **EOG (artefak mata):** Fermat Spiral V7 memimpin validasi. Pada seed 42, keenam pemetaan V7 menghasilkan RMSE validasi global lebih rendah daripada tiga pembanding lokal. Pada data uji, Morton V6 juga mengungguli ketiga pembanding pada empat metrik.
- **EMG (artefak otot):** Vogel Spiral V7 memimpin validasi internal. DuoCL masih menghasilkan galat validasi terendah, sedangkan Vogel mencatat korelasi lebih tinggi. Pada data uji, DuoCL unggul atas seluruh pemetaan V6.
- **Implikasi:** hasil mendukung penggunaan V7 sebagai kandidat akhir, bukan klaim bahwa V7 telah mengalahkan semua metode pada kedua artefak. Perbedaan Fermat dan Vogel jauh lebih kecil daripada variasi antar-seed.

## 1. Cara membaca perbandingan

**Validasi** digunakan untuk memilih checkpoint. **Uji** mengukur kinerja setelah pemilihan tersebut. Semua tabel memisahkan keduanya. Angka pembanding berasal dari implementasi lokal, bukan nilai yang dikutip langsung dari publikasi. Hasil gabungan prediksi beberapa pemetaan tidak masuk peringkat.

| Metrik | Makna | Arah |
|---|---|---|
| RMSE | Besar kesalahan pada skala amplitudo sinyal asli | Lebih rendah |
| RRMSE_t | Kesalahan bentuk gelombang relatif terhadap norma sinyal bersih | Lebih rendah |
| RRMSE_s | Kesalahan relatif magnitudo spektrum FFT | Lebih rendah |
| CC | Korelasi setelah pemusatan; nilai tinggi tidak menjamin amplitudo tepat | Lebih tinggi |
| ΔSNR | Selisih SNR keluaran dan masukan dalam dB | Lebih tinggi |

**Dua cara menghitung RMSE.** Ringkasan V7 melaporkan rata-rata sepuluh RMSE per SNR. Sebaliknya, riwayat validasi pembanding menghitung RMSE dari seluruh sampel sekaligus. Untuk jumlah sampel yang sama di setiap SNR, RMSE global adalah `sqrt(mean(RMSE_per_SNR²))`. Hitung per model dan seed, bukan dari rata-rata beberapa seed. Misalnya, RMSE Vogel EMG untuk tiga seed adalah **0,557772** jika dirata-ratakan per SNR dan **0,564887** jika dihitung global lalu dirata-ratakan antar-seed. Keduanya berasal dari prediksi yang sama.

## 2. Dari eksperimen awal ke V6: hasil data uji

Tabel berikut merangkum enam pemetaan tunggal per keluarga. Kolom rata-rata memberi bobot sama kepada setiap pemetaan. Kolom terbaik menunjukkan minimum RMSE yang teramati, **bukan** hasil model yang dipilih sebelumnya pada validasi. Setiap keluarga bisa berbeda dalam representasi, arsitektur, dan pelatihan. Angka ini menggambarkan perkembangan eksperimen, bukan efek kausal satu komponen.

| Eksperimen | EOG rata-rata ↓ | EOG terbaik ↓ | EMG rata-rata ↓ | EMG terbaik ↓ |
|---|---:|---|---:|---|
| [CAE](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | 0,44690 | Raster 0,41458 | 0,63506 | Raster 0,59323 |
| [PatchAttention](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | 0,43224 | Raster 0,41722 | 0,61476 | Morton 0,59241 |
| [IsoUNet](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | 0,72179 | Raster 0,49447 | 0,68108 | Raster 0,62143 |
| [MiniDnCNN RGBA awal](../../experiments/draft/kaggle_mini_dncnn/) | 0,49638 | Raster 0,43627 | 0,64290 | Raster 0,59251 |
| [MiniDnCNN citra 2D](../../experiments/draft/kaggle_mini_dncnn_2d_image/) | 0,49711 | Raster 0,43627 | 0,64323 | Raster 0,59251 |
| [Max-Abs awal](../../experiments/draft/max-absnorm%20mini%20dcnn/) | 0,49194 | Raster 0,45309 | 0,70121 | Raster 0,61734 |
| [V4 topologi](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | 0,43242 | Raster 0,40944 | 0,67984 | Raster 0,59952 |
| [V5 original](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | 0,43027 | Morton 0,40534 | 0,64932 | Raster 0,58394 |
| [V5 Max-Abs, bagian 1 dan 2](../../experiments/final/) | 0,43046 | Raster 0,40610 | 0,64533 | Raster 0,58052 |
| [V6 spasial dan temporal](../../experiments/bismillah%20final/mini-dncnn-v6-6-notebooks/) | **0,37778** | **Morton 0,37524** | **0,57206** | **Raster 0,57090** |

**Poin penting dari versi lama:**

1. V5 memperbaiki RMSE rata-rata V4, terutama EMG. Pada EOG V5, RMSE Morton 0,405337 dan Raster 0,405339 praktis sama. Raster unggul pada RRMSE_t, RRMSE_s, dan CC. Ini menjelaskan mengapa [peringkat lama](PERINGKAT_RINGKAS_MAPPING_V5.md) menempatkan Raster di atas Morton jika ensemble dikeluarkan.
2. Perubahan V5 original ke V5 Max-Abs tidak menghasilkan kemenangan konsisten: rata-rata RMSE EMG membaik sedikit, tetapi EOG sedikit memburuk. Loss dan kriteria checkpoint juga berubah. Hasil tersebut tidak mengisolasi pengaruh normalisasi.
3. Dari V5 original ke V6, RMSE uji rata-rata turun sekitar **12,2% untuk EOG** dan **11,9% untuk EMG**. V6 memakai cabang spasial dan temporal, penggabungan adaptif dalam satu model serta EMA. Ini bukan ensemble antar-pemetaan.

Eksperimen Base-256, klasifikasi byte, bit-flip, dan RGBA murni juga ada dalam [inventaris eksperimen lama](ANALISIS_CSV_KAGGLE_SEMUA_MAPPING.md). PSNR citra, akurasi byte, hasil setelah sanitasi, serta RRMSE spektral berbasis PSD tidak disatukan dengan peringkat galat sinyal berbasis FFT. Ekspor ulang dan rekap per SNR bukan eksperimen independen.

## 3. Penelitian terkait: apa yang sudah dibuktikan pada data uji?

Implementasi lokal yang dibandingkan adalah **DuoCL** (Wang dkk., 2023; CNN 1D dua skala dan BiLSTM), **GCTNet** (Yin dkk., 2023; CNN dan Transformer dengan pelatihan adversarial), serta **2D-STFT-UNet** (U-Net pada magnitudo spektrogram dengan fase sinyal berderau). Nama dan atribusi mengikuti [notebook pembanding](../../experiments/paper%20sejenis/benchmark_paper_sejenis_denoiser.ipynb). Tabel memakai [rekap uji lokal](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) dan pemetaan V6 dengan RMSE terendah per artefak.

| Artefak | Model | RMSE ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ |
|---|---|---:|---:|---:|---:|
| EOG | **V6 Morton** | **0,37524** | **0,36058** | **0,24550** | **0,92735** |
| EOG | GCTNet | 0,39433 | 0,37939 | 0,25442 | 0,91890 |
| EOG | DuoCL | 0,39467 | 0,37995 | 0,26027 | 0,92025 |
| EOG | 2D-STFT-UNet | 0,43058 | 0,41899 | 0,30618 | 0,90563 |
| EMG | **DuoCL** | **0,55590** | **0,54707** | **0,36447** | **0,82883** |
| EMG | 2D-STFT-UNet | 0,55864 | 0,55034 | 0,36792 | 0,82425 |
| EMG | GCTNet | 0,56381 | 0,55585 | 0,38422 | 0,81995 |
| EMG | V6 Raster | 0,57090 | 0,56268 | 0,38757 | 0,82523 |

Pada EOG, bahkan RMSE tertinggi V6 (Square Spiral, 0,38156) lebih rendah daripada pembanding terbaik (GCTNet, 0,39433). Pada EMG, Raster V6 memiliki CC lebih tinggi daripada GCTNet dan 2D-STFT-UNet, tetapi tidak mengungguli keduanya pada tiga metrik galat. **Tabel ini tidak memuat V7 karena belum ada data uji V7.**

V6 dan V7 mencatat 155.726 parameter, dibandingkan 255.937 pada GCTNet, 358.465 pada DuoCL, dan 841.857 pada 2D-STFT-UNet. Jumlah parameter MiniDnCNN sekitar 56,6% lebih sedikit dibandingkan DuoCL. Ini bukan bukti bahwa inferensi lebih cepat atau penggunaan memori lebih rendah.

## 4. Perkembangan V5–V7 pada validasi

Untuk menyertakan V7, perbandingan berikut menggunakan riwayat **validasi** pada checkpoint terpilih masing-masing versi. Angka adalah rata-rata enam pemetaan individual, bukan prediksi gabungan. V7 menggunakan seed 42 di bagian ini. RMSE V5 tidak disertakan karena agregasinya berbeda.

| Versi | EOG t ↓ | EOG s ↓ | EOG CC ↑ | EMG t ↓ | EMG s ↓ | EMG CC ↑ |
|---|---:|---:|---:|---:|---:|---:|
| V5 original | 0,42534 | 0,28885 | 0,90038 | 0,63409 | 0,44373 | 0,77394 |
| V5 Max-Abs | 0,42623 | 0,29592 | 0,90030 | 0,63103 | 0,45596 | 0,77487 |
| V6 | 0,37210 | 0,25713 | 0,92230 | 0,55423 | 0,38146 | 0,83107 |
| **V7** | **0,36917** | **0,25196** | **0,92325** | **0,55083** | **0,37469** | **0,83303** |

Di sini t dan s adalah RRMSE temporal dan spektral. Dibandingkan V6, rata-rata RMSE per SNR V7 turun dari 0,387847 ke 0,385692 pada EOG dan dari 0,561294 ke 0,558536 pada EMG. Perbaikan relatifnya sekitar **0,56% dan 0,49%**. Keempat metrik membaik pada 12 pasangan pemetaan–artefak. Ini 48 sel perbandingan yang saling berkaitan, bukan 48 percobaan statistik independen.

V7 mempertahankan normalisasi berdasarkan standar deviasi setiap segmen berderau (`noisy_std`). Perubahan dari V6 mencakup loss STFT multiresolusi, loss turunan sinyal, seleksi checkpoint berdasarkan gabungan empat metrik, serta grid spiral EMG. V6 memilih berdasarkan RMSE validasi. Karena beberapa faktor berubah sekaligus, peningkatan tidak dapat dikaitkan hanya dengan normalisasi, grid, atau satu komponen loss.

Sumber: [validasi lintas versi](../../experiments/bismillah-final-v7/validasi_lintas_versi.csv) dan [selisih per pemetaan V7–V6](../../experiments/bismillah-final-v7/vs_v6_seed42.csv).

## 5. Enam pemetaan V7: hasil utama tiga seed

Setiap pemetaan dilatih terpisah untuk EOG dan EMG pada seed 42, 123, dan 2026. Setiap model dievaluasi pada 10 tingkat SNR (−7 sampai +2 dB). Total: **36 pelatihan dan 360 baris validasi per SNR**. RMSE di sini adalah rata-rata per SNR, lalu rata-rata ± simpangan baku sampel antar-seed. Baris diurutkan menurut RMSE per artefak.

| Artefak | Pemetaan | Grid | RMSE ± SD ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| EOG | **Fermat Spiral** | 64×64 | **0,38303 ± 0,00055** | 0,36632 | 0,25037 | 0,92429 | 11,665 |
| EOG | Vogel Spiral | 64×64 | 0,38333 ± 0,00047 | 0,36665 | 0,25057 | 0,92418 | 11,656 |
| EOG | Raster | 32×32 | 0,38629 ± 0,00133 | 0,37001 | 0,25250 | 0,92311 | 11,557 |
| EOG | Morton / Z-Order | 32×32 | 0,38634 ± 0,00145 | 0,36978 | 0,25380 | 0,92300 | 11,575 |
| EOG | Hilbert | 32×32 | 0,38797 ± 0,00015 | 0,37187 | 0,25532 | 0,92233 | 11,509 |
| EOG | Square Spiral | 32×32 | 0,38947 ± 0,00125 | 0,37348 | 0,25689 | 0,92164 | 11,469 |
| EMG | **Vogel Spiral** | 64×64 | **0,55777 ± 0,00122** | 0,54976 | 0,37241 | 0,83349 | 7,935 |
| EMG | Fermat Spiral | 64×64 | 0,55783 ± 0,00138 | 0,54979 | 0,37242 | 0,83340 | 7,935 |
| EMG | Raster | 32×32 | 0,55894 ± 0,00047 | 0,55127 | 0,37551 | 0,83272 | 7,903 |
| EMG | Morton / Z-Order | 32×32 | 0,55921 ± 0,00114 | 0,55168 | 0,37563 | 0,83259 | 7,894 |
| EMG | Square Spiral | 32×32 | 0,55988 ± 0,00150 | 0,55235 | 0,37499 | 0,83220 | 7,884 |
| EMG | Hilbert | 32×32 | 0,56002 ± 0,00127 | 0,55261 | 0,37585 | 0,83206 | 7,877 |

Setelah dirata-ratakan antar-seed, Fermat memimpin RMSE EOG dan Vogel memimpin RMSE EMG pada **10 dari 10 tingkat SNR**. Namun, pemenang berganti antar-seed: Fermat menang pada EOG untuk 42 dan 123; Vogel menang pada EMG untuk 42 dan 2026. Selisih RMSE dua teratas hanya 0,000297 untuk EOG dan 0,000062 untuk EMG. Dengan tiga seed, urutan ini belum membuktikan superioritas statistik.

Pada 360 dari 360 baris, RMSE keluaran lebih rendah daripada RMSE masukan berderau. Ini berlaku pada tingkat agregat per SNR, bukan jaminan bahwa setiap segmen membaik. Tidak ada pemetaan yang mencapai rata-rata RRMSE_t dan RRMSE_s sekaligus di bawah 0,30.

Sumber: [ringkasan V7](../../experiments/bismillah-final-v7/validasi.csv), [per seed](../../experiments/bismillah-final-v7/per_seed.csv), [per SNR](../../experiments/bismillah-final-v7/per_snr.csv).

## 6. V7 dan penelitian terkait: validasi dengan agregasi yang sama

Untuk menghindari pencampuran validasi dan uji, hasil pembanding diambil dari **epoch dengan RMSE validasi global minimum** pada masing-masing berkas `history_*.csv` di [folder benchmark](../../experiments/paper%20sejenis/benchmark_papers_outputs/). V7 memakai checkpoint terpilih pada seed 42, dengan RMSE global dihitung seperti bagian 1. Skor V7 di bawah berbeda dari bagian 5 karena **seed dan agregasi RMSE berbeda**. Angka dicantumkan sampai enam desimal agar selisih kecil terlihat.

| Artefak | Model | RMSE global ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ |
|---|---|---:|---:|---:|---:|
| EOG | V7 Fermat | **0,384075** | **0,365459** | **0,249106** | **0,924536** |
| EOG | V7 Vogel | 0,384623 | 0,366049 | 0,249342 | 0,924323 |
| EOG | V7 Morton | 0,386746 | 0,368328 | 0,252373 | 0,923450 |
| EOG | V7 Raster | 0,388044 | 0,370331 | 0,250684 | 0,923082 |
| EOG | V7 Hilbert | 0,389406 | 0,371569 | 0,254289 | 0,922407 |
| EOG | V7 Square Spiral | 0,391175 | 0,373306 | 0,255935 | 0,921672 |
| EOG | DuoCL | 0,395938 | 0,380483 | 0,262491 | 0,919787 |
| EOG | GCTNet | 0,399930 | 0,384329 | 0,256863 | 0,917107 |
| EOG | 2D-STFT-UNet | 0,436751 | 0,424385 | 0,309769 | 0,902824 |
| EMG | DuoCL | **0,557667** | **0,542221** | **0,361362** | 0,832840 |
| EMG | 2D-STFT-UNet | 0,559666 | 0,545698 | 0,367632 | 0,827916 |
| EMG | GCTNet | 0,562880 | 0,550068 | 0,377503 | 0,824281 |
| EMG | V7 Vogel | 0,564772 | 0,549497 | 0,372812 | **0,833758** |
| EMG | V7 Fermat | 0,564901 | 0,549556 | 0,372247 | 0,833649 |
| EMG | V7 Morton | 0,565452 | 0,550704 | 0,375371 | 0,833144 |
| EMG | V7 Square Spiral | 0,566196 | 0,551408 | 0,374968 | 0,832763 |
| EMG | V7 Raster | 0,566304 | 0,551476 | 0,376527 | 0,832688 |
| EMG | V7 Hilbert | 0,566939 | 0,552309 | 0,376201 | 0,832203 |

**EOG:** keenam konfigurasi V7 lebih baik secara numerik daripada ketiga pembanding pada keempat metrik validasi seed 42. RMSE global Fermat sekitar 3,0% lebih rendah daripada DuoCL.

**EMG:** ketiga pembanding memiliki RMSE global lebih rendah daripada seluruh konfigurasi V7. Vogel tertinggal 0,007105 atau sekitar **1,27%** dari DuoCL, meskipun CC-nya lebih tinggi 0,000918. Fermat dan Vogel mengungguli GCTNet pada RRMSE_t, RRMSE_s, dan CC, tetapi tidak pada RMSE. Korelasi tinggi tidak selalu berarti amplitudo hasil rekonstruksi paling akurat.

Perbandingan ini lebih sesuai daripada membandingkan RMSE validasi Vogel 0,55777 dengan RMSE **uji** DuoCL 0,55590. Kode kedua keluarga menggunakan pembagian indeks epoch bersih 80/10/10 dan magnitudo FFT. Namun, identitas berkas data lintas seluruh run tidak dibuktikan dengan hash bersama, kriteria checkpoint berbeda, dan pembanding tidak memiliki tiga seed yang sepadan. Ini perbandingan deskriptif, bukan uji signifikansi atau replikasi angka publikasi.

## 7. Apa yang dapat disimpulkan tentang pemetaan?

Raster mengurutkan sampel per baris, Morton mengikuti pola Z, Hilbert mempertahankan ketetanggaan sepanjang kurva, dan Square Spiral bergerak dari pusat ke luar. Fermat dan Vogel memakai sudut emas dengan indeks radial berbeda. Pemetaan mengubah tetangga spasial yang dilihat filter, bukan menambah informasi EEG.

Pada [audit grid](../../experiments/bismillah-final-v7/audit_grid.csv), Fermat dan Vogel mengalami 6 dan 8 tabrakan koordinat awal pada 32×32, dibandingkan nol pada 64×64. Setelah resolusi tabrakan, kedua ukuran mempertahankan 512 koordinat unik. Data ternormalisasi dalam PNG pulih tepat per bit pada sinyal audit, tetapi normalisasi balik float32 menghasilkan RMSE sekitar 7,24 × 10⁻⁹. Grid 32×32 tidak otomatis menghilangkan sampel.

V7 menggunakan batch efektif 128 dengan dua microbatch 64 pada grid besar. Karena resolusi, pembagian microbatch, dan cabang temporal juga berperan, peringkat menunjukkan kinerja **konfigurasi sistem**, bukan bukti bahwa geometri spiral saja menyebabkan peningkatan. Demikian pula, hasil V7 tidak membuktikan bahwa normalisasi merupakan penyebab tunggal.

## 8. Kesimpulan untuk laporan penelitian

> Pada validasi tiga seed, konfigurasi Fermat Spiral mencatat RMSE rata-rata terendah untuk EOG (0,38303), sedangkan Vogel Spiral mencatat nilai terendah untuk EMG (0,55777). Pada perbandingan validasi seed 42 dengan agregasi yang disamakan, seluruh konfigurasi V7 mengungguli tiga implementasi pembanding lokal untuk EOG. Untuk EMG, Vogel menghasilkan korelasi tertinggi, sedangkan DuoCL menghasilkan galat temporal, spektral, dan absolut terendah. Hasil ini menunjukkan bahwa keunggulan model bergantung pada jenis artefak dan metrik evaluasi.

**Batas akhir bukti:** hasil uji V6 dan hasil validasi V7 harus dilaporkan terpisah. Jika diperlukan hasil uji V7, gunakan 36 checkpoint terbaik yang sudah tersimpan tanpa melatih ulang atau memilih seed terbaik. Karena hasil uji versi lama sudah diketahui selama pengembangan, nyatakan keterbatasan penggunaan kembali split tersebut. Holdout baru yang independen akan memberikan bukti lebih kuat untuk generalisasi.
