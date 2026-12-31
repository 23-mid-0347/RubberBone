# RubberBone · Wrist Lab

A zero-cost, owner-led ML portfolio project for practicing pediatric wrist X-ray classification on curated GRAZPEDWRI-DX cases. Educational use only. The smallest working demo ends at milestone 8. Publication, participant research and uploads are outside scope.

## Milestone tracker

| Milestone | Work | Status |
|---|---|---|
| 0 | Local setup | Complete |
| 1 | Establish the data contract | Complete · Data contract v1 approved |
| 2 | Prevent leakage and create a reproducible benchmark | Complete · v2 frozen |
| 3 | Transfer learning and selective fine-tuning on the M5 | Complete · validation only |
| 4 | Save, reload and recover | Complete |
| 5 | Evaluate reliability and model errors | Complete · locked test reported |
| 6 | Package inference | Complete · local CPU and MPS |
| 7 | FastAPI, storage and attempts | Feature discussion · health endpoint retained |
| 8 | Local practice interface | Previous interface retired |
| 9 | Build the chatbot around saved evidence | LangChain and OpenRouter selected · design pending |
| 10 | Educational retrieval and citations | RAG decision pending |
| 11 | Chat integration and quality checks | Not started |
| 12 | Deployment and resume evidence | Not started |

## Repository map

| Entry point | Use |
|---|---|
| [Backend entry point](backend/app.py) · [Health test](tests/test_backend.py) | Minimal FastAPI app and its health check |
| `frontend/` | Reserved for the future learner interface |
| [Inference package](src/rubberbone/inference.py) · [Report](inference_v2.md) | Verified local CLI and Python API, with [parity notebook](notebooks/06_packaged_inference.ipynb) |
| [Reliability notebook](notebooks/05_reliability.ipynb) · [Report](reliability_v2.md) | Frozen calibration, locked test, error intervals and graphs |
| [Recovery notebook](notebooks/04_recovery.ipynb) · [Report](recovery_v2.md) | Raw inference parity and isolated optimizer recovery |
| [Training notebook](notebooks/03_resnet18.ipynb) · [Results](training_v2.md) | Sections 1–7. Private checkpoints and graphs in `artifacts/m3/`. Read-only manifests in `data/processed/frozen_v2/` |
| [V2 benchmark](benchmark_v2.md) | Audit positions 213–218 and partition positions 13–20, trial results and checksums |
| [Five-label feasibility](morphology_feasibility.md) | Verified source mapping, cohort counts, detector provenance and proposed architecture changes |
| [Metadata audit](metadata_audit.md) | Aggregate findings, cohort filters, historical alternatives, limitations and [notebook map](metadata_audit.md#notebook-map) |
| [AO inventory](ao_inventory.md) | Raw strings, token dictionary, aggregate support, sources and study comparisons |
| [Audit notebook](notebooks/01_metadata_audit.ipynb) | Owner’s local Jupyter workflow. Use the project kernel, with paths relative to the notebook directory |
| [Patient partition](notebooks/02_patient_partition.ipynb) | Owner-created Milestone 2 notebook. Cells 1–3 (positions 2, 3, 5) build support from private `data/processed/partition_input_v1.csv` exported at audit position 212. Positions 7, 9, 11–12 compute overlap, SH-II support and feasibility |
| [Working agreement](AGENTS.md) · [Setup](README.md) | Workflow, privacy and local environment. Python pin and dependencies in `.python-version`, `pyproject.toml` and `uv.lock` |
| `data/raw/dataset.csv`, `data/raw/folder_structure/pascalvoc/`, `data/raw/images_part1.zip` through `images_part4.zip` | Immutable local inputs. Read images directly from the ZIP |
| `data/processed/` and `artifacts/` | Private review files and generated outputs. Preserve local work before restarting or rerunning write cells |
| `src/rubberbone/`, `tests/` | Reusable inference code and local checks |

## Approved architecture and decisions

**Active [Data Contract v2](metadata_audit.md#data-contract-v2).** External YOLO deferred. Keep protected practice and benchmark independent of it.

- **Input and routing.** Use pixels from one unseen curated view. No reference boxes, metadata, filenames or known fracture status enter prediction. Train two independent classifiers. Stage 1 returns “no visible fracture on this view”, abstains, or routes a confident positive to Stage 2. If Stage 2 withholds a subtype, preserve the positive visibility result.
- **Training strategy.** Start each classifier with a pretrained CNN, train its new head first and fine-tune only if validation warrants it. Use two independent torchvision ImageNet-pretrained ResNet18 instances. Keep frozen batch normalization statistics fixed. If validation warrants fine-tuning, start with `layer4` and the head, using a smaller learning rate for pretrained parameters. Official ImageNet weights verified. See Milestone 3.
- **Stage 1.** Use per-view fracture annotation (0 = no visible fracture annotation, 1 = visible fracture annotation). Exclude 537 explicit uncertainty views and retain 130 AO-only group views for review. Include 598 unboxed companions among 6,213 negatives. The owner selected initial-tagged views without cast or metal tags as primary (10,292 views / 4,697 patients). Reserve the other 9,368 eligible views for secondary assessment. [Evidence and rationale](metadata_audit.md#stage-1-visibility)
- **Stage 2.** Five independent sigmoid outputs with weighted BCEWithLogitsLoss. Use [mapping and screen](morphology_feasibility.md). Preserve overlapping labels. Greenstick exploratory. No box-specific attribution.
- **Evaluation.** One patient partition across stages. Protect practice, calibration and locked test. Stage 1 validation F1 with sensitivity and specificity, Stage 2 macro F1 with per-label counts, precision, recall and F1. Assess direct and routed performance, withholding and coverage. Choose thresholds on calibration only. Use the v2 exploratory other references.


## Current scope

- V1 uses guest access. Login and accounts are deferred.
- FastAPI exposes only GET /health. Stage 1 visibility is packaged. Keep experimental morphology out of learner feedback given the locked evaluation. The frozen practice pool contains 30 cases.
- Owner selected LangChain and OpenRouter. V1 should send a full summary with each turn. Confirm summary content, lifetime and privacy before designing it. Advanced context management is deferred. Case data stays local, including any case-specific text in questions, summaries and tool outputs. Zero cost by default.

## Milestone 7 checklist

- [x] Restore health-only backend and verify the baseline.
- [ ] Ask about learner flow, guest persistence, chat context, retrieval, tools and model choice. Confirm the feature list before drafting a build plan.
- [ ] Obtain explicit stage approval before implementation.

## Change and progress log

- M0–6 completed locally on Apple M5. Frozen v2 supersedes three-class v1. See mapped reports for benchmark, recovery, test limitations and inference parity. Prior UI, backend and phrase-based chat were retired. Original application backup under `artifacts/backend-restart-20261230T163450Z-3ewe4b6h/`. Repeat integration checks when rebuilt.
- Updated AGENTS.md, README.md, metadata_audit.md, morphology_feasibility.md and plan.md. Archived previous log, redundant notebook walkthroughs and restart instructions locally under `artifacts/docs-history-v1/`. Reviewed official LangChain OpenRouter, memory and retrieval docs. Owner delegates implementation stage by stage. Open choices remain below. Documentation only.

## Current handoff

**Collect architecture answers before planning.** Review the V1 scope above against [backend/app.py](backend/app.py) and [inference constraints](inference_v2.md). Confirm guest history, OpenRouter input boundary, summary meaning, RAG timing, tool access and model selection. Stop at owner review. Consult official LangChain docs again before building.
