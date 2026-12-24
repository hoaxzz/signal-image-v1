# BAB III
# METODOLOGI PENELITIAN

Penelitian ini mengevaluasi representasi dua dimensi (2D) dari sinyal *electroencephalography* (EEG) satu kanal untuk tugas pengurangan artefak okular (*electrooculogram*/EOG) dan otot (*electromyogram*/EMG). Seluruh prosedur dirancang secara berurutan agar keutuhan informasi sinyal (uji *lossless* tanpa model) dapat dibedakan secara tegas dari kinerja penghilangan artefak oleh jaringan saraf. Bab ini hanya menyajikan alur, metode, serta kriteria pengujian; seluruh landasan teori dan perumusan matematis simbolik dirujuk langsung ke **Persamaan (2.x)** pada BAB II tanpa ditulis ulang. Diagram alur berikut merangkum keterkaitan Subbab 3.1 hingga 3.6.

```mermaid
flowchart TD
    A["3.1 Dataset (EEGdenoiseNet)"] --> B["3.2 Preprocessing (Pairing, SNR, Split)"]
    B --> C["3.3 Pipeline Umum Konversi 1D ↔ Citra 2D"]
    C --> D["3.4 Skenario & Kriteria Seleksi Transformasi (4 Sumbu)"]
    D --> E["3.5 Model Denoising (Normalisasi, Arsitektur, Latih/Uji)"]
    E --> F["3.6 Evaluasi (Lossless Check & Kinerja Denoising)"]
```

![Diagram alur metodologi penelitian](figures/bab3/tesis_01_penelitian.png)

**Gambar 3.1. Alur metodologi penelitian.** Tahap persiapan data menghasilkan pasangan terkontrol lintas tingkat SNR, kemudian representasi citra disaring melalui protokol *lossless* sebelum dievaluasi pada model denoising seragam.

---

## 3.1 Dataset

Penelitian menggunakan dataset semi-sintetis yang dibentuk dari **EEGdenoiseNet** (Zhang dkk., 2021) melalui salinan Kaggle `akipss/eegdenoisenet`. Dataset ini dipilih karena menyediakan segmen EEG bersih dan artefak fisiologis nyata (EOG serta EMG) secara terpisah sehingga *ground truth* sebelum kontaminasi tersedia untuk evaluasi kuantitatif yang objektif. Seluruh segmen sumber telah tersegmentasi sepanjang 512 sampel dan diproses terpisah per jenis artefak.

**Tabel 3.1. Karakteristik sumber dataset penelitian.**

| Sumber Sinyal | Jumlah Segmen | Panjang Segmen ($N$) | Frekuensi Cuplik | Durasi Segmen | Tipe Data Sumber / Olahan |
|---|---:|---:|---:|---:|---|
| Clean EEG | 4.514 | 512 | 256 Hz (jalur EOG) | 2,0 detik (EOG) | `float64` / `float32` |
| Artefak EOG | 3.400 | 512 | 256 Hz | 2,0 detik | `float64` / `float32` |
| Artefak EMG | 5.598 | 512 | `[PERLU VERIFIKASI]` | `[PERLU VERIFIKASI]` | `float64` / `float32` |

Catatan kode konstruksi data sempat menyebut panjang 1.024 titik dan 512 Hz untuk EMG, namun matriks aktual yang dimuat serta pemeriksaan dimensi kode memakai 512 titik tanpa *resampling*. Karena itu, frekuensi cuplik dan durasi asli EMG mentah, satuan fisik tegangan mentah, serta identitas subjek perekaman ditandai `[PERLU VERIFIKASI]`.

---

## 3.2 Pengolahan Awal Data (Preprocessing)

Tahap pengolahan awal mengubah tiga matriks sumber menjadi pasangan data latih, validasi, dan pengujian yang siap dipetakan. Pada kode aktual (`notebooks/syntetic-data-construction.ipynb` dan `load_splits`), urutan pengerjaan adalah pemasangan segmen (3.2.1), pencampuran multi-SNR (3.2.2), lalu pembagian indeks pasangan (3.2.3). Alur keseluruhan diperlihatkan pada Gambar 3.2.

