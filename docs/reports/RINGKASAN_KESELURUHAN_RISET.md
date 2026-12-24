# Ringkasan Keseluruhan Riset di Workspace

## Tujuan dokumen

Dokumen ini menjadi peta utama untuk rangkaian riset di `D:\Tsaqib`: transformasi sinyal EEG 1D menjadi representasi 2D, pemilihan pemetaan spasial, denoising dengan model 2D, evaluasi lintas artefak EOG/EMG, serta penyusunan naskah tesis dan paper. Ringkasan ini menyintesis dokumentasi yang tersedia di root dan `docs/`; angka eksperimen terperinci dan konteks tiap eksperimen tetap merujuk pada dokumen sumber yang ditautkan.

> **Catatan batasan:** dokumen ini adalah sintesis atas catatan dan laporan yang ada di workspace, bukan audit ulang seluruh notebook, log, CSV, dan checkpoint. Angka hasil merupakan angka yang dilaporkan pada dokumen eksperimen terkait; gunakan artefak mentah untuk replikasi dan validasi akhir.

## Ringkasan eksekutif

Riset menguji apakah sinyal EEG/artefak dapat disusun pada kisi 2D dan diproses oleh arsitektur denoising 2D, dengan perhatian pada tiga hal yang berbeda:

1. **Integritas representasi:** dapatkah sinyal direkonstruksi persis dari citra?
2. **Kesesuaian topologi:** apakah tetangga 2D mencerminkan kedekatan waktu yang berguna bagi model?
3. **Kinerja denoising:** apakah representasi dan arsitektur menghasilkan pemulihan sinyal yang lebih baik pada data uji?

Temuan pentingnya adalah bahwa jawaban atas ketiga pertanyaan tersebut tidak selalu sama. Hilbert RGBA PNG menawarkan representasi kompak dan lossless dengan kontinuitas lintasan yang kuat. Namun, dalam beberapa benchmark denoising pada sinyal berpanjang tetap `N=512`, Raster atau Morton mengungguli Hilbert pada arsitektur tertentu. Karena itu, keunggulan codec Hilbert tidak boleh disamakan dengan klaim bahwa Hilbert selalu menghasilkan skor denoising tertinggi.

Di antara arsitektur yang dilaporkan, `HilbertCAE` sederhana memberi hasil kuat dan stabil pada protokol perbandingan enam pemetaan. `PatchAttentionDenoiser` mengubah hubungan antara arsitektur dan pemetaan: Morton menjadi terbaik untuk EMG pada eksperimen tersebut, sedangkan Raster terbaik untuk EOG. `IsoUNet` menunjukkan ketidakstabilan pada sebagian eksperimen, sehingga hasilnya juga menjadi bukti bahwa rancangan arsitektur, presisi numerik, normalisasi, dan pemetaan perlu dievaluasi bersama.

## Ruang lingkup penelitian

- Transformasi sinyal 1D ke citra/kisi 2D untuk pemrosesan EEG dan penghilangan artefak.
- Representasi lossless melalui pengemasan byte IEEE-754 `float32` pada kanal RGBA PNG.
- Perbandingan pemetaan: Hilbert, Raster, Morton/Z-order, Square Spiral, Fermat Spiral, Vogel/Golden Spiral, serta metode transformasi sinyal-ke-citra dan circular mapping lain.
- Evaluasi dua kelompok kontaminasi: EOG (artefak mata, dominan frekuensi rendah) dan EMG (artefak otot, dominan frekuensi lebih tinggi).
- Evaluasi arsitektur 2D: antara lain Mini-DnCNN, `HilbertCAE`, pipeline U-Net dosen, `PatchAttentionDenoiser`, dan `IsoUNet`.
- Penyusunan metodologi tesis, sintesis literatur, serta draf paper.

## Alur metode dan prinsip evaluasi

Alur umum yang menjadi dasar eksperimen:

`Sinyal bersih + artefak/noise → pembentukan pasangan noisy/clean → pemetaan ke 2D → model denoising → decoding ke 1D → evaluasi`

Untuk pendekatan RGBA, PNG berfungsi sebagai wadah byte yang dapat dibaca ulang; ia bukan sekadar visualisasi amplitudo yang dikuantisasi seperti grayscale 8-bit. Dokumen metodologi menjelaskan tata letak Hilbert, metadata panjang sinyal, dan pembentukan tensor model. Pada eksperimen enam pemetaan yang dilaporkan, keenam metode memakai wadah IEEE-754 RGBA PNG dan dinyatakan bit-exact (`MaxDiff=0`, `Bit-Exact=True`), sehingga perbedaan skor denoising dikaitkan dengan susunan spasial/arsitektur, bukan kuantisasi yang berbeda.

