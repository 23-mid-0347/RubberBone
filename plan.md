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
| 7 | FastAPI, storage and attempts | Not started |
| 8 | Practice interface, only when delegated | Not started |
| 9 | Build the chatbot around saved evidence | Not started |
| 10 | Hybrid retrieval and grounded explanations | Not started |
| 11 | Chat integration and quality checks | Not started |
| 12 | Deployment and resume evidence | Not started |

## Repository map

| Entry point | Use |
|---|---|
| [Inference package](src/rubberbone/inference.py) · [Report](inference_v2.md) | Verified local CLI and Python API, with [parity notebook](notebooks/06_packaged_inference.ipynb) |
| [Reliability notebook](notebooks/05_reliability.ipynb) · [Report](reliability_v2.md) | Frozen calibration, locked test, error intervals and graphs |
| [Recovery notebook](notebooks/04_recovery.ipynb) · [Report](recovery_v2.md) | Raw inference parity and isolated optimizer recovery |
| [Training notebook](notebooks/03_resnet18.ipynb) · [Results](training_v2.md) | Sections 1–7. Private checkpoints and graphs in `artifacts/m3/`. Read-only manifests in `data/processed/frozen_v2/` |
| [V2 benchmark](benchmark_v2.md) | Audit positions 213–218 and partition positions 13–20, trial results and checksums |
| [Morphology guide](morphology_guide.md) | Owner-run audit Cells 96–98, tested outside Jupyter |
| [Five-label feasibility](morphology_feasibility.md) | Verified source mapping, cohort counts, detector provenance and proposed architecture changes |
| [Metadata audit](metadata_audit.md) | Aggregate findings, cohort filters, historical alternatives, limitations and [notebook map](metadata_audit.md#notebook-map) |
| [Remaining metadata guide](age_audit_guide.md) | Owner-run Cells 83–86 and interpretation |
| [Image audit guide](image_audit_guide.md) | Cells 87–90 for Part 1 and 91–94 for all four archives |
| [AO inventory](ao_inventory.md) | Raw strings, token dictionary, aggregate support, sources and study comparisons |
| [Audit notebook](notebooks/01_metadata_audit.ipynb) | Owner’s local Jupyter workflow. Use the project kernel, with paths relative to the notebook directory |
| [Patient partition](notebooks/02_patient_partition.ipynb) | Owner-created Milestone 2 notebook. Cells 1–3 (positions 2, 3, 5) build support from private `data/processed/partition_input_v1.csv` exported at audit position 212. Positions 7, 9, 11–12 compute overlap, SH-II support and feasibility |
| [Working agreement](AGENTS.md) · [Setup](README.md) | Workflow, privacy and local environment. Python pin and dependencies in `.python-version`, `pyproject.toml` and `uv.lock` |
| `data/raw/dataset.csv`, `data/raw/folder_structure/pascalvoc/`, `data/raw/images_part1.zip` through `images_part4.zip` | Immutable local inputs. Read images directly from the ZIP |
| `data/processed/` and `artifacts/` | Private review files and generated outputs. Preserve local work before restarting or rerunning write cells |
| `src/rubberbone/`, `backend/`, `frontend/`, `tests/` | Reserved for reusable code, application and checks |

## Approved architecture and decisions

**Active [Data Contract v2](metadata_audit.md#data-contract-v2).** External YOLO deferred. Keep protected practice and benchmark independent of it.

- **Input and routing.** Use pixels from one unseen curated view. No reference boxes, metadata, filenames or known fracture status enter prediction. Train two independent classifiers. Stage 1 returns “no visible fracture on this view”, abstains, or routes a confident positive to Stage 2. If Stage 2 withholds a subtype, preserve the positive visibility result.
- **Training strategy.** Start each classifier with a pretrained CNN, train its new head first and fine-tune only if validation warrants it. Use two independent torchvision ImageNet-pretrained ResNet18 instances. Keep frozen batch normalization statistics fixed. If validation warrants fine-tuning, start with `layer4` and the head, using a smaller learning rate for pretrained parameters. Official ImageNet weights verified. See Milestone 3.
- **Stage 1.** Use per-view fracture annotation (0 = no visible fracture annotation, 1 = visible fracture annotation). Exclude 537 explicit uncertainty views and retain 130 AO-only group views for review. Include 598 unboxed companions among 6,213 negatives. The owner selected initial-tagged views without cast or metal tags as primary (10,292 views / 4,697 patients). Reserve the other 9,368 eligible views for secondary assessment. [Evidence and rationale](metadata_audit.md#stage-1-visibility)
- **Stage 2.** Five independent sigmoid outputs with weighted BCEWithLogitsLoss. Use [mapping and screen](morphology_feasibility.md). Preserve overlapping labels. Greenstick exploratory. No box-specific attribution.
- **Evaluation.** One patient partition across stages. Protect practice, calibration and locked test. Stage 1 validation F1 with sensitivity and specificity, Stage 2 macro F1 with per-label counts, precision, recall and F1. Assess direct and routed performance, withholding and coverage. Choose thresholds on calibration only. Use the v2 exploratory other references.

## Current progress

**Milestones 0–6 complete. Local inference packaged.** The audit covers 20,327 views from 6,091 patients. CSV and XML match one-to-one. Visibility agrees with box presence throughout. Saved notebook verified through position 210. [All four archives](metadata_audit.md#full-image-coverage) cover all 20,327 views, including all 2,564 A views.

**V2 support.** 4,263 screened views / 2,237 patients from 4,467 primary positives. 204 outside support reviewed. [V1 scenarios](metadata_audit.md#stage-2-scenario-comparison) and notebook 02 Cells 1–6 remain historical. Seed 2026 frozen under data/processed/frozen_v2/.

## Milestone 1 checklist

- [x] Verify core metadata, AO inventory, XML linkage, visibility, companion groups and Stage 1 selections.
- [x] Compare A–E, investigate conflicts and projection effects, verify annotation geometry and account for every primary positive.
- [x] Reproduce the approved dictionary, roles, per-view ID consistency and patient overlap through Cell 82.
- [x] Review prior model targets, inference inputs and checkpoint suitability for a practical transfer-learning demo.
- [x] Choose ImageNet ResNet18 for both stages and A first with E deferred.
- [x] Accept the three AO code groups and review the simplified evaluation design.
- [x] Approve simplified eligibility, conflict handling, A-first scoring, withholding and exploratory rejection policy.
- [x] Test one compact section for age, recorded gender, study keys, timing, spacing, manufacturer, osteopenia and subgroup counts locally.
- [x] Verify Cells 83–86 and document age and timing flags. Keep the full recorded age range.
- [x] Verify Part 1 availability, decoding, box bounds and exact pixel duplicates locally.
- [x] Verify saved Part 1 results through Cell 90.
- [x] Verify combined coverage, release checksums, decoding, fracture bounds and exact duplicates locally.
- [x] Check owner’s saved Cells 91–94 against the combined audit.
- [x] Document [release, available checksums, license and display terms](metadata_audit.md#release-and-license). Original annotation ZIP unavailable for checksum verification.
- [x] Document [review boundaries](metadata_audit.md#review-boundaries). No independent qualified clinical adjudication documented.
- [x] Freeze [data contract v1](metadata_audit.md#data-contract-v1) with owner approval of the age scope, dataset references and performance expectations.

## Milestone 2 checklist

- [x] Review audit variables and preliminary minority support arithmetic.
- [x] Verify owner export and Cells 1–3, including 6,091 × 14 support table.
- [x] Check overlap and SH-II feasibility independently using the private CSV.
- [x] Review owner’s saved Cells 4–6 for overlap, SH-II support and hypothetical practice budgets.

- [x] Inspect full-image code, reproduce AO counts and check external detector release and splitting.
- [x] Owner approved the five-label direction and YOLO deferral.
- [x] Execute and verify audit Cells 96–100 locally.
- [x] Rebuild roles, overlap, practice trial, similarity checks and trial manifests.
- [x] Owner approved the benchmark. Frozen manifests verified.

## Milestone 3 checklist

- [x] Verify official weights, image range, aspect ratio, padding and patient membership. Full-view inputs only.
- [x] Check tiny-batch learning, finite gradients and frozen statistics. Train both heads and selectively tune layer4.
- [x] Compare validation F1 to baselines. Record class-wise limitations, best and last states, CPU cached-feature checks and graphs.
## Milestone 4 checklist

- [x] Verify both raw-image pipelines against cached validation logits.
- [x] Restore both last checkpoints with optimizer and RNG state. Replay one isolated CPU update and verify original hashes.
- [x] Save executed notebook and document checks and limitations.

## Milestone 5 checklist

- [x] Fit both calibrators on designated representatives and freeze coefficients and decision thresholds before test.
- [x] Run raw-image test inference on primary, secondary, supported and exploratory other-reference representatives.
- [x] Record probability scores, direct/routed errors, uncertainty and graphs. Flag morphology issuance failure for packaging.

## Milestone 6 checklist

- [x] Package frozen preprocessing, validated artifact loading and calibrated visibility routing for raw grayscale PNG.
- [x] Gate experimental morphology explicitly. Verify CPU/MPS parity, CLI and unit tests.
- [x] Record local timings and limitations.

## Later milestones

The following are planning constraints and proposals. They do not authorize execution.

- **Benchmark.** Split patients before augmentation. Use frozen v2 only. Save manifests, seed and checksums. Check duplicates and leakage. Use one score-independent view per patient for primary analysis and patient-aware uncertainty for all-view results.
- **Training and reliability.** Verify image range, aspect ratio, padding and box alignment. Proposed starting point is 224 pixels, float32, small batches and MPS with CPU fallback. Validate gradients and tiny-sample overfitting. Keep frozen batch normalization fixed. Compare checkpoints using validation only. Save best and resumable states with label order, preprocessing and calibration. Verify fresh-process recovery. Select thresholds on calibration data and reserve test for a locked comparison.
- **Evaluation and delivery.** Report answered-case errors and coverage. Random withholding at matched coverage is an optional comparison. Examine subgroup reliability, unsupported referrals, attribution sanity checks and shortcut risks. Package identical inference and preprocessing. Keep references hidden until answer submission. Ground any later chatbot in approved evidence, test abstention and privacy, and check licensing and costs before release.

## Change and progress log

- **Milestone 0 completed 2026-12-23.** Native arm64 Python 3.12.16, PyTorch 2.16.0 and torchvision 0.29.2 on Apple M5, 16 GB, macOS 26.7.2. Locked offline setup and CPU/MPS calculations passed. No experiment seed selected.
- **Milestone 1.** Two independent pretrained classifiers superseded subtype-only and scratch-first proposals. Historical results and configurations are preserved in the [metadata audit](metadata_audit.md) and [AO inventory](ao_inventory.md).
- **Latest verification.** Owner saved Cells 80–82. Local read-only CSV/XML rerun reproduced both assertions and the saved overlap outputs. Consolidated aggregate history into `metadata_audit.md` and shortened `plan.md`. Notebook and AO inventory unchanged. No experiments to repeat.
- **Prior model review (discussion only).** Checked the [five-class pilot](https://www.mdpi.com/2313-433X/12/7/307) (extended DenseNet-169 macro F1 0.516), [AO region detector](https://pubmed.ncbi.nlm.nih.gov/38308069/) (four bone/region targets) and [morphology preprint, Table 1](https://arxiv.org/pdf/2512.14196) (F1 0.6771 full-image multilabel, 0.7630 reference crops, at best 0.2786 predicted crops). Different targets and inputs prevent direct comparison. See [mapping limitations](ao_inventory.md#study-cross-check). Reuse of any GRAZ-trained weights would require license and patient overlap checks. No compatible checkpoint verified. Only plan.md changed. No policy adopted, downloads, training or reruns.
- **Deployment-focused review.** Owner prioritizes learning and a consistent educational demo using CNN transfer learning. Reviewed [fracture ResNet50](https://huggingface.co/yakshpanchal/bone-fracture-resnet50) (binary weights listed, patient provenance unclear), [MURA implementation](https://github.com/pyaf/DenseNet-MURA-PyTorch) (abnormality), and [wrist YOLO](https://github.com/RuiyangJu/Bone_Fracture_Detection_YOLOv8) (detector on our dataset). Proposed [ImageNet ResNet18](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.resnet18.html) for both independent models and A first with E deferred for the demo, pending owner choice. Prior A/E selection remains recorded. Only plan.md edited. Documentation review only, no checkpoint downloaded or tested, no deployment rights established. No rerun needed.
- **Owner approval.** ImageNet ResNet18 replaces the DenseNet121 proposal. A first supersedes the planned two-model Stage 2 comparison. Use validation to decide whether to revisit E before locked testing. Prepared the eight-decision handoff in chat. Checked plan.md and local references. No code or data changes, no experiments to repeat.

- **Simplified policy review.** Confirmed the owner’s working IDs and conditional fine-tuning sequence against the handoff. Reviewed the audit and AO inventory. Flagged the distinction between assigned labels and A membership. At that review the policy was still pending. Only plan.md changed. No experiments to repeat.

- **Owner approval and age precheck.** Simplified policies approved. Updated plan.md, metadata_audit.md and README.md and added age_audit_guide.md. Local CSV/XML reconstruction through Cell 82 and aggregate age checks found 73 views aged 18+ and a rare recorded gender code. No new exclusion. Later reproduced in Cells 83–86. No training or experiments to repeat.

- **Compact audit approved.** Owner wants to finish the audit in this chat before moving on. Replaced the earlier age-only exercise in age_audit_guide.md. Tested all four proposed cells against local CSV/XML notebook dependencies, recorded aggregate results in metadata_audit.md. No new exclusions. Only documentation changed. Image and provenance checks remain separate.

- **Part 1 audit.** Saved Cells 83–86 matched all rerun outputs. Tested image_audit_guide.md locally, documented aggregate results in metadata_audit.md. After replacing an invalid XML size assumption with PNG dimensions, 5,031 decoded, zero flat images, invalid fracture rectangles or exact pixel duplicates. Other archives were checked subsequently. Near-duplicates remain untested. Only documentation changed by agent. No experiments to repeat.

- **Archive and license review.** Saved Cells 87–90 matched a read-only rerun. CSV and Part 1 match Figshare v2. DataCite records CC BY 4.0. Updated README.md, metadata_audit.md, image_audit_guide.md and plan.md. New scan tested on Part 1 only. Recommend all four ZIPs because just 15 of 69 A SH-II patients are available. No dataset files downloaded or eligibility changes. Repeat scan on combined archives.

- **Full archive verification.** Owner supplied Parts 2–4. Ran proposed Cells 91–94 locally. Four MD5 matches, 20,327 unique images decoded, no failures, flat images, invalid box bounds or exact duplicates. Near-duplicates untested. Updated plan.md, metadata_audit.md and image_audit_guide.md. No notebook or raw data edits by agent. Repeat only if inputs change or for notebook reproduction.

- **Saved full audit verified.** Reviewed positions 207–210 against the prior independent scan. All four saved outputs agree, including zero exact duplicates. Updated plan.md and metadata_audit.md only. No rerun needed unless inputs change. The three closure decisions were then submitted for approval.

- **Milestone 1 closed by owner approval.** Retain recorded ages 0.2–19.0 including 73 views aged 18+. Adopt dataset-derived visibility and AO references for education with no independent clinical adjudication. Use baseline comparisons, class-wise recognition, patient counts and 95% intervals where estimable, with sparse results exploratory and no arbitrary accuracy target. Require reproducible reload and consistent inference. Updated plan.md, metadata_audit.md and README.md. Checked local links, cohort totals and saved notebook entry points. No changes to audited populations or experiments to repeat.

- **Milestone 2 authorized.** Reviewed contract, saved notebook source (49, 55–61, 179–195) and aggregate audit. Of 6,091 patients, 222 have no eligible views. Preserve all memberships including 13 multi-class A patients. Tentative 65/15/10/10 gives roughly 45/10/7/7 SH-II patients before practice, with potentially fewer after one-view selection. Proposed a private support table in the audit kernel and a separate benchmark notebook after review. Only plan.md updated. Checked local paths and Git ignore for proposed private CSV. No new cells executed, export, assignment or seed. Practice budget and proportions open. Near-duplicates untested. No image rerun needed for unchanged inputs.

- **Notebook workflow revised.** Owner created the new notebook now. Verified its empty code cell and Git ignore for the proposed local input. A one-time view-level CSV replaces the earlier patient-only export proposal so counts can be built in notebook 02. Only plan.md edited by agent. No export or cell execution verified. Regenerate if contract or sources change.

- **Support verified.** Reviewed owner export at audit position 212 (20,327 × 8). Read-only rerun of notebook 02 Cells 1–3 matched all five saved displays and assertions. No export rerun needed. Independent aggregate checks reproduced 815 primary/secondary and 82 multi-role patients. Both visibility labels occur in 509 primary and 156 secondary patients. Of 69 A SH-II patients, 46 have two SH-II views and 23 have one. Three also have buckle, none simple, 25 have primary negatives, 37 secondary, one unassigned, none deferred additions or unsupported. One A view per patient gives 66–69 SH-II overall before practice. For two hypothetical SH-II practice patients, 67 remaining give 43/10/7/7 or 40/10/7/10 at 65/15/10/10 or 60/15/10/15 by largest remainder (ties in column order). With zero practice the latter gives 42/10/7/10, replacing the earlier illustrative rounding of 41/10/7/11 for this method. No budget, scoring rule or proportions approved. Only plan.md edited by agent.

- **Allocation discussion.** Read-only rerun of notebook 02 through position 12 matched saved assertions, SH-II displays, all 196 overlap entries (HTML matched despite plain-text wrapping) and 16 simulation rows. Proposed 30 distinct practice patients with one view each, 15 primary negative only and 9/4/2 single-class A positives, excluding secondary membership, mixed primary labels and other Stage 2 roles. Aggregate candidate counts 2,285/697/39/18. Freeze all views of practice patients outside benchmark. Proposed 60/15/10/15 on remaining eligible patients (3,503/876/584/876), with 222 ineligible tracked separately. Use Cell 6 largest remainder per remaining population as soft targets. A class targets 724/181/120/181, 86/22/14/22 and 40/10/7/10. Check scored counts separately after one seeded eligible view per patient per task, identical A views for direct and routed evaluation. No joint assignment tested, no decision, seed or files generated. Only plan.md updated by agent.

- **Scope discussion only.** Owner considering open weights to prioritize LangChain while learning ML. [Morphology repository](https://github.com/multimodallearning/FractureMorphologyClassification) documents training and box dependencies. [ClearWrist](https://huggingface.co/datasets/Layered-Labs/clearwrist-pediatric-wrist-xray) repackages the same patients. [Binary detector](https://huggingface.co/LunarWerx/rAidiology-fracture-detector) search listing mentions GRAZ training, full card inaccessible. No verified compatible three-class weights or reuse rights. Proposed limiting ML work to approved transfer learning and using reference-led subtype teaching if validation is weak. No decision, downloads, experiments or benchmark changes. Only plan.md edited.

- **Broader scope research.** Owner wants coverage beyond three subtypes. Verified [Table 1 and methods](https://arxiv.org/pdf/2512.14196) full-image five-label ResNet18 macro F1 0.6771 (corrects erroneous 0.3357 in chat), reference crops 0.7630, predicted crops at best 0.2786. [Authors' code](https://github.com/multimodallearning/FractureMorphologyClassification) gives training instructions, no verified morphology checkpoint. [YOLOv10 repository](https://github.com/ammarlodhi255/YOLOv10-Fracture-Detection) advertises weights, [paper](https://arxiv.org/pdf/2407.15689) has one fracture category among nine objects. Figshare file, reuse rights and split compatibility unverified. Reviewed AO inventory group counts. Proposed adapting the full-image multilabel baseline subject to mapping and support review. Only plan.md changed. No new contract approved, downloads or experiments. Existing v1 checks remain valid for v1 only.

- **Deployment reference.** [Wrist AI](https://xrayhead.com/wrist/) describes local educational object detection on GRAZPEDWRI-DX. No verified subtype outputs, patient-disjoint split, reusable weights or license. Page reviewed only. No model run or plan change.

- **Hybrid feasibility discussion.** [Detector authors](https://github.com/ammarlodhi255/YOLOv10-Fracture-Detection) report random 75/20/5 image counts, no verified patient exclusion for the linked weights. Proposed separate optional localization and full-image multilabel ResNet18. Keep unverified detector outside benchmark, routing and protected practice. Five-family mapping and patient support review still pending. Figshare checkpoint and training scripts not independently verified. Only plan.md updated, no approvals or execution.

- **Hybrid feasibility completed.** [Report](morphology_feasibility.md) supersedes earlier uncertainty about the mapping and weight listing. Verified six upstream source files, reconstructed all 18 codes and joined local metadata read-only. Proposed screen 4,263 views / 2,237 patients, greenstick 51, SH-II 144. Detector split is image-based. Seven files listed, licensing and patient provenance need resolution. Updated README.md, metadata_audit.md, ao_inventory.md, plan.md and added the report. No notebook, data, seed, model or contract change. Repeat roles, support and allocation planning if scope changes.

- **V2 adopted.** Owner chose the five-label approach. Use the conservative screen as the working rule, subject to saved notebook review. Added morphology_guide.md and updated plan.md, README.md, morphology_feasibility.md and metadata_audit.md. Ran all three guide cells locally using existing metadata. Reproduced 795 multi-label views, 418 patients spanning families and 204 remaining positives. No notebook edits, exports, assignments, weights or training. V1 support and split feasibility must be rebuilt for v2.

- **Owner delegated local implementation.** Executed new sections of both notebooks with project Jupyter kernels. [Benchmark report](benchmark_v2.md) records all checks, failed coarse heuristic, revised similarity screen, practice compromise, counts and limitations. Updated plan, README and metadata audit. Fixed thumbnail cell indentation and pandas factorization input before successful execution. No previous nonempty cells changed. Repeat if inputs, rules or allocation change.

- **Owner approved benchmark and training.** Froze both byte-identical candidate manifests and rechecked SHA-256 and membership. Created and executed notebook 03 in local project kernels. [Training report](training_v2.md) records settings, probe checks, corrected BN verification, hashes and graphs. F1 .789 visibility and .418 direct morphology macro. Overfitting, sparse greenstick and poor Salter II precision remain. No threshold tuning, test evaluation or training rerun needed. Updated plan, benchmark report and README.

- **Milestone 4 complete.** Pushed c8eb84c before starting. Ran all four recovery notebook sections locally. Raw MPS logits matched cached logits exactly across 703 and 342 representatives. CPU optimizer replay matched exactly for both models. Original checkpoint digests passed. Added recovery_v2.md and notebook 04. Full MPS continuation was not tested. No checkpoint replacements or new performance claims.

- **Milestone 5 complete.** Pushed Milestone 4 as d3f086a. Fit and froze calibration before test decoding. [Report](reliability_v2.md) records probability scores, patient intervals, coverage and morphology failure modes. Both Brier scores improved on primary tasks. Routed morphology exact-set error 132/197. No test tuning. Added notebook, report and README link. Preserve the calibration JSON and checkpoint pairing.

- **Milestone 6 complete.** Pushed Milestone 5 as 5e222fb, then packaged local inference. [Report](inference_v2.md) records 12-view CPU/MPS parity, four unit tests, CLI and timings. Morphology is explicit opt-in. Sandbox native CPU initialization failed, host tests passed. No peak memory or concurrency benchmark. Added package, tests, notebook and documentation. Frozen model and calibration artifacts retained.

## Current handoff

**Milestone 7 pending authorization.** Use [InferenceEngine](src/rubberbone/inference.py) and the [local report](inference_v2.md) when wiring the backend. Preserve default visibility-only behavior and keep experimental morphology out of learner-facing results.