![Alur prapemrosesan data](figures/bab3/tesis_02_prapemrosesan.png)

**Gambar 3.2. Alur pengolahan awal data.** Setiap sumber distandardisasi dan dipasangkan terlebih dahulu, lalu dicampur pada sepuluh tingkat SNR sebelum dibagi menurut indeks pasangan bersih.

### 3.2.1 Skema Pemasangan Sampel Sinyal

- **Tujuan:** Menyeragamkan skala dasar tiap segmen dan membentuk pasangan satu-ke-satu antara EEG bersih dengan artefak EOG maupun EMG tanpa duplikasi artefak.
- **Langkah-langkah:**
  1. Memuat ketiga berkas sumber (`EEG_all_epochs.npy`, `EOG_all_epochs.npy`, `EMG_all_epochs.npy`) dan memastikan panjang setiap segmen tepat 512 sampel tanpa nilai non-hingga.
  2. Menerapkan standardisasi Z-score per baris pada masing-masing sumber secara terpisah menurut **Persamaan (2.1)**.
  3. Menetapkan jumlah pasangan sebanyak nilai minimum antara jumlah segmen EEG dan jumlah segmen artefak (3.400 untuk EOG; 4.514 untuk EMG).
  4. Mengacak indeks artefak tanpa pengembalian menggunakan generator terpisah `RandomState(42)` untuk tiap tugas, lalu memasangkannya secara berurutan dengan segmen EEG awal.
- **Keluaran:** Pasangan matriks referensi bersih dan artefak terstandardisasi (`EEG`–`EOG` sebanyak 3.400 pasangan; `EEG`–`EMG` sebanyak 4.514 pasangan). Perlu dicatat bahwa 3.400 segmen EEG pada tugas EOG identik dengan 3.400 segmen awal tugas EMG, sehingga kedua tugas selalu dilatih dan dievaluasi terpisah.

### 3.2.2 Pencampuran Sinyal dan Tingkatan Noise (SNR)

- **Tujuan:** Menghasilkan sinyal EEG terkontaminasi pada beragam tingkat keparahan derau secara terkontrol dan dapat direproduksi.
- **Langkah-langkah:**
  1. Menetapkan sepuluh tingkat SNR target, yaitu `−7, −6, −5, −4, −3, −2, −1, 0, +1, +2` dB dengan selang 1 dB.
  2. Untuk setiap pasangan tetap, menghitung daya rata-rata sinyal bersih dan artefak menurut **Persamaan (2.2)** serta memahami definisi SNR campuran menurut **Persamaan (2.3)**.
  3. Menghitung faktor pengali amplitudo artefak per pasangan dan per tingkat SNR menurut **Persamaan (2.4)** (pengali bernilai nol bila daya artefak nol).
  4. Menjumlahkan sinyal bersih dengan artefak berskala menurut **Persamaan (2.5)**, memeriksa SNR aktual terhadap target, dan menyimpan larik dalam presisi `float32`.
- **Keluaran:** Berkas `clean_eeg_all_epochs.npy` dan kamus `linear_synthetic.npy` berisikan sepuluh matriks campuran per tugas (`34.000` segmen EOG dan `45.140` segmen EMG).

### 3.2.3 Pembagian Dataset

- **Tujuan:** Memisahkan himpunan pelatihan, validasi, dan pengujian agar tidak terjadi kebocoran pasangan sinyal lintas tingkat SNR (*data leakage*).
- **Langkah-langkah:**
  1. Memuat `clean_eeg_all_epochs.npy` serta `linear_synthetic.npy` lalu memverifikasi kelengkapan sepuluh kunci SNR (`−7..+2`) dan keutuhan nilai *finite*.
  2. Membagi indeks pasangan bersih secara berurutan dengan rasio **80%** pelatihan, **10%** validasi, dan **sisa (~10%)** pengujian *sebelum* menumpuk kesepuluh tingkat SNR.
  3. Menumpuk kesepuluh tingkat SNR hanya di dalam masing-masing irisan indeks pasangan (`train`, `val`, dan `test`).
  4. Menghitung sidik `SHA-256` gabungan array masukan dan target `train` serta `val` guna memverifikasi keseragaman data lintas *seed* dan lintas kandidat transformasi.
