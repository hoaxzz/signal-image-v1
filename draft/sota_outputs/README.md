# Full Kaggle SOTA Output Pull

Downloaded output artifacts for all 10 Kaggle kernels listed below. Each kernel has a separate subfolder. Files include Kaggle stdout/stderr logs, the emitted sample-signal CSV, and all other files included in the Kaggle kernel output bundle.

| Kernel | Files | Total size (MB) | CSV | Log |
|---|---:|---:|---|---|
| benchmark-sota-1-simple-cnn-emg | 188 | 12.8 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-1-simple-cnn-eog | 188 | 12.5 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-2-complex-rescnn-emg | 188 | 15.7 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-2-complex-rescnn-eog | 188 | 13.9 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-3-deepseparator-asli-emg | 188 | 16.5 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-3-deepseparator-asli-eog | 188 | 14.6 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-4-eegdnet-emg | 188 | 14.5 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-4-eegdnet-eog | 188 | 13.7 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-5-duocl-emg | 188 | 14.8 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |
| benchmark-sota-5-duocl-eog | 188 | 13.1 | eeg_plot_points_snr_-5.csv, thresh.csv | yes |

## Directory

`D:\Tsaqib\draft\sota_outputs\<kernel-slug>\`

Note: the bundle includes build/dependency content such as `pytorch_wavelets` in addition to run artifacts. The CSV `eeg_plot_points_snr_-5.csv` is only the per-sample plot export at SNR -5; use each kernel log for full metric lines.
