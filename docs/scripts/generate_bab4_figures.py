"""Jalankan dengan Python dari direktori mana pun. Hanya inferensi CPU, tanpa pelatihan."""
import ast
import io
import json
import math
import sys

sys.dont_write_bytecode = True
import generate_mapping_figures as mapping
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
import pandas as pd
import torch

ROOT = mapping.ROOT
DATA = ROOT / "docs/data_bab4"
OUT = ROOT / "docs/figures/bab4"
KEYS, NAMES = mapping.KEYS, mapping.NAMES
ARTS = ("EOG", "EMG")
COLORS = ("#14629e", "#bc4c12", "#00806b", "#8054a0", "#af345f", "#897000")
METRICS = ("RMSE", "RRMSE_t", "RRMSE_s", "CC", "Delta_SNR_dB")
LABELS = ("RMSE", "RRMSE temporal", "RRMSE spektral", "CC", "ΔSNR (dB)")
plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "legend.frameon": False,
                     "figure.facecolor": "white", "axes.facecolor": "white"})


def save(fig, number):
    mapping.save(fig, f"tesis_{number:02}.png")


def axes(rows, cols, size, title, **kwargs):
    fig, axs = plt.subplots(rows, cols, figsize=size, layout="constrained", **kwargs)
    fig.suptitle(title, fontsize=14, weight="bold")
    return fig, axs


def wave(ax, x, title, color=COLORS[0]):
    ax.plot(x, color=color, lw=1.05)
    ax.set(title=title, xlim=(0, 511), xticks=[0, 128, 256, 384, 511])
    ax.grid(alpha=.2)


def examples(env):
    eg = pd.read_csv(DATA / "contoh.csv", dtype=np.float32)
    mixtures = {}
    for art in ARTS:
        folder = ROOT / "Dataset" / art
        clean = np.load(folder / "clean_eeg_all_epochs.npy")[0]
        np.testing.assert_array_equal(clean, eg.x)
        synthetic = np.load(folder / "linear_synthetic.npy", allow_pickle=True).item()
        mixtures[art] = {s: synthetic[s][0].copy() for s in (-7, 0, 2)}
        del synthetic
    np.testing.assert_array_equal(eg.y, mixtures["EOG"][0])
    fig, ax = axes(3, 1, (9, 5.7), "Komponen pasangan pertama • SNR 0 dB", sharex=True)
    wave(ax[0], clean, "EEG referensi")
    for i, art in enumerate(ARTS, 1):
        wave(ax[i], mixtures[art][0] - clean, f"Komponen {art} (campuran − referensi)", COLORS[i])
    fig.supylabel("Amplitudo")
    fig.supxlabel("Indeks sampel")
    save(fig, 1)

    fig, axs = axes(3, 2, (10, 6), "Pengaruh SNR terhadap campuran EEG", sharex=True, sharey=True)
    for j, art in enumerate(ARTS):
        for ax, (s, y) in zip(axs[:, j], mixtures[art].items()):
            wave(ax, y, f"EEG + {art}  •  {s} dB", COLORS[j+1])
    fig.supylabel("Amplitudo")
    fig.supxlabel("Indeks sampel")
    save(fig, 2)

    scale = np.float32(env["compute_norm_scale"](eg.y.to_numpy()))
    np.testing.assert_array_equal(eg.y / scale, eg.z)
    fig, axs = axes(2, 1, (9, 4.8), "Penskalaan campuran EEG + EOG • SNR 0 dB",
                    sharex=True, sharey=True)
    wave(axs[0], eg.y, "Sebelum penskalaan", COLORS[1])
    wave(axs[1], eg.z, f"Setelah pembagian dengan σ = {scale:.5f}".replace(".", ","), COLORS[2])
    fig.supylabel("Amplitudo")
    fig.supxlabel("Indeks sampel")
    save(fig, 3)
    fig, ax = plt.subplots(figsize=(9, 2.9), layout="constrained")
    mapping.trace(ax, eg.z, "Masukan ternormalisasi untuk enam pemetaan • EOG, 0 dB")
    save(fig, 4)
    return eg, scale