- **Keluaran:** Tiga himpunan saling lepas berdasarkan indeks pasangan bersih. Karena informasi identitas subjek asli tidak tersedia pada berkas dataset, pembagian lintas subjek ditandai `[PERLU VERIFIKASI]`.

---

## 3.3 Konversi Sinyal ke Citra

Subbab ini menjelaskan alur dasar konversi sinyal 1D menjadi representasi citra 2D dan pembacaan baliknya yang berlaku secara umum bagi seluruh kandidat, tanpa menunjuk metode terbaik.

### 3.3.1 Pipeline Umum Transformasi 1D ke 2D

Proses perubahan vektor EEG sepanjang $N$ sampel menjadi matriks/citra 2D mengikuti formulasi umum **Persamaan (2.7)** dan syarat kapasitas **Persamaan (2.8)**. Gambar 3.3 menyajikan alur umum beserta cabang pemeriksaan keunikan alamat (*collision*) dan pengemasan format citra.

```mermaid
flowchart LR
    A["Vektor sinyal 1D (N titik)"] --> B["Tentukan grid H × H & kapasitas"]
    B --> C["Hitung alamat koordinat tiap indeks"]
    C --> D{"Ada collision?"}
    D -- "Ya" --> E["Tangani collision / catat status"]
    D -- "Tidak" --> F["Isi nilai/kanal & padding"]
    E --> F
    F --> G["Simpan citra (bila format berkas) & hasil 2D"]
```

![Pipeline umum transformasi 1D ke citra 2D](figures/bab3/tesis_03_transformasi.png)

**Gambar 3.3. Pipeline umum transformasi sinyal 1D ke citra 2D.** Pemeriksaan keunikan koordinat dan pengemasan nilai dipisahkan agar sumber potensi kehilangan informasi dapat dilacak.

1. Menerima vektor sinyal 1D sepanjang $N$ sampel dengan presisi numerik yang ditetapkan (pada alur utama berupa `float32` hasil normalisasi masukan).
2. Menentukan ukuran grid persegi $H \times H$ dan memeriksa kecukupan kapasitas terhadap jumlah sampel aktif serta slot metadata menurut **Persamaan (2.8)**.
3. Menginisialisasi matriks keluaran beserta penanda posisi aktif (*masker*) bernilai nol sehingga sel kosong (*padding*) dapat dibedakan dari amplitudo nol.
4. Menghitung koordinat `(baris, kolom)` untuk setiap indeks temporal `0..N−1` sesuai aturan pemetaan yang sedang diuji.
5. Memeriksa batas grid dan keunikan alamat menurut **Persamaan (2.9)**; bila kandidat memakai proyeksi kontinu yang menimbulkan tabrakan, menerapkan aturan resolusi sel kosong terdekat menurut **Persamaan (2.20)** (atau mencatat tabrakan apabila kandidat eksplorasi tidak memiliki *resolver*).
6. Mengisi nilai amplitudo atau memecahnya ke kanal citra (misalnya 4-kanal RGBA *little-endian* menurut **Persamaan (2.27)**) serta menyisipkan metadata faktor skala dan panjang sinyal pada slot cadangan.
7. Menyimpan hasil sebagai berkas citra *lossless* (PNG `compress_level=1`) apabila protokol menguji wadah berkas, lalu memverifikasi pembacaan ulang byte sesuai **Persamaan (2.10)**.

### 3.3.2 Rekonstruksi Sinyal (Inverse Mapping)

Rekonstruksi mengembalikan citra/matriks 2D menjadi vektor sinyal 1D sepanjang $N$ sampel dengan alur terbalik yang digambarkan pada Gambar 3.4.

![Pipeline rekonstruksi inverse mapping](figures/bab3/tesis_04_invers.png)

