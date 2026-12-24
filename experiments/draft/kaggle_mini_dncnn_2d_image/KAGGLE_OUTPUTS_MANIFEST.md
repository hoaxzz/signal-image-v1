# Kaggle outputs — Mini-DnCNN 2D image mappings

Pulled the output bundle for all six mapping kernels. Each `kaggle_100ep_results/` folder contains the Kaggle run log and `mini_dncnn_outputs/` artifacts: EOG/EMG checkpoints, per-SNR test CSVs, training-history CSVs, average/re-cap CSVs, convergence plots, demo plots, and sample PNGs.

| Mapping | Kaggle kernel | Result folder |
|---|---|---|
| Hilbert | `akipss/mini-dncnn-2d-image-hilbert-rgba-png-denoiser` | `01_hilbert_rgba_png/kaggle_100ep_results/` |
| Square Spiral | `akipss/mini-dncnn-square-spiral-rgba-png-denoiser` | `02_square_spiral_rgba_png/kaggle_100ep_results/` |
| Morton / Z-Order | `akipss/mini-dncnn-morton-z-order-rgba-png-denoiser` | `03_morton_z_order_rgba_png/kaggle_100ep_results/` |
| Raster | `akipss/mini-dncnn-raster-rgba-png-denoiser` | `04_raster_rgba_png/kaggle_100ep_results/` |
| Fermat Spiral | `akipss/mini-dncnn-fermat-spiral-rgba-png-denoiser` | `05_fermat_spiral_rgba_png/kaggle_100ep_results/` |
| Vogel / Golden Spiral | `akipss/mini-dncnn-vogel-golden-spiral-rgba-png-denoiser` | `06_vogel_golden_spiral_rgba_png/kaggle_100ep_results/` |

## Mean metrics from the downloaded summary CSVs

Values are averages across the 10 configured SNR levels. The spectral metric is the project's FFT-magnitude RRMSE.

| Mapping | Artifact | Mean RRMSE_t ↓ | Mean RRMSE_s ↓ | Mean CC ↑ | Mean ΔSNR (dB) |
|---|---|---:|---:|---:|---:|
| Hilbert | EOG | 0.4783 | 0.3385 | 0.8746 | +9.0560 |
| Hilbert | EMG | 0.6373 | 0.4328 | 0.7575 | +6.5862 |
| Square Spiral | EOG | 0.4908 | 0.3378 | 0.8647 | +8.8989 |
| Square Spiral | EMG | 0.6242 | 0.4216 | 0.7650 | +6.8093 |
| Morton / Z-Order | EOG | 0.4563 | 0.3226 | 0.8854 | +9.4992 |
| Morton / Z-Order | EMG | 0.6217 | 0.4180 | 0.7697 | +6.8226 |
| Raster | EOG | 0.4225 | 0.2942 | 0.8997 | +10.2827 |
| Raster | EMG | 0.5841 | 0.3903 | 0.7966 | +7.4347 |
| Fermat Spiral | EOG | 0.5718 | 0.4115 | 0.8137 | +7.5026 |
| Fermat Spiral | EMG | 0.6022 | 0.4131 | 0.7813 | +7.1567 |
| Vogel / Golden Spiral | EOG | 0.5034 | 0.3503 | 0.8578 | +8.6524 |
| Vogel / Golden Spiral | EMG | 0.7564 | 0.6160 | 0.6362 | +5.0153 |

## Notebook cell output status

The Kaggle CLI output bundle includes the run logs and model/result artifacts, but not the executed `.ipynb` snapshot with Jupyter `execution_count` and inline `outputs` embedded in its code cells. Therefore these downloaded results can be audited from the logs/CSVs, but this manifest does not claim that the local source notebooks contain executed-cell output.
