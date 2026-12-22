"""Run `python -B docs/scripts/validate_mapping.py` on the trusted local dataset.

One segment, no model, no training. Only the two comparison notebooks and the
six V7 codecs are audited alongside the Torch STFT and Hilbert prototypes.
Repeated implementations are not independent experiments.
No inference about other lengths, grids, data or denoising performance.

N counts input samples; points counts returned coordinate pairs (not channels
or metadata). unique, fill (unique/area) and jump (mean Euclidean pixels)
use final coordinates. Collisions = excess pairs after rounding/clamping,
before and after any uniqueness resolver. clipping counts rounded pairs
changed by spatial clamping, oob counts invalid final pairs. NA means no
corresponding measurement, e.g. no ordered path or no decoder. Errors are
against z; scaled_* are separately against y after V7 scale restoration.
"""
import ast
import csv
from functools import lru_cache
import io
import json
from pathlib import Path
import sys
import time
from typing import Callable

sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import signal as sp_signal

import generate_mapping_figures as v7

ROOT = v7.ROOT
sys.path.insert(0, str(ROOT / "src"))
import hilbert_png_codec as codec

DATA = ROOT / "docs/data_bab4"
FIELDS = ("group method grid N unique collision_before collision_after oob clipping "
          "fill jump maxae mae rmse exact status note points scaled_maxae scaled_mae "
          "scaled_rmse scaled_exact").split()


def extract(book, names, env, side=None):
    """Compile only requested definitions and, for polar maps, canvas geometry."""
    path = ROOT / "notebooks" / f"compare_{book}_methods.ipynb"
    cells = json.loads(path.read_bytes())["cells"]
    code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
    geometry = {"C_CANVAS", "R_MAX", "y_indices", "x_indices", "x_center",
                "y_center", "r_grid", "theta_grid", "disk_mask"}
    body = []
    for node in ast.parse(code).body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            body.append(node)
        if side and isinstance(node, ast.Assign):
            targets = {t.id for t in ast.walk(node.targets[0]) if isinstance(t, ast.Name)}
            if targets and targets <= geometry:
                body.append(node)
    env.update(io=io, time=time, Image=Image, sp_signal=sp_signal,
               Callable=Callable, lru_cache=lru_cache, W_CANVAS=side)
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path), "exec"), env)
    assert names <= env.keys()
    return env


def errors(x, rec, prefix=""):
    if rec is None:
        return {}
    assert rec.shape == x.shape and np.isfinite(rec).all()
    d = rec.astype(np.float64) - x
    return {prefix + "maxae": np.abs(d).max(), prefix + "mae": np.abs(d).mean(),
            prefix + "rmse": np.sqrt(np.mean(d*d)),
            prefix + "exact": rec.dtype == x.dtype and rec.tobytes() == x.tobytes()}


def spatial(side, coords, ideal=None):
    p = np.column_stack(coords).astype(np.int64)
    rounded = p if ideal is None else np.rint(np.column_stack(ideal)).astype(np.int64)
    before = rounded.clip(0, side-1)
    unique = len(np.unique(p, axis=0))
    assert p.shape == before.shape
    return dict(points=len(p), unique=unique, fill=unique / side**2,
                collision_before=len(p)-len(np.unique(before, axis=0)),
                collision_after=len(p)-unique,
                clipping=np.count_nonzero((rounded != before).any(axis=1)),
                oob=np.count_nonzero(((p < 0) | (p >= side)).any(axis=1)),
                jump=np.linalg.norm(np.diff(p, axis=0), axis=1).mean())


class TraceNumpy:
    """Observe pre-clip integer pixel arrays without changing NumPy globally."""
    def __init__(self, side):
        self.side = side
        self.axes = []

    def __getattr__(self, name):
        return getattr(np, name)

    def clip(self, a, low, high):
        if low == 0 and high == self.side-1 and a.ndim == 1 and a.dtype.kind in "iu":
            self.axes.append(a.copy())
        return np.clip(a, low, high)


