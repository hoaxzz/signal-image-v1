"""Visualisasi BAB III. Jalankan dari direktori mana pun; tanpa pelatihan."""
from pathlib import Path
from functools import lru_cache
from typing import Union
import ast
import io
import json
import math
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/figures"
BOOKS = sorted((ROOT / "experiments/bismillah-final-v7").glob("mini-*/*.ipynb"))
KEYS = ["raster", "morton", "hilbert", "square_spiral", "fermat_spiral", "vogel_spiral"]
NAMES = ["Raster", "Morton / Z-Order", "Hilbert", "Square Spiral", "Fermat Spiral", "Vogel Spiral"]
SLUGS = ["raster", "morton", "hilbert", "square_spiral", "fermat_spiral", "vogel"]
INK = "#17324b"
ACCENT = "#04695e"
plt.rcParams.update({"font.size": 10, "axes.titleweight": "bold", "text.color": INK,
                     "axes.labelcolor": INK, "axes.spines.top": False, "axes.spines.right": False})


def load_functions():
    # Compile only the named definitions; never run the notebook/training cells.
    names = {"_hilbert_rot", "_hilbert_d2xy", "_resolve_unique_coords", "get_mapping_indices",
             "get_grid_size", "compute_norm_scale", "encode_mapping_png", "decode_mapping_png",
             "rgba_to_grid", "get_topology_coord_channels"}
    assert len(BOOKS) == 6
    reference = None
    for key, path in zip(KEYS, BOOKS):
        cells = json.loads(path.read_bytes())["cells"]
        code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
        assert f'MAPPING = "{key}"' in code
        defs = [d for d in ast.parse(code).body if isinstance(d, ast.FunctionDef) and d.name in names]
        assert {d.name for d in defs} == names
        module = ast.Module(body=defs, type_ignores=[])
        assert reference is None or reference == ast.dump(module)
        reference = ast.dump(module)
    env = dict(np=np, math=math, io=io, lru_cache=lru_cache, Image=Image, IDEAL={},
               GRID_POLICY="geometry_adaptive", NORM_MODE="noisy_std", Path=Path,
               PngTarget=Union[Path, str, io.BytesIO])
    exec(compile(module, "V7:koordinat", "exec"), env)
    return env


def coords(env, key, side, n):
    r, c = env["get_mapping_indices"](key, side, n)
    assert ((r >= 0) & (r < side) & (c >= 0) & (c < side)).all()
    assert np.array_equal(np.sort(r*side+c), np.arange(side**2))
    return r[:n], c[:n]


def save(fig, name):
    fig.savefig(OUT / name, dpi=320, bbox_inches="tight", pad_inches=.13, facecolor="white")
    plt.close(fig)


def diagram(name, title, boxes, edges, width, height):
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set(xlim=(0,width), ylim=(0,height))
    ax.axis("off")
    ax.set_title(title, pad=10, fontsize=14)
    for i, (x,y,w,h,text) in enumerate(boxes):
        color = ACCENT if i in (0,len(boxes)-1) else INK
        ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=.026,rounding_size=.08",
                                    lw=1.2,edgecolor=color,facecolor="#eff7f6" if color==ACCENT else "#f3f6fa"))
        ax.text(x,y,text,ha="center",va="center",color=color,fontsize=10)
    for i,j in edges:
        x,y,w,h,_ = boxes[i]
        X,Y,W,H,_ = boxes[j]
        if y == Y:
            sign = np.sign(X-x)
            a,b = (x+sign*w/2,y),(X-sign*W/2,Y)
        else:
            a,b = (x,y-h/2),(X,Y+H/2)
        ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.25,color=ACCENT))
    save(fig,name)


