"""Render the six thesis diagrams without touching earlier illustrations."""
from pathlib import Path
from textwrap import fill

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon


OUT = Path(__file__).resolve().parents[1] / "figures" / "bab3"
INK = "#16354b"
TEAL = "#12625d"


def render(name, rows, edges):
    """Each row contains a central label or two parallel labels."""
    fig, ax = plt.subplots(figsize=(8, 1.04 * len(rows)))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(-4, 4), ylim=(len(rows) - .5, -.5))
    ax.axis("off")
    nodes = {}
    for y, row in enumerate(rows):
        for x, label in zip((0,) if len(row) == 1 else (-1.94, 1.94), row):
            key, text = label.split(":", 1)
            nodes[key] = (x, y)
            highlight = y in (0, len(rows) - 1)
            width = 3.48 if x else 5.8
            if key == "decision":
                box = Polygon([(0, y - .39), (2.55, y), (0, y + .39), (-2.55, y)],
                              facecolor="#fff3d6", edgecolor="#885b18")
            else:
                box = FancyBboxPatch((x - width / 2, y - .29), width, .58,
                                     boxstyle="round,pad=0.015,rounding_size=0.09",
                                     facecolor="#def3ef" if highlight else "#edf4fa",
                                     edgecolor=TEAL if highlight else INK)
            box.set_linewidth(1.25)
            ax.add_patch(box)
            if not x and "\n" not in text:
                text = fill(text, width=44)
            ax.text(x, y, text, ha="center", va="center", color=INK, fontsize=11,
                    fontweight="bold" if highlight else "normal")
    for edge in edges:
        source, target, *caption = edge.split(":")
        x, y = nodes[source]
        u, v = nodes[target]
        start = (x, y + .305)
        end = (u, v - (.39 if target == "decision" else .305))
        if source == "decision":
            start = ((-2.55 if u < 0 else 2.55), y)
        if caption:
            ax.text(u * 1.5, y + .39, caption[0], ha="center", color=INK, fontsize=10)
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=13,
                                     color=INK, linewidth=1.2, shrinkA=1, shrinkB=1))
    fig.savefig(OUT / f"tesis_{name}.png", dpi=330, facecolor="white")
    plt.close(fig)


def chain(name, labels):
    rows = [[f"{i}:{label}"] for i, label in enumerate(labels)]
    render(name, rows, [f"{i}:{i+1}" for i in range(len(rows) - 1)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    chain("01_penelitian", [
        "Kajian pustaka dan pengumpulan data EEGdenoiseNet",
        "Persiapan, pencampuran, pembagian dan normalisasi",
        "Eksplorasi representasi dan pemeriksaan invers",
        "Perancangan MiniDnCNN V7 D untuk enam pemetaan",
        "Pelatihan dan seleksi bobot pada validasi Kaggle",
        "Inferensi lokal pada data uji dengan bobot terpilih",
        "Evaluasi per artefak, tingkat SNR dan inisialisasi",
    ])
    render("02_prapemrosesan", [
        ["a:EEG, EOG dan EMG • 512 titik per segmen"],
        ["b:Standardisasi setiap segmen secara terpisah"],
        ["c:EEG dan EOG\n3.400 pasangan", "d:EEG dan EMG\n4.514 pasangan"],
        ["e:Pencampuran per pasangan pada sepuluh tingkat SNR"],
        ["f:Pembagian menurut indeks EEG dalam setiap tugas\nLatih, validasi dan uji"],
        ["g:Normalisasi per campuran dan penyimpanan skala"],
    ], ["a:b", "b:c", "b:d", "c:e", "d:e", "e:f", "f:g"])
    render("03_transformasi", [
        ["a:Deret ternormalisasi dan ukuran kisi"],
        ["b:Susun alamat diskret atau proyeksikan titik spiral\nBulatkan dan batasi proyeksi pada kisi"],
        ["decision:Sel sudah terisi?"],
        ["c:Cari sel bebas terdekat\ndari titik ideal", "d:Pertahankan alamat"],
        ["e:Tandai sel dan catat alamat menurut indeks waktu"],
        ["f:Setelah 512 titik, lengkapi alamat untuk isian dan metadata"],
        ["g:Kemas bita sebagai PNG RGBA"],
    ], ["a:b", "b:decision", "decision:c:Ya", "decision:d:Tidak", "c:e", "d:e", "e:f", "f:g"])
    render("04_invers", [
        ["a:PNG RGBA dan konfigurasi pemetaan"],
        ["b:Baca bita menurut urutan alamat yang sama"],
        ["c:Pisahkan 512 nilai aktif, isian, skala dan panjang"],
        ["d:Periksa kesamaan bita\nderet ternormalisasi", "e:Pulihkan skala dan ukur\ngalat terhadap campuran"],
        ["f:Verifikasi integritas penyimpanan dan ketelitian numerik"],
    ], ["a:b", "b:c", "c:d", "c:e", "d:f", "e:f"])
    render("05_arsitektur", [
        ["a:Campuran ternormalisasi • 512 titik"],
        ["b:Kisi amplitudo, masker\ndan tiga kanal posisi", "c:Deret waktu satu dimensi"],
        ["d:Konvolusi spasial, enam blok\nresidual dan atensi kanal", "e:Filter multiskala, empat blok\nresidual dan jalur Fourier"],
        ["f:Pengurangan derau dan\npembacaan menurut waktu", "g:Pengurangan derau dan\nkoreksi temporal"],
        ["h:Gerbang per titik berdasarkan masukan dan kedua prediksi"],
        ["i:Pemulihan skala dan keluaran EEG"],
    ], ["a:b", "a:c", "b:d", "c:e", "d:f", "e:g", "f:h", "g:h", "h:i"])
    chain("06_pelatihan_pengujian", [
        "Tetapkan pemetaan, jenis artefak dan inisialisasi",
        "Latih pada bagian latih • AdamW dan pembaruan EMA",
        "Validasi Kaggle setiap epoch • bobot langsung dan EMA",
        "Simpan bobot dengan skor terendah selama pelatihan",
        "Muat bobot terpilih dalam mode evaluasi lokal",
        "Periksa ulang validasi tanpa seleksi tambahan",
        "Uji lokal pada indeks terpisah tanpa pembaruan bobot",
        "Ringkas metrik menurut SNR dan inisialisasi",
    ])


if __name__ == "__main__":
    main()
