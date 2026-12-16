# Peringkat hasil seluruh folder eksperimen

Sumber: [audit semua CSV](ANALISIS_CSV_KAGGLE_SEMUA_MAPPING.md). Semua kelompok hasil yang memiliki kolom RRMSE temporal, RRMSE spektral, dan CC dicantumkan. Urutan deskriptif: **RRMSE temporal terkecil**, kemudian RRMSE spektral terkecil, lalu CC tertinggi berdasarkan angka empat desimal dalam audit. Ini bukan skor gabungan atau bukti mengalahkan metode dengan protokol berbeda. Ringkasan dan detail dari eksperimen yang sama bisa muncul terpisah; nomor sumber mengikuti inventaris.

## EMG — PSD (12 hasil)

| Urutan | Folder eksperimen | Model / kelompok sumber | RRMSE temporal | RRMSE spektral | CC | CSV |
|---:|---|---|---:|---:|---:|---|
| 1 | eegdenoisenet_paper_baselines | EMG / FCNN / 1 / 42 | 0.5020 | 0.5012 | 0.8390 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 2 | eegdenoisenet_paper_baselines | EMG / FCNN | 0.5020 | 0.5012 | 0.8390 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 3 | latex_eeg_mapping_paper | EMG / FCNN | 0.5020 | 0.5012 | 0.8390 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |
| 4 | eegdenoisenet_paper_baselines | EMG / LSTM / 1 / 42 | 0.5048 | 0.4793 | 0.8396 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 5 | eegdenoisenet_paper_baselines | EMG / LSTM | 0.5048 | 0.4793 | 0.8396 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 6 | latex_eeg_mapping_paper | EMG / LSTM | 0.5048 | 0.4793 | 0.8396 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |
| 7 | eegdenoisenet_paper_baselines | EMG / SimpleCNN / 1 / 42 | 0.7084 | 0.8261 | 0.7691 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 8 | eegdenoisenet_paper_baselines | EMG / SimpleCNN | 0.7084 | 0.8261 | 0.7691 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 9 | latex_eeg_mapping_paper | EMG / SimpleCNN | 0.7084 | 0.8261 | 0.7691 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |
| 10 | eegdenoisenet_paper_baselines | EMG / ComplexCNN / 1 / 42 | 0.8710 | 1.2571 | 0.7324 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 11 | eegdenoisenet_paper_baselines | EMG / ComplexCNN | 0.8710 | 1.2571 | 0.7324 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 12 | latex_eeg_mapping_paper | EMG / ComplexCNN | 0.8710 | 1.2571 | 0.7324 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |

## EMG — Spektrum sesuai sumber (187 hasil)

