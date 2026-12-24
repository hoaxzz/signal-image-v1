# BAB IV
# HASIL DAN PEMBAHASAN

Bab ini menyajikan hasil implementasi dan eksperimen mengikuti urutan metodologi BAB III (`4.1` menjawab `3.1` hingga `4.6` menjawab `3.6`). Seluruh perhitungan substitusi numerik merujuk langsung **Persamaan (2.x)** pada BAB II tanpa menuliskan ulang rumus simbolik. Pengujian integritas *lossless* tanpa model dipisahkan tegas dari evaluasi kinerja denoising model.

---

## 4.1 Lingkungan Implementasi & Hasil Persiapan Dataset

Pelatihan dan validasi dilaksanakan di **Kaggle Notebooks**, sedangkan pengujian akhir menggunakan bobot beku (`*_best.pt`) dijalankan pada komputer **lokal** tanpa melatih ulang jaringan (Tabel 4.1).

**Tabel 4.1. Lingkungan implementasi pelatihan dan inferensi lokal.**

| Komponen | Pelatihan dan validasi | Inferensi tambahan |
|---|---|---|
| Lingkungan | Kaggle Notebooks | Windows, komputer lokal |
| Bahasa | Python, versi minor `[PERLU VERIFIKASI]` | Python `3.11.9` |
| Pustaka model | PyTorch `2.11.0+cu130` | PyTorch `2.5.1+cu121` |
| GPU | Dua terdeteksi, satu digunakan; tipe `[PERLU VERIFIKASI]` | `NVIDIA GeForce GTX 1650` |
| Presisi | Presisi campuran otomatis (AMP) | AMP, metrik NumPy `float64` |
| Perangkat lunak pendukung | NumPy, pandas, Pillow, Matplotlib | NumPy, pandas, Pillow, Matplotlib |

Menjawab Subbab 3.1, dataset olahan memuat tiga matriks sumber sepanjang 512 titik per baris (`float32` setelah konstruksi). Tabel 4.2 merangkum dimensi aktual tiap sumber dan jumlah pasangan yang digunakan pada masing-masing tugas.

**Tabel 4.2. Dimensi sumber dataset dan hasil konstruksi per tingkat SNR.**

| Sumber | Dimensi sumber | Pasangan yang digunakan | Bentuk campuran per SNR |
|---|---|---|---|
| EEG | `4.514 × 512` | `3.400` untuk EOG; `4.514` untuk EMG | Referensi |
| EOG | `3.400 × 512` | `3.400` | `3.400 × 512` |
| EMG | `5.598 × 512` | `4.514` | `4.514 × 512` |

Gambar 4.1 menampilkan baris latih pertama untuk EEG bersih beserta komponen artefak EOG dan EMG yang diambil dari selisih campuran pada `0 dB` terhadap referensi bersih. Artefak EOG menampilkan defleksi berfrekuensi rendah yang lambat, sedangkan artefak EMG didominasi osilasi berfrekuensi tinggi yang rapat.

![Referensi dan komponen artefak pada pasangan pertama](figures/bab4/tesis_01.png)

**Gambar 4.1. Referensi dan komponen artefak pada pasangan pertama.** Komponen aditif diperoleh dari selisih campuran pada `0 dB` dan EEG bersih, bukan berkas artefak mentah terpisah.

---

## 4.2 Hasil Pengolahan Awal Data: Pairing, SNR, dan Split

### 4.2.1 Hasil Persiapan dan Pemasangan Sampel Sinyal

Merujuk Persamaan (2.1), Tabel 4.3 menampilkan hasil standardisasi Z-score pada segmen sumber indeks `0` sebelum pengacakan pasangan. Seluruh segmen berdimensi `512` titik dan bebas nilai non-hingga. Pemasangan acak tanpa pengembalian (`RandomState(42)`) menghasilkan `3.400` pasangan `EEG–EOG` dan `4.514` pasangan `EEG–EMG`.

**Tabel 4.3. Statistik segmen sumber pertama sebelum pemasangan.**

| Sumber | Rerata awal | SD awal | Rerata sesudah | SD sesudah |
|---|---|---|---|---|
| EEG | `−7,015` | `185,6` | `≈ 0` | `1,00` |
| EOG | `1,355` | `39,59` | `≈ 0` | `1,00` |
| EMG | `−748,4` | `33.960` | `≈ 0` | `1,00` |

Pemeriksaan biner memastikan seluruh `3.400` segmen EEG bersih pada tugas EOG identik dengan `3.400` baris pertama pada tugas EMG. Dengan demikian, kedua tugas bukan populasi independen dan selalu dilatih terpisah.

### 4.2.2 Hasil Pencampuran Sinyal dan Tingkatan SNR

Pada pasangan latih `EEG–EOG` indeks `0`, perhitungan seluruh `512` titik memberi RMS referensi `0,999999997` dan RMS komponen aditif pada `0 dB` sebesar `1,000000004`. Merujuk Persamaan (2.2)–(2.5), substitusi akar dari `(0,999999997 ÷ 1,000000004)` dikali `10^(7/20)` menghasilkan pengali `2,23872` untuk target `−7 dB`. Pada titik pertama, `1,0318897 + 2,23872 × 0,0250887` menghasilkan sekitar `1,08806` (Tabel 4.4).

**Tabel 4.4. Penambahan komponen artefak mata pada dua tingkat SNR.**

| $k$ | EEG $x$ | EOG dari selisih | Campuran `0 dB` | Hitung `−7 dB` | Berkas `−7 dB` |
|---:|---:|---:|---:|---:|---:|
| 0 | `1,031890` | `0,025089` | `1,056978` | `1,088056` | `1,088056` |
| 1 | `1,020087` | `0,069913` | `1,090000` | `1,176602` | `1,176602` |
| 2 | `0,259044` | `0,075850` | `0,334894` | `0,428851` | `0,428851` |
| 3 | `−0,261476` | `0,036539` | `−0,224937` | `−0,179675` | `−0,179675` |
| 4 | `−0,800718` | `0,025772` | `−0,774946` | `−0,743021` | `−0,743021` |

Gambar 4.2 menampilkan satu pasangan yang sama pada tiga kekuatan kontaminasi (`−7`, `0`, dan `+2` dB). Deviasi maksimum SNR aktual dari target pada kedua dataset kurang dari `0,000006 dB`.

![Perubahan campuran menurut SNR](figures/bab4/tesis_02.png)

**Gambar 4.2. Perubahan campuran menurut tingkat SNR.** Pada `−7 dB` pengali artefak sekitar `2,239`, pada `0 dB` sekitar `1,0`, dan pada `+2 dB` sekitar `0,794`.

### 4.2.3 Hasil Pembagian Dataset

Pembagian berurutan `80/10/sisa` pada indeks pasangan bersih sebelum penumpukan sepuluh tingkat SNR menghasilkan jumlah pasangan dan total segmen pada Tabel 4.5. Sidik `SHA-256` gabungan array masukan dan target (`train` lalu `val`) cocok identik dengan log Kaggle pada seluruh `36` checkpoint V7 (`2f1e55d8…e846fba1` untuk EOG; `ea6abace…715dda` untuk EMG).

**Tabel 4.5. Jumlah pasangan dasar dan total segmen sesudah penumpukan sepuluh SNR.**

