# RubberBone · Wrist Lab

A zero-cost, owner-led ML portfolio project for practicing pediatric wrist X-ray classification on curated GRAZPEDWRI-DX cases. Educational use only. The smallest working demo ends at milestone 8. Publication, participant research and uploads are outside scope.

## Milestone tracker

| Milestone | Work | Status |
|---|---|---|
| 0 | Local setup | Complete |
| 1 | Establish the data contract | In progress · Cells 80–82 verified, policy approval pending |
| 2 | Prevent leakage and create a reproducible benchmark | Not started |
| 3 | Transfer learning and selective fine-tuning on the M5 | Not started |
| 4 | Save, reload and recover | Not started |
| 5 | Evaluate reliability and model errors | Not started |
| 6 | Package inference | Not started |
| 7 | FastAPI, storage and attempts | Not started |
| 8 | Practice interface, only when delegated | Not started |
| 9 | Build the chatbot around saved evidence | Not started |
| 10 | Hybrid retrieval and grounded explanations | Not started |
| 11 | Chat integration and quality checks | Not started |
| 12 | Deployment and resume evidence | Not started |

## Repository map

| Entry point | Use |
|---|---|
| [Metadata audit](metadata_audit.md) | Aggregate findings, cohort filters, historical alternatives, limitations and [notebook map](metadata_audit.md#notebook-map) |
| [AO inventory](ao_inventory.md) | Raw strings, token dictionary, aggregate support, sources and study comparisons |
| [Audit notebook](notebooks/01_metadata_audit.ipynb) | Owner’s local Jupyter workflow. Use the project kernel, with paths relative to the notebook directory |
| [Working agreement](AGENTS.md) · [Setup](README.md) | Workflow, privacy and local environment. Python pin and dependencies in `.python-version`, `pyproject.toml` and `uv.lock` |
| `data/raw/dataset.csv`, `data/raw/folder_structure/pascalvoc/`, `data/raw/images_part1.zip` | Immutable local inputs. Read images directly from the ZIP |
| `data/processed/` and `artifacts/` | Private review files and generated outputs. Preserve local work before restarting or rerunning write cells |
| `src/rubberbone/`, `backend/`, `frontend/`, `tests/` | Reserved for reusable code, application and checks |

## Approved architecture and decisions

- **Input and routing.** Use pixels from one unseen curated view. No reference boxes, metadata, filenames or known fracture status enter prediction. Train two independent classifiers. Stage 1 returns “no visible fracture on this view”, abstains, or routes a confident positive to Stage 2. If Stage 2 withholds a subtype, preserve the positive visibility result.
- **Training strategy.** Start each classifier with a pretrained CNN, train its new head first and fine-tune only if validation warrants it. ImageNet DenseNet121 is a proposal. No backbone selected, weights fetched or model trained.
- **Stage 1.** Use per-view fracture annotation. Exclude 537 explicit uncertainty views and retain 130 AO-only group views for review. Include 598 unboxed companions among 6,213 negatives. The owner selected initial-tagged views without cast or metal tags as primary (10,292 views / 4,697 patients). Reserve the other 9,368 eligible views for secondary assessment. [Evidence and rationale](metadata_audit.md#stage-1-visibility)
- **Stage 2 comparison.** The owner selected A as baseline and E as experimental. A requires a frontal or lateral primary positive with one box and one standalone proposed radius code. E adds 741 screened multi-code views. This choice concerns the comparison. Final labels, exclusion rules and rejection policy remain open. [Scenarios and tradeoffs](metadata_audit.md#stage-2-scenario-comparison)

## Current progress

**Milestone 1 is in progress.** The audit covers 20,327 views from 6,091 patients. CSV and XML match one-to-one. Visibility agrees with box presence throughout. Positions 193–195 of the notebook are complete.

| Working population | Views | Patients | Status |
|---|---:|---:|---|
| Stage 1 primary positives | 4,467 | 2,334 | Source for Stage 2 |
| A after provisional conflict handling | 2,564 | 1,419 | Two views set aside |
| E after the same handling | 3,305 | 1,775 | Includes all of A |
| Unsupported candidates | 139 | 82 | Exploratory rejection references |
| Unassigned | 1,023 | 543 | No subtype score proposed |

The pre-conflict comparison used 2,566 A and 3,307 E views. All shared labels agree. Of the primary positive patients, 82 span multiple evaluation roles. Stage 1 primary and secondary populations also share 815 patients. A future common patient partition must cover both stages and all roles. No patient split or class freeze exists.

## Milestone 1 checklist

- [x] Verify core metadata, AO inventory, XML linkage, visibility, companion groups and Stage 1 selections.
- [x] Compare A–E, investigate conflicts and projection effects, verify annotation geometry and account for every primary positive.
- [x] Reproduce the proposed dictionary, roles, per-view ID consistency and patient overlap through Cell 82.
- [ ] Agree on working subtype labels, common evaluation groups, rejection denominators and treatment of conflicts. [Policy proposal](metadata_audit.md#proposed-evaluation-policy)
- [ ] Finish age, study, timing, tag semantics, spacing, manufacturer and osteopenia checks. Confirm subgroup support and review any inconsistent metadata.
- [ ] Document release, checksums, license, attribution and permitted display. Check duplicate image hashes as images become available.
- [ ] Complete visual review, resolve or document attribution limits and record reviewer qualifications. Geometry alone cannot validate a subtype.
- [ ] Agree on both label dictionaries, routing, rejection, target populations and realistic precision goals before milestone 2.

## Later milestones

The following are planning constraints and proposals. They do not authorize execution.

- **Benchmark.** Split patients before augmentation. Proposed proportions are 65% training, 15% validation, 10% calibration and 10% test, subject to support and a separate practice pool. Save manifests, seed and checksums. Check duplicates and leakage. Use one score-independent view per patient for primary analysis and patient-aware uncertainty for all-view results.
- **Training and reliability.** Verify image range, aspect ratio, padding and box alignment. Proposed starting point is 224 pixels, float32, small batches and MPS with CPU fallback. Validate gradients and tiny-sample overfitting. Keep frozen batch normalization fixed. Compare checkpoints using validation only. Save best and resumable states with label order, preprocessing and calibration. Verify fresh-process recovery. Select thresholds on calibration data and reserve test for a locked comparison.
- **Evaluation and delivery.** Compare answered-case errors and coverage with no withholding and random withholding at matched coverage. Examine subgroup reliability, unsupported referrals, attribution sanity checks and shortcut risks. Package identical inference and preprocessing. Keep references hidden until answer submission. Ground any later chatbot in approved evidence, test abstention and privacy, and check licensing and costs before release.

## Change and progress log

- **Milestone 0 completed 2026-12-23.** Native arm64 Python 3.12.16, PyTorch 2.16.0 and torchvision 0.29.2 on Apple M5, 16 GB, macOS 26.7.2. Locked offline setup and CPU/MPS calculations passed. No experiment seed selected.
- **Milestone 1.** Two independent pretrained classifiers superseded subtype-only and scratch-first proposals. Historical results and configurations are preserved in the [metadata audit](metadata_audit.md) and [AO inventory](ao_inventory.md).
- **Latest verification.** Owner saved Cells 80–82. Local read-only CSV/XML rerun reproduced both assertions and the saved overlap outputs. Consolidated aggregate history into `metadata_audit.md` and shortened `plan.md`. Notebook and AO inventory unchanged. No experiments to repeat.

## Current handoff

**Decide the working Stage 2 evaluation policy.** Review [evaluation roles and consistency](metadata_audit.md#evaluation-roles-and-consistency) with the [notebook](notebooks/01_metadata_audit.ipynb) at positions 186–195. Use `stage2_label_map`, `stage2_populations`, `stage2_roles` and `role_overlap`. Confirm whether to keep the provisional conflict exclusions, three AO IDs, common held-out comparisons and separate direct versus routed rejection rates. Stop at a recorded decision. No class freeze, split, threshold selection, downloads or training.