def grids(env, eg, scale):
    z = eg.z.to_numpy()
    for i, (key, name) in enumerate(zip(KEYS, NAMES)):
        side = env["get_grid_size"](key, "eog")
        fig, axs = axes(1, 2, (8.7, 4.1), name)
        mapping.panel(axs[0], env, key, z, small=True)
        axs[0].set_title("Lintasan 4 × 4")
        im = mapping.panel(axs[1], env, key, z)
        axs[1].set_title(f"Kisi {side} × {side} • 512 sampel")
        fig.colorbar(im, ax=axs[1], shrink=.8, label="Indeks sampel")
        save(fig, 5+i)
        buf = io.BytesIO()
        env["encode_mapping_png"](eg.y.to_numpy(), buf, key, side, scale)
        buf.seek(0)
        rec = env["decode_mapping_png"](buf, key, 512, True)
        np.testing.assert_array_equal(rec, eg.rec)
    for num, label in enumerate(("Indeks sampel", "Amplitudo ternormalisasi"), 11):
        fig, axs = axes(2, 3, (10, 6.6), label + " pada enam kisi • abu-abu: tidak aktif")
        for ax, key, name in zip(axs.flat, KEYS, NAMES):
            im = mapping.panel(ax, env, key, z, amplitude=num == 12)
            ax.set_title(name)
        fig.colorbar(im, ax=axs, shrink=.8, label=label)
        save(fig, num)
    fig, axs = axes(2, 1, (9, 4.9), "Pemetaan balik tanpa model • hasil identik untuk enam pemetaan",
                    sharex=True)
    wave(axs[0], eg.y, "Campuran dan rekonstruksi")
    axs[0].plot(rec, "--", color=COLORS[1], lw=1)
    axs[0].legend(["Campuran", "Rekonstruksi"], ncol=2, loc="upper right")
    axs[0].set_ylabel("Amplitudo")
    wave(axs[1], abs(rec - eg.y) * 1e7, "Galat mutlak setelah pemulihan skala", COLORS[2])
    axs[1].set(ylabel="Galat (×10⁻⁷)", xlabel="Indeks sampel")
    save(fig, 13)


@torch.inference_mode()
def features(env, eg):
    # Hanya definisi kelas model; sel pelatihan tidak dieksekusi.
    book = mapping.BOOKS[0]
    cells = json.loads(book.read_bytes())["cells"]
    src = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
    names = {"SEBlock2D", "DualPathDilatedBlock2D", "MiniDnCNN", "TemporalCNN", "MiniDnCNNV7"}
    classes = [n for n in ast.parse(src).body if isinstance(n, ast.ClassDef) and n.name in names]
    scope = dict(env, torch=torch, nn=torch.nn, math=math, HIDDEN=48, VARIANT="D")
    exec(compile(ast.Module(classes, []), str(book), "exec"), scope)
    model = scope["MiniDnCNNV7"]("raster", 32, 0.)
    path, = book.parent.rglob("eog_raster_42_best.pt")
    model.load_state_dict(torch.load(path, map_location="cpu", weights_only=True)["model"])
    model.eval()
    maps = []

    def capture_head(module, inputs, outputs):
        maps.extend([inputs[0][0, 0].numpy(), outputs[0, 0].numpy()])

    def capture_noise(module, inputs, outputs):
        maps.append(outputs[0, 0].numpy())

    model.spatial.head.register_forward_hook(capture_head)
    model.spatial.tail.register_forward_hook(capture_noise)
    model(torch.tensor(eg.z.to_numpy()[None]))
    expected = json.loads((DATA / "konvolusi.json").read_bytes())["gelu"]
    np.testing.assert_allclose(maps[1][0, 0], expected, atol=1e-6)
    fig, axs = axes(1, 3, (10.5, 4), "Cabang spasial Raster • EOG, seed 42, SNR 0 dB")
    for ax, a, title in zip(axs, maps, ["Amplitudo masukan", "GELU pertama • kanal 1", "Estimasi derau"]):
        bound = abs(a).max()
        im = ax.imshow(a, cmap="RdBu_r", vmin=-bound, vmax=bound, interpolation="nearest")
        ax.set(title=title, xlabel="Kolom", ylabel="Baris")
        fig.colorbar(im, ax=ax, orientation="horizontal", shrink=.9, pad=.05)
    save(fig, 14)


