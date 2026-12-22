"""Ilustrasi konsep, tanpa data hasil penelitian."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from generate_mapping_figures import load_functions, KEYS, NAMES, coords

OUT = Path(__file__).resolve().parents[1] / "figures/bab2"
INK = "#17324b"


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", facecolor="white", dpi=320)
    plt.close(fig)


def flow(name, texts, edges):
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.axis("off")
    for i, (x, y, text) in enumerate(texts):
        ax.text(x, y, text, ha="center", va="center", color=INK, fontsize=11,
                bbox=dict(boxstyle="round,pad=.6", fc="#f2f7fa", ec=INK))
    for i, j in edges:
        ax.annotate("", (texts[j][0], texts[j][1]+.1), (texts[i][0], texts[i][1]-.1),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
    save(fig, name)


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    flow("01_pustaka.png", [
        (.5,.92,"Rekonstruksi EEG melalui representasi dua dimensi"),
        (.15,.51,"Artefak dan data\nCroft & Barry • Jiang dkk.\nEEGdenoiseNet"),
        (.5,.51,"Geometri dan presisi\nHilbert • Sagan\nIEEE 754"),
        (.85,.51,"Pembelajaran fitur\nDnCNN • U-Net\nNormalisasi kelompok"),
        (.5,.09,"Pertanyaan bersama: apa yang dipertahankan dan apa yang dipelajari?")],
        [(0,i) for i in (1,2,3)]+[(i,4) for i in (1,2,3)])
    fig, axes = plt.subplots(1,2,figsize=(9,3.6),layout="constrained")
    for ax, bad in zip(axes,[False,True]):
        addresses=[0,1,1 if bad else 2,3]
        for i,j in enumerate(addresses):
            ax.text(.05,3-i,"abcd"[i],va="center")
            ax.annotate("",(.83,3-j),(.17,3-i),arrowprops=dict(
                arrowstyle="-|>",color="#993819" if bad and j==1 else INK,lw=2))
        for j,v in enumerate("ac–d" if bad else "abcd"):
            ax.text(.91,3-j,v,va="center",ha="center",bbox=dict(fc="white",ec=INK))
        ax.set(xlim=(0,1),ylim=(-.55,3.6),title="Tabrakan: c menimpa b" if bad else "Alamat berbeda: semua nilai tersimpan")
        ax.axis("off")
    save(fig,"02_integritas.png")
    env=load_functions()
    fig,axes=plt.subplots(2,3,figsize=(9,6),layout="constrained")
    for ax,k,title in zip(axes.flat,KEYS,NAMES):
        r,c=coords(env,k,8,32)
        ax.plot(c,r,color=INK,alpha=.23,linewidth=.8)
        sc=ax.scatter(c,r,c=np.arange(32),cmap="viridis",s=44)
        ax.set(xlim=(-.5,7.5),ylim=(7.5,-.5),aspect="equal",title=title,
               xlabel="Kolom",ylabel="Baris",xticks=[0,3,7],yticks=[0,3,7])
    fig.colorbar(sc,ax=axes,label="Indeks waktu",ticks=[0,10,20,31],shrink=.75)
    save(fig,"03_geometri.png")
    flow("04_kerangka.png",[(.5,.94,"Kandidat representasi 1D ke 2D"),
         (.25,.65,"Apakah semua nilai dapat dipulihkan?"),
         (.75,.65,"Siapa tetangga setiap sampel?"),
         (.25,.36,"Uji alamat, invers, dan byte"),
         (.75,.36,"Kepadatan dan jarak spasial"),
         (.5,.06,"Uji denoising terpisah: galat, korelasi, dan SNR")],
         [(0,1),(0,2),(1,3),(2,4),(3,5),(4,5)])


if __name__ == "__main__":
    main()