| Tugas | Latih | Validasi | Uji | Jumlah campuran |
|---|---|---|---|---:|
| EOG | `2.720 → 27.200` | `340 → 3.400` | `340 → 3.400` | `34.000` |
| EMG | `3.611 → 36.110` | `451 → 4.510` | `452 → 4.520` | `45.140` |

Tidak ditemukan baris referensi identik secara bita antarbagian pada masing-masing tugas, meski pemisahan subjek asli tetap `[PERLU VERIFIKASI]`.

---

## 4.3 Implementasi Pipeline Konversi Sinyal ke Citra & Inverse Mapping

### 4.3.1 Representasi Awal Sinyal dan Pengemasan RGBA PNG

Sesuai Persamaan (2.7)–(2.10) dan (2.27), satu segmen sinyal ternormalisasi yang sama (`EOG 0 dB, indeks 0`, lima nilai awal: `0,856061; 0,882805; 0,271235; −0,182179; −0,627639`, ditampilkan pada Gambar 4.3; detail normalisasi ada di Subbab 4.5.1) dipakai pada seluruh pengujian pemetaan. Setiap nilai `float32` dikemas menjadi empat byte *little-endian* pada kanal `(R, G, B, A)` dalam berkas PNG (`compress_level=1`).

- Pada kisi **`32×32`** (`1.024` sel): `512` sel aktif (`fill = 50,0%`), `2` sel metadata (`scale` pada slot `1.022`, `N = 512` pada slot `1.023`), dan `510` sel *padding* nol.
- Pada kisi **`64×64`** (`4.096` sel): `512` sel aktif (`fill = 12,5%`), `2` sel metadata (`4.094` dan `4.095`), dan `3.582` sel *padding* nol.

![Masukan bersama untuk perbandingan koordinat](figures/bab4/tesis_04.png)

**Gambar 4.3. Deret masukan ternormalisasi bersama (`N = 512`).** Seluruh kandidat transformasi pada Subbab 4.4 memetakan deret yang sama tanpa perubahan sampel.

### 4.3.2 Implementasi Inverse Mapping dan Uji Rekonstruksi Dasar

Pembacaan balik mengikuti Persamaan (2.33) menggunakan tabel alamat aktif yang sama, lalu skala dipulihkan menurut Persamaan (2.6). Sebagai contoh pada Morton `32×32`, lima alamat linear pertama adalah `0, 1, 32, 33, 2`. Pengujian *round-trip* tanpa model menunjukkan seluruh **512 nilai ternormalisasi pulih identik per bita** (`MaxAE = 0,0`, `RMSE = 0,0`, `BER_exact = 100%`). Setelah perkalian kembali dengan skala `float32` (`1,2346998`), timbul pembulatan numerik sangat kecil sebesar **`RMSE = 3,56 × 10⁻⁸`**, **`MAE = 9,24 × 10⁻⁹`**, dan **`MaxAE = 2,384 × 10⁻⁷`** pada indeks `10` (Tabel 4.6 dan Gambar 4.4).

**Tabel 4.6. Contoh pembacaan ulang tanpa model setelah pemulihan skala pada indeks galat maksimum (`k = 10`).**

| Pemetaan | Indeks | Sinyal awal | Rekonstruksi | Galat absolut |
|---|---:|---:|---:|---:|
| Raster | 10 | `−2,70220780` | `−2,70220800` | `2,384 × 10⁻⁷` |
| Morton | 10 | `−2,70220780` | `−2,70220800` | `2,384 × 10⁻⁷` |
| Hilbert | 10 | `−2,70220780` | `−2,70220800` | `2,384 × 10⁻⁷` |
| Square Spiral | 10 | `−2,70220780` | `−2,70220800` | `2,384 × 10⁻⁷` |
| Fermat | 10 | `−2,70220780` | `−2,70220800` | `2,384 × 10⁻⁷` |
| Vogel | 10 | `−2,70220780` | `−2,70220800` | `2,384 × 10⁻⁷` |

![Rekonstruksi dan selisih mutlak sebelum denoising](figures/bab4/tesis_13.png)

**Gambar 4.4. Hasil *inverse mapping* tanpa model (atas) dan galat absolut pasca-pemulihan skala (bawah).** Nilai galat ini murni berasal dari pembulatan `float32`, bukan galat denoising.

---

## 4.4 Hasil Pengujian & Pemilihan Metode Transformasi Sinyal ke Citra

### 4.4.1 Implementasi Raster Scan

- **A. Parameter:** `N = 512`, kisi `32×32`, indeks awal `0`.
- **B. Langkah:** hitung baris dari hasil bagi bulat `k div 32` dan kolom dari sisa `k mod 32`.
- **C. Acuan:** Persamaan (2.11).
- **D. Substitusi:** `k = 4` memberi `0 div 32 = 0` dan `4 mod 32 = 4`; perpindahan baris `k = 31 → 32` memindahkan posisi `(0, 31)` ke `(1, 0)`.
- **E. Hasil koordinat:** Tabel 4.7.

**Tabel 4.7. Lima indeks awal Raster pada kisi aktual `32×32`.**

| Indeks | Amplitudo | Perhitungan substitusi | Baris | Kolom | Posisi |
|---:|---:|---|---:|---:|---|
| 0 | `0,856061` | `0 div 32; 0 mod 32` | 0 | 0 | `M[0,0]` |
| 1 | `0,882805` | `1 div 32; 1 mod 32` | 0 | 1 | `M[0,1]` |
| 2 | `0,271235` | `2 div 32; 2 mod 32` | 0 | 2 | `M[0,2]` |
| 3 | `−0,182179` | `3 div 32; 3 mod 32` | 0 | 3 | `M[0,3]` |
| 4 | `−0,627639` | `4 div 32; 4 mod 32` | 0 | 4 | `M[0,4]` |

- **F. Visualisasi:** Gambar 4.5.
- **G. Interpretasi:** `16` baris teratas terisi rapat; transisi dalam baris berjarak `1 px`, sedangkan batas baris melompat `31,016 px`.
- **H. Integritas (Persamaan (2.51)–(2.54)):** `512` unik, `0` tabrakan, `0` di luar batas; status **Lossless Murni**.

![Pemetaan Raster](figures/bab4/tesis_05.png)

**Gambar 4.5. Pemetaan Raster.** Kiri: ilustrasi `4×4`. Kanan: penempatan aktual `512` titik pada `32×32`.

### 4.4.2 Implementasi Morton / Z-Order

- **A. Parameter:** `N = 512`, kisi `32×32` (`5` bit per sumbu).
- **B. Langkah:** ubah indeks ke biner `10`-bit, pisahkan bit ganjil sebagai baris dan bit genap sebagai kolom.
- **C. Acuan:** Persamaan (2.12).
- **D. Substitusi:** `k = 4 = (0000000100)₂` menghasilkan baris `(00000)₂ = 0` dan kolom `(00010)₂ = 2`.
- **E. Hasil koordinat:** Tabel 4.8.

**Tabel 4.8. Lima indeks awal Morton / Z-Order pada kisi aktual `32×32`.**