Metrik yang digunakan di berbagai laporan mencakup RMSE, RRMSE temporal/spasial, korelasi Pearson (CC), SNR keluaran, dan perubahan SNR (`ΔSNR`). Untuk menguji transformasi bolak-balik, metrik integritas seperti bit-exact, `MaxDiff`, RMSE/MAE, PRD, dan korelasi juga dibahas. Metrik harus ditafsirkan sesuai definisi dan protokol pada laporan masing-masing; perbandingan lintas eksperimen tidak otomatis sah jika split, jumlah sampel, SNR, epoch, atau pipeline berbeda.

## Sintesis hasil utama

### 1. Integritas representasi dan topologi adalah tujuan berbeda

- Hilbert RGBA PNG dilaporkan mampu mempertahankan bit `float32` secara persis dalam proses encode/decode.
- Dalam benchmark transformasi pada satu sinyal contoh `N=512`, Hilbert memiliki `Max Jump=1` pada lintasan 2D; Raster dan Morton juga dapat lossless, tetapi memiliki diskontinuitas lintasan lebih besar saat berpindah baris/kuadran.
- Keunggulan topologis tersebut adalah karakteristik representasi. Ia tidak menjamin skor denoising terbaik untuk setiap model, panjang sinyal, dan jenis artefak.
- Metode time-frequency dan peta relasional dapat berguna untuk tujuan lain, tetapi sebagian memerlukan inversi numerik, kehilangan fase, atau memiliki ukuran kuadratik; kelayakannya untuk rekonstruksi eksak perlu dinilai tersendiri.

### 2. Hasil denoising enam pemetaan bergantung pada arsitektur dan artefak

Dalam laporan `Pipeline Dosen + HilbertCAE`, protokol mengevaluasi 3.400 sampel uji EOG dan 4.520 EMG pada SNR `-7` hingga `+2 dB`. Raster dilaporkan peringkat pertama pada kedua jenis artefak: EOG `CC=0.9110`, `ΔSNR=+10.81 dB`; EMG `CC=0.8038`, `ΔSNR=+7.37 dB`. Hilbert tetap berada di antara kandidat, tetapi bukan pemimpin skor pada kondisi tetap tersebut.

Pada `PatchAttentionDenoiser` (patch `4×4`), Raster dilaporkan terbaik untuk EOG (`CC=0.9093`) dan Morton untuk EMG (`CC=0.8017`). Laporan mengaitkan perubahan ini dengan struktur lokal token/patch. Ini menunjukkan pemetaan terbaik dapat berubah ketika operasi model berubah dari konvolusi lokal menjadi patch embedding dan self-attention.

Pada `IsoUNet`, Raster kembali dilaporkan terbaik di EOG (`CC=0.8703`) dan EMG (`CC=0.7750`), sementara beberapa eksperimen mengalami NaN/divergensi. Laporan mengidentifikasi ketiadaan normalisasi pada jalur mixed precision dan batasan filter simetris sebagai kemungkinan penjelasan yang perlu diperlakukan sebagai interpretasi arsitektural, bukan bukti kausal universal.

**Kesimpulan yang aman:** pada benchmark yang tersedia, Raster adalah baseline denoising kuat untuk kisi padat `32×32`; Morton dapat unggul pada konfigurasi patch-attention untuk EMG; Hilbert terutama kuat sebagai pemetaan kontinu, lossless, dan tidak bergantung pada keteraturan periode seperti baris Raster. Pemenang harus ditentukan per arsitektur dan tugas, bukan diasumsikan dari sifat codec saja.

### 3. Panjang sinyal dan kepadatan kisi memengaruhi perbandingan

Laporan membandingkan kisi padat `32×32` dengan pemetaan spiral pada `64×64`. Pada kisi yang lebih besar, sebagian area dapat menjadi padding ketika hanya sebagian piksel memuat sampel aktif. Padding dapat mengubah statistik aktivasi dan luas konteks efektif model; penggunaan kanal mask, validasi penanganan padding, dan konsistensi ukuran masukan menjadi pertimbangan metodologis penting.