**Gambar 3.4. Alur rekonstruksi sinyal 1D dari representasi citra 2D.** Jalur uji *lossless* membandingkan keluaran langsung terhadap deret sebelum pengemasan, sedangkan jalur denoising meneruskan vektor ke gerbang fusi model.

1. Membangun ulang tabel alamat aktif (*lookup table*/LUT) menggunakan metode pemetaan, ukuran grid, dan panjang sinyal $N$ yang identik dengan tahap transformasi.
2. Membaca berkas citra (jika menggunakan PNG) dan menggabungkan kembali kanal warna/byte menjadi nilai numerik `float32` atau melakukan dekuantisasi sesuai skema kandidat.
3. Mengekstrak hanya $N$ nilai pada posisi aktif menurut urutan indeks temporal asli sesuai **Persamaan (2.33)** serta mengabaikan seluruh sel *padding* dan metadata.
4. Membentuk kembali vektor sinyal 1D berukuran $N$ untuk keperluan uji *round-trip* tanpa model atau sebagai keluaran cabang spasial menuju fusi model.

---

## 3.4 Skenario dan Kriteria Pemilihan Metode Transformasi Sinyal ke Citra

Subbab ini merupakan **protokol penyaringan** untuk mengevaluasi berbagai kandidat transformasi 1D ke citra 2D secara terstruktur sebelum menetapkan representasi terbaik pada BAB IV.

### 3.4.1 Daftar Kandidat Metode Transformasi

Ruang kandidat yang ditemukan di workspace dipetakan ke dalam **empat sumbu rancangan** (rincian teori dan persamaan berada pada BAB II Subbab 2.4):

1. **Sumbu 1 — *Spatial Mapping*:** mencakup enam metode utama pada benchmark MiniDnCNN V7 (**Raster Scan**, **Morton/Z-Order**, **Hilbert/HSFC**, **Square Spiral**, **Fermat Spiral**, dan **Vogel/Golden Spiral**), serta kandidat eksplorasi awal yang terdiri atas 12 transformasi umum (4 *space-filling curve* RGBA, Raster 8-bit, SWT Haar, STFT kompleks, STFT magnitudo + Griffin–Lim, CWT Morlet, GASF, MTF, dan *Recurrence Plot*) dan 14 varian pemetaan sirkular (`m1`–`m14`, termasuk Fermat `K=8` yang berbeda dari Fermat sudut emas V7).
2. **Sumbu 2 — *Channel Encoding*:** meliputi kanal tunggal intensitas (`L`), pengemasan **4-kanal IEEE-754 `RGBA uint8`** (*little-endian byte splitting*), pengemasan ***fixed-point* 24-bit Base-256 RGBA** (`experiments/draft/`), tensor masukan model 2-kanal (`amp+mask`, eksperimen awal) dan 5-kanal (`amp+mask+topologi`, V7), serta arsip eksplorasi `pure_rgba`, `bitflip`, dan `byteclf`.
3. **Sumbu 3 — Kuantisasi dan Format Penyimpanan:** mencakup presisi `float32` penuh dalam **PNG *lossless*** (`RGBA`, `compress_level=1`, termasuk pengujian *straight-alpha*), `float32` dalam berkas `.npy`, kuantisasi `uint8` 8-bit PNG (`L`), dan kuantisasi *fixed-point* 24-bit pada Base-256 RGBA PNG.
4. **Sumbu 4 — Resolusi Grid:** mencakup perbandingan ukuran **`32 × 32`** (`1.024` sel) dan **`64 × 64`** (`4.096` sel) untuk segmen $N = 512$, di samping ukuran domain eksplorasi (`512×512` untuk GASF/MTF/RP, `33×33` untuk STFT, `32×512` untuk CWT, dan `5×512` untuk SWT).

**Tabel 3.2. Ringkasan kandidat *spatial mapping* (Sumbu 1).**

