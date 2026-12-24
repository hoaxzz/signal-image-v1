"""Import output Kaggle V7 dan cocokkan validasi dengan checkpoint V6 seed 42."""
from pathlib import Path
import base64
import json
import nbformat as nb
import numpy as np
import pandas as pd
from PIL import Image

root = Path(__file__).resolve().parent
v6 = root.parent / "bismillah final/mini-dncnn-v6-6-notebooks"
metrics = ["RMSE", "RRMSE_t", "RRMSE_s", "CC"]
summaries, details, audits, comparisons, imports = [], [], [], [], {}
hashes = set()
for path in sorted(root.glob("mini-*/mini-*.ipynb")):
    slug = path.stem
    key = slug.split("-", 4)[4].replace("-", "_")
    res = path.parent / "results"
    out = res / f"mini_dncnn_v7_{key}_D_val"
    config = json.loads((out / "config.json").read_bytes())
    assert config["mapping"] == key and config["stage"] == "val"
    assert config["seeds"] == [42, 123, 2026]
    summary = pd.read_csv(out / "summary_per_seed.csv")
    detail = pd.read_csv(out / "detail_per_snr.csv")
    assert len(list(out.glob("*_best.pt"))) == len(list(out.glob("*_last.pt"))) == 6
    assert len(summary) == 6 and len(detail) == 60 and set(detail.Stage) == set(summary.Stage) == {"val"}
    assert set(summary.Artifact) == {"EOG","EMG"} and set(summary.Seed) == set(config["seeds"])
    assert not summary.duplicated(["Artifact","Seed"]).any()
    for row in summary.itertuples():
        sub = detail[(detail.Artifact == row.Artifact) & (detail.Seed == row.Seed)]
        assert sorted(sub.SNR_Input_dB) == list(range(-7,3))
        np.testing.assert_allclose(sub[metrics].mean(), [getattr(row,"Mean_"+k) for k in metrics])
        art = row.Artifact.lower()
        hist = pd.read_csv(out / f"history_{art}_{key}_{row.Seed}.csv")
        assert hist.loc[hist.val_score.idxmin(),"epoch"] == row.Best_Epoch
        if row.Seed == 42:
            old = pd.read_csv(next(v6.rglob(f"history_{art}_{key}.csv")))
            best = old.loc[old.val_mean_rmse.idxmin()]
            entry = dict(Artifact=row.Artifact, Mapping=row.Mapping, Grid_V7=row.Grid,
                         Grid_V6=64 if art=="eog" and key in ("fermat_spiral","vogel_spiral") else 32)
            for k, col in zip(metrics,["val_mean_rmse","rrmse_t","rrmse_s","cc"]):
                entry["V6_"+k] = best[col]
                entry["V7_"+k] = getattr(row,"Mean_"+k)
                entry["Delta_"+k] = entry["V7_"+k] - best[col]
            comparisons.append(entry)
    summaries.append(summary)
    details.append(detail)
    audits.append(pd.read_csv(out / "audit_grid.csv"))
    events = json.loads((res / (slug+".log")).read_bytes())
    digests = [r["data"].split("SHA256: ")[1].strip() for r in events if "Train/val SHA256: " in r["data"]]
    assert len(digests)==6 and len(set(digests[:3]))==len(set(digests[3:]))==1
    hashes.add(tuple(digests))
    markers = [key+" | GPU terdeteksi","Collision_Before_Resolution","Parameter V7",key+" | Dataset EOG",key+" | eog_"+key+"_42 | grid"]
    edges = [next(i for i,e in enumerate(events) if m in e["data"]) for m in markers]
    edges.append(1+max(i for i,e in enumerate(events) if e["stream_name"]=="stdout"))
    assert edges == sorted(set(edges)) and "Mean_RMSE_mean" in "".join(e["data"] for e in events[edges[4]:edges[5]])
    n = nb.read(path, as_version=4)
    cells = [c for c in n.cells if c.cell_type=="code"]
    assert len(cells)==7 and f'MAPPING = "{key}"' in cells[0].source and 'EVALUATE_TEST = False' in cells[0].source
    assert "kaggle_log_import" in n.metadata or not any(c.outputs for c in cells)
    n.metadata.kaggle_log_import = dict(log=f"results/{slug}.log",execution_count="Reconstructed from cell order, not recorded in Kaggle log",time="First/last message offsets in seconds; not cell durations")
    for count,c in enumerate(cells,1):
        c.execution_count = count
        c.outputs = []
    for idx,a,b in zip([0,1,2,3,5],edges,edges[1:]):
        c = cells[idx]
        c.metadata.kaggle_log = dict(first_s=events[a]["time"],last_s=events[b-1]["time"])
        for e in events[a:b]:
            if not c.outputs or c.outputs[-1].name != e["stream_name"]:
                c.outputs.append(nb.v4.new_output("stream",name=e["stream_name"],text=""))
            c.outputs[-1].text += e["data"]
    img, = out.glob("metrics_*.png")
    with Image.open(img) as im:
        im.verify()
    cells[-1].outputs = [nb.v4.new_output("display_data",data={"image/png":base64.b64encode(img.read_bytes()).decode(),"text/plain":img.name})]
    text = nb.writes(n)
    check = nb.reads(text,as_version=4)
    nb.validate(check)
    assert [c.source for c in check.cells] == [c.source for c in n.cells]
    assert "".join(o.text for c in check.cells for o in c.get("outputs",[]) if o.output_type=="stream")=="".join(e["data"] for e in events[edges[0]:edges[-1]])
    imports[path]=text
    print(key,len(events),len(list(res.rglob("*.*"))))