def architecture():
    mapping.diagram("tesis_15.png", "Mini-DnCNN V7 • aliran satu segmen", [
        (5, 7.3, 3.7, .72, "Masukan ternormalisasi z (512)"),
        (2.45, 5.85, 4.45, 1, "Spasial • 5 × H × H\nAmplitudo, masker, 3 kanal posisi"),
        (7.55, 5.85, 4.45, 1, "Temporal • 1 × 512\nFilter 1D (3, 9, 25) dan FFT"),
        (2.45, 4.25, 4.45, 1.1, "48 kanal • 6 blok residual dan SE\nDilasi 1, 2, 4, 8, 4, 2\nEstimasi derau: 1 × H × H"),
        (7.55, 4.25, 4.45, 1.1, "24 kanal • 4 blok residual\nDilasi 1, 4, 16, 32\nGabung dengan hasil FFT balik"),
        (2.45, 2.8, 4.45, .77, "Kurangi derau dan petakan balik\nSpasial s (512) • H = 32 atau 64"),
        (7.55, 2.8, 4.45, .77, "Kurangi derau dan perhalus\nTemporal t (512)"),
        (5, 1.55, 6.4, .65, "Gerbang [z, s, t] → Conv1D → GELU → Conv1D → sigmoid w"),
        (5, .45, 5.4, .65, "Keluaran (512) = w ⊙ s + (1 − w) ⊙ t")],
        [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 7), (6, 7), (7, 8)], 10, 8)


def histories(art, number):
    runs = pd.read_csv(DATA / "riwayat.csv")
    fig, axs = axes(3, 2, (10, 9), f"Pelatihan {art} • titik menandai epoch pilihan")
    for ax, key, name, book in zip(axs.flat, KEYS, NAMES, mapping.BOOKS):
        rows = runs[(runs.art == art) & (runs.key == key)].sort_values("seed")
        best = []
        for row, color in zip(rows.itertuples(), COLORS):
            path, = book.parent.rglob(f"history_{art.lower()}_{key}_{row.seed}.csv")
            h = pd.read_csv(path).set_index("epoch")
            np.testing.assert_allclose(h.loc[row.best, "val_score"], row.score)
            for field, style in [("loss", "-"), ("val_score", "--")]:
                ax.plot(h.index, h[field], style, lw=1.35, color=color)
                ax.scatter(row.best, h.loc[row.best, field], color=color, s=26, zorder=4)
            best.append(str(row.best))
        ax.set(title=name + " • epoch " + " / ".join(best), xlabel="Epoch")
        ax.grid(alpha=.23)
    handles = [Line2D([], [], color=c, label=f"Seed {s}") for c, s in zip(COLORS, rows.seed)]
    handles += [Line2D([], [], color=mapping.INK, ls=ls, label=t)
                for ls, t in [("-", "Kerugian latih"), ("--", "Skor validasi")]]
    fig.legend(handles=handles, loc="outside lower center", ncols=5)
    save(fig, number)


def performance():
    df = pd.read_csv(DATA / "inferensi_lokal.csv")
    assert set(df.Stage) == {"val", "test"}
    test = df[df.Stage == "test"]
    assert len(test) == 360 and not test.duplicated(["Artifact", "Key", "Seed", "SNR_Input_dB"]).any()
    for i, art in enumerate(ARTS):
        fig, axs = axes(3, 2, (10, 8.6), f"Metrik uji {art} menurut SNR masukan • rerata tiga seed")
        means = test[test.Artifact == art].groupby(["Key", "SNR_Input_dB"])[list(METRICS)].mean()
        for ax, field, label in zip(axs.flat, METRICS, LABELS):
            for key, name, color, marker in zip(KEYS, NAMES, COLORS, "os^DXv"):
                values = means.loc[key, field]
                ax.plot(values.index, values, marker=marker, ms=4, mfc="none", color=color,
                        lw=1.2, label=name)
            ax.set(title=label, xlabel="SNR masukan (dB)", xticks=range(-7, 3))
            ax.grid(alpha=.22)
        axs[2, 1].axis("off")
        axs[2, 1].legend(*axs[0, 0].get_legend_handles_labels(), loc="center", ncols=2)
        save(fig, 18+i)

    fig, axs = axes(3, 2, (10, 9), "Kinerja uji per pemetaan • rerata 10 SNR dan tiga seed")
    means = test.groupby(["Artifact", "Key"])[list(METRICS)].mean()
    for ax, field, label in zip(axs.flat, METRICS, LABELS):
        for j, art in enumerate(ARTS):
            values = means.loc[art, field].reindex(KEYS)
            ax.plot(values, np.arange(6)+(j-.5)*.24, "os"[j], color=COLORS[j], label=art)
        ax.set(yticks=range(6), yticklabels=NAMES, title=label, ylim=(5.5, -.5))
        ax.grid(alpha=.23)
    axs[2, 1].axis("off")
    axs[2, 1].legend(*axs[0, 0].get_legend_handles_labels(), loc="center", fontsize=13)
    save(fig, 24)


