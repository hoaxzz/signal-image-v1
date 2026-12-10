# Kaggle SOTA Outputs Pulled

Semua 10 kernel SOTA terdaftar pada akun Kaggle `akipss` (run 22 Nov 2026) dan output dikumpulkan ke subfolder masing-masing.

## Daftar hasil

| Kernel | File utama | CSV | Log |
|---|---:|---|---|
| benchmark-sota-1-simple-cnn-emg | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-1-simple-cnn-emg.log |
| benchmark-sota-1-simple-cnn-eog | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-1-simple-cnn-eog.log |
| benchmark-sota-2-complex-rescnn-emg | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-2-complex-rescnn-emg.log |
| benchmark-sota-2-complex-rescnn-eog | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-2-complex-rescnn-eog.log |
| benchmark-sota-3-deepseparator-asli-emg | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-3-deepseparator-asli-emg.log |
| benchmark-sota-3-deepseparator-asli-eog | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-3-deepseparator-asli-eog.log |
| benchmark-sota-4-eegdnet-emg | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-4-eegdnet-emg.log |
| benchmark-sota-4-eegdnet-eog | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-4-eegdnet-eog.log |
| benchmark-sota-5-duocl-emg | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-5-duocl-emg.log |
| benchmark-sota-5-duocl-eog | 2 | eeg_plot_points_snr_-5.csv | benchmark-sota-5-duocl-eog.log |

## Lokasi output

`sota_outputs/<kernel-slug>/`

File `eeg_plot_points_snr_-5.csv` merupakan titik sinyal contoh (SNR -5), bukan otomatis tabel metrik agregat seluruh SNR. Untuk tabel metrik kuantitatif, gunakan log/Kaggle output artifact yang tersedia; tidak menyimpulkan aggregate metrics dari sample plotting CSV saja.

Kaggle CLI output sempat memunculkan `charmap` saat mencetak tanda ✅; CSV sample tetap berhasil diunduh. Beberapa output juga memuat source tree `pytorch_wavelets` yang tidak terkait hasil model.
