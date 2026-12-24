# Denoising EEG: penelitian terkait dan enam pemetaan MiniDnCNN V7

**Fermat Spiral mencatat RMSE validasi terendah untuk EOG (0,38303), sedangkan Vogel Spiral terendah untuk EMG (0,55777).** Selisih keduanya kecil dan belum terbukti signifikan secara statistik.

## Penelitian terkait dan pembanding

Angka berikut berasal dari [hasil pengujian lokal](../draft/latex_eeg_mapping_paper/data/local_comparators.csv), bukan kutipan skor publikasi asli. Deskripsi mengikuti [implementasi pembanding](../paper%20sejenis/benchmark_paper_sejenis_denoiser.ipynb).

| Pembanding | Pendekatan | RMSE uji EOG ↓ | RMSE uji EMG ↓ |
|---|---|---:|---:|
| GCTNet (Yin dkk., 2023) | CNN 1D dan Transformer dengan pelatihan adversarial | **0,39433** | 0,56381 |
| DuoCL (Wang dkk., 2023) | CNN 1D dua skala dan BiLSTM | 0,39467 | **0,55590** |
| 2D-STFT-UNet | U-Net pada spektrogram magnitudo STFT | 0,43058 | 0,55864 |

## Enam pemetaan V7

Setiap segmen EEG berderau dinormalisasi menggunakan standar deviasinya sendiri sebelum 512 sampel dipetakan ke citra 2D. MiniDnCNN V7 menggabungkan pemrosesan spasial dan temporal tanpa menggabungkan prediksi antar-pemetaan. Prediksi dikembalikan ke skala amplitudo asli sebelum evaluasi.

Tabel menunjukkan **RMSE validasi rata-rata ± simpangan baku** untuk seed 42, 123, dan 2026. Setiap seed mencakup 10 tingkat SNR dari −7 hingga +2 dB. Semakin rendah RMSE, semakin baik.

| Pemetaan | Susunan sampel | Grid | EOG ↓ | EMG ↓ |
|---|---|---:|---:|---:|
| Raster | Baris demi baris | 32×32 | 0,38629 ± 0,00133 | 0,55894 ± 0,00047 |
| Morton / Z-Order | Pola Z berulang per kuadran | 32×32 | 0,38634 ± 0,00145 | 0,55921 ± 0,00114 |
| Hilbert | Kurva rekursif melalui piksel bersebelahan | 32×32 | 0,38797 ± 0,00015 | 0,56002 ± 0,00127 |
| Square Spiral | Spiral persegi dari pusat ke luar | 32×32 | 0,38947 ± 0,00125 | 0,55988 ± 0,00150 |
| Fermat Spiral | Sudut emas, titik awal di pusat | 64×64 | **0,38303 ± 0,00055** | 0,55783 ± 0,00138 |
| Vogel / Golden Spiral | Sudut emas, indeks radial bergeser setengah langkah | 64×64 | 0,38333 ± 0,00047 | **0,55777 ± 0,00122** |

[Audit koordinat](audit_grid.csv) menemukan 6 tabrakan awal pada Fermat dan 8 pada Vogel di grid 32×32, tetapi tidak ada pada 64×64. Setelah penanganan tabrakan, kedua ukuran mempertahankan 512 koordinat unik. Karena resolusi berbeda, hasil mencerminkan pengaruh gabungan bentuk pemetaan dan ukuran grid.

**Batas kesimpulan:** Skor V7 berasal dari validasi, sedangkan skor pembanding berasal dari pengujian. Keunggulan V7 terhadap pembanding belum dapat disimpulkan tanpa evaluasi pada data uji dan protokol yang sama.

Data V7: [semua metrik](validasi.csv) · [per seed](per_seed.csv) · [per SNR](per_snr.csv).