| Indeks | Amplitudo | Perhitungan substitusi | Baris | Kolom | Posisi |
|---:|---:|---|---:|---:|---|
| 0 | `0,856061` | `0000000000 → 00000; 00000` | 0 | 0 | `M[0,0]` |
| 1 | `0,882805` | `0000000001 → 00000; 00001` | 0 | 1 | `M[0,1]` |
| 2 | `0,271235` | `0000000010 → 00001; 00000` | 1 | 0 | `M[1,0]` |
| 3 | `−0,182179` | `0000000011 → 00001; 00001` | 1 | 1 | `M[1,1]` |
| 4 | `−0,627639` | `0000000100 → 00000; 00010` | 0 | 2 | `M[0,2]` |

- **F. Visualisasi:** Gambar 4.6.
- **G. Interpretasi:** membentuk blok Z rekursif; `256/511` transisi berjarak `1 px` dengan jarak rata-rata lebih pendek daripada Raster.
- **H. Integritas (Persamaan (2.51)–(2.54)):** `512` unik, `0` tabrakan, `0` di luar batas; status **Lossless Murni**.

![Pemetaan Morton Z-Order](figures/bab4/tesis_06.png)

**Gambar 4.6. Pemetaan Morton / Z-Order.** Kiri: ilustrasi `4×4`. Kanan: penempatan aktual `512` titik pada `32×32`.

### 4.4.3 Implementasi Hilbert Curve (HSFC)

- **A. Parameter:** `N = 512`, kisi `32×32` (orde 5).
- **B. Langkah:** iterasi sisi blok `1, 2, 4, 8, 16`; tentukan kuadran, rotasi/refleksi menurut Persamaan (2.14), geser koordinat, lalu tukar `(X, Y)` menjadi `(baris=Y, kolom=X)`.
- **C. Acuan:** Persamaan (2.13)–(2.15).
- **D. Substitusi:** untuk `k = 3`, penanda `(1, 0)` memicu refleksi dan pertukaran sehingga `(X, Y)` lima tahap menjadi `(1, 0) → (0, 1) → (1, 0) → (0, 1) → (1, 0)`, menghasilkan `(baris=0, kolom=1)`.
- **E. Hasil koordinat:** Tabel 4.9.

**Tabel 4.9. Lima indeks awal Hilbert pada kisi aktual `32×32`.**

| Indeks | Amplitudo | Perhitungan substitusi `(X, Y)` | Baris | Kolom | Posisi |
|---:|---:|---|---:|---:|---|
| 0 | `0,856061` | `0,0 → 0,0 → 0,0 → 0,0 → 0,0` | 0 | 0 | `M[0,0]` |
| 1 | `0,882805` | `0,1 → 1,0 → 0,1 → 1,0 → 0,1` | 1 | 0 | `M[1,0]` |
| 2 | `0,271235` | `1,1 → 1,1 → 1,1 → 1,1 → 1,1` | 1 | 1 | `M[1,1]` |
| 3 | `−0,182179` | `1,0 → 0,1 → 1,0 → 0,1 → 1,0` | 0 | 1 | `M[0,1]` |
| 4 | `−0,627639` | `0,0 → 0,2 → 2,0 → 0,2 → 2,0` | 0 | 2 | `M[0,2]` |

- **F. Visualisasi:** Gambar 4.7.
- **G. Interpretasi:** seluruh `511` transisi berjarak tepat `1,00 px` memenuhi separuh kiri grid secara kontinu.
- **H. Integritas (Persamaan (2.51)–(2.54)):** `512` unik, `0` tabrakan, `0` di luar batas; status **Lossless Murni**.

![Pemetaan Hilbert](figures/bab4/tesis_07.png)

**Gambar 4.7. Pemetaan Hilbert.** Kiri: ilustrasi `4×4`. Kanan: penempatan aktual `512` titik pada `32×32`.

### 4.4.4 Implementasi Square Spiral

- **A. Parameter:** `N = 512`, kisi `32×32`, titik awal `(15, 15)`.
- **B. Langkah:** mulai dari pusat kiri atas, bergerak kanan, bawah, kiri, atas; panjang ruas bertambah `1` setiap dua arah.
- **C. Acuan:** Persamaan (2.16).
- **D. Substitusi:** `(15, 15)` → kanan 1 ke `(15, 16)` → bawah 1 ke `(16, 16)` → kiri 2 ke `(16, 15)` dan `(16, 14)`.
- **E. Hasil koordinat:** Tabel 4.10.

**Tabel 4.10. Lima indeks awal Square Spiral pada kisi aktual `32×32`.**

| Indeks | Amplitudo | Perhitungan substitusi | Baris | Kolom | Posisi |
|---:|---:|---|---:|---:|---|
| 0 | `0,856061` | Pusat kiri atas | 15 | 15 | `M[15,15]` |
| 1 | `0,882805` | `15 + 1` kolom | 15 | 16 | `M[15,16]` |
| 2 | `0,271235` | `15 + 1` baris | 16 | 16 | `M[16,16]` |
| 3 | `−0,182179` | `16 − 1` kolom | 16 | 15 | `M[16,15]` |
| 4 | `−0,627639` | `15 − 1` kolom | 16 | 14 | `M[16,14]` |

- **F. Visualisasi:** Gambar 4.8.
- **G. Interpretasi:** membentuk blok persegi padat terpusat dengan seluruh `511` transisi berjarak `1,00 px`.
- **H. Integritas (Persamaan (2.51)–(2.54)):** `512` unik, `0` tabrakan, `0` di luar batas; status **Lossless Murni**.

![Pemetaan Square Spiral](figures/bab4/tesis_08.png)

**Gambar 4.8. Pemetaan Square Spiral.** Kiri: ilustrasi `4×4`. Kanan: penempatan aktual `512` titik pada `32×32`.

### 4.4.5 Implementasi Fermat Spiral

- **A. Parameter (V7):** `N = 512`, kisi `64×64`, pusat `31,5`, `R_max = 30,24`, sudut emas `2,399963 rad` (berbeda dari `m3` *notebook* eksplorasi yang memakai sudut delapan putaran).
- **B. Langkah:** hitung radius akar `k/(N−1)`, sudut kelipatan sudut emas, proyeksikan sinus ke baris dan kosinus ke kolom, bulatkan, lalu jalankan *resolver* bila terjadi tabrakan.
- **C. Acuan:** Persamaan (2.17)–(2.20).
- **D. Substitusi:** untuk `k = 1`, radius `1,338`, sudut `2,400 rad`, `sin = 0,67549`, `cos = −0,73737` memberi `(32,404; 30,514) → (32, 31)`.
- **E. Hasil koordinat:** Tabel 4.11.

**Tabel 4.11. Lima indeks awal Fermat Spiral V7 pada kisi aktual `64×64`.**

| Indeks | Amplitudo | Perhitungan (`r; θ; sin; cos; r̃; c̃`) | Baris | Kolom | Posisi |
|---:|---:|---|---:|---:|---|
| 0 | `0,856061` | `0,000; 0,000; 0,000; 1,000; 31,500; 31,500` | 32 | 32 | `M[32,32]` |
| 1 | `0,882805` | `1,338; 2,400; 0,675; −0,737; 32,404; 30,514` | 32 | 31 | `M[32,31]` |
| 2 | `0,271235` | `1,892; 4,800; −0,996; 0,087; 29,615; 31,665` | 30 | 32 | `M[30,32]` |
| 3 | `−0,182179` | `2,317; 7,200; 0,794; 0,608; 33,339; 32,910` | 33 | 33 | `M[33,33]` |
| 4 | `−0,627639` | `2,675; 9,600; −0,174; −0,985; 31,034; 28,865` | 31 | 29 | `M[31,29]` |

