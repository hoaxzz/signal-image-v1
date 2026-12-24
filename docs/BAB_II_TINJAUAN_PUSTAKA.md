# BAB II
# TINJAUAN PUSTAKA DAN LANDASAN TEORI

## 2.1 Penelitian Terdahulu (*Related Work*)

Kajian ini membedakan dua persoalan. Pertama, apakah representasi yang diberikan kepada jaringan masih memuat seluruh sampel asal? Kedua, setelah mempelajari contoh sinyal, apakah jaringan dapat memperkirakan EEG bersih? Pembuktian persoalan pertama memerlukan pemeriksaan transformasi tanpa jaringan. Persoalan kedua memerlukan pasangan masukan dan referensi serta evaluasi pada data yang tidak dipakai untuk memperbarui bobot.

### 2.1.1 Penelitian terdahulu tentang penghilangan artefak EEG

Croft dan Barry (2000) membahas penanganan artefak mata pada EEG. Jiang, Bian, dan Tian (2019) meninjau penanganan artefak secara lebih luas. Pendekatan berbasis regresi dapat memanfaatkan kanal rujukan artefak, sedangkan pemisahan komponen dapat memanfaatkan sejumlah kanal pengamatan. Asumsi ini penting: keberhasilan metode dengan kanal tambahan tidak langsung menunjukkan kemampuannya memulihkan satu segmen dari satu kanal.

EEGdenoiseNet (Zhang dkk., 2021) menyediakan dasar evaluasi terawasi dengan komponen EEG dan artefak. Pencampuran terkendali memungkinkan pengukuran galat terhadap sinyal sebelum kontaminasi. Kelemahannya, campuran sintetis tidak mencakup semua interaksi fisiologis pada rekaman alami. IC-U-Net, sebagaimana dicatat dalam draf lokal, menggunakan campuran komponen independen. Cara memperoleh referensinya berbeda dari penambahan satu jenis artefak berskala.

Gagasan pembelajaran residual pada DnCNN (Zhang dkk., 2017) adalah memperkirakan derau untuk dikurangkan dari masukan. U-Net (Ronneberger dkk., 2015) menghubungkan fitur lintas resolusi, sedangkan mekanisme perhatian (Vaswani dkk., 2017) menyediakan cara memadukan informasi dari posisi berbeda. Ketiganya merupakan sumber gagasan arsitektural, bukan tiga hasil uji pada EEG yang dapat langsung diurutkan. Normalisasi kelompok (Wu dan He, 2018) memisahkan perhitungan statistik fitur dari statistik kelompok contoh pelatihan.

Dalam [implementasi pembanding lokal](../experiments/paper%20sejenis/benchmark_paper_sejenis_denoiser.ipynb), DuoCL memakai dua skala konvolusi temporal dan BiLSTM; GCTNet menggabungkan CNN, Transformer dan pelatihan adversarial. Nama dan atribusi mengikuti notebook. Kesesuaian penuh dengan artikel asli **[PERLU VERIFIKASI]**. Pembanding 2D-STFT-UNet merupakan konfigurasi lokal, bukan publikasi tersendiri. Adapun arsitektur lain seperti ReHA-Net (berbasis *hybrid attention*, konvolusi multiskala *separable*, dan *Reversible Instance Normalization*/ReVIN) **tidak ditemukan** di berkas lokal workspace sehingga hanya dicatat sebagai `[PERLU VERIFIKASI]` tanpa mengutip rincian numerik artikelnya.

### 2.1.2 Penelitian terdahulu tentang transformasi satu ke dua dimensi

Kurva Hilbert (Hilbert, 1891; Sagan, 1994) memberikan dasar penyusunan titik melalui pembagian bidang secara berulang. Pada kisi hingga, satu urutan kunjungan dapat menyatakan alamat penyimpanan yang berbeda untuk setiap sampel. Implikasi sebaliknya tidak selalu berlaku: dua piksel yang bersentuhan dapat menyimpan titik yang berjauhan dalam waktu.

Pendekatan waktu–frekuensi mengisi bidang dengan koefisien, bukan dengan amplitudo asli. Penyimpanan magnitudo saja menghilangkan informasi fase yang diperlukan untuk invers langsung. Sebaliknya, penyimpanan komponen riil dan imajiner membuka kemungkinan sintesis ulang apabila jendela dan pergeserannya memenuhi syarat. Bidang kemiripan, distribusi transisi, dan kekambuhan mengubah arti sel menjadi hubungan antarpengamatan. Keutuhan representasi tersebut tidak dapat dinilai hanya dari banyaknya piksel.

Pada pemetaan spiral, masalah tambahan timbul ketika posisi kontinu harus menempati sel diskret. Penggunaan sudut yang berbeda tidak menjamin bahwa hasil pembulatannya berbeda. Di sisi lain, PNG dapat menyimpan byte secara utuh, tetapi tidak dapat mengembalikan amplitudo yang telah tertimpa sebelum penyimpanan. Karena itu, studi representasi perlu memisahkan geometri, format angka, dan mekanisme pembacaan.

Wang dan Oates (2015) menempatkan pencitraan deret waktu dalam konteks klasifikasi dan imputasi. Hatami dkk. (2018) juga menelaah klasifikasi citra deret waktu. Untuk klasifikasi, dua deret yang mewakili kelas sama dapat diberi representasi serupa. Untuk pemulihan amplitudo, dua deret berbeda yang menjadi citra identik justru menimbulkan ambiguitas. Dengan demikian, hasil klasifikasi tidak dapat dipakai untuk menyimpulkan bahwa suatu transformasi dapat dibalik.