| Kelompok | Metode Mapping | Tipe | Rujukan Rumus BAB II | Penanganan Tabrakan | Posisi dalam Penelitian |
|---|---|---|---|---|---|
| Utama V7 | Raster Scan | Diskret | Persamaan (2.11) | Unik bawaan (`32×32`) | Benchmark denoising |
| Utama V7 | Morton / Z-Order | Diskret | Persamaan (2.12) | Unik bawaan (`32×32`) | Benchmark denoising |
| Utama V7 | Hilbert (HSFC) | Diskret | Persamaan (2.13)–(2.15) | Unik bawaan (`32×32`) | Benchmark denoising |
| Utama V7 | Square Spiral | Diskret | Persamaan (2.16) | Unik bawaan (`32×32`) | Benchmark denoising |
| Utama V7 | Fermat Spiral (sudut emas) | Kontinu | Persamaan (2.17)–(2.20) | *Resolver* sel unik (`64×64`) | Benchmark denoising |
| Utama V7 | Vogel / Golden Spiral | Kontinu | Persamaan (2.17)–(2.20) | *Resolver* sel unik (`64×64`) | Benchmark denoising |
| Eksplorasi | 12 transformasi umum | Campuran | Persamaan (2.25)–(2.26), (2.30)–(2.32) | Sesuai jenis representasi | Uji *lossless* awal |
| Eksplorasi | 14 varian sirkular (`m1`–`m14`) | Kontinu/Tetap | Persamaan (2.21)–(2.24) | Tanpa *resolver* otomatis | Uji *lossless* awal |

**Tabel 3.3. Ringkasan kandidat sumbu non-spasial (Sumbu 2, 3, dan 4).**

| Sumbu | Kandidat / Varian | Rujukan Rumus BAB II | Risiko *Loss* Teoritis | Status dalam Penelitian |
|---|---|---|---|---|
| 2. *Channel Encoding* | Single-channel `uint8` (`L` + `min/max`) | Persamaan (2.26) | Kehilangan presisi banyak-ke-satu | Uji *lossless* awal |
| 2. *Channel Encoding* | 4-kanal IEEE-754 `RGBA uint8` | Persamaan (2.27), (2.29) | Bebas *loss* bila *straight alpha* | Utama V7 & prototipe `src/` |
| 2. *Channel Encoding* | *Fixed-point* 24-bit Base-256 RGBA | Persamaan (2.28), (2.29) | Galat pembulatan `ε_q` & *clipping* | Eksplorasi `experiments/draft/` |
| 2. *Channel Encoding* | Tensor 2-kanal & 5-kanal (`+mask/+topo`) | Persamaan (2.7), (2.34) | Tidak ada (kanal bantu terpisah) | Awal & utama V7 |
| 3. Kuantisasi & Format | `float32` PNG *lossless* (`compress_level=1`) | Persamaan (2.10), (2.27) | Potensi *alpha premultiplication* | Utama V7 + uji *probe* |
| 3. Kuantisasi & Format | `float32` `.npy` & `uint8` PNG `L` | Persamaan (2.25)–(2.26), (2.30)–(2.32) | Aproksimasi / kuantisasi 8-bit | Uji *lossless* awal |
| 4. Resolusi Grid | `32 × 32` (`fill 50%`) vs `64 × 64` (`fill 12,5%`) | Persamaan (2.8), (2.53) | Tabrakan polar di `32×32` vs *padding* | Audit & benchmark V7 |

