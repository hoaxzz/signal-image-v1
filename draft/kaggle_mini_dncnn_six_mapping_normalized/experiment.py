# %% SECTION:2. Konfigurasi dan normalisasi train-noisy
import io
import json
import random
import hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
import torch
from source_core import *  # noqa: F403

CONFIG = dict(seed=42, epochs=100, batch_size=256, lr=2e-3,
              artifacts=["eog", "emg"],
              mappings=["hilbert", "square_spiral", "morton", "raster", "fermat", "vogel"],
              normalization="zscore", data_root=None,
              output_root="/kaggle/working/six_mapping_normalized_outputs"
              if Path("/kaggle/working").exists() else "six_mapping_normalized_outputs")


def save_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2, allow_nan=False), encoding="utf-8")


def fit_normalization(noisy, method):
    a = np.asarray(noisy, dtype=np.float64)
    if not a.size or not np.isfinite(a).all():
        raise ValueError("Empty/nonfinite train-noisy")
    if method == "none":
        center, scale = 0., 1.
    elif method == "zscore":
        center, scale = float(a.mean()), float(a.std())
    elif method == "robust":
        q1, center, q3 = np.percentile(a, [25, 50, 75])
        center, scale = float(center), float(q3-q1)
    else:
        raise ValueError(method)
    return dict(method=method, center=center, scale=1. if scale < 1e-12 else scale,
                scale_fallback=bool(scale < 1e-12), fit_source="train_noisy_only",
                n_amplitudes=int(a.size))


# %% SECTION:3. Koordinat asli dan codec PNG nyata
def coordinates(mapping, length):
    size = 64 if mapping in ("fermat", "vogel") else 32
    if not 0 < length <= size * size:
        raise ValueError("Length outside canvas capacity")
    if mapping == "hilbert":
        r, c = hilbert_indices(size)
        r, c = r[:length], c[:length]
    else:
        functions = dict(square_spiral=square_spiral_indices, morton=morton_indices,
                         raster=raster_indices, fermat=fermat_indices, vogel=vogel_indices)
        r, c = functions[mapping](length, size)
    # Do not silently change a historical mapping to repair collisions.
    if len(np.unique(r * size + c)) != length:
        raise ValueError(f"{mapping}: original coordinates collide at N={length}; "
                         "exact inverse impossible; no remapping is permitted")
    return r, c, size


def png_grid(signal, mapping, target=None):
    """RGBA stores float32 bytes, not display intensities; explicit length sidecar."""
    signal = np.asarray(signal, dtype="<f4").ravel()
    r, c, size = coordinates(mapping, len(signal))
    plane = np.zeros((size, size), dtype="<f4")
    plane[r, c] = signal
    buffer = io.BytesIO()
    Image.fromarray(plane.view(np.uint8).reshape(size, size, 4)).save(
        buffer, format="PNG", compress_level=1)
    if target is not None:
        Path(target).write_bytes(buffer.getvalue())
    buffer.seek(0)
    with Image.open(buffer) as image:
        rgba = np.ascontiguousarray(np.asarray(image.convert("RGBA")))
    decoded = rgba.view("<f4").reshape(size, size)
    if not np.array_equal(decoded[r, c].view("<u4"), signal.view("<u4")):
        raise AssertionError("PNG byte roundtrip failed")
    grid = np.zeros((2, size, size), np.float32)
    grid[0] = decoded
    grid[1, r, c] = 1
    return grid


def encode(signals, mapping, norm):
    normalized = ((np.asarray(signals, np.float64)-norm["center"])/norm["scale"]).astype(np.float32)
    if not np.isfinite(normalized).all():
        raise ValueError("Nonfinite normalized values")
    return torch.from_numpy(np.stack([png_grid(s, mapping) for s in normalized]))


def original_grid(pred, mask, norm):
    # Padding prediction remains penalized; center is added ONLY on active pixels.
    return pred * norm["scale"] + mask * norm["center"]


def image_loss(pred, target, mask, norm):
    return compute_2d_image_loss(original_grid(pred, mask, norm),
                                 original_grid(target, mask, norm), mask)


@torch.no_grad()
def infer(model, noisy, mapping, norm, device, batch_size=256):
    model.eval()
    r, c, _ = coordinates(mapping, noisy.shape[1])
    predictions = []
    for start in range(0, len(noisy), batch_size):
        x = encode(noisy[start:start+batch_size], mapping, norm).to(device)
        pred = model(x).cpu().numpy()
        for plane in pred[:, 0]:
            # Predicted normalized image is serialized/read before inverse affine.
            restored = png_grid(plane[r, c], mapping)[0, r, c]
            predictions.append((restored.astype(np.float64)*norm["scale"] +
                                norm["center"]).astype(np.float32))
    return np.stack(predictions)