Pada EEG, peta spasial antarelektrode seperti yang dibahas oleh Bashivan dkk. (2016) berbeda dari penataan waktu satu kanal. Pada jenis pertama, letak fitur merujuk pada susunan sensor. Pada jenis kedua, lingkungan piksel dihasilkan oleh urutan indeks. Tidak ada alasan untuk menafsirkan piksel berdekatan sebagai dua bagian otak yang berdekatan. Pendekatan multiskala waktu–frekuensi seperti DTP-Net dalam catatan lokal juga mengolah dua dimensi, tetapi keduanya menyatakan waktu dan frekuensi. Perbedaan makna sumbu ini menentukan informasi yang diperlukan untuk rekonstruksi. Literatur eksternal lain mengenai konversi 1D ke citra atau biner-ke-RGBA (seperti Mari dan Salarian, Tsinganos dkk., maupun Cortesi/`binvis`) serta kurva tambahan seperti Peano, Moore, *snake/boustrophedon*, diagonal/*zigzag*, dan *Gray-code* **tidak ditemukan** di berkas lokal workspace (`[PERLU VERIFIKASI]`).

Gambar 2.1 mengelompokkan sumber menurut pertanyaan yang dapat dijawab.

![Peta literatur](figures/bab2/01_pustaka.png)

**Gambar 2.1. Peta penelitian terdahulu.** Studi sinyal menentukan acuan evaluasi, teori representasi menjelaskan penempatan nilai, dan studi arsitektur menjelaskan bagaimana nilai tersebut digunakan.

### 2.1.3 Ringkasan dan posisi penelitian

Tabel 2.1 membedakan informasi bibliografis dari deskripsi implementasi lokal. Tanda PV berarti **[PERLU VERIFIKASI]** pada artikel asli; tanda pisah berarti tidak berlaku. Temuan ditulis sebagai kontribusi yang dapat diidentifikasi, bukan angka yang diperkirakan. Keterbatasan mengacu pada pemanfaatan sumber untuk pertanyaan penelitian ini.

**Tabel 2.1. Matriks penelitian terdahulu dan pembanding**

| No | Peneliti & tahun | Metode / arsitektur | Representasi & format | Dataset & artefak | SNR | Metrik | Temuan utama | Sifat *lossless* | Keterbatasan |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Croft & Barry, 2000 | Ulasan koreksi okular | Deret EEG | EEG, mata | — | Beragam | Memusatkan perhatian pada koreksi okular | Tidak dibahas | Tidak menguji geometri kisi |
| 2 | Jiang dkk., 2019 | Ulasan penghilangan artefak | Sinyal | EEG, beragam | — | Beragam | Mengelompokkan pendekatan penanganan artefak | Tidak dibahas | Bukan satu protokol uji |
| 3 | H. Zhang dkk., 2021 | EEGdenoiseNet | Segmen 1D | EEG, EOG, EMG | PV | Galat relatif dan korelasi; detail PV | Menyediakan acuan evaluasi terawasi | N/A (1D langsung) | Campuran sintetis |
| 4 | K. Zhang dkk., 2017 | DnCNN | Citra | Derau citra | — | PV | Mempelajari residual | N/A (citra asli) | Bukan evaluasi EEG |
| 5 | Ronneberger dkk., 2015 | U-Net | Citra multiresolusi | Citra biomedis | — | Segmentasi | Menghubungkan fitur penyandi dan pengurai | N/A (segmentasi) | Tujuan berbeda dari pemulihan amplitudo |
| 6 | Chuang dkk., 2022 (PV) | IC-U-Net | Campuran komponen | EEG; detail PV | PV | PV | Menggunakan komponen independen untuk denoising | PV | Pembentukan target berbeda |
| 7 | Hilbert, 1891; Sagan, 1994 | Kurva pengisi ruang | Lintasan 2D | — | — | Geometri | Dasar konstruksi lintasan berorientasi | Bijektif diskret (murni) | Tidak menjamin mutu keluaran CNN |
| 8 | Wu & He, 2018 | Group Normalization | Fitur berkelompok | PV | — | PV | Normalisasi tanpa statistik lintas contoh | N/A | Tidak menguji keterbalikan sinyal |
| 9 | Vaswani dkk., 2017 | Perhatian | Urutan | Bahasa | — | PV | Memadukan informasi antarposisi | N/A | Bukan pembanding langsung EEG |
| 10 | Wang dkk., 2023 (PV) | DuoCL lokal | CNN dua skala, BiLSTM (1D) | EEGdenoiseNet, EOG/EMG lokal | −7…+2 dB lokal | RMSE, dua RRMSE, CC, ΔSNR lokal | Acuan pemodelan deret waktu | N/A (1D langsung) | Kesetaraan implementasi PV |
| 11 | Yin dkk., 2023 (PV) | GCTNet lokal | CNN dan Transformer (1D) | Sama dengan no. 10 | Sama | Sama | Acuan konteks lokal dan global | N/A (1D langsung) | Prosedur adversarial berbeda |
| 12 | Pembanding lokal, tanpa atribusi artikel | 2D-STFT-UNet | Magnitudo STFT 2D | Sama dengan no. 10 | Sama | Sama | Memisahkan representasi spektral dari susunan indeks | *Lossy* (fase berderau) | Fase berasal dari masukan berderau |
| 13 | Wang & Oates, 2015 | Klasifikasi dan imputasi | Citra deret waktu (GAF/MTF) | Deret waktu; rincian PV | — | Tugas prediktif, PV | Menghubungkan relasi waktu dengan citra | *Lossy*/non-injektif | Akurasi kelas bukan galat invers |
| 14 | Hatami dkk., 2018 | CNN klasifikasi | Citra deret waktu (RP) | PV | — | Klasifikasi, PV | Citra menjadi masukan CNN | Non-invertibel | Tidak mengukur pemulihan EEG |
| 15 | Bashivan dkk., 2016 | CNN rekuren | Representasi spasial EEG | EEG multikanal; PV | — | PV | Susunan sensor sebagai konteks | *Lossy* (proyeksi) | Bukan pemetaan urutan satu kanal |
| 16 | Yang dkk., 2018 | Pembelajaran mendalam | EEG | Artefak mata; PV | PV | PV | Menargetkan pengurangan artefak mata | N/A | Transfer ke EMG belum terverifikasi |
| 17 | Pei dkk., 2024 (PV) | DTP-Net multiskala | Waktu–frekuensi | EEG, PV | PV | PV | Pemakaian ulang fitur pada beberapa skala | PV | Versi judul lokal berbeda |
| 18 | He dkk., 2016 | Pembelajaran residual | Citra | Pengenalan citra | — | Klasifikasi | Jalur pintas pada blok fitur | N/A | Bukan uji artefak EEG |

**Celah penelitian.** Dalam sumber lokal yang dapat diperiksa, belum tersedia satu pembandingan yang sekaligus menguji keunikan alamat, pemulihan byte, jarak temporal-spasial, dan denoising pada pasangan EEG yang sama dalam enam susunan. Ini adalah batas kajian lokal, bukan pernyataan bahwa penelitian serupa belum pernah dilakukan. Posisi penelitian ialah menilai kedua lapis bukti tersebut secara terpisah dan mencatat pengaruh resolusi sebagai faktor perancu.

## 2.2 Sinyal EEG dan artefak

EEG merepresentasikan perubahan potensial listrik terhadap waktu. Istilah bersih menyatakan referensi sebelum pencampuran, bukan ketiadaan seluruh derau. Sebagai orientasi, rentang yang lazim disebut delta sekitar 0,5–4 Hz, theta 4–8 Hz, alfa 8–13 Hz, dan beta 13–30 Hz; batas antaracuan bisa berbeda. Rentang ini bukan batas filter penelitian. EOG sering tampak sebagai simpangan lambat beramplitudo besar. EMG dapat berupa letupan cepat berspektrum lebar yang bertumpang tindih dengan EEG. Penyaringan hanya berdasarkan frekuensi berisiko ikut menghilangkan komponen EEG. SNR dalam desibel menyatakan perbandingan daya sinyal dan gangguan; nilai negatif menunjukkan daya gangguan lebih besar.

## 2.3 Landasan teori dan perumusan prapemrosesan

### 2.3.1 Pembentukan sinyal terkontaminasi

Untuk vektor sumber $u$ dengan $N$ titik dan indeks $k=0,\ldots,N-1$, $\mu$ dan $\sigma$ menyatakan rata-rata dan simpangan baku populasi. Standardisasi masing-masing sumber menghasilkan $Z(u)$.

$$
\mu_u=N^{-1}\sum_k u_k,\quad \sigma_u=\sqrt{N^{-1}\sum_k(u_k-\mu_u)^2},\quad
Z(u)_k=(u_k-\mu_u)/d,\quad d=\begin{cases}\sigma_u&\sigma_u>0\\1&\text{lainnya}.\end{cases}
\tag{2.1}
$$

Daya rata-rata $P$ dan akar rata-rata kuadrat (RMS) menggunakan semua titik, bukan cuplikan ilustrasi.

$$
P(u)=N^{-1}\sum_k u_k^2,\qquad \mathrm{RMS}(u)=\sqrt{P(u)}.
\tag{2.2}
$$

Misalkan $x$ EEG dan $a$ artefak setelah standardisasi terpisah. Untuk derau tambahan $n$ berdaya positif, SNR aktual $q$ dalam dB ialah

$$
q=10\log_{10}\big(P(x)/P(n)\big).
\tag{2.3}
$$

Untuk target $q$ dan derau berupa artefak berskala, faktor per pasangan adalah

$$
\alpha_q=\begin{cases}\sqrt{P(x)/(P(a)10^{q/10})}&P(a)>0\\0& P(a)=0.\end{cases}
\tag{2.4}
$$

Campuran $y$ menggunakan satu jenis artefak per pasangan. Pada artefak konstan dengan daya nol setelah pemusatan, target SNR berhingga tidak tercapai.

$$
y_k=x_k+\alpha_q a_k,\qquad n_k=y_k-x_k.
\tag{2.5}
$$

### 2.3.2 Normalisasi dan denormalisasi sinyal

Skala kedua $s$ hanya memakai campuran yang tersedia saat inferensi. Masukan $z$ tidak dikurangi rata-ratanya lagi. Prediksi ternormalisasi $\widehat z$ dikembalikan ke skala target $x$.