- **F. Visualisasi:** Gambar 4.9.
- **G. Interpretasi:** menyebar merata dalam cakram dengan lompatan antarsampel besar akibat sudut emas.
- **H. Integritas (Persamaan (2.51)–(2.54)):** `512` unik, `0` tabrakan di `64×64` (`6 → 0` di `32×32`); status **Lossless Bersyarat** (bergantung pada *resolver* dan LUT konsisten).

![Pemetaan Fermat Spiral](figures/bab4/tesis_09.png)

**Gambar 4.9. Pemetaan Fermat Spiral V7.** Kiri: ilustrasi `4×4`. Kanan: penempatan aktual `512` titik pada `64×64`.

### 4.4.6 Implementasi Vogel / Golden Spiral

- **A. Parameter (V7):** identik dengan Fermat V7 (`64×64`, pusat `31,5`, `R_max = 30,24`, sudut emas `2,399963 rad`), kecuali indeks radial digeser `+0,5` dibagi `N`.
- **B. Langkah:** hitung radius akar `(k+0,5)/N`, proyeksikan sudut yang sama seperti Fermat, bulatkan, dan selesaikan tabrakan bila ada.
- **C. Acuan:** Persamaan (2.17)–(2.20).
- **D. Substitusi:** `k = 0` memberi radius `0,945 → (31,500; 32,445) → (32, 32)`; `k = 1` memberi radius `1,637 → (32,606; 30,293) → (33, 30)`.
- **E. Hasil koordinat:** Tabel 4.12.

**Tabel 4.12. Lima indeks awal Vogel Spiral V7 pada kisi aktual `64×64`.**

| Indeks | Amplitudo | Perhitungan (`r; θ; sin; cos; r̃; c̃`) | Baris | Kolom | Posisi |
|---:|---:|---|---:|---:|---|
| 0 | `0,856061` | `0,945; 0,000; 0,000; 1,000; 31,500; 32,445` | 32 | 32 | `M[32,32]` |
| 1 | `0,882805` | `1,637; 2,400; 0,675; −0,737; 32,606; 30,293` | 33 | 30 | `M[33,30]` |
| 2 | `0,271235` | `2,113; 4,800; −0,996; 0,087; 29,395; 31,685` | 29 | 32 | `M[29,32]` |
| 3 | `−0,182179` | `2,500; 7,200; 0,794; 0,608; 33,484; 33,021` | 33 | 33 | `M[33,33]` |
| 4 | `−0,627639` | `2,835; 9,600; −0,174; −0,985; 31,006; 28,708` | 31 | 29 | `M[31,29]` |

- **F. Visualisasi:** Gambar 4.10.
- **G. Interpretasi:** hampir identik secara visual dengan Fermat V7 karena memakai sudut emas yang sama; perbedaan terletak pada titik tengah interval luas.
- **H. Integritas (Persamaan (2.51)–(2.54)):** `512` unik, `0` tabrakan di `64×64` (`8 → 0` di `32×32`); status **Lossless Bersyarat**.

![Pemetaan Vogel Spiral](figures/bab4/tesis_10.png)

**Gambar 4.10. Pemetaan Vogel Spiral V7.** Kiri: ilustrasi `4×4`. Kanan: penempatan aktual `512` titik pada `64×64`.

### 4.4.7 Perbandingan Visualisasi Spatial Mapping

Gambar 4.11 dan Gambar 4.12 menampilkan keenam pemetaan utama dalam tata letak `2×3` menggunakan segmen yang sama. Tabel 4.13 merangkum jarak lompatan spasial menurut Persamaan (2.55).

![Distribusi indeks temporal](figures/bab4/tesis_11.png)

**Gambar 4.11. Distribusi indeks temporal keenam pemetaan utama V7.** Warna menunjukkan urutan waktu `0–511`; abu-abu menandai sel kosong.

![Distribusi amplitudo dengan batas warna sama](figures/bab4/tesis_12.png)

**Gambar 4.12. Distribusi amplitudo dengan skala warna seragam.** Sel tidak aktif bukan nilai nol maupun negatif pada sinyal.

**Tabel 4.13. Jarak lompatan spasial antarindeks berurutan pada grid aktual V7.**

| Metode | Sisi | Rata-rata (piksel) | Relatif terhadap $H-1$ | Bersebelahan / `511` |
|---|---:|---:|---:|---:|
| Raster | 32 | `1,8811` | `0,0607` | 496 |
| Morton / Z-Order | 32 | `1,5837` | `0,0511` | 256 |
| Hilbert | 32 | **`1,0000`** | **`0,0323`** | **511** |
| Square Spiral | 32 | **`1,0000`** | **`0,0323`** | **511** |
| Fermat Spiral (V7) | 64 | `37,5742` | `0,5964` | 1 |
| Vogel Spiral (V7) | 64 | `37,5833` | `0,5966` | 0 |

Gambar 4.13 memperlihatkan lokasi tabrakan pra-resolusi pada kedua spiral V7 ketika diproyeksikan ke grid `32×32` dibandingkan `64×64`.

![Kepadatan alamat awal dan tabrakan](figures/bab4/tesis_22.png)

**Gambar 4.13. Tabrakan koordinat pra-resolusi pada dua resolusi.** Pada `32×32` muncul `6` tabrakan (Fermat) dan `8` (Vogel); pada `64×64` keduanya nol.

### 4.4.8 Analisis Sumbu Non-Spasial (Encoding Kanal, Kuantisasi/PNG, dan Resolusi Grid)

1. **Sumbu 2 (*Channel Encoding*) & Sumbu 3 (Kuantisasi/Format PNG):**
   - **Single-channel Grayscale `uint8` (`raster_gray8`):** meski `0` tabrakan, kuantisasi 8-bit menurut Persamaan (2.26) menyebabkan *loss* permanen (`MaxAE = 0,0108`, `RMSE = 0,00616`, `exact = False`). Misalnya nilai awal `0,856061` terkuantisasi menjadi kode `162` dan kembali `0,849286`.
   - ***Fixed-point* 24-bit Base-256 RGBA (`experiments/draft/`):** merujuk Persamaan (2.28), integer 24-bit rentang `[-40, +40]` tersimpan tepat dalam PNG (`1.831 B`), tetapi terhadap `float32` masih tersisa galat pembulatan `MaxAE = 2,38 × 10⁻⁶`, `MAE = 1,21 × 10⁻⁶`, `RMSE = 1,39 × 10⁻⁶` (`exact = False`).
   - **4-kanal IEEE-754 `RGBA uint8` (*little-endian*):** merujuk Persamaan (2.27) dan (2.29), seluruh enam pemetaan V7 dan prototipe `src/` memulihkan **100% bita identik** (`exact = True`) pada payload ternormalisasi. Uji *probe* **Pillow PNG *straight-alpha*** (`alpha = 0, 128, 255` + RGB acak, `4.196 B`) membuktikan **`max_diff = 0`** dan **bebas *alpha premultiplication***.
   - **`uint16` dan format *lossy* (JPEG/WebP):** tidak ditemukan benchmark-nya di workspace (`[PERLU VERIFIKASI]`).