def panel(ax, env, key, signal, small=False, amplitude=False):
    side = 4 if small else env["get_grid_size"](key,"eog")
    n = 16 if small else len(signal)
    r,c = coords(env,key,side,n)
    a = np.full((side,side),np.nan)
    a[r,c] = signal[:n] if amplitude else np.arange(n)
    cmap = plt.get_cmap("RdBu_r" if amplitude else "viridis").copy()
    cmap.set_bad("#e4e8ed")
    bound = abs(signal).max()
    im = ax.imshow(a, cmap=cmap, norm=Normalize(-bound,bound) if amplitude else Normalize(0,n-1),
                   interpolation="nearest", origin="upper")
    ticks = range(4) if small else [0,side//2,side-1]
    ax.set(xticks=ticks,yticks=ticks,xlabel="Kolom",ylabel="Baris")
    if small:
        for k in range(1,n):
            # Show direction; bends prevent two long links from completely coinciding.
            ax.annotate("",(c[k],r[k]),(c[k-1],r[k-1]),arrowprops=dict(
                arrowstyle="-|>",color="white",lw=1.35,shrinkA=9,shrinkB=10,
                connectionstyle="arc3,rad=.12",mutation_scale=12))
        for k in range(n):
            ax.text(c[k],r[k],str(k),ha="center",va="center",fontsize=10,
                    bbox=dict(boxstyle="circle,pad=.24",fc="white",ec=INK,lw=.7))
    return im


def trace(ax, x, title):
    ax.plot(np.arange(len(x)),x,lw=1.1,color=ACCENT)
    ax.set(xlim=(0,len(x)-1),xlabel="Indeks sampel k",ylabel="Amplitudo terstandardisasi",title=title)
    ax.grid(alpha=.2)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    env = load_functions()
    # The NumPy object file must be the trusted, local synthetic dataset.
    base = ROOT / "Dataset/EOG"
    x = np.load(base/"clean_eeg_all_epochs.npy")[0]
    y = np.load(base/"linear_synthetic.npy",allow_pickle=True).item()[0][0]
    scale = np.float32(env["compute_norm_scale"](y))
    z = y/scale
    steps = ["EEG, EOG, EMG\nsegmen 512 titik","Z-score terpisah\nper segmen","Pemasangan dan\ncampuran 10 SNR",
             "Pembagian indeks\n80% / 10% / sisa","Skala dari EEG\nberderau","Pemetaan, PNG\ndan dekode",
             "Dua cabang dan\npemetaan balik","Fusi dan pemulihan\nskala target","Metrik validasi\nper SNR dan seed"]
    diagram("01_alur_penelitian.png","Tahapan penelitian",
            [(1.6+3.3*(i%3 if i//3!=1 else 2-i%3),4.4-1.75*(i//3),2.85,1.05,t)
             for i,t in enumerate(steps)],[(i,i+1) for i in range(8)],9.8,5.3)
    fig,axes=plt.subplots(2,1,figsize=(9,4.6),layout="constrained")
    trace(axes[0],x,"Referensi EEG • segmen latih 0")
    trace(axes[1],y,"Campuran EEG dan EOG • SNR 0 dB")
    save(fig,"02_sinyal_eeg_1d.png")
    for i,key in enumerate(KEYS):
        side=env["get_grid_size"](key,"eog")
        assert side==env["get_grid_size"](key,"emg")== (32 if i<4 else 64)
        r,c=coords(env,key,4,16)
        ids=np.empty((4,4),int)
        ids[r,c]=np.arange(16)
        print(key,ids.tolist())
        for size in (32,64):
            rows,cols=coords(env,key,size,512)
            buf=io.BytesIO()
            rgba=env["encode_mapping_png"](y,buf,key,size,scale)
            grid,s=env["rgba_to_grid"](rgba,key,512)
            assert s==scale and grid[1].sum()==512 and np.array_equal(grid[0,rows,cols],z)
            buf.seek(0)
            assert env["decode_mapping_png"](buf,key,512,False).tobytes()==z.tobytes()
            buf.seek(0)
            restored=env["decode_mapping_png"](buf,key,512,True)
            np.testing.assert_allclose(restored,y,rtol=2e-6,atol=1e-6)
        fig,axes=plt.subplots(1,2,figsize=(8.7,4.4),layout="constrained")
        panel(axes[0],env,key,z,small=True)
        axes[0].set_title("Ilustrasi • 16 indeks")
        im=panel(axes[1],env,key,z)
        axes[1].set_title(f"Kisi aktual • {side} × {side}")
        fig.colorbar(im,ax=axes[1],shrink=.75,label="Indeks k",ticks=[0,128,256,384,511])
        fig.suptitle(NAMES[i]+"  |  arah panah mengikuti waktu",fontsize=13)
        save(fig,f"{i+4:02}_{SLUGS[i]}_mapping.png")
    fig,axes=plt.subplots(2,3,figsize=(11,7.4),layout="constrained")
    for ax,key,name in zip(axes.flat,KEYS,NAMES):
        im=panel(ax,env,key,z)
        size=env["get_grid_size"](key,"eog")
        ax.set_title(f"{name} • {size}×{size}",fontsize=11)
    fig.colorbar(im,ax=axes,shrink=.8,label="Indeks temporal k",ticks=[0,128,256,384,511])
    fig.suptitle("Satu segmen EEG–EOG • 512 titik | abu-abu: posisi tidak aktif",fontsize=14)
    save(fig,"10_perbandingan_mapping.png")
    r,c=coords(env,"morton",32,512)
    grid=np.zeros((32,32),dtype=np.float32)
    grid[r,c]=z
    for inverse in (False,True):
        fig,axes=plt.subplots(1,2,figsize=(10,3.6),layout="constrained",gridspec_kw={"width_ratios":[1,2] if inverse else [2,1]})
        image,line=axes if inverse else axes[::-1]
        im=panel(image,env,"morton",z,amplitude=True)
        image.set_title("Morton • amplitudo")
        fig.colorbar(im,ax=image,shrink=.72,label="Nilai z")
        recovered=grid[r,c]*scale
        trace(line,recovered if inverse else z,"Urutan dan skala dipulihkan" if inverse else "Masukan setelah penskalaan")
        if inverse:
            line.plot(y,ls="--",color=INK,lw=.7,label="Sebelum pemetaan")
            line.lines[0].set_label("Hasil invers")
            line.legend(fontsize=8)
        save(fig,"11_inverse_mapping.png" if inverse else "03_transformasi_1d_ke_2d.png")
    boxes=[(5,7.55,4.5,.72,"Vektor hasil dekode • B × 512"),
           (2.45,6.15,4.35,.94,"Kisi, masker, posisi dan fase\nB × 5 × H × H"),
           (7.55,6.15,4.35,.94,"Deret waktu\nB × 1 × 512"),
           (2.45,4.65,4.35,.94,"Konvolusi 2D, 6 blok ganda,\natensi kanal dan estimasi derau"),
           (7.55,4.65,4.35,.94,"Konvolusi 1D multiskala, 4 blok\nresidual dan penyaringan spektrum"),
           (2.45,3.15,4.35,.94,"Pengurangan derau dan invers\nspasial • B × 512"),
           (7.55,3.15,4.35,.94,"Pengurangan dan koreksi residual\ntemporal • B × 512"),
           (5,1.75,6.2,.80,"Gerbang: masukan dan dua prediksi • B × 3 × 512"),
           (5,.48,5,.70,"Fusi dan pemulihan skala • B × 512")]
    diagram("12_arsitektur_model.png","MiniDnCNN V7 • varian D",boxes,
            [(0,1),(0,2),(1,3),(2,4),(3,5),(4,6),(5,7),(6,7),(7,8)],10,8.2)


if __name__ == "__main__":
    main()
