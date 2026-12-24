import json
from pathlib import Path

import torch

notebook_path = Path(__file__).with_name("eegdenoisenet_four_paper_baselines.ipynb")
notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
namespace = {}
exec("".join(notebook["cells"][1]["source"]), namespace)
exec("".join(notebook["cells"][5]["source"]), namespace)
torch.set_num_threads(2)

for name in ("FCNN", "SimpleCNN", "ComplexCNN", "LSTM"):
    model = namespace["MODEL_BUILDERS"][name](512).eval()
    output = model(torch.zeros(1, 1, 512))
    assert output.shape == (1, 512), (name, output.shape)
    print(name, "ok", sum(parameter.numel() for parameter in model.parameters()))