# %% SECTION:4. Dataset, split dan provenance
def load_data(artifact, config):
    candidates = []
    if config["data_root"]:
        candidates += [Path(config["data_root"])/artifact, Path(config["data_root"])/artifact.upper()]
    candidates += [Path("Dataset")/artifact.upper(), Path("processed")/artifact]
    kaggle = Path("/kaggle/input")
    if kaggle.exists():
        candidates += [p.parent for p in kaggle.rglob("clean_eeg_all_epochs.npy")
                       if p.parent.name.lower() == artifact]
    valid = list(dict.fromkeys(p.resolve() for p in candidates
                              if (p/"clean_eeg_all_epochs.npy").exists()))
    if len(valid) != 1:
        raise ValueError(f"Set data_root to one unambiguous dataset parent: {valid}")
    root = valid[0]
    clean = np.load(root/"clean_eeg_all_epochs.npy").astype(np.float32)
    # Historical upstream dict format requires pickle: use trusted datasets only.
    raw = np.load(root/"linear_synthetic.npy", allow_pickle=True).item()
    syn = {int(k): np.asarray(v, np.float32) for k, v in raw.items()}
    if clean.ndim != 2 or not syn or any(v.shape != clean.shape for v in syn.values()):
        raise ValueError("Expected aligned (epochs, samples) clean/noisy arrays")
    if not all(np.isfinite(a).all() for a in [clean, *syn.values()]):
        raise ValueError("Nonfinite dataset")
    # Preserve source's explicit truncation policy; record it.
    original_length = clean.shape[1]
    clean = clean[:, :1024]
    syn = {s: a[:, :1024] for s, a in syn.items()}
    n = len(clean)
    a, b = int(.8*n), int(.8*n)+int(.1*n)
    bounds = dict(train=(0, a), val=(a, b), test=(b, n))
    splits = {}
    for label, (lo, hi) in bounds.items():
        if hi <= lo:
            raise ValueError("Empty split")
        splits[label] = (np.concatenate([syn[s][lo:hi] for s in sorted(syn)]),
                         np.concatenate([clean[lo:hi] for s in sorted(syn)]))
    tests = {s: (syn[s][b:], clean[b:], np.arange(b, n)) for s in sorted(syn)}
    provenance = dict(source=str(root), original_length=original_length,
                      used_length=clean.shape[1], bounds=bounds, snrs=sorted(syn),
                      ordering="SNR sorted then clean epoch index",
                      units="original dataset scale; physical microvolts not assumed")
    return splits, tests, provenance


# %% SECTION:5. Training berpasangan, checkpoint dan evaluasi
def reset_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True


def train_run(splits, mapping, norm, folder, device, config):
    folder.mkdir(parents=True, exist_ok=False)
    reset_seed(config["seed"])
    model = MiniDnCNN().to(device)
    initial_hash = hashlib.sha256(b"".join(p.detach().cpu().numpy().tobytes()
                                          for p in model.parameters())).hexdigest()
    optimizer = torch.optim.AdamW(model.parameters(), lr=config["lr"], weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=config["epochs"], eta_min=1e-5)
    generator = torch.Generator().manual_seed(config["seed"])
    x, y = [encode(a, mapping, norm) for a in splits["train"]]
    vx, vy = [encode(a, mapping, norm) for a in splits["val"]]
    r, c, size = coordinates(mapping, x.shape[0] and splits["train"][0].shape[1])
    save_json(folder/"normalization.json", norm)
    save_json(folder/"mapping.json", dict(mapping=mapping, size=size, length=len(r),
              rows=r.tolist(), cols=c.tolist(), metadata="explicit length; no pixel sentinel"))
    best, history = float("inf"), []
    for epoch in range(1, config["epochs"]+1):
        model.train()
        perm = torch.randperm(len(x), generator=generator)
        total = 0.
        for ids in perm.split(config["batch_size"]):
            xb, yb = x[ids].to(device), y[ids, :1].to(device)
            loss = image_loss(model(xb), yb, xb[:, 1:2], norm)
            if not torch.isfinite(loss):
                raise RuntimeError("Nonfinite loss")
            optimizer.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.)
            optimizer.step()
            total += loss.item()*len(ids)
        scheduler.step()
        model.eval()
        estimates, vl = [], 0.
        with torch.no_grad():
            for start in range(0, len(vx), config["batch_size"]):
                xb, yb = vx[start:start+config["batch_size"]].to(device), vy[start:start+config["batch_size"], :1].to(device)
                pred = model(xb)
                vl += image_loss(pred, yb, xb[:, 1:2], norm).item()*len(xb)
                estimates.append(original_grid(pred.double(), xb[:, 1:2], norm)[:, 0, r, c].cpu().numpy())
        metrics = compute_metrics(splits["val"][1], np.concatenate(estimates))
        if not all(np.isfinite(v) for v in metrics.values()):
            raise RuntimeError("Nonfinite validation metrics")
        history.append(dict(epoch=epoch, train_loss=total/len(x), val_loss=vl/len(vx),
                            **{f"val_{k}_original": v for k, v in metrics.items()},
                            permutation_sha256=hashlib.sha256(perm.numpy().tobytes()).hexdigest()))
        checkpoint = dict(model={k: v.detach().cpu() for k, v in model.state_dict().items()},
                          epoch=epoch, mapping=mapping, normalization=norm, config=config,
                          initialization_sha256=initial_hash, validation=metrics)
        if metrics["rmse"] < best:
            best = metrics["rmse"]
            torch.save(checkpoint, folder/"best.pt")
            save_json(folder/"selection.json", dict(epoch=epoch, val_rmse_original=best,
                      initialization_sha256=initial_hash, criterion="validation RMSE only"))
        torch.save(dict(**checkpoint, optimizer=optimizer.state_dict(),
                        scheduler=scheduler.state_dict(), generator_state=generator.get_state()),
                   folder/"last.pt")
        pd.DataFrame(history).to_csv(folder/"history.csv", index=False)
        print(folder.name, epoch, "validation RMSE", metrics["rmse"], flush=True)
    return json.loads((folder/"selection.json").read_text())