$$
s=\begin{cases}\sigma_y&\sigma_y>10^{-6}\\1&\text{lainnya},\end{cases}
\quad z_k=y_k/s,\quad\widehat x_k=s\widehat z_k.
\tag{2.6}
$$

Penyimpanan $s$ diperlukan untuk memulihkan amplitudo; skala ini bukan simpangan baku EEG bersih. Penggunaan statistik masukan sendiri menghindari kebutuhan target pada tahap ini. Pembagian data tetap harus mencegah salinan pasangan yang sama berada di bagian berbeda.

## 2.4 Transformasi satu dimensi ke dua dimensi

Untuk memisahkan akar kehilangan informasi secara tegas, kandidat transformasi sinyal 1D ke citra 2D dipetakan ke dalam **empat sumbu rancangan**: (1) **Sumbu 1 — *Spatial Mapping*** (aturan pemetaan indeks $k$ ke koordinat 2D), (2) **Sumbu 2 — *Channel Encoding*** (kanal tunggal, `float`+masker+topologi, atau pemecahan *byte* 4-kanal RGBA), (3) **Sumbu 3 — Kuantisasi & Format Penyimpanan** (`float32`, kuantisasi `uint8`, *fixed-point* 24-bit, dan kompresi *lossless* PNG dengan pemeriksaan *straight alpha*), serta (4) **Sumbu 4 — Resolusi Grid** ($H \times W$, rasio kapasitas terhadap $N$, *fill ratio*, dan risiko *collision* polar pada grid kecil).

### 2.4.1 Formulasi umum pemetaan koordinat

Untuk metode $m$, alamat $f_m$ terdiri atas baris $r$ ke bawah dan kolom $c$ ke kanan. Indeks dimulai dari nol. Matriks amplitudo $M$ dan masker $I$ berawal dari nol. Masker membedakan amplitudo nol dari sel kosong.

$$
z=(z_0,\ldots,z_{N-1}),\quad f_m(k)=(r_k,c_k),\quad M[r_k,c_k]=z_k,\quad I[r_k,c_k]=1.
\tag{2.7}
$$

Kisi dengan tinggi $H$ dan lebar $W$ memiliki kapasitas $C$. Jika $b$ posisi dikhususkan untuk metadata, jumlah pengisi nol $p$ tidak boleh negatif. Kisi penelitian berbentuk persegi.

$$
C=HW,\qquad p=C-N-b\geq0,\quad 0\le r_k<H,\quad0\le c_k<W.
\tag{2.8}
$$

### 2.4.2 Sifat lossless dan klasifikasinya

Pada himpunan indeks aktif $K$, keunikan alamat setara dengan banyaknya sel aktif yang sama dengan panjang sumber.

$$
K=\{0,\dots,N-1\},\quad i,j\in K,\quad i\ne j\Rightarrow f_m(i)\ne f_m(j)
\quad\Longleftrightarrow\quad |f_m(K)|=N.
\tag{2.9}
$$

Dengan demikian, fungsi injektif ke seluruh kisi bersifat bijektif **ke himpunan sel aktif**, bukan selalu ke seluruh piksel. Jika tabel koordinat dapat dihasilkan ulang dan pembacaan mengikuti tabel yang sama, setiap indeks mengakses tepat satu nilai yang ditulisnya. Bukti ini tidak berlaku apabila representasi bilangan turut berubah.

Untuk penyandi $E$, pembaca $D$, serta deret byte $B$ dari vektor masukan dengan tipe tetap, integritas eksak mengharuskan

$$
B(D(E(z)))=B(z).
\tag{2.10}
$$

Dalam format RGBA, empat byte *little-endian* satu `float32` menjadi empat kanal satu piksel, bukan pembulatan nilai menjadi satu tingkat abu-abu. Skala dan panjang dapat menempati dua posisi khusus. PNG tidak membalik pembulatan yang terjadi sebelum penyandian.

Gambar 2.2 memperlihatkan akibat penggunaan satu alamat oleh dua indeks.

![Alamat unik dan tertimpa](figures/bab2/02_integritas.png)

**Gambar 2.2. Alamat unik dibandingkan dengan penimpaan.** Jika satu sel hanya menyimpan nilai terakhir, dua masukan yang berbeda dapat dibaca sebagai keluaran yang sama.

Klasifikasi operasional dibatasi pada lapisan yang diperiksa:

1. **Lossless murni:** aturan diskret membentuk urutan unik secara konstruksi pada domain yang didukung dan nilai disimpan tepat tanpa koreksi.
2. **Lossless bersyarat:** keunikan atau pemulihan bergantung pada tabel, parameter, penanganan tabrakan, atau syarat invers tertentu. Pemulihan mendekati eksak dalam aritmetika numerik harus dibedakan dari identitas byte.
3. **Lossy:** ada penimpaan destruktif, pemotongan nilai, kuantisasi banyak-ke-satu, atau komponen esensial yang tidak disimpan. Pembatasan koordinat sendiri belum membuktikan hilangnya amplitudo jika keunikan dipulihkan sebelum penulisan.

### 2.4.3 Rumus Matematis Seluruh Kandidat Spatial Mapping (Sumbu 1)

**Raster.** Pembagian bulat menentukan baris dan sisa pembagian menentukan kolom.

$$
r_k=\lfloor k/W\rfloor,\qquad c_k=k\bmod W.
\tag{2.11}
$$

Pasangan tersebut menentukan kembali indeks secara unik. Perpindahan ke baris berikutnya dapat melompati lebar bidang.

**Morton atau Z-Order.** Pada sisi $H=W=2^p$, bit $b_j$ dihitung dari kanan. Bit ganjil menjadi baris dan bit genap menjadi kolom.

$$
b_j=\lfloor k/2^j\rfloor\bmod2,\qquad
r_k=\sum_{i=0}^{p-1}2^ib_{2i+1},\qquad c_k=\sum_{i=0}^{p-1}2^ib_{2i}.
\tag{2.12}
$$

Penyisipan kembali kedua kelompok bit memulihkan semua bit asal. Polanya membentuk blok kuadran, tetapi lintasan antarkuadran dapat melompat.

**Hilbert.** Pada sisi pangkat dua, mulai dengan sisa indeks $t=k$, koordinat mendatar dan tegak $X=Y=0$, serta sisi blok $l=1$. Penanda kuadran $a,b$ menggunakan operasi XOR $\oplus$.

$$
a=\lfloor t/2\rfloor\bmod2,\qquad b=(t\bmod2)\oplus a.
\tag{2.13}
$$

Orientasi lokal disesuaikan dengan pertukaran sumbu dan pencerminan.

$$
(X',Y')=\begin{cases}(X,Y)&b=1\\(Y,X)&b=0,\ a=0\\
(l-1-Y,l-1-X)&b=0,\ a=1.\end{cases}
\tag{2.14}
$$

Setelah penyesuaian, koordinat digeser dan dua bit dikonsumsi. Proses berhenti ketika sisi blok mencapai sisi kisi.

$$
(X,Y)\gets(X'+la,Y'+lb),\quad t\gets\lfloor t/4\rfloor,\quad l\gets2l,\quad (r_k,c_k)=(Y,X)\ \text{pada akhir}.
\tag{2.15}
$$

Keempat kuadran saling lepas. Pertukaran dan pencerminan adalah permutasi di dalam blok. Dengan demikian, penggabungan empat lintasan unik tetap unik.

**Spiral persegi.** Untuk sisi genap, $D$ menyimpan vektor perubahan baris dan kolom. Nomor ruas $j$ berawal dari nol, dan $L_j$ adalah panjang ruas.

$$
f(0)=(H/2-1,H/2-1),\quad D=[(0,1),(1,0),(0,-1),(-1,0)],\quad
L_j=1+\lfloor j/2\rfloor,\quad f(k+1)=f(k)+D[j\bmod4].
\tag{2.16}
$$

