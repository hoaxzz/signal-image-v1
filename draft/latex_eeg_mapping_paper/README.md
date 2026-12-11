# Draft artikel EEG — paket Overleaf

## Penggunaan
1. Buka Overleaf → New Project → Upload Project.
2. Unggah `eeg_mapping_paper_overleaf.zip`.
3. Pilih `main.tex` sebagai main document dan pdfLaTeX sebagai compiler.
4. Klik Recompile. Bibliografi memakai BibTeX/natbib.

Kompilasi lokal: `pdflatex main`, `bibtex main`, lalu `pdflatex main` dua kali.

## Status naskah
Draft berbahasa Inggris dengan struktur artikel jurnal, bukan template resmi
Scopus. Scopus adalah indeks; template final mengikuti jurnal tujuan.
Naskah ini adalah analisis eksploratif hasil tersimpan, bukan eksperimen baru.
Jangan mengirim sebelum melengkapi nama penulis, afiliasi, pendanaan, konflik
kepentingan, etik, lisensi, dan repositori publik yang benar.

## Isi
- `main.tex`: abstrak, pendahuluan, related work, metode, hasil, diskusi,
  keterbatasan, kesimpulan, deklarasi, dan lampiran per-SNR.
- `references.bib`: referensi dasar; metadata DuoCL/GCTNet belum diverifikasi
  sehingga tidak dibuatkan sitasi fiktif.
- `tables/`: tabel yang dihasilkan dari CSV, bukan angka yang diketik manual.
- `data/`: 20 CSV agregat; tidak termasuk data EEG mentah atau checkpoint.
- `source_manifest.json`: lokasi sumber dan SHA-256 CSV.
- `build_package.py`: generator tabel, pemeriksaan konsistensi, dan ZIP.
- `figures/`: empat gambar dalam PDF vektor dan PNG 300 dpi, sudah dipanggil
  dari `main.tex`: pipeline, arsitektur, perbandingan CC, dan kurva per-SNR.
- `make_figures.py`: regenerasi gambar menggunakan Matplotlib.
  Jalankan `python make_figures.py` sebelum `python build_package.py`
  setelah mengubah data. Overleaf tidak perlu menjalankan Python.
  Grafik memakai hasil satu run tanpa error bar; diagram adalah skema metode,
  bukan visualisasi gelombang EEG atau prediksi yang tidak tersedia.

## Hal penting sebelum submission
- Raster terbaik dalam koleksi enam mapping ini; jangan mengklaim Hilbert
  terbaik atau metode ini mengungguli semua baseline.
- Perbandingan EEGdenoiseNet-style dipisah: panjang EMG, konvensi SNR,
  preprocessing, checkpoint selection, dan metrik PSD berbeda.
- DuoCL/GCTNet adalah implementasi lokal/adaptasi; kesetaraan dengan publikasi
  asli belum dibuktikan.
- Label Fermat tidak sesuai dengan hubungan radius/sudut dalam kode.
- Codec spiral perlu audit collision dan metadata; PNG lossless tidak
  otomatis menjamin pemetaan sinyal lossless.
- Source-index split tidak membuktikan subject independence atau tidak
  adanya pengulangan sumber dari preprocessing sebelumnya.
- Hanya satu seed. Tambahkan eksperimen berulang dan uncertainty yang valid.
- Notebook berlabel executed dapat berisi output hasil injeksi log.
  Hash CSV hanya memverifikasi artefak tabel, bukan provenance seluruh run.
- Tidak ada klaim kecepatan real-time atau inferensi klinis.

## Regenerasi
Jalankan `python build_package.py` menggunakan Python 3. Script menggunakan
standard library. Dalam repository asal, CSV disalin ulang dari sumber;
di paket standalone, CSV yang disertakan digunakan. Tidak melatih model.
Script memeriksa kecocokan 12 ringkasan mapping dengan 120 baris per-SNR,
keberadaan input LaTeX dan citation key, serta integritas ZIP.
Pemeriksaan tersebut tidak menggantikan kompilasi TeX atau audit eksperimen.
