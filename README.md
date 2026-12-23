# RubberBone

A local pediatric wrist X-ray classification study project. See [plan.md](plan.md) for scope and milestones.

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
- `backend/`, `frontend/`: future application code
- `tests/`: tests

Secrets, data, artifacts and the virtual environment are excluded from Git. Git does not track empty directories. No dataset or training run is included in this setup.
