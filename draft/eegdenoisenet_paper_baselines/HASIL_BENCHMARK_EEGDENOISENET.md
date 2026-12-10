# Hasil Benchmark Baseline EEGdenoiseNet

## Tujuan

Notebook `kaggle_pull/eegdenoisenet-paper-baselines.ipynb` menjalankan ulang empat arsitektur baseline 1D dari paper Zhang et al., *EEGdenoiseNet: A benchmark dataset for deep learning solutions of EEG denoising* (Journal of Neural Engineering, 2021):

- FCNN
- SimpleCNN
- ComplexCNN
- LSTM satu unit

Ini adalah reimplementasi PyTorch yang dijalankan pada data EEGdenoiseNet, bukan bobot model maupun angka hasil historis dari paper aslinya.

## Protokol run

| Konfigurasi | Nilai |
|---|---|
| Kaggle kernel | [`akipss/eegdenoisenet-paper-baselines`](https://www.kaggle.com/code/akipss/eegdenoisenet-paper-baselines) |
| Perangkat | GPU Tesla T4 |
| Dataset input | `akipss/eegdenoisenet` |
| Replikasi | 1 run/seed (`seed=42`) |
| Level SNR | -7 hingga +2 dB |
| EOG | 512 sampel, 256 Hz |
| EMG | 1024 sampel, 512 Hz |
| Sampel test per level SNR | EOG: 340; EMG: 560 |
| Optimizer | Adam, `lr=5e-5`, `betas=(0.5, 0.9)`, `eps=1e-8` |
| Loss | MSE |

Penjadwalan epoch mengikuti konfigurasi notebook. Checkpoint dipilih berdasarkan validation MSE pada 20% epoch terakhir.

### Epoch yang digunakan

| Artefak | FCNN | SimpleCNN | ComplexCNN | LSTM |
|---|---:|---:|---:|---:|
| EOG | 60 | 40 | 40 | 100 |
| EMG | 60 | 10 | 10 | 60 |

### Sampel split dari log

| Artefak | Panjang sinyal | Train | Validation | Test |
|---|---:|---:|---:|---:|
| EOG | 512 | 2.720 | 340 | 340 |
| EMG | 1.024 | 4.478 | 560 | 560 |

Data train diperluas menjadi 10 kombinasi per epoch bersih (`COMBIN_NUM=10`), sehingga jumlah sampel training pada log menjadi 27.200 untuk EOG dan 44.780 untuk EMG.

## Ringkasan hasil

Nilai berikut diambil dari `kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv`. RRMSE spektral menggunakan definisi PSD paper-style dalam rentang 0–120 Hz.

| Artefak | Model | Parameter (input length) | Best epoch | RMSE ↓ | RRMSE_t ↓ | RRMSE_s (PSD) ↓ | CC ↑ | SNR out (dB) | ΔSNR (dB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EOG | ComplexCNN | 8,455,424 (512) | 37 | 0.4045 | 0.3666 | 0.3637 | 0.9112 | 9.7303 | +14.7303 |
| EOG | SimpleCNN | 16,815,552 (512) | 38 | 0.4097 | 0.3758 | 0.3864 | 0.9100 | 9.4898 | +14.4898 |
| EOG | FCNN | 1,050,624 (512) | 57 | 0.5379 | 0.5049 | 0.4973 | 0.8481 | 6.6088 | +11.6088 |
| EOG | LSTM | 787,984 (512) | 100 | 0.5380 | 0.5128 | 0.5116 | 0.8493 | 6.3363 | +11.3363 |
| EMG | FCNN | 4,198,400 (1,024) | 52 | 0.5328 | 0.5020 | 0.5012 | 0.8390 | 7.0251 | +12.0251 |
| EMG | LSTM | 3,148,816 (1,024) | 53 | 0.5307 | 0.5048 | 0.4793 | 0.8396 | 6.8402 | +11.8402 |
| EMG | SimpleCNN | 67,147,712 (1,024) | 10 | 0.7234 | 0.7084 | 0.8261 | 0.7691 | 4.1496 | +9.1496 |
| EMG | ComplexCNN | 33,621,760 (1,024) | 9 | 0.8845 | 0.8710 | 1.2571 | 0.7324 | 2.6593 | +7.6593 |

Parameter counts are computed from the notebook architectures at each artifact's actual input length. The shape-check log prints 512-sample counts for every model; therefore those printed counts apply to EOG only. EMG uses 1,024 samples, and the fully connected output heads make its model counts length-dependent.

### Model dengan CC tertinggi pada run ini

- **EOG:** ComplexCNN — `CC=0.9112`, `ΔSNR=+14.73 dB`.
- **EMG:** LSTM — `CC=0.8396`, `ΔSNR=+11.84 dB`; FCNN memberi ΔSNR lebih tinggi, `+12.03 dB`, dengan `CC=0.8390`.

Hasil ini berasal dari satu run, sehingga belum memberikan estimasi variasi antar-seed atau interval kepercayaan.

## Catatan interpretasi dan perbandingan

1. Notebook menjaga EMG pada panjang 1.024 sampel dan 512 Hz, sedangkan sejumlah eksperimen 2D lokal menggunakan EMG 512 sampel. Karena panjang sinyal dan protokol tidak sama, tabel ini **bukan perbandingan head-to-head langsung**.
2. `RRMSE_s_PSD` di benchmark ini adalah galat PSD pada 0–120 Hz. Sebagian tabel proyek lokal menghitung RRMSE spektral dengan FFT magnitude; metrik tersebut tidak identik.
3. SNR pada notebook mengikuti konvensi preprocessing kode sumber EEGdenoiseNet; label SNR perlu dipahami sebagai SNR nominal sesuai implementasi itu.
4. Nilai pada tabel adalah hasil komputasi run ini, bukan angka asli yang dipublikasikan oleh paper.
5. Ini hanya satu seed/run; replikasi lebih banyak diperlukan untuk klaim statistik yang kuat.

## Catatan kesesuaian notebook, log, dan CSV

Notebook lokal merupakan source snapshot yang di-pull dari Kaggle dan tidak memuat output eksekusi pada code cells. `execution_count` dan `outputs` pada snapshot tersebut tetap kosong. Eksekusi Kaggle dapat diaudit melalui log dan CSV berikut; nomor eksekusi notebook tidak direkonstruksi atau diklaim sebagai eksekusi ulang lokal.

File acuan:

- Notebook sumber lokal: `kaggle_pull/eegdenoisenet-paper-baselines.ipynb`
- Log Kaggle: `kaggle_pull/eegdenoisenet-paper-baselines.log`
- Ringkasan metrik: `kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv`
- Hasil per-SNR: `kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv`
- Checkpoint dan training history: file `.pt` dan `*_history.csv` pada direktori hasil yang sama

Artefak yang ditarik ulang dari Kaggle juga tersedia di `kaggle_pull/_output_refresh/`.
# Hasil Benchmark Baseline EEGdenoiseNet

## Ringkasan eksperimen

Notebook `kaggle_pull/eegdenoisenet-paper-baselines.ipynb` menjalankan reimplementasi PyTorch empat baseline supervised dari Zhang et al., *EEGdenoiseNet: A benchmark dataset for deep learning solutions of EEG denoising*, Journal of Neural Engineering 18 (2021), DOI: [10.1088/1741-2552/ac2bf8](https://doi.org/10.1088/1741-2552/ac2bf8).

Ini adalah reimplementasi baru dengan bobot dan skor yang dihitung dari run Kaggle; bukan bobot terlatih asli maupun angka historis yang diplot di paper.

| Konfigurasi | Nilai |
|---|---|
| Kaggle kernel | `akipss/eegdenoisenet-paper-baselines` |
| Accelerator pada log | NVIDIA Tesla T4 |
| Dataset input | `akipss/eegdenoisenet` |
| Seed / jumlah run | 42 / 1 |
| Artefak | EOG dan EMG |
| Level SNR evaluasi | -7 hingga +2 dB |
| Epoch | Jadwal per model mengikuti konfigurasi notebook |

## Dataset dan pemisahan

Pemisahan sumber dilakukan 80/10/10 setelah pengacakan epoch:

| Artefak | Panjang segmen | Frekuensi sampling | Train / validasi / test (epoch sumber) |
|---|---:|---:|---:|
| EOG | 512 | 256 Hz | 2.720 / 340 / 340 |
| EMG | 1.024 | 512 Hz | 4.478 / 560 / 560 |

Untuk EMG, notebook menggunakan pasangan EEG/EMG 512 Hz dan mempertahankan panjang segmen 1.024 sampel sesuai protokol paper. Data EMG tidak dipotong menjadi 512 sampel.

## Hasil rata-rata lintas SNR

Skor berikut disalin dari `kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv`. RRMSE spektral menggunakan galat PSD pada pita 0–120 Hz seperti implementasi benchmark ini.

| Artefak | Model | Parameter | Best epoch | RMSE ↓ | RRMSE_t ↓ | RRMSE_s (PSD) ↓ | CC ↑ | SNR keluar (dB) | ΔSNR (dB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EOG | ComplexCNN | 8,455,424 | 37 | 0.404496 | 0.366572 | 0.363715 | 0.911237 | 9.730276 | +14.730276 |
| EOG | SimpleCNN | 16,815,552 | 38 | 0.409677 | 0.375768 | 0.386366 | 0.909957 | 9.489846 | +14.489846 |
| EOG | LSTM | 787,984 | 100 | 0.537987 | 0.512771 | 0.511607 | 0.849252 | 6.336341 | +11.336341 |
| EOG | FCNN | 1,050,624 | 57 | 0.537901 | 0.504884 | 0.497333 | 0.848053 | 6.608768 | +11.608768 |
| EMG | LSTM | 3,148,816 | 53 | 0.530727 | 0.504756 | 0.479317 | 0.839552 | 6.840223 | +11.840223 |
| EMG | FCNN | 4,198,400 | 52 | 0.532836 | 0.501980 | 0.501245 | 0.838966 | 7.025075 | +12.025075 |
| EMG | SimpleCNN | 67,147,712 | 10 | 0.723436 | 0.708414 | 0.826097 | 0.769097 | 4.149551 | +9.149552 |
| EMG | ComplexCNN | 33,621,760 | 9 | 0.884478 | 0.871049 | 1.257085 | 0.732353 | 2.659256 | +7.659256 |

Parameter count dihitung untuk panjang input aktual tiap artefak: **EOG = 512 sampel**, **EMG = 1.024 sampel**. Karena FCNN/CNN/LSTM memiliki lapisan fully connected yang bergantung pada panjang sinyal, jumlah parameter EMG tidak sama dengan jumlah parameter shape-check 512 sampel yang tercetak di log.

**Skor tertinggi pada run ini:** ComplexCNN untuk EOG (CC 0.911237); LSTM untuk EMG (CC 0.839552). FCNN memiliki ΔSNR EMG sedikit lebih tinggi (+12.025075 dB vs +11.840223 dB), sementara LSTM memiliki CC sedikit lebih tinggi. Jumlah run hanya satu, sehingga skor ini tidak menyatakan variasi antar-seed.

## Protokol model dan pelatihan

| Model | Epoch EOG | Epoch EMG | Bentuk model |
|---|---:|---:|---|
| FCNN | 60 | 60 | Fully connected |
| SimpleCNN | 40 | 10 | CNN 1D sederhana |
| ComplexCNN | 40 | 10 | CNN residual multiskala, cabang kernel 3, 5, dan 7 |
| LSTM | 100 | 60 | LSTM satu unit diikuti head fully connected |

Pelatihan memakai loss MSE, Adam (`lr=5e-5`, `betas=(0.5, 0.9)`, `eps=1e-8`), serta memilih checkpoint berdasarkan validation MSE pada 20% epoch terakhir. Batch size 40; data training dibentuk dengan 10 kombinasi pengacakan sumber dan SNR acak.

Jumlah parameter yang dicetak oleh shape-check notebook menggunakan input berpanjang 512. Khusus EMG, model dibangun dengan panjang 1.024; jumlah parameter pada head yang bergantung pada panjang karena itu berbeda dari pemeriksaan panjang 512.

## Catatan interpretasi dan keterbatasan

- Ini adalah satu run dengan seed 42. Tidak ada simpangan baku atau confidence interval antar-run.
- Metrik di sini dihitung pada dataset dan preprocessing EEGdenoiseNet serta protokol 1D paper-style. Jangan mengurutkan langsung terhadap eksperimen lokal 2D yang menggunakan data sintetis, panjang EMG, atau definisi RRMSE spektral berbeda.
- Nilai `ΔSNR` adalah peningkatan terhadap noisy baseline sesuai campuran sinyal pada eksperimen ini; skala SNR pembangkitan mempertahankan konvensi kode sumber notebook.
- Notebook Kaggle menjalankan 8 kombinasi artefak/model, lalu menyimpan hasil per-SNR, ringkasan, checkpoint, dan training history.

## Berkas sumber dan artefak

- Notebook lokal: `kaggle_pull/eegdenoisenet-paper-baselines.ipynb`
- Log Kaggle: `kaggle_pull/eegdenoisenet-paper-baselines.log`
- Tabel ringkasan: `kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv`
- Hasil per-SNR: `kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv`
- Checkpoint dan history tiap model: `kaggle_pull/eegdenoisenet_paper_baselines/`

> File lokal yang ditarik melalui Kaggle CLI merupakan source notebook tanpa output inline. Hasil numerik di dokumen ini dirangkum dari CSV keluaran run Kaggle; dokumen ini tidak mengklaim bahwa output inline atau execution count telah disisipkan ke notebook.

## Jumlah parameter model

Log Kaggle mencetak jumlah parameter shape-check dengan panjang masukan **512 sampel**. Karena lapisan *fully connected* bergantung pada panjang sinyal, jumlah parameter untuk EMG yang panjangnya 1.024 sampel berbeda. Tabel berikut memuat jumlah parameter tepat yang dihitung dari arsitektur notebook untuk masing-masing panjang.

| Model | Parameter (512 sampel; EOG) | Parameter (1.024 sampel; EMG) | Komponen utama |
|---|---:|---:|---|
| FCNN | 1.050.624 | 4.198.400 | 4 lapisan Linear, lebar tiap lapisan = panjang sinyal |
| SimpleCNN | 16.815.552 | 67.147.584 | 4 Conv1d (64 kanal) + head Linear |
| ComplexCNN | 8.455.424 | 33.621.760 | 3 cabang residual (kernel 3/5/7) + head Linear |
| LSTM satu unit | 787.984 | 3.148.816 | LSTM hidden size 1 + 3 lapisan Linear |

Jumlah pada kolom **512 sampel** cocok dengan keluaran shape-check di log Kaggle:

```text
FCNN: 1,050,624 parameters; input/output length 512
SimpleCNN: 16,815,552 parameters; input/output length 512
ComplexCNN: 8,455,424 parameters; input/output length 512
LSTM: 787,984 parameters; input/output length 512
```

Catatan: konfigurasi EOG/EMG memakai panjang aslinya, yaitu 512/1.024 sampel. Karena itu, kolom EMG menggunakan jumlah parameter berdasarkan model yang dibangun dengan `length=1024`; angka-angka tersebut dihitung dari definisi lapisan notebook dan bukan keluaran parameter-count baris shape-check yang hanya menguji panjang 512.