Ruas menambah lapisan luar tanpa memasuki ulang lapisan yang sudah ditempati. Hanya posisi di dalam bidang yang dicatat. Keempat aturan diskret di atas tidak memerlukan koreksi tabrakan untuk ukuran yang didukung.

**Fermat dan Vogel.** Pusat geometris $a$, batas radius $R$, sudut emas $\gamma$ dan arah $\theta_k$ digunakan bersama. Nama Fermat dan Vogel menunjuk dua implementasi spesifik, bukan semua spiral dalam literatur.

$$
a=(H-1)/2,\quad R=0{,}96a,\qquad\gamma=\pi(3-\sqrt5),\qquad\theta_k=k\gamma.
\tag{2.17}
$$

Untuk $N>1$, Fermat memulai lintasan di pusat dan mencapai radius maksimum. Vogel memakai titik tengah interval luas; pergeseran setengah langkah hanya diterapkan pada indeks radial.

$$
\rho^F_k=R\sqrt{k/(N-1)},\qquad \rho^V_k=R\sqrt{(k+0{,}5)/N}.
\tag{2.18}
$$

Baris pecahan $u$ menggunakan sinus, kolom $v$ menggunakan kosinus. Operator $Q$ membulatkan ke integer terdekat (setengah tepat menuju genap) lalu membatasi ke rentang kisi.

$$
(u_k,v_k)=(a+\rho_k\sin\theta_k,a+\rho_k\cos\theta_k),\quad
Q(t)=\min(H-1,\max(0,\operatorname{round}(t))).
\tag{2.19}
$$

Jika sel usulan $d_k$ sudah terisi, dicari sel bebas terdekat dengan posisi ideal. $F_k$ ialah himpunan sel yang masih tersedia sebelum indeks $k$ diproses.

$$
d_k=(Q(u_k),Q(v_k)),\qquad f(k)=
\begin{cases}d_k&d_k\in F_k\\
\underset{(r,c)\in F_k}{\arg\min}\big[(r-u_k)^2+(c-v_k)^2\big]&\text{lainnya}.\end{cases}
\tag{2.20}
$$

Jika jarak sama, dipilih baris terkecil lalu kolom terkecil. Sel terpilih dikeluarkan dari himpunan bebas. Selama kapasitas mencukupi, setiap tahap mempunyai sedikitnya satu pilihan. Proses itu menjamin keunikan alamat akhir, bukan kesamaan koordinat dengan kurva kontinu.

Gambar 2.3 membandingkan lintasan pada kisi konseptual yang sama.

![Geometri pemetaan](figures/bab2/03_geometri.png)

**Gambar 2.3. Geometri enam aturan pemetaan.** Warna menyatakan urutan indeks. Kedekatan waktu tidak selalu sejalan dengan kedekatan piksel.

**Kandidat sirkular terdahulu.** Pada konstruksi berikut, $R$ diganti dengan 0,92 kali koordinat pusat. Pasangan dalam Persamaan (2.21)–(2.24) ditulis sebagai radius dan sudut, lalu diproyeksikan menurut Persamaan (2.19) tanpa koreksi otomatis. Gunakan $t=(k+1)/N$, $h_k=(z_k-\min z)/\max(\max z-\min z,10^{-12})$, serta $K=8$ putaran. Label mengacu pada fungsi `m1`–`m14`, bukan urutan mutu.

$$
\begin{aligned}
1 &: (R(0{,}15+0{,}75h_k),2\pi k/N),&
2 &: (Rt,2\pi Kt),\\
3 &: (R\sqrt t,2\pi K\sqrt t),&
4 &: (R\sqrt t,2{,}39996323(k+1)).
\end{aligned}
\tag{2.21}
$$

Urutannya ialah polar langsung, Archimedes, Fermat lama, dan Vogel lama. Pada metode 3, sudut **dan** radius sebanding dengan akar waktu. Aturan tersebut bukan Persamaan (2.18). Peta berbasis amplitudo juga membutuhkan alamat saat dekode.

Untuk pola titik simetris (5), gunakan enam sumbu $j=0,\ldots,5$ dan tunda tiga. Peta Hilbert polar (6) memakai sinyal analitik $A=z+\mathrm i\,\mathcal H(z)$ dengan transformasi Hilbert $\mathcal H$, bukan kurva Hilbert. Poincaré (7) menggunakan pasangan tertunda empat titik, $d_k=\sqrt{z_k^2+z_{k+4}^2}$. Hanya pasangan yang tersedia dipakai.

$$
\begin{aligned}
5 &: (Rh_k,2\pi j/6\pm\pi h_{k+3}/3),\\
6 &: (R|A_k|/(\max|A|+10^{-12}),\arg A_k),\\
7 &: (Rd_k/(\max d+10^{-12}),\operatorname{atan2}(z_{k+4},z_k)).
\end{aligned}
\tag{2.22}
$$

Metode 5 dan 7 menyimpan kepadatan dengan logaritma satu ditambah hitungan. Urutan titik tidak disimpan. Pada FFT polar (8), $X_j$ ialah koefisien Fourier satu sisi, $J$ jumlah koefisien. Pada kisi bernama *learnable* (9) dan sektor (10), $i$ indeks radial 0–15 dan $j$ indeks sudut 0–31. Pada cincin (11), $i$ adalah cincin 0–7, $j$ indeks dalam cincin, dan $L=\lfloor N/8\rfloor$ untuk panjang yang digunakan.

$$
\begin{aligned}
8 &: (Rj/(J-1),\arg X_j),\\
9,10 &: (R(i+0{,}5)/16,2\pi(j+\delta)/32),\quad\delta_9=0,\quad\delta_{10}=0{,}5,\\
11 &: (R(i+0{,}75)/8{,}5,2\pi j/L).
\end{aligned}
\tag{2.23}
$$

Metode 8 menyimpan magnitudo, lalu menaksir fase dari sudut piksel. Metode 9 menulis langsung pada kisi tetap tanpa optimisasi parameter dalam fungsi tersebut. Metode 10 mengisi cakram menurut nomor sektor dan membaca pusat sektor, bukan hanya menulis titik pusat. Indeks sektor diperoleh dari bagian bulat radius relatif kali 16 dan sudut relatif satu putaran kali 32, dibatasi pada indeks terakhir.

Pada GAF polar (12) dan kekambuhan polar (13), deret diinterpolasi linear menjadi $M=32$ titik. Indeks pasangannya adalah $i,j$. Pada skalogram polar (14), $i$ menomori 16 skala geometris dari 2 hingga 32 dan $k$ menomori waktu.

$$
12,13:\ (R|i-j|/(M-1),\pi(i+j)/(M-1)),\qquad
14:\ (R(i+1)/16,2\pi k/N).
\tag{2.24}
$$

**Medan dinamis dan format amplitudo.** Dengan $\phi_i=\arccos h_i$, GASF memakai jumlah sudut. GADF adalah varian selisih yang disebut dalam draf, bukan pengujian tersendiri. MTF menggunakan keadaan kuantil $s_i$ dalam delapan kelas dan peluang transisi $P_{ab}$ dari hitungan transisi berurutan yang dinormalisasi per baris (baris kosong tetap nol). RP memakai fungsi indikator $\mathbf1$.

$$
G^+_{ij}=\cos(\phi_i+\phi_j),\quad G^-_{ij}=\sin(\phi_i-\phi_j),\quad
\mathrm{MTF}_{ij}=P_{s_i s_j},\quad \mathrm{RP}_{ij}=\mathbf1[|z_i-z_j|\le0{,}25\sigma_z].
\tag{2.25}
$$

Pada rentang nol sampai satu, diagonal GASF dapat dipulihkan melalui akar dari setengah jumlah diagonal dan satu, dengan minimum dan maksimum tetap tersedia; pembulatan dapat mengubah nilai. Metode 12–13 menggunakan medan tersebut pada deret pendek hasil interpolasi.