Keunggulan Hilbert dalam mendukung urutan spasial kontinu dan panjang dinamis perlu dipisahkan dari skor benchmark yang dijalankan pada panjang tertentu, seperti `N=512`. Klaim generalisasi untuk panjang berbeda memerlukan eksperimen langsung pada beberapa panjang sinyal.

### 4. Kompleksitas model bukan satu-satunya faktor

Laporan pipeline CAE menyebut `HilbertCAE` (153.793 parameter) mengungguli baseline U-Net dosen (sekitar 786 ribu parameter) pada konfigurasi yang diuji. Ini mendukung efisiensi model pada eksperimen tersebut, bukan klaim bahwa model yang lebih kecil selalu lebih unggul. Perbandingan tetap perlu mempertimbangkan protokol training, checkpoint terbaik, stabilitas, dan evaluasi test yang sama.

Patch-attention menghasilkan pola peringkat yang berbeda dan pada beberapa pemetaan mencapai skor kompetitif. IsoUNet menjadi pengingat bahwa penambahan kedalaman atau constraint simetri tidak otomatis meningkatkan hasil; stabilitas numerik, normalisasi, dan kesesuaian induktif model terhadap sinyal harus diuji.

## Implikasi metodologis dan klaim yang disarankan

### Klaim yang didukung laporan saat ini

- Codec Hilbert RGBA yang dijelaskan dalam dokumentasi ditujukan untuk serialisasi sinyal `float32` secara lossless dan ringkas.
- Geometri Hilbert memberikan lintasan bertetangga pada kisi dengan langkah Manhattan satu untuk kurva yang dibangun dengan benar.
- Pada eksperimen komparatif yang dilaporkan, kinerja denoising dipengaruhi interaksi pemetaan, arsitektur, serta jenis artefak.
- Hasil menunjukkan bahwa pemetaan lossless dengan kontinuitas lintasan terbaik tidak harus menjadi pemetaan dengan skor denoising terbaik pada model tertentu.
- `HilbertCAE` merupakan kandidat model ringkas yang kuat dalam eksperimen yang dilaporkan; Raster merupakan baseline penting dan Morton layak diuji pada tokenisasi patch.

### Klaim yang perlu dibatasi atau diuji lebih lanjut

- Hindari menyebut Hilbert “unggul mutlak” dalam denoising berdasarkan benchmark codec atau satu sampel. Bedakan klaim representasi dari klaim downstream.
- Hindari menyatakan hubungan kausal antara patch utuh dan peningkatan performa tanpa ablation terkontrol, beberapa seed, dan analisis ketidakpastian.
- Jangan menyamaratakan angka dari eksperimen berbeda. Catat split data, jumlah sampel, SNR, epoch, seed, checkpoint, presisi, dan alur PNG fisik untuk tiap tabel.
- Klaim “novelty” dan “belum pernah ada” perlu diverifikasi melalui pencarian literatur terkini dan pemeriksaan referensi primer.
- Periksa ulang semua angka, nama model, hitungan parameter, dan detail paper pada artefak mentah serta sumber primer sebelum dimasukkan ke publikasi.

## Prioritas eksperimen lanjutan

1. **Ablation terkontrol pemetaan × arsitektur:** gunakan split, seed, optimizer, jumlah update, checkpoint, dan pipeline evaluasi identik; laporkan variasi antar-seed.
2. **Uji panjang sinyal:** evaluasi beberapa `N`, termasuk panjang yang bukan kelipatan lebar grid, untuk menguji klaim panjang dinamis dan dampak padding.
3. **Ablation patch/token:** bandingkan Hilbert dan Morton dengan tokenisasi yang mengendalikan orientasi internal, serta Raster dengan beberapa ukuran patch.
4. **Stabilitas numerik:** uji AMP vs FP32, normalisasi, clipping, learning rate, dan early stopping untuk mengisolasi penyebab NaN/divergensi.
5. **Analisis statistik:** sertakan interval kepercayaan atau sebaran antar-seed dan uji statistik yang sesuai, bukan hanya peringkat rata-rata.
6. **Validasi data dan kebocoran:** dokumentasikan pemisahan berbasis subjek/epoch bila relevan, pasangan noisy-clean, dan seluruh preprocessing yang dihitung dari data.
7. **Reproduksibilitas:** arsipkan konfigurasi, versi pustaka, seed, hash dataset, notebook bersih, log, CSV, checkpoint, serta skrip evaluasi.

