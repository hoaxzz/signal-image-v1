"""
Drop-in loader untuk dataset cache 6 mapping EEG -> Citra (IEEE-754 RGBA PNG lossless).
Contoh pemakaian di notebook training Kaggle:

    import sys
    CACHE_DIR = "/kaggle/input/<nama-notebook-output>/eeg_6_mappings_cache"
    sys.path.insert(0, CACHE_DIR)
    from mapping_loader import list_available_mappings, load_mapping_splits

    splits, meta = load_mapping_splits(CACHE_DIR, mapping="hilbert", artifact="eog", return_grid=False)
    val_values, val_scales, val_clean, val_snr = splits["val"]
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np


def list_available_mappings(cache_dir: str | Path) -> list[str]:
    manifest = json.loads((Path(cache_dir) / "manifest.json").read_text(encoding="utf-8"))
    return list(manifest["mappings"].keys())


def load_manifest(cache_dir: str | Path) -> dict:
    return json.loads((Path(cache_dir) / "manifest.json").read_text(encoding="utf-8"))


def load_mapping_coords(cache_dir: str | Path, mapping: str) -> dict[str, np.ndarray | int]:
    d = np.load(Path(cache_dir) / mapping / "coords.npz")
    return {
        "rows": d["rows"],
        "cols": d["cols"],
        "active_idx": d["active_idx"],
        "mask": d["mask"],
        "topo": d["topo"],
        "img_size": int(d["img_size"]),
        "sig_len": int(d["sig_len"]),
    }


def values_to_grid(values: np.ndarray, coords: dict, include_mask: bool = True, include_topo: bool = False) -> np.ndarray:
    """
    Rekonstruksi tensor citra 2D [N, C, H, W] dari nilai aktif [N, 512]:
      - include_mask=False, include_topo=False -> [N, 1, H, W] (amp)
      - include_mask=True,  include_topo=False -> [N, 2, H, W] (amp, mask)
      - include_mask=True,  include_topo=True  -> [N, 5, H, W] (amp, mask, tau, sin, cos)
    """
    n, sig_len = values.shape
    size = int(coords["img_size"])
    rows = coords["rows"][:sig_len]
    cols = coords["cols"][:sig_len]
    amp = np.zeros((n, 1, size, size), dtype=np.float32)
    amp[:, 0, rows, cols] = values
    chans = [amp]
    if include_mask:
        chans.append(np.broadcast_to(coords["mask"][None, None], (n, 1, size, size)).copy())
    if include_topo:
        chans.append(np.broadcast_to(coords["topo"][None], (n, 3, size, size)).copy())
    return np.concatenate(chans, axis=1)


def load_mapping_splits(
    cache_dir: str | Path,
    mapping: str,
    artifact: str = "eog",
    splits: tuple[str, ...] = ("train", "val", "test"),
    return_grid: bool = False,
    include_mask: bool = True,
    include_topo: bool = False,
    mmap: bool = False,
):
    """
    Memuat split siap training/evaluasi dalam < 1 detik.
    - Jika return_grid=False: tiap split berisi (values [N,512], scales [N,1], clean [N,512], snr [N]).
    - Jika return_grid=True:  tiap split berisi (grid [N,C,H,W], scales [N,1], clean [N,512], snr [N]).
    """
    root = Path(cache_dir)
    art = artifact.lower()
    map_dir = root / mapping
    shared_dir = root / "_shared" / art
    if not map_dir.exists():
        raise FileNotFoundError(f"Mapping folder tidak ditemukan: {map_dir}")

    coords = load_mapping_coords(root, mapping)
    mode = "r" if mmap else None
    out = {}
    for sp in splits:
        vals = np.load(map_dir / art / f"{sp}_values.npy", mmap_mode=mode)
        scs = np.load(map_dir / art / f"{sp}_scales.npy", mmap_mode=mode)
        cln = np.load(shared_dir / f"{sp}_clean.npy", mmap_mode=mode)
        snr = np.load(shared_dir / f"{sp}_snr.npy", mmap_mode=mode)
        if return_grid:
            x = values_to_grid(np.asarray(vals), coords, include_mask=include_mask, include_topo=include_topo)
            out[sp] = (x, scs, cln, snr)
        else:
            out[sp] = (vals, scs, cln, snr)

    manifest = load_manifest(root)
    meta = {
        "mapping": manifest["mappings"][mapping],
        "coords": coords,
        "norm_mode": manifest["norm_mode"],
        "artifact": art,
    }
    return out, meta


def reconstruct_rgba_array(values_1d: np.ndarray, scale: float, coords: dict) -> np.ndarray:
    """Merekonstruksi array uint8 RGBA (H, W, 4) IEEE-754 yang bit-exact dengan file PNG asli."""
    size = int(coords["img_size"])
    n = int(coords["sig_len"])
    cap = size * size
    buf = np.zeros(cap, dtype="<f4")
    buf[:n] = np.asarray(values_1d, dtype="<f4").ravel()[:n]
    buf[-2] = np.float32(scale)
    buf.view("<u4")[-1] = np.uint32(n)
    rgba = np.zeros((size, size, 4), dtype=np.uint8)
    rgba[coords["rows"], coords["cols"]] = buf.view(np.uint8).reshape(cap, 4)
    return rgba