2. **Sumbu 4 (Resolusi Grid — `32×32` vs `64×64`):** menaikkan grid dari `32×32` (`fill 50%`) ke `64×64` (`fill 12,5%`) menghilangkan tabrakan pra-resolusi pada seluruh pemetaan polar untuk `N = 512`, tetapi meningkatkan jumlah *padding* dan melipatgandakan lompatan spasial spiral V7 (`18,49 → 37,57 px` Fermat; `18,52 → 37,58 px` Vogel).

### 4.4.9 Tabel Uji Round-Trip Lossless Tanpa Model (44 Baris Audit)

Tabel 4.14 merangkum seluruh `44` pengujian otomatis dari [audit numerik](data_bab4/audit_reproduksi.csv) pada payload ternormalisasi tanpa jaringan saraf (galat pasca-perkalian skala `float32` dilaporkan terpisah pada Tabel 4.6). Perbandingan visual galat dan lompatan disajikan pada Gambar 4.14.

![Galat pemulihan skala dan lompatan spasial](figures/bab4/tesis_23.png)

**Gambar 4.14. Perbandingan galat pemulihan skala dan rata-rata lompatan spasial keenam pemetaan V7.**

**Tabel 4.14. Ringkasan audit *round-trip* tanpa model lintas seluruh kandidat workspace (`N = 512`, kecuali *probe* `1.024`).**

| Kelompok / Kandidat | Kisi / bentuk | Unik | Tabrakan awal → akhir | Di luar | MaxAE | MAE | RMSE | Status | Catatan |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| V7: Raster (`32×32` / `64×64`) | `32×32` & `64×64` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Utama `32×32` |
| V7: Morton (`32×32` / `64×64`) | `32×32` & `64×64` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Utama `32×32` |
| V7: Hilbert (`32×32` / `64×64`) | `32×32` & `64×64` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Utama `32×32` |
| V7: Square Spiral (`32×32` / `64×64`) | `32×32` & `64×64` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Utama `32×32` |
| V7: Fermat Spiral | `32×32` / `64×64` | 512 | `6→0` / `0→0` | 0 | 0 | 0 | 0 | **Lossless Bersyarat** | Utama `64×64` + LUT |
| V7: Vogel Spiral | `32×32` / `64×64` | 512 | `8→0` / `0→0` | 0 | 0 | 0 | 0 | **Lossless Bersyarat** | Utama `64×64` + LUT |
| Global: 4 SFC RGBA PNG | `32×32` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Dasar 4 diskret V7 |
| `src`: Hilbert RGBA (no scale) | `32×32×4` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Tanpa skala tambahan |
| *Probe*: Pillow straight-alpha | `32×32×4` | 1.024 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Murni** | Bebas premultiplication |
| `draft`: Base-256 24-bit RGBA | `32×32×4` | 512 | `0 → 0` | 0 | `2,38e-06` | `1,21e-06` | `1,39e-06` | Lossy* | Integer eksak, `1.831 B` |
| Global: Raster Grayscale 8-bit | `32×32` | 512 | `0 → 0` | 0 | `0,0108` | `0,00527` | `0,00616` | Lossy | Kuantisasi `uint8` |
| Global: SWT Haar / STFT Cplx / Prot. | `.npy` | — | — | — | `4,77e-07` | `4,8–7,8e-08` | `8,0–12e-08` | Lossy* | Aproksimasi `float32` |
| Global: GASF (`[0,1]`) | `512×512` | — | — | — | `1,24e-05` | `2,21e-07` | `6,18e-07` | Lossy* | Invers diagonal |
| Global: STFT Mag+GL / CWT Morlet | `33×33` / `32×512` | — | — | — | `5,02` / `2,00` | `0,84` / `0,492` | `1,25` / `0,684` | Lossy | Hilang fase / aproksimasi |
| Global: MTF / Recurrence Plot | `512×512` | — | — | — | — | — | — | Lossy | Tanpa dekoder |
| *Circular* `m3` Fermat `K=8` / `m4` Vogel | `64×64` | 512 | `0 → 0` | 0 | 0 | 0 | 0 | **Lossless Bersyarat** | Tanpa *resolver* |
| *Circular* `m3` Fermat `K=8` / `m4` Vogel | `32×32` | `403` / `500` | `109` / `12` | 0 | `0,988` / `4,61` | `0,047` / `0,030` | `0,131` / `0,268` | Lossy | `R_MAX = 14,26` (`0,92×15,5`) |
| *Circular* 9 metode lossy (`m1,2,6,8–12,14`) | `64×64` | — | `44–200` | 0 | `0,126–4,09` | `0,014–1,19` | `0,029–1,45` | Lossy | Overwrite / kuantisasi |
| *Circular* 3 tanpa invers (`m5,7,13`) | `64×64` | — | — | — | — | — | — | Lossy | Histogram / biner |

*(Tanda bintang `Lossy*` menunjukkan aproksimasi numerik yang sangat dekat namun tidak identik pada tingkat bita `float32`. Rincian per baris `m1`–`m14` lengkap tersimpan dalam `docs/data_bab4/audit_reproduksi.csv`.)*

### 4.4.10 Penetapan Kandidat yang Lolos Seleksi

Berdasarkan aturan penyaringan Subbab 3.4.3:
- **Lolos Tahap 1 (*Lossless* penyimpanan RGBA `float32` PNG):** enam *spatial mapping* (**Raster, Morton, Hilbert, Square Spiral** sebagai *Lossless Murni* di `32×32`; **Fermat dan Vogel V7** sebagai *Lossless Bersyarat* dengan *resolver* dan LUT di `64×64`). Wadah `RGBA float32 PNG` dipilih bersama agar pengujian tahap 2 berlangsung setara (*ceteris paribus*).
- **Tidak dilanjutkan ke benchmark utama V7:** metode kuantisasi 8-bit, Base-256 24-bit, transformasi waktu–frekuensi *lossy*, *dynamic field* kuadratik, serta 12 varian sirkular *lossy*/tanpa invers. (Catatan: eksperimen terpisah `normalization_ablation`, `base256`, `pure_rgba`, `bitflip`, dan `byteclf` di `experiments/draft/` dilaporkan sebagai eksplorasi pendahuluan dan tidak dicampurkan ke peringkat V7.)

---

## 4.5 Implementasi Model Denoising, Normalisasi/Denormalisasi, & Hasil Training

### 4.5.1 Hasil Normalisasi dan Denormalisasi (`noisy_std`)

Merujuk Persamaan (2.6), pada campuran `EOG 0 dB, indeks 0`, simpangan baku `512` titik adalah `1,2346998` (Tabel 4.15 dan Gambar 4.15). Skala ini tersimpan dalam PNG dan dikalikan kembali pada keluaran model sebelum perhitungan kerugian dan metrik.

**Tabel 4.15. Contoh numerik normalisasi `noisy_std` pada lima sampel awal.**

| Indeks | Nilai awal | Faktor skala | Hasil normalisasi |
|---:|---:|---:|---:|
| 0 | `1,0569783` | `1,2346998` | `0,8560610` |
| 1 | `1,0899996` | `1,2346998` | `0,8828053` |
| 2 | `0,3348941` | `1,2346998` | `0,2712353` |
| 3 | `−0,2249366` | `1,2346998` | `−0,1821792` |
| 4 | `−0,7749459` | `1,2346998` | `−0,6276391` |

