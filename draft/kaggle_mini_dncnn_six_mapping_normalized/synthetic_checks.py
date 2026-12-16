"""Fast CPU checks; never run the real dataset experiment on import."""
from experiment import *  # noqa: F403


def run_synthetic_checks():
    torch.set_num_threads(2)
    rng = np.random.default_rng(42)
    checks = []
    for mapping in CONFIG["mappings"]:
        for n in ((1, 17, 127, 512, 1024, 4096) if mapping in ("fermat", "vogel")
                  else (1, 17, 127, 512, 1024)):
            try:
                r, c, size = coordinates(mapping, n)
            except ValueError:
                if mapping not in ("fermat", "vogel"):
                    raise
                checks.append(f"{mapping} N={n}: original collision rejected")
                continue
            signal = rng.normal(size=n).astype(np.float32)
            signal[0] = -0.
            grid = png_grid(signal, mapping)
            assert np.array_equal(grid[0, r, c].view("u4"), signal.view("u4"))
            assert grid[1].sum() == n and not grid[0][grid[1] == 0].any()
            checks.append(f"{mapping} N={n}: exact roundtrip")
        # Dataset-standard N=512 must be invertible in every source mapping.
        coordinates(mapping, 512)
    for method in ("none", "zscore", "robust"):
        signal = rng.normal(3, 2, (2, 17)).astype(np.float32)
        norm = fit_normalization(signal, method)
        for mapping in CONFIG["mappings"]:
            grid = encode(signal, mapping, norm)
            restored = original_grid(grid[:, :1], grid[:, 1:2], norm)
            r, c, _ = coordinates(mapping, 17)
            np.testing.assert_allclose(restored[:, 0, r, c], signal, atol=1e-6)
            assert torch.count_nonzero(restored * (1-grid[:, 1:2])) == 0
    assert sum(p.numel() for p in MiniDnCNN().parameters()) == 38049
    for mapping in CONFIG["mappings"]:
        reset_seed(42)
        model = MiniDnCNN()
        signals = rng.normal(size=(2, 17)).astype(np.float32)
        norm = fit_normalization(signals, "zscore")
        x = encode(signals, mapping, norm)
        optimizer = torch.optim.AdamW(model.parameters(), lr=.001)
        loss = image_loss(model(x), x[:, :1], x[:, 1:2], norm)
        loss.backward()
        optimizer.step()
        pred = infer(model, signals, mapping, norm, torch.device("cpu"), 2)
        assert pred.shape == signals.shape and np.isfinite(pred).all()
    print("\n".join(checks))
    print("PASS: codec, masks, inverse affine, architecture count, six tiny train/infer")
    return checks


def integration_check():
    """Exercise incremental checkpoints and paired exports without real datasets."""
    import tempfile
    rng = np.random.default_rng(9)
    clean = rng.normal(size=(3, 17)).astype(np.float32)
    noisy = clean + rng.normal(0, .1, clean.shape).astype(np.float32)
    splits = {"train": (noisy, clean), "val": (noisy[:2], clean[:2])}
    config = dict(CONFIG, epochs=1, batch_size=2)
    norm = fit_normalization(noisy, "zscore")
    hashes, orders = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for mapping in CONFIG["mappings"]:
            folder = Path(tmp)/mapping
            selection = train_run(splits, mapping, norm, folder, torch.device("cpu"), config)
            test_run({-5: (noisy, clean, np.arange(3))}, mapping, norm, folder,
                     torch.device("cpu"), config)
            with np.load(folder/"test_snr_-5_signals.npz") as data:
                assert data["predicted"].shape == clean.shape
                np.testing.assert_array_equal(data["clean"], clean)
            assert (folder/"last.pt").exists() and (folder/"best.pt").exists()
            hashes.append(selection["initialization_sha256"])
            orders.append(pd.read_csv(folder/"history.csv")["permutation_sha256"].iloc[0])
    assert len(set(hashes)) == len(set(orders)) == 1
    print("PASS: six one-epoch checkpoint/export integrations; paired weights and order")


if __name__ == "__main__":
    run_synthetic_checks()
    integration_check()
