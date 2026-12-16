"""Restore saved Kaggle outputs without executing experiment cells."""
from pathlib import Path
import json
import base64

root = Path(__file__).resolve().parent
path = root / "mini_dncnn_topo_v4_all6_superior.ipynb"
nb = json.loads(path.read_text(encoding="utf-8-sig"))
cells = nb["cells"]
events = json.loads((root / "outputs/mini-dncnn-topo-v4-all6-superior.log").read_text(encoding="utf-8-sig"))
markers = [(1, "Device Aktif"), (3, "=== VERIFIKASI"), (5, "Arsitektur Topology"), (7, "Dataset [EOG]"), (11, ">>> [EOG")]
streams = {i: [] for i, _ in markers}
current = None
for event in events:
    text = event["data"]
    if event["stream_name"] != "stdout":
        continue
    for i, marker in markers:
        if text.lstrip().startswith(marker):
            current = i
            break
    if current is not None:
        streams[current].append(text)
for i, lines in streams.items():
    assert lines and cells[i]["cell_type"] == "code", i
    cells[i]["outputs"] = [dict(output_type="stream", name="stdout", text=lines)]
assert any("SELESAI DALAM" in s for s in streams[11])
png = next((root / "outputs/mini_dncnn_topo_v4_all6_outputs").glob("perbandingan*.png")).read_bytes()
assert png.startswith(b"\x89PNG") and "plt.show" in "".join(cells[13]["source"])
cells[13]["outputs"] = [dict(output_type="display_data", metadata={}, data={"image/png": base64.b64encode(png).decode("ascii")})]
# Remove only the four replay/archive cells created during restoration.
if len(cells) != 14:
    expected = ("## 7. Tampilkan kembali", "# REPLAY ARSIP", '[{"stream_name"', "Mapping,")
    assert len(cells) == 18 and all(
        "".join(c["source"]).lstrip().startswith(prefix)
        for c, prefix in zip(cells[14:], expected)
    ), "Unexpected extra cells; preserving notebook."
    del cells[14:]
original_code = [i for i in range(14) if cells[i]["cell_type"] == "code"]
assert original_code == [1, 3, 5, 7, 9, 11, 13]
for i in original_code:
    if cells[i].get("metadata", {}).pop("execution_count_source", None):
        cells[i]["execution_count"] = None
tmp = path.with_suffix(".ipynb.tmp")
tmp.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
tmp.replace(path)
saved = json.loads(path.read_text(encoding="utf-8"))
assert all(saved["cells"][i]["outputs"] for i in (*streams, 13))
assert len(saved["cells"]) == 14
print("Verified embedded outputs:", list(streams), "and plot cell 13")