### 2.4.4 Rumus Skema Encoding Kanal, Kuantisasi, dan Format Citra (Sumbu 2 & 3)

Untuk citra abu-abu 8-bit (`uint8`), $l$ dan $d$ ialah minimum dan rentang yang diamankan seperti pada $h$. Kuantisasi 8 bit berbeda dari penyimpanan empat byte `float32`.

$$
q_k=\operatorname{round}(255h_k),\qquad z'_k=l+d\,q_k/255.
\tag{2.26}
$$

**Skema *channel encoding* RGBA dan kuantisasi *fixed-point* 24-bit.** Pada skema pengemasan IEEE-754 `float32` *little-endian* ke citra 4-kanal `RGBA uint8`, tiap nilai 32-bit direpresentasikan oleh urutan empat *byte* $b_{k,0},\dots,b_{k,3}$ tanpa pembulatan; dua sel terakhir menyimpan faktor skala $s$ dan panjang $N$. Pembacaan ulang menggabungkan kembali keempat kanal untuk memulihkan pola bita asli.

$$
\mathrm{RGBA}[r_k,c_k]=\big(b_{k,0},\,b_{k,1},\,b_{k,2},\,b_{k,3}\big),\qquad b_{k,j}\in\{0,\dots,255\}.
\tag{2.27}
$$

Pada skema eksplorasi *fixed-point* **Base-256 24-bit RGBA** untuk rentang simetris $[-S_{\max}, +S_{\max}]$ dengan bentang $\Delta S = 2S_{\max}$ dan tingkat maksimum $Q_{\max}=2^{24}-1$, amplitudo dipetakan menjadi bilangan bulat 24-bit $q_k$ lalu dipecah ke tiga kanal `(R, G, B)` dengan kanal alfa tetap `255`. Batas atas galat pembulatan teoretis ditentukan oleh setengah langkah kuantisasi $\varepsilon_q$.

$$
q_k=\operatorname{round}\!\left(\operatorname{clip}\!\left(\frac{z_k+S_{\max}}{\Delta S},0,1\right)Q_{\max}\right),\quad
(R,G,B)_k=\big(\lfloor q_k/2^{16}\rfloor,\,\lfloor q_k/2^8\rfloor\bmod 256,\,q_k\bmod 256\big),\quad
\varepsilon_q=\frac{\Delta S}{2Q_{\max}}.
\tag{2.28}
$$

Untuk membedakan identitas biner murni dari kesamaan numerik, tingkat kecocokan *bit-exact* $\mathrm{BER}_{\rm exact}$ mengukur fraksi elemen dengan representasi byte identik sebelum dan sesudah penyimpanan *round-trip* (target ideal `1,0` atau `100%`). Pada PNG *straight alpha* (tidak terpremultiplikasi), kanal `(R, G, B)` wajib dipertahankan utuh meskipun kanal `A = 0`.

