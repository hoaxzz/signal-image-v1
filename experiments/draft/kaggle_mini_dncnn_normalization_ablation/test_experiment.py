import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import torch
import experiment as e


class ProtocolTests(unittest.TestCase):
    def test_fit_and_constant(self):
        x = np.arange(20, dtype=np.float32).reshape(4, 5)
        z = e.fit_normalization(x, "zscore")
        self.assertAlmostEqual(z["center"], 9.5)
        self.assertAlmostEqual(z["scale"], np.std(x.astype(float)))
        r = e.fit_normalization(x, "robust")
        self.assertEqual(r["scale"], 9.5)
        self.assertEqual(e.fit_normalization(np.ones((2, 5)), "robust")["scale"], 1)

    def test_codec_mask_and_inverse(self):
        for mapping in e.MAPPINGS:
            for length in (1, 512, 1024):
                a = np.linspace(-3, 8, length, dtype=np.float32)[None]
                for method in e.METHODS:
                    cfg = e.fit_normalization(a, method)
                    grid = e.encode(a, mapping, cfg)
                    mask = grid[:, 1:2]
                    self.assertEqual(mask.sum().item(), length)
                    self.assertEqual((grid[:, :1] * (1-mask)).abs().sum().item(), 0)
                    r, c = e.coordinates(mapping, length)
                    restored = e.original_grid(grid[:, :1], mask, cfg)[0, 0, r, c]
                    np.testing.assert_allclose(restored.numpy(), a[0], atol=2e-6)

    def test_loss_original_units_and_gradient(self):
        torch.manual_seed(2)
        mask = torch.zeros(2, 1, 32, 32)
        mask[:, :, :16] = 1
        p = torch.randn_like(mask, requires_grad=True)
        target = torch.randn_like(mask) * mask
        cfg = dict(center=3., scale=2.)
        normalized_p = (p - 3*mask)/2
        normalized_t = (target - 3*mask)/2
        expected = e.compute_2d_image_loss(p, target, mask)
        actual = e.image_loss(normalized_p, normalized_t, mask, cfg)
        torch.testing.assert_close(expected, actual)
        actual.backward()
        self.assertTrue(torch.isfinite(p.grad).all())

    def test_synthetic_cpu_training_and_outputs(self):
        torch.set_num_threads(1)
        rng = np.random.default_rng(5)
        clean = rng.normal(size=(4, 17)).astype(np.float32)
        noisy = clean + rng.normal(size=clean.shape).astype(np.float32)*.1
        splits = {"train": (noisy[:2], clean[:2]), "val": (noisy[2:], clean[2:])}
        hashes = []
        with tempfile.TemporaryDirectory() as temp:
            for method in e.METHODS:
                cfg = e.fit_normalization(splits["train"][0], method)
                folder = Path(temp)/method
                result = e.train_run(splits, "hilbert", cfg, folder, torch.device("cpu"), epochs=1)
                hashes.append(result["initialization_sha256"])
                e.test_run({0: (noisy[2:], clean[2:])}, "hilbert", cfg, folder, torch.device("cpu"))
                for name in ("history.csv", "normalization.json", "selection.json",
                             "best.pt", "last.pt", "test_by_snr.csv"):
                    self.assertTrue((folder/name).is_file())
            self.assertEqual(len(set(hashes)), 1)

    def test_standalone_notebook(self):
        nb = json.loads(Path(__file__).with_name("normalization_ablation.ipynb").read_text())
        code = "".join(nb["cells"][1]["source"])
        self.assertNotIn("from legacy_core import", code)
        compile(code, "<notebook>", "exec")


if __name__ == "__main__":
    unittest.main()