![Sinyal sebelum dan sesudah normalisasi](figures/bab4/tesis_03.png)

**Gambar 4.15. Campuran `EOG 0 dB` sebelum dan sesudah pembagian simpangan baku.** Morfologi gelombang tidak berubah dan artefak belum dihilangkan.

### 4.5.2 Dimensi Tensor, Parameter, dan Verifikasi Konvolusi Awal

Merujuk Persamaan (2.34)–(2.41), total parameter terlatih `MiniDnCNNV7` varian D adalah **`155.726`** (cabang spasial `142.663`, cabang temporal `12.694`, gerbang fusi `369`) — identik pada kisi `32×32` maupun `64×64`. Tabel 4.16 merinci dimensi tensor utama, sedangkan Gambar 4.16 dan 4.17 memperlihatkan aliran dimensi dan contoh peta aktivasi aktual.

**Tabel 4.16. Ringkasan dimensi dan jumlah parameter `MiniDnCNNV7` varian D (`B = 1`, Raster `32×32`).**

| Modul | Masukan | Keluaran | Parameter |
|---|---|---|---:|
| Pemetaan & kanal posisi | `1×512` | `1×5×32×32` | 0 |
| Cabang spasial (`head + 6 residual + SE + tail`) | `1×5×32×32` | `1×1×32×32 → 1×512` | `142.663` |
| Cabang temporal (`filters + 4 residual + rFFT + out + refine`) | `1×1×512` | `1×512` | `12.694` |
| Gerbang fusi adaptif & pemulihan skala | `1×3×512` | `1×512` | `369` |
| **Total** | **`1×512`** | **`1×512`** | **`155.726`** |

![Aliran dimensi pada satu segmen](figures/bab4/tesis_15.png)

**Gambar 4.16. Aliran dimensi tensor untuk satu segmen.** Pada spiral kontinu, dimensi spasial menjadi `64×64` tanpa mengubah jumlah parameter.

![Amplitudo, aktivasi pertama dan estimasi derau](figures/bab4/tesis_14.png)

**Gambar 4.17. Peta aktivasi aktual cabang spasial Raster (`eog_raster_42_best.pt`).** Substitusi konvolusi pertama di `(0, 0)` menurut Persamaan (2.35)–(2.36) menghasilkan `−0,508307` sebelum GELU dan `−0,155348` sesudahnya.

### 4.5.3 Hasil Pelatihan dan Konvergensi

Seluruh `36` pelatihan berhenti akibat *early stopping* (`25–30` epoch, jauh sebelum batas `100/120`), dan **seluruh `36` checkpoint terbaik berasal dari EMA** (Tabel 4.17, Gambar 4.18, Gambar 4.19). Kerugian latih terus turun sementara skor validasi (Persamaan (2.45)) memburuk sesudah epoch `5–10` (EOG) dan `5–8` (EMG), mengindikasikan *overfitting* dini. Pelatihan grid `64×64` memakan waktu sekitar **4× lebih lama** daripada `32×32`.

**Tabel 4.17. Ringkasan riwayat pelatihan lintas tiga seed (`42, 123, 2026`).**

| Tugas | Metode | Best Epoch | Stop Epoch | Loss Best | Skor Val Terbaik | Menit / run |
|---|---|---|---:|---:|---:|---:|
| EOG | Raster | `5 / 5 / 5` | `25 / 25 / 25` | `0,30130` | `0,30236` | `5,72` |
| EOG | Morton / Z-Order | `6 / 6 / 6` | `26 / 26 / 26` | `0,30584` | `0,30267` | `6,10` |
| EOG | Hilbert | `6 / 6 / 6` | `26 / 26 / 26` | `0,30676` | `0,30423` | `6,23` |
| EOG | Square Spiral | `6 / 6 / 6` | `26 / 26 / 26` | `0,30891` | `0,30566` | `6,20` |
| EOG | Fermat Spiral | `10 / 9 / 10` | `30 / 29 / 30` | `0,30362` | **`0,29959`** | `24,75` |
| EOG | Vogel Spiral | `10 / 9 / 9` | `30 / 29 / 29` | `0,30414` | `0,29984` | `24,52` |
| EMG | Raster | `5 / 5 / 6` | `25 / 25 / 26` | `0,46766` | `0,45241` | `7,90` |
| EMG | Morton / Z-Order | `6 / 6 / 6` | `26 / 26 / 26` | `0,46989` | `0,45266` | `8,28` |
| EMG | Hilbert | `6 / 6 / 6` | `26 / 26 / 26` | `0,46935` | `0,45332` | `8,50` |
| EMG | Square Spiral | `6 / 6 / 6` | `26 / 26 / 26` | `0,47083` | `0,45296` | `8,52` |
| EMG | Fermat Spiral | `7 / 8 / 7` | `27 / 28 / 27` | `0,46951` | `0,45078` | `31,71` |
| EMG | Vogel Spiral | `7 / 8 / 8` | `27 / 28 / 28` | `0,46866` | **`0,45074`** | `32,08` |

![Kurva pelatihan EOG](figures/bab4/tesis_16.png)

**Gambar 4.18. Kurva pelatihan EOG (18 run).** Rerata kerugian latih turun dari `0,41029` menjadi `0,30510` (terpilih) dan `0,18493` (berhenti), sementara skor validasi memburuk dari `0,30239` menjadi `0,34188`.

![Kurva pelatihan EMG](figures/bab4/tesis_17.png)

**Gambar 4.19. Kurva pelatihan EMG (18 run).** Rerata kerugian latih turun dari `0,57334` menjadi `0,46932` (terpilih) dan `0,39028` (berhenti), sementara skor validasi memburuk dari `0,45215` menjadi `0,48174`.

---

## 4.6 Hasil Evaluasi Denoising & Pembahasan

Seluruh metrik dihitung menurut Persamaan (2.46)–(2.50). Hasil validasi berasal dari arsip Kaggle; hasil pengujian berasal dari inferensi lokal bobot beku [inferensi lokal](data_bab4/inferensi_lokal.csv). Verifikasi ulang validasi lokal terhadap arsip Kaggle memberi selisih absolut maksimum **`0,00006015`**.

### 4.6.1 Hasil Pengujian Artefak EOG

**Tabel 4.18. Validasi Kaggle EOG (rata-rata 10 SNR × 3 seed).**

| Pemetaan | Grid | RMSE ± SD ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Raster | `32×32` | `0,386290 ± 0,001328` | `0,370009` | `0,252503` | `0,923114` | `11,557080` |
| Morton / Z-Order | `32×32` | `0,386343 ± 0,001447` | `0,369781` | `0,253802` | `0,923002` | `11,574526` |
| Hilbert | `32×32` | `0,387966 ± 0,000147` | `0,371867` | `0,255317` | `0,922330` | `11,508855` |
| Square Spiral | `32×32` | `0,389467 ± 0,001249` | `0,373483` | `0,256888` | `0,921637` | `11,468764` |
| Fermat Spiral | `64×64` | **`0,383033 ± 0,000554`** | **`0,366317`** | **`0,250374`** | **`0,924291`** | **`11,664797`** |
| Vogel Spiral | `64×64` | `0,383330 ± 0,000470` | `0,366645` | `0,250572` | `0,924175` | `11,655752` |

