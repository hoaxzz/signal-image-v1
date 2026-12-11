# MiniDnCNN normalization: bounded initial screening

This is a new experiment; old experiments are untouched. It screens **Hilbert and raster only**, EOG and EMG, with three predetermined affine amplitude settings (12 runs, 100 epochs each). It cannot establish superiority over all space-filling mappings or guarantee that normalization improves the curves. One paired seed is screening evidence, not a multi-seed significance claim.

## Protocol
- `none`: center 0, scale 1.
- `zscore`: pooled noisy-training mean and population standard deviation.
- `robust`: pooled noisy-training median and raw IQR (Q75-Q25; not IQR/1.349).
- Fit separately for each artifact, using only unpadded training noisy amplitudes, across training SNR levels. Apply exactly the same affine to noisy inputs and clean targets in all splits. No per-example, clean-target, validation, or test fitting. Scale below 1e-12 falls back to 1 and is recorded.
- Preserve the prior sequential clean-epoch 80/10/10 split and sorted SNR concatenation. Preserve truncation to first 1024 samples and the 32×32 amplitude + mask representation. The same clean epoch is never intentionally put in multiple splits; upstream subject-level independence is not established.
- Preserve MiniDnCNN 2→32→64→32→1, GELU and GroupNorm(8), residual prediction, AdamW (lr 0.002, weight decay 0.0001), cosine schedule (minimum 0.00001), gradient clipping 1, batch 256, 100 epochs.
- Reset Python/NumPy/Torch/CUDA seed 42 for EVERY run. A separate CPU permutation generator guarantees paired batch order across configurations; initial parameter hashes are logged. GPU deterministic cuDNN is enabled; cross-device bitwise reproducibility is not promised.
- Loss remains entirely image-domain: active MSE + 0.25 spatial rfft2 magnitude L1 + 0.05 padding MSE. Both prediction and target are inverse-affine transformed **on the 2D grid before loss**. Active pixels receive the center; inactive pixels do not. This retains original-unit loss weighting, including the center-dependent FFT magnitude term. Merely multiplying normalized spectral loss by scale would not be equivalent when centering. Normalization still changes optimization/gradient clipping behavior.
- PNG is actual Pillow RGBA encoding and decoding, not an array shortcut. Four bytes store one little-endian float32, not four learned color channels. Every encoded sample is bit-checked after decoding. Length is explicit rather than an embedded sentinel; padding is exactly zero and mask remains binary. Output predictions also pass through PNG before test metrics.
- Checkpoints are selected only by active original-dataset-unit validation RMSE, strict improvement with first tie retained. All four artifact/mapping normalization winners are frozen before test evaluation. All 12 predetermined checkpoints are then tested and reported per SNR, including non-winners. Do not pick the winner from test tables.

“Original units” means supplied dataset amplitude units, **not necessarily microvolts**. Existing notebooks read preconstructed `clean_eeg_all_epochs.npy` and `linear_synthetic.npy`; they do not themselves standardize these inputs. Upstream construction may already normalize signals. A local `notebooks/syntetic-data-construction.ipynb` exists, but its single-line large JSON could not be fully audited during this run; upstream normalization and equivalence to the currently mounted Kaggle source remain unverified. Kernel reference is retained, not proof of raw physical units.

## Run / regenerate
Requirements already expected in Kaggle: Python, NumPy, pandas, Pillow, PyTorch. No package installs or credentials are embedded.

```powershell
cd D:\signal-image-v1\draft\kaggle_mini_dncnn_normalization_ablation
python generate_notebook.py
python -m unittest -v test_experiment
kaggle kernels push -p "D:\signal-image-v1\draft\kaggle_mini_dncnn_normalization_ablation"
```

The push is intentionally left to the parent/user. Kernel ID: `akipss/mini-dncnn-normalization-ablation`.
The notebook is standalone (all code embedded), imports no sibling source files, and runs all 12 configurations when executed. The generator extracts unchanged architecture, loss, split loader and metrics from the existing Hilbert notebook into `legacy_core.py`, then embeds that and `experiment.py`. It requires the old notebook only when regenerating, not when running the generated notebook.

Outputs: `/kaggle/working/normalization_ablation_outputs/` contains protocol/data provenance, cumulative validation summary, frozen winners, and per-run normalization JSON, 100-row history CSV, best and last checkpoints, selection JSON, and per-SNR test CSV. Histories/checkpoints are written incrementally. A failed job is incomplete and must not be represented as a completed comparison. Last checkpoints contain model/optimizer/scheduler but automatic resume is not implemented.

Runtime is 1200 total epochs plus PNG preprocessing; this may exceed one Kaggle GPU session. No full local training or timing estimate was performed. Host-RAM image caches reduce GPU memory pressure, but dataset size still determines RAM needs. Initial screening is bounded in configurations, not guaranteed to fit a session quota.

The tests use only small synthetic CPU arrays and short optimizer smoke runs, never the research dataset. They verify affine fitting, codec bits, padding, inverse-grid loss equivalence, paired initialization, checkpoint/history writing, and notebook compilation.
