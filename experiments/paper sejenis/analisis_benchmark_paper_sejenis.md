 # Analisis Benchmark Paper Sejenis - EEG Denoising
 
 ## Ringkasan Eksperimen
 Benchmark ini membandingkan 3 arsitektur deep learning untuk denoising sinyal EEG dari dua jenis artefak:
 - **EOG** (Electrooculogram) - artefak gerakan mata
 - **EMG** (Electromyogram) - artefak aktivitas otot
 
 **Model yang diuji:**
 1. **DuoCL** (Wang et al., 2023) - 358,465 parameter
 2. **GCTNet** (Yin et al., 2023) - 255,937 parameter  
 3. **2D-STFT-UNet (Lossy 2D)** - 841,857 parameter
 
 **Setup Training:**
 - Dataset: EEG denoising dengan SNR input -7 dB hingga +2 dB
 - Epoch: 100
 - Batch Size: 256
 - Device: Tesla T4 (CUDA)
 - Loss: Kombinasi MSE + Spectral + Correlation
 
 ---
 
 ## Tabel Perbandingan Metrik Utama (Best Epoch)
 
 | Nama Metode | CC EOG | RRMSE<sub>T</sub> EOG | RRMSE<sub>S</sub> EOG | CC EMG | RRMSE<sub>T</sub> EMG | RRMSE<sub>S</sub> EMG |
 |-------------|--------|------------------------|------------------------|--------|------------------------|------------------------|
 | **DuoCL (Wang et al., 2023)** | **0.9202** | 0.3799 | 0.2603 | **0.8288** | 0.5471 | 0.3645 |
 | **GCTNet (Yin et al., 2023)** | 0.9189 | **0.3794** | **0.2544** | 0.8199 | 0.5558 | 0.3842 |
 | **2D-STFT-UNet (Lossy 2D)** | 0.9056 | 0.4190 | 0.3062 | 0.8243 | 0.5503 | 0.3679 |
 
 > **Catatan:** Nilai **bold** = terbaik untuk metrik tersebut. CC (Correlation Coefficient) semakin tinggi semakin baik. RRMSE semakin rendah semakin baik.
 
 ---
 
 ## Analisis Detail per Artefak
 
 ### 1. Artefak EOG (Gerakan Mata)
 
 | Model | Parameter | Best Epoch | RMSE | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> | CC | SNR Out (dB) | ΔSNR (dB) |
 |-------|-----------|------------|------|-------------------|-------------------|-----|--------------|-----------|
 | **GCTNet** | 255,937 | 4 | **0.3943** | **0.3794** | **0.2544** | 0.9189 | **8.79** | **11.29** |
 | **DuoCL** | 358,465 | 4 | 0.3947 | 0.3799 | 0.2603 | **0.9202** | 8.77 | 11.27 |
 | **2D-STFT-UNet** | 841,857 | 4 | 0.4306 | 0.4190 | 0.3062 | 0.9056 | 7.83 | 10.33 |
 
 **Kesimpulan EOG:**
 - **GCTNet** unggul secara keseluruhan (RMSE, RRMSE_T, RRMSE_S terendah) dengan parameter paling sedikit (255K)
 - **DuoCL** memiliki CC tertinggi (0.9202) namun RRMSE sedikit lebih tinggi
 - **2D-STFT-UNet** kalah di semua metrik meski parameter paling banyak (841K) → overparameterized untuk tugas ini
 
 ---
 
 ### 2. Artefak EMG (Aktivitas Otot)
 
 | Model | Parameter | Best Epoch | RMSE | RRMSE<sub>T</sub> | RRMSE<sub>S</sub> | CC | SNR Out (dB) | ΔSNR (dB) |
 |-------|-----------|------------|------|-------------------|-------------------|-----|--------------|-----------|
 | **DuoCL** | 358,465 | 3 | **0.5559** | **0.5471** | **0.3645** | **0.8288** | **5.50** | **8.00** |
 | **2D-STFT-UNet** | 841,857 | 2 | 0.5586 | 0.5503 | 0.3679 | 0.8243 | 5.43 | 7.93 |
 | **GCTNet** | 255,937 | 4 | 0.5638 | 0.5558 | 0.3842 | 0.8199 | 5.32 | 7.82 |
 
 **Kesimpulan EMG:**
 - **DuoCL** dominan di semua metrik untuk EMG
 - **2D-STFT-UNet** menyaingi DuoCL di RRMSE_T dan RRMSE_S tapi kalah di CC
 - **GCTNet** performa terendah untuk EMG (berbanding terbalik dengan EOG)
 
 ---
 
 ## Performa per SNR Input (Ringkasan)
 
 ### EOG - SNR Output rata-rata across SNR input -7 to +2 dB
 
 | Model | SNR -7 dB | SNR -4 dB | SNR 0 dB | SNR +2 dB | Rata-rata ΔSNR |
 |-------|-----------|-----------|----------|-----------|----------------|
 | DuoCL | 14.52 | 12.54 | 9.39 | 7.48 | **11.44** |
 | GCTNet | 14.54 | 12.45 | 9.47 | 7.82 | **11.43** |
 | 2D-STFT-UNet | 13.74 | 11.52 | 8.42 | 6.77 | **10.28** |
 
 ### EMG - SNR Output rata-rata across SNR input -7 to +2 dB
 
 | Model | SNR -7 dB | SNR -4 dB | SNR 0 dB | SNR +2 dB | Rata-rata ΔSNR |
 |-------|-----------|-----------|----------|-----------|----------------|
 | DuoCL | 10.43 | 8.72 | 6.71 | 5.78 | **7.92** |
 | 2D-STFT-UNet | 10.53 | 8.66 | 6.55 | 5.67 | **7.93** |
 | GCTNet | 10.54 | 8.66 | 6.34 | 5.26 | **7.80** |
 
 ---
 
 ## Analisis Efisiensi (Parameter vs Performa)
 
 | Model | Parameter | EOG Rank | EMG Rank | Inference Time (ms) |
 |-------|-----------|----------|----------|---------------------|
 | **GCTNet** | **255,937** | 1️⃣ | 3️⃣ | ~67 ms |
 | **DuoCL** | 358,465 | 2️⃣ | **1️⃣** | ~59 ms |
 | **2D-STFT-UNet** | 841,857 | 3️⃣ | 2️⃣ | ~72 ms |
 
 **Insight:**
 - **GCTNet** paling efisien parameter: performa terbaik EOG dengan parameter terkecil
 - **DuoCL** balance terbaik: menang EMG, runner-up EOG, inference tercepat
 - **2D-STFT-UNet** paling boros: parameter 3.3x GCTNet tapi performa terburuk EOG
 
 ---
 
 ## Rekomendasi
 
 | Skenario | Model Direkomendasikan | Alasan |
 |----------|------------------------|--------|
 | **Fokus EOG (gerakan mata)** | **GCTNet** | RMSE/RRMSE terendah, parameter paling efisien |
 | **Fokus EMG (aktivitas otot)** | **DuoCL** | Menang semua metrik EMG, inference cepat |
 | **General purpose (campuran)** | **DuoCL** | Performa konsisten baik EOG & EMG, parameter sedang |
 | **Resource-constrained** | **GCTNet** | Parameter terkecil (255K), performa EOG terbaik |
 | **Real-time/low latency** | **DuoCL** | Inference tercepat (~59ms), performa solid |
 
 ---
 
 ## File Output Terkait
 
 - `benchmark_papers_outputs/ringkasan_paper_sejenis.csv` - Ringkasan metrik best epoch
 - `benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv` - Detail per SNR input
 - `benchmark_papers_outputs/hasil_test_*_eog.csv` / `*_emg.csv` - Hasil test per model per artefak
 - `benchmark_papers_outputs/history_*.csv` - History training per epoch
 - `benchmark_papers_outputs/grafik_perbandingan_snr_paper_sejenis.png` - Visualisasi perbandingan SNR
 - `benchmark_papers_outputs/*.pt` - Model weights terbaik
 
 ---
 
 *Generated from benchmark experiment on Kaggle (Tesla T4) - Dec 2026*