def test_run(tests, mapping, norm, folder, device, config):
    model = MiniDnCNN().to(device)
    model.load_state_dict(torch.load(folder/"best.pt", map_location=device,
                                     weights_only=False)["model"])
    results = []
    for snr, (noisy, clean, indices) in tests.items():
        pred = infer(model, noisy, mapping, norm, device, config["batch_size"])
        np.savez_compressed(folder/f"test_snr_{snr:+d}_signals.npz",
                            predicted=pred, clean=clean, noisy=noisy,
                            clean_epoch_indices=indices, snr=np.full(len(indices), snr))
        row = dict(snr=snr, n_signals=len(noisy))
        for label, values in (("denoised", pred), ("noisy", noisy)):
            row.update({f"{label}_{k}": v for k, v in compute_metrics(clean, values).items()})
        results.append(row)
        pd.DataFrame(results).to_csv(folder/"test_by_snr.csv", index=False)
    return results


def run_all(config):
    if config["epochs"] < 1 or config["batch_size"] < 1:
        raise ValueError("epochs/batch_size must be positive")
    root = Path(config["output_root"])
    if root.exists() and any(root.iterdir()):
        raise FileExistsError("Choose an empty output_root to avoid mixed/stale results")
    root.mkdir(parents=True, exist_ok=True)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    save_json(root/"protocol.json", dict(config=config, torch=str(torch.__version__),
        numpy=np.__version__, device=str(device),
        loss="exact legacy loss on inverse-affine grids: masked MSE + .25 FFT2 L1 + .05 padding",
        selection="minimum original-unit validation RMSE; first tie wins; no test selection"))
    runs, shared = [], {}
    # Preflight every requested mapping before any training.
    for artifact in config["artifacts"]:
        splits, _, provenance = load_data(artifact, config)
        for mapping in config["mappings"]:
            coordinates(mapping, provenance["used_length"])
        shared[artifact] = fit_normalization(splits["train"][0], config["normalization"])
        save_json(root/f"{artifact}_data.json", provenance)
        save_json(root/f"{artifact}_normalization.json", shared[artifact])
    for artifact in config["artifacts"]:
        splits, _, _ = load_data(artifact, config)
        for mapping in config["mappings"]:
            folder = root/f"{artifact}_{mapping}_{config['normalization']}"
            result = train_run(splits, mapping, shared[artifact], folder, device, config)
            runs.append(dict(artifact=artifact, mapping=mapping, **result))
            pd.DataFrame(runs).to_csv(root/"validation_runs.csv", index=False)
    save_json(root/"validation_selections_frozen.json", runs)
    for artifact in config["artifacts"]:
        _, tests, _ = load_data(artifact, config)
        for mapping in config["mappings"]:
            test_run(tests, mapping, shared[artifact],
                     root/f"{artifact}_{mapping}_{config['normalization']}", device, config)
    print("Completed predetermined runs; test metrics are descriptive only.")
