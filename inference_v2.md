# Milestone 6 · Local inference package

[Executed parity notebook](notebooks/06_packaged_inference.ipynb) · [Reliability report](reliability_v2.md) · [Inference code](src/rubberbone/inference.py)

Milestone 5 was pushed as 5e222fb before packaging. The package reads grayscale 8-bit and 16-bit PNGs, reproduces the frozen 224-pixel preprocessing, loads verified artifacts and returns calibrated visibility from a single view. It supports Apple MPS and CPU. Runtime needs the existing local PyTorch environment. It does not read the dataset, manifests or feature caches.

## Run locally

From the repository root with a curated wrist PNG available locally:

```bash
PYTHONPATH=src .venv/bin/python -m rubberbone.inference /path/to/wrist.png
```

Use `--device cpu` for CPU or `--artifacts /path/to/artifacts` for a different local artifact directory. The expected layout contains `m3/stage1_best.pt`, `m3/stage2_best.pt` and `m5/frozen_calibration.json`. The runtime validates SHA-256 checksums and pairing before loading. The default path loads only Stage 1. Python callers can instantiate `InferenceEngine` once and call `predict` with PNG bytes.

The output gives the calibrated visibility probability and one of `visible_fracture`, `no_visible_fracture` or `abstain`. The `--experimental-morphology` flag enables the second model. The experimental field contains only labels meeting the frozen cutoff on a positive route. It is null after a negative decision, visibility abstention or empty morphology prediction. The visibility decision survives morphology withholding. The experiment flag is intended for local research review. Milestone 5 found 132/197 incorrect routed label sets.

## Verification

An executed Jupyter notebook compared the package with the Milestone 5 inference procedure on 12 validation views, four per visibility outcome. The parity subset favored views away from routing cutoffs, so this is an implementation check. The locked test and practice partitions were not opened. Both devices matched all visibility decisions and issued label sets. CPU CLI JSON was verified with and without experimental opt-in.

| Backend | Views | Load seconds, both models | Warm median ms | Warm max ms | Max visibility probability delta | Max issued morphology probability delta |
|---|---:|---:|---:|---:|---:|---:|
| CPU |12|.205|12.14|18.24|.000011|.000009|
| MPS |12|.297|8.60|15.31|0|0|

Measurements include preprocessing and model inference. Warm latency mixes visibility-only and routed two-model predictions, with four routed views. These are single-machine measurements on a small sample. Peak memory and concurrent performance were not measured. The package preserves the notebook's float16 rounding at the layer3 boundary.

Four unit tests passed for portrait/landscape padding, invalid images, checksum failure, visibility gating and empty morphology. The initial sandboxed test process failed during native PyTorch initialization with an Xbyak error. The same tests passed in the local host environment. Test command:

```bash
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
```
