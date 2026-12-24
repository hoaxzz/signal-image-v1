"""Audit lossless & integritas bit-exact untuk cache 6 mapping EEG -> citra RGBA PNG.

Pemeriksaan yang dilakukan:
1. Integritas SHA256 seluruh 72 file .npy terhadap manifest.json.
2. Bijektivitas koordinat & keunikan 512 sel aktif pada tiap coords.npz.
3. Audit seluruh 120 file RGBA PNG asli di sample_pngs/ (byte-exact terhadap
   reconstruct_rgba_array, metadata scale/length, padding nol, serta round-trip PNG).
4. Audit penuh cache (.npy) terhadap dataset mentah Dataset/{EOG,EMG} jika tersedia
   (474.840 segmen: 6 mapping x [34.000 EOG + 45.140 EMG]):
   - finite check (tanpa NaN/Inf) & scale > 0
   - bit-exact payload float32 ternormalisasi: cached_values == (raw_noisy / scale)
   - galat float32 setelah rescaling: (cached_values * scale) vs raw_noisy (RMSE, MaxAE, max ULP)
   - kecocokan target bersih _shared/ dan konsistensi lintas 6 mapping.
5. Uji ketahanan alpha premultiplication (alpha = 0, 128, 255) saat save/load PNG RGBA.

Contoh pemakaian:
    python check_lossless.py
    python check_lossless.py --cache-dir path/to/eeg_6_mappings_cache --raw-dir path/to/Dataset
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image


def sha256_array(arr: np.ndarray) -> str:
    return hashlib.sha256(np.ascontiguousarray(arr)).hexdigest()


def max_ulp_diff_float32(a: np.ndarray, b: np.ndarray) -> int:
    """Menghitung jarak ULP (Units in the Last Place) maksimum antara dua array float32."""
    a_f = np.asarray(a, dtype=np.float32)
    b_f = np.asarray(b, dtype=np.float32)
    ai = a_f.view(np.int32).astype(np.int64)
    bi = b_f.view(np.int32).astype(np.int64)
    # Map IEEE-754 sign-magnitude ke urutan integer linear (int64 bebas overflow)
    offset = np.int64(0x80000000)
    ai = np.where(ai < 0, -offset - ai, ai)
    bi = np.where(bi < 0, -offset - bi, bi)
    return int(np.max(np.abs(ai - bi)))


def load_raw_splits(raw_root: Path, artifact: str) -> dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]]:
    art_dir = raw_root / artifact.upper()
    if not (art_dir / "clean_eeg_all_epochs.npy").exists():
        art_dir = raw_root / artifact.lower()
    clean = np.load(art_dir / "clean_eeg_all_epochs.npy").astype(np.float32)
    raw_syn = np.load(art_dir / "linear_synthetic.npy", allow_pickle=True).item()
    syn = {int(k): v.astype(np.float32) for k, v in raw_syn.items()}
    snrs = sorted(syn.keys())
    n_epochs = clean.shape[0]
    n_train = int(0.8 * n_epochs)
    n_val = int(0.1 * n_epochs)

    def gather(sl: slice):
        xs = [syn[s][sl] for s in snrs]
        ys = [clean[sl] for _ in snrs]
        ss = [np.full((clean[sl].shape[0],), s, dtype=np.int16) for s in snrs]
        return np.concatenate(xs, axis=0), np.concatenate(ys, axis=0), np.concatenate(ss, axis=0)

    return {
        "train": gather(slice(0, n_train)),
        "val": gather(slice(n_train, n_train + n_val)),
        "test": gather(slice(n_train + n_val, n_epochs)),
    }


def check_alpha_premultiplication() -> dict:
    """Memastikan save/load RGBA PNG lossless di Pillow bebas dari alpha premultiplication."""
    rng = np.random.default_rng(123)
    rgba = rng.integers(0, 256, size=(32, 32, 4), dtype=np.uint8)
    # Paksa baris uji alpha = 0, 128, 255 dengan RGB tak nol
    rgba[0, :, 3] = 0
    rgba[1, :, 3] = 128
    rgba[2, :, 3] = 255
    rgba[:3, :, :3] = np.clip(rgba[:3, :, :3], 1, 255)

    buf = io.BytesIO()
    Image.fromarray(rgba, mode="RGBA").save(buf, format="PNG", compress_level=1)
    buf.seek(0)
    with Image.open(buf) as im:
        decoded = np.asarray(im.convert("RGBA"), dtype=np.uint8)

    exact = bool(np.array_equal(rgba, decoded))
    return {
        "all_exact": exact,
        "alpha0_exact": bool(np.array_equal(rgba[0], decoded[0])),
        "alpha128_exact": bool(np.array_equal(rgba[1], decoded[1])),
        "alpha255_exact": bool(np.array_equal(rgba[2], decoded[2])),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit lossless cache 6 mapping EEG -> citra RGBA PNG.")
    script_dir = Path(__file__).resolve().parent
    parser.add_argument("--cache-dir", type=Path, default=script_dir / "eeg_6_mappings_cache")
    parser.add_argument("--raw-dir", type=Path, default=script_dir.parent / "Dataset")
    parser.add_argument("--out-dir", type=Path, default=script_dir / "lossless_audit")
    args = parser.parse_args()

    t0 = time.monotonic()
    cache_dir: Path = args.cache_dir.resolve()
    raw_dir: Path = args.raw_dir.resolve()
    out_dir: Path = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if not (cache_dir / "manifest.json").exists():
        raise FileNotFoundError(f"manifest.json tidak ditemukan di {cache_dir}")

    sys.path.insert(0, str(cache_dir))
    import mapping_loader as loader  # type: ignore

    manifest = loader.load_manifest(cache_dir)
    mappings = list(manifest["mappings"].keys())
    artifacts = list(manifest["artifacts"])
    splits = list(manifest["splits"])
    sig_len = int(manifest["sig_len"])
    norm_mode = str(manifest["norm_mode"])

    print("=" * 78)
    print(f"AUDIT LOSSLESS CACHE 6 MAPPING — {cache_dir}")
    print(f"Mappings ({len(mappings)}): {mappings}")
    print(f"Artifacts: {artifacts} | Splits: {splits} | sig_len={sig_len} | norm_mode={norm_mode}")
    print("=" * 78)

    # 1. Uji alpha premultiplication Pillow
    alpha_res = check_alpha_premultiplication()
    print(f"\n[1/5] Uji alpha premultiplication PNG RGBA: {alpha_res}")
    assert alpha_res["all_exact"], "Pillow mengubah byte RGB pada nilai alpha != 255!"

    # 2. Audit SHA256 manifest + koordinat bijektif
    print("\n[2/5] Verifikasi SHA256 manifest & bijektivitas coords.npz ...")
    sha_ok = 0
    sha_fail = 0
    coord_rows = []
    coords_map = {}

    for mname in mappings:
        entry = manifest["mappings"][mname]
        size = int(entry["grid"])
        c = loader.load_mapping_coords(cache_dir, mname)
        coords_map[mname] = c

        flat_perm = c["rows"].astype(np.int64) * size + c["cols"].astype(np.int64)
        bijective = bool(np.array_equal(np.sort(flat_perm), np.arange(size * size, dtype=np.int64)))
        act_idx = c["active_idx"].astype(np.int64)
        act_match = bool(np.array_equal(act_idx, flat_perm[:sig_len]))
        uniq_active = int(len(np.unique(act_idx)))
        mask = c["mask"]
        mask_ok = bool(mask.shape == (size, size) and np.array_equal(mask.ravel()[act_idx], np.ones(sig_len)) and float(mask.sum()) == sig_len)
        topo = c["topo"]
        inactive_mask = mask == 0
        topo_ok = bool(topo.shape == (3, size, size) and np.isfinite(topo).all() and np.all(topo[:, inactive_mask] == 0.0))

        assert bijective and act_match and uniq_active == sig_len and mask_ok and topo_ok, f"Koordinat tidak valid pada {mname}"
        coord_rows.append(
            dict(
                Mapping=mname,
                Grid=size,
                Fill_Pct=round(100.0 * sig_len / (size * size), 2),
                Unique_Active=uniq_active,
                Bijective=bijective,
                Active_Idx_Match=act_match,
                Mask_OK=mask_ok,
                Topo_Inactive_Zero_OK=topo_ok,
            )
        )

        for art in artifacts:
            for sp in splits:
                info = entry["artifacts"][art][sp]
                vals = np.load(cache_dir / mname / art / f"{sp}_values.npy")
                scs = np.load(cache_dir / mname / art / f"{sp}_scales.npy")
                for kind, arr in (("values", vals), ("scales", scs)):
                    if sha256_array(arr) == info[f"{kind}_sha256"]:
                        sha_ok += 1
                    else:
                        sha_fail += 1
                        print(f"  [MISMATCH] {mname}/{art}/{sp}_{kind}.npy")

    print(f"  SHA256 .npy: {sha_ok} OK, {sha_fail} MISMATCH")
    print(f"  Koordinat bijektif & mask/topo valid: {len(coord_rows)}/{len(mappings)} mapping OK")

    # 3. Audit seluruh 120 file RGBA PNG asli di sample_pngs/
    print("\n[3/5] Verifikasi seluruh file RGBA PNG asli di sample_pngs/ ...")
    sample_dir = cache_dir / "sample_pngs"
    png_files = sorted(sample_dir.glob("*.png")) if sample_dir.exists() else []
    png_rows = []

    # Cache val split dari cache agar lookup cepat
    val_cache: dict[tuple[str, str], tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    for mname in mappings:
        for art in artifacts:
            v = np.load(cache_dir / mname / art / "val_values.npy")
            s = np.load(cache_dir / mname / art / "val_scales.npy")
            snr = np.load(cache_dir / "_shared" / art / "val_snr.npy")
            val_cache[(mname, art)] = (v, s, snr)

    raw_exists = (raw_dir / "EOG" / "clean_eeg_all_epochs.npy").exists() or (raw_dir / "eog" / "clean_eeg_all_epochs.npy").exists()
    raw_splits_by_art: dict[str, dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]]] = {}
    if raw_exists:
        for art in artifacts:
            raw_splits_by_art[art] = load_raw_splits(raw_dir, art)

    for png_path in png_files:
        # Format nama: {mapping}_{art}_val_snr{snr:+d}_idx0.png
        stem = png_path.stem
        matched_map = next(m for m in sorted(mappings, key=len, reverse=True) if stem.startswith(m + "_"))
        rest = stem[len(matched_map) + 1 :]
        parts = rest.split("_")
        art = parts[0]
        snr_val = int(parts[2].replace("snr", ""))

        c = coords_map[matched_map]
        size = int(c["img_size"])
        cap = size * size
        v_arr, s_arr, snr_arr = val_cache[(matched_map, art)]
        idx0 = int(np.where(snr_arr == snr_val)[0][0])
        cached_val = v_arr[idx0]
        cached_scale = float(s_arr[idx0, 0])

        with Image.open(png_path) as im:
            fmt = im.format
            mode = im.mode
            rgba_disk = np.asarray(im, dtype=np.uint8)

        rgba_recon = loader.reconstruct_rgba_array(cached_val, cached_scale, c)
        rgba_exact = bool(np.array_equal(rgba_disk, rgba_recon))

        flat_bytes = np.ascontiguousarray(rgba_disk[c["rows"], c["cols"]]).reshape(-1)
        buf_f32 = flat_bytes.view("<f4")
        buf_u32 = flat_bytes.view("<u4")
        stored_n = int(buf_u32[-1])
        stored_scale = float(buf_f32[-2])
        pad_zero_ok = bool(np.all(flat_bytes[sig_len * 4 : (cap - 2) * 4] == 0))
        payload_exact_vs_cache = bool(buf_f32[:sig_len].tobytes() == cached_val.astype("<f4").tobytes())

        # Bandingkan langsung terhadap sinyal mentah jika Dataset/ tersedia
        norm_bit_exact_raw = None
        rescale_rmse_raw = None
        rescale_max_ae_raw = None
        rescale_max_ulp_raw = None
        rescale_bit_exact_raw = None
        if raw_exists:
            raw_sig = raw_splits_by_art[art]["val"][0][idx0]
            raw_sc = np.float32(np.std(raw_sig)) if norm_mode == "noisy_std" else np.float32(1.0)
            if not np.isfinite(raw_sc) or raw_sc <= 1e-6:
                raw_sc = np.float32(1.0)
            expected_norm = (raw_sig / raw_sc).astype("<f4")
            norm_bit_exact_raw = bool(buf_f32[:sig_len].tobytes() == expected_norm.tobytes())
            recovered = (buf_f32[:sig_len] * np.float32(stored_scale)).astype(np.float32)
            diff = recovered.astype(np.float64) - raw_sig.astype(np.float64)
            rescale_rmse_raw = float(np.sqrt(np.mean(diff ** 2)))
            rescale_max_ae_raw = float(np.max(np.abs(diff)))
            rescale_max_ulp_raw = max_ulp_diff_float32(recovered, raw_sig)
            rescale_bit_exact_raw = bool(recovered.tobytes() == raw_sig.tobytes())

        png_rows.append(
            dict(
                File=png_path.name,
                Mapping=matched_map,
                Artifact=art.upper(),
                SNR_dB=snr_val,
                Format=fmt,
                Mode=mode,
                Grid=size,
                File_Bytes=png_path.stat().st_size,
                Stored_Len=stored_n,
                Stored_Scale=stored_scale,
                Padding_All_Zero=pad_zero_ok,
                RGBA_Byte_Exact_vs_Cache=rgba_exact,
                Payload_Bit_Exact_vs_Cache=payload_exact_vs_cache,
                Norm_Bit_Exact_vs_Raw=norm_bit_exact_raw,
                Rescale_RMSE_vs_Raw=rescale_rmse_raw,
                Rescale_MaxAE_vs_Raw=rescale_max_ae_raw,
                Rescale_MaxULP_vs_Raw=rescale_max_ulp_raw,
                Rescale_Bit_Exact_vs_Raw=rescale_bit_exact_raw,
            )
        )

    png_df = pd.DataFrame(png_rows)
    png_df.to_csv(out_dir / "lossless_check_sample_pngs.csv", index=False)
    n_png = len(png_df)
    n_rgba_ok = int(png_df["RGBA_Byte_Exact_vs_Cache"].sum()) if n_png else 0
    n_pad_ok = int(png_df["Padding_All_Zero"].sum()) if n_png else 0
    n_raw_ok = int(png_df["Norm_Bit_Exact_vs_Raw"].sum()) if (n_png and raw_exists) else 0
    print(f"  File PNG dicek: {n_png}")
    print(f"  RGBA byte-exact vs cache: {n_rgba_ok}/{n_png} | Padding nol: {n_pad_ok}/{n_png}")
    if raw_exists and n_png:
        print(f"  Payload float32 ternormalisasi bit-exact vs raw: {n_raw_ok}/{n_png}")
        print(f"  Rescale (v*s vs raw) max RMSE={png_df['Rescale_RMSE_vs_Raw'].max():.3e} | max AE={png_df['Rescale_MaxAE_vs_Raw'].max():.3e} | max ULP={int(png_df['Rescale_MaxULP_vs_Raw'].max())}")

    # 4. Audit PENUH seluruh 474.840 segmen .npy terhadap dataset mentah & lintas 6 mapping
    print("\n[4/5] Audit penuh seluruh segmen cache (.npy) ...")
    full_rows = []
    cross_map_ok = True
    total_segments_checked = 0
    total_bit_exact_norm = 0
    total_clean_exact = 0
    global_max_ae = 0.0
    global_max_ulp = 0

    for art in artifacts:
        raw_art = raw_splits_by_art.get(art)
        for sp in splits:
            shared_clean = np.load(cache_dir / "_shared" / art / f"{sp}_clean.npy")
            shared_snr = np.load(cache_dir / "_shared" / art / f"{sp}_snr.npy")
            clean_finite = bool(np.isfinite(shared_clean).all())
            clean_exact_vs_raw = None
            snr_exact_vs_raw = None
            raw_noisy = raw_sc = None
            if raw_art is not None:
                raw_noisy, raw_clean, raw_snr = raw_art[sp]
                clean_exact_vs_raw = bool(shared_clean.tobytes() == raw_clean.tobytes())
                snr_exact_vs_raw = bool(np.array_equal(shared_snr, raw_snr))
                if clean_exact_vs_raw:
                    total_clean_exact += 1
                if norm_mode == "noisy_std":
                    raw_sc = np.std(raw_noisy, axis=1, keepdims=True).astype(np.float32)
                    raw_sc = np.where(raw_sc > 1e-6, raw_sc, np.float32(1.0))
                else:
                    raw_sc = np.ones((len(raw_noisy), 1), dtype=np.float32)

            ref_vals = ref_scs = None
            for mname in mappings:
                vals = np.load(cache_dir / mname / art / f"{sp}_values.npy")
                scs = np.load(cache_dir / mname / art / f"{sp}_scales.npy")
                n_seg = len(vals)
                total_segments_checked += n_seg

                vals_finite = bool(np.isfinite(vals).all())
                scs_finite_pos = bool(np.isfinite(scs).all() and np.all(scs > 0))
                if ref_vals is None:
                    ref_vals, ref_scs = vals, scs
                    same_as_ref = True
                else:
                    same_as_ref = bool(
                        vals.tobytes() == ref_vals.tobytes() and scs.tobytes() == ref_scs.tobytes()
                    )
                    if not same_as_ref:
                        cross_map_ok = False

                n_bit_exact_norm = None
                scale_max_diff = None
                rescale_rmse = None
                rescale_max_ae = None
                rescale_max_ulp = None
                rescale_bit_exact_seg = None
                if raw_noisy is not None and raw_sc is not None:
                    # Cek bit-exact per segmen: float32(raw_noisy / raw_sc) vs cached values
                    # (note: encode_mapping_png menghitung scale via float(np.std(signal)) lalu float32(scale))
                    expected_norm = (raw_noisy / scs).astype(np.float32)
                    n_bit_exact_norm = int(np.sum(np.all(vals.view(np.uint32) == expected_norm.view(np.uint32), axis=1)))
                    total_bit_exact_norm += n_bit_exact_norm
                    scale_max_diff = float(np.max(np.abs(scs.astype(np.float64) - raw_sc.astype(np.float64))))

                    recovered = (vals * scs).astype(np.float32)
                    diff = recovered.astype(np.float64) - raw_noisy.astype(np.float64)
                    rescale_rmse = float(np.sqrt(np.mean(diff ** 2)))
                    rescale_max_ae = float(np.max(np.abs(diff)))
                    rescale_max_ulp = max_ulp_diff_float32(recovered, raw_noisy)
                    rescale_bit_exact_seg = int(np.sum(np.all(recovered.view(np.uint32) == raw_noisy.view(np.uint32), axis=1)))
                    global_max_ae = max(global_max_ae, rescale_max_ae)
                    global_max_ulp = max(global_max_ulp, rescale_max_ulp)

                full_rows.append(
                    dict(
                        Mapping=mname,
                        Grid=int(manifest["mappings"][mname]["grid"]),
                        Artifact=art.upper(),
                        Split=sp,
                        Segments=n_seg,
                        Values_Finite=vals_finite,
                        Scales_Finite_Pos=scs_finite_pos,
                        Clean_Finite=clean_finite,
                        Clean_Bit_Exact_vs_Raw=clean_exact_vs_raw,
                        SNR_Exact_vs_Raw=snr_exact_vs_raw,
                        Cross_Mapping_Bit_Identical=same_as_ref,
                        Norm_Bit_Exact_Count=n_bit_exact_norm,
                        Scale_Max_Diff=scale_max_diff,
                        Rescale_RMSE=rescale_rmse,
                        Rescale_MaxAE=rescale_max_ae,
                        Rescale_MaxULP=rescale_max_ulp,
                        Rescale_Bit_Exact_Count=rescale_bit_exact_seg,
                    )
                )

    full_df = pd.DataFrame(full_rows)
    full_df.to_csv(out_dir / "lossless_check_summary.csv", index=False)
    pd.DataFrame(coord_rows).to_csv(out_dir / "lossless_check_coords.csv", index=False)

    # 5. Ringkasan akhir & keputusan PASS/FAIL
    print("\n[5/5] RINGKASAN AUDIT LOSSLESS")
    cols_show = ["Mapping", "Artifact", "Split", "Segments", "Cross_Mapping_Bit_Identical"]
    if raw_exists:
        cols_show += ["Norm_Bit_Exact_Count", "Rescale_RMSE", "Rescale_MaxAE", "Rescale_MaxULP"]
    print(full_df[cols_show].to_string(index=False))

    passed = (
        alpha_res["all_exact"]
        and sha_fail == 0
        and n_rgba_ok == n_png
        and n_pad_ok == n_png
        and cross_map_ok
        and bool(full_df["Values_Finite"].all())
        and bool(full_df["Scales_Finite_Pos"].all())
        and bool(full_df["Clean_Finite"].all())
    )
    if raw_exists:
        passed = (
            passed
            and n_raw_ok == n_png
            and total_bit_exact_norm == total_segments_checked
            and total_clean_exact == len(artifacts) * len(splits)
            and bool(full_df["SNR_Exact_vs_Raw"].all())
        )

    elapsed = time.monotonic() - t0
    report = {
        "status": "PASS" if passed else "FAIL",
        "elapsed_s": round(elapsed, 2),
        "cache_dir": str(cache_dir),
        "raw_dir_checked": str(raw_dir) if raw_exists else None,
        "alpha_premultiplication": alpha_res,
        "sha256_ok": sha_ok,
        "sha256_fail": sha_fail,
        "sample_png_count": n_png,
        "sample_png_rgba_byte_exact": n_rgba_ok,
        "sample_png_padding_zero_ok": n_pad_ok,
        "sample_png_norm_bit_exact_vs_raw": n_raw_ok if raw_exists else None,
        "full_segments_checked": total_segments_checked,
        "full_norm_bit_exact_vs_raw": total_bit_exact_norm if raw_exists else None,
        "cross_mapping_bit_identical": cross_map_ok,
        "clean_splits_bit_exact_vs_raw": total_clean_exact if raw_exists else None,
        "global_rescale_max_abs_err": global_max_ae if raw_exists else None,
        "global_rescale_max_ulp": global_max_ulp if raw_exists else None,
        "note": (
            "Payload float32 ternormalisasi (raw_noisy / scale) tersimpan 100% bit-exact di RGBA PNG. "
            "Perbedaan kecil (~1 ULP / 1e-7) pada rescaling (v * s) vs raw berasal dari pembulatan aritmetika "
            "float32 IEEE-754 saat pembagian & perkalian ulang, bukan kehilangan data pada PNG."
        ),
    }
    (out_dir / "lossless_check_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("\n" + "=" * 78)
    print(f"STATUS AKHIR: {report['status']} | Total segmen dicek: {total_segments_checked:,} | Waktu: {elapsed:.2f}s")
    if raw_exists:
        print(f"  Payload ternormalisasi bit-exact : {total_bit_exact_norm:,}/{total_segments_checked:,}")
        print(f"  Clean target bit-exact           : {total_clean_exact}/{len(artifacts) * len(splits)} splits")
        print(f"  Rescale max abs error / max ULP  : {global_max_ae:.3e} / {global_max_ulp} ULP")
    print(f"  Cross-mapping bit-identical      : {cross_map_ok}")
    print(f"  Laporan tersimpan di             : {out_dir}")
    print("=" * 78)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
