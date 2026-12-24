# Analisis hasil denoising EEG: enam pemetaan, dua artefak, dan audit CSV lokal

**Kesimpulan:** untuk satu pemetaan yang harus melampaui tiga target internal sekaligus pada EOG dan EMG, pilih **Raster v5**. Untuk EOG saja, **ensemble Raster + Morton + Hilbert** lebih baik daripada setiap pemetaan tunggal pada ketiga metrik. Ini bukti kegunaan membandingkan enam representasi, bukan bukti bahwa semuanya menang atau bahwa sebuah paper eksternal telah dikalahkan.

## Peringkat v5: terbaik sampai terendah

Urutan per artefak: jumlah target yang lolos (terbanyak dahulu), lalu RRMSE temporal terkecil, RRMSE spektral terkecil, lalu CC terbesar. Ensemble menggabungkan beberapa model; bukan mapping tunggal. [CSV sumber](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv).

### EOG

| Posisi | Konfigurasi | Target lolos | RRMSE temporal | RRMSE spektral | CC |
|---:|---|---:|---:|---:|---:|
| 1 | Ensemble Top-3 (Raster+Morton+Hilbert) | 3/3 | 0.3644 | 0.2443 | 0.9252 |
| 2 | Ensemble All-6 (Weighted) | 3/3 | 0.3646 | 0.2467 | 0.9249 |
| 3 | Raster | 3/3 | 0.3886 | 0.2600 | 0.9165 |
| 4 | Morton / Z-Order | 3/3 | 0.3905 | 0.2612 | 0.9159 |
| 5 | Hilbert | 0/3 | 0.4108 | 0.2718 | 0.9074 |
| 6 | Vogel / Golden Spiral | 0/3 | 0.4223 | 0.2897 | 0.9019 |
| 7 | Fermat Spiral | 0/3 | 0.4249 | 0.2908 | 0.9006 |
| 8 | Square Spiral | 0/3 | 0.4536 | 0.3011 | 0.8883 |

### EMG

| Posisi | Konfigurasi | Target lolos | RRMSE temporal | RRMSE spektral | CC |
|---:|---|---:|---:|---:|---:|
| 1 | Raster | 3/3 | 0.5750 | 0.3839 | 0.8181 |
| 2 | Ensemble Top-3 (Raster+Morton+Hilbert) | 2/3 | 0.5693 | 0.3916 | 0.8211 |
| 3 | Ensemble All-6 (Weighted) | 2/3 | 0.5747 | 0.4012 | 0.8180 |
| 4 | Morton / Z-Order | 1/3 | 0.5938 | 0.4035 | 0.8054 |
| 5 | Hilbert | 0/3 | 0.6052 | 0.4068 | 0.7982 |
| 6 | Square Spiral | 0/3 | 0.6162 | 0.4090 | 0.7941 |
| 7 | Fermat Spiral | 0/3 | 0.7358 | 0.5532 | 0.6890 |
| 8 | Vogel / Golden Spiral | 0/3 | 0.7367 | 0.5539 | 0.6887 |

## Cara membaca benchmark

- **RRMSE temporal** mengukur besar kesalahan bentuk gelombang relatif terhadap energi referensi; lebih kecil lebih baik. **CC** mengukur kesesuaian bentuk setelah pemusatan; CC tinggi tidak menjamin amplitudo benar.
- **RRMSE spektral** mengukur selisih representasi frekuensi. Run mapping berbasis magnitudo FFT tidak boleh dirangking bersama baseline berkepala `RRMSE_s_PSD`: PSD memberi bobot berbeda pada komponen spektrum. Periksa juga normalisasi, panjang epoch, split, dan reduksi antar-sampel.
- Angka utama adalah rata-rata lintas SNR input −7 sampai +2 dB, bukan syarat menang pada setiap SNR. RMSE absolut, SNR keluaran dan ΔSNR membantu interpretasi; PSNR citra, BER byte dan akurasi byte bukan pengganti metrik sinyal.
- Ambang internal dari [rekap pembanding](TABEL_HASIL_KESELURUHAN_RISET.md): EOG **t < 0.4002, s < 0.2707, CC > 0.9110**; EMG **t < 0.5841, s < 0.3856, CC > 0.8038**. Ini kombinasi nilai terbaik beberapa konfigurasi sebelumnya, bukan satu model eksternal. Perhitungan lolos menggunakan presisi penuh sebelum pembulatan.

## Apa yang berubah dari v4 ke v5?

Pada Raster, v4 sudah melewati 3/3 target EOG tetapi hanya CC pada EMG. Dari v4 ke v5, RRMSEₜ EMG turun **0.5907 → 0.5750**, RRMSEₛ turun **0.3874 → 0.3839**, CC naik **0.8105 → 0.8181**. Pada EOG ada kompromi: RRMSEₜ dan CC membaik, tetapi RRMSEₛ sedikit naik **0.2580 → 0.2600**. Karena itu “v5 lebih baik di semua metrik” tidak tepat. Margin kemenangan spektral EMG hanya sekitar **0.0017**; tanpa beberapa seed dan interval ketidakpastian, ini kemenangan numerik.

## Mengapa pilihan mapping berpengaruh?

Pemetaan menentukan sampel waktu mana yang menjadi tetangga piksel. Jika codec dapat dibalik, pemetaan tidak menciptakan informasi EEG baru; yang berubah adalah pola lokal yang mudah dipelajari kernel konvolusi. Berikut interpretasi yang konsisten dengan hasil, **bukan atribusi kausal**:

- **Raster:** urutan waktu menjadi segmen horizontal teratur; filter yang sama dapat digunakan di banyak posisi. Batas baris memutus sebagian tetangga temporal, tetapi Raster tetap menang pada ketiga metrik untuk kedua artefak di antara pemetaan tunggal v5.
- **Morton/Z-order:** pengelompokan dalam blok multiskala cocok untuk operasi berbasis patch. Hasil EOG v5 dekat dengan Raster dan lolos 3/3, tetapi pada EMG hanya CC yang lolos. Struktur blok saja tidak cukup menjamin mutu spektral.
- **Hilbert:** sampel berurutan tetap bertetangga sepanjang kurva, tetapi orientasi lokal berputar. Hilbert bukan pemenang tunggal v5; kehadirannya dalam ensemble terbaik konsisten dengan kesalahan yang saling melengkapi. Untuk membuktikan kontribusinya, bandingkan ensemble dua anggota melawan tiga dengan bobot ditentukan di validasi.
- **Square Spiral:** lintasan kontinu berbelok di sudut; filter lokal menghadapi arah dan posisi yang berubah. Kontinuitas tidak mencegah skor EOG v5 terendah pada ketiga metrik di antara enam mapping tunggal.
- **Fermat dan Vogel:** distribusi radial menyediakan geometri sampling alternatif, tetapi kedekatan piksel tidak identik dengan kedekatan waktu. Pada v5 keduanya memakai grid 64×64 untuk EOG dan 32×32 untuk EMG. Keduanya tertinggal pada EMG walau grid diperkecil. Jangan menyimpulkan ukuran grid adalah penyebab tunggal: grid, representasi dan pelatihan perlu diuji terpisah.

**Apa manfaat enam mapping secara kolektif?** Pada EOG, ensemble Top-3 memberi CC **0.9252**, dibanding **0.9165** untuk Raster. Menambah hingga enam anggota tidak otomatis membantu: CC All-6 adalah **0.9249**. Pada EMG, Top-3 memperbaiki CC dan RRMSEₜ relatif terhadap Raster, tetapi RRMSEₛ memburuk **0.3839 → 0.3916**. Pemilihan model sebaiknya mengikuti tujuan: morfologi temporal, detail spektral, atau kelulusan ketiganya.

## Apa yang bisa dan tidak bisa disimpulkan lintas keluarga

Seri Mini-DnCNN, HilbertCAE, PatchAttention dan IsoUNet membandingkan interaksi arsitektur dan mapping. Raster sering memimpin, tetapi PatchAttention EMG menunjukkan Morton dapat lebih cocok untuk model patch. Run normalisasi, loss citra, Base-256, byte-classifier, dan pure RGBA mengubah representasi atau fungsi objektif; perlakukan sebagai ablation, bukan ulangan statistik model v5. Pada pure RGBA, membaiknya PSNR byte belum tentu memperbaiki sinyal hasil decode: bedakan nilai mentah, nilai tersanitasi, dan subset valid saja. Untuk IsoUNet, cek status divergensi/NaN sebelum menafsirkan angka checkpoint terbaik.

Baseline EEGDenoiseNet lokal dan folder benchmark paper adalah pembanding implementasi lokal, bukan angka publikasi terverifikasi. Untuk klaim publikasi, samakan definisi spektral, sumber epoch bersih, split bebas kebocoran, level SNR, dan protokol pemilihan checkpoint/ensemble. Bekukan pilihan pada validasi lalu evaluasi pada test; laporkan variasi antar-seed dan interval selisih berpasangan, idealnya di-resample menurut epoch bersih/subjek, bukan sepuluh versi SNR dari sumber yang sama sebagai sampel independen.

## Audit fisik dan cakupan sumber

Dibaca dari seluruh pohon workspace, termasuk file yang diabaikan Git: **411 CSV**, **334 isi unik** menurut SHA-256. Ada 77 salinan identik setelah kemunculan pertama. File berbeda byte belum tentu run independen: rekap per-SNR, ringkasan, tabel naskah dan ekspor ulang dapat berasal dari prediksi yang sama. Keberadaan lokal bukan bukti semua file dihasilkan Kaggle; khususnya bobot pustaka dan tabel codec bukan hasil test.

| Keluarga/folder | CSV | Isi |
|---|---:|---|
| `experiments/draft/eegdenoisenet_paper_baselines` | 30 | uji per SNR: 3, ringkasan/komparasi: 3, history/validasi: 24 |
| `experiments/draft/kaggle_base256_rgba_dncnn` | 6 | uji per SNR: 3, history/validasi: 2, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_bitflip_rgba_dncnn` | 4 | uji per SNR: 2, history/validasi: 1, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_byteclf_cae` | 4 | uji per SNR: 2, history/validasi: 1, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_byteclf_unet` | 4 | uji per SNR: 2, history/validasi: 1, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_byteclf_unet_emg` | 4 | uji per SNR: 2, history/validasi: 1, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_mini_dncnn` | 50 | uji per SNR: 26, history/validasi: 16, ringkasan/komparasi: 8 |
| `experiments/draft/kaggle_mini_dncnn_2d_image` | 36 | uji per SNR: 18, history/validasi: 12, ringkasan/komparasi: 6 |
| `experiments/draft/kaggle_mini_dncnn_normalization_ablation` | 25 | history/validasi: 12, uji per SNR: 12, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_plain_2d_cnn` | 1 | uji per SNR: 1 |
| `experiments/draft/kaggle_pure_image_base256` | 14 | uji per SNR: 7, history/validasi: 6, ringkasan/komparasi: 1 |
| `experiments/draft/kaggle_pure_rgba_dncnn` | 18 | uji per SNR: 9, history/validasi: 6, ringkasan/komparasi: 3 |
| `experiments/draft/latex_eeg_mapping_paper` | 20 | uji per SNR: 12, ringkasan/komparasi: 8 |
| `experiments/draft/max-absnorm mini dcnn` | 26 | uji per SNR: 13, history/validasi: 12, ringkasan/komparasi: 1 |
| `experiments/draft/mini_dncnn_dualpath_6mappings_v5_final` | 26 | uji per SNR: 13, history/validasi: 12, ringkasan/komparasi: 1 |
| `experiments/draft/new_1` | 26 | uji per SNR: 13, history/validasi: 12, ringkasan/komparasi: 1 |
| `experiments/draft/sota_outputs` | 20 | sinyal contoh: 10, bobot pustaka: 10 |
| `experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results` | 6 | uji per SNR: 3, history/validasi: 2, ringkasan/komparasi: 1 |
| `experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings` | 23 | uji per SNR: 11, history/validasi: 10, ringkasan/komparasi: 2 |
| `experiments/kaggle_iso_unet/kaggle_100ep_results` | 26 | uji per SNR: 13, history/validasi: 12, ringkasan/komparasi: 1 |
| `experiments/kaggle_patch_attention/kaggle_100ep_results` | 26 | uji per SNR: 13, history/validasi: 12, ringkasan/komparasi: 1 |
| `outputs/circular_outputs` | 1 | ringkasan/komparasi: 1 |
| `outputs/comparison_outputs` | 1 | ringkasan/komparasi: 1 |
| `experiments/paper sejenis/benchmark_papers_outputs` | 14 | uji per SNR: 7, history/validasi: 6, ringkasan/komparasi: 1 |

## Hasil numerik lintas keluarga

Setiap baris di bawah mewakili satu kelompok **di satu sumber**, bukan ranking global. Lampiran diurutkan menurut folder keluarga, label artefak yang tersedia, dan jenis spektrum; dalam kelompok tersebut, RRMSE temporal terkecil dahulu, lalu RRMSE spektral terkecil dan CC tertinggi (presisi tabel). Untuk hasil per SNR, rata-rata aritmetis kolom per kelompok; untuk satu baris ringkasan, nilai asli. Run dan seed tetap dipisahkan bila tersedia. Identitas yang hanya tertulis dalam nama file dapat dilihat lewat tautan sumber. Subset valid-only tidak disatukan dengan semua sampel. Sumber tanpa triplet lengkap tetap tercatat dalam inventaris, tidak diisi angka nol.

