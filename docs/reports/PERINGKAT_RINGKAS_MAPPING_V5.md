# Peringkat hasil Kaggle v5 — terbaik hingga terendah

Delapan konfigurasi: enam pemetaan tunggal dan dua ensemble (gabungan prediksi). Peringkat mengutamakan **jumlah target internal yang lolos**. Jika sama, dahulukan RRMSEₜ terkecil, lalu RRMSEₛ terkecil, lalu CC terbesar. Angka adalah rata-rata lintas SNR, dibulatkan ke empat desimal.

## EOG

Target: RRMSEₜ < 0.4002, RRMSEₛ < 0.2707, CC > 0.9110.

| Peringkat | Konfigurasi | Target lolos | RRMSEₜ ↓ | RRMSEₛ ↓ | CC ↑ |
|---:|---|---:|---:|---:|---:|
| 1 | Ensemble Top-3 (Raster + Morton + Hilbert) | 3/3 | 0.3644 | 0.2443 | 0.9252 |
| 2 | Ensemble All-6 (berbobot) | 3/3 | 0.3646 | 0.2467 | 0.9249 |
| 3 | Raster | 3/3 | 0.3886 | 0.2600 | 0.9165 |
| 4 | Morton / Z-Order | 3/3 | 0.3905 | 0.2612 | 0.9159 |
| 5 | Hilbert | 0/3 | 0.4108 | 0.2718 | 0.9074 |
| 6 | Vogel / Golden Spiral | 0/3 | 0.4223 | 0.2897 | 0.9019 |
| 7 | Fermat Spiral | 0/3 | 0.4249 | 0.2908 | 0.9006 |
| 8 | Square Spiral | 0/3 | 0.4536 | 0.3011 | 0.8883 |

## EMG

Target: RRMSEₜ < 0.5841, RRMSEₛ < 0.3856, CC > 0.8038.

| Peringkat | Konfigurasi | Target lolos | RRMSEₜ ↓ | RRMSEₛ ↓ | CC ↑ |
|---:|---|---:|---:|---:|---:|
| 1 | Raster | 3/3 | 0.5750 | 0.3839 | 0.8181 |
| 2 | Ensemble Top-3 (Raster + Morton + Hilbert) | 2/3 | 0.5693 | 0.3916 | 0.8211 |
| 3 | Ensemble All-6 (berbobot) | 2/3 | 0.5747 | 0.4012 | 0.8180 |
| 4 | Morton / Z-Order | 1/3 | 0.5938 | 0.4035 | 0.8054 |
| 5 | Hilbert | 0/3 | 0.6052 | 0.4068 | 0.7982 |
| 6 | Square Spiral | 0/3 | 0.6162 | 0.4090 | 0.7941 |
| 7 | Fermat Spiral | 0/3 | 0.7358 | 0.5532 | 0.6890 |
| 8 | Vogel / Golden Spiral | 0/3 | 0.7367 | 0.5539 | 0.6887 |

**Jika hanya memilih satu pemetaan:** Raster adalah yang terbaik untuk EOG maupun EMG. Pada EMG, Ensemble Top-3 lebih baik pada RRMSEₜ dan CC, tetapi tidak mencapai target RRMSEₛ.

Sumber: [CSV ringkasan run v5](../../experiments/draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv).
