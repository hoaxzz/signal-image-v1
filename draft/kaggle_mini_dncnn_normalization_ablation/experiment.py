"""Fixed 12-run screen; no test-driven model or normalization selection."""
import io
import json
import random
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
import torch

from legacy_core import MiniDnCNN, compute_metrics, compute_2d_image_loss, hilbert_indices, load_splits

SEED, EPOCHS, BATCH_SIZE, LR = 42, 100, 256, 2e-3
METHODS = ("none", "zscore", "robust")
MAPPINGS = ("hilbert", "raster")


def fit_normalization(training_noisy, method):
    """Only unpadded, training-noisy amplitudes, pooled across all training SNRs."""
    a = np.asarray(training_noisy, dtype=np.float64)
    if not np.isfinite(a).all() or a.size == 0:
        raise ValueError("Nonfinite or empty training data")
    if method == "none":
        center, scale = 0., 1.
    elif method == "zscore":
        center, scale = float(a.mean()), float(a.std(ddof=0))
    elif method == "robust":
        q1, center, q3 = np.percentile(a, [25, 50, 75])
        center, scale = float(center), float(q3 - q1)
    else:
        raise ValueError(method)
    fallback = scale < 1e-12
    return dict(method=method, center=center, scale=1. if fallback else scale,
                scale_fallback=fallback, fit_source="training_noisy_only",
                n_amplitudes=int(a.size))


def coordinates(mapping, length):
    if not 0 < length <= 1024:
        raise ValueError("Active length must be 1..1024")
    if mapping == "hilbert":
        r, c = hilbert_indices(32)
    elif mapping == "raster":
        r, c = np.unravel_index(np.arange(1024), (32, 32))
    else:
        raise ValueError(mapping)
    return r[:length], c[:length]


def png_grid(signal, mapping):
    """Actual RGBA PNG encode/read; explicit length avoids sentinel ambiguity."""
    signal = np.asarray(signal, dtype="<f4")
    r, c = coordinates(mapping, len(signal))
    plane = np.zeros((32, 32), dtype="<f4")
    plane[r, c] = signal
    rgba = plane.view(np.uint8).reshape(32, 32, 4)
    buffer = io.BytesIO()
    Image.fromarray(rgba).save(buffer, format="PNG", compress_level=1)
    buffer.seek(0)
    with Image.open(buffer) as image:
        recovered = np.asarray(image.convert("RGBA")).copy()
    decoded = recovered.reshape(32, 128).view("<f4").reshape(32, 32)
    if not np.array_equal(decoded[r, c].view("<u4"), signal.view("<u4")):
        raise AssertionError("PNG codec changed amplitude bits")
    grid = np.zeros((2, 32, 32), np.float32)
    grid[0] = decoded
    grid[1, r, c] = 1
    return grid


def encode(signals, mapping, config):
    normalized = ((np.asarray(signals, dtype=np.float64) - config["center"]) /
                  config["scale"]).astype(np.float32)
    if not np.isfinite(normalized).all():
        raise ValueError("Nonfinite normalized amplitudes")
    return torch.from_numpy(np.stack([png_grid(s, mapping) for s in normalized]))


def original_grid(prediction, mask, config):
    # Center belongs ONLY to active pixels; padding remains in original zero units.
    return prediction * config["scale"] + mask * config["center"]


def image_loss(prediction, target, mask, config):
    # Restore center before FFT magnitudes: scaling weights alone is NOT equivalent.
    return compute_2d_image_loss(original_grid(prediction, mask, config),
                                 original_grid(target, mask, config), mask)


def reset_seed():
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(SEED)
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False), encoding="utf-8")


def train_run(splits, mapping, config, folder, device, epochs=EPOCHS):
    folder.mkdir(parents=True, exist_ok=True)
    reset_seed()
    # Keep cache in host RAM, avoiding a full-dataset GPU-memory assumption.
    x, y = [encode(a, mapping, config) for a in splits["train"]]
    vx, vy = [encode(a, mapping, config) for a in splits["val"]]
    model = MiniDnCNN().to(device)
    initial_hash = hashlib.sha256(b"".join(
        p.detach().cpu().numpy().tobytes() for p in model.parameters())).hexdigest()
    optimizer = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs, eta_min=1e-5)
    generator = torch.Generator().manual_seed(SEED)
    best, best_epoch, history = float("inf"), None, []
    save_json(folder / "normalization.json", config)
    for epoch in range(1, epochs + 1):
        model.train()
        perm = torch.randperm(len(x), generator=generator)
        total_loss = 0.
        for ids in perm.split(BATCH_SIZE):
            xb, yb = x[ids].to(device), y[ids, :1].to(device)
            loss = image_loss(model(xb), yb, xb[:, 1:2], config)
            if not torch.isfinite(loss):
                raise RuntimeError("Nonfinite training loss")
            optimizer.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.)
            optimizer.step()
            total_loss += loss.item() * len(ids)
        scheduler.step()
        model.eval()
        sse, count, vl = 0., 0., 0.
        with torch.no_grad():
            for start in range(0, len(vx), 512):
                xb, yb = vx[start:start+512].to(device), vy[start:start+512, :1].to(device)
                mask = xb[:, 1:2]
                pred = model(xb)
                error = (pred.double() - yb.double()) * config["scale"]
                sse += (error.square() * mask).sum().item()
                count += mask.sum().item()
                vl += image_loss(pred, yb, mask, config).item() * len(xb)
        rmse = float(np.sqrt(sse / count))
        if not np.isfinite(rmse):
            raise RuntimeError("Nonfinite validation RMSE")
        history.append(dict(epoch=epoch, train_loss=total_loss/len(x),
                            val_loss=vl/len(vx), val_rmse_original=rmse,
                            learning_rate=optimizer.param_groups[0]["lr"]))
        if rmse < best:
            best, best_epoch = rmse, epoch
            torch.save(dict(model={k: v.detach().cpu() for k, v in model.state_dict().items()},
                            normalization=config, mapping=mapping, epoch=epoch,
                            val_rmse_original=best), folder / "best.pt")
        pd.DataFrame(history).to_csv(folder / "history.csv", index=False)
        if epoch == 1 or epoch % 10 == 0:
            print(folder.name, epoch, "validation RMSE", rmse, flush=True)
    torch.save(dict(model=model.state_dict(), optimizer=optimizer.state_dict(),
                    scheduler=scheduler.state_dict(), epoch=epochs,
                    normalization=config), folder / "last.pt")
    result = dict(run=folder.name, mapping=mapping, method=config["method"],
                  best_epoch=best_epoch, val_rmse_original=best,
                  initialization_sha256=initial_hash, seed=SEED)
    save_json(folder / "selection.json", result)
    return result


