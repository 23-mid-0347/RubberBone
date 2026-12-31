# RubberBone

A local pediatric wrist X-ray classification study project. See the [project plan and handoff](plan.md#current-handoff), [metadata audit](metadata_audit.md) and [AO inventory](ao_inventory.md). The educational workflow uses two independent ResNet18 classifiers for visibility and five overlapping morphology labels.

## Dataset status

Milestone 1 is complete. The [approved data contract](metadata_audit.md#data-contract-v2) covers the full recorded age range of 0.2–19.0 years. The project uses dataset-derived labels for educational practice without independent clinical adjudication. The [v2 benchmark](benchmark_v2.md) is frozen. Both ResNet18 models trained locally. See [validation results and limitations](training_v2.md) and [executed notebook](notebooks/03_resnet18.ipynb). Both models passed local raw-image inference and checkpoint recovery checks. See the [recovery report](recovery_v2.md). The [locked reliability evaluation](reliability_v2.md) documents calibrated probabilities and weak morphology decision reliability.

## Run the local backend

From the repository root, start the health-only app with the existing environment.

```bash
PYTHONPATH=src .venv/bin/python -m uvicorn backend.app:app --host 127.0.0.1 --port 8001 --no-access-log
```

Open [the health endpoint](http://127.0.0.1:8001/health) to check startup. Run the health check with `PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -p test_backend.py -v`.

## Local inference

Run calibrated prediction from a curated grayscale PNG. The [local inference guide](inference_v2.md) covers the CLI, artifact layout and parity checks. Morphology requires explicit experimental opt-in.

## Local environment

Verified on Apple M5, 16 GB RAM, macOS 26.7.2 (arm64):

- Python 3.12.16
- PyTorch 2.16.0
- torchvision 0.29.2
- CPU and MPS tensor calculations passed.

From the project root, restore the locked environment with:

```bash
uv sync --locked
```

In a fresh terminal, activate the environment:

```bash
source .venv/bin/activate
python --version
python -c 'import torch; print("MPS available:", torch.backends.mps.is_available()); print("Device:", "mps" if torch.backends.mps.is_available() else "cpu")'
```

Alternatively, use `uv run --locked python` without activating the environment.

## Folders

- `notebooks/`: exploratory notebooks
- `data/raw/`, `data/processed/`: private original and processed data
- `src/rubberbone/`: reusable data, model, training, evaluation and inference code
- `artifacts/checkpoints/`, `artifacts/reports/`: generated outputs
- `backend/`: local FastAPI health endpoint
- `frontend/`: reserved for the future practice interface
- `tests/`: tests

Secrets, data, artifacts and the virtual environment are excluded from Git. Git does not track empty directories. No dataset or training run is included in this setup.


## Dataset credit

[GRAZPEDWRI-DX v2](https://doi.org/10.6084/m9.figshare.14825193.v2) by Eszter Nagy, Michael Janisch, Franko Hrzic, Erich Sorantin and Sebastian Tschauner (2022), Figshare, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). RubberBone selects views and groups AO annotations for educational evaluation. See [provenance and reuse](metadata_audit.md#release-and-license).
