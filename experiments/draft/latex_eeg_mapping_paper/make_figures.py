"""Generate publication figures from bundled aggregate CSVs; no invented signals."""
from pathlib import Path
import csv
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
NAMES = ["Hilbert", "Square spiral", "Morton", "Raster", "Fermat-labeled", "Vogel"]
COLORS = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#555555"]
MARKERS = ["o", "s", "^", "D", "v", "P"]


def rows(name):
    with (ROOT / "data" / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def save(fig, name):
    for extension in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{extension}", dpi=300, bbox_inches="tight",
                    facecolor="white")
    plt.close(fig)


def box(ax, x, y, w, h, text, color="#EAF2F8"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012",
                              facecolor=color, edgecolor="#455A64", linewidth=1))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9)


def arrow(ax, a, b):
    ax.annotate("", xy=b, xytext=a,
                arrowprops={"arrowstyle": "-|>", "color": "#455A64", "lw": 1.3})


def diagrams():
    fig, ax = plt.subplots(figsize=(10, 4.4))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    labels = ["Noisy EEG\n512 samples", "Spatial mapping\n+ float32 RGBA PNG",
              "Decode bytes\nAmplitude + mask", "Mini-DnCNN\nResidual estimation"]
    for i, label in enumerate(labels):
        x = .02 + .25 * i
        box(ax, x, .65, .20, .22, label)
        if i < 3:
            arrow(ax, (x + .20, .76), (x + .25, .76))
    box(ax, .77, .22, .20, .22, "Clean grid estimate\nY − predicted artifact", "#E8F3EC")
    box(ax, .40, .22, .25, .22, "PNG serialization\n+ inverse mapping", "#E8F3EC")
    box(ax, .02, .22, .25, .22, "Recovered 1D EEG\nSignal-domain evaluation", "#E8F3EC")
    arrow(ax, (.87, .65), (.87, .44))
    arrow(ax, (.77, .33), (.65, .33))
    arrow(ax, (.40, .33), (.27, .33))
    ax.text(.5, .04, "CNN input is decoded amplitude and mask, not RGBA color channels.",
            ha="center", fontsize=10)
    save(fig, "pipeline")

    fig, ax = plt.subplots(figsize=(10, 3.1))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    labels = ["Input\n2 channels", "Conv 3×3\n2 → 32\nGELU",
              "Conv 3×3\n32 → 64\nGN(8) + GELU",
              "Conv 3×3\n64 → 32\nGN(8) + GELU",
              "Conv 3×3\n32 → 1\nArtifact map"]
    for i, label in enumerate(labels):
        x = .015 + .20 * i
        box(ax, x, .33, .16, .43, label)
        if i < 4:
            arrow(ax, (x + .16, .545), (x + .20, .545))
    ax.text(.5, .93, "Mini-DnCNN: 38,049 trainable parameters", ha="center", fontsize=12)
    ax.text(.5, .13, "Clean estimate = noisy amplitude grid − artifact map\n"
            "Stride 1 and padding 1 throughout; GN = Group Normalization",
            ha="center", va="center", fontsize=10)
    save(fig, "architecture")


def charts():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained")
    for ax, artifact in zip(axes, ("EOG", "EMG")):
        vals = []
        for i in range(6):
            r = next(r for r in rows(f"{i+1:02}_summary.csv")
                     if r["Kontaminasi"].startswith(artifact))
            vals.append(float(r["Mean_CC_Denoised"]))
        ax.barh(NAMES, vals, color=COLORS, height=.65)
        for i, val in enumerate(vals):
            ax.text(val + .012, i, f"{val:.4f}", va="center", fontsize=9)
        ax.invert_yaxis()
        ax.set(xlim=(0, 1.04), xlabel="Mean correlation coefficient", title=artifact)
        ax.grid(axis="x", alpha=.2)
        ax.set_axisbelow(True)
    save(fig, "mapping_comparison")

    fig, axes = plt.subplots(2, 2, figsize=(10, 7), layout="constrained")
    for col, artifact in enumerate(("EOG", "EMG")):
        for i, name in enumerate(NAMES):
            detail = sorted(rows(f"{i+1:02}_{artifact.lower()}.csv"),
                            key=lambda r: float(r["SNR_Input_dB"]))
            x = [float(r["SNR_Input_dB"]) for r in detail]
            for row, key in enumerate(("CC_Denoised", "Delta_SNR_dB")):
                axes[row, col].plot(x, [float(r[key]) for r in detail],
                                   color=COLORS[i], marker=MARKERS[i],
                                   markersize=4, linewidth=1.3, label=name)
        axes[0, col].set(title=artifact, ylabel="Correlation coefficient", ylim=(0, 1))
        axes[1, col].set(ylabel="SNR improvement (dB)")
        for ax in axes[:, col]:
            ax.set(xlabel="Nominal input SNR (dB)", xticks=list(range(-7, 3)))
            ax.grid(alpha=.25)
    axes[1, 1].legend(fontsize=8, ncol=2)
    save(fig, "per_snr")


def main():
    OUT.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "pdf.fonttype": 42, "axes.spines.top": False,
                         "axes.spines.right": False})
    diagrams()
    charts()
    print("Created four figures in vector PDF and 300-dpi PNG from bundled CSVs.")


if __name__ == "__main__":
    main()
