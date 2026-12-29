# RubberBone

A local pediatric wrist X-ray classification study project. See the [project plan and handoff](plan.md#current-handoff), [metadata audit](metadata_audit.md) and [AO inventory](ao_inventory.md). The educational workflow uses two independent ResNet18 classifiers and begins subtype development with Scenario A.

## Dataset status

Milestone 1 is complete. The [approved data contract](metadata_audit.md#data-contract-v1) covers the full recorded age range of 0.2–19.0 years. The project uses dataset-derived labels for educational practice without independent clinical adjudication. Milestone 2 is reviewing [five-label morphology feasibility](morphology_feasibility.md) before assigning patients. The candidate keeps visibility prediction, expands subtype coverage and leaves external YOLO outside the benchmark. No training has started.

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


## Dataset credit

[GRAZPEDWRI-DX v2](https://doi.org/10.6084/m9.figshare.14825193.v2) by Eszter Nagy, Michael Janisch, Franko Hrzic, Erich Sorantin and Sebastian Tschauner (2022), Figshare, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). RubberBone selects views and groups AO annotations for educational evaluation. See [provenance and reuse](metadata_audit.md#release-and-license).