**Tabel 4.19. Pengujian lokal EOG (340 pasangan × 10 SNR × 3 seed).**

| Pemetaan | Grid | RMSE ± SD ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Raster | `32×32` | `0,377567 ± 0,001891` | `0,362015` | `0,244856` | `0,926479` | `11,728671` |
| Morton / Z-Order | `32×32` | **`0,375089 ± 0,001360`** | **`0,359623`** | `0,242699` | **`0,927501`** | `11,785566` |
| Hilbert | `32×32` | `0,378226 ± 0,001445` | `0,362964` | `0,246409` | `0,926208` | `11,698143` |
| Square Spiral | `32×32` | `0,380493 ± 0,002688` | `0,365546` | `0,248116` | `0,925237` | `11,625164` |
| Fermat Spiral | `64×64` | `0,375632 ± 0,001672` | `0,359866` | **`0,242388`** | `0,927174` | `11,789936` |
| Vogel Spiral | `64×64` | `0,375709 ± 0,001403` | `0,359855` | `0,242488` | `0,927138` | **`11,792771`** |

### 4.6.2 Hasil Pengujian Artefak EMG

**Tabel 4.20. Validasi Kaggle EMG (rata-rata 10 SNR × 3 seed).**

| Pemetaan | Grid | RMSE ± SD ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Raster | `32×32` | `0,558939 ± 0,000465` | `0,551268` | `0,375506` | `0,832723` | `7,902634` |
| Morton / Z-Order | `32×32` | `0,559210 ± 0,001136` | `0,551680` | `0,375633` | `0,832587` | `7,894498` |
| Hilbert | `32×32` | `0,560024 ± 0,001270` | `0,552611` | `0,375849` | `0,832055` | `7,876798` |
| Square Spiral | `32×32` | `0,559881 ± 0,001495` | `0,552348` | `0,374993` | `0,832201` | `7,884016` |
| Fermat Spiral | `64×64` | `0,557834 ± 0,001376` | `0,549790` | `0,372421` | `0,833403` | `7,935346` |
| Vogel Spiral | `64×64` | **`0,557772 ± 0,001217`** | **`0,549760`** | **`0,372405`** | **`0,833487`** | **`7,935445`** |

**Tabel 4.21. Pengujian lokal EMG (452 pasangan × 10 SNR × 3 seed).**

| Pemetaan | Grid | RMSE ± SD ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Raster | `32×32` | `0,568997 ± 0,000608` | `0,560328` | `0,381838` | `0,826297` | `7,776469` |
| Morton / Z-Order | `32×32` | `0,571053 ± 0,001903` | `0,562596` | `0,383058` | `0,825108` | `7,737625` |
| Hilbert | `32×32` | `0,570852 ± 0,001654` | `0,562444` | `0,383376` | `0,825132` | `7,738289` |
| Square Spiral | `32×32` | `0,570351 ± 0,001606` | `0,561847` | `0,381449` | `0,825450` | `7,750452` |
| Fermat Spiral | `64×64` | **`0,566797 ± 0,002803`** | **`0,557884`** | **`0,378612`** | **`0,827718`** | **`7,820657`** |
| Vogel Spiral | `64×64` | `0,566945 ± 0,002586` | `0,558048` | `0,378758` | `0,827687` | `7,817619` |

### 4.6.3 Hasil Evaluasi Berdasarkan Tingkat SNR

Tabel 4.22, Gambar 4.20, dan Gambar 4.21 menunjukkan penurunan galat monoton seiring naiknya SNR masukan (`−7` ke `+2` dB), sementara `ΔSNR` terbesar terjadi pada kondisi paling bising (`−7 dB`: `+14,75 dB` EOG; `+10,16 dB` EMG).

**Tabel 4.22. Metrik uji rata-rata (6 pemetaan × 3 seed) per tingkat SNR.**

| Tugas | SNR (dB) | RMSE ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ | Minimum RMSE |
|---|---:|---:|---:|---:|---:|---:|---|
| EOG | −7 | `0,44888` | `0,42876` | `0,27606` | `0,89863` | `14,75413` | Fermat Spiral |
| EOG | −6 | `0,42416` | `0,40547` | `0,26451` | `0,90855` | `14,23388` | Morton / Z-Order |
| EOG | −5 | `0,40339` | `0,38590` | `0,25516` | `0,91674` | `13,65834` | Morton / Z-Order |
| EOG | −4 | `0,38613` | `0,36967` | `0,24765` | `0,92344` | `13,02603` | Morton / Z-Order |
| EOG | −3 | `0,37199` | `0,35643` | `0,24167` | `0,92884` | `12,33639` | Morton / Z-Order |
| EOG | −2 | `0,36064` | `0,34591` | `0,23701` | `0,93310` | `11,58897` | Morton / Z-Order |
| EOG | −1 | `0,35182` | `0,33785` | `0,23354` | `0,93636` | `10,78393` | Morton / Z-Order |
| EOG | 0 | `0,34529` | `0,33205` | `0,23111` | `0,93876` | `9,92290` | Morton / Z-Order |
| EOG | +1 | `0,34080` | `0,32825` | `0,22956` | `0,94040` | `9,00987` | Morton / Z-Order |
| EOG | +2 | `0,33808` | `0,32616` | `0,22866` | `0,94140` | `8,05264` | Morton / Z-Order |
| EMG | −7 | `0,72549` | `0,71052` | `0,44406` | `0,72776` | `10,16489` | Fermat Spiral |
| EMG | −6 | `0,68238` | `0,66953` | `0,42810` | `0,75463` | `9,66401` | Fermat Spiral |
| EMG | −5 | `0,64385` | `0,63278` | `0,41396` | `0,77952` | `9,13897` | Fermat Spiral |
| EMG | −4 | `0,60890` | `0,59930` | `0,40077` | `0,80246` | `8,59751` | Fermat Spiral |
| EMG | −3 | `0,57664` | `0,56826` | `0,38788` | `0,82353` | `8,04750` | Fermat Spiral |
| EMG | −2 | `0,54636` | `0,53900` | `0,37484` | `0,84283` | `7,49633` | Fermat Spiral |
| EMG | −1 | `0,51755` | `0,51104` | `0,36148` | `0,86044` | `6,95009` | Fermat Spiral |
| EMG | 0 | `0,48988` | `0,48408` | `0,34772` | `0,87643` | `6,41313` | Fermat Spiral |
| EMG | +1 | `0,46318` | `0,45799` | `0,33363` | `0,89088` | `5,88791` | Fermat Spiral |
| EMG | +2 | `0,43744` | `0,43275` | `0,31939` | `0,90383` | `5,37486` | Fermat Spiral |

![Pengaruh SNR terhadap lima metrik uji EOG](figures/bab4/tesis_18.png)

**Gambar 4.20. Pengaruh tingkat SNR terhadap lima metrik uji EOG.** Morton memimpin sembilan dari sepuluh tingkat SNR (`Fermat` unggul pada `−7 dB`).

![Pengaruh SNR terhadap lima metrik uji EMG](figures/bab4/tesis_19.png)