POLAR = [
    ("direct_polar_plot", "LUT dari amplitudo"),
    ("archimedean_spiral", "K=8"),
    ("fermat_spiral", "K=8; sudut akar waktu, bukan Fermat V7"),
    ("vogel_golden_spiral", "Sudut 2.39996323 rad; indeks mulai 1"),
    ("symmetric_dot_pattern", "Histogram simetri; tanpa dekoder"),
    ("hilbert_polar_map", "LUT dari fase dan amplitudo analitik"),
    ("poincare_polar_map", "Histogram pasangan; tanpa dekoder"),
    ("complex_fft_polar", "Koordinat bin frekuensi, bukan waktu; fase terkuantisasi"),
    ("learnable_polar_map", "16x32 tetap; tidak ada pembelajaran"),
    ("polar_sector_grid", "Koordinat baca pusat sektor, bukan seluruh piksel tulis"),
    ("concentric_ring", "8 cincin"),
    ("adaptive_polar_gaf", "Interpolasi 32 titik; min/max eksternal; diagonal bertumpuk"),
    ("polar_recurrence_plot", "Ambang biner; tanpa dekoder"),
    ("polar_scalogram", "CWT real pada cincin; invers aproksimasi"),
]


def circular(z):
    methods = {f"m{i}_{key}": note for i, (key, note) in enumerate(POLAR, 1)}
    names = set(methods) | {"_save_plane_rgba_png", "_load_plane_rgba_png"}
    for side in (64, 32):
        trace = TraceNumpy(side)
        env = extract("circular_mapping", names, {"np": trace}, side)
        for i, (key, note) in enumerate(methods.items(), 1):
            if side == 32 and i not in (3, 4):
                continue
            trace.axes.clear()
            out = env[key](z.copy())
            assert out["shape"] == (side, side) and out["disk_bytes"] > 0
            row = dict(group="circular", method=key, grid=f"{side}x{side}", N=len(z),
                       status="lossy" if out["rec"] is not None else "lossy_no_decoder",
                       note=note + "; PNG RGBA; tanpa resolusi kolisi",
                       **errors(z, out["rec"]))
            if out["coords"] is not None:
                # The notebook clips u then v, once per ring for m11.
                raw = tuple(np.concatenate(trace.axes[j::2]) for j in (1, 0))
                np.testing.assert_array_equal(np.clip(raw, 0, side-1), out["coords"])
                row.update(spatial(side, out["coords"], raw))
                if i != 8 and not row["collision_after"] and row["exact"]:
                    row["status"] = "conditional_polar"
                    row["note"] += "; perlu LUT identik dan koordinat unik"
            else:
                row["note"] += "; tidak ada lintasan sampel tunggal"
            yield row


GLOBAL = {
    "stft_mag_gl": ("lossy", "Fase hilang; Griffin-Lim seed 42"),
    "stft_complex": ("approx_numeric", "NPY real/imajiner dan panjang; ISTFT"),
    "cwt_morlet": ("lossy", "CWT real; gain rata-rata pita"),
    "swt_haar": ("approx_numeric", "NPY float32; ISWT"),
    "gasf": ("approx_numeric", "Invers diagonal [0,1]; min/max eksternal wajib"),
    "mtf": ("lossy_no_decoder", "Bin transisi; tanpa dekoder"),
    "recurrence_plot": ("lossy_no_decoder", "Ambang biner; tanpa dekoder"),
    "raster_gray8_png": ("lossy", "Kuantisasi uint8; min/max eksternal"),
    **{name + "_rgba_png": ("discrete_exact", "PNG RGBA float32; panjang tersimpan")
       for name in ("raster", "spiral", "morton", "hilbert")},
}


def global_maps(z):
    methods = {key + ("_encode_only" if status == "lossy_no_decoder" else "_roundtrip"):
               (status, note) for key, (status, note) in GLOBAL.items()}
    helpers = {"raster_indices", "spiral_indices", "morton_indices", "_morton_d2xy",
               "_morlet_cwt_fft", "_haar_swt", "_haar_iswt", "_generic_sfc_rgba_png_roundtrip"}
    env = extract("signal_to_image", helpers | set(methods), dict(np=np,
                  hilbert_indices=codec.hilbert_indices, encode_hilbert_png=codec.encode_hilbert_png,
                  decode_hilbert_png=codec.decode_hilbert_png,
                  rgba_array_to_hilbert_grid=codec.rgba_array_to_hilbert_grid))
    for key, (status, note) in methods.items():
        out = env[key](z.copy())
        assert out["disk_bytes"] > 0
        assert (out["rec"] is None) == (status == "lossy_no_decoder")
        row = dict(group="global", method=key, grid="x".join(map(str, out["shape"])),
                   N=len(z), status=status, note=note, **errors(z, out["rec"]))
        if "_png_" in key:
            side = out["shape"][0]
            coords = tuple(a[:len(z)] for a in env[key.split("_")[0]+"_indices"](side))
            row.update(spatial(side, coords), grid=f"{side}x{side}")
            assert out["mask"].sum() == len(z) and out["mask"][coords].all()
            if status == "discrete_exact":
                assert row["exact"]
        yield row