def test_run(test_by_snr, mapping, config, folder, device):
    model = MiniDnCNN().to(device)
    model.load_state_dict(torch.load(folder / "best.pt", map_location=device,
                                     weights_only=False)["model"])
    model.eval()
    results = []
    for snr, (noisy, clean) in sorted(test_by_snr.items()):
        estimates = []
        r, c = coordinates(mapping, noisy.shape[1])
        with torch.no_grad():
            for start in range(0, len(noisy), BATCH_SIZE):
                x = encode(noisy[start:start+BATCH_SIZE], mapping, config).to(device)
                pred = original_grid(model(x), x[:, 1:2], config).cpu().numpy()
                # Output also passes through an actual float32-byte PNG roundtrip.
                estimates.extend(png_grid(p[0, r, c], mapping)[0, r, c] for p in pred)
        den = compute_metrics(clean, np.stack(estimates))
        raw = compute_metrics(clean, noisy)
        results.append(dict(snr=snr, **{f"denoised_{k}": v for k, v in den.items()},
                            **{f"noisy_{k}": v for k, v in raw.items()}))
    pd.DataFrame(results).to_csv(folder / "test_by_snr.csv", index=False)


def main():
    root = Path("/kaggle/working/normalization_ablation_outputs")
    root.mkdir(parents=True, exist_ok=True)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    save_json(root / "protocol.json", dict(
        artifacts=["eog", "emg"], mappings=MAPPINGS, methods=METHODS,
        seed=SEED, epochs=EPOCHS, batch_size=BATCH_SIZE, lr=LR,
        selection="minimum original-unit validation RMSE; strict <, first tie wins",
        test_policy="all 12 predetermined runs, after validation winners frozen",
        loss="legacy pure 2D loss on inverse-affine grids, including active center",
        torch_version=str(torch.__version__), numpy_version=np.__version__,
        device=str(device), upstream_units="dataset units, not necessarily physical microvolts"))
    runs = []
    for artifact in ("eog", "emg"):
        splits, _, source = load_splits(artifact)
        if any(len(v[0]) == 0 for v in splits.values()):
            raise ValueError("Empty split")
        save_json(root / f"{artifact}_data.json", dict(
            source=str(source), split="sequential clean-epoch indices: 80/10/10; sorted SNR concatenation",
            shapes={k: list(v[0].shape) for k, v in splits.items()},
            truncation="first 1024 samples, matching existing experiments",
            upstream_normalization="not inferred from amplitudes; inspect source provenance"))
        for mapping in MAPPINGS:
            for method in METHODS:
                config = fit_normalization(splits["train"][0], method)
                folder = root / f"{artifact}_{mapping}_{method}"
                result = train_run(splits, mapping, config, folder, device)
                runs.append(dict(artifact=artifact, **result))
                pd.DataFrame(runs).to_csv(root / "validation_runs.csv", index=False)
    # Freeze every winner BEFORE any test inference or metric is computed.
    winners = {}
    for artifact in ("eog", "emg"):
        for mapping in MAPPINGS:
            eligible = [r for r in runs if r["artifact"] == artifact and r["mapping"] == mapping]
            winners[f"{artifact}_{mapping}"] = min(eligible, key=lambda r: r["val_rmse_original"])
    save_json(root / "validation_winners_frozen.json", winners)
    for artifact in ("eog", "emg"):
        _, tests, _ = load_splits(artifact)
        for mapping in MAPPINGS:
            for method in METHODS:
                folder = root / f"{artifact}_{mapping}_{method}"
                config = json.loads((folder / "normalization.json").read_text())
                test_run(tests, mapping, config, folder, device)
    print("Completed all predetermined runs. Test results are descriptive, not selection criteria.")


if __name__ == "__main__":
    main()