$$
\mathrm{BER}_{\rm exact}=\frac{1}{N}\sum_{k=0}^{N-1}\mathbf1\big[B(z'_k)=B(z_k)\big].
\tag{2.29}
$$

### 2.4.5 Pengaruh Teoritis Resolusi Grid (Sumbu 4)

Ukuran grid $H \times W$ mengatur trade-off antara kepadatan sel (*fill ratio*, Persamaan (2.53)), overhead *padding*, biaya komputasi konvolusi 2D, dan probabilitas *collision* pada proyeksi polar kontinu: memperbesar sisi $H$ menurunkan kepadatan titik namun memperlebar jarak antar-titik pada kisi diskret sehingga mengurangi risiko dua indeks berdekatan jatuh ke sel integer yang sama.

**Transformasi waktu–frekuensi (pembanding non-injektif / aproksimasi).** Untuk jendela Hann $w$ sepanjang $L$, langkah $D$, indeks bingkai $j$ dan frekuensi $b$, koefisien STFT ditulis dengan konstanta skala $c$ mengikuti pustaka.

$$
S_{jb}=c\sum_{n=0}^{L-1}z_{jD+n}w_n e^{-2\pi\mathrm i bn/L},\qquad
S^{(t+1)}=|S|\exp\{\mathrm i\arg[\mathrm{STFT}(\mathrm{iSTFT}(S^{(t)}))]\}.
\tag{2.30}
$$

Indeks waktu merujuk deret yang telah diperpanjang di tepi. Versi kompleks menyimpan kedua bagian dan panjang, lalu memakai sintesis tumpang tindih. Versi magnitudo memakai perkiraan fase Griffin–Lim sebanyak 32 iterasi, dengan panjang jendela 64 dan langkah 16. Fase asli tidak dijamin kembali.

Untuk CWT Morlet, $\omega$ frekuensi sudut diskret, $\mathcal F$ transformasi Fourier, $a$ skala, dan $\mathrm i$ satuan imajiner. Versi biasa memakai 32 skala geometris dari 1 sampai 64.

$$
W_a=\mathcal F^{-1}\{\mathcal F(z)\sqrt a\,\pi^{-1/4}e^{-(a\omega-6)^2/2}\mathbf1[\omega>0]\}.
\tag{2.31}
$$

Visualisasi magnitudo tidak sama dengan data untuk invers pendekatan yang memakai bagian riil. Pada metode 14 bagian riil diproyeksikan ke cincin. Pada SWT Haar, $A_0=z$, $j=0,\ldots,3$, dan $T_d$ menggeser secara melingkar ke kiri sejauh $d=2^j$. Pendekatan $A$ dan detail $D$ dipertahankan tanpa desimasi.

$$
A_{j+1}=(A_j+T_dA_j)/\sqrt2,\quad D_j=(A_j-T_dA_j)/\sqrt2,\quad
A_j=\frac{A_{j+1}+D_j+T_{-d}(A_{j+1}-D_j)}{2\sqrt2}.
\tag{2.32}
$$

### 2.4.6 Formulasi Inverse Mapping dan Decoding Rekonstruksi

Jika $P$ adalah matriks yang dibaca, $p$ hasil perataan per baris, dan $j_k$ alamat linear, deret pulih $q$ ialah

$$
j_k=Wr_k+c_k,\qquad q_k=P[r_k,c_k]=p_{j_k},\qquad k=0,\ldots,N-1.
\tag{2.33}
$$

Alamat tambahan dilewati. Untuk uji tanpa model, $P$ adalah matriks masukan. Untuk denoising, $P$ adalah keluaran spasial dan $q$ masih dipadukan dengan prediksi temporal. Persamaan (2.6) mengembalikan skala setelah kedua cabang digabungkan.

## 2.5 Arsitektur pembelajaran mendalam dan pelatihan

### 2.5.1 Fitur spasial dan temporal

Posisi suatu sampel di dalam urutan waktu dapat berbeda dari posisinya di bidang. Untuk membedakan keduanya, tiga kanal posisi disandingkan dengan amplitudo dan masker. Nilai pada sel nonaktif diatur nol. Untuk panjang lebih dari satu, posisi relatif dan dua fungsi fasenya adalah

$$
\tau_k=-1+2k/(N-1),\qquad T[f(k)]=(\tau_k,\sin(\pi\tau_k),\cos(\pi\tau_k)).
\tag{2.34}
$$

Konvolusi pada jaringan melakukan korelasi silang tanpa membalik kernel. Untuk peta masukan $X$, kanal masukan $i$, kanal keluaran $o$, lokasi $\mathbf p$, himpunan offset kernel $\mathcal K$, dilasi $d$, bobot $W$ dan bias $b$, berlaku

$$
Y_o(\mathbf p)=b_o+\sum_i\sum_{\mathbf u\in\mathcal K}
W_{oi}(\mathbf u)X_i(\mathbf p+d\mathbf u).
\tag{2.35}
$$

Lokasi dan offset berdimensi satu untuk sinyal atau dua untuk citra. Masukan di luar batas diisi nol. Dilasi memperlebar jangkauan tanpa menambah koefisien kernel. Untuk nilai skalar $v$, GELU menggunakan fungsi distribusi kumulatif normal baku $\Phi$, sedangkan sigmoid membatasi bobot antara nol dan satu.

$$
g(v)=v\Phi(v),\qquad h(v)=(1+\exp(-v))^{-1}.
\tag{2.36}
$$

Normalisasi kelompok menghitung rata-rata $\mu_G$ dan varians populasi $\sigma_G^2$ atas fitur satu contoh di dalam kelompok kanal $G$, termasuk posisi spasial atau temporalnya. Parameter skala $\gamma_i$ dan pergeseran $\beta_i$ dipelajari per kanal.

$$
\mathrm{GN}(X_i)=\gamma_i(X_i-\mu_G)/\sqrt{\sigma_G^2+10^{-5}}+\beta_i .
\tag{2.37}
$$

Dengan $C_{b,d}$ sebagai konvolusi berukuran sisi $b$ dan dilasi $d$, dan $D$ sebagai pengabaian kanal acak selama pelatihan atau identitas saat evaluasi, blok spasial dan pengurangan derau ditulis

$$
B_d(X)=X+D\{g[\mathrm{GN}(C_{3,d}X+C_{1,1}X)]\},
\qquad P=M-\mathcal N(M,I,T).
\tag{2.38}
$$

$\mathcal N$ adalah jaringan perkiraan derau, $M$ amplitudo dan $I$ masker. Di akhir susunan blok, perhatian kanal mengalikan setiap peta $X_i$ dengan satu bobot. Vektor $\bar X$ memuat rata-rata spasial tiap kanal, $L_1,L_2$ adalah transformasi linear dengan bias yang memperkecil lalu mengembalikan dimensi kanal.

$$
w=h(L_2(g(L_1(\bar X)))),\qquad X'_i=w_i X_i .
\tag{2.39}
$$

Cabang temporal menggabungkan tiga konvolusi lebar 3, 9 dan 25 menjadi fitur awal $Z_0$. Notasi $[\,;\,]$ menyatakan penggabungan kanal. Setiap blok memperbarui fitur $Z$ dengan kernel lebar lima. Transformasi Fourier riil ortonormal $\mathcal F_o$ menghasilkan spektrum kompleks $S$. Fungsi $G$ berupa dua konvolusi dengan GELU di tengah. Fitur akhir $Z_4$ digabung dengan sinyal tersaring $b$. Fungsi $C$ menaksir derau dan $R$ memberi koreksi dua lapisan.

$$
\begin{aligned}
Z_{j+1}&=Z_j+g(\mathrm{GN}(C_{5,d_j}Z_j)),\quad (d_0,d_1,d_2,d_3)=(1,4,16,32),\\
S&=\mathcal F_o(z),\qquad b=\mathcal F_o^{-1}\{S\odot h(G(\log(1+|S|)))\},\\
u&=z-C([Z_4;b]),\qquad p=u+R([u;z]).
\end{aligned}
\tag{2.40}
$$

Simbol $\odot$ menyatakan perkalian elemen seposisi. Gerbang $A$ terdiri atas konvolusi, GELU, dan konvolusi kedua. Bobot $v_k$ mengatur perpaduan prediksi spasial $q_k$ dari Persamaan (2.33) dan temporal $p_k$ pada waktu yang sama.

$$
v=h(A([z;q;p])),\qquad \widehat z_k=v_k q_k+(1-v_k)p_k.
\tag{2.41}
$$

### 2.5.2 Fungsi kerugian dan pembaruan bobot

Kerugian dihitung setelah pemulihan skala. Definisikan $E(U,V)$ sebagai rata-rata galat relatif per segmen prediksi $U$ terhadap target $V$ setelah perataan dimensi selain segmen. $m$ adalah jumlah contoh dalam satu kelompok pemrosesan, $\mathcal Q$ himpunan SNR yang hadir, $I_s$ himpunan contoh pada tingkat $s$, dan $e_i=\widehat x_i-x_i$. Tanda lingkaran menunjukkan pengurangan rata-rata per segmen. $A$ di sini adalah magnitudo Fourier, $S_b$ magnitudo STFT berjendela Hann sepanjang $b$ dengan pergeseran seperempat jendela dan pemusatan melalui refleksi. $\nabla$ menyatakan beda pertama berturutan.

$$
\begin{aligned}
E(U,V)&=\frac1m\sum_i\frac{\|U_i-V_i\|_2}{\max(\|V_i\|_2,10^{-7})},\\
L_g&=\frac1{|\mathcal Q|}\sum_{s\in\mathcal Q}\sqrt{10^{-10}+\frac{\sum_{i\in I_s}\|e_i\|_2^2}{N|I_s|}},\\
L_t&=E(\widehat x,x),\qquad L_s=E(A(\widehat x),A(x)),\\
L_c&=1-\frac1m\sum_i\frac{\langle\widehat x_i^\circ,x_i^\circ\rangle}
{\max(\|\widehat x_i^\circ\|_2,10^{-8})\max(\|x_i^\circ\|_2,10^{-8})},\\
L_f&=\tfrac14\sum_{b\in\{32,64,128,256\}}E(S_b(\widehat x),S_b(x)),\\
L_d&=E(\nabla\widehat x,\nabla x),\qquad (\nabla x)_k=x_{k+1}-x_k,\\
\mathcal L&=\boldsymbol\lambda^\top(L_g,L_t,L_s,L_c,L_f,L_d).
\end{aligned}
\tag{2.42}
$$

Vektor $\boldsymbol\lambda$ memuat bobot enam suku. Suku spektral global tidak mempertahankan informasi kapan frekuensi muncul. Suku STFT menambahkan lokasi waktu, sedangkan suku beda pertama menekankan perubahan lokal. Bobot bukan persentase kontribusi gradien.

Pada langkah $j$ dimulai dari satu, AdamW memakai gradien $g_j$ setelah akumulasi dan pembatasan norma. Momen pertama $m_j$ dan kedua $v_j$ dimulai dari nol. Untuk parameter $\theta$, laju belajar $\eta$, peluruhan $\lambda_w$, serta koefisien bawaan $\beta_1=0{,}9$ dan $\beta_2=0{,}999$, pembaruan per elemen ialah

$$
\begin{aligned}
m_j&=\beta_1m_{j-1}+(1-\beta_1)g_j,\quad
v_j=\beta_2v_{j-1}+(1-\beta_2)g_j^2,\\
\theta_j&=(1-\eta\lambda_w)\theta_{j-1}-
\eta\frac{m_j/(1-\beta_1^j)}{\sqrt{v_j/(1-\beta_2^j)}+10^{-8}}.
\end{aligned}
\tag{2.43}
$$

Untuk epoch $e$, pemanasan $w$, batas epoch $E$ dan laju puncak $\eta_0$, jadwal kosinus mengikuti pemanasan linear. Salinan rata-rata bergerak eksponensial (EMA) $\bar\theta$ dimulai dari bobot awal. Faktor $\alpha_j$ menyatakan bagian bobot terbaru.

$$
\begin{aligned}
\eta_e&=\eta_0\begin{cases}
e/w,&e\le w,\\
0{,}05+0{,}95[1+\cos(\pi(e-w)/(E-w))]/2,&e>w,
\end{cases}\\
\alpha_j&=\max(0{,}001,10/(j+10)),\qquad
\bar\theta_j=(1-\alpha_j)\bar\theta_{j-1}+\alpha_j\theta_j.
\end{aligned}
\tag{2.44}
$$

Skor validasi $J$ menggunakan rata-rata antartingkat SNR, ditandai garis atas. Skor terendah di antara kandidat bobot langsung dan EMA dipertahankan. Penghentian dini membatasi jumlah epoch berturut-turut tanpa penurunan skor. Skor ini bukan kerugian latih.

$$
J=0{,}35\,\overline{\mathrm{RMSE}}+0{,}25\,\overline{\mathrm{RRMSE}_t}
+0{,}25\,\overline{\mathrm{RRMSE}_s}+0{,}15(1-\overline{\mathrm{CC}}).
\tag{2.45}
$$

## 2.6 Landasan teori dan perumusan metrik evaluasi

### 2.6.1 Kinerja denoising

Untuk $m$ segmen pada satu SNR, $x_i$ menyatakan referensi, $\widehat x_i$ prediksi, $y_i$ masukan dan $e_i$ galat prediksi. Norma yang digunakan adalah norma Euclidean dan $\varepsilon=10^{-8}$. RMSE mengukur kesalahan dalam satuan skala referensi; nol adalah nilai ideal.

$$
\mathrm{RMSE}=\sqrt{\frac1{mN}\sum_{i=1}^m\sum_{k=0}^{N-1}e_{ik}^2}.
\tag{2.46}
$$

Galat relatif temporal merata-ratakan rasio per segmen, bukan rasio dua jumlah global. Nilai tanpa satuan yang lebih kecil lebih baik.

$$
\mathrm{RRMSE}_t=\frac1m\sum_i\frac{\|e_i\|_2}{\|x_i\|_2+\varepsilon}.
\tag{2.47}
$$

Untuk indeks frekuensi $j$ dari nol hingga $\lfloor N/2\rfloor$, magnitudo Fourier satu sisi $A$ mengabaikan fase. Galat relatif spektral tidak menggunakan kerapatan daya. Nilai idealnya nol, tanpa satuan.

$$
A_j(u)=\left|\sum_{k=0}^{N-1}u_k\exp(-2\pi\mathrm i jk/N)\right|,\qquad
\mathrm{RRMSE}_s=\frac1m\sum_i\frac{\|A(\widehat x_i)-A(x_i)\|_2}{\|A(x_i)\|_2+\varepsilon}.
\tag{2.48}
$$

Dengan $\mathrm i$ sebagai satuan imajiner dan $u^\circ$ deret terpusat, korelasi CC mengukur kemiripan bentuk. Nilai mendekati satu paling baik, tetapi tidak menjamin amplitudo tepat.

$$
u^\circ=u-\operatorname{mean}(u),\qquad
\mathrm{CC}=\frac1m\sum_i\frac{\langle x_i^\circ,\widehat x_i^\circ\rangle}
{\|x_i^\circ\|_2\|\widehat x_i^\circ\|_2+\varepsilon}.
\tag{2.49}
$$

SNR untuk deret $v$ dihitung terhadap referensi. Selisih positif menunjukkan peningkatan; semakin tinggi semakin baik. Satuannya desibel.

$$
S(v)=\frac1m\sum_i20\log_{10}\frac{\|x_i\|_2+\varepsilon}{\|v_i-x_i\|_2+\varepsilon},
\qquad\Delta\mathrm{SNR}=S(\widehat x)-S(y).
\tag{2.50}
$$

### 2.6.2 Integritas rekonstruksi tanpa model

Untuk daftar $N$ alamat aktif, $U$ adalah banyak alamat berbeda dan $C$ jumlah penempatan berlebih, bukan banyak pasangan yang saling bertabrakan. Keduanya dihitung sebelum dan setelah koreksi. Target akhirnya $U=N$ dan $C=0$.

$$
U=|\{f(k):0\le k<N\}|,\qquad C=N-U.
\tag{2.51}
$$

Misalkan $b_k$ posisi integer sebelum pembatasan, $\Omega$ himpunan sel sah, dan $\Pi$ pembatas komponen ke batas kisi. Jumlah posisi di luar batas dan posisi yang berubah karena pembatasan diharapkan nol. Pemindahan ke sel kosong karena tabrakan dicatat terpisah.

$$
O=\sum_k\mathbf1[b_k\notin\Omega],\qquad C_{\rm clip}=\sum_k\mathbf1[\Pi(b_k)\ne b_k].
\tag{2.52}
$$

Cakupan sumber menyatakan proporsi indeks yang masih mempunyai alamat berbeda, sedangkan keterisian menyatakan bagian kisi yang dipakai. Cakupan ideal satu. Keterisian bukan ukuran mutu tunggal.

$$
\mathrm{Coverage}=U/N,\qquad \mathrm{Fill}=U/(HW).
\tag{2.53}
$$

Untuk masukan $u$ dan pembacaan ulang $u'$ dalam skala sama, galat berikut memiliki satuan amplitudo masukan. Nilai ideal ketiganya nol. Perbandingan byte tetap diperlukan karena dua pola bit dapat mewakili nilai numerik yang dianggap sama.

$$
d_k=|u'_k-u_k|,\quad \mathrm{MaxAE}=\max_k d_k,\quad
\mathrm{MAE}=N^{-1}\sum_k d_k,\quad
\mathrm{RMSE}_{\rm balik}=\sqrt{N^{-1}\sum_k d_k^2}.
\tag{2.54}
$$

Rata-rata lompatan $J_{\rm spasial}$ menyatakan jarak piksel antara sampel berurutan. Untuk lintasan unik, satu piksel adalah jarak minimum. Nilai kecil menunjukkan kontinuitas lokal, bukan jaminan galat denoising minimum.

$$
J_{\rm spasial}=\frac1{N-1}\sum_{k=0}^{N-2}
\sqrt{(r_{k+1}-r_k)^2+(c_{k+1}-c_k)^2}.
\tag{2.55}
$$

## 2.7 Kerangka pemikiran

Kebutuhan akan representasi yang dapat dibalik menimbulkan dua pertanyaan berurutan. Pertama, apakah informasi bertahan sampai masukan jaringan? Kedua, bagaimana jaringan memanfaatkan tetangga yang terbentuk? Gambar 2.4 memisahkan jalur bukti tersebut.

```mermaid
flowchart TD
 A["Keterbatasan bukti tentang integritas dan ketetanggaan"] --> B["Kandidat representasi"]
 B --> C["Uji alamat, byte dan invers tanpa model"]
 C --> D["Klasifikasi integritas"]
 B --> E["Karakterisasi lompatan dan kepadatan"]
 D --> F["Perbandingan enam konfigurasi dengan model yang sama"]
 E --> F
 F --> G["Evaluasi galat, korelasi dan perbaikan SNR"]
```

![Kerangka pemikiran](figures/bab2/04_kerangka.png)

**Gambar 2.4. Kerangka pemikiran penelitian.** Keberhasilan invers menghilangkan satu sumber kehilangan informasi. Kecocokan pola dengan filter jaringan merupakan pertanyaan empiris tersendiri.

### Sumber pustaka dan batas penelusuran

Identitas berikut mengikuti [bibliografi proyek](../experiments/draft/latex_eeg_mapping_paper/references.bib) dan [daftar pustaka draf](DRAFT_PAPER_SCOPUS_ID.md). Daftar ini bukan pengesahan seluruh metadata dalam draf.

- Zhang, H., Zhao, M., Wei, C., Mantini, D., Li, Z., dan Liu, Q. (2021). *EEGdenoiseNet: A benchmark dataset for deep learning solutions of EEG denoising*. Journal of Neural Engineering, 18(5), 056057. DOI: 10.1088/1741-2552/ac2bf8.
- Zhang, K., Zuo, W., Chen, Y., Meng, D., dan Zhang, L. (2017). *Beyond a Gaussian Denoiser: Residual Learning of Deep CNN for Image Denoising*. IEEE Transactions on Image Processing, 26(7), 3142–3155. DOI: 10.1109/TIP.2017.2662206.
- Wu, Y., dan He, K. (2018). *Group Normalization*. ECCV, 3–19.
- Croft, R. J., dan Barry, R. J. (2000). *Removal of ocular artifact from the EEG: A review*. Neurophysiologie Clinique, 30(1), 5–19.
- Jiang, X., Bian, G.-B., dan Tian, Z. (2019). *Removal of artifacts from EEG signals: A review*. Sensors, 19(5), 987.
- Ronneberger, O., Fischer, P., dan Brox, T. (2015). *U-Net: Convolutional networks for biomedical image segmentation*. MICCAI, 234–241.
- Vaswani, A., dkk. (2017). *Attention is all you need*. NeurIPS, 30, 5998–6008.
- Hilbert, D. (1891). *Über die stetige Abbildung einer Linie auf ein Flächenstück*. Mathematische Annalen, 38, 459–460. Sagan, H. (1994). *Space-Filling Curves*. Springer.
- IEEE (2019). *IEEE Standard for Floating-Point Arithmetic*, IEEE 754-2019. Acuan representasi numerik, bukan bukti invers seluruh sistem.
- Wang, Z., dan Oates, T. (2015). *Imaging time-series to improve classification and imputation*. IJCAI, 3939–3945.
- Hatami, N., Gavet, Y., dan Debayle, J. (2018). *Classification of time-series images using deep convolutional neural networks*. SPIE, 10696.
- Bashivan, P., Rish, I., Yeasin, M., dan Codella, N. (2016). *Learning representations from EEG with deep recurrent-convolutional neural networks*. ICLR.
- Yang, B., Duan, K., Fan, C., Hu, C., dan Wang, J. (2018). *Automatic ocular artifacts removal in EEG using deep learning*. Biomedical Signal Processing and Control, 43, 148–158.
- He, K., Zhang, X., Ren, S., dan Sun, J. (2016). *Deep residual learning for image recognition*. CVPR, 770–778.
- Pei dkk. (2024). DTP-Net. IEEE Journal of Biomedical and Health Informatics, 28(5). Judul dan halaman **[PERLU VERIFIKASI]**. Rincian kandidat mengikuti [catatan transformasi](METODE_TRANSFORMASI_SINYAL_KE_CITRA.md); entri yang berbeda antararsip dicatat dalam inventaris penelitian.
- **[PERLU VERIFIKASI]** Chuang dkk., IC-U-Net (2022); Wang dkk., DuoCL (2023); Yin dkk., GCTNet (2023). Untuk dua nama terakhir, atribusi berasal dari label pembanding, bukan naskah penerbit. Judul lengkap, penulis, media terbit, DOI dan protokol artikel perlu dicocokkan dengan sumber primer.

### Daftar Persamaan BAB II

Tabel 2.2 menghubungkan penomoran dengan letak definisi. Satu nomor dapat memuat beberapa operasi dalam satu tahap.

**Tabel 2.2. Indeks persamaan**

| Nomor | Nama Persamaan | Sumbu / Komponen | Subbab |
|---|---|---|---|
| 2.1 | Standardisasi per segmen | Preprocessing | 2.3.1 |
| 2.2 | Daya dan RMS | Preprocessing | 2.3.1 |
| 2.3 | SNR campuran | Preprocessing | 2.3.1 |
| 2.4 | Koefisien artefak | Preprocessing | 2.3.1 |
| 2.5 | Pencampuran linear | Preprocessing | 2.3.1 |
| 2.6 | Penskalaan dan pemulihan (`noisy_std`) | Normalisasi | 2.3.2 |
| 2.7 | Alamat dan amplitudo | Formulasi 1D→2D | 2.4.1 |
| 2.8 | Kapasitas, batas dan pengisi | Sumbu 4 / Umum | 2.4.1 |
| 2.9 | Injektivitas | Jaminan *Lossless* | 2.4.2 |
| 2.10 | Keterbalikan byte | Jaminan *Lossless* | 2.4.2 |
| 2.11 | Raster | Sumbu 1 (Mapping) | 2.4.3 |
| 2.12 | Morton | Sumbu 1 (Mapping) | 2.4.3 |
| 2.13 | Kuadran Hilbert | Sumbu 1 (Mapping) | 2.4.3 |
| 2.14 | Orientasi Hilbert | Sumbu 1 (Mapping) | 2.4.3 |
| 2.15 | Pembaruan Hilbert | Sumbu 1 (Mapping) | 2.4.3 |
| 2.16 | Spiral persegi | Sumbu 1 (Mapping) | 2.4.3 |
| 2.17 | Pusat dan sudut emas | Sumbu 1 (Mapping) | 2.4.3 |
| 2.18 | Radius Fermat dan Vogel | Sumbu 1 (Mapping) | 2.4.3 |
| 2.19 | Proyeksi ke kisi | Sumbu 1 (Mapping) | 2.4.3 |
| 2.20 | Pemilihan alamat kosong | Sumbu 1 (Resolusi) | 2.4.3 |
| 2.21 | Polar langsung dan tiga spiral awal | Sumbu 1 (Eksplorasi) | 2.4.3 |
| 2.22 | Titik simetris, Hilbert analitik, Poincaré | Sumbu 1 (Eksplorasi) | 2.4.3 |
| 2.23 | FFT polar, kisi, sektor dan cincin | Sumbu 1 (Eksplorasi) | 2.4.3 |
| 2.24 | Medan polar dan skalogram | Sumbu 1 (Eksplorasi) | 2.4.3 |
| 2.25 | GASF, GADF, MTF dan RP | Sumbu 1 (Eksplorasi) | 2.4.3 |
| 2.26 | Kuantisasi 8 bit | Sumbu 3 (Kuantisasi) | 2.4.4 |
| 2.27 | Pengemasan *byte* IEEE-754 RGBA | Sumbu 2 & 3 (Encoding/PNG) | 2.4.4 |
| 2.28 | Kuantisasi *fixed-point* 24-bit Base-256 | Sumbu 2 & 3 (Encoding/Kuantisasi) | 2.4.4 |
| 2.29 | Tingkat kecocokan *bit-exact* | Sumbu 3 (Integritas PNG) | 2.4.4 |
| 2.30 | STFT | Pembanding Domain TF | 2.4.5 |
| 2.31 | CWT Morlet | Pembanding Domain TF | 2.4.5 |
| 2.32 | Haar stasioner | Pembanding Domain TF | 2.4.5 |
| 2.33 | Invers indeks | Rekonstruksi | 2.4.6 |
| 2.34 | Kanal topologi | Arsitektur (Input) | 2.5.1 |
| 2.35 | Konvolusi | Arsitektur | 2.5.1 |
| 2.36 | GELU dan sigmoid | Arsitektur | 2.5.1 |
| 2.37 | Normalisasi kelompok | Arsitektur | 2.5.1 |
| 2.38 | Residual spasial | Arsitektur | 2.5.1 |
| 2.39 | Atensi kanal | Arsitektur | 2.5.1 |
| 2.40 | Cabang temporal | Arsitektur | 2.5.1 |
| 2.41 | Gerbang fusi | Arsitektur | 2.5.1 |
| 2.42 | Kerugian gabungan | Pelatihan (*Loss*) | 2.5.2 |
| 2.43 | AdamW | Pelatihan (*Optimizer*) | 2.5.2 |
| 2.44 | Laju belajar dan EMA | Pelatihan (*Scheduler*) | 2.5.2 |
| 2.45 | Skor validasi | Pelatihan (*Seleksi*) | 2.5.2 |
| 2.46 | RMSE | Metrik Denoising | 2.6.1 |
| 2.47 | RRMSE temporal | Metrik Denoising | 2.6.1 |
| 2.48 | RRMSE spektral | Metrik Denoising | 2.6.1 |
| 2.49 | CC | Metrik Denoising | 2.6.1 |
| 2.50 | SNR dan peningkatannya | Metrik Denoising | 2.6.1 |
| 2.51 | Keunikan dan tabrakan | Indikator *Lossless* | 2.6.2 |
| 2.52 | Batas dan pemotongan | Indikator *Lossless* | 2.6.2 |
| 2.53 | Cakupan dan kepadatan | Sumbu 4 / *Lossless* | 2.6.2 |
| 2.54 | MaxAE, MAE dan RMSE invers | Indikator *Lossless* | 2.6.2 |
| 2.55 | Lompatan spasial | Indikator Geometri | 2.6.2 |