def final_maps(env, y, scale, z):
    for key in v7.KEYS:
        for side in (32, 64):
            coords = v7.coords(env, key, side, len(z))
            ideal = env["IDEAL"].get((key, side, len(z)))
            assert (ideal is not None) == (key in ("fermat_spiral", "vogel_spiral"))
            buf = io.BytesIO()
            rgba = env["encode_mapping_png"](y, buf, key, side, scale)
            with Image.open(io.BytesIO(buf.getvalue())) as image:
                assert image.mode == "RGBA"
                np.testing.assert_array_equal(np.asarray(image), rgba)
            grid, stored = env["rgba_to_grid"](rgba, key, len(z))
            assert stored == scale and grid[1].sum() == len(z) and grid[1][coords].all()
            assert grid[0][coords].tobytes() == z.tobytes()
            buf.seek(0)
            rec = env["decode_mapping_png"](buf, key, len(z), False)
            buf.seek(0)
            recovered = env["decode_mapping_png"](buf, key, len(z), True)
            assert rec.tobytes() == z.tobytes() and recovered.tobytes() == (z*scale).tobytes()
            np.testing.assert_allclose(recovered, y, atol=1e-6, rtol=2e-6)
            note = "Utama" if side == env["get_grid_size"](key, "eog") else "Alternatif"
            note += "; PNG RGBA z; scaled vs y setelah perkalian float32"
            if ideal is not None:
                note += "; resolver sel unik dan LUT identik wajib"
            yield dict(group="V7", method=key, grid=f"{side}x{side}", N=len(z),
                       status="discrete_exact" if ideal is None else "conditional_polar",
                       note=note, **spatial(side, coords, ideal), **errors(z, rec),
                       **errors(y, recovered, "scaled_"))


def prototypes(z):
    import tempfile
    import torch
    tree = ast.parse((ROOT / "src/test_lossless_eeg_image.py").read_text(encoding="utf-8-sig"))
    defs = [n for n in tree.body if isinstance(n, ast.FunctionDef)
            and n.name not in {"main", "evaluate_reconstruction"}]
    env = dict(globals(), torch=torch)
    exec(compile(ast.Module(body=defs, type_ignores=[]), "prototype", "exec"), env)
    with tempfile.TemporaryDirectory() as tmp:
        for key, ext in [("hilbert_png","png"),("complex_stft","npy")]:
            path = Path(tmp) / ("segment."+ext)
            dims = env["encode_"+key](z, path)
            rec = env["decode_"+key](path)
            row = dict(group="src",method=key,grid="x".join(map(str,dims)),N=len(z),
                       status="approx_numeric",note="Hann, panjang 1024, fase dipertahankan",**errors(z,rec))
            if ext=="png":
                row.update(spatial(32,tuple(a[:len(z)] for a in env["hilbert_indices"](32))),
                           status="discrete_exact",note="RGBA tanpa penskalaan tambahan")
                assert row["exact"]
            yield row