| Urutan | Folder eksperimen | Model / kelompok sumber | RRMSE temporal | RRMSE spektral | CC | CSV |
|---:|---|---|---:|---:|---:|---|
| 1 | latex_eeg_mapping_paper | EMG / DuoCL (Wang et al., 2023) | 0.5471 | 0.3645 | 0.8288 | [#215](draft/latex_eeg_mapping_paper/data/local_comparators.csv) |
| 2 | paper sejenis | EMG / DuoCL (Wang et al., 2023) | 0.5471 | 0.3645 | 0.8288 | [#398](paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_emg.csv) |
| 3 | paper sejenis | EMG / DuoCL (Wang et al., 2023) | 0.5471 | 0.3645 | 0.8288 | [#410](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) |
| 4 | paper sejenis | EMG / DuoCL (Wang et al., 2023) | 0.5471 | 0.3645 | 0.8288 | [#411](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) |
| 5 | latex_eeg_mapping_paper | EMG / 2D-STFT-UNet (Lossy 2D) | 0.5503 | 0.3679 | 0.8243 | [#215](draft/latex_eeg_mapping_paper/data/local_comparators.csv) |
| 6 | paper sejenis | EMG / 2D-STFT-UNet (Lossy 2D) | 0.5503 | 0.3679 | 0.8243 | [#402](paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_emg.csv) |
| 7 | paper sejenis | EMG / 2D-STFT-UNet (Lossy 2D) | 0.5503 | 0.3679 | 0.8243 | [#410](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) |
| 8 | paper sejenis | EMG / 2D-STFT-UNet (Lossy 2D) | 0.5503 | 0.3679 | 0.8243 | [#411](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) |
| 9 | latex_eeg_mapping_paper | EMG / GCTNet (Yin et al., 2023) | 0.5558 | 0.3842 | 0.8199 | [#215](draft/latex_eeg_mapping_paper/data/local_comparators.csv) |
| 10 | paper sejenis | EMG / GCTNet (Yin et al., 2023) | 0.5558 | 0.3842 | 0.8199 | [#400](paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_emg.csv) |
| 11 | paper sejenis | EMG / GCTNet (Yin et al., 2023) | 0.5558 | 0.3842 | 0.8199 | [#410](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) |
| 12 | paper sejenis | EMG / GCTNet (Yin et al., 2023) | 0.5558 | 0.3842 | 0.8199 | [#411](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) |
| 13 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Ensemble Top-3 (Raster+Morton+Hilbert) / noisy_std | 0.5693 | 0.3916 | 0.8211 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 14 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Ensemble Top-3 (Raster+Morton+Hilbert) | 0.5693 | 0.3916 | 0.8211 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 15 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Ensemble All-6 (Weighted) / noisy_std | 0.5747 | 0.4012 | 0.8180 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 16 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Ensemble All-6 (Weighted) | 0.5747 | 0.4012 | 0.8180 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 17 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Raster / noisy_std | 0.5750 | 0.3839 | 0.8181 | [#246](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_raster_final_v5.csv) |
| 18 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Raster / noisy_std | 0.5750 | 0.3839 | 0.8181 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 19 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Raster | 0.5750 | 0.3839 | 0.8181 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 20 | kaggle_mini_dncnn_normalization_ablation | emg_raster_zscore | 0.5799 | 0.3952 | 0.7994 | [#150](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_zscore/test_by_snr.csv) |
| 21 | kaggle_mini_dncnn_normalization_ablation | emg_raster_robust | 0.5822 | 0.4080 | 0.7982 | [#148](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_robust/test_by_snr.csv) |
| 22 | kaggle_mini_dncnn_normalization_ablation | emg_raster_none | 0.5839 | 0.4076 | 0.7963 | [#146](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_none/test_by_snr.csv) |
| 23 | kaggle_mini_dncnn | EMG / Raster RGBA PNG | 0.5841 | 0.3903 | 0.7966 | [#71](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_emg_mini_dncnn_raster.csv) |
| 24 | kaggle_mini_dncnn | EMG / Raster RGBA PNG | 0.5841 | 0.3903 | 0.7966 | [#75](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) |
| 25 | kaggle_mini_dncnn | EMG (100 Epoch) / Raster RGBA PNG | 0.5841 | 0.3903 | 0.7966 | [#76](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) |
| 26 | latex_eeg_mapping_paper | EMG / Raster RGBA PNG | 0.5841 | 0.3903 | 0.7966 | [#206](draft/latex_eeg_mapping_paper/data/04_emg.csv) |
| 27 | latex_eeg_mapping_paper | EMG (100 Epoch) / Raster RGBA PNG | 0.5841 | 0.3903 | 0.7966 | [#208](draft/latex_eeg_mapping_paper/data/04_summary.csv) |
| 28 | kaggle_patch_attention | EMG / morton | 0.5857 | 0.3856 | 0.8017 | [#374](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_emg_patch_attn.csv) |
| 29 | kaggle_patch_attention | EMG / morton | 0.5857 | 0.3856 | 0.8017 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 30 | kaggle_patch_attention | EMG / morton | 0.5857 | 0.3856 | 0.8017 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 31 | kaggle_dosen_pipeline_cae | EMG / raster | 0.5863 | 0.3871 | 0.8038 | [#325](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_emg_dosen_cae.csv) |
| 32 | kaggle_dosen_pipeline_cae | EMG / raster | 0.5863 | 0.3871 | 0.8038 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 33 | kaggle_dosen_pipeline_cae | EMG / raster | 0.5863 | 0.3871 | 0.8038 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 34 | kaggle_dosen_pipeline_cae | EMG / raster | 0.5863 | 0.3871 | 0.8038 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 35 | new_1 | EMG / Raster / noisy_std | 0.5907 | 0.3874 | 0.8105 | [#272](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_raster_topo_v4.csv) |
| 36 | new_1 | EMG / Raster / noisy_std | 0.5907 | 0.3874 | 0.8105 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 37 | new_1 | EMG / Raster | 0.5907 | 0.3874 | 0.8105 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 38 | kaggle_dosen_pipeline_cae | EMG / morton | 0.5925 | 0.3951 | 0.7986 | [#323](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_emg_dosen_cae.csv) |
| 39 | kaggle_dosen_pipeline_cae | EMG / morton | 0.5925 | 0.3951 | 0.7986 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 40 | kaggle_dosen_pipeline_cae | EMG / morton | 0.5925 | 0.3951 | 0.7986 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 41 | kaggle_dosen_pipeline_cae | EMG / morton | 0.5925 | 0.3951 | 0.7986 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 42 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Morton / Z-Order / noisy_std | 0.5938 | 0.4035 | 0.8054 | [#245](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_morton_final_v5.csv) |
| 43 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Morton / Z-Order / noisy_std | 0.5938 | 0.4035 | 0.8054 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 44 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Morton / Z-Order | 0.5938 | 0.4035 | 0.8054 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 45 | kaggle_patch_attention | EMG / fermat | 0.6015 | 0.4007 | 0.7904 | [#370](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_emg_patch_attn.csv) |
| 46 | kaggle_patch_attention | EMG / fermat | 0.6015 | 0.4007 | 0.7904 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 47 | kaggle_patch_attention | EMG / fermat | 0.6015 | 0.4007 | 0.7904 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 48 | kaggle_mini_dncnn | EMG / Fermat Spiral RGBA PNG | 0.6022 | 0.4131 | 0.7813 | [#77](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_emg_mini_dncnn_fermat_spiral.csv) |
| 49 | kaggle_mini_dncnn | EMG / Fermat Spiral RGBA PNG | 0.6022 | 0.4131 | 0.7813 | [#81](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) |
| 50 | kaggle_mini_dncnn | EMG (100 Epoch) / Fermat Spiral RGBA PNG | 0.6022 | 0.4131 | 0.7813 | [#82](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) |
| 51 | latex_eeg_mapping_paper | EMG / Fermat Spiral RGBA PNG | 0.6022 | 0.4131 | 0.7813 | [#209](draft/latex_eeg_mapping_paper/data/05_emg.csv) |
| 52 | latex_eeg_mapping_paper | EMG (100 Epoch) / Fermat Spiral RGBA PNG | 0.6022 | 0.4131 | 0.7813 | [#211](draft/latex_eeg_mapping_paper/data/05_summary.csv) |
| 53 | kaggle_patch_attention | EMG / raster | 0.6039 | 0.4041 | 0.7888 | [#376](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_emg_patch_attn.csv) |
| 54 | kaggle_patch_attention | EMG / raster | 0.6039 | 0.4041 | 0.7888 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 55 | kaggle_patch_attention | EMG / raster | 0.6039 | 0.4041 | 0.7888 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 56 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Hilbert / noisy_std | 0.6052 | 0.4068 | 0.7982 | [#244](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_hilbert_final_v5.csv) |
| 57 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Hilbert / noisy_std | 0.6052 | 0.4068 | 0.7982 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 58 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Hilbert | 0.6052 | 0.4068 | 0.7982 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 59 | kaggle_dosen_pipeline_cae | EMG / fermat | 0.6065 | 0.3999 | 0.7887 | [#321](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_emg_dosen_cae.csv) |
| 60 | kaggle_dosen_pipeline_cae | EMG / fermat | 0.6065 | 0.3999 | 0.7887 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 61 | kaggle_dosen_pipeline_cae | EMG / fermat | 0.6065 | 0.3999 | 0.7887 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 62 | kaggle_dosen_pipeline_cae | EMG / fermat | 0.6065 | 0.3999 | 0.7887 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 63 | kaggle_patch_attention | EMG / hilbert | 0.6069 | 0.4069 | 0.7854 | [#372](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_emg_patch_attn.csv) |
| 64 | kaggle_patch_attention | EMG / hilbert | 0.6069 | 0.4069 | 0.7854 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 65 | kaggle_patch_attention | EMG / hilbert | 0.6069 | 0.4069 | 0.7854 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 66 | max-absnorm mini dcnn | EMG / Raster / max_abs | 0.6088 | 0.4044 | 0.7930 | [#220](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_raster_max_abs.csv) |
| 67 | max-absnorm mini dcnn | EMG / Raster / max_abs | 0.6088 | 0.4044 | 0.7930 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 68 | max-absnorm mini dcnn | EMG / Raster | 0.6088 | 0.4044 | 0.7930 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 69 | new_1 | EMG / Morton / Z-Order / noisy_std | 0.6097 | 0.4048 | 0.7982 | [#271](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_morton_topo_v4.csv) |
| 70 | new_1 | EMG / Morton / Z-Order / noisy_std | 0.6097 | 0.4048 | 0.7982 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 71 | new_1 | EMG / Morton / Z-Order | 0.6097 | 0.4048 | 0.7982 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 72 | kaggle_iso_unet | EMG / raster | 0.6155 | 0.4216 | 0.7750 | [#350](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_emg_iso_unet.csv) |
| 73 | kaggle_iso_unet | EMG / raster | 0.6155 | 0.4216 | 0.7750 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 74 | kaggle_iso_unet | EMG / raster | 0.6155 | 0.4216 | 0.7750 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 75 | kaggle_dosen_pipeline_cae | EMG | 0.6160 | 0.4098 | 0.7809 | [#315](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_emg_dosen_cae.csv) |
| 76 | kaggle_dosen_pipeline_cae | EMG | 0.6160 | 0.4098 | 0.7809 | [#319](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/rekap_hasil_dosen_cae_eog_emg.csv) |
| 77 | kaggle_dosen_pipeline_cae | EMG | 0.6160 | 0.4098 | 0.7809 | [#320](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/ringkasan_rata_rata_dosen_cae.csv) |
| 78 | kaggle_dosen_pipeline_cae | EMG / hilbert | 0.6160 | 0.4098 | 0.7809 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 79 | kaggle_pure_image_base256 | EMG / CAE | 0.6160 | 0.4267 | 0.7805 | [#165](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_cae_base256.csv) |
| 80 | kaggle_pure_image_base256 | EMG / CAE | 0.6160 | 0.4267 | 0.7805 | [#177](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) |
| 81 | kaggle_pure_image_base256 | EMG / CAE | 0.6160 | 0.4267 | 0.7805 | [#178](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) |
| 82 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Square Spiral / noisy_std | 0.6162 | 0.4090 | 0.7941 | [#247](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_square_spiral_final_v5.csv) |
| 83 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Square Spiral / noisy_std | 0.6162 | 0.4090 | 0.7941 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 84 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Square Spiral | 0.6162 | 0.4090 | 0.7941 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 85 | kaggle_dosen_pipeline_cae | EMG / square_spiral | 0.6191 | 0.4079 | 0.7763 | [#327](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_emg_dosen_cae.csv) |
| 86 | kaggle_dosen_pipeline_cae | EMG / square_spiral | 0.6191 | 0.4079 | 0.7763 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 87 | kaggle_dosen_pipeline_cae | EMG / square_spiral | 0.6191 | 0.4079 | 0.7763 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 88 | kaggle_dosen_pipeline_cae | EMG / square_spiral | 0.6191 | 0.4079 | 0.7763 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 89 | kaggle_patch_attention | EMG / square_spiral | 0.6201 | 0.4112 | 0.7767 | [#378](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_emg_patch_attn.csv) |
| 90 | kaggle_patch_attention | EMG / square_spiral | 0.6201 | 0.4112 | 0.7767 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 91 | kaggle_patch_attention | EMG / square_spiral | 0.6201 | 0.4112 | 0.7767 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 92 | kaggle_pure_image_base256 | EMG / UNET | 0.6215 | 0.4234 | 0.7737 | [#167](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_unet_base256.csv) |
| 93 | kaggle_pure_image_base256 | EMG / UNET | 0.6215 | 0.4234 | 0.7737 | [#177](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) |
| 94 | kaggle_pure_image_base256 | EMG / UNET | 0.6215 | 0.4234 | 0.7737 | [#178](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) |
| 95 | kaggle_mini_dncnn | EMG / Morton / Z-Order RGBA PNG | 0.6217 | 0.4180 | 0.7697 | [#65](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_emg_mini_dncnn_morton.csv) |
| 96 | kaggle_mini_dncnn | EMG / Morton / Z-Order RGBA PNG | 0.6217 | 0.4180 | 0.7697 | [#69](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) |
| 97 | kaggle_mini_dncnn | EMG (100 Epoch) / Morton / Z-Order RGBA PNG | 0.6217 | 0.4180 | 0.7697 | [#70](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) |
| 98 | latex_eeg_mapping_paper | EMG / Morton / Z-Order RGBA PNG | 0.6217 | 0.4180 | 0.7697 | [#203](draft/latex_eeg_mapping_paper/data/03_emg.csv) |
| 99 | latex_eeg_mapping_paper | EMG (100 Epoch) / Morton / Z-Order RGBA PNG | 0.6217 | 0.4180 | 0.7697 | [#205](draft/latex_eeg_mapping_paper/data/03_summary.csv) |
| 100 | kaggle_mini_dncnn | EMG / Square Spiral RGBA PNG | 0.6242 | 0.4216 | 0.7650 | [#59](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_emg_mini_dncnn_square_spiral.csv) |
| 101 | kaggle_mini_dncnn | EMG / Square Spiral RGBA PNG | 0.6242 | 0.4216 | 0.7650 | [#63](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) |
| 102 | kaggle_mini_dncnn | EMG (100 Epoch) / Square Spiral RGBA PNG | 0.6242 | 0.4216 | 0.7650 | [#64](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) |
| 103 | latex_eeg_mapping_paper | EMG / Square Spiral RGBA PNG | 0.6242 | 0.4216 | 0.7650 | [#200](draft/latex_eeg_mapping_paper/data/02_emg.csv) |
| 104 | latex_eeg_mapping_paper | EMG (100 Epoch) / Square Spiral RGBA PNG | 0.6242 | 0.4216 | 0.7650 | [#202](draft/latex_eeg_mapping_paper/data/02_summary.csv) |
| 105 | kaggle_iso_unet | EMG / fermat | 0.6279 | 0.4424 | 0.7732 | [#344](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_emg_iso_unet.csv) |
| 106 | kaggle_iso_unet | EMG / fermat | 0.6279 | 0.4424 | 0.7732 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 107 | kaggle_iso_unet | EMG / fermat | 0.6279 | 0.4424 | 0.7732 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 108 | new_1 | EMG / Hilbert / noisy_std | 0.6310 | 0.4108 | 0.7902 | [#270](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_hilbert_topo_v4.csv) |
| 109 | new_1 | EMG / Hilbert / noisy_std | 0.6310 | 0.4108 | 0.7902 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 110 | new_1 | EMG / Hilbert | 0.6310 | 0.4108 | 0.7902 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 111 | kaggle_mini_dncnn | EMG | 0.6336 | 0.4355 | 0.7597 | [#89](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) |
| 112 | kaggle_mini_dncnn | EMG | 0.6336 | 0.4355 | 0.7597 | [#93](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) |
| 113 | kaggle_mini_dncnn | EMG (100 Epoch) | 0.6336 | 0.4355 | 0.7597 | [#94](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) |
| 114 | kaggle_mini_dncnn | EMG | 0.6354 | 0.4424 | 0.7597 | [#53](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) |
| 115 | kaggle_mini_dncnn | EMG | 0.6354 | 0.4424 | 0.7597 | [#57](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) |
| 116 | kaggle_mini_dncnn | EMG (100 Epoch) | 0.6354 | 0.4424 | 0.7597 | [#58](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) |
| 117 | kaggle_mini_dncnn_normalization_ablation | emg_hilbert_robust | 0.6365 | 0.4389 | 0.7582 | [#142](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_robust/test_by_snr.csv) |
| 118 | kaggle_mini_dncnn_normalization_ablation | emg_hilbert_none | 0.6366 | 0.4337 | 0.7578 | [#140](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_none/test_by_snr.csv) |
| 119 | kaggle_mini_dncnn_normalization_ablation | emg_hilbert_zscore | 0.6367 | 0.4412 | 0.7576 | [#144](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_zscore/test_by_snr.csv) |
| 120 | kaggle_mini_dncnn_2d_image | EMG | 0.6373 | 0.4328 | 0.7575 | [#103](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) |
| 121 | kaggle_mini_dncnn_2d_image | EMG | 0.6373 | 0.4328 | 0.7575 | [#107](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) |
| 122 | kaggle_mini_dncnn_2d_image | EMG (100 Epoch) | 0.6373 | 0.4328 | 0.7575 | [#108](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) |
| 123 | latex_eeg_mapping_paper | EMG | 0.6373 | 0.4328 | 0.7575 | [#197](draft/latex_eeg_mapping_paper/data/01_emg.csv) |
| 124 | latex_eeg_mapping_paper | EMG (100 Epoch) | 0.6373 | 0.4328 | 0.7575 | [#199](draft/latex_eeg_mapping_paper/data/01_summary.csv) |
| 125 | kaggle_patch_attention | EMG / vogel | 0.6389 | 0.4341 | 0.7614 | [#380](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_emg_patch_attn.csv) |
| 126 | kaggle_patch_attention | EMG / vogel | 0.6389 | 0.4341 | 0.7614 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 127 | kaggle_patch_attention | EMG / vogel | 0.6389 | 0.4341 | 0.7614 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 128 | new_1 | EMG / Square Spiral / noisy_std | 0.6400 | 0.4147 | 0.7827 | [#273](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_square_spiral_topo_v4.csv) |
| 129 | new_1 | EMG / Square Spiral / noisy_std | 0.6400 | 0.4147 | 0.7827 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 130 | new_1 | EMG / Square Spiral | 0.6400 | 0.4147 | 0.7827 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 131 | kaggle_base256_rgba_dncnn | EMG | 0.6408 | 0.4413 | 0.7559 | [#31](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_emg_base256_rgba_dncnn.csv) |
| 132 | kaggle_base256_rgba_dncnn | EMG | 0.6408 | 0.4413 | 0.7559 | [#35](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/rekap_hasil_100ep_base256_rgba_eog_emg.csv) |
| 133 | kaggle_base256_rgba_dncnn | EMG (Base-256 RGBA 4->4) | 0.6408 | 0.4413 | 0.7559 | [#36](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) |
| 134 | max-absnorm mini dcnn | EMG / Morton / Z-Order / max_abs | 0.6490 | 0.4343 | 0.7624 | [#219](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_morton_max_abs.csv) |
| 135 | max-absnorm mini dcnn | EMG / Morton / Z-Order / max_abs | 0.6490 | 0.4343 | 0.7624 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 136 | max-absnorm mini dcnn | EMG / Morton / Z-Order | 0.6490 | 0.4343 | 0.7624 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 137 | kaggle_iso_unet | EMG / hilbert | 0.6529 | 0.4528 | 0.7477 | [#346](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_emg_iso_unet.csv) |
| 138 | kaggle_iso_unet | EMG / hilbert | 0.6529 | 0.4528 | 0.7477 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 139 | kaggle_iso_unet | EMG / hilbert | 0.6529 | 0.4528 | 0.7477 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 140 | max-absnorm mini dcnn | EMG / Square Spiral / max_abs | 0.6541 | 0.4387 | 0.7609 | [#221](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_square_spiral_max_abs.csv) |
| 141 | max-absnorm mini dcnn | EMG / Square Spiral / max_abs | 0.6541 | 0.4387 | 0.7609 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 142 | max-absnorm mini dcnn | EMG / Square Spiral | 0.6541 | 0.4387 | 0.7609 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 143 | max-absnorm mini dcnn | EMG / Hilbert / max_abs | 0.6581 | 0.4371 | 0.7567 | [#218](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_hilbert_max_abs.csv) |
| 144 | max-absnorm mini dcnn | EMG / Hilbert / max_abs | 0.6581 | 0.4371 | 0.7567 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 145 | max-absnorm mini dcnn | EMG / Hilbert | 0.6581 | 0.4371 | 0.7567 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 146 | kaggle_pure_image_base256 | EMG / DNCNN | 0.6789 | 0.4788 | 0.7295 | [#166](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_dncnn_base256.csv) |
| 147 | kaggle_pure_image_base256 | EMG / DNCNN | 0.6789 | 0.4788 | 0.7295 | [#177](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) |
| 148 | kaggle_pure_image_base256 | EMG / DNCNN | 0.6789 | 0.4788 | 0.7295 | [#178](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) |
| 149 | kaggle_iso_unet | EMG / morton | 0.6906 | 0.5185 | 0.7139 | [#348](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_emg_iso_unet.csv) |
| 150 | kaggle_iso_unet | EMG / morton | 0.6906 | 0.5185 | 0.7139 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 151 | kaggle_iso_unet | EMG / morton | 0.6906 | 0.5185 | 0.7139 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 152 | kaggle_iso_unet | EMG / square_spiral | 0.6977 | 0.5181 | 0.7104 | [#352](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_emg_iso_unet.csv) |
| 153 | kaggle_iso_unet | EMG / square_spiral | 0.6977 | 0.5181 | 0.7104 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 154 | kaggle_iso_unet | EMG / square_spiral | 0.6977 | 0.5181 | 0.7104 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 155 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Fermat Spiral / noisy_std | 0.7358 | 0.5532 | 0.6890 | [#243](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_fermat_spiral_final_v5.csv) |
| 156 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Fermat Spiral / noisy_std | 0.7358 | 0.5532 | 0.6890 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 157 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Fermat Spiral | 0.7358 | 0.5532 | 0.6890 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 158 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Vogel / Golden Spiral / noisy_std | 0.7367 | 0.5539 | 0.6887 | [#248](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_vogel_spiral_final_v5.csv) |
| 159 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Vogel / Golden Spiral / noisy_std | 0.7367 | 0.5539 | 0.6887 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 160 | mini_dncnn_dualpath_6mappings_v5_final | EMG / Vogel / Golden Spiral | 0.7367 | 0.5539 | 0.6887 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 161 | kaggle_mini_dncnn | EMG / Vogel / Golden Spiral RGBA PNG | 0.7564 | 0.6160 | 0.6362 | [#83](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_emg_mini_dncnn_vogel_spiral.csv) |
| 162 | kaggle_mini_dncnn | EMG / Vogel / Golden Spiral RGBA PNG | 0.7564 | 0.6160 | 0.6362 | [#87](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) |
| 163 | kaggle_mini_dncnn | EMG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 0.7564 | 0.6160 | 0.6362 | [#88](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) |
| 164 | latex_eeg_mapping_paper | EMG / Vogel / Golden Spiral RGBA PNG | 0.7564 | 0.6160 | 0.6362 | [#212](draft/latex_eeg_mapping_paper/data/06_emg.csv) |
| 165 | latex_eeg_mapping_paper | EMG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 0.7564 | 0.6160 | 0.6362 | [#214](draft/latex_eeg_mapping_paper/data/06_summary.csv) |
| 166 | kaggle_dosen_pipeline_cae | EMG / vogel | 0.7593 | 0.6014 | 0.6395 | [#329](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_emg_dosen_cae.csv) |
| 167 | kaggle_dosen_pipeline_cae | EMG / vogel | 0.7593 | 0.6014 | 0.6395 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 168 | kaggle_dosen_pipeline_cae | EMG / vogel | 0.7593 | 0.6014 | 0.6395 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 169 | kaggle_dosen_pipeline_cae | EMG / vogel | 0.7593 | 0.6014 | 0.6395 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 170 | kaggle_iso_unet | EMG / vogel | 0.7772 | 0.6468 | 0.6200 | [#354](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_emg_iso_unet.csv) |
| 171 | kaggle_iso_unet | EMG / vogel | 0.7772 | 0.6468 | 0.6200 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 172 | kaggle_iso_unet | EMG / vogel | 0.7772 | 0.6468 | 0.6200 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 173 | new_1 | EMG / Fermat Spiral / noisy_std | 0.7867 | 0.6056 | 0.6468 | [#269](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_fermat_spiral_topo_v4.csv) |
| 174 | new_1 | EMG / Fermat Spiral / noisy_std | 0.7867 | 0.6056 | 0.6468 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 175 | new_1 | EMG / Fermat Spiral | 0.7867 | 0.6056 | 0.6468 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 176 | new_1 | EMG / Vogel / Golden Spiral / noisy_std | 0.7877 | 0.6040 | 0.6464 | [#274](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_vogel_spiral_topo_v4.csv) |
| 177 | new_1 | EMG / Vogel / Golden Spiral / noisy_std | 0.7877 | 0.6040 | 0.6464 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 178 | new_1 | EMG / Vogel / Golden Spiral | 0.7877 | 0.6040 | 0.6464 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 179 | max-absnorm mini dcnn | EMG / Fermat Spiral / max_abs | 0.8027 | 0.6495 | 0.6230 | [#217](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_fermat_spiral_max_abs.csv) |
| 180 | max-absnorm mini dcnn | EMG / Fermat Spiral / max_abs | 0.8027 | 0.6495 | 0.6230 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 181 | max-absnorm mini dcnn | EMG / Fermat Spiral | 0.8027 | 0.6495 | 0.6230 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 182 | kaggle_byteclf_unet_emg | EMG | 0.8037 | 0.5183 | 0.6280 | [#49](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet.csv) |
| 183 | kaggle_byteclf_unet_emg | EMG | 0.8037 | 0.5183 | 0.6280 | [#50](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet_valid_only.csv) |
| 184 | kaggle_byteclf_unet_emg | EMG | 0.8037 | 0.5183 | 0.6280 | [#52](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/ringkasan_emg_byteclf_unet.csv) |
| 185 | max-absnorm mini dcnn | EMG / Vogel / Golden Spiral / max_abs | 0.8056 | 0.6493 | 0.6213 | [#222](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_vogel_spiral_max_abs.csv) |
| 186 | max-absnorm mini dcnn | EMG / Vogel / Golden Spiral / max_abs | 0.8056 | 0.6493 | 0.6213 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 187 | max-absnorm mini dcnn | EMG / Vogel / Golden Spiral | 0.8056 | 0.6493 | 0.6213 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |

## EOG — PSD (12 hasil)

| Urutan | Folder eksperimen | Model / kelompok sumber | RRMSE temporal | RRMSE spektral | CC | CSV |
|---:|---|---|---:|---:|---:|---|
| 1 | eegdenoisenet_paper_baselines | EOG / ComplexCNN / 1 / 42 | 0.3666 | 0.3637 | 0.9112 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 2 | eegdenoisenet_paper_baselines | EOG / ComplexCNN | 0.3666 | 0.3637 | 0.9112 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 3 | latex_eeg_mapping_paper | EOG / ComplexCNN | 0.3666 | 0.3637 | 0.9112 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |
| 4 | eegdenoisenet_paper_baselines | EOG / SimpleCNN / 1 / 42 | 0.3758 | 0.3864 | 0.9100 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 5 | eegdenoisenet_paper_baselines | EOG / SimpleCNN | 0.3758 | 0.3864 | 0.9100 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 6 | latex_eeg_mapping_paper | EOG / SimpleCNN | 0.3758 | 0.3864 | 0.9100 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |
| 7 | eegdenoisenet_paper_baselines | EOG / FCNN / 1 / 42 | 0.5049 | 0.4973 | 0.8481 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 8 | eegdenoisenet_paper_baselines | EOG / FCNN | 0.5049 | 0.4973 | 0.8481 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 9 | latex_eeg_mapping_paper | EOG / FCNN | 0.5049 | 0.4973 | 0.8481 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |
| 10 | eegdenoisenet_paper_baselines | EOG / LSTM / 1 / 42 | 0.5128 | 0.5116 | 0.8493 | [#1](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) |
| 11 | eegdenoisenet_paper_baselines | EOG / LSTM | 0.5128 | 0.5116 | 0.8493 | [#2](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) |
| 12 | latex_eeg_mapping_paper | EOG / LSTM | 0.5128 | 0.5116 | 0.8493 | [#216](draft/latex_eeg_mapping_paper/data/reference.csv) |

## EOG — Spektrum sesuai sumber (195 hasil)

| Urutan | Folder eksperimen | Model / kelompok sumber | RRMSE temporal | RRMSE spektral | CC | CSV |
|---:|---|---|---:|---:|---:|---|
| 1 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Ensemble Top-3 (Raster+Morton+Hilbert) / noisy_std | 0.3644 | 0.2443 | 0.9252 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 2 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Ensemble Top-3 (Raster+Morton+Hilbert) | 0.3644 | 0.2443 | 0.9252 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 3 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Ensemble All-6 (Weighted) / noisy_std | 0.3646 | 0.2467 | 0.9249 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 4 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Ensemble All-6 (Weighted) | 0.3646 | 0.2467 | 0.9249 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 5 | latex_eeg_mapping_paper | EOG / GCTNet (Yin et al., 2023) | 0.3794 | 0.2544 | 0.9189 | [#215](draft/latex_eeg_mapping_paper/data/local_comparators.csv) |
| 6 | paper sejenis | EOG / GCTNet (Yin et al., 2023) | 0.3794 | 0.2544 | 0.9189 | [#401](paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_eog.csv) |
| 7 | paper sejenis | EOG / GCTNet (Yin et al., 2023) | 0.3794 | 0.2544 | 0.9189 | [#410](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) |
| 8 | paper sejenis | EOG / GCTNet (Yin et al., 2023) | 0.3794 | 0.2544 | 0.9189 | [#411](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) |
| 9 | latex_eeg_mapping_paper | EOG / DuoCL (Wang et al., 2023) | 0.3799 | 0.2603 | 0.9202 | [#215](draft/latex_eeg_mapping_paper/data/local_comparators.csv) |
| 10 | paper sejenis | EOG / DuoCL (Wang et al., 2023) | 0.3799 | 0.2603 | 0.9202 | [#399](paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_eog.csv) |
| 11 | paper sejenis | EOG / DuoCL (Wang et al., 2023) | 0.3799 | 0.2603 | 0.9202 | [#410](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) |
| 12 | paper sejenis | EOG / DuoCL (Wang et al., 2023) | 0.3799 | 0.2603 | 0.9202 | [#411](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) |
| 13 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Raster / noisy_std | 0.3886 | 0.2600 | 0.9165 | [#252](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_raster_final_v5.csv) |
| 14 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Raster / noisy_std | 0.3886 | 0.2600 | 0.9165 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 15 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Raster | 0.3886 | 0.2600 | 0.9165 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 16 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Morton / Z-Order / noisy_std | 0.3905 | 0.2612 | 0.9159 | [#251](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_morton_final_v5.csv) |
| 17 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Morton / Z-Order / noisy_std | 0.3905 | 0.2612 | 0.9159 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 18 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Morton / Z-Order | 0.3905 | 0.2612 | 0.9159 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 19 | new_1 | EOG / Raster / noisy_std | 0.3918 | 0.2580 | 0.9152 | [#278](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_raster_topo_v4.csv) |
| 20 | new_1 | EOG / Raster / noisy_std | 0.3918 | 0.2580 | 0.9152 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 21 | new_1 | EOG / Raster | 0.3918 | 0.2580 | 0.9152 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 22 | new_1 | EOG / Morton / Z-Order / noisy_std | 0.3971 | 0.2671 | 0.9134 | [#277](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_morton_topo_v4.csv) |
| 23 | new_1 | EOG / Morton / Z-Order / noisy_std | 0.3971 | 0.2671 | 0.9134 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 24 | new_1 | EOG / Morton / Z-Order | 0.3971 | 0.2671 | 0.9134 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 25 | kaggle_dosen_pipeline_cae | EOG / raster | 0.4002 | 0.2756 | 0.9110 | [#326](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_eog_dosen_cae.csv) |
| 26 | kaggle_dosen_pipeline_cae | EOG / raster | 0.4002 | 0.2756 | 0.9110 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 27 | kaggle_dosen_pipeline_cae | EOG / raster | 0.4002 | 0.2756 | 0.9110 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 28 | kaggle_dosen_pipeline_cae | EOG / raster | 0.4002 | 0.2756 | 0.9110 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 29 | kaggle_patch_attention | EOG / raster | 0.4030 | 0.2707 | 0.9093 | [#377](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_eog_patch_attn.csv) |
| 30 | kaggle_patch_attention | EOG / raster | 0.4030 | 0.2707 | 0.9093 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 31 | kaggle_patch_attention | EOG / raster | 0.4030 | 0.2707 | 0.9093 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 32 | new_1 | EOG / Hilbert / noisy_std | 0.4080 | 0.2736 | 0.9086 | [#276](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_hilbert_topo_v4.csv) |
| 33 | new_1 | EOG / Hilbert / noisy_std | 0.4080 | 0.2736 | 0.9086 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 34 | new_1 | EOG / Hilbert | 0.4080 | 0.2736 | 0.9086 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 35 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Hilbert / noisy_std | 0.4108 | 0.2718 | 0.9074 | [#250](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_hilbert_final_v5.csv) |
| 36 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Hilbert / noisy_std | 0.4108 | 0.2718 | 0.9074 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 37 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Hilbert | 0.4108 | 0.2718 | 0.9074 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 38 | kaggle_patch_attention | EOG / morton | 0.4111 | 0.2854 | 0.9063 | [#375](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_eog_patch_attn.csv) |
| 39 | kaggle_patch_attention | EOG / morton | 0.4111 | 0.2854 | 0.9063 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 40 | kaggle_patch_attention | EOG / morton | 0.4111 | 0.2854 | 0.9063 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 41 | kaggle_dosen_pipeline_cae | EOG / morton | 0.4115 | 0.2804 | 0.9071 | [#324](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_eog_dosen_cae.csv) |
| 42 | kaggle_dosen_pipeline_cae | EOG / morton | 0.4115 | 0.2804 | 0.9071 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 43 | kaggle_dosen_pipeline_cae | EOG / morton | 0.4115 | 0.2804 | 0.9071 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 44 | kaggle_dosen_pipeline_cae | EOG / morton | 0.4115 | 0.2804 | 0.9071 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 45 | kaggle_patch_attention | EOG / fermat | 0.4120 | 0.2847 | 0.9054 | [#371](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_eog_patch_attn.csv) |
| 46 | kaggle_patch_attention | EOG / fermat | 0.4120 | 0.2847 | 0.9054 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 47 | kaggle_patch_attention | EOG / fermat | 0.4120 | 0.2847 | 0.9054 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 48 | kaggle_dosen_pipeline_cae | EOG / vogel | 0.4155 | 0.2890 | 0.9036 | [#330](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_eog_dosen_cae.csv) |
| 49 | kaggle_dosen_pipeline_cae | EOG / vogel | 0.4155 | 0.2890 | 0.9036 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 50 | kaggle_dosen_pipeline_cae | EOG / vogel | 0.4155 | 0.2890 | 0.9036 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 51 | kaggle_dosen_pipeline_cae | EOG / vogel | 0.4155 | 0.2890 | 0.9036 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 52 | latex_eeg_mapping_paper | EOG / 2D-STFT-UNet (Lossy 2D) | 0.4190 | 0.3062 | 0.9056 | [#215](draft/latex_eeg_mapping_paper/data/local_comparators.csv) |
| 53 | paper sejenis | EOG / 2D-STFT-UNet (Lossy 2D) | 0.4190 | 0.3062 | 0.9056 | [#403](paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_eog.csv) |
| 54 | paper sejenis | EOG / 2D-STFT-UNet (Lossy 2D) | 0.4190 | 0.3062 | 0.9056 | [#410](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) |
| 55 | paper sejenis | EOG / 2D-STFT-UNet (Lossy 2D) | 0.4190 | 0.3062 | 0.9056 | [#411](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) |
| 56 | new_1 | EOG / Fermat Spiral / noisy_std | 0.4208 | 0.2900 | 0.9032 | [#275](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_fermat_spiral_topo_v4.csv) |
| 57 | new_1 | EOG / Fermat Spiral / noisy_std | 0.4208 | 0.2900 | 0.9032 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 58 | new_1 | EOG / Fermat Spiral | 0.4208 | 0.2900 | 0.9032 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 59 | kaggle_patch_attention | EOG / hilbert | 0.4216 | 0.2946 | 0.9017 | [#373](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_eog_patch_attn.csv) |
| 60 | kaggle_patch_attention | EOG / hilbert | 0.4216 | 0.2946 | 0.9017 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 61 | kaggle_patch_attention | EOG / hilbert | 0.4216 | 0.2946 | 0.9017 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 62 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Vogel / Golden Spiral / noisy_std | 0.4223 | 0.2897 | 0.9019 | [#254](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_vogel_spiral_final_v5.csv) |
| 63 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Vogel / Golden Spiral / noisy_std | 0.4223 | 0.2897 | 0.9019 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 64 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Vogel / Golden Spiral | 0.4223 | 0.2897 | 0.9019 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 65 | kaggle_mini_dncnn | EOG / Raster RGBA PNG | 0.4225 | 0.2942 | 0.8997 | [#72](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_eog_mini_dncnn_raster.csv) |
| 66 | kaggle_mini_dncnn | EOG / Raster RGBA PNG | 0.4225 | 0.2942 | 0.8997 | [#75](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) |
| 67 | kaggle_mini_dncnn | EOG (100 Epoch) / Raster RGBA PNG | 0.4225 | 0.2942 | 0.8997 | [#76](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) |
| 68 | latex_eeg_mapping_paper | EOG / Raster RGBA PNG | 0.4225 | 0.2942 | 0.8997 | [#207](draft/latex_eeg_mapping_paper/data/04_eog.csv) |
| 69 | latex_eeg_mapping_paper | EOG (100 Epoch) / Raster RGBA PNG | 0.4225 | 0.2942 | 0.8997 | [#208](draft/latex_eeg_mapping_paper/data/04_summary.csv) |
| 70 | kaggle_mini_dncnn_normalization_ablation | eog_raster_robust | 0.4233 | 0.2951 | 0.8994 | [#160](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_robust/test_by_snr.csv) |
| 71 | new_1 | EOG / Vogel / Golden Spiral / noisy_std | 0.4243 | 0.2898 | 0.9013 | [#280](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_vogel_spiral_topo_v4.csv) |
| 72 | new_1 | EOG / Vogel / Golden Spiral / noisy_std | 0.4243 | 0.2898 | 0.9013 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 73 | new_1 | EOG / Vogel / Golden Spiral | 0.4243 | 0.2898 | 0.9013 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 74 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Fermat Spiral / noisy_std | 0.4249 | 0.2908 | 0.9006 | [#249](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_fermat_spiral_final_v5.csv) |
| 75 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Fermat Spiral / noisy_std | 0.4249 | 0.2908 | 0.9006 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 76 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Fermat Spiral | 0.4249 | 0.2908 | 0.9006 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 77 | kaggle_mini_dncnn_normalization_ablation | eog_raster_none | 0.4257 | 0.2975 | 0.8984 | [#158](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_none/test_by_snr.csv) |
| 78 | kaggle_mini_dncnn_normalization_ablation | eog_raster_zscore | 0.4266 | 0.2996 | 0.8980 | [#162](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_zscore/test_by_snr.csv) |
| 79 | kaggle_dosen_pipeline_cae | EOG | 0.4291 | 0.2960 | 0.8999 | [#316](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_eog_dosen_cae.csv) |
| 80 | kaggle_dosen_pipeline_cae | EOG | 0.4291 | 0.2960 | 0.8999 | [#319](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/rekap_hasil_dosen_cae_eog_emg.csv) |
| 81 | kaggle_dosen_pipeline_cae | EOG | 0.4291 | 0.2960 | 0.8999 | [#320](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/ringkasan_rata_rata_dosen_cae.csv) |
| 82 | kaggle_dosen_pipeline_cae | EOG / hilbert | 0.4291 | 0.2960 | 0.8999 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 83 | kaggle_patch_attention | EOG / square_spiral | 0.4333 | 0.2884 | 0.8966 | [#379](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_eog_patch_attn.csv) |
| 84 | kaggle_patch_attention | EOG / square_spiral | 0.4333 | 0.2884 | 0.8966 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 85 | kaggle_patch_attention | EOG / square_spiral | 0.4333 | 0.2884 | 0.8966 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 86 | kaggle_patch_attention | EOG / vogel | 0.4336 | 0.2919 | 0.8951 | [#381](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_eog_patch_attn.csv) |
| 87 | kaggle_patch_attention | EOG / vogel | 0.4336 | 0.2919 | 0.8951 | [#394](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) |
| 88 | kaggle_patch_attention | EOG / vogel | 0.4336 | 0.2919 | 0.8951 | [#395](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) |
| 89 | max-absnorm mini dcnn | EOG / Raster / max_abs | 0.4369 | 0.2901 | 0.8941 | [#226](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_raster_max_abs.csv) |
| 90 | max-absnorm mini dcnn | EOG / Raster / max_abs | 0.4369 | 0.2901 | 0.8941 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 91 | max-absnorm mini dcnn | EOG / Raster | 0.4369 | 0.2901 | 0.8941 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 92 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Square Spiral / noisy_std | 0.4536 | 0.3011 | 0.8883 | [#253](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_square_spiral_final_v5.csv) |
| 93 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Square Spiral / noisy_std | 0.4536 | 0.3011 | 0.8883 | [#267](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) |
| 94 | mini_dncnn_dualpath_6mappings_v5_final | EOG / Square Spiral | 0.4536 | 0.3011 | 0.8883 | [#268](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) |
| 95 | kaggle_pure_image_base256 | EOG / UNET | 0.4560 | 0.3169 | 0.8849 | [#170](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_unet_base256.csv) |
| 96 | kaggle_pure_image_base256 | EOG / UNET | 0.4560 | 0.3169 | 0.8849 | [#177](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) |
| 97 | kaggle_pure_image_base256 | EOG / UNET | 0.4560 | 0.3169 | 0.8849 | [#178](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) |
| 98 | kaggle_mini_dncnn | EOG / Morton / Z-Order RGBA PNG | 0.4563 | 0.3226 | 0.8854 | [#66](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_eog_mini_dncnn_morton.csv) |
| 99 | kaggle_mini_dncnn | EOG / Morton / Z-Order RGBA PNG | 0.4563 | 0.3226 | 0.8854 | [#69](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) |
| 100 | kaggle_mini_dncnn | EOG (100 Epoch) / Morton / Z-Order RGBA PNG | 0.4563 | 0.3226 | 0.8854 | [#70](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) |
| 101 | latex_eeg_mapping_paper | EOG / Morton / Z-Order RGBA PNG | 0.4563 | 0.3226 | 0.8854 | [#204](draft/latex_eeg_mapping_paper/data/03_eog.csv) |
| 102 | latex_eeg_mapping_paper | EOG (100 Epoch) / Morton / Z-Order RGBA PNG | 0.4563 | 0.3226 | 0.8854 | [#205](draft/latex_eeg_mapping_paper/data/03_summary.csv) |
| 103 | new_1 | EOG / Square Spiral / noisy_std | 0.4621 | 0.3077 | 0.8855 | [#279](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_square_spiral_topo_v4.csv) |
| 104 | new_1 | EOG / Square Spiral / noisy_std | 0.4621 | 0.3077 | 0.8855 | [#293](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) |
| 105 | new_1 | EOG / Square Spiral | 0.4621 | 0.3077 | 0.8855 | [#294](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) |
| 106 | kaggle_dosen_pipeline_cae | EOG / square_spiral | 0.4624 | 0.3333 | 0.8842 | [#328](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_eog_dosen_cae.csv) |
| 107 | kaggle_dosen_pipeline_cae | EOG / square_spiral | 0.4624 | 0.3333 | 0.8842 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 108 | kaggle_dosen_pipeline_cae | EOG / square_spiral | 0.4624 | 0.3333 | 0.8842 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 109 | kaggle_dosen_pipeline_cae | EOG / square_spiral | 0.4624 | 0.3333 | 0.8842 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 110 | max-absnorm mini dcnn | EOG / Morton / Z-Order / max_abs | 0.4734 | 0.3243 | 0.8781 | [#225](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_morton_max_abs.csv) |
| 111 | max-absnorm mini dcnn | EOG / Morton / Z-Order / max_abs | 0.4734 | 0.3243 | 0.8781 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 112 | max-absnorm mini dcnn | EOG / Morton / Z-Order | 0.4734 | 0.3243 | 0.8781 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 113 | kaggle_mini_dncnn | EOG | 0.4739 | 0.3369 | 0.8767 | [#90](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) |
| 114 | kaggle_mini_dncnn | EOG | 0.4739 | 0.3369 | 0.8767 | [#93](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) |
| 115 | kaggle_mini_dncnn | EOG (100 Epoch) | 0.4739 | 0.3369 | 0.8767 | [#94](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) |
| 116 | kaggle_mini_dncnn | EOG | 0.4743 | 0.3428 | 0.8766 | [#54](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) |
| 117 | kaggle_mini_dncnn | EOG | 0.4743 | 0.3428 | 0.8766 | [#57](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) |
| 118 | kaggle_mini_dncnn | EOG (100 Epoch) | 0.4743 | 0.3428 | 0.8766 | [#58](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) |
| 119 | kaggle_iso_unet | EOG / raster | 0.4779 | 0.3300 | 0.8703 | [#351](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_eog_iso_unet.csv) |
| 120 | kaggle_iso_unet | EOG / raster | 0.4779 | 0.3300 | 0.8703 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 121 | kaggle_iso_unet | EOG / raster | 0.4779 | 0.3300 | 0.8703 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 122 | kaggle_mini_dncnn_normalization_ablation | eog_hilbert_none | 0.4782 | 0.3494 | 0.8743 | [#152](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_none/test_by_snr.csv) |
| 123 | kaggle_mini_dncnn_2d_image | EOG | 0.4783 | 0.3385 | 0.8746 | [#104](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) |
| 124 | kaggle_mini_dncnn_2d_image | EOG | 0.4783 | 0.3385 | 0.8746 | [#107](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) |
| 125 | kaggle_mini_dncnn_2d_image | EOG (100 Epoch) | 0.4783 | 0.3385 | 0.8746 | [#108](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) |
| 126 | latex_eeg_mapping_paper | EOG | 0.4783 | 0.3385 | 0.8746 | [#198](draft/latex_eeg_mapping_paper/data/01_eog.csv) |
| 127 | latex_eeg_mapping_paper | EOG (100 Epoch) | 0.4783 | 0.3385 | 0.8746 | [#199](draft/latex_eeg_mapping_paper/data/01_summary.csv) |
| 128 | kaggle_mini_dncnn_normalization_ablation | eog_hilbert_zscore | 0.4788 | 0.3398 | 0.8742 | [#156](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_zscore/test_by_snr.csv) |
| 129 | kaggle_mini_dncnn_normalization_ablation | eog_hilbert_robust | 0.4809 | 0.3446 | 0.8727 | [#154](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_robust/test_by_snr.csv) |
| 130 | max-absnorm mini dcnn | EOG / Vogel / Golden Spiral / max_abs | 0.4857 | 0.3343 | 0.8707 | [#228](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_vogel_spiral_max_abs.csv) |
| 131 | max-absnorm mini dcnn | EOG / Vogel / Golden Spiral / max_abs | 0.4857 | 0.3343 | 0.8707 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 132 | max-absnorm mini dcnn | EOG / Vogel / Golden Spiral | 0.4857 | 0.3343 | 0.8707 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 133 | max-absnorm mini dcnn | EOG / Fermat Spiral / max_abs | 0.4860 | 0.3341 | 0.8707 | [#223](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_fermat_spiral_max_abs.csv) |
| 134 | max-absnorm mini dcnn | EOG / Fermat Spiral / max_abs | 0.4860 | 0.3341 | 0.8707 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 135 | max-absnorm mini dcnn | EOG / Fermat Spiral | 0.4860 | 0.3341 | 0.8707 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 136 | kaggle_mini_dncnn | mini_dncnn_outputs | 0.4898 | 0.3409 | 0.8672 | [#101](draft/kaggle_mini_dncnn/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) |
| 137 | kaggle_plain_2d_cnn | plain_cnn_outputs | 0.4900 | 0.3424 | 0.8673 | [#164](draft/kaggle_plain_2d_cnn/plain_cnn_outputs/hasil_test_eog_plain_2d_cnn.csv) |
| 138 | kaggle_mini_dncnn | EOG / Square Spiral RGBA PNG | 0.4908 | 0.3378 | 0.8647 | [#60](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_eog_mini_dncnn_square_spiral.csv) |
| 139 | kaggle_mini_dncnn | EOG / Square Spiral RGBA PNG | 0.4908 | 0.3378 | 0.8647 | [#63](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) |
| 140 | kaggle_mini_dncnn | EOG (100 Epoch) / Square Spiral RGBA PNG | 0.4908 | 0.3378 | 0.8647 | [#64](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) |
| 141 | latex_eeg_mapping_paper | EOG / Square Spiral RGBA PNG | 0.4908 | 0.3378 | 0.8647 | [#201](draft/latex_eeg_mapping_paper/data/02_eog.csv) |
| 142 | latex_eeg_mapping_paper | EOG (100 Epoch) / Square Spiral RGBA PNG | 0.4908 | 0.3378 | 0.8647 | [#202](draft/latex_eeg_mapping_paper/data/02_summary.csv) |
| 143 | max-absnorm mini dcnn | EOG / Hilbert / max_abs | 0.4921 | 0.3384 | 0.8681 | [#224](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_hilbert_max_abs.csv) |
| 144 | max-absnorm mini dcnn | EOG / Hilbert / max_abs | 0.4921 | 0.3384 | 0.8681 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 145 | max-absnorm mini dcnn | EOG / Hilbert | 0.4921 | 0.3384 | 0.8681 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 146 | kaggle_dosen_pipeline_cae | EOG / fermat | 0.4953 | 0.3526 | 0.8656 | [#322](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_eog_dosen_cae.csv) |
| 147 | kaggle_dosen_pipeline_cae | EOG / fermat | 0.4953 | 0.3526 | 0.8656 | [#341](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) |
| 148 | kaggle_dosen_pipeline_cae | EOG / fermat | 0.4953 | 0.3526 | 0.8656 | [#342](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) |
| 149 | kaggle_dosen_pipeline_cae | EOG / fermat | 0.4953 | 0.3526 | 0.8656 | [#343](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) |
| 150 | kaggle_base256_rgba_dncnn | EOG | 0.4961 | 0.3512 | 0.8643 | [#32](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_eog_base256_rgba_dncnn.csv) |
| 151 | kaggle_base256_rgba_dncnn | EOG | 0.4961 | 0.3512 | 0.8643 | [#35](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/rekap_hasil_100ep_base256_rgba_eog_emg.csv) |
| 152 | kaggle_base256_rgba_dncnn | EOG (Base-256 RGBA 4->4) | 0.4961 | 0.3512 | 0.8643 | [#36](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) |
| 153 | kaggle_pure_image_base256 | EOG / CAE | 0.4984 | 0.3531 | 0.8635 | [#168](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_cae_base256.csv) |
| 154 | kaggle_pure_image_base256 | EOG / CAE | 0.4984 | 0.3531 | 0.8635 | [#177](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) |
| 155 | kaggle_pure_image_base256 | EOG / CAE | 0.4984 | 0.3531 | 0.8635 | [#178](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) |
| 156 | kaggle_mini_dncnn | EOG / Vogel / Golden Spiral RGBA PNG | 0.5034 | 0.3503 | 0.8578 | [#84](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_eog_mini_dncnn_vogel_spiral.csv) |
| 157 | kaggle_mini_dncnn | EOG / Vogel / Golden Spiral RGBA PNG | 0.5034 | 0.3503 | 0.8578 | [#87](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) |
| 158 | kaggle_mini_dncnn | EOG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 0.5034 | 0.3503 | 0.8578 | [#88](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) |
| 159 | latex_eeg_mapping_paper | EOG / Vogel / Golden Spiral RGBA PNG | 0.5034 | 0.3503 | 0.8578 | [#213](draft/latex_eeg_mapping_paper/data/06_eog.csv) |
| 160 | latex_eeg_mapping_paper | EOG (100 Epoch) / Vogel / Golden Spiral RGBA PNG | 0.5034 | 0.3503 | 0.8578 | [#214](draft/latex_eeg_mapping_paper/data/06_summary.csv) |
| 161 | max-absnorm mini dcnn | EOG / Square Spiral / max_abs | 0.5050 | 0.3397 | 0.8603 | [#227](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_square_spiral_max_abs.csv) |
| 162 | max-absnorm mini dcnn | EOG / Square Spiral / max_abs | 0.5050 | 0.3397 | 0.8603 | [#241](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) |
| 163 | max-absnorm mini dcnn | EOG / Square Spiral | 0.5050 | 0.3397 | 0.8603 | [#242](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) |
| 164 | kaggle_pure_image_base256 | EOG / DNCNN | 0.5595 | 0.3919 | 0.8255 | [#169](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_dncnn_base256.csv) |
| 165 | kaggle_pure_image_base256 | EOG / DNCNN | 0.5595 | 0.3919 | 0.8255 | [#177](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) |
| 166 | kaggle_pure_image_base256 | EOG / DNCNN | 0.5595 | 0.3919 | 0.8255 | [#178](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) |
| 167 | kaggle_mini_dncnn | EOG / Fermat Spiral RGBA PNG | 0.5718 | 0.4115 | 0.8137 | [#78](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_eog_mini_dncnn_fermat_spiral.csv) |
| 168 | kaggle_mini_dncnn | EOG / Fermat Spiral RGBA PNG | 0.5718 | 0.4115 | 0.8137 | [#81](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) |
| 169 | kaggle_mini_dncnn | EOG (100 Epoch) / Fermat Spiral RGBA PNG | 0.5718 | 0.4115 | 0.8137 | [#82](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) |
| 170 | latex_eeg_mapping_paper | EOG / Fermat Spiral RGBA PNG | 0.5718 | 0.4115 | 0.8137 | [#210](draft/latex_eeg_mapping_paper/data/05_eog.csv) |
| 171 | latex_eeg_mapping_paper | EOG (100 Epoch) / Fermat Spiral RGBA PNG | 0.5718 | 0.4115 | 0.8137 | [#211](draft/latex_eeg_mapping_paper/data/05_summary.csv) |
| 172 | kaggle_iso_unet | EOG / morton | 0.5725 | 0.3954 | 0.8152 | [#349](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_eog_iso_unet.csv) |
| 173 | kaggle_iso_unet | EOG / morton | 0.5725 | 0.3954 | 0.8152 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 174 | kaggle_iso_unet | EOG / morton | 0.5725 | 0.3954 | 0.8152 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 175 | kaggle_iso_unet | EOG / hilbert | 0.5799 | 0.4062 | 0.8116 | [#347](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_eog_iso_unet.csv) |
| 176 | kaggle_iso_unet | EOG / hilbert | 0.5799 | 0.4062 | 0.8116 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 177 | kaggle_iso_unet | EOG / hilbert | 0.5799 | 0.4062 | 0.8116 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 178 | kaggle_byteclf_unet | EOG | 0.6623 | 0.4523 | 0.7575 | [#45](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet.csv) |
| 179 | kaggle_byteclf_unet | EOG | 0.6623 | 0.4523 | 0.7575 | [#46](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet_valid_only.csv) |
| 180 | kaggle_byteclf_unet | EOG | 0.6623 | 0.4523 | 0.7575 | [#48](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/ringkasan_eog_byteclf_unet.csv) |
| 181 | kaggle_iso_unet | EOG / fermat | 0.7037 | 0.5616 | 0.7149 | [#345](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_eog_iso_unet.csv) |
| 182 | kaggle_iso_unet | EOG / fermat | 0.7037 | 0.5616 | 0.7149 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 183 | kaggle_iso_unet | EOG / fermat | 0.7037 | 0.5616 | 0.7149 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 184 | kaggle_iso_unet | EOG / vogel | 0.7838 | 0.5696 | 0.6558 | [#355](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_eog_iso_unet.csv) |
| 185 | kaggle_iso_unet | EOG / vogel | 0.7838 | 0.5696 | 0.6558 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 186 | kaggle_iso_unet | EOG / vogel | 0.7838 | 0.5696 | 0.6558 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 187 | kaggle_byteclf_cae | EOG | 0.8340 | 0.5232 | 0.5910 | [#41](draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae.csv) |
| 188 | kaggle_byteclf_cae | EOG | 0.8340 | 0.5232 | 0.5910 | [#42](draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae_valid_only.csv) |
| 189 | kaggle_byteclf_cae | EOG | 0.8340 | 0.5232 | 0.5910 | [#44](draft/kaggle_byteclf_cae/byteclf_cae_outputs/ringkasan_eog_byteclf_cae.csv) |
| 190 | kaggle_iso_unet | EOG / square_spiral | 1.1695 | 0.8843 | 0.5803 | [#353](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_eog_iso_unet.csv) |
| 191 | kaggle_iso_unet | EOG / square_spiral | 1.1695 | 0.8843 | 0.5803 | [#368](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) |
| 192 | kaggle_iso_unet | EOG / square_spiral | 1.1695 | 0.8843 | 0.5803 | [#369](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) |
| 193 | kaggle_bitflip_rgba_dncnn | EOG | 4723989563890269877199933087416320.0000 | 4733206557417318777794092538527744.0000 | 0.1124 | [#37](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_dncnn.csv) |
| 194 | kaggle_bitflip_rgba_dncnn | EOG | 4723989563890269877199933087416320.0000 | 4733206557417319354254844841951232.0000 | 0.1124 | [#40](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/ringkasan_eog_bitflip_dncnn.csv) |
| 195 | kaggle_bitflip_rgba_dncnn | EOG | 4728249377921781143531960060084224.0000 | 4737474682845519871805282557362176.0000 | 0.1124 | [#38](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_valid_only.csv) |

## Inventaris semua CSV

Nomor sumber merujuk pada snapshot ini. Tautan membuka lokasi asli, termasuk salinan.

| No. | CSV sumber | Baris data | Peran | Duplikat byte |
|---:|---|---:|---|---|
| 1 | [eegdenoisenet_paper_baselines_per_snr.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | 80 | uji per SNR | — |
| 2 | [eegdenoisenet_paper_baselines_summary.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | 8 | ringkasan/komparasi | — |
| 3 | [emg_complexcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_complexcnn_run1_history.csv) | 10 | history/validasi | — |
| 4 | [emg_fcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_fcnn_run1_history.csv) | 60 | history/validasi | — |
| 5 | [emg_lstm_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_lstm_run1_history.csv) | 60 | history/validasi | — |
| 6 | [emg_simplecnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/emg_simplecnn_run1_history.csv) | 10 | history/validasi | — |
| 7 | [eog_complexcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_complexcnn_run1_history.csv) | 40 | history/validasi | — |
| 8 | [eog_fcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_fcnn_run1_history.csv) | 60 | history/validasi | — |
| 9 | [eog_lstm_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_lstm_run1_history.csv) | 100 | history/validasi | — |
| 10 | [eog_simplecnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines/eog_simplecnn_run1_history.csv) | 40 | history/validasi | — |
| 11 | [eegdenoisenet_paper_baselines_per_snr.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | 80 | uji per SNR | sama dengan #1 |
| 12 | [eegdenoisenet_paper_baselines_summary.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | 8 | ringkasan/komparasi | sama dengan #2 |
| 13 | [emg_complexcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_complexcnn_run1_history.csv) | 10 | history/validasi | sama dengan #3 |
| 14 | [emg_fcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #4 |
| 15 | [emg_lstm_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_lstm_run1_history.csv) | 60 | history/validasi | sama dengan #5 |
| 16 | [emg_simplecnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/emg_simplecnn_run1_history.csv) | 10 | history/validasi | sama dengan #6 |
| 17 | [eog_complexcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_complexcnn_run1_history.csv) | 40 | history/validasi | sama dengan #7 |
| 18 | [eog_fcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #8 |
| 19 | [eog_lstm_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_lstm_run1_history.csv) | 100 | history/validasi | sama dengan #9 |
| 20 | [eog_simplecnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/_output_refresh/eegdenoisenet_paper_baselines/eog_simplecnn_run1_history.csv) | 40 | history/validasi | sama dengan #10 |
| 21 | [eegdenoisenet_paper_baselines_per_snr.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_per_snr.csv) | 80 | uji per SNR | sama dengan #1 |
| 22 | [eegdenoisenet_paper_baselines_summary.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eegdenoisenet_paper_baselines_summary.csv) | 8 | ringkasan/komparasi | sama dengan #2 |
| 23 | [emg_complexcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_complexcnn_run1_history.csv) | 10 | history/validasi | sama dengan #3 |
| 24 | [emg_fcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #4 |
| 25 | [emg_lstm_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_lstm_run1_history.csv) | 60 | history/validasi | sama dengan #5 |
| 26 | [emg_simplecnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/emg_simplecnn_run1_history.csv) | 10 | history/validasi | sama dengan #6 |
| 27 | [eog_complexcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_complexcnn_run1_history.csv) | 40 | history/validasi | sama dengan #7 |
| 28 | [eog_fcnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_fcnn_run1_history.csv) | 60 | history/validasi | sama dengan #8 |
| 29 | [eog_lstm_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_lstm_run1_history.csv) | 100 | history/validasi | sama dengan #9 |
| 30 | [eog_simplecnn_run1_history.csv](draft/eegdenoisenet_paper_baselines/kaggle_pull/eegdenoisenet_paper_baselines/eog_simplecnn_run1_history.csv) | 40 | history/validasi | sama dengan #10 |
| 31 | [hasil_test_emg_base256_rgba_dncnn.csv](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_emg_base256_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 32 | [hasil_test_eog_base256_rgba_dncnn.csv](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/hasil_test_eog_base256_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 33 | [history_emg_base256_rgba_dncnn_100ep.csv](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/history_emg_base256_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 34 | [history_eog_base256_rgba_dncnn_100ep.csv](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/history_eog_base256_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 35 | [rekap_hasil_100ep_base256_rgba_eog_emg.csv](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/rekap_hasil_100ep_base256_rgba_eog_emg.csv) | 20 | uji per SNR | — |
| 36 | [ringkasan_rata_rata_base256_rgba_100ep.csv](draft/kaggle_base256_rgba_dncnn/kaggle_100ep_results/base256_rgba_dncnn_outputs/ringkasan_rata_rata_base256_rgba_100ep.csv) | 2 | ringkasan/komparasi | — |
| 37 | [hasil_test_eog_bitflip_dncnn.csv](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_dncnn.csv) | 10 | uji per SNR | — |
| 38 | [hasil_test_eog_bitflip_valid_only.csv](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/hasil_test_eog_bitflip_valid_only.csv) | 10 | uji per SNR | — |
| 39 | [history_eog_bitflip_dncnn.csv](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/history_eog_bitflip_dncnn.csv) | 100 | history/validasi | — |
| 40 | [ringkasan_eog_bitflip_dncnn.csv](draft/kaggle_bitflip_rgba_dncnn/kaggle_100ep_results/bitflip_rgba_dncnn_outputs/ringkasan_eog_bitflip_dncnn.csv) | 1 | ringkasan/komparasi | — |
| 41 | [hasil_test_eog_byteclf_cae.csv](draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae.csv) | 10 | uji per SNR | — |
| 42 | [hasil_test_eog_byteclf_cae_valid_only.csv](draft/kaggle_byteclf_cae/byteclf_cae_outputs/hasil_test_eog_byteclf_cae_valid_only.csv) | 10 | uji per SNR | — |
| 43 | [history_eog_byteclf_cae.csv](draft/kaggle_byteclf_cae/byteclf_cae_outputs/history_eog_byteclf_cae.csv) | 5 | history/validasi | — |
| 44 | [ringkasan_eog_byteclf_cae.csv](draft/kaggle_byteclf_cae/byteclf_cae_outputs/ringkasan_eog_byteclf_cae.csv) | 1 | ringkasan/komparasi | — |
| 45 | [hasil_test_eog_byteclf_unet.csv](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet.csv) | 10 | uji per SNR | — |
| 46 | [hasil_test_eog_byteclf_unet_valid_only.csv](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/hasil_test_eog_byteclf_unet_valid_only.csv) | 10 | uji per SNR | — |
| 47 | [history_eog_byteclf_unet.csv](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/history_eog_byteclf_unet.csv) | 100 | history/validasi | — |
| 48 | [ringkasan_eog_byteclf_unet.csv](draft/kaggle_byteclf_unet/kaggle_100ep_results/byteclf_outputs/ringkasan_eog_byteclf_unet.csv) | 1 | ringkasan/komparasi | — |
| 49 | [hasil_test_emg_byteclf_unet.csv](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet.csv) | 10 | uji per SNR | — |
| 50 | [hasil_test_emg_byteclf_unet_valid_only.csv](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/hasil_test_emg_byteclf_unet_valid_only.csv) | 10 | uji per SNR | — |
| 51 | [history_emg_byteclf_unet.csv](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/history_emg_byteclf_unet.csv) | 100 | history/validasi | — |
| 52 | [ringkasan_emg_byteclf_unet.csv](draft/kaggle_byteclf_unet_emg/kaggle_100ep_results/byteclf_outputs/ringkasan_emg_byteclf_unet.csv) | 1 | ringkasan/komparasi | — |
| 53 | [hasil_test_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | — |
| 54 | [hasil_test_eog_mini_dncnn.csv](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 55 | [history_emg_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 56 | [history_eog_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 57 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | — |
| 58 | [ringkasan_rata_rata_eog_emg_100ep.csv](draft/kaggle_mini_dncnn/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | — |
| 59 | [hasil_test_emg_mini_dncnn_square_spiral.csv](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_emg_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | — |
| 60 | [hasil_test_eog_mini_dncnn_square_spiral.csv](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_eog_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | — |
| 61 | [history_emg_mini_dncnn_square_spiral_100ep.csv](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_emg_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | — |
| 62 | [history_eog_mini_dncnn_square_spiral_100ep.csv](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_eog_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | — |
| 63 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) | 20 | uji per SNR | — |
| 64 | [ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv](draft/kaggle_mini_dncnn/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) | 2 | ringkasan/komparasi | — |
| 65 | [hasil_test_emg_mini_dncnn_morton.csv](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_emg_mini_dncnn_morton.csv) | 10 | uji per SNR | — |
| 66 | [hasil_test_eog_mini_dncnn_morton.csv](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_eog_mini_dncnn_morton.csv) | 10 | uji per SNR | — |
| 67 | [history_emg_mini_dncnn_morton_100ep.csv](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_emg_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | — |
| 68 | [history_eog_mini_dncnn_morton_100ep.csv](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_eog_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | — |
| 69 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) | 20 | uji per SNR | — |
| 70 | [ringkasan_rata_rata_eog_emg_100ep_morton.csv](draft/kaggle_mini_dncnn/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) | 2 | ringkasan/komparasi | — |
| 71 | [hasil_test_emg_mini_dncnn_raster.csv](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_emg_mini_dncnn_raster.csv) | 10 | uji per SNR | — |
| 72 | [hasil_test_eog_mini_dncnn_raster.csv](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_eog_mini_dncnn_raster.csv) | 10 | uji per SNR | — |
| 73 | [history_emg_mini_dncnn_raster_100ep.csv](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_emg_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | — |
| 74 | [history_eog_mini_dncnn_raster_100ep.csv](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_eog_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | — |
| 75 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) | 20 | uji per SNR | — |
| 76 | [ringkasan_rata_rata_eog_emg_100ep_raster.csv](draft/kaggle_mini_dncnn/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) | 2 | ringkasan/komparasi | — |
| 77 | [hasil_test_emg_mini_dncnn_fermat_spiral.csv](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_emg_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | — |
| 78 | [hasil_test_eog_mini_dncnn_fermat_spiral.csv](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_eog_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | — |
| 79 | [history_emg_mini_dncnn_fermat_spiral_100ep.csv](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_emg_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | — |
| 80 | [history_eog_mini_dncnn_fermat_spiral_100ep.csv](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_eog_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | — |
| 81 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) | 20 | uji per SNR | — |
| 82 | [ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv](draft/kaggle_mini_dncnn/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) | 2 | ringkasan/komparasi | — |
| 83 | [hasil_test_emg_mini_dncnn_vogel_spiral.csv](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_emg_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | — |
| 84 | [hasil_test_eog_mini_dncnn_vogel_spiral.csv](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_eog_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | — |
| 85 | [history_emg_mini_dncnn_vogel_spiral_100ep.csv](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_emg_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | — |
| 86 | [history_eog_mini_dncnn_vogel_spiral_100ep.csv](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_eog_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | — |
| 87 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) | 20 | uji per SNR | — |
| 88 | [ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv](draft/kaggle_mini_dncnn/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) | 2 | ringkasan/komparasi | — |
| 89 | [hasil_test_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | — |
| 90 | [hasil_test_eog_mini_dncnn.csv](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 91 | [history_emg_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 92 | [history_eog_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 93 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | — |
| 94 | [ringkasan_rata_rata_eog_emg_100ep.csv](draft/kaggle_mini_dncnn/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | — |
| 95 | [hasil_test_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | sama dengan #53 |
| 96 | [hasil_test_eog_mini_dncnn.csv](draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | sama dengan #54 |
| 97 | [history_emg_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #55 |
| 98 | [history_eog_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #56 |
| 99 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | sama dengan #57 |
| 100 | [ringkasan_rata_rata_eog_emg_100ep.csv](draft/kaggle_mini_dncnn/kaggle_100ep_rgba_png_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | sama dengan #58 |
| 101 | [hasil_test_eog_mini_dncnn.csv](draft/kaggle_mini_dncnn/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 102 | [perbandingan_plain_cnn_vs_mini_dncnn.csv](draft/kaggle_mini_dncnn/mini_dncnn_outputs/perbandingan_plain_cnn_vs_mini_dncnn.csv) | 10 | uji per SNR | — |
| 103 | [hasil_test_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_emg_mini_dncnn.csv) | 10 | uji per SNR | — |
| 104 | [hasil_test_eog_mini_dncnn.csv](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/hasil_test_eog_mini_dncnn.csv) | 10 | uji per SNR | — |
| 105 | [history_emg_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_emg_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 106 | [history_eog_mini_dncnn_100ep.csv](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/history_eog_mini_dncnn_100ep.csv) | 100 | history/validasi | — |
| 107 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn.csv) | 20 | uji per SNR | — |
| 108 | [ringkasan_rata_rata_eog_emg_100ep.csv](draft/kaggle_mini_dncnn_2d_image/01_hilbert_rgba_png/kaggle_100ep_results/mini_dncnn_outputs/ringkasan_rata_rata_eog_emg_100ep.csv) | 2 | ringkasan/komparasi | — |
| 109 | [hasil_test_emg_mini_dncnn_square_spiral.csv](draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_emg_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | sama dengan #59 |
| 110 | [hasil_test_eog_mini_dncnn_square_spiral.csv](draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/hasil_test_eog_mini_dncnn_square_spiral.csv) | 10 | uji per SNR | sama dengan #60 |
| 111 | [history_emg_mini_dncnn_square_spiral_100ep.csv](draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_emg_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | sama dengan #61 |
| 112 | [history_eog_mini_dncnn_square_spiral_100ep.csv](draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/history_eog_mini_dncnn_square_spiral_100ep.csv) | 100 | history/validasi | sama dengan #62 |
| 113 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv](draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_square_spiral.csv) | 20 | uji per SNR | sama dengan #63 |
| 114 | [ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv](draft/kaggle_mini_dncnn_2d_image/02_square_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_square_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_square_spiral.csv) | 2 | ringkasan/komparasi | sama dengan #64 |
| 115 | [hasil_test_emg_mini_dncnn_morton.csv](draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_emg_mini_dncnn_morton.csv) | 10 | uji per SNR | sama dengan #65 |
| 116 | [hasil_test_eog_mini_dncnn_morton.csv](draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/hasil_test_eog_mini_dncnn_morton.csv) | 10 | uji per SNR | sama dengan #66 |
| 117 | [history_emg_mini_dncnn_morton_100ep.csv](draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_emg_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | sama dengan #67 |
| 118 | [history_eog_mini_dncnn_morton_100ep.csv](draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/history_eog_mini_dncnn_morton_100ep.csv) | 100 | history/validasi | sama dengan #68 |
| 119 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv](draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_morton.csv) | 20 | uji per SNR | sama dengan #69 |
| 120 | [ringkasan_rata_rata_eog_emg_100ep_morton.csv](draft/kaggle_mini_dncnn_2d_image/03_morton_z_order_rgba_png/kaggle_100ep_results/mini_dncnn_morton_outputs/ringkasan_rata_rata_eog_emg_100ep_morton.csv) | 2 | ringkasan/komparasi | sama dengan #70 |
| 121 | [hasil_test_emg_mini_dncnn_raster.csv](draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_emg_mini_dncnn_raster.csv) | 10 | uji per SNR | sama dengan #71 |
| 122 | [hasil_test_eog_mini_dncnn_raster.csv](draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/hasil_test_eog_mini_dncnn_raster.csv) | 10 | uji per SNR | sama dengan #72 |
| 123 | [history_emg_mini_dncnn_raster_100ep.csv](draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_emg_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | sama dengan #73 |
| 124 | [history_eog_mini_dncnn_raster_100ep.csv](draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/history_eog_mini_dncnn_raster_100ep.csv) | 100 | history/validasi | sama dengan #74 |
| 125 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv](draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_raster.csv) | 20 | uji per SNR | sama dengan #75 |
| 126 | [ringkasan_rata_rata_eog_emg_100ep_raster.csv](draft/kaggle_mini_dncnn_2d_image/04_raster_rgba_png/kaggle_100ep_results/mini_dncnn_raster_outputs/ringkasan_rata_rata_eog_emg_100ep_raster.csv) | 2 | ringkasan/komparasi | sama dengan #76 |
| 127 | [hasil_test_emg_mini_dncnn_fermat_spiral.csv](draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_emg_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | sama dengan #77 |
| 128 | [hasil_test_eog_mini_dncnn_fermat_spiral.csv](draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/hasil_test_eog_mini_dncnn_fermat_spiral.csv) | 10 | uji per SNR | sama dengan #78 |
| 129 | [history_emg_mini_dncnn_fermat_spiral_100ep.csv](draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_emg_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | sama dengan #79 |
| 130 | [history_eog_mini_dncnn_fermat_spiral_100ep.csv](draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/history_eog_mini_dncnn_fermat_spiral_100ep.csv) | 100 | history/validasi | sama dengan #80 |
| 131 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv](draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_fermat_spiral.csv) | 20 | uji per SNR | sama dengan #81 |
| 132 | [ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv](draft/kaggle_mini_dncnn_2d_image/05_fermat_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_fermat_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_fermat_spiral.csv) | 2 | ringkasan/komparasi | sama dengan #82 |
| 133 | [hasil_test_emg_mini_dncnn_vogel_spiral.csv](draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_emg_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | sama dengan #83 |
| 134 | [hasil_test_eog_mini_dncnn_vogel_spiral.csv](draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/hasil_test_eog_mini_dncnn_vogel_spiral.csv) | 10 | uji per SNR | sama dengan #84 |
| 135 | [history_emg_mini_dncnn_vogel_spiral_100ep.csv](draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_emg_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | sama dengan #85 |
| 136 | [history_eog_mini_dncnn_vogel_spiral_100ep.csv](draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/history_eog_mini_dncnn_vogel_spiral_100ep.csv) | 100 | history/validasi | sama dengan #86 |
| 137 | [rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv](draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/rekap_hasil_100ep_eog_dan_emg_mini_dncnn_vogel_spiral.csv) | 20 | uji per SNR | sama dengan #87 |
| 138 | [ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv](draft/kaggle_mini_dncnn_2d_image/06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/mini_dncnn_vogel_spiral_outputs/ringkasan_rata_rata_eog_emg_100ep_vogel_spiral.csv) | 2 | ringkasan/komparasi | sama dengan #88 |
| 139 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_none/history.csv) | 100 | history/validasi | — |
| 140 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 141 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_robust/history.csv) | 100 | history/validasi | — |
| 142 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 143 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_zscore/history.csv) | 100 | history/validasi | — |
| 144 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_hilbert_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 145 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_none/history.csv) | 100 | history/validasi | — |
| 146 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 147 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_robust/history.csv) | 100 | history/validasi | — |
| 148 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 149 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_zscore/history.csv) | 100 | history/validasi | — |
| 150 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/emg_raster_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 151 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_none/history.csv) | 100 | history/validasi | — |
| 152 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 153 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_robust/history.csv) | 100 | history/validasi | — |
| 154 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 155 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_zscore/history.csv) | 100 | history/validasi | — |
| 156 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_hilbert_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 157 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_none/history.csv) | 100 | history/validasi | — |
| 158 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_none/test_by_snr.csv) | 10 | uji per SNR | — |
| 159 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_robust/history.csv) | 100 | history/validasi | — |
| 160 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_robust/test_by_snr.csv) | 10 | uji per SNR | — |
| 161 | [history.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_zscore/history.csv) | 100 | history/validasi | — |
| 162 | [test_by_snr.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/eog_raster_zscore/test_by_snr.csv) | 10 | uji per SNR | — |
| 163 | [validation_runs.csv](draft/kaggle_mini_dncnn_normalization_ablation/kaggle_download/outputs/normalization_ablation_outputs/validation_runs.csv) | 12 | ringkasan/komparasi | — |
| 164 | [hasil_test_eog_plain_2d_cnn.csv](draft/kaggle_plain_2d_cnn/plain_cnn_outputs/hasil_test_eog_plain_2d_cnn.csv) | 10 | uji per SNR | — |
| 165 | [hasil_test_emg_cae_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_cae_base256.csv) | 10 | uji per SNR | — |
| 166 | [hasil_test_emg_dncnn_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_dncnn_base256.csv) | 10 | uji per SNR | — |
| 167 | [hasil_test_emg_unet_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_emg_unet_base256.csv) | 10 | uji per SNR | — |
| 168 | [hasil_test_eog_cae_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_cae_base256.csv) | 10 | uji per SNR | — |
| 169 | [hasil_test_eog_dncnn_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_dncnn_base256.csv) | 10 | uji per SNR | — |
| 170 | [hasil_test_eog_unet_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/hasil_test_eog_unet_base256.csv) | 10 | uji per SNR | — |
| 171 | [history_emg_cae_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_emg_cae_base256.csv) | 5 | history/validasi | — |
| 172 | [history_emg_dncnn_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_emg_dncnn_base256.csv) | 5 | history/validasi | — |
| 173 | [history_emg_unet_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_emg_unet_base256.csv) | 5 | history/validasi | — |
| 174 | [history_eog_cae_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_eog_cae_base256.csv) | 5 | history/validasi | — |
| 175 | [history_eog_dncnn_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_eog_dncnn_base256.csv) | 5 | history/validasi | — |
| 176 | [history_eog_unet_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/history_eog_unet_base256.csv) | 5 | history/validasi | — |
| 177 | [rekap_semua_model_eog_emg_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/rekap_semua_model_eog_emg_base256.csv) | 60 | uji per SNR | — |
| 178 | [ringkasan_rata_rata_semua_model_base256.csv](draft/kaggle_pure_image_base256/pure_image_base256_outputs/ringkasan_rata_rata_semua_model_base256.csv) | 6 | ringkasan/komparasi | — |
| 179 | [hasil_test_emg_pure_rgba_dncnn.csv](draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/hasil_test_emg_pure_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 180 | [hasil_test_eog_pure_rgba_dncnn.csv](draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/hasil_test_eog_pure_rgba_dncnn.csv) | 10 | uji per SNR | — |
| 181 | [history_emg_pure_rgba_dncnn_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/history_emg_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 182 | [history_eog_pure_rgba_dncnn_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/history_eog_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | — |
| 183 | [rekap_hasil_100ep_pure_rgba_eog_emg.csv](draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/rekap_hasil_100ep_pure_rgba_eog_emg.csv) | 20 | uji per SNR | — |
| 184 | [ringkasan_rata_rata_pure_rgba_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_100ep_results/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv) | 2 | ringkasan/komparasi | — |
| 185 | [hasil_test_emg_pure_rgba_dncnn.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/hasil_test_emg_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #179 |
| 186 | [hasil_test_eog_pure_rgba_dncnn.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/hasil_test_eog_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #180 |
| 187 | [history_emg_pure_rgba_dncnn_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/history_emg_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #181 |
| 188 | [history_eog_pure_rgba_dncnn_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/history_eog_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #182 |
| 189 | [rekap_hasil_100ep_pure_rgba_eog_emg.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/rekap_hasil_100ep_pure_rgba_eog_emg.csv) | 20 | uji per SNR | sama dengan #183 |
| 190 | [ringkasan_rata_rata_pure_rgba_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/after_tables_pull/output/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv) | 2 | ringkasan/komparasi | sama dengan #184 |
| 191 | [hasil_test_emg_pure_rgba_dncnn.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/hasil_test_emg_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #179 |
| 192 | [hasil_test_eog_pure_rgba_dncnn.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/hasil_test_eog_pure_rgba_dncnn.csv) | 10 | uji per SNR | sama dengan #180 |
| 193 | [history_emg_pure_rgba_dncnn_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/history_emg_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #181 |
| 194 | [history_eog_pure_rgba_dncnn_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/history_eog_pure_rgba_dncnn_100ep.csv) | 100 | history/validasi | sama dengan #182 |
| 195 | [rekap_hasil_100ep_pure_rgba_eog_emg.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/rekap_hasil_100ep_pure_rgba_eog_emg.csv) | 20 | uji per SNR | sama dengan #183 |
| 196 | [ringkasan_rata_rata_pure_rgba_100ep.csv](draft/kaggle_pure_rgba_dncnn/kaggle_cli_pull/output/pure_rgba_dncnn_outputs/ringkasan_rata_rata_pure_rgba_100ep.csv) | 2 | ringkasan/komparasi | sama dengan #184 |
| 197 | [01_emg.csv](draft/latex_eeg_mapping_paper/data/01_emg.csv) | 10 | uji per SNR | — |
| 198 | [01_eog.csv](draft/latex_eeg_mapping_paper/data/01_eog.csv) | 10 | uji per SNR | — |
| 199 | [01_summary.csv](draft/latex_eeg_mapping_paper/data/01_summary.csv) | 2 | ringkasan/komparasi | — |
| 200 | [02_emg.csv](draft/latex_eeg_mapping_paper/data/02_emg.csv) | 10 | uji per SNR | — |
| 201 | [02_eog.csv](draft/latex_eeg_mapping_paper/data/02_eog.csv) | 10 | uji per SNR | — |
| 202 | [02_summary.csv](draft/latex_eeg_mapping_paper/data/02_summary.csv) | 2 | ringkasan/komparasi | — |
| 203 | [03_emg.csv](draft/latex_eeg_mapping_paper/data/03_emg.csv) | 10 | uji per SNR | — |
| 204 | [03_eog.csv](draft/latex_eeg_mapping_paper/data/03_eog.csv) | 10 | uji per SNR | — |
| 205 | [03_summary.csv](draft/latex_eeg_mapping_paper/data/03_summary.csv) | 2 | ringkasan/komparasi | — |
| 206 | [04_emg.csv](draft/latex_eeg_mapping_paper/data/04_emg.csv) | 10 | uji per SNR | — |
| 207 | [04_eog.csv](draft/latex_eeg_mapping_paper/data/04_eog.csv) | 10 | uji per SNR | — |
| 208 | [04_summary.csv](draft/latex_eeg_mapping_paper/data/04_summary.csv) | 2 | ringkasan/komparasi | — |
| 209 | [05_emg.csv](draft/latex_eeg_mapping_paper/data/05_emg.csv) | 10 | uji per SNR | — |
| 210 | [05_eog.csv](draft/latex_eeg_mapping_paper/data/05_eog.csv) | 10 | uji per SNR | — |
| 211 | [05_summary.csv](draft/latex_eeg_mapping_paper/data/05_summary.csv) | 2 | ringkasan/komparasi | — |
| 212 | [06_emg.csv](draft/latex_eeg_mapping_paper/data/06_emg.csv) | 10 | uji per SNR | — |
| 213 | [06_eog.csv](draft/latex_eeg_mapping_paper/data/06_eog.csv) | 10 | uji per SNR | — |
| 214 | [06_summary.csv](draft/latex_eeg_mapping_paper/data/06_summary.csv) | 2 | ringkasan/komparasi | — |
| 215 | [local_comparators.csv](draft/latex_eeg_mapping_paper/data/local_comparators.csv) | 6 | ringkasan/komparasi | — |
| 216 | [reference.csv](draft/latex_eeg_mapping_paper/data/reference.csv) | 8 | ringkasan/komparasi | — |
| 217 | [hasil_test_emg_fermat_spiral_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_fermat_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 218 | [hasil_test_emg_hilbert_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_hilbert_max_abs.csv) | 10 | uji per SNR | — |
| 219 | [hasil_test_emg_morton_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_morton_max_abs.csv) | 10 | uji per SNR | — |
| 220 | [hasil_test_emg_raster_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_raster_max_abs.csv) | 10 | uji per SNR | — |
| 221 | [hasil_test_emg_square_spiral_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_square_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 222 | [hasil_test_emg_vogel_spiral_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_emg_vogel_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 223 | [hasil_test_eog_fermat_spiral_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_fermat_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 224 | [hasil_test_eog_hilbert_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_hilbert_max_abs.csv) | 10 | uji per SNR | — |
| 225 | [hasil_test_eog_morton_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_morton_max_abs.csv) | 10 | uji per SNR | — |
| 226 | [hasil_test_eog_raster_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_raster_max_abs.csv) | 10 | uji per SNR | — |
| 227 | [hasil_test_eog_square_spiral_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_square_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 228 | [hasil_test_eog_vogel_spiral_max_abs.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/hasil_test_eog_vogel_spiral_max_abs.csv) | 10 | uji per SNR | — |
| 229 | [history_emg_fermat_spiral_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_fermat_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 230 | [history_emg_hilbert_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_hilbert_max_abs_100ep.csv) | 100 | history/validasi | — |
| 231 | [history_emg_morton_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_morton_max_abs_100ep.csv) | 100 | history/validasi | — |
| 232 | [history_emg_raster_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_raster_max_abs_100ep.csv) | 100 | history/validasi | — |
| 233 | [history_emg_square_spiral_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_square_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 234 | [history_emg_vogel_spiral_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_emg_vogel_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 235 | [history_eog_fermat_spiral_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_fermat_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 236 | [history_eog_hilbert_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_hilbert_max_abs_100ep.csv) | 100 | history/validasi | — |
| 237 | [history_eog_morton_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_morton_max_abs_100ep.csv) | 100 | history/validasi | — |
| 238 | [history_eog_raster_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_raster_max_abs_100ep.csv) | 100 | history/validasi | — |
| 239 | [history_eog_square_spiral_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_square_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 240 | [history_eog_vogel_spiral_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/history_eog_vogel_spiral_max_abs_100ep.csv) | 100 | history/validasi | — |
| 241 | [rekap_detail_per_snr_6_mapping_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/rekap_detail_per_snr_6_mapping_max_abs_100ep.csv) | 120 | uji per SNR | — |
| 242 | [ringkasan_6_mapping_max_abs_100ep.csv](draft/max-absnorm%20mini%20dcnn/kaggle_download/outputs/mini_dncnn_6mappings_maxabs_outputs/ringkasan_6_mapping_max_abs_100ep.csv) | 12 | ringkasan/komparasi | — |
| 243 | [hasil_test_emg_fermat_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_fermat_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 244 | [hasil_test_emg_hilbert_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_hilbert_final_v5.csv) | 10 | uji per SNR | — |
| 245 | [hasil_test_emg_morton_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_morton_final_v5.csv) | 10 | uji per SNR | — |
| 246 | [hasil_test_emg_raster_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_raster_final_v5.csv) | 10 | uji per SNR | — |
| 247 | [hasil_test_emg_square_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_square_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 248 | [hasil_test_emg_vogel_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_emg_vogel_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 249 | [hasil_test_eog_fermat_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_fermat_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 250 | [hasil_test_eog_hilbert_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_hilbert_final_v5.csv) | 10 | uji per SNR | — |
| 251 | [hasil_test_eog_morton_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_morton_final_v5.csv) | 10 | uji per SNR | — |
| 252 | [hasil_test_eog_raster_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_raster_final_v5.csv) | 10 | uji per SNR | — |
| 253 | [hasil_test_eog_square_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_square_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 254 | [hasil_test_eog_vogel_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/hasil_test_eog_vogel_spiral_final_v5.csv) | 10 | uji per SNR | — |
| 255 | [history_emg_fermat_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_fermat_spiral_final_v5.csv) | 60 | history/validasi | — |
| 256 | [history_emg_hilbert_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_hilbert_final_v5.csv) | 47 | history/validasi | — |
| 257 | [history_emg_morton_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_morton_final_v5.csv) | 33 | history/validasi | — |
| 258 | [history_emg_raster_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_raster_final_v5.csv) | 32 | history/validasi | — |
| 259 | [history_emg_square_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_square_spiral_final_v5.csv) | 32 | history/validasi | — |
| 260 | [history_emg_vogel_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_emg_vogel_spiral_final_v5.csv) | 60 | history/validasi | — |
| 261 | [history_eog_fermat_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_fermat_spiral_final_v5.csv) | 42 | history/validasi | — |
| 262 | [history_eog_hilbert_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_hilbert_final_v5.csv) | 28 | history/validasi | — |
| 263 | [history_eog_morton_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_morton_final_v5.csv) | 22 | history/validasi | — |
| 264 | [history_eog_raster_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_raster_final_v5.csv) | 23 | history/validasi | — |
| 265 | [history_eog_square_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_square_spiral_final_v5.csv) | 27 | history/validasi | — |
| 266 | [history_eog_vogel_spiral_final_v5.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/history_eog_vogel_spiral_final_v5.csv) | 40 | history/validasi | — |
| 267 | [rekap_detail_per_snr_final_v5_eog_emg.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/rekap_detail_per_snr_final_v5_eog_emg.csv) | 160 | uji per SNR | — |
| 268 | [ringkasan_final_v5_eog_emg.csv](draft/mini_dncnn_dualpath_6mappings_v5_final/outputs/mini_dncnn_final_v5_outputs/ringkasan_final_v5_eog_emg.csv) | 16 | ringkasan/komparasi | — |
| 269 | [hasil_test_emg_fermat_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_fermat_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 270 | [hasil_test_emg_hilbert_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_hilbert_topo_v4.csv) | 10 | uji per SNR | — |
| 271 | [hasil_test_emg_morton_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_morton_topo_v4.csv) | 10 | uji per SNR | — |
| 272 | [hasil_test_emg_raster_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_raster_topo_v4.csv) | 10 | uji per SNR | — |
| 273 | [hasil_test_emg_square_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_square_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 274 | [hasil_test_emg_vogel_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_emg_vogel_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 275 | [hasil_test_eog_fermat_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_fermat_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 276 | [hasil_test_eog_hilbert_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_hilbert_topo_v4.csv) | 10 | uji per SNR | — |
| 277 | [hasil_test_eog_morton_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_morton_topo_v4.csv) | 10 | uji per SNR | — |
| 278 | [hasil_test_eog_raster_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_raster_topo_v4.csv) | 10 | uji per SNR | — |
| 279 | [hasil_test_eog_square_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_square_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 280 | [hasil_test_eog_vogel_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/hasil_test_eog_vogel_spiral_topo_v4.csv) | 10 | uji per SNR | — |
| 281 | [history_emg_fermat_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_fermat_spiral_topo_v4.csv) | 22 | history/validasi | — |
| 282 | [history_emg_hilbert_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_hilbert_topo_v4.csv) | 20 | history/validasi | — |
| 283 | [history_emg_morton_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_morton_topo_v4.csv) | 20 | history/validasi | — |
| 284 | [history_emg_raster_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_raster_topo_v4.csv) | 18 | history/validasi | — |
| 285 | [history_emg_square_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_square_spiral_topo_v4.csv) | 19 | history/validasi | — |
| 286 | [history_emg_vogel_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_emg_vogel_spiral_topo_v4.csv) | 22 | history/validasi | — |
| 287 | [history_eog_fermat_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_fermat_spiral_topo_v4.csv) | 38 | history/validasi | — |
| 288 | [history_eog_hilbert_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_hilbert_topo_v4.csv) | 22 | history/validasi | — |
| 289 | [history_eog_morton_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_morton_topo_v4.csv) | 22 | history/validasi | — |
| 290 | [history_eog_raster_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_raster_topo_v4.csv) | 19 | history/validasi | — |
| 291 | [history_eog_square_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_square_spiral_topo_v4.csv) | 26 | history/validasi | — |
| 292 | [history_eog_vogel_spiral_topo_v4.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/history_eog_vogel_spiral_topo_v4.csv) | 43 | history/validasi | — |
| 293 | [rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/rekap_detail_per_snr_6_mapping_topo_v4_eog_emg.csv) | 120 | uji per SNR | — |
| 294 | [ringkasan_6_mapping_topo_v4_eog_emg.csv](draft/new_1/outputs/mini_dncnn_topo_v4_all6_outputs/ringkasan_6_mapping_topo_v4_eog_emg.csv) | 12 | ringkasan/komparasi | — |
| 295 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-1-simple-cnn-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 296 | [thresh.csv](draft/sota_outputs/benchmark-sota-1-simple-cnn-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | — |
| 297 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-1-simple-cnn-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 298 | [thresh.csv](draft/sota_outputs/benchmark-sota-1-simple-cnn-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 299 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-2-complex-rescnn-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 300 | [thresh.csv](draft/sota_outputs/benchmark-sota-2-complex-rescnn-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 301 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-2-complex-rescnn-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 302 | [thresh.csv](draft/sota_outputs/benchmark-sota-2-complex-rescnn-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 303 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-3-deepseparator-asli-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 304 | [thresh.csv](draft/sota_outputs/benchmark-sota-3-deepseparator-asli-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 305 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-3-deepseparator-asli-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 306 | [thresh.csv](draft/sota_outputs/benchmark-sota-3-deepseparator-asli-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 307 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-4-eegdnet-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 308 | [thresh.csv](draft/sota_outputs/benchmark-sota-4-eegdnet-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 309 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-4-eegdnet-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 310 | [thresh.csv](draft/sota_outputs/benchmark-sota-4-eegdnet-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 311 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-5-duocl-emg/eeg_plot_points_snr_-5.csv) | 1024 | sinyal contoh | — |
| 312 | [thresh.csv](draft/sota_outputs/benchmark-sota-5-duocl-emg/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 313 | [eeg_plot_points_snr_-5.csv](draft/sota_outputs/benchmark-sota-5-duocl-eog/eeg_plot_points_snr_-5.csv) | 512 | sinyal contoh | — |
| 314 | [thresh.csv](draft/sota_outputs/benchmark-sota-5-duocl-eog/pytorch_wavelets/thresh.csv) | 1 | bobot pustaka | sama dengan #296 |
| 315 | [hasil_test_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 316 | [hasil_test_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/hasil_test_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 317 | [history_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/history_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 318 | [history_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/history_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 319 | [rekap_hasil_dosen_cae_eog_emg.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/rekap_hasil_dosen_cae_eog_emg.csv) | 20 | uji per SNR | — |
| 320 | [ringkasan_rata_rata_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results/dosen_pipeline_cae_outputs/ringkasan_rata_rata_dosen_cae.csv) | 2 | ringkasan/komparasi | — |
| 321 | [hasil_test_fermat_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 322 | [hasil_test_fermat_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_fermat_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 323 | [hasil_test_morton_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 324 | [hasil_test_morton_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_morton_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 325 | [hasil_test_raster_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 326 | [hasil_test_raster_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_raster_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 327 | [hasil_test_square_spiral_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 328 | [hasil_test_square_spiral_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_square_spiral_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 329 | [hasil_test_vogel_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_emg_dosen_cae.csv) | 10 | uji per SNR | — |
| 330 | [hasil_test_vogel_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/hasil_test_vogel_eog_dosen_cae.csv) | 10 | uji per SNR | — |
| 331 | [history_fermat_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_fermat_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 332 | [history_fermat_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_fermat_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 333 | [history_morton_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_morton_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 334 | [history_morton_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_morton_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 335 | [history_raster_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_raster_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 336 | [history_raster_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_raster_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 337 | [history_square_spiral_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_square_spiral_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 338 | [history_square_spiral_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_square_spiral_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 339 | [history_vogel_emg_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_vogel_emg_dosen_cae.csv) | 100 | history/validasi | — |
| 340 | [history_vogel_eog_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/history_vogel_eog_dosen_cae.csv) | 100 | history/validasi | — |
| 341 | [rekap_hasil_5_mappings_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/rekap_hasil_5_mappings_dosen_cae.csv) | 100 | uji per SNR | — |
| 342 | [ringkasan_5_mappings_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_5_mappings_dosen_cae.csv) | 10 | ringkasan/komparasi | — |
| 343 | [ringkasan_6_mappings_lengkap_dosen_cae.csv](kaggle_dosen_pipeline_cae/kaggle_100ep_results_5_mappings/dosen_pipeline_cae_5_mappings_outputs/ringkasan_6_mappings_lengkap_dosen_cae.csv) | 12 | ringkasan/komparasi | — |
| 344 | [hasil_test_fermat_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 345 | [hasil_test_fermat_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_fermat_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 346 | [hasil_test_hilbert_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 347 | [hasil_test_hilbert_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_hilbert_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 348 | [hasil_test_morton_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 349 | [hasil_test_morton_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_morton_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 350 | [hasil_test_raster_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 351 | [hasil_test_raster_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_raster_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 352 | [hasil_test_square_spiral_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 353 | [hasil_test_square_spiral_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_square_spiral_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 354 | [hasil_test_vogel_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_emg_iso_unet.csv) | 10 | uji per SNR | — |
| 355 | [hasil_test_vogel_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/hasil_test_vogel_eog_iso_unet.csv) | 10 | uji per SNR | — |
| 356 | [history_fermat_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_fermat_emg_iso_unet.csv) | 100 | history/validasi | — |
| 357 | [history_fermat_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_fermat_eog_iso_unet.csv) | 100 | history/validasi | — |
| 358 | [history_hilbert_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_hilbert_emg_iso_unet.csv) | 100 | history/validasi | — |
| 359 | [history_hilbert_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_hilbert_eog_iso_unet.csv) | 100 | history/validasi | — |
| 360 | [history_morton_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_morton_emg_iso_unet.csv) | 100 | history/validasi | — |
| 361 | [history_morton_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_morton_eog_iso_unet.csv) | 100 | history/validasi | — |
| 362 | [history_raster_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_raster_emg_iso_unet.csv) | 100 | history/validasi | — |
| 363 | [history_raster_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_raster_eog_iso_unet.csv) | 100 | history/validasi | — |
| 364 | [history_square_spiral_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_square_spiral_emg_iso_unet.csv) | 100 | history/validasi | — |
| 365 | [history_square_spiral_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_square_spiral_eog_iso_unet.csv) | 100 | history/validasi | — |
| 366 | [history_vogel_emg_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_vogel_emg_iso_unet.csv) | 100 | history/validasi | — |
| 367 | [history_vogel_eog_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/history_vogel_eog_iso_unet.csv) | 100 | history/validasi | — |
| 368 | [rekap_hasil_6_mappings_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/rekap_hasil_6_mappings_iso_unet.csv) | 120 | uji per SNR | — |
| 369 | [ringkasan_6_mappings_iso_unet.csv](kaggle_iso_unet/kaggle_100ep_results/iso_unet_6_mappings_outputs/ringkasan_6_mappings_iso_unet.csv) | 12 | ringkasan/komparasi | — |
| 370 | [hasil_test_fermat_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 371 | [hasil_test_fermat_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_fermat_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 372 | [hasil_test_hilbert_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 373 | [hasil_test_hilbert_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_hilbert_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 374 | [hasil_test_morton_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 375 | [hasil_test_morton_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_morton_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 376 | [hasil_test_raster_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 377 | [hasil_test_raster_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_raster_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 378 | [hasil_test_square_spiral_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 379 | [hasil_test_square_spiral_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_square_spiral_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 380 | [hasil_test_vogel_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_emg_patch_attn.csv) | 10 | uji per SNR | — |
| 381 | [hasil_test_vogel_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/hasil_test_vogel_eog_patch_attn.csv) | 10 | uji per SNR | — |
| 382 | [history_fermat_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_fermat_emg_patch_attn.csv) | 100 | history/validasi | — |
| 383 | [history_fermat_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_fermat_eog_patch_attn.csv) | 100 | history/validasi | — |
| 384 | [history_hilbert_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_hilbert_emg_patch_attn.csv) | 100 | history/validasi | — |
| 385 | [history_hilbert_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_hilbert_eog_patch_attn.csv) | 100 | history/validasi | — |
| 386 | [history_morton_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_morton_emg_patch_attn.csv) | 100 | history/validasi | — |
| 387 | [history_morton_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_morton_eog_patch_attn.csv) | 100 | history/validasi | — |
| 388 | [history_raster_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_raster_emg_patch_attn.csv) | 100 | history/validasi | — |
| 389 | [history_raster_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_raster_eog_patch_attn.csv) | 100 | history/validasi | — |
| 390 | [history_square_spiral_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_square_spiral_emg_patch_attn.csv) | 100 | history/validasi | — |
| 391 | [history_square_spiral_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_square_spiral_eog_patch_attn.csv) | 100 | history/validasi | — |
| 392 | [history_vogel_emg_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_vogel_emg_patch_attn.csv) | 100 | history/validasi | — |
| 393 | [history_vogel_eog_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/history_vogel_eog_patch_attn.csv) | 100 | history/validasi | — |
| 394 | [rekap_hasil_6_mappings_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/rekap_hasil_6_mappings_patch_attn.csv) | 120 | uji per SNR | — |
| 395 | [ringkasan_6_mappings_patch_attn.csv](kaggle_patch_attention/kaggle_100ep_results/patch_attention_6_mappings_outputs/ringkasan_6_mappings_patch_attn.csv) | 12 | ringkasan/komparasi | — |
| 396 | [benchmark_circular_comparison.csv](outputs/circular_outputs/benchmark_circular_comparison.csv) | 14 | ringkasan/komparasi | — |
| 397 | [benchmark_comparison.csv](outputs/comparison_outputs/benchmark_comparison.csv) | 12 | ringkasan/komparasi | — |
| 398 | [hasil_test_duocl_emg.csv](paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_emg.csv) | 10 | uji per SNR | — |
| 399 | [hasil_test_duocl_eog.csv](paper%20sejenis/benchmark_papers_outputs/hasil_test_duocl_eog.csv) | 10 | uji per SNR | — |
| 400 | [hasil_test_gctnet_emg.csv](paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_emg.csv) | 10 | uji per SNR | — |
| 401 | [hasil_test_gctnet_eog.csv](paper%20sejenis/benchmark_papers_outputs/hasil_test_gctnet_eog.csv) | 10 | uji per SNR | — |
| 402 | [hasil_test_stft2d_unet_emg.csv](paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_emg.csv) | 10 | uji per SNR | — |
| 403 | [hasil_test_stft2d_unet_eog.csv](paper%20sejenis/benchmark_papers_outputs/hasil_test_stft2d_unet_eog.csv) | 10 | uji per SNR | — |
| 404 | [history_duocl_emg.csv](paper%20sejenis/benchmark_papers_outputs/history_duocl_emg.csv) | 100 | history/validasi | — |
| 405 | [history_duocl_eog.csv](paper%20sejenis/benchmark_papers_outputs/history_duocl_eog.csv) | 100 | history/validasi | — |
| 406 | [history_gctnet_emg.csv](paper%20sejenis/benchmark_papers_outputs/history_gctnet_emg.csv) | 100 | history/validasi | — |
| 407 | [history_gctnet_eog.csv](paper%20sejenis/benchmark_papers_outputs/history_gctnet_eog.csv) | 100 | history/validasi | — |
| 408 | [history_stft2d_unet_emg.csv](paper%20sejenis/benchmark_papers_outputs/history_stft2d_unet_emg.csv) | 100 | history/validasi | — |
| 409 | [history_stft2d_unet_eog.csv](paper%20sejenis/benchmark_papers_outputs/history_stft2d_unet_eog.csv) | 100 | history/validasi | — |
| 410 | [rekap_per_snr_paper_sejenis.csv](paper%20sejenis/benchmark_papers_outputs/rekap_per_snr_paper_sejenis.csv) | 60 | uji per SNR | — |
| 411 | [ringkasan_paper_sejenis.csv](paper%20sejenis/benchmark_papers_outputs/ringkasan_paper_sejenis.csv) | 6 | ringkasan/komparasi | — |