## Peta dokumentasi dan artefak

### Dokumen sintesis dan metodologi

- [Bab III Metodologi Penelitian Hilbert](../BAB_3_METODOLOGI_PENELITIAN_HILBERT.md) — metodologi inti; salinan terkait juga tersedia di `docs/`.
- [Rekap Komprehensif Pembahasan Riset](../REKAP_KOMPREHENSIF_PEMBAHASAN_RISET.md) — teori, taksonomi, literatur, benchmark awal, dan sintesis.
- [Sintesis Benchmark Sinyal-ke-Citra dan Circular Mapping](../SINTESIS_BENCHMARK_SIGNAL_TO_IMAGE_DAN_CIRCULAR_MAPPING.md) — perbandingan keluarga representasi.
- [Metode Transformasi Sinyal ke Citra](../METODE_TRANSFORMASI_SINYAL_KE_CITRA.md) — uraian metode.
- [Kesimpulan RGBA PNG dan Benchmark Mapping](../KESIMPULAN_FILOSOFI_RGBA_PNG_DAN_BENCHMARK_MAPPING.md) — rasional RGBA dan hasil Mini-DnCNN.
- [Pembahasan Hilbert U-Net](../PEMBAHASAN_HILBERT_UNET.md) — diskusi arsitektur.

### Analisis eksperimen enam pemetaan

- [Pipeline Dosen + HilbertCAE](../ANALISIS_6_MAPPING_PIPELINE_DOSEN_CAE.md) — hasil lintas EOG/EMG dan analisis enam mapping.
- [Patch Attention](../ANALISIS_6_MAPPING_PATCH_ATTENTION.md) — eksperimen patch embedding dan self-attention.
- [IsoUNet](../ANALISIS_6_MAPPING_ISO_UNET.md) — hasil, stabilitas, dan perbandingan arsitektur.
- [ISO-UNet tambahan](../../experiments/kaggle_iso_unet/ANALISIS_6_MAPPING_ISO_UNET.md) dan [Patch Attention tambahan](../../experiments/kaggle_patch_attention/ANALISIS_6_MAPPING_PATCH_ATTENTION.md) — laporan yang berada di direktori eksperimen.

### Draf akademik

- [Draf Tesis Transformasi Hilbert EEG](../DRAFT_TESIS_TRANSFORMASI_HILBERT_EEG.md)
- [Draf Paper Scopus Bahasa Indonesia](../DRAFT_PAPER_SCOPUS_ID.md)
- [Draf Paper Pendahuluan dan Metode](../DRAFT_PAPER_PENDAHULUAN_DAN_METODE.md)
- [Draf Paper Scopus Bahasa Inggris](../DRAFT_PAPER_SCOPUS_EN.md)
- [Draf Paper Transformasi Hilbert](../HILBERT_TRANSFORMATION_PAPER_DRAFT.md)
- [Bab III metodologi di docs](../BAB_3_METODOLOGI_PENELITIAN_HILBERT.md)

### Kode dan eksperimen

- `src/` — codec Hilbert, pipeline/model denoising, dan skrip pengujian/benchmark (lihat [README](../../README.md)).
- `notebooks/` — notebook eksperimen utama, konstruksi data, dan benchmark transformasi.
- `Dataset/` — data yang digunakan workspace; ikuti dokumentasi eksperimen untuk rincian split dan protokol.
- `outputs/`, `checkpoints/`, dan direktori `kaggle_*` — hasil lokal, checkpoint, notebook, log, dan tabel hasil. Beberapa eksperimen telah dipindahkan ke `experiments/draft/`; rujuk path terbaru pada struktur folder.

## Kesimpulan akhir

Riset ini menggabungkan gagasan representasi yang dapat dibalik secara eksak dengan evaluasi empiris model denoising 2D. Hilbert memberi landasan yang kuat untuk pemetaan spasial lossless dan kontinu, tetapi eksperimen yang tersedia menunjukkan bahwa keuntungan downstream bersifat kontekstual. Karena itu, narasi ilmiah paling kuat adalah memisahkan tiga kontribusi: (1) mekanisme serialisasi lossless, (2) karakteristik topologi dan efisiensi tiap pemetaan, dan (3) hasil denoising yang bergantung pada arsitektur serta tipe artefak. Pembandingan lanjutan yang terkontrol dan pelaporan ketidakpastian akan menentukan seberapa jauh hasil saat ini dapat digeneralisasi.