Varian di luar temuan workspace—seperti kurva Peano, Moore, *snake/boustrophedon*, diagonal/*zigzag*, *Gray-code*, kuantisasi `uint16`, format *lossy* JPEG/WebP, serta grid `16×16`/`23×23`/`24×24`/`128×128`—tidak diikutkan dalam pengujian (`[PERLU VERIFIKASI]`).

### 3.4.2 Kriteria dan Prosedur Uji Jaminan Lossless

Penyaringan kandidat dilakukan melalui dua tahap terpisah agar integritas representasi tidak tercampur dengan performa jaringan:

1. **Tahap 1 — Uji *Round-Trip* Tanpa Model:** seluruh kandidat diuji menggunakan alur `1D → citra → 1D` (termasuk simpan/muat berkas PNG menggunakan `docs/scripts/validate_mapping.py` pada satu segmen uji bersama) untuk memisahkan penyebab *loss* koordinat dan *loss* encoding/format. Merujuk kriteria Subbab 2.4.2 (**Persamaan (2.9)** dan **(2.10)**), setiap kandidat diklasifikasikan secara objektif sebagai **Lossless Murni**, **Lossless Bersyarat**, atau **Lossy**. Untuk PNG RGBA turut dijalankan *probe* `alpha = 0, 128, 255` guna memastikan tidak terjadi *alpha premultiplication*.
2. **Tahap 2 — Pengaruh terhadap Kinerja Denoising:** kandidat representasi yang lolos tahap penyimpanan *lossless* (enam *spatial mapping* dalam wadah RGBA `float32` PNG) dievaluasi dalam kondisi terkontrol yang seragam pada data, split, arsitektur, fungsi kerugian, optimizer, dan *seed* yang sama.

### 3.4.3 Aturan Pemilihan Metode Terbaik

Penentuan metode terbaik mengikuti urutan prioritas berikut:

1. **Prioritas utama (syarat mutlak):** memenuhi jaminan sifat *lossless* pada tahap representasi tanpa penimpaan destruktif maupun kuantisasi yang merusak amplitudo sinyal asli.
2. **Prioritas kedua (kinerja denoising):** di antara kandidat *lossless*, keunggulan dinilai berdasarkan galat amplitudo, galat bentuk gelombang temporal, galat magnitudo spektral, korelasi bentuk, dan peningkatan SNR pada data validasi (untuk seleksi) serta data uji (untuk evaluasi akhir).
3. **Prioritas ketiga (efisiensi dan konsistensi):** mempertimbangkan kestabilan lintas *seed* dan *tingkat SNR*, kepadatan grid, serta biaya komputasi akibat perbedaan ukuran grid.

Penetapan hasil uji penyaringan dan metode terpilih disajikan sepenuhnya pada **BAB IV** berdasarkan bukti eksperimen aktual.

---

## 3.5 Model Denoising

Dalam rancangan ini, model denoising diposisikan sebagai **alat uji yang seragam** untuk mengevaluasi pengaruh representasi citra 2D terhadap kualitas pemulihan sinyal EEG. Oleh sebab itu, pembahasan bagian ini disajikan ringkas pada tingkat blok fungsional.

### 3.5.1 Normalisasi dan Denormalisasi

Normalisasi `noisy_std` diterapkan **tepat sebelum** pengemasan sinyal 1D ke dalam citra RGBA PNG (bukan di dalam lapisan model seperti ReVIN, yang tidak ditemukan di kode workspace). Setiap segmen campuran dibagi oleh simpangan baku populasinya sendiri tanpa pemusatan ulang menurut **Persamaan (2.6)**; faktor skala disimpan pada slot metadata PNG (`cap − 2`) sehingga tersedia secara mandiri saat inferensi tanpa mengakses data bersih. Denormalisasi dilakukan **sesudah** penggabungan prediksi cabang spasial dan temporal pada keluaran model dengan mengalikan kembali nilai prediksi terhadap faktor skala tersebut sebelum perhitungan fungsi kerugian maupun metrik evaluasi.

### 3.5.2 Arsitektur Umum Model Denoising

Pengujian utama menggunakan **MiniDnCNN V7 varian D** (155.726 parameter untuk seluruh pemetaan), sebuah jaringan residual dua cabang yang menggabungkan pemrosesan spasial 2D dan temporal 1D melalui gerbang adaptif (Gambar 3.5). Masukan model berupa vektor aktif ternormalisasi `(B, 512)` hasil dekode PNG, dan keluarannya berupa vektor prediksi bersih `(B, 512)`.

![Diagram blok arsitektur MiniDnCNN V7 varian D](figures/bab3/tesis_05_arsitektur.png)

**Gambar 3.5. Diagram blok arsitektur MiniDnCNN V7 varian D.** Cabang spasial mengolah grid lima kanal (`H = 32` atau `64`), sedangkan cabang temporal mengolah urutan asli 1D dan spektrumnya; kedua hasil dipadukan oleh gerbang adaptif sebelum pemulihan skala.

- **Cabang spasial 2D:** membentuk ulang grid lima kanal (amplitudo, masker aktif, dan tiga kanal posisi kurva sesuai **Persamaan (2.34)**), mengekstraksi fitur melalui blok residual berdilasi ganda dan atensi kanal (**Persamaan (2.35)–(2.39)**), lalu membaca kembali prediksi pada 512 alamat aktif.
- **Cabang temporal 1D:** memproses deret 1D melalui filter multi-skala, blok residual dilasi, dan penguatan spektrum `rfft/irfft` (**Persamaan (2.40)**).
- **Gerbang fusi adaptif:** memboboti prediksi spasial dan temporal per titik waktu (**Persamaan (2.41)**) sebelum dikalikan faktor skala segmen.

### 3.5.3 Skenario Pelatihan dan Pengujian Model

Alur pemisahan pelatihan, seleksi checkpoint, dan pengujian bobot beku ditunjukkan pada Gambar 3.6.

![Alur pelatihan dan pengujian model](figures/bab3/tesis_06_pelatihan_pengujian.png)

**Gambar 3.6. Alur pelatihan dan pengujian model.** Bobot terbaik dipilih hanya dari data validasi menggunakan skor komposit; pengujian akhir dijalankan menggunakan bobot beku tanpa pembaruan parameter.

1. Menginisialisasi bobot model untuk setiap kombinasi tugas (EOG/EMG), enam pemetaan, dan tiga *seed* `(42, 123, 2026)` (total 36 pelatihan).
2. Memproses batch efektif 128 segmen (akumulasi dua *microbatch* 64 untuk grid `64×64`), menghitung fungsi kerugian enam komponen menurut **Persamaan (2.42)** pada skala referensi, membatasi norma gradien maksimum `1,0`, dan memperbarui bobot menggunakan AdamW (**Persamaan (2.43)**).
3. Menjadwalkan laju belajar (*warmup* linear diikuti peluruhan kosinus) serta memperbarui salinan bobot EMA menurut **Persamaan (2.44)**.
4. Mengevaluasi kandidat bobot langsung dan EMA pada akhir setiap epoch menggunakan skor validasi komposit **Persamaan (2.45)**; menghentikan pelatihan secara otomatis bila tidak membaik selama 20 epoch (*early stopping*).
5. Memuat seluruh 36 checkpoint terbaik (`*_best.pt`) dalam mode evaluasi tanpa *dropout* maupun gradien untuk memprediksi himpunan uji pada sepuluh tingkat SNR dan merekap lima metrik denoising.

**Tabel 3.4. Ringkasan konfigurasi pelatihan MiniDnCNN V7 varian D.**

| Parameter | Artefak EOG | Artefak EMG |
|---|---|---|
| Optimizer / Klip Gradien | AdamW / `1,0` | AdamW / `1,0` |
| Laju belajar puncak / *Weight decay* | `0,001` / `0,0002` | `0,0009` / `0,0001` |
| *Warmup* / Maks. epoch / *Patience* | `3` / `100` / `20` | `4` / `120` / `20` |
| *Dropout* spasial / Batch efektif | `0,0` / `128` (`64` di grid 64) | `0,05` / `128` (`64` di grid 64) |
| Bobot 6 suku *loss* (`loss_v7`) | `0,40; 0,25; 0,15; 0,10; 0,07; 0,03` | `0,35; 0,20; 0,20; 0,10; 0,10; 0,05` |
| *Random seeds* / Total run | `42, 123, 2026` / `18` | `42, 123, 2026` / `18` |

---

## 3.6 Evaluasi

Evaluasi dibagi menjadi dua kelompok metrik yang saling melengkapi agar bukti integritas representasi terpisah tegas dari kinerja denoising model. Seluruh perumusan matematis simbolik dirujuk langsung ke **BAB II Subbab 2.6**.

### 3.6.1 Evaluasi Integritas Transformasi (Lossless Check)

Pengukuran dijalankan pada alur `1D → citra → 1D` tanpa model terhadap satu segmen uji bersama (`N = 512`). Tabel 3.5 merangkum seluruh indikator yang digunakan.

**Tabel 3.5. Indikator evaluasi integritas transformasi (tanpa model).**

| Indikator | Rujukan Persamaan BAB II | Tujuan Pengukuran | Satuan / Rentang | Kriteria Terbaik |
|---|---|---|---|---|
| Koordinat Unik ($U$) & *Collision* ($C$) | Persamaan (2.51) | Mendeteksi penimpaan sel aktif (pra & pasca koreksi) | cacah indeks | $U = N$ dan $C = 0$ |
| *Out-of-Bounds* ($O$) & *Clipping* ($C_{\rm clip}$) | Persamaan (2.52) | Memeriksa pelanggaran batas matriks grid | cacah indeks | `0` |
| *Coverage* & *Fill Ratio* | Persamaan (2.53) | Mengukur proporsi indeks tersimpan & kepadatan grid | rasio `[0, 1]` | *Coverage* = `1,0`; *Fill* deskriptif |
| `MaxAE`, `MAE`, `RMSE` *round-trip* | Persamaan (2.54) | Mengukur galat pemulihan amplitudo tanpa model | skala masukan | `0` (atau batas `float32`) |
| *Bit-Exact Match Rate* | Persamaan (2.29) | Mengukur fraksi kecocokan biner (*byte*) eksak | rasio / `%` | `1,0` (`100%`) |
| *Average Spatial Jump* | Persamaan (2.55) | Mengukur rata-rata jarak Euclidean antarsampel berurutan | piksel | Deskriptif (kecil = lebih lokal) |

### 3.6.2 Evaluasi Kinerja Denoising

Kualitas prediksi diukur pada skala referensi terstandardisasi setelah denormalisasi untuk setiap kombinasi tugas, pemetaan, *seed*, dan tingkat SNR. Tabel 3.6 merinci lima metrik evaluasi denoising.

**Tabel 3.6. Metrik evaluasi kinerja denoising model.**

| Metrik | Rujukan Persamaan BAB II | Tujuan Pengukuran | Satuan / Rentang | Kriteria Terbaik |
|---|---|---|---|---|
| `RMSE` | Persamaan (2.46) | Mengukur galat amplitudo absolut secara global per SNR | skala Z (`≥ 0`) | Lebih rendah |
| `RRMSE_t` | Persamaan (2.47) | Mengukur galat bentuk gelombang relatif domain waktu | tanpa satuan (`≥ 0`) | Lebih rendah |
| `RRMSE_s` | Persamaan (2.48) | Mengukur galat magnitudo spektrum Fourier satu sisi | tanpa satuan (`≥ 0`) | Lebih rendah |
| `CC` | Persamaan (2.49) | Mengukur kemiripan morfologi terpusat | `[-1, 1]` | Lebih tinggi |
| `ΔSNR` | Persamaan (2.50) | Mengukur peningkatan rasio sinyal terhadap derau | dB | Lebih tinggi |

Agregasi statistik dilakukan berurutan: metrik dihitung terlebih dahulu pada tiap tingkat SNR dalam satu *seed*, lalu dirata-ratakan lintas sepuluh tingkat SNR untuk memperoleh skor per *seed*, dan akhirnya dirangkum sebagai **rata-rata ± simpangan baku sampel** (`RMSE`) atau rata-rata (`RRMSE_t`, `RRMSE_s`, `CC`, `ΔSNR`) lintas tiga *seed*. Hasil validasi (seleksi checkpoint) dan hasil pengujian (bobot beku) selalu dilaporkan dalam tabel terpisah, serta disandingkan secara deskriptif dengan tiga implementasi pembanding lokal pada Tabel 2.1 (DuoCL, GCTNet, dan 2D-STFT-UNet).