| CSV | Kelompok | Baris | RRMSEₜ | RRMSEₛ | CC | Spektrum |
|---|---|---:|---:|---:|---:|---|
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EMG / FCNN / 1 / 42 | 10 | 0.5020 | 0.5012 | 0.8390 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EMG / FCNN | 1 | 0.5020 | 0.5012 | 0.8390 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EMG / LSTM / 1 / 42 | 10 | 0.5048 | 0.4793 | 0.8396 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EMG / LSTM | 1 | 0.5048 | 0.4793 | 0.8396 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EMG / SimpleCNN / 1 / 42 | 10 | 0.7084 | 0.8261 | 0.7691 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EMG / SimpleCNN | 1 | 0.7084 | 0.8261 | 0.7691 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EMG / ComplexCNN / 1 / 42 | 10 | 0.8710 | 1.2571 | 0.7324 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EMG / ComplexCNN | 1 | 0.8710 | 1.2571 | 0.7324 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EOG / ComplexCNN / 1 / 42 | 10 | 0.3666 | 0.3637 | 0.9112 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EOG / ComplexCNN | 1 | 0.3666 | 0.3637 | 0.9112 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EOG / SimpleCNN / 1 / 42 | 10 | 0.3758 | 0.3864 | 0.9100 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EOG / SimpleCNN | 1 | 0.3758 | 0.3864 | 0.9100 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EOG / FCNN / 1 / 42 | 10 | 0.5049 | 0.4973 | 0.8481 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EOG / FCNN | 1 | 0.5049 | 0.4973 | 0.8481 | PSD |
| [#1](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | EOG / LSTM / 1 / 42 | 10 | 0.5128 | 0.5116 | 0.8493 | PSD |
| [#2](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | EOG / LSTM | 1 | 0.5128 | 0.5116 | 0.8493 | PSD |
| [#31](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_emg_base256_rgba_dncnn.csv) | EMG | 10 | 0.6408 | 0.4413 | 0.7559 | sesuai sumber |
| [#35](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/rekap_hasil_100ep_base256_rgba_eog_emg.csv) | EMG | 10 | 0.6408 | 0.4413 | 0.7559 | sesuai sumber |
| [#36](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) | EMG (Base-256 RGBA 4->4) | 1 | 0.6408 | 0.4413 | 0.7559 | sesuai sumber |
| [#32](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_eog_base256_rgba_dncnn.csv) | EOG | 10 | 0.4961 | 0.3512 | 0.8643 | sesuai sumber |
| [#35](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/rekap_hasil_100ep_base256_rgba_eog_emg.csv) | EOG | 10 | 0.4961 | 0.3512 | 0.8643 | sesuai sumber |
| [#36](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) | EOG (Base-256 RGBA 4->4) | 1 | 0.4961 | 0.3512 | 0.8643 | sesuai sumber |
| [#37](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_dncnn.csv) | EOG | 10 | 4723989563890269877199933087416320.0000 | 4733206557417318777794092538527744.0000 | 0.1124 | sesuai sumber |
| [#40](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/ringkasan_eog_bitflip_dncnn.csv) | EOG | 1 | 4723989563890269877199933087416320.0000 | 4733206557417319354254844841951232.0000 | 0.1124 | sesuai sumber |
| [#38](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_valid_only.csv) | EOG | 10 | 4728249377921781143531960060084224.0000 | 4737474682845519871805282557362176.0000 | 0.1124 | sesuai sumber |
| [#41](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae.csv) | EOG | 10 | 0.8340 | 0.5232 | 0.5910 | sesuai sumber |
| [#42](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae_valid_only.csv) | EOG | 10 | 0.8340 | 0.5232 | 0.5910 | sesuai sumber |
| [#44](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/ringkasan_eog_byteclf_cae.csv) | EOG | 1 | 0.8340 | 0.5232 | 0.5910 | sesuai sumber |
| [#45](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet.csv) | EOG | 10 | 0.6623 | 0.4523 | 0.7575 | sesuai sumber |
| [#46](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet_valid_only.csv) | EOG | 10 | 0.6623 | 0.4523 | 0.7575 | sesuai sumber |
| [#48](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/ringkasan_eog_byteclf_unet.csv) | EOG | 1 | 0.6623 | 0.4523 | 0.7575 | sesuai sumber |
| [#49](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet.csv) | EMG | 10 | 0.8037 | 0.5183 | 0.6280 | sesuai sumber |
| [#50](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet_valid_only.csv) | EMG | 10 | 0.8037 | 0.5183 | 0.6280 | sesuai sumber |
| [#52](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/ringkasan_emg_byteclf_unet.csv) | EMG | 1 | 0.8037 | 0.5183 | 0.6280 | sesuai sumber |
| [#71](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_emg_mini_dncnn_raster.csv) | EMG / Raster RGBA PNG | 10 | 0.5841 | 0.3903 | 0.7966 | sesuai sumber |
| [#75](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) | EMG / Raster RGBA PNG | 10 | 0.5841 | 0.3903 | 0.7966 | sesuai sumber |
| [#76](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) | EMG (100 Epoch) / Raster RGBA PNG | 1 | 0.5841 | 0.3903 | 0.7966 | sesuai sumber |
| [#77](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_emg_mini_dncnn_fermat_spiral.csv) | EMG / Fermat Spiral RGBA PNG | 10 | 0.6022 | 0.4131 | 0.7813 | sesuai sumber |
| [#81](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) | EMG / Fermat Spiral RGBA PNG | 10 | 0.6022 | 0.4131 | 0.7813 | sesuai sumber |
| [#82](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) | EMG (100 Epoch) / Fermat Spiral RGBA PNG | 1 | 0.6022 | 0.4131 | 0.7813 | sesuai sumber |
| [#65](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_emg_mini_dncnn_morton.csv) | EMG / Morton / Z-Order RGBA PNG | 10 | 0.6217 | 0.4180 | 0.7697 | sesuai sumber |
| [#69](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) | EMG / Morton / Z-Order RGBA PNG | 10 | 0.6217 | 0.4180 | 0.7697 | sesuai sumber |
| [#70](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) | EMG (100 Epoch) / Morton / Z-Order RGBA PNG | 1 | 0.6217 | 0.4180 | 0.7697 | sesuai sumber |
| [#59](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_emg_mini_dncnn_square_spiral.csv) | EMG / Square Spiral RGBA PNG | 10 | 0.6242 | 0.4216 | 0.7650 | sesuai sumber |
| [#63](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) | EMG / Square Spiral RGBA PNG | 10 | 0.6242 | 0.4216 | 0.7650 | sesuai sumber |
| [#64](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) | EMG (100 Epoch) / Square Spiral RGBA PNG | 1 | 0.6242 | 0.4216 | 0.7650 | sesuai sumber |
| [#89](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | EMG | 10 | 0.6336 | 0.4355 | 0.7597 | sesuai sumber |
| [#93](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | EMG | 10 | 0.6336 | 0.4355 | 0.7597 | sesuai sumber |
| [#94](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | EMG (100 Epoch) | 1 | 0.6336 | 0.4355 | 0.7597 | sesuai sumber |
| [#53](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | EMG | 10 | 0.6354 | 0.4424 | 0.7597 | sesuai sumber |
| [#57](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | EMG | 10 | 0.6354 | 0.4424 | 0.7597 | sesuai sumber |
| [#58](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | EMG (100 Epoch) | 1 | 0.6354 | 0.4424 | 0.7597 | sesuai sumber |
| [#83](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_emg_mini_dncnn_vogel_spiral.csv) | EMG / Vogel / Golden Spiral RGBA PNG | 10 | 0.7564 | 0.6160 | 0.6362 | sesuai sumber |
| [#87](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) | EMG / Vogel / Golden Spiral RGBA PNG | 10 | 0.7564 | 0.6160 | 0.6362 | sesuai sumber |
| [#88](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) | EMG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 1 | 0.7564 | 0.6160 | 0.6362 | sesuai sumber |
| [#72](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_eog_mini_dncnn_raster.csv) | EOG / Raster RGBA PNG | 10 | 0.4225 | 0.2942 | 0.8997 | sesuai sumber |
| [#75](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) | EOG / Raster RGBA PNG | 10 | 0.4225 | 0.2942 | 0.8997 | sesuai sumber |
| [#76](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) | EOG (100 Epoch) / Raster RGBA PNG | 1 | 0.4225 | 0.2942 | 0.8997 | sesuai sumber |
| [#66](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_eog_mini_dncnn_morton.csv) | EOG / Morton / Z-Order RGBA PNG | 10 | 0.4563 | 0.3226 | 0.8854 | sesuai sumber |
| [#69](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) | EOG / Morton / Z-Order RGBA PNG | 10 | 0.4563 | 0.3226 | 0.8854 | sesuai sumber |
| [#70](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) | EOG (100 Epoch) / Morton / Z-Order RGBA PNG | 1 | 0.4563 | 0.3226 | 0.8854 | sesuai sumber |
| [#90](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | EOG | 10 | 0.4739 | 0.3369 | 0.8767 | sesuai sumber |
| [#93](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | EOG | 10 | 0.4739 | 0.3369 | 0.8767 | sesuai sumber |
| [#94](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | EOG (100 Epoch) | 1 | 0.4739 | 0.3369 | 0.8767 | sesuai sumber |
| [#54](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | EOG | 10 | 0.4743 | 0.3428 | 0.8766 | sesuai sumber |
| [#57](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | EOG | 10 | 0.4743 | 0.3428 | 0.8766 | sesuai sumber |
| [#58](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | EOG (100 Epoch) | 1 | 0.4743 | 0.3428 | 0.8766 | sesuai sumber |
| [#101](../../experiments/draft/kaggle_mini_dncnn/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | mini_dncnn_outputs | 10 | 0.4898 | 0.3409 | 0.8672 | sesuai sumber |
| [#60](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_eog_mini_dncnn_square_spiral.csv) | EOG / Square Spiral RGBA PNG | 10 | 0.4908 | 0.3378 | 0.8647 | sesuai sumber |
| [#63](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) | EOG / Square Spiral RGBA PNG | 10 | 0.4908 | 0.3378 | 0.8647 | sesuai sumber |
| [#64](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) | EOG (100 Epoch) / Square Spiral RGBA PNG | 1 | 0.4908 | 0.3378 | 0.8647 | sesuai sumber |
| [#84](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_eog_mini_dncnn_vogel_spiral.csv) | EOG / Vogel / Golden Spiral RGBA PNG | 10 | 0.5034 | 0.3503 | 0.8578 | sesuai sumber |
| [#87](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) | EOG / Vogel / Golden Spiral RGBA PNG | 10 | 0.5034 | 0.3503 | 0.8578 | sesuai sumber |
| [#88](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) | EOG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 1 | 0.5034 | 0.3503 | 0.8578 | sesuai sumber |
| [#78](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_eog_mini_dncnn_fermat_spiral.csv) | EOG / Fermat Spiral RGBA PNG | 10 | 0.5718 | 0.4115 | 0.8137 | sesuai sumber |
| [#81](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) | EOG / Fermat Spiral RGBA PNG | 10 | 0.5718 | 0.4115 | 0.8137 | sesuai sumber |
| [#82](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) | EOG (100 Epoch) / Fermat Spiral RGBA PNG | 1 | 0.5718 | 0.4115 | 0.8137 | sesuai sumber |
| [#103](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | EMG | 10 | 0.6373 | 0.4328 | 0.7575 | sesuai sumber |
| [#107](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | EMG | 10 | 0.6373 | 0.4328 | 0.7575 | sesuai sumber |
| [#108](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | EMG (100 Epoch) | 1 | 0.6373 | 0.4328 | 0.7575 | sesuai sumber |
| [#104](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | EOG | 10 | 0.4783 | 0.3385 | 0.8746 | sesuai sumber |
| [#107](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | EOG | 10 | 0.4783 | 0.3385 | 0.8746 | sesuai sumber |
| [#108](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | EOG (100 Epoch) | 1 | 0.4783 | 0.3385 | 0.8746 | sesuai sumber |
| [#150](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_zscore/test_by_snr.csv) | emg_raster_zscore | 10 | 0.5799 | 0.3952 | 0.7994 | sesuai sumber |
| [#148](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_robust/test_by_snr.csv) | emg_raster_robust | 10 | 0.5822 | 0.4080 | 0.7982 | sesuai sumber |
| [#146](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_none/test_by_snr.csv) | emg_raster_none | 10 | 0.5839 | 0.4076 | 0.7963 | sesuai sumber |
| [#142](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_robust/test_by_snr.csv) | emg_hilbert_robust | 10 | 0.6365 | 0.4389 | 0.7582 | sesuai sumber |
| [#140](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_none/test_by_snr.csv) | emg_hilbert_none | 10 | 0.6366 | 0.4337 | 0.7578 | sesuai sumber |
| [#144](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_zscore/test_by_snr.csv) | emg_hilbert_zscore | 10 | 0.6367 | 0.4412 | 0.7576 | sesuai sumber |
| [#160](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_robust/test_by_snr.csv) | eog_raster_robust | 10 | 0.4233 | 0.2951 | 0.8994 | sesuai sumber |
| [#158](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_none/test_by_snr.csv) | eog_raster_none | 10 | 0.4257 | 0.2975 | 0.8984 | sesuai sumber |
| [#162](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_zscore/test_by_snr.csv) | eog_raster_zscore | 10 | 0.4266 | 0.2996 | 0.8980 | sesuai sumber |
| [#152](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_none/test_by_snr.csv) | eog_hilbert_none | 10 | 0.4782 | 0.3494 | 0.8743 | sesuai sumber |
| [#156](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_zscore/test_by_snr.csv) | eog_hilbert_zscore | 10 | 0.4788 | 0.3398 | 0.8742 | sesuai sumber |
| [#154](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_robust/test_by_snr.csv) | eog_hilbert_robust | 10 | 0.4809 | 0.3446 | 0.8727 | sesuai sumber |
| [#164](../../experiments/draft/kaggle_plain_2d_cnn/plain_cnn_outputs/hasil_test_eog_plain_2d_cnn.csv) | plain_cnn_outputs | 10 | 0.4900 | 0.3424 | 0.8673 | sesuai sumber |
| [#165](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_cae_base256.csv) | EMG / CAE | 10 | 0.6160 | 0.4267 | 0.7805 | sesuai sumber |
| [#177](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | EMG / CAE | 10 | 0.6160 | 0.4267 | 0.7805 | sesuai sumber |
| [#178](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | EMG / CAE | 1 | 0.6160 | 0.4267 | 0.7805 | sesuai sumber |
| [#167](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_unet_base256.csv) | EMG / UNET | 10 | 0.6215 | 0.4234 | 0.7737 | sesuai sumber |
| [#177](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | EMG / UNET | 10 | 0.6215 | 0.4234 | 0.7737 | sesuai sumber |
| [#178](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | EMG / UNET | 1 | 0.6215 | 0.4234 | 0.7737 | sesuai sumber |
| [#166](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_dncnn_base256.csv) | EMG / DNCNN | 10 | 0.6789 | 0.4788 | 0.7295 | sesuai sumber |
| [#177](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | EMG / DNCNN | 10 | 0.6789 | 0.4788 | 0.7295 | sesuai sumber |
| [#178](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | EMG / DNCNN | 1 | 0.6789 | 0.4788 | 0.7295 | sesuai sumber |
| [#170](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_unet_base256.csv) | EOG / UNET | 10 | 0.4560 | 0.3169 | 0.8849 | sesuai sumber |
| [#177](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | EOG / UNET | 10 | 0.4560 | 0.3169 | 0.8849 | sesuai sumber |
| [#178](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | EOG / UNET | 1 | 0.4560 | 0.3169 | 0.8849 | sesuai sumber |
| [#168](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_cae_base256.csv) | EOG / CAE | 10 | 0.4984 | 0.3531 | 0.8635 | sesuai sumber |
| [#177](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | EOG / CAE | 10 | 0.4984 | 0.3531 | 0.8635 | sesuai sumber |
| [#178](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | EOG / CAE | 1 | 0.4984 | 0.3531 | 0.8635 | sesuai sumber |
| [#169](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_dncnn_base256.csv) | EOG / DNCNN | 10 | 0.5595 | 0.3919 | 0.8255 | sesuai sumber |
| [#177](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | EOG / DNCNN | 10 | 0.5595 | 0.3919 | 0.8255 | sesuai sumber |
| [#178](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | EOG / DNCNN | 1 | 0.5595 | 0.3919 | 0.8255 | sesuai sumber |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EMG / FCNN | 1 | 0.5020 | 0.5012 | 0.8390 | PSD |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EMG / LSTM | 1 | 0.5048 | 0.4793 | 0.8396 | PSD |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EMG / SimpleCNN | 1 | 0.7084 | 0.8261 | 0.7691 | PSD |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EMG / ComplexCNN | 1 | 0.8710 | 1.2571 | 0.7324 | PSD |
| [#215](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | EMG / DuoCL (Wang et al., 2023) | 1 | 0.5471 | 0.3645 | 0.8288 | sesuai sumber |
| [#215](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | EMG / 2D-STFT-UNet (Lossy 2D) | 1 | 0.5503 | 0.3679 | 0.8243 | sesuai sumber |
| [#215](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | EMG / GCTNet (Yin et al., 2023) | 1 | 0.5558 | 0.3842 | 0.8199 | sesuai sumber |
| [#206](../../experiments/draft/latex_eeg_mapping_paper/data/04_emg.csv) | EMG / Raster RGBA PNG | 10 | 0.5841 | 0.3903 | 0.7966 | sesuai sumber |
| [#208](../../experiments/draft/latex_eeg_mapping_paper/data/04_summary.csv) | EMG (100 Epoch) / Raster RGBA PNG | 1 | 0.5841 | 0.3903 | 0.7966 | sesuai sumber |
| [#209](../../experiments/draft/latex_eeg_mapping_paper/data/05_emg.csv) | EMG / Fermat Spiral RGBA PNG | 10 | 0.6022 | 0.4131 | 0.7813 | sesuai sumber |
| [#211](../../experiments/draft/latex_eeg_mapping_paper/data/05_summary.csv) | EMG (100 Epoch) / Fermat Spiral RGBA PNG | 1 | 0.6022 | 0.4131 | 0.7813 | sesuai sumber |
| [#203](../../experiments/draft/latex_eeg_mapping_paper/data/03_emg.csv) | EMG / Morton / Z-Order RGBA PNG | 10 | 0.6217 | 0.4180 | 0.7697 | sesuai sumber |
| [#205](../../experiments/draft/latex_eeg_mapping_paper/data/03_summary.csv) | EMG (100 Epoch) / Morton / Z-Order RGBA PNG | 1 | 0.6217 | 0.4180 | 0.7697 | sesuai sumber |
| [#200](../../experiments/draft/latex_eeg_mapping_paper/data/02_emg.csv) | EMG / Square Spiral RGBA PNG | 10 | 0.6242 | 0.4216 | 0.7650 | sesuai sumber |
| [#202](../../experiments/draft/latex_eeg_mapping_paper/data/02_summary.csv) | EMG (100 Epoch) / Square Spiral RGBA PNG | 1 | 0.6242 | 0.4216 | 0.7650 | sesuai sumber |
| [#197](../../experiments/draft/latex_eeg_mapping_paper/data/01_emg.csv) | EMG | 10 | 0.6373 | 0.4328 | 0.7575 | sesuai sumber |
| [#199](../../experiments/draft/latex_eeg_mapping_paper/data/01_summary.csv) | EMG (100 Epoch) | 1 | 0.6373 | 0.4328 | 0.7575 | sesuai sumber |
| [#212](../../experiments/draft/latex_eeg_mapping_paper/data/06_emg.csv) | EMG / Vogel / Golden Spiral RGBA PNG | 10 | 0.7564 | 0.6160 | 0.6362 | sesuai sumber |
| [#214](../../experiments/draft/latex_eeg_mapping_paper/data/06_summary.csv) | EMG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 1 | 0.7564 | 0.6160 | 0.6362 | sesuai sumber |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EOG / ComplexCNN | 1 | 0.3666 | 0.3637 | 0.9112 | PSD |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EOG / SimpleCNN | 1 | 0.3758 | 0.3864 | 0.9100 | PSD |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EOG / FCNN | 1 | 0.5049 | 0.4973 | 0.8481 | PSD |
| [#216](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | EOG / LSTM | 1 | 0.5128 | 0.5116 | 0.8493 | PSD |
| [#215](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | EOG / GCTNet (Yin et al., 2023) | 1 | 0.3794 | 0.2544 | 0.9189 | sesuai sumber |
| [#215](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | EOG / DuoCL (Wang et al., 2023) | 1 | 0.3799 | 0.2603 | 0.9202 | sesuai sumber |
| [#215](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | EOG / 2D-STFT-UNet (Lossy 2D) | 1 | 0.4190 | 0.3062 | 0.9056 | sesuai sumber |
| [#207](../../experiments/draft/latex_eeg_mapping_paper/data/04_eog.csv) | EOG / Raster RGBA PNG | 10 | 0.4225 | 0.2942 | 0.8997 | sesuai sumber |
| [#208](../../experiments/draft/latex_eeg_mapping_paper/data/04_summary.csv) | EOG (100 Epoch) / Raster RGBA PNG | 1 | 0.4225 | 0.2942 | 0.8997 | sesuai sumber |
| [#204](../../experiments/draft/latex_eeg_mapping_paper/data/03_eog.csv) | EOG / Morton / Z-Order RGBA PNG | 10 | 0.4563 | 0.3226 | 0.8854 | sesuai sumber |
| [#205](../../experiments/draft/latex_eeg_mapping_paper/data/03_summary.csv) | EOG (100 Epoch) / Morton / Z-Order RGBA PNG | 1 | 0.4563 | 0.3226 | 0.8854 | sesuai sumber |
| [#198](../../experiments/draft/latex_eeg_mapping_paper/data/01_eog.csv) | EOG | 10 | 0.4783 | 0.3385 | 0.8746 | sesuai sumber |
| [#199](../../experiments/draft/latex_eeg_mapping_paper/data/01_summary.csv) | EOG (100 Epoch) | 1 | 0.4783 | 0.3385 | 0.8746 | sesuai sumber |
| [#201](../../experiments/draft/latex_eeg_mapping_paper/data/02_eog.csv) | EOG / Square Spiral RGBA PNG | 10 | 0.4908 | 0.3378 | 0.8647 | sesuai sumber |
| [#202](../../experiments/draft/latex_eeg_mapping_paper/data/02_summary.csv) | EOG (100 Epoch) / Square Spiral RGBA PNG | 1 | 0.4908 | 0.3378 | 0.8647 | sesuai sumber |
| [#213](../../experiments/draft/latex_eeg_mapping_paper/data/06_eog.csv) | EOG / Vogel / Golden Spiral RGBA PNG | 10 | 0.5034 | 0.3503 | 0.8578 | sesuai sumber |
| [#214](../../experiments/draft/latex_eeg_mapping_paper/data/06_summary.csv) | EOG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 1 | 0.5034 | 0.3503 | 0.8578 | sesuai sumber |
| [#210](../../experiments/draft/latex_eeg_mapping_paper/data/05_eog.csv) | EOG / Fermat Spiral RGBA PNG | 10 | 0.5718 | 0.4115 | 0.8137 | sesuai sumber |
| [#211](../../experiments/draft/latex_eeg_mapping_paper/data/05_summary.csv) | EOG (100 Epoch) / Fermat Spiral RGBA PNG | 1 | 0.5718 | 0.4115 | 0.8137 | sesuai sumber |
| [#220](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_raster_max_abs.csv) | EMG / Raster / max_abs | 10 | 0.6088 | 0.4044 | 0.7930 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EMG / Raster / max_abs | 10 | 0.6088 | 0.4044 | 0.7930 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EMG / Raster | 1 | 0.6088 | 0.4044 | 0.7930 | sesuai sumber |
| [#219](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_morton_max_abs.csv) | EMG / Morton / Z-Order / max_abs | 10 | 0.6490 | 0.4343 | 0.7624 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EMG / Morton / Z-Order / max_abs | 10 | 0.6490 | 0.4343 | 0.7624 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EMG / Morton / Z-Order | 1 | 0.6490 | 0.4343 | 0.7624 | sesuai sumber |
| [#221](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_square_spiral_max_abs.csv) | EMG / Square Spiral / max_abs | 10 | 0.6541 | 0.4387 | 0.7609 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EMG / Square Spiral / max_abs | 10 | 0.6541 | 0.4387 | 0.7609 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EMG / Square Spiral | 1 | 0.6541 | 0.4387 | 0.7609 | sesuai sumber |
| [#218](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_hilbert_max_abs.csv) | EMG / Hilbert / max_abs | 10 | 0.6581 | 0.4371 | 0.7567 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EMG / Hilbert / max_abs | 10 | 0.6581 | 0.4371 | 0.7567 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EMG / Hilbert | 1 | 0.6581 | 0.4371 | 0.7567 | sesuai sumber |
| [#217](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_fermat_spiral_max_abs.csv) | EMG / Fermat Spiral / max_abs | 10 | 0.8027 | 0.6495 | 0.6230 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EMG / Fermat Spiral / max_abs | 10 | 0.8027 | 0.6495 | 0.6230 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EMG / Fermat Spiral | 1 | 0.8027 | 0.6495 | 0.6230 | sesuai sumber |
| [#222](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_vogel_spiral_max_abs.csv) | EMG / Vogel / Golden Spiral / max_abs | 10 | 0.8056 | 0.6493 | 0.6213 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EMG / Vogel / Golden Spiral / max_abs | 10 | 0.8056 | 0.6493 | 0.6213 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EMG / Vogel / Golden Spiral | 1 | 0.8056 | 0.6493 | 0.6213 | sesuai sumber |
| [#226](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_raster_max_abs.csv) | EOG / Raster / max_abs | 10 | 0.4369 | 0.2901 | 0.8941 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EOG / Raster / max_abs | 10 | 0.4369 | 0.2901 | 0.8941 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EOG / Raster | 1 | 0.4369 | 0.2901 | 0.8941 | sesuai sumber |
| [#225](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_morton_max_abs.csv) | EOG / Morton / Z-Order / max_abs | 10 | 0.4734 | 0.3243 | 0.8781 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EOG / Morton / Z-Order / max_abs | 10 | 0.4734 | 0.3243 | 0.8781 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EOG / Morton / Z-Order | 1 | 0.4734 | 0.3243 | 0.8781 | sesuai sumber |
| [#228](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_vogel_spiral_max_abs.csv) | EOG / Vogel / Golden Spiral / max_abs | 10 | 0.4857 | 0.3343 | 0.8707 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EOG / Vogel / Golden Spiral / max_abs | 10 | 0.4857 | 0.3343 | 0.8707 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EOG / Vogel / Golden Spiral | 1 | 0.4857 | 0.3343 | 0.8707 | sesuai sumber |
| [#223](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_fermat_spiral_max_abs.csv) | EOG / Fermat Spiral / max_abs | 10 | 0.4860 | 0.3341 | 0.8707 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EOG / Fermat Spiral / max_abs | 10 | 0.4860 | 0.3341 | 0.8707 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EOG / Fermat Spiral | 1 | 0.4860 | 0.3341 | 0.8707 | sesuai sumber |
| [#224](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_hilbert_max_abs.csv) | EOG / Hilbert / max_abs | 10 | 0.4921 | 0.3384 | 0.8681 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EOG / Hilbert / max_abs | 10 | 0.4921 | 0.3384 | 0.8681 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EOG / Hilbert | 1 | 0.4921 | 0.3384 | 0.8681 | sesuai sumber |
| [#227](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_square_spiral_max_abs.csv) | EOG / Square Spiral / max_abs | 10 | 0.5050 | 0.3397 | 0.8603 | sesuai sumber |
| [#241](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | EOG / Square Spiral / max_abs | 10 | 0.5050 | 0.3397 | 0.8603 | sesuai sumber |
| [#242](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | EOG / Square Spiral | 1 | 0.5050 | 0.3397 | 0.8603 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Ensemble Top-3 (Raster+Morton+Hilbert) / noisy_std | 10 | 0.5693 | 0.3916 | 0.8211 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Ensemble Top-3 (Raster+Morton+Hilbert) | 1 | 0.5693 | 0.3916 | 0.8211 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Ensemble All-6 (Weighted) / noisy_std | 10 | 0.5747 | 0.4012 | 0.8180 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Ensemble All-6 (Weighted) | 1 | 0.5747 | 0.4012 | 0.8180 | sesuai sumber |
| [#246](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_raster_final_v5.csv) | EMG / Raster / noisy_std | 10 | 0.5750 | 0.3839 | 0.8181 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Raster / noisy_std | 10 | 0.5750 | 0.3839 | 0.8181 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Raster | 1 | 0.5750 | 0.3839 | 0.8181 | sesuai sumber |
| [#245](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_morton_final_v5.csv) | EMG / Morton / Z-Order / noisy_std | 10 | 0.5938 | 0.4035 | 0.8054 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Morton / Z-Order / noisy_std | 10 | 0.5938 | 0.4035 | 0.8054 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Morton / Z-Order | 1 | 0.5938 | 0.4035 | 0.8054 | sesuai sumber |
| [#244](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_hilbert_final_v5.csv) | EMG / Hilbert / noisy_std | 10 | 0.6052 | 0.4068 | 0.7982 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Hilbert / noisy_std | 10 | 0.6052 | 0.4068 | 0.7982 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Hilbert | 1 | 0.6052 | 0.4068 | 0.7982 | sesuai sumber |
| [#247](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_square_spiral_final_v5.csv) | EMG / Square Spiral / noisy_std | 10 | 0.6162 | 0.4090 | 0.7941 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Square Spiral / noisy_std | 10 | 0.6162 | 0.4090 | 0.7941 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Square Spiral | 1 | 0.6162 | 0.4090 | 0.7941 | sesuai sumber |
| [#243](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_fermat_spiral_final_v5.csv) | EMG / Fermat Spiral / noisy_std | 10 | 0.7358 | 0.5532 | 0.6890 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Fermat Spiral / noisy_std | 10 | 0.7358 | 0.5532 | 0.6890 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Fermat Spiral | 1 | 0.7358 | 0.5532 | 0.6890 | sesuai sumber |
| [#248](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_vogel_spiral_final_v5.csv) | EMG / Vogel / Golden Spiral / noisy_std | 10 | 0.7367 | 0.5539 | 0.6887 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EMG / Vogel / Golden Spiral / noisy_std | 10 | 0.7367 | 0.5539 | 0.6887 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EMG / Vogel / Golden Spiral | 1 | 0.7367 | 0.5539 | 0.6887 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Ensemble Top-3 (Raster+Morton+Hilbert) / noisy_std | 10 | 0.3644 | 0.2443 | 0.9252 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Ensemble Top-3 (Raster+Morton+Hilbert) | 1 | 0.3644 | 0.2443 | 0.9252 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Ensemble All-6 (Weighted) / noisy_std | 10 | 0.3646 | 0.2467 | 0.9249 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Ensemble All-6 (Weighted) | 1 | 0.3646 | 0.2467 | 0.9249 | sesuai sumber |
| [#252](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_raster_final_v5.csv) | EOG / Raster / noisy_std | 10 | 0.3886 | 0.2600 | 0.9165 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Raster / noisy_std | 10 | 0.3886 | 0.2600 | 0.9165 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Raster | 1 | 0.3886 | 0.2600 | 0.9165 | sesuai sumber |
| [#251](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_morton_final_v5.csv) | EOG / Morton / Z-Order / noisy_std | 10 | 0.3905 | 0.2612 | 0.9159 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Morton / Z-Order / noisy_std | 10 | 0.3905 | 0.2612 | 0.9159 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Morton / Z-Order | 1 | 0.3905 | 0.2612 | 0.9159 | sesuai sumber |
| [#250](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_hilbert_final_v5.csv) | EOG / Hilbert / noisy_std | 10 | 0.4108 | 0.2718 | 0.9074 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Hilbert / noisy_std | 10 | 0.4108 | 0.2718 | 0.9074 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Hilbert | 1 | 0.4108 | 0.2718 | 0.9074 | sesuai sumber |
| [#254](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_vogel_spiral_final_v5.csv) | EOG / Vogel / Golden Spiral / noisy_std | 10 | 0.4223 | 0.2897 | 0.9019 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Vogel / Golden Spiral / noisy_std | 10 | 0.4223 | 0.2897 | 0.9019 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Vogel / Golden Spiral | 1 | 0.4223 | 0.2897 | 0.9019 | sesuai sumber |
| [#249](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_fermat_spiral_final_v5.csv) | EOG / Fermat Spiral / noisy_std | 10 | 0.4249 | 0.2908 | 0.9006 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Fermat Spiral / noisy_std | 10 | 0.4249 | 0.2908 | 0.9006 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Fermat Spiral | 1 | 0.4249 | 0.2908 | 0.9006 | sesuai sumber |
| [#253](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_square_spiral_final_v5.csv) | EOG / Square Spiral / noisy_std | 10 | 0.4536 | 0.3011 | 0.8883 | sesuai sumber |
| [#267](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | EOG / Square Spiral / noisy_std | 10 | 0.4536 | 0.3011 | 0.8883 | sesuai sumber |
| [#268](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | EOG / Square Spiral | 1 | 0.4536 | 0.3011 | 0.8883 | sesuai sumber |
| [#272](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_raster_topo_v4.csv) | EMG / Raster / noisy_std | 10 | 0.5907 | 0.3874 | 0.8105 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EMG / Raster / noisy_std | 10 | 0.5907 | 0.3874 | 0.8105 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EMG / Raster | 1 | 0.5907 | 0.3874 | 0.8105 | sesuai sumber |
| [#271](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_morton_topo_v4.csv) | EMG / Morton / Z-Order / noisy_std | 10 | 0.6097 | 0.4048 | 0.7982 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EMG / Morton / Z-Order / noisy_std | 10 | 0.6097 | 0.4048 | 0.7982 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EMG / Morton / Z-Order | 1 | 0.6097 | 0.4048 | 0.7982 | sesuai sumber |
| [#270](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_hilbert_topo_v4.csv) | EMG / Hilbert / noisy_std | 10 | 0.6310 | 0.4108 | 0.7902 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EMG / Hilbert / noisy_std | 10 | 0.6310 | 0.4108 | 0.7902 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EMG / Hilbert | 1 | 0.6310 | 0.4108 | 0.7902 | sesuai sumber |
| [#273](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_square_spiral_topo_v4.csv) | EMG / Square Spiral / noisy_std | 10 | 0.6400 | 0.4147 | 0.7827 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EMG / Square Spiral / noisy_std | 10 | 0.6400 | 0.4147 | 0.7827 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EMG / Square Spiral | 1 | 0.6400 | 0.4147 | 0.7827 | sesuai sumber |
| [#269](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_fermat_spiral_topo_v4.csv) | EMG / Fermat Spiral / noisy_std | 10 | 0.7867 | 0.6056 | 0.6468 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EMG / Fermat Spiral / noisy_std | 10 | 0.7867 | 0.6056 | 0.6468 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EMG / Fermat Spiral | 1 | 0.7867 | 0.6056 | 0.6468 | sesuai sumber |
| [#274](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_vogel_spiral_topo_v4.csv) | EMG / Vogel / Golden Spiral / noisy_std | 10 | 0.7877 | 0.6040 | 0.6464 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EMG / Vogel / Golden Spiral / noisy_std | 10 | 0.7877 | 0.6040 | 0.6464 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EMG / Vogel / Golden Spiral | 1 | 0.7877 | 0.6040 | 0.6464 | sesuai sumber |
| [#278](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_raster_topo_v4.csv) | EOG / Raster / noisy_std | 10 | 0.3918 | 0.2580 | 0.9152 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EOG / Raster / noisy_std | 10 | 0.3918 | 0.2580 | 0.9152 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EOG / Raster | 1 | 0.3918 | 0.2580 | 0.9152 | sesuai sumber |
| [#277](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_morton_topo_v4.csv) | EOG / Morton / Z-Order / noisy_std | 10 | 0.3971 | 0.2671 | 0.9134 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EOG / Morton / Z-Order / noisy_std | 10 | 0.3971 | 0.2671 | 0.9134 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EOG / Morton / Z-Order | 1 | 0.3971 | 0.2671 | 0.9134 | sesuai sumber |
| [#276](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_hilbert_topo_v4.csv) | EOG / Hilbert / noisy_std | 10 | 0.4080 | 0.2736 | 0.9086 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EOG / Hilbert / noisy_std | 10 | 0.4080 | 0.2736 | 0.9086 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EOG / Hilbert | 1 | 0.4080 | 0.2736 | 0.9086 | sesuai sumber |
| [#275](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_fermat_spiral_topo_v4.csv) | EOG / Fermat Spiral / noisy_std | 10 | 0.4208 | 0.2900 | 0.9032 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EOG / Fermat Spiral / noisy_std | 10 | 0.4208 | 0.2900 | 0.9032 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EOG / Fermat Spiral | 1 | 0.4208 | 0.2900 | 0.9032 | sesuai sumber |
| [#280](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_vogel_spiral_topo_v4.csv) | EOG / Vogel / Golden Spiral / noisy_std | 10 | 0.4243 | 0.2898 | 0.9013 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EOG / Vogel / Golden Spiral / noisy_std | 10 | 0.4243 | 0.2898 | 0.9013 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EOG / Vogel / Golden Spiral | 1 | 0.4243 | 0.2898 | 0.9013 | sesuai sumber |
| [#279](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_square_spiral_topo_v4.csv) | EOG / Square Spiral / noisy_std | 10 | 0.4621 | 0.3077 | 0.8855 | sesuai sumber |
| [#293](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | EOG / Square Spiral / noisy_std | 10 | 0.4621 | 0.3077 | 0.8855 | sesuai sumber |
| [#294](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | EOG / Square Spiral | 1 | 0.4621 | 0.3077 | 0.8855 | sesuai sumber |
| [#315](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_emg_dosen_cae.csv) | EMG | 10 | 0.6160 | 0.4098 | 0.7809 | sesuai sumber |
| [#319](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/rekap_hasil_dosen_cae_eog_emg.csv) | EMG | 10 | 0.6160 | 0.4098 | 0.7809 | sesuai sumber |
| [#320](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/ringkasan_rata_rata_dosen_cae.csv) | EMG | 1 | 0.6160 | 0.4098 | 0.7809 | sesuai sumber |
| [#316](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_eog_dosen_cae.csv) | EOG | 10 | 0.4291 | 0.2960 | 0.8999 | sesuai sumber |
| [#319](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/rekap_hasil_dosen_cae_eog_emg.csv) | EOG | 10 | 0.4291 | 0.2960 | 0.8999 | sesuai sumber |
| [#320](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/ringkasan_rata_rata_dosen_cae.csv) | EOG | 1 | 0.4291 | 0.2960 | 0.8999 | sesuai sumber |
| [#325](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_emg_dosen_cae.csv) | EMG / raster | 10 | 0.5863 | 0.3871 | 0.8038 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EMG / raster | 10 | 0.5863 | 0.3871 | 0.8038 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EMG / raster | 1 | 0.5863 | 0.3871 | 0.8038 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EMG / raster | 1 | 0.5863 | 0.3871 | 0.8038 | sesuai sumber |
| [#323](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_emg_dosen_cae.csv) | EMG / morton | 10 | 0.5925 | 0.3951 | 0.7986 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EMG / morton | 10 | 0.5925 | 0.3951 | 0.7986 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EMG / morton | 1 | 0.5925 | 0.3951 | 0.7986 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EMG / morton | 1 | 0.5925 | 0.3951 | 0.7986 | sesuai sumber |
| [#321](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_emg_dosen_cae.csv) | EMG / fermat | 10 | 0.6065 | 0.3999 | 0.7887 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EMG / fermat | 10 | 0.6065 | 0.3999 | 0.7887 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EMG / fermat | 1 | 0.6065 | 0.3999 | 0.7887 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EMG / fermat | 1 | 0.6065 | 0.3999 | 0.7887 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EMG / hilbert | 1 | 0.6160 | 0.4098 | 0.7809 | sesuai sumber |
| [#327](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_emg_dosen_cae.csv) | EMG / square_spiral | 10 | 0.6191 | 0.4079 | 0.7763 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EMG / square_spiral | 10 | 0.6191 | 0.4079 | 0.7763 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EMG / square_spiral | 1 | 0.6191 | 0.4079 | 0.7763 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EMG / square_spiral | 1 | 0.6191 | 0.4079 | 0.7763 | sesuai sumber |
| [#329](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_emg_dosen_cae.csv) | EMG / vogel | 10 | 0.7593 | 0.6014 | 0.6395 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EMG / vogel | 10 | 0.7593 | 0.6014 | 0.6395 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EMG / vogel | 1 | 0.7593 | 0.6014 | 0.6395 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EMG / vogel | 1 | 0.7593 | 0.6014 | 0.6395 | sesuai sumber |
| [#326](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_eog_dosen_cae.csv) | EOG / raster | 10 | 0.4002 | 0.2756 | 0.9110 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EOG / raster | 10 | 0.4002 | 0.2756 | 0.9110 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EOG / raster | 1 | 0.4002 | 0.2756 | 0.9110 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EOG / raster | 1 | 0.4002 | 0.2756 | 0.9110 | sesuai sumber |
| [#324](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_eog_dosen_cae.csv) | EOG / morton | 10 | 0.4115 | 0.2804 | 0.9071 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EOG / morton | 10 | 0.4115 | 0.2804 | 0.9071 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EOG / morton | 1 | 0.4115 | 0.2804 | 0.9071 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EOG / morton | 1 | 0.4115 | 0.2804 | 0.9071 | sesuai sumber |
| [#330](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_eog_dosen_cae.csv) | EOG / vogel | 10 | 0.4155 | 0.2890 | 0.9036 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EOG / vogel | 10 | 0.4155 | 0.2890 | 0.9036 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EOG / vogel | 1 | 0.4155 | 0.2890 | 0.9036 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EOG / vogel | 1 | 0.4155 | 0.2890 | 0.9036 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EOG / hilbert | 1 | 0.4291 | 0.2960 | 0.8999 | sesuai sumber |
| [#328](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_eog_dosen_cae.csv) | EOG / square_spiral | 10 | 0.4624 | 0.3333 | 0.8842 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EOG / square_spiral | 10 | 0.4624 | 0.3333 | 0.8842 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EOG / square_spiral | 1 | 0.4624 | 0.3333 | 0.8842 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EOG / square_spiral | 1 | 0.4624 | 0.3333 | 0.8842 | sesuai sumber |
| [#322](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_eog_dosen_cae.csv) | EOG / fermat | 10 | 0.4953 | 0.3526 | 0.8656 | sesuai sumber |
| [#341](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | EOG / fermat | 10 | 0.4953 | 0.3526 | 0.8656 | sesuai sumber |
| [#342](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | EOG / fermat | 1 | 0.4953 | 0.3526 | 0.8656 | sesuai sumber |
| [#343](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | EOG / fermat | 1 | 0.4953 | 0.3526 | 0.8656 | sesuai sumber |
| [#350](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_emg_iso_unet.csv) | EMG / raster | 10 | 0.6155 | 0.4216 | 0.7750 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EMG / raster | 10 | 0.6155 | 0.4216 | 0.7750 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EMG / raster | 1 | 0.6155 | 0.4216 | 0.7750 | sesuai sumber |
| [#344](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_emg_iso_unet.csv) | EMG / fermat | 10 | 0.6279 | 0.4424 | 0.7732 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EMG / fermat | 10 | 0.6279 | 0.4424 | 0.7732 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EMG / fermat | 1 | 0.6279 | 0.4424 | 0.7732 | sesuai sumber |
| [#346](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_emg_iso_unet.csv) | EMG / hilbert | 10 | 0.6529 | 0.4528 | 0.7477 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EMG / hilbert | 10 | 0.6529 | 0.4528 | 0.7477 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EMG / hilbert | 1 | 0.6529 | 0.4528 | 0.7477 | sesuai sumber |
| [#348](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_emg_iso_unet.csv) | EMG / morton | 10 | 0.6906 | 0.5185 | 0.7139 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EMG / morton | 10 | 0.6906 | 0.5185 | 0.7139 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EMG / morton | 1 | 0.6906 | 0.5185 | 0.7139 | sesuai sumber |
| [#352](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_emg_iso_unet.csv) | EMG / square_spiral | 10 | 0.6977 | 0.5181 | 0.7104 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EMG / square_spiral | 10 | 0.6977 | 0.5181 | 0.7104 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EMG / square_spiral | 1 | 0.6977 | 0.5181 | 0.7104 | sesuai sumber |
| [#354](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_emg_iso_unet.csv) | EMG / vogel | 10 | 0.7772 | 0.6468 | 0.6200 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EMG / vogel | 10 | 0.7772 | 0.6468 | 0.6200 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EMG / vogel | 1 | 0.7772 | 0.6468 | 0.6200 | sesuai sumber |
| [#351](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_eog_iso_unet.csv) | EOG / raster | 10 | 0.4779 | 0.3300 | 0.8703 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EOG / raster | 10 | 0.4779 | 0.3300 | 0.8703 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EOG / raster | 1 | 0.4779 | 0.3300 | 0.8703 | sesuai sumber |
| [#349](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_eog_iso_unet.csv) | EOG / morton | 10 | 0.5725 | 0.3954 | 0.8152 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EOG / morton | 10 | 0.5725 | 0.3954 | 0.8152 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EOG / morton | 1 | 0.5725 | 0.3954 | 0.8152 | sesuai sumber |
| [#347](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_eog_iso_unet.csv) | EOG / hilbert | 10 | 0.5799 | 0.4062 | 0.8116 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EOG / hilbert | 10 | 0.5799 | 0.4062 | 0.8116 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EOG / hilbert | 1 | 0.5799 | 0.4062 | 0.8116 | sesuai sumber |
| [#345](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_eog_iso_unet.csv) | EOG / fermat | 10 | 0.7037 | 0.5616 | 0.7149 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EOG / fermat | 10 | 0.7037 | 0.5616 | 0.7149 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EOG / fermat | 1 | 0.7037 | 0.5616 | 0.7149 | sesuai sumber |
| [#355](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_eog_iso_unet.csv) | EOG / vogel | 10 | 0.7838 | 0.5696 | 0.6558 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EOG / vogel | 10 | 0.7838 | 0.5696 | 0.6558 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EOG / vogel | 1 | 0.7838 | 0.5696 | 0.6558 | sesuai sumber |
| [#353](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_eog_iso_unet.csv) | EOG / square_spiral | 10 | 1.1695 | 0.8843 | 0.5803 | sesuai sumber |
| [#368](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | EOG / square_spiral | 10 | 1.1695 | 0.8843 | 0.5803 | sesuai sumber |
| [#369](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | EOG / square_spiral | 1 | 1.1695 | 0.8843 | 0.5803 | sesuai sumber |
| [#374](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_emg_patch_attn.csv) | EMG / morton | 10 | 0.5857 | 0.3856 | 0.8017 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EMG / morton | 10 | 0.5857 | 0.3856 | 0.8017 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EMG / morton | 1 | 0.5857 | 0.3856 | 0.8017 | sesuai sumber |
| [#370](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_emg_patch_attn.csv) | EMG / fermat | 10 | 0.6015 | 0.4007 | 0.7904 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EMG / fermat | 10 | 0.6015 | 0.4007 | 0.7904 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EMG / fermat | 1 | 0.6015 | 0.4007 | 0.7904 | sesuai sumber |
| [#376](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_emg_patch_attn.csv) | EMG / raster | 10 | 0.6039 | 0.4041 | 0.7888 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EMG / raster | 10 | 0.6039 | 0.4041 | 0.7888 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EMG / raster | 1 | 0.6039 | 0.4041 | 0.7888 | sesuai sumber |
| [#372](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_emg_patch_attn.csv) | EMG / hilbert | 10 | 0.6069 | 0.4069 | 0.7854 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EMG / hilbert | 10 | 0.6069 | 0.4069 | 0.7854 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EMG / hilbert | 1 | 0.6069 | 0.4069 | 0.7854 | sesuai sumber |
| [#378](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_emg_patch_attn.csv) | EMG / square_spiral | 10 | 0.6201 | 0.4112 | 0.7767 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EMG / square_spiral | 10 | 0.6201 | 0.4112 | 0.7767 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EMG / square_spiral | 1 | 0.6201 | 0.4112 | 0.7767 | sesuai sumber |
| [#380](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_emg_patch_attn.csv) | EMG / vogel | 10 | 0.6389 | 0.4341 | 0.7614 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EMG / vogel | 10 | 0.6389 | 0.4341 | 0.7614 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EMG / vogel | 1 | 0.6389 | 0.4341 | 0.7614 | sesuai sumber |
| [#377](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_eog_patch_attn.csv) | EOG / raster | 10 | 0.4030 | 0.2707 | 0.9093 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EOG / raster | 10 | 0.4030 | 0.2707 | 0.9093 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EOG / raster | 1 | 0.4030 | 0.2707 | 0.9093 | sesuai sumber |
| [#375](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_eog_patch_attn.csv) | EOG / morton | 10 | 0.4111 | 0.2854 | 0.9063 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EOG / morton | 10 | 0.4111 | 0.2854 | 0.9063 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EOG / morton | 1 | 0.4111 | 0.2854 | 0.9063 | sesuai sumber |
| [#371](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_eog_patch_attn.csv) | EOG / fermat | 10 | 0.4120 | 0.2847 | 0.9054 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EOG / fermat | 10 | 0.4120 | 0.2847 | 0.9054 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EOG / fermat | 1 | 0.4120 | 0.2847 | 0.9054 | sesuai sumber |
| [#373](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_eog_patch_attn.csv) | EOG / hilbert | 10 | 0.4216 | 0.2946 | 0.9017 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EOG / hilbert | 10 | 0.4216 | 0.2946 | 0.9017 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EOG / hilbert | 1 | 0.4216 | 0.2946 | 0.9017 | sesuai sumber |
| [#379](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_eog_patch_attn.csv) | EOG / square_spiral | 10 | 0.4333 | 0.2884 | 0.8966 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EOG / square_spiral | 10 | 0.4333 | 0.2884 | 0.8966 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EOG / square_spiral | 1 | 0.4333 | 0.2884 | 0.8966 | sesuai sumber |
| [#381](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_eog_patch_attn.csv) | EOG / vogel | 10 | 0.4336 | 0.2919 | 0.8951 | sesuai sumber |
| [#394](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | EOG / vogel | 10 | 0.4336 | 0.2919 | 0.8951 | sesuai sumber |
| [#395](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | EOG / vogel | 1 | 0.4336 | 0.2919 | 0.8951 | sesuai sumber |
| [#398](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_emg.csv) | EMG / DuoCL (Wang et al., 2023) | 10 | 0.5471 | 0.3645 | 0.8288 | sesuai sumber |
| [#410](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | EMG / DuoCL (Wang et al., 2023) | 10 | 0.5471 | 0.3645 | 0.8288 | sesuai sumber |
| [#411](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | EMG / DuoCL (Wang et al., 2023) | 1 | 0.5471 | 0.3645 | 0.8288 | sesuai sumber |
| [#402](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_emg.csv) | EMG / 2D-STFT-UNet (Lossy 2D) | 10 | 0.5503 | 0.3679 | 0.8243 | sesuai sumber |
| [#410](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | EMG / 2D-STFT-UNet (Lossy 2D) | 10 | 0.5503 | 0.3679 | 0.8243 | sesuai sumber |
| [#411](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | EMG / 2D-STFT-UNet (Lossy 2D) | 1 | 0.5503 | 0.3679 | 0.8243 | sesuai sumber |
| [#400](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_emg.csv) | EMG / GCTNet (Yin et al., 2023) | 10 | 0.5558 | 0.3842 | 0.8199 | sesuai sumber |
| [#410](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | EMG / GCTNet (Yin et al., 2023) | 10 | 0.5558 | 0.3842 | 0.8199 | sesuai sumber |
| [#411](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | EMG / GCTNet (Yin et al., 2023) | 1 | 0.5558 | 0.3842 | 0.8199 | sesuai sumber |
| [#401](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_eog.csv) | EOG / GCTNet (Yin et al., 2023) | 10 | 0.3794 | 0.2544 | 0.9189 | sesuai sumber |
| [#410](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | EOG / GCTNet (Yin et al., 2023) | 10 | 0.3794 | 0.2544 | 0.9189 | sesuai sumber |
| [#411](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | EOG / GCTNet (Yin et al., 2023) | 1 | 0.3794 | 0.2544 | 0.9189 | sesuai sumber |
| [#399](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_eog.csv) | EOG / DuoCL (Wang et al., 2023) | 10 | 0.3799 | 0.2603 | 0.9202 | sesuai sumber |
| [#410](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | EOG / DuoCL (Wang et al., 2023) | 10 | 0.3799 | 0.2603 | 0.9202 | sesuai sumber |
| [#411](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | EOG / DuoCL (Wang et al., 2023) | 1 | 0.3799 | 0.2603 | 0.9202 | sesuai sumber |
| [#403](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_eog.csv) | EOG / 2D-STFT-UNet (Lossy 2D) | 10 | 0.4190 | 0.3062 | 0.9056 | sesuai sumber |
| [#410](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | EOG / 2D-STFT-UNet (Lossy 2D) | 10 | 0.4190 | 0.3062 | 0.9056 | sesuai sumber |
| [#411](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | EOG / 2D-STFT-UNet (Lossy 2D) | 1 | 0.4190 | 0.3062 | 0.9056 | sesuai sumber |

## Inventaris semua CSV

Nomor sumber merujuk pada snapshot ini. Tautan membuka lokasi asli, termasuk salinan.

| No. | CSV sumber | Baris data | Peran | Duplikat byte |
|---:|---|---:|---|---|
| 1 | [eegdenoisenet_paper_baselines_per_snr.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | 80 | uji per SNR | — |
| 2 | [eegdenoisenet_paper_baselines_summary.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | 8 | ringkasan/komparasi | — |
| 3 | [emg_complexcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_complexcnn_run1_history.csv) | 10 | history/validasi | — |
| 4 | [emg_fcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_fcnn_run1_history.csv) | 60 | history/validasi | — |
| 5 | [emg_lstm_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_lstm_run1_history.csv) | 60 | history/validasi | — |
| 6 | [emg_simplecnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_simplecnn_run1_history.csv) | 10 | history/validasi | — |
| 7 | [eog_complexcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_complexcnn_run1_history.csv) | 40 | history/validasi | — |
| 8 | [eog_fcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_fcnn_run1_history.csv) | 60 | history/validasi | — |
| 9 | [eog_lstm_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_lstm_run1_history.csv) | 100 | history/validasi | — |
| 10 | [eog_simplecnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_simplecnn_run1_history.csv) | 40 | history/validasi | — |
| 11 | [eegdenoisenet_paper_baselines_per_snr.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | 80 | uji per SNR | sama dengan #1 |
| 12 | [eegdenoisenet_paper_baselines_summary.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | 8 | ringkasan/komparasi | sama dengan #2 |
| 13 | [emg_complexcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_complexcnn_run1_history.csv) | 10 | history/validasi | sama dengan #3 |
| 14 | [emg_fcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #4 |
| 15 | [emg_lstm_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_lstm_run1_history.csv) | 60 | history/validasi | sama dengan #5 |
| 16 | [emg_simplecnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_simplecnn_run1_history.csv) | 10 | history/validasi | sama dengan #6 |
| 17 | [eog_complexcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_complexcnn_run1_history.csv) | 40 | history/validasi | sama dengan #7 |
| 18 | [eog_fcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #8 |
| 19 | [eog_lstm_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_lstm_run1_history.csv) | 100 | history/validasi | sama dengan #9 |
| 20 | [eog_simplecnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_simplecnn_run1_history.csv) | 40 | history/validasi | sama dengan #10 |
| 21 | [eegdenoisenet_paper_baselines_per_snr.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | 80 | uji per SNR | sama dengan #1 |
| 22 | [eegdenoisenet_paper_baselines_summary.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | 8 | ringkasan/komparasi | sama dengan #2 |
| 23 | [emg_complexcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_complexcnn_run1_history.csv) | 10 | history/validasi | sama dengan #3 |
| 24 | [emg_fcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #4 |
| 25 | [emg_lstm_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_lstm_run1_history.csv) | 60 | history/validasi | sama dengan #5 |
| 26 | [emg_simplecnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_simplecnn_run1_history.csv) | 10 | history/validasi | sama dengan #6 |
| 27 | [eog_complexcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_complexcnn_run1_history.csv) | 40 | history/validasi | sama dengan #7 |
| 28 | [eog_fcnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #8 |
| 29 | [eog_lstm_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_lstm_run1_history.csv) | 100 | history/validasi | sama dengan #9 |
| 30 | [eog_simplecnn_run1_history.csv](../../experiments/draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_simplecnn_run1_history.csv) | 40 | history/validasi | sama dengan #10 |
| 31 | [hasil_test_emg_base256_rgba_dncnn.csv](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_emg_base256_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 32 | [hasil_test_eog_base256_rgba_dncnn.csv](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_eog_base256_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 33 | [history_emg_base256_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/history_emg_base256_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 34 | [history_eog_base256_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/history_eog_base256_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 35 | [rekap_hasil_100ep_base256_rgba_eog_emg.csv](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/rekap_hasil_100ep_base256_rgba_eog_emg.csv) | 20 | uji per SNR | — |
| 36 | [ringkasan_rata_rata_base256_rgba_100ep.csv](../../experiments/draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) | 2 | ringkasan/komparasi | — |
| 37 | [hasil_test_eog_bitflip_dncnn.csv](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_dncnn.csv) | 10 | uji per SNR | — |
| 38 | [hasil_test_eog_bitflip_valid_only.csv](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_valid_only.csv) | 10 | uji per SNR | — |
| 39 | [history_eog_bitflip_dncnn.csv](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/history_eog_bitflip_dncnn.csv) | 100 | history/validasi | — |
| 40 | [ringkasan_eog_bitflip_dncnn.csv](../../experiments/draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/ringkasan_eog_bitflip_dncnn.csv) | 1 | ringkasan/komparasi | — |
| 41 | [hasil_test_eog_byteclf_cae.csv](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae.csv) | 10 | uji per SNR | — |
| 42 | [hasil_test_eog_byteclf_cae_valid_only.csv](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae_valid_only.csv) | 10 | uji per SNR | — |
| 43 | [history_eog_byteclf_cae.csv](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/history_eog_byteclf_cae.csv) | 5 | history/validasi | — |
| 44 | [ringkasan_eog_byteclf_cae.csv](../../experiments/draft/kaggle_byteclf_cae/byteclf_cae_outputs/ringkasan_eog_byteclf_cae.csv) | 1 | ringkasan/komparasi | — |
| 45 | [hasil_test_eog_byteclf_unet.csv](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet.csv) | 10 | uji per SNR | — |
| 46 | [hasil_test_eog_byteclf_unet_valid_only.csv](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet_valid_only.csv) | 10 | uji per SNR | — |
| 47 | [history_eog_byteclf_unet.csv](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/history_eog_byteclf_unet.csv) | 100 | history/validasi | — |
| 48 | [ringkasan_eog_byteclf_unet.csv](../../experiments/draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/ringkasan_eog_byteclf_unet.csv) | 1 | ringkasan/komparasi | — |
| 49 | [hasil_test_emg_byteclf_unet.csv](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet.csv) | 10 | uji per SNR | — |
| 50 | [hasil_test_emg_byteclf_unet_valid_only.csv](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet_valid_only.csv) | 10 | uji per SNR | — |
| 51 | [history_emg_byteclf_unet.csv](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/history_emg_byteclf_unet.csv) | 100 | history/validasi | — |
| 52 | [ringkasan_emg_byteclf_unet.csv](../../experiments/draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/ringkasan_emg_byteclf_unet.csv) | 1 | ringkasan/komparasi | — |
| 53 | [hasil_test_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | — |
| 54 | [hasil_test_eog_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 55 | [history_emg_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 56 | [history_eog_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 57 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | — |
| 58 | [ringkasan_rata_rata_eog_emg_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | — |
| 59 | [hasil_test_emg_mini_dncnn_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_emg_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | — |
| 60 | [hasil_test_eog_mini_dncnn_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_eog_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | — |
| 61 | [history_emg_mini_dncnn_square_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_emg_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | — |
| 62 | [history_eog_mini_dncnn_square_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_eog_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | — |
| 63 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) | 20 | uji per SNR | — |
| 64 | [ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) | 2 | ringkasan/komparasi | — |
| 65 | [hasil_test_emg_mini_dncnn_morton.csv](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_emg_mini_dncnn_morton.csv) | 10 | uji per SNR | — |
| 66 | [hasil_test_eog_mini_dncnn_morton.csv](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_eog_mini_dncnn_morton.csv) | 10 | uji per SNR | — |
| 67 | [history_emg_mini_dncnn_morton_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_emg_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | — |
| 68 | [history_eog_mini_dncnn_morton_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_eog_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | — |
| 69 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) | 20 | uji per SNR | — |
| 70 | [ringkasan_rata_rata_eog_emg_100ep_morton.csv](../../experiments/draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) | 2 | ringkasan/komparasi | — |
| 71 | [hasil_test_emg_mini_dncnn_raster.csv](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_emg_mini_dncnn_raster.csv) | 10 | uji per SNR | — |
| 72 | [hasil_test_eog_mini_dncnn_raster.csv](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_eog_mini_dncnn_raster.csv) | 10 | uji per SNR | — |
| 73 | [history_emg_mini_dncnn_raster_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_emg_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | — |
| 74 | [history_eog_mini_dncnn_raster_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_eog_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | — |
| 75 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) | 20 | uji per SNR | — |
| 76 | [ringkasan_rata_rata_eog_emg_100ep_raster.csv](../../experiments/draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) | 2 | ringkasan/komparasi | — |
| 77 | [hasil_test_emg_mini_dncnn_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_emg_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | — |
| 78 | [hasil_test_eog_mini_dncnn_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_eog_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | — |
| 79 | [history_emg_mini_dncnn_fermat_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_emg_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | — |
| 80 | [history_eog_mini_dncnn_fermat_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_eog_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | — |
| 81 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) | 20 | uji per SNR | — |
| 82 | [ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) | 2 | ringkasan/komparasi | — |
| 83 | [hasil_test_emg_mini_dncnn_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_emg_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | — |
| 84 | [hasil_test_eog_mini_dncnn_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_eog_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | — |
| 85 | [history_emg_mini_dncnn_vogel_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_emg_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | — |
| 86 | [history_eog_mini_dncnn_vogel_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_eog_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | — |
| 87 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) | 20 | uji per SNR | — |
| 88 | [ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) | 2 | ringkasan/komparasi | — |
| 89 | [hasil_test_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | — |
| 90 | [hasil_test_eog_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 91 | [history_emg_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 92 | [history_eog_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 93 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | — |
| 94 | [ringkasan_rata_rata_eog_emg_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | — |
| 95 | [hasil_test_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | sama dengan #53 |
| 96 | [hasil_test_eog_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | sama dengan #54 |
| 97 | [history_emg_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #55 |
| 98 | [history_eog_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #56 |
| 99 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | sama dengan #57 |
| 100 | [ringkasan_rata_rata_eog_emg_100ep.csv](../../experiments/draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | sama dengan #58 |
| 101 | [hasil_test_eog_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 102 | [perbandingan_plain_cnn_vs_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn/mini_dncnn_outputs/perbandingan_plain_cnn_vs_mini_dncnn.csv) | 10 | uji per SNR | — |
| 103 | [hasil_test_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | — |
| 104 | [hasil_test_eog_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 105 | [history_emg_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 106 | [history_eog_mini_dncnn_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 107 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | — |
| 108 | [ringkasan_rata_rata_eog_emg_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | — |
| 109 | [hasil_test_emg_mini_dncnn_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_emg_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | sama dengan #59 |
| 110 | [hasil_test_eog_mini_dncnn_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_eog_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | sama dengan #60 |
| 111 | [history_emg_mini_dncnn_square_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_emg_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | sama dengan #61 |
| 112 | [history_eog_mini_dncnn_square_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_eog_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | sama dengan #62 |
| 113 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) | 20 | uji per SNR | sama dengan #63 |
| 114 | [ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) | 2 | ringkasan/komparasi | sama dengan #64 |
| 115 | [hasil_test_emg_mini_dncnn_morton.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_emg_mini_dncnn_morton.csv) | 10 | uji per SNR | sama dengan #65 |
| 116 | [hasil_test_eog_mini_dncnn_morton.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_eog_mini_dncnn_morton.csv) | 10 | uji per SNR | sama dengan #66 |
| 117 | [history_emg_mini_dncnn_morton_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_emg_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | sama dengan #67 |
| 118 | [history_eog_mini_dncnn_morton_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_eog_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | sama dengan #68 |
| 119 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) | 20 | uji per SNR | sama dengan #69 |
| 120 | [ringkasan_rata_rata_eog_emg_100ep_morton.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) | 2 | ringkasan/komparasi | sama dengan #70 |
| 121 | [hasil_test_emg_mini_dncnn_raster.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_emg_mini_dncnn_raster.csv) | 10 | uji per SNR | sama dengan #71 |
| 122 | [hasil_test_eog_mini_dncnn_raster.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_eog_mini_dncnn_raster.csv) | 10 | uji per SNR | sama dengan #72 |
| 123 | [history_emg_mini_dncnn_raster_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_emg_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | sama dengan #73 |
| 124 | [history_eog_mini_dncnn_raster_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_eog_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | sama dengan #74 |
| 125 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) | 20 | uji per SNR | sama dengan #75 |
| 126 | [ringkasan_rata_rata_eog_emg_100ep_raster.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) | 2 | ringkasan/komparasi | sama dengan #76 |
| 127 | [hasil_test_emg_mini_dncnn_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_emg_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | sama dengan #77 |
| 128 | [hasil_test_eog_mini_dncnn_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_eog_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | sama dengan #78 |
| 129 | [history_emg_mini_dncnn_fermat_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_emg_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | sama dengan #79 |
| 130 | [history_eog_mini_dncnn_fermat_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_eog_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | sama dengan #80 |
| 131 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) | 20 | uji per SNR | sama dengan #81 |
| 132 | [ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) | 2 | ringkasan/komparasi | sama dengan #82 |
| 133 | [hasil_test_emg_mini_dncnn_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_emg_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | sama dengan #83 |
| 134 | [hasil_test_eog_mini_dncnn_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_eog_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | sama dengan #84 |
| 135 | [history_emg_mini_dncnn_vogel_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_emg_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | sama dengan #85 |
| 136 | [history_eog_mini_dncnn_vogel_spiral_100ep.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_eog_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | sama dengan #86 |
| 137 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) | 20 | uji per SNR | sama dengan #87 |
| 138 | [ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv](../../experiments/draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) | 2 | ringkasan/komparasi | sama dengan #88 |
| 139 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_none/history.csv) | 100 | history/validasi | — |
| 140 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 141 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_robust/history.csv) | 100 | history/validasi | — |
| 142 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 143 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_zscore/history.csv) | 100 | history/validasi | — |
| 144 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 145 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_none/history.csv) | 100 | history/validasi | — |
| 146 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 147 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_robust/history.csv) | 100 | history/validasi | — |
| 148 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 149 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_zscore/history.csv) | 100 | history/validasi | — |
| 150 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 151 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_none/history.csv) | 100 | history/validasi | — |
| 152 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 153 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_robust/history.csv) | 100 | history/validasi | — |
| 154 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 155 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_zscore/history.csv) | 100 | history/validasi | — |
| 156 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 157 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_none/history.csv) | 100 | history/validasi | — |
| 158 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 159 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_robust/history.csv) | 100 | history/validasi | — |
| 160 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 161 | [history.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_zscore/history.csv) | 100 | history/validasi | — |
| 162 | [test_by_snr.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 163 | [validation_runs.csv](../../experiments/draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/validation_runs.csv) | 12 | ringkasan/komparasi | — |
| 164 | [hasil_test_eog_plain_2d_cnn.csv](../../experiments/draft/kaggle_plain_2d_cnn/plain_cnn_outputs/hasil_test_eog_plain_2d_cnn.csv) | 10 | uji per SNR | — |
| 165 | [hasil_test_emg_cae_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_cae_base256.csv) | 10 | uji per SNR | — |
| 166 | [hasil_test_emg_dncnn_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_dncnn_base256.csv) | 10 | uji per SNR | — |
| 167 | [hasil_test_emg_unet_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_unet_base256.csv) | 10 | uji per SNR | — |
| 168 | [hasil_test_eog_cae_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_cae_base256.csv) | 10 | uji per SNR | — |
| 169 | [hasil_test_eog_dncnn_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_dncnn_base256.csv) | 10 | uji per SNR | — |
| 170 | [hasil_test_eog_unet_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_unet_base256.csv) | 10 | uji per SNR | — |
| 171 | [history_emg_cae_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_emg_cae_base256.csv) | 5 | history/validasi | — |
| 172 | [history_emg_dncnn_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_emg_dncnn_base256.csv) | 5 | history/validasi | — |
| 173 | [history_emg_unet_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_emg_unet_base256.csv) | 5 | history/validasi | — |
| 174 | [history_eog_cae_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_eog_cae_base256.csv) | 5 | history/validasi | — |
| 175 | [history_eog_dncnn_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_eog_dncnn_base256.csv) | 5 | history/validasi | — |
| 176 | [history_eog_unet_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_eog_unet_base256.csv) | 5 | history/validasi | — |
| 177 | [rekap_semua_model_eog_emg_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | 60 | uji per SNR | — |
| 178 | [ringkasan_rata_rata_semua_model_base256.csv](../../experiments/draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | 6 | ringkasan/komparasi | — |
| 179 | [hasil_test_emg_pure_rgba_dncnn.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/hasil_test_emg_pure_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 180 | [hasil_test_eog_pure_rgba_dncnn.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/hasil_test_eog_pure_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 181 | [history_emg_pure_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/history_emg_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 182 | [history_eog_pure_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/history_eog_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 183 | [rekap_hasil_100ep_pure_rgba_eog_emg.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/rekap_hasil_100ep_pure_rgba_eog_emg.csv) | 20 | uji per SNR | — |
| 184 | [ringkasan_rata_rata_pure_rgba_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv) | 2 | ringkasan/komparasi | — |
| 185 | [hasil_test_emg_pure_rgba_dncnn.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/hasil_test_emg_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #179 |
| 186 | [hasil_test_eog_pure_rgba_dncnn.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/hasil_test_eog_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #180 |
| 187 | [history_emg_pure_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/history_emg_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #181 |
| 188 | [history_eog_pure_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/history_eog_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #182 |
| 189 | [rekap_hasil_100ep_pure_rgba_eog_emg.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/rekap_hasil_100ep_pure_rgba_eog_emg.csv) | 20 | uji per SNR | sama dengan #183 |
| 190 | [ringkasan_rata_rata_pure_rgba_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv) | 2 | ringkasan/komparasi | sama dengan #184 |
| 191 | [hasil_test_emg_pure_rgba_dncnn.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/hasil_test_emg_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #179 |
| 192 | [hasil_test_eog_pure_rgba_dncnn.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/hasil_test_eog_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #180 |
| 193 | [history_emg_pure_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/history_emg_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #181 |
| 194 | [history_eog_pure_rgba_dncnn_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/history_eog_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #182 |
| 195 | [rekap_hasil_100ep_pure_rgba_eog_emg.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/rekap_hasil_100ep_pure_rgba_eog_emg.csv) | 20 | uji per SNR | sama dengan #183 |
| 196 | [ringkasan_rata_rata_pure_rgba_100ep.csv](../../experiments/draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv) | 2 | ringkasan/komparasi | sama dengan #184 |
| 197 | [01_emg.csv](../../experiments/draft/latex_eeg_mapping_paper/data/01_emg.csv) | 10 | uji per SNR | — |
| 198 | [01_eog.csv](../../experiments/draft/latex_eeg_mapping_paper/data/01_eog.csv) | 10 | uji per SNR | — |
| 199 | [01_summary.csv](../../experiments/draft/latex_eeg_mapping_paper/data/01_summary.csv) | 2 | ringkasan/komparasi | — |
| 200 | [02_emg.csv](../../experiments/draft/latex_eeg_mapping_paper/data/02_emg.csv) | 10 | uji per SNR | — |
| 201 | [02_eog.csv](../../experiments/draft/latex_eeg_mapping_paper/data/02_eog.csv) | 10 | uji per SNR | — |
| 202 | [02_summary.csv](../../experiments/draft/latex_eeg_mapping_paper/data/02_summary.csv) | 2 | ringkasan/komparasi | — |
| 203 | [03_emg.csv](../../experiments/draft/latex_eeg_mapping_paper/data/03_emg.csv) | 10 | uji per SNR | — |
| 204 | [03_eog.csv](../../experiments/draft/latex_eeg_mapping_paper/data/03_eog.csv) | 10 | uji per SNR | — |
| 205 | [03_summary.csv](../../experiments/draft/latex_eeg_mapping_paper/data/03_summary.csv) | 2 | ringkasan/komparasi | — |
| 206 | [04_emg.csv](../../experiments/draft/latex_eeg_mapping_paper/data/04_emg.csv) | 10 | uji per SNR | — |
| 207 | [04_eog.csv](../../experiments/draft/latex_eeg_mapping_paper/data/04_eog.csv) | 10 | uji per SNR | — |
| 208 | [04_summary.csv](../../experiments/draft/latex_eeg_mapping_paper/data/04_summary.csv) | 2 | ringkasan/komparasi | — |
| 209 | [05_emg.csv](../../experiments/draft/latex_eeg_mapping_paper/data/05_emg.csv) | 10 | uji per SNR | — |
| 210 | [05_eog.csv](../../experiments/draft/latex_eeg_mapping_paper/data/05_eog.csv) | 10 | uji per SNR | — |
| 211 | [05_summary.csv](../../experiments/draft/latex_eeg_mapping_paper/data/05_summary.csv) | 2 | ringkasan/komparasi | — |
| 212 | [06_emg.csv](../../experiments/draft/latex_eeg_mapping_paper/data/06_emg.csv) | 10 | uji per SNR | — |
| 213 | [06_eog.csv](../../experiments/draft/latex_eeg_mapping_paper/data/06_eog.csv) | 10 | uji per SNR | — |
| 214 | [06_summary.csv](../../experiments/draft/latex_eeg_mapping_paper/data/06_summary.csv) | 2 | ringkasan/komparasi | — |
| 215 | [local_comparators.csv](../../experiments/draft/latex_eeg_mapping_paper/data/local_comparators.csv) | 6 | ringkasan/komparasi | — |
| 216 | [reference.csv](../../experiments/draft/latex_eeg_mapping_paper/data/reference.csv) | 8 | ringkasan/komparasi | — |
| 217 | [hasil_test_emg_fermat_spiral_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_fermat_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 218 | [hasil_test_emg_hilbert_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_hilbert_max_abs.csv) | 10 | uji per SNR | — |
| 219 | [hasil_test_emg_morton_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_morton_max_abs.csv) | 10 | uji per SNR | — |
| 220 | [hasil_test_emg_raster_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_raster_max_abs.csv) | 10 | uji per SNR | — |
| 221 | [hasil_test_emg_square_spiral_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_square_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 222 | [hasil_test_emg_vogel_spiral_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_vogel_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 223 | [hasil_test_eog_fermat_spiral_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_fermat_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 224 | [hasil_test_eog_hilbert_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_hilbert_max_abs.csv) | 10 | uji per SNR | — |
| 225 | [hasil_test_eog_morton_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_morton_max_abs.csv) | 10 | uji per SNR | — |
| 226 | [hasil_test_eog_raster_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_raster_max_abs.csv) | 10 | uji per SNR | — |
| 227 | [hasil_test_eog_square_spiral_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_square_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 228 | [hasil_test_eog_vogel_spiral_max_abs.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_vogel_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 229 | [history_emg_fermat_spiral_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_fermat_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 230 | [history_emg_hilbert_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_hilbert_max_abs_100ep.csv) | 100 | history/validasi | — |
| 231 | [history_emg_morton_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_morton_max_abs_100ep.csv) | 100 | history/validasi | — |
| 232 | [history_emg_raster_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_raster_max_abs_100ep.csv) | 100 | history/validasi | — |
| 233 | [history_emg_square_spiral_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_square_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 234 | [history_emg_vogel_spiral_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_vogel_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 235 | [history_eog_fermat_spiral_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_fermat_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 236 | [history_eog_hilbert_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_hilbert_max_abs_100ep.csv) | 100 | history/validasi | — |
| 237 | [history_eog_morton_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_morton_max_abs_100ep.csv) | 100 | history/validasi | — |
| 238 | [history_eog_raster_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_raster_max_abs_100ep.csv) | 100 | history/validasi | — |
| 239 | [history_eog_square_spiral_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_square_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 240 | [history_eog_vogel_spiral_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_vogel_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 241 | [rekap_detail_per_snr_6_mapping_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | 120 | uji per SNR | — |
| 242 | [ringkasan_6_mapping_max_abs_100ep.csv](../../experiments/draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | 12 | ringkasan/komparasi | — |
| 243 | [hasil_test_emg_fermat_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_fermat_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 244 | [hasil_test_emg_hilbert_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_hilbert_final_v5.csv) | 10 | uji per SNR | — |
| 245 | [hasil_test_emg_morton_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_morton_final_v5.csv) | 10 | uji per SNR | — |
| 246 | [hasil_test_emg_raster_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_raster_final_v5.csv) | 10 | uji per SNR | — |
| 247 | [hasil_test_emg_square_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_square_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 248 | [hasil_test_emg_vogel_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_vogel_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 249 | [hasil_test_eog_fermat_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_fermat_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 250 | [hasil_test_eog_hilbert_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_hilbert_final_v5.csv) | 10 | uji per SNR | — |
| 251 | [hasil_test_eog_morton_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_morton_final_v5.csv) | 10 | uji per SNR | — |
| 252 | [hasil_test_eog_raster_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_raster_final_v5.csv) | 10 | uji per SNR | — |
| 253 | [hasil_test_eog_square_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_square_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 254 | [hasil_test_eog_vogel_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_vogel_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 255 | [history_emg_fermat_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_fermat_spiral_final_v5.csv) | 60 | history/validasi | — |
| 256 | [history_emg_hilbert_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_hilbert_final_v5.csv) | 47 | history/validasi | — |
| 257 | [history_emg_morton_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_morton_final_v5.csv) | 33 | history/validasi | — |
| 258 | [history_emg_raster_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_raster_final_v5.csv) | 32 | history/validasi | — |
| 259 | [history_emg_square_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_square_spiral_final_v5.csv) | 32 | history/validasi | — |
| 260 | [history_emg_vogel_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_vogel_spiral_final_v5.csv) | 60 | history/validasi | — |
| 261 | [history_eog_fermat_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_fermat_spiral_final_v5.csv) | 42 | history/validasi | — |
| 262 | [history_eog_hilbert_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_hilbert_final_v5.csv) | 28 | history/validasi | — |
| 263 | [history_eog_morton_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_morton_final_v5.csv) | 22 | history/validasi | — |
| 264 | [history_eog_raster_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_raster_final_v5.csv) | 23 | history/validasi | — |
| 265 | [history_eog_square_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_square_spiral_final_v5.csv) | 27 | history/validasi | — |
| 266 | [history_eog_vogel_spiral_final_v5.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_vogel_spiral_final_v5.csv) | 40 | history/validasi | — |
| 267 | [rekap_detail_per_snr_final_v5_eog_emg.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | 160 | uji per SNR | — |
| 268 | [ringkasan_final_v5_eog_emg.csv](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | 16 | ringkasan/komparasi | — |
| 269 | [hasil_test_emg_fermat_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_fermat_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 270 | [hasil_test_emg_hilbert_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_hilbert_topo_v4.csv) | 10 | uji per SNR | — |
| 271 | [hasil_test_emg_morton_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_morton_topo_v4.csv) | 10 | uji per SNR | — |
| 272 | [hasil_test_emg_raster_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_raster_topo_v4.csv) | 10 | uji per SNR | — |
| 273 | [hasil_test_emg_square_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_square_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 274 | [hasil_test_emg_vogel_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_vogel_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 275 | [hasil_test_eog_fermat_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_fermat_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 276 | [hasil_test_eog_hilbert_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_hilbert_topo_v4.csv) | 10 | uji per SNR | — |
| 277 | [hasil_test_eog_morton_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_morton_topo_v4.csv) | 10 | uji per SNR | — |
| 278 | [hasil_test_eog_raster_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_raster_topo_v4.csv) | 10 | uji per SNR | — |
| 279 | [hasil_test_eog_square_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_square_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 280 | [hasil_test_eog_vogel_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_vogel_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 281 | [history_emg_fermat_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_fermat_spiral_topo_v4.csv) | 22 | history/validasi | — |
| 282 | [history_emg_hilbert_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_hilbert_topo_v4.csv) | 20 | history/validasi | — |
| 283 | [history_emg_morton_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_morton_topo_v4.csv) | 20 | history/validasi | — |
| 284 | [history_emg_raster_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_raster_topo_v4.csv) | 18 | history/validasi | — |
| 285 | [history_emg_square_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_square_spiral_topo_v4.csv) | 19 | history/validasi | — |
| 286 | [history_emg_vogel_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_vogel_spiral_topo_v4.csv) | 22 | history/validasi | — |
| 287 | [history_eog_fermat_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_fermat_spiral_topo_v4.csv) | 38 | history/validasi | — |
| 288 | [history_eog_hilbert_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_hilbert_topo_v4.csv) | 22 | history/validasi | — |
| 289 | [history_eog_morton_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_morton_topo_v4.csv) | 22 | history/validasi | — |
| 290 | [history_eog_raster_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_raster_topo_v4.csv) | 19 | history/validasi | — |
| 291 | [history_eog_square_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_square_spiral_topo_v4.csv) | 26 | history/validasi | — |
| 292 | [history_eog_vogel_spiral_topo_v4.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_vogel_spiral_topo_v4.csv) | 43 | history/validasi | — |
| 293 | [rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | 120 | uji per SNR | — |
| 294 | [ringkasan_6_mapping_topo_v4_eog_emg.csv](../../experiments/draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | 12 | ringkasan/komparasi | — |
| 295 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-1-simple-cnn-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 296 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-1-simple-cnn-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | — |
| 297 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-1-simple-cnn-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 298 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-1-simple-cnn-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 299 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-2-complex-rescnn-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 300 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-2-complex-rescnn-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 301 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-2-complex-rescnn-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 302 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-2-complex-rescnn-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 303 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-3-deepseparator-asli-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 304 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-3-deepseparator-asli-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 305 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-3-deepseparator-asli-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 306 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-3-deepseparator-asli-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 307 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-4-eegdnet-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 308 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-4-eegdnet-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 309 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-4-eegdnet-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 310 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-4-eegdnet-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 311 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-5-duocl-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 312 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-5-duocl-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 313 | [eeg_plot_points_snr_-5.csv](../../experiments/draft/sota_outputs/benchmark-sota-5-duocl-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 314 | [thresh.csv](../../experiments/draft/sota_outputs/benchmark-sota-5-duocl-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 315 | [hasil_test_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 316 | [hasil_test_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 317 | [history_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/history_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 318 | [history_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/history_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 319 | [rekap_hasil_dosen_cae_eog_emg.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/rekap_hasil_dosen_cae_eog_emg.csv) | 20 | uji per SNR | — |
| 320 | [ringkasan_rata_rata_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/ringkasan_rata_rata_dosen_cae.csv) | 2 | ringkasan/komparasi | — |
| 321 | [hasil_test_fermat_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 322 | [hasil_test_fermat_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 323 | [hasil_test_morton_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 324 | [hasil_test_morton_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 325 | [hasil_test_raster_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 326 | [hasil_test_raster_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 327 | [hasil_test_square_spiral_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 328 | [hasil_test_square_spiral_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 329 | [hasil_test_vogel_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 330 | [hasil_test_vogel_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 331 | [history_fermat_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_fermat_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 332 | [history_fermat_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_fermat_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 333 | [history_morton_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_morton_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 334 | [history_morton_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_morton_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 335 | [history_raster_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_raster_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 336 | [history_raster_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_raster_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 337 | [history_square_spiral_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_square_spiral_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 338 | [history_square_spiral_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_square_spiral_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 339 | [history_vogel_emg_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_vogel_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 340 | [history_vogel_eog_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_vogel_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 341 | [rekap_hasil_5_mappings_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | 100 | uji per SNR | — |
| 342 | [ringkasan_5_mappings_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | 10 | ringkasan/komparasi | — |
| 343 | [ringkasan_6_mappings_lengkap_dosen_cae.csv](../../experiments/kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | 12 | ringkasan/komparasi | — |
| 344 | [hasil_test_fermat_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 345 | [hasil_test_fermat_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 346 | [hasil_test_hilbert_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 347 | [hasil_test_hilbert_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 348 | [hasil_test_morton_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 349 | [hasil_test_morton_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 350 | [hasil_test_raster_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 351 | [hasil_test_raster_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 352 | [hasil_test_square_spiral_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 353 | [hasil_test_square_spiral_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 354 | [hasil_test_vogel_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 355 | [hasil_test_vogel_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 356 | [history_fermat_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_fermat_emg_iso_unet.csv) | 100 | history/validasi | — |
| 357 | [history_fermat_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_fermat_eog_iso_unet.csv) | 100 | history/validasi | — |
| 358 | [history_hilbert_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_hilbert_emg_iso_unet.csv) | 100 | history/validasi | — |
| 359 | [history_hilbert_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_hilbert_eog_iso_unet.csv) | 100 | history/validasi | — |
| 360 | [history_morton_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_morton_emg_iso_unet.csv) | 100 | history/validasi | — |
| 361 | [history_morton_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_morton_eog_iso_unet.csv) | 100 | history/validasi | — |
| 362 | [history_raster_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_raster_emg_iso_unet.csv) | 100 | history/validasi | — |
| 363 | [history_raster_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_raster_eog_iso_unet.csv) | 100 | history/validasi | — |
| 364 | [history_square_spiral_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_square_spiral_emg_iso_unet.csv) | 100 | history/validasi | — |
| 365 | [history_square_spiral_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_square_spiral_eog_iso_unet.csv) | 100 | history/validasi | — |
| 366 | [history_vogel_emg_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_vogel_emg_iso_unet.csv) | 100 | history/validasi | — |
| 367 | [history_vogel_eog_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_vogel_eog_iso_unet.csv) | 100 | history/validasi | — |
| 368 | [rekap_hasil_6_mappings_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | 120 | uji per SNR | — |
| 369 | [ringkasan_6_mappings_iso_unet.csv](../../experiments/kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | 12 | ringkasan/komparasi | — |
| 370 | [hasil_test_fermat_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 371 | [hasil_test_fermat_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 372 | [hasil_test_hilbert_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 373 | [hasil_test_hilbert_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 374 | [hasil_test_morton_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 375 | [hasil_test_morton_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 376 | [hasil_test_raster_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 377 | [hasil_test_raster_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 378 | [hasil_test_square_spiral_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 379 | [hasil_test_square_spiral_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 380 | [hasil_test_vogel_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 381 | [hasil_test_vogel_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 382 | [history_fermat_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_fermat_emg_patch_attn.csv) | 100 | history/validasi | — |
| 383 | [history_fermat_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_fermat_eog_patch_attn.csv) | 100 | history/validasi | — |
| 384 | [history_hilbert_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_hilbert_emg_patch_attn.csv) | 100 | history/validasi | — |
| 385 | [history_hilbert_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_hilbert_eog_patch_attn.csv) | 100 | history/validasi | — |
| 386 | [history_morton_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_morton_emg_patch_attn.csv) | 100 | history/validasi | — |
| 387 | [history_morton_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_morton_eog_patch_attn.csv) | 100 | history/validasi | — |
| 388 | [history_raster_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_raster_emg_patch_attn.csv) | 100 | history/validasi | — |
| 389 | [history_raster_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_raster_eog_patch_attn.csv) | 100 | history/validasi | — |
| 390 | [history_square_spiral_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_square_spiral_emg_patch_attn.csv) | 100 | history/validasi | — |
| 391 | [history_square_spiral_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_square_spiral_eog_patch_attn.csv) | 100 | history/validasi | — |
| 392 | [history_vogel_emg_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_vogel_emg_patch_attn.csv) | 100 | history/validasi | — |
| 393 | [history_vogel_eog_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_vogel_eog_patch_attn.csv) | 100 | history/validasi | — |
| 394 | [rekap_hasil_6_mappings_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | 120 | uji per SNR | — |
| 395 | [ringkasan_6_mappings_patch_attn.csv](../../experiments/kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | 12 | ringkasan/komparasi | — |
| 396 | [benchmark_circular_comparison.csv](../../outputs/circular_outputs/benchmark_circular_comparison.csv) | 14 | ringkasan/komparasi | — |
| 397 | [benchmark_comparison.csv](../../outputs/comparison_outputs/benchmark_comparison.csv) | 12 | ringkasan/komparasi | — |
| 398 | [hasil_test_duocl_emg.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_emg.csv) | 10 | uji per SNR | — |
| 399 | [hasil_test_duocl_eog.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_eog.csv) | 10 | uji per SNR | — |
| 400 | [hasil_test_gctnet_emg.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_emg.csv) | 10 | uji per SNR | — |
| 401 | [hasil_test_gctnet_eog.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_eog.csv) | 10 | uji per SNR | — |
| 402 | [hasil_test_stft2d_unet_emg.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_emg.csv) | 10 | uji per SNR | — |
| 403 | [hasil_test_stft2d_unet_eog.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_eog.csv) | 10 | uji per SNR | — |
| 404 | [history_duocl_emg.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/history_duocl_emg.csv) | 100 | history/validasi | — |
| 405 | [history_duocl_eog.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/history_duocl_eog.csv) | 100 | history/validasi | — |
| 406 | [history_gctnet_emg.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/history_gctnet_emg.csv) | 100 | history/validasi | — |
| 407 | [history_gctnet_eog.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/history_gctnet_eog.csv) | 100 | history/validasi | — |
| 408 | [history_stft2d_unet_emg.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/history_stft2d_unet_emg.csv) | 100 | history/validasi | — |
| 409 | [history_stft2d_unet_eog.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/history_stft2d_unet_eog.csv) | 100 | history/validasi | — |
| 410 | [rekap_per_snr_paper_sejenis.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | 60 | uji per SNR | — |
| 411 | [ringkasan_paper_sejenis.csv](../../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | 6 | ringkasan/komparasi | — |