assert len(imports)==6 and len(hashes)==1
s,d,a,b = map(pd.concat,[summaries,details,audits,[pd.DataFrame(comparisons)]])
cols = ["Mean_"+k for k in metrics]
agg = s.groupby(["Artifact","Mapping"])[cols].agg(["mean","std"])
agg.columns = ["_".join(k) for k in agg.columns]
agg = agg.sort_values(["Artifact","Mean_RMSE_mean"]).reset_index()
for path,text in imports.items():
    path.write_text(text,encoding="utf8")
for name,frame in [("validasi",agg),("per_seed",s),("per_snr",d),("audit_grid",a),("vs_v6_seed42",b)]:
    frame.to_csv(root/(name+".csv"),index=False)
# V5 records pooled RMSE, not the arithmetic mean of ten SNR-specific RMSEs.
# Compare only the per-segment metrics at the originally selected epoch.
history = []
for row in b.itertuples():
    for version in ("V6","V7"):
        history.append([version,row.Artifact,row.Mapping,*[getattr(row,version+"_"+k) for k in metrics[1:]]])
for version,folder in [("V5",root.parent/"draft/mini_dncnn_dualpath_6mappings_v5_final"),
                       ("Max-Abs",root.parent/"final")]:
    for source in folder.rglob("ringkasan_final_v5*.csv"):
        for row in pd.read_csv(source).itertuples():
            if row.Mapping not in set(b.Mapping):
                continue
            key = row.Mapping.split(" /")[0].lower().replace(" ","_")
            if key == "vogel":
                key = "vogel_spiral"
            h = pd.read_csv(source.parent/f"history_{row.Artifact.lower()}_{key}_final_v5.csv")
            record = h.loc[h.epoch==row.Best_Epoch].iloc[0]
            history.append([version,row.Artifact,row.Mapping,record.rrmse_t,record.rrmse_s,record.cc])
versions = pd.DataFrame(history,columns=["Version","Artifact","Mapping",*metrics[1:]])
assert len(versions)==48 and not versions.duplicated(["Version","Artifact","Mapping"]).any()
versions.to_csv(root/"validasi_lintas_versi.csv",index=False)
print(versions.groupby(["Version","Artifact"])[metrics[1:]].mean().round(6))
print(agg.round(6).to_string(index=False))
print(b[["Artifact","Mapping"]+["Delta_"+k for k in metrics]].round(6).to_string(index=False))
print(a.iloc[-4:,:8].to_string(index=False))
print(s.loc[s.groupby(["Artifact","Seed"]).Mean_RMSE.transform("min")==s.Mean_RMSE,["Artifact","Seed","Mapping"]])
print(d.groupby(["Artifact","SNR_Input_dB"]).RMSE.mean())