**Gambar 4.21. Pengaruh tingkat SNR terhadap lima metrik uji EMG.** Fermat mencatat rata-rata RMSE terendah pada seluruh sepuluh tingkat SNR.

### 4.6.4 Visualisasi Hasil Denoising

Contoh bentuk gelombang uji pertama (`−3 dB`, `seed 42`) ditampilkan pada Gambar 4.22 (artefak EOG) dan Gambar 4.23 (artefak EMG), sedangkan perbandingan ringkas lima metrik uji lintas pemetaan dirangkum pada Gambar 4.24.

![Contoh rekonstruksi EEG dengan artefak EOG](figures/bab4/tesis_20.png)

**Gambar 4.22. Contoh denoising uji pertama EOG (`−3 dB`, `seed 42`, indeks `3.060`).** RMSE campuran `1,41254` turun menjadi `0,30538–0,33093`.

![Contoh rekonstruksi EEG dengan artefak EMG](figures/bab4/tesis_21.png)

**Gambar 4.23. Contoh denoising uji pertama EMG (`−3 dB`, `seed 42`, indeks `4.062`).** RMSE campuran `1,41254` turun menjadi `0,52114–0,55184`.

![Perbandingan lima metrik uji](figures/bab4/tesis_24.png)

**Gambar 4.24. Ringkasan lima metrik pengujian lokal menurut pemetaan dan artefak.** Selisih antartugas jauh lebih besar daripada selisih antarpemetaan dalam satu tugas.

### 4.6.5 Analisis dan Pembahasan

1. **Integritas 4 sumbu tidak otomatis menentukan peringkat denoising.** Keenam konfigurasi V7 memulihkan `512` bita ternormalisasi secara eksak tanpa model, namun tetap menghasilkan selisih galat denoising (karena *lossless* mempertahankan EEG **beserta** artefaknya).
2. **Ketetanggaan lokal vs cabang temporal.** Hilbert dan Square Spiral sama-sama memiliki `511` transisi bertetangga langsung (`1,00 px`), tetapi Morton (`256` transisi, `1,58 px`) unggul di uji EOG (`0,375089`) dan Fermat/Vogel (`37,57–37,58 px`) unggul di uji EMG (`0,566797–0,566945`). Keberadaan kanal posisi dan cabang temporal 1D memungkinkan model mengompensasi ketiadaan lokalitas polar.
3. **Pergeseran validasi ke uji & variasi antar-seed.** Selisih RMSE antara peringkat pertama dan kedua pada data uji hanya `0,00054` (EOG) dan `0,00015` (EMG) — lebih kecil daripada simpangan baku antar-seed (`0,00136–0,00280`), sehingga tidak membuktikan superioritas statistik satu geometri.
4. **Keterbatasan dan faktor perancu.** Ukuran `64×64` dan *microbatch* `64` hanya digunakan pada dua spiral kontinu sehingga efek resolusi dan geometri tercampur; `3.400` segmen EEG bersih beririsan antara EOG dan EMG; pemisahan subjek asli serta satuan fisik mentah `[PERLU VERIFIKASI]`; dan split uji yang sama pernah diamati pada pengembangan versi V1–V6.

### 4.6.6 Perbandingan dengan Penelitian Terdahulu (Subbab 2.1)

Perbandingan numerik dibatasi pada pembanding lokal baris `10–12` **Tabel 2.1** ([ringkasan pembanding](../experiments/paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv)). Untuk menghindari pemilihan pasca-uji, baris V7 memakai **pemenang validasi** (`Fermat` untuk EOG, `Vogel` untuk EMG). Nilai pembanding berasal dari eksekusi lokal 1 seed, bukan kutipan skor publikasi asli.

**Tabel 4.23. Perbandingan uji lokal V7 (pemenang validasi) terhadap pembanding lokal.**

| Tugas | Model | Parameter | RMSE ↓ | RRMSE_t ↓ | RRMSE_s ↓ | CC ↑ | ΔSNR (dB) ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| EOG | **V7 Fermat** | **`155.726`** | **`0,375632`** | **`0,359866`** | **`0,242388`** | **`0,927174`** | **`11,789936`** |
| EOG | DuoCL | `358.465` | `0,394668` | `0,379949` | `0,260275` | `0,920249` | `11,265858` |
| EOG | GCTNet | `255.937` | `0,394331` | `0,379393` | `0,254422` | `0,918903` | `11,292533` |
| EOG | 2D-STFT-UNet | `841.857` | `0,430581` | `0,418987` | `0,306176` | `0,905632` | `10,328253` |
| EMG | V7 Vogel | `155.726` | `0,566945` | `0,558048` | `0,378758` | `0,827687` | `7,817619` |
| EMG | **DuoCL** | `358.465` | **`0,555897`** | **`0,547066`** | **`0,364472`** | **`0,828828`** | **`8,004612`** |
| EMG | GCTNet | `255.937` | `0,563814` | `0,555847` | `0,384222` | `0,819947` | `7,818105` |
| EMG | 2D-STFT-UNet | `841.857` | `0,558636` | `0,550338` | `0,367916` | `0,824251` | `7,929469` |

Pada EOG, RMSE V7 Fermat sekitar `4,74%` lebih rendah daripada GCTNet dengan jumlah parameter sekitar `56,6%` lebih sedikit daripada DuoCL. Pada EMG, V7 Vogel tertinggal sekitar `1,99%` dari DuoCL lokal. Kesamaan hash data lintas *notebook* pembanding dan kesetaraan anggaran optimisasi masih `[PERLU VERIFIKASI]`.

### 4.6.7 Ringkasan Hasil Penelitian

1. **Pembuktian jaminan *lossless* lintas 4 sumbu:** keempat lintasan diskret (Raster, Morton, Hilbert, Square Spiral) dalam wadah `RGBA float32 PNG` berstatus **Lossless Murni** (`0` tabrakan, *straight-alpha* bebas *alpha premultiplication*). Fermat dan Vogel V7 berstatus **Lossless Bersyarat** (`6` & `8` tabrakan pra-resolusi di `32×32`, `0` di `64×64`; wajib *resolver* dan LUT). Sebaliknya, Base-256 24-bit (`RMSE 1,39e-06`), Grayscale `uint8` (`RMSE 0,00616`), serta sebagian besar varian sirkular dan waktu–frekuensi eksplorasi terbukti bersifat *lossy* terhadap `float32` penuh.
2. **Evaluasi denoising (MiniDnCNN V7 varian D):** pada validasi, Fermat memimpin EOG (`0,383033`) dan Vogel memimpin EMG (`0,557772`); pada uji lokal bobot beku, Morton memimpin EOG (`0,375089`) dan Fermat memimpin EMG (`0,566797`). Pada perbandingan terhadap pembanding lokal (aturan pemenang validasi), V7 unggul pada EOG namun masih tertinggal dari DuoCL pada EMG.
3. ***Trade-off* representasi:** grid `64×64` menghilangkan tabrakan awal spiral kontinu dan mencatat galat validasi/uji EMG sedikit lebih rendah, tetapi meningkatkan waktu latih sekitar empat kali lipat dan menurunkan kepadatan sel dari `50%` menjadi `12,5%`. Kesimpulan akhir dan saran pengembangan disajikan pada BAB V.