def predictions():
    with np.load(DATA / "contoh_uji.npz") as data:
        for i, art in enumerate(ARTS):
            clean, noisy = data[art+"_clean"], data[art+"_noisy"]
            fig, axs = axes(3, 2, (11, 8.4), f"Rekonstruksi satu segmen uji {art} • SNR −3 dB",
                            sharex=True, sharey=True)
            for ax, key, name in zip(axs.flat, KEYS, NAMES):
                pred = data[art+"_"+key]
                rmse = np.sqrt(np.mean((pred-clean)**2))
                ax.plot(noisy, color="#aab4c2", lw=.9, label="Campuran")
                ax.plot(clean, color=mapping.INK, lw=1.1, label="Referensi")
                ax.plot(pred, color=COLORS[1], lw=.9, label="Prediksi")
                ax.set(title=f"{name} • RMSE {rmse:.5f}".replace(".", ","), xlim=(0, 511),
                       xticks=[0, 128, 256, 384, 511])
                ax.grid(alpha=.2)
            fig.supylabel("Amplitudo")
            fig.supxlabel("Indeks sampel")
            fig.legend(*ax.get_legend_handles_labels(), loc="outside lower center", ncols=3)
            save(fig, 20+i)


def geometry(env):
    fig, axs = axes(2, 2, (8, 8), "Benturan sebelum koreksi koordinat • 512 titik")
    colors = ["#edf1f5", "#387998", "#cf411f"]
    for i, key in enumerate(KEYS[-2:]):
        for ax, side in zip(axs[i], [32, 64]):
            mapping.coords(env, key, side, 512)
            r, c = np.rint(env["IDEAL"][key, side, 512]).astype(int)
            counts = np.zeros((side, side), dtype=int)
            np.add.at(counts, (r, c), 1)
            ax.imshow(counts, cmap=ListedColormap(colors), vmin=0, vmax=2, interpolation="nearest")
            ax.set(title=f"{NAMES[i+4]} {side} × {side} • {512-np.count_nonzero(counts)} benturan",
                   xlabel="Kolom", ylabel="Baris")
    fig.legend(handles=[Patch(color=c, label=t) for c, t in zip(colors, ["Kosong", "1 titik", "≥ 2 titik"])],
               loc="outside lower center", ncols=3)
    save(fig, 22)
    g = pd.read_csv(DATA / "geometri.csv").set_index("mapping").loc[KEYS]
    fig, axs = axes(1, 3, (10.6, 4.1), "Galat pemetaan balik dan jarak antarsampel berurutan", sharey=True)
    for j, (ax, field, label) in enumerate(zip(axs, ["rmse", "maximum", "mean_distance"],
                                              ["RMSE (×10⁻⁸)", "Galat maks. (×10⁻⁷)", "Jarak rerata (piksel)"])):
        bars = ax.barh(NAMES, g[field]*[1e8, 1e7, 1][j], color=COLORS[j], height=.58)
        ax.bar_label(bars, fmt="%.3f", padding=4, fontsize=10)
        ax.set(title=label, xlim=(0, ax.get_xlim()[1]*1.3))
    axs[0].invert_yaxis()
    save(fig, 23)


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    mapping.OUT = OUT
    env = mapping.load_functions()
    eg, scale = examples(env)
    grids(env, eg, scale)
    features(env, eg)
    architecture()
    for i, art in enumerate(ARTS):
        histories(art, 16+i)
    predictions()
    geometry(env)
    performance()
    print("Selesai: tesis_01.png hingga tesis_24.png")


if __name__ == "__main__":
    main()