def base256_and_alpha(z):
    """Uji kuantisasi Fixed-Point 24-bit Base-256 RGBA (draft) & uji alpha=0 PNG (tanpa premultiplication)."""
    # 1. Fixed-point Base-256 24-bit RGBA (S_MAX=40, SPAN=80, Q_MAX=256^3-1)
    s_max, span, q_max = 40.0, 80.0, (256 ** 3) - 1
    rows, cols = codec.hilbert_indices(32)
    r_act, c_act = rows[:len(z)], cols[:len(z)]
    u = np.clip((z.astype(np.float64) + s_max) / span, 0.0, 1.0)
    q = np.round(u * q_max).astype(np.uint32)
    rgba = np.zeros((32, 32, 4), dtype=np.uint8)
    rgba[r_act, c_act, 0] = ((q >> 16) & 0xFF).astype(np.uint8)
    rgba[r_act, c_act, 1] = ((q >> 8) & 0xFF).astype(np.uint8)
    rgba[r_act, c_act, 2] = (q & 0xFF).astype(np.uint8)
    rgba[r_act, c_act, 3] = 255
    buf = io.BytesIO()
    Image.fromarray(rgba, mode="RGBA").save(buf, format="PNG", compress_level=1)
    png_bytes = buf.getbuffer().nbytes
    buf.seek(0)
    loaded = np.asarray(Image.open(buf).convert("RGBA"), dtype=np.uint8)
    np.testing.assert_array_equal(loaded, rgba)
    qr = ((loaded[r_act, c_act, 0].astype(np.uint32) << 16)
          | (loaded[r_act, c_act, 1].astype(np.uint32) << 8)
          | loaded[r_act, c_act, 2].astype(np.uint32))
    rec = ((qr.astype(np.float64) / q_max) * span - s_max).astype(np.float32)
    yield dict(
        group="draft", method="hilbert_base256_rgba_png", grid="32x32x4", N=len(z),
        status="approx_numeric",
        note=f"Kuantisasi 24-bit [-40,+40], PNG {png_bytes} B; bit-exact PNG integer, bukan float32",
        **spatial(32, (r_act, c_act)), **errors(z, rec),
    )

    # 2. Uji empiris straight-alpha PNG Pillow (alpha = 0, 128, 255 dengan RGB tak-nol)
    rng = np.random.default_rng(0)
    probe = rng.integers(0, 256, size=(32, 32, 4), dtype=np.uint8)
    probe[0, :, 3] = 0
    probe[1, :, 3] = 128
    probe[2, :, 3] = 255
    pbuf = io.BytesIO()
    Image.fromarray(probe, mode="RGBA").save(pbuf, format="PNG", compress_level=1)
    pbuf.seek(0)
    prec = np.asarray(Image.open(pbuf).convert("RGBA"), dtype=np.uint8)
    diff_alpha = int(np.abs(prec.astype(np.int32) - probe.astype(np.int32)).max())
    assert diff_alpha == 0
    yield dict(
        group="codec_probe", method="pillow_rgba_straight_alpha_png", grid="32x32x4", N=1024,
        status="discrete_exact",
        note=f"Uji alpha=0/128/255 + RGB acak; compress_level=1; {pbuf.getbuffer().nbytes} B; bebas premultiplication",
        unique=1024, collision_before=0, collision_after=0, oob=0, clipping=0,
        fill=1.0, jump=1.0, points=1024, maxae=0.0, mae=0.0, rmse=0.0, exact=True,
    )


def main():
    env = v7.load_functions()
    candidates = [
        ROOT / "Dataset/EOG/linear_synthetic.npy",
        ROOT / "pipeline/Dataset/EOG/linear_synthetic.npy",
    ]
    path = next((p for p in candidates if p.exists()), None)
    if path is None:
        raise FileNotFoundError(f"Dataset EOG tidak ditemukan di: {candidates}")
    y = np.load(path, allow_pickle=True).item()[0][0]
    scale = np.float32(env["compute_norm_scale"](y))
    z = y / scale
    assert y.dtype == z.dtype == np.float32 and z.shape == (512,)
    ref = np.genfromtxt(DATA / "contoh.csv", delimiter=",", names=True, dtype=np.float32)
    assert ref["y"].tobytes() == y.tobytes() and ref["z"].tobytes() == z.tobytes()
    rows = [*circular(z), *global_maps(z), *final_maps(env, y, scale, z)]
    assert len(rows) == 40 and not any(r.get("oob") for r in rows)
    rows.extend(prototypes(z))
    rows.extend(base256_and_alpha(z))
    for row in rows:
        if row["status"] in ("discrete_exact","conditional_polar"):
            assert row["exact"] and row["collision_after"] == 0
        row["status"] = {"discrete_exact":"Lossless Murni", "conditional_polar":"Lossless Bersyarat",
                         "lossy":"Lossy", "lossy_no_decoder":"Lossy (tanpa invers)",
                         "approx_numeric":"Lossy pada presisi bit (aproksimasi numerik)"}[row["status"]]
    text = io.StringIO()
    writer = csv.DictWriter(text, FIELDS, restval="NA", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    (DATA / "audit_reproduksi.csv").write_bytes(text.getvalue().encode("utf-8"))
    print(text.getvalue(), end="")


if __name__ == "__main__":
    main()
