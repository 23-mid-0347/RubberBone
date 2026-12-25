# RubberBone · Wrist Lab

A personal ML portfolio project for practicing pediatric wrist X-ray classification on curated GRAZPEDWRI-DX cases. The aim is to build, evaluate, save and serve a model you understand, then ship a working study app with an optional chatbot. Publication and a formal student study are outside the current goal.

## Start here for a new chat

**Milestone 1 is in progress.** Owner approved 598 companion negatives. Keep 130 AO-only views under review. Five-group cells verified. Stage 1 populations verified. Stage 2 paired box comparison verified. Stage 2 A baseline and E experimental selected. E confirmed as A plus 741 screened views, anatomical review pending. Classes undecided. Resume with the [current handoff](#current-handoff) in the owner’s notebook.

**Approved design.** Start each stage with a pretrained CNN and train its new head first. Fine-tune only if validation warrants it. One unseen curated view goes to a visible-fracture classifier. Only confident positives reach a separate subtype classifier. Both can abstain. Neither model has been trained. The three radius-specific groups are a proposal. No class list or patient partition is frozen.

### Milestone tracker

| Milestone | Work | Status |
|---|---|---|
| 0 | Local setup | Complete |
| 1 | Establish the data contract | In progress · Cells 40–44 verified, eligibility accounting pending |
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

### Milestone 1 checklist

- [x] Audit CSV identifiers, raw AO strings and flag distributions. Match all 20,327 views from 6,091 patients to XML annotations.
- [x] Verify visibility matches box presence on all views. Compute provisional support and inspect Part 1 archive membership.
- [x] Set up the private review table and verify geometry on 47 images from 14 patients. One observation recorded, all 47 clinical reviews pending at last check.
- [x] Approve two independent stages and inventory all 107 nonblank AO strings including combinations. See [full counts and caveats](#full-ao-inventory-before-class-selection).
- [x] Verify Stage 1 aggregate support before and after setting aside explicit uncertainty locally.
- [x] Verify saved Stage 1 counts and test candidate companion keys locally.
- [x] Verify saved companion matching and compute paired visibility × AO availability × uncertainty locally.
- [x] Verify saved paired breakdown and check raw AO equality, unboxed projection and Part 1 membership locally.
- [x] Verify saved AO and projection comparisons and test eight paired previews locally.
- [x] Verify saved paired displays and five statuses. Include the 598 unboxed companions as annotation-based negatives. Compare five groups locally.
- [x] Verify subgroup cells and compare restrictions and shortcut risks. Keep 130 AO-only views under review.
- [x] Approve Stage 1 primary and secondary populations and verify view filters locally.
- [x] Verify Stage 1 population cells and 815 shared patients. Compare Stage 2 scenarios locally.
- [x] Verify strict Stage 2 notebook counts and test expanded scenarios A–D locally.
- [x] Verify expanded scenarios and compare additional codes, exceptions and box counts locally.
- [x] Verify paired box comparison and test Stage 2 matched preview locally.
- [x] Verify 20 paired images and fill XML layout vocabulary in the review helper.
- [x] Confirm saved review displays contain all ten rows with populated observation, attribution, status and overlap fields.
- [x] Select A as baseline and E as experimental for Stage 2 comparison.
- [x] Confirm E membership and reproduce A/E aggregate comparison in Jupyter.
- [x] Verify shared conflict and patient code counts in saved notebook.
- [x] Reproduce provisional counts and verify 741 additions locally.
- [x] Verify saved cells 17–25 and compare same-wrist study metadata.
- [x] Verify provisional class and projection support and chart.
- [x] Verify multi-code shares, chart and box distributions.
- [x] Verify targeted paired XML geometry and update review columns. Reproduce Cell 40 locally.
- [x] Confirm saved Cell 40 output and quantify projection selection under an equal-count rule.
- [ ] Account for all primary positive views under provisional A and E before approving eligibility.
- [ ] Inspect paired overlays and review attribution and conflicting labels before freezing labels.
- [ ] Complete provenance, remaining metadata checks, image duplication checks as images become available, and visual review. Document reviewer limitations.
- [ ] Compare Stage 2 criteria, recount unique patients by subgroup and agree on both label dictionaries, routing, rejection and precision goals before milestone 2.

### Repository map

Paths are relative to the RubberBone root. Use these entry points before searching. Local data and empty directories may be absent in a fresh clone.

| Path | Purpose |
|---|---|
| [AGENTS.md](AGENTS.md) | Standing workflow and automatic handoff instructions |
| [plan.md](plan.md) | Current status, architecture, milestone gates, progress history and next task |
| [README.md](README.md), `.python-version`, `pyproject.toml`, `uv.lock` | Setup and dependencies. Use the project `.venv` kernel with local Jupyter. |
| [01_metadata_audit.ipynb](notebooks/01_metadata_audit.ipynb) | Active ML notebook. Paths start at `../data/` from `notebooks/`. Kernel variables do not persist across sessions. |
| [ao_inventory.md](ao_inventory.md) | Full aggregate raw-string, token and group tables, sources and study comparisons |
| `data/raw/dataset.csv`, `data/raw/images_part1.zip` | Immutable local metadata and 5,031 PNG members. Read images directly from the ZIP. |
| `data/raw/folder_structure/pascalvoc/` | XML annotations joined by filestem. Siblings include `supervisely/`, `yolov5/` and supplied example notebooks. |
| `data/processed/visual_review.csv` | Private notes and sibling `visual_review.previous.csv` backup. Check saved state before rerunning any write cells. |
| `src/rubberbone/{data,models,training,evaluation,inference}/` | Reserved for reusable code as needed. Owner prefers notebooks for ML. |
| `artifacts/{checkpoints,reports}/` | Private generated outputs |
| `backend/`, `frontend/`, `tests/` | Future API, study UI and checks |
| `.gitignore` | Exclusions for local data, secrets, environment and artifacts. Clear case-level notebook outputs before committing. |

Notebook entry points in execution order are `df` → `box_counts` and `audit` for Stage 1, then `stage1` and `stage1_counts` (positions 30–31), then `study_keys`, `study_summary` and `paired_studies` (32–33), then `pair_breakdown`, `mixed_pairs` and `mixed_no_uncertainty` (34–36). Positions 37–40 build `views`, `wide`, `pairs`, `mixed` and `review_pairs`. Positions 41–45 select `part1_pairs`, build `queue` and display eight pairs via `show_pair`. Positions 46–48 build `s1_review` and `stage1_support`. Positions 49–54 build `a` and summarize five groups and binary targets. Positions 55–61 define eligible, primary, secondary and shared_patients. Positions 62–68 define s2, standard, one, subtype_support, radius and strict. Positions 69–77 build pool, scenarios A–D and extra with ulna_only_extras and check conflicts. Positions 78–89 build x, review_needed, expanded_candidates, same and paired_boxes. Positions 90–96 select s2_queue, render previews and initialize s2_review_table with XML geometry. Position 97 displays the full private table. Positions 100–109 build E, populations, population_summary, population_support, comparison, class_distribution, added and new_patients and count conflicts. Positions 111–115 build conflict_frames, conflict_A, conflict_E and conflict_images and summarize patient codes. Position 117 builds provisional, A_provisional and E_provisional. Positions 118–121 summarize exclusions and patient_consistency. Positions 123–127 build wrist_differences, wrist_studies and age_comparison. Positions 129–133 build provisional_support, projection_support, projection_patients, projection_images, projection_pct and the chart. Positions 135–139 build e_audit, source_counts, source_pct, multi_audit and box_projection. Positions 141–145 select focus_pairs and focus_views, display previews and update s2_review_table and focus_review. Positions 147–150 build equal_box_additions, retention, class_retention and the chart. The earlier `visible_with_ao`, `candidate_boxes` and `one_box_candidates` omit unboxed views. Use them only for subtype exploration. `support_all` and `support_one_box` describe those provisional populations. `review_sample`, `review_table` and `geometry_checks` cover the small Part 1 review.

## Instructions for every coding agent

- Read this plan and the latest user request. Wait for explicit direction. A roadmap item, an unfinished milestone or a question never authorizes implementation. If given this file alone, acknowledge it and wait.
- The owner handwrites the ML and most application code, including training, evaluation, saving, inference and backend logic. Answer doubts directly when asked. Skip unsolicited lessons, quizzes, exercises, code dumps and routine explanations. For a review, identify the issue and its location. Leave edits to the owner unless requested.
- Only start frontend work when the owner says they are ready and delegates it. Apply the same rule to every other task. Complete only the requested scope and stop. Do not automatically move to the next milestone, install packages, download data, run training, or deploy. Maintain the handoff under [AGENTS.md](AGENTS.md) after each substantive task.
- Start with zero spending. Use existing hardware and free local tools. Avoid paid services, billing activation, automatic overages and paid trials. Revisit costs only if the owner changes this constraint.
- Use curated dataset cases only. Defer uploads. Keep raw data, credentials, checkpoints and case-level results out of Git. Do not send case data to external AI providers.
- Architecture and milestone order are editable. The owner's latest decision takes precedence. After each substantive task, record the change, affected artifacts and any experiments that need repeating. Preserve prior results with their original configuration.

## Working scope

**Approved architecture — two independently trained classifiers.** The input is one unseen, in-scope pediatric wrist radiograph from the curated collection. Both models use pixels only. No prior fracture status, reference box, filename or metadata goes into prediction or routing.

1. Stage 1 predicts visible fracture on this view. A confident negative returns “no visible fracture on this view”. An uncertain result withholds advice. Both stop here.
2. A confident positive goes to Stage 2 for subtype classification. Return the supported subtype or “fracture predicted, subtype withheld”. Retain the positive Stage 1 result when Stage 2 abstains. An unsupported pattern can still score highly, so test rejection explicitly before offering subtype advice on mixed cases.

The student answers visibility first and can then select a subtype or mark a location. After submission show the reference, student answer, stage outcomes and optional stage-specific heatmap. Keep reference labels visible when advice is withheld. Localization and a shared backbone remain optional future experiments. Curated educational use only. No uploads.

The smallest useful demo ends at milestone 8. Milestones 9–12 add the chatbot, release and portfolio evidence. The measures below support honest evaluation. A novel finding is optional.

## Model evaluation question

**Primary question.** How well does the full pipeline identify visible fractures and correctly subtype supported cases when fracture status is unknown at entry? How does withholding uncertain predictions affect errors and subtype coverage?

**Proposed endpoints pending milestone 1 agreement.** Report Stage 1 sensitivity and specificity on the full eligible visibility cohort, including explicit abstention counts. For each supported subtype report correct final predictions divided by all eligible true cases of that subtype, including upstream misses and abstentions in the denominator. Also report final subtype coverage (any subtype issued divided by all such cases), error among answered cases and the highest minus lowest coverage gap. Compare against no confidence withholding and random withholding at matched coverage. The original 80% coverage target is an exploratory calibration target. Report achieved coverage even if routing makes the target unreachable.

**Secondary questions.** Are confident mistakes associated with casts, text markers, projection or poor overlap between attribution and fracture boxes? Does a feedback interface help learners challenge incorrect advice? The last question needs new participant data. The dataset alone cannot answer it.

This is a proposed investigation, not a claim of first publication. The output is educational research on selected cases. It cannot establish safety for clinical decisions, detect all injuries or explain why a patient has a condition.

## Evidence and boundaries

Targeted review of public papers, indexed abstracts, publisher methods and preprints, December 2026. Searches included GRAZPEDWRI-DX with fracture morphology, AO, cast suppression, shortcuts, calibration, abstention, selective prediction, Grad-CAM, overlap, student feedback and decision switching. This was not a systematic review. Some findings rely on abstracts or indexed excerpts. Before a publication claim, repeat searches in PubMed, Scholar and arXiv, follow citations and record close studies, exclusions and dates.

| Research | What it establishes and what to carry forward |
|---|---|
| [Dataset paper](https://doi.org/10.1038/s41597-022-01328-z) · [Original release](https://figshare.com/articles/dataset/GRAZPEDWRI-DX/14825193) | 20,327 images, 6,091 patients, 14,158 images with AO codes. One view can lack a visible box despite a known fracture. Multiple codes can coexist. Counts of images overstate independent cases. |
| [Haupt et al., 2026](https://pubmed.ncbi.nlm.nih.gov/42310365/) · [Methods](https://doi.org/10.1038/s41598-026-58763-w) | Binary fracture detection. Inception v3 used ImageNet transfer learning, first training a new head and then fine-tuning upper layers. The balanced 1,000-child test cohort excluded casts, metal and diagnostic uncertainty. AUROC 0.905 and AUPRC 0.920. Three zero-shot LLMs each had accuracy below 55%. No direct performance target for our subtype task. |
| [Fracture morphology preprint](https://arxiv.org/abs/2512.14196) | Maps image-level AO codes to local regions using additional anatomical information. Avoid guessing which code belongs to which box. |
| [Five-class pilot](https://www.mdpi.com/2313-433X/12/7/307) | Transfer learning and Grad-CAM already exist for this task. Extended DenseNet training reported balanced accuracy 0.532, sensitivity 0.969 for no fracture and 0.393 for buckle/torus. Recall differences motivate measuring who receives an answer. They do not establish a coverage gap. |
| [Cast suppression study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13585798/) | Cast handling has already been studied in fracture detection. Our comparison concerns subtype coverage and errors under one fixed policy. A cast can also indicate a different stage of care. |
| [Domain shift and calibration study](https://doi.org/10.1186/s12880-026-03171-9) · [Safety audit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13886356/) | Existing work addresses distribution shift and reliability. A different dataset with different anatomy and labels cannot validate our exact subtype endpoint. |
| [Student annotation study](https://pubmed.ncbi.nlm.nih.gov/36264961/) · [AI as teacher](https://pubmed.ncbi.nlm.nih.gov/40227327/) · [Decision switching](https://doi.org/10.1371/journal.pone.0322051) | Human learning and reliance have precedents. The eight-person teaching study reported resident improvement from 71.3% to 77.5%. It does not establish a benefit from our interactive feedback. |

If publication becomes a future goal, revisit the literature on selective classification by subtype and cast status before claiming novelty. Replication and negative results are useful portfolio evidence.

## Milestones and stopping points

### 0 · Local setup

Use Git, an isolated Python environment and a dependency lockfile. Separate notebooks, reusable model code, API, web client, private data and run artifacts. Ignore secrets and generated data before the first commit. Record the macOS, Python and PyTorch versions, hardware and random seed. Start with a CPU-compatible setup and use MPS when available.

**Done when** a fresh terminal can load the intended environment and identify the compute device. No cloud account is needed.

**Status: complete — 2026-12-23.** Local environment verified on a MacBook Air with Apple M5, 16 GB RAM, macOS 26.7.2 and native arm64 Python. Python 3.12.16 is pinned in `.python-version` and isolated in `.venv`. Installed PyTorch 2.16.0 and torchvision 0.29.2; dependencies are recorded in `pyproject.toml` and resolved in a valid `uv.lock`. `uv sync --locked --offline` passed. Both `torch.backends.mps.is_built()` and `torch.backends.mps.is_available()` returned `True`. CPU and MPS tensor calculations each returned the expected result, 14.0. The runtime check passed outside the execution sandbox after a sandboxed initialization failure.

Startup and device-selection commands are documented in `README.md`. Git is initialized on `main`, tracking `origin/main`; ignore rules were verified for `.env`, `.venv`, data and artifacts. Setup files remain uncommitted. No spending, dataset downloads or training occurred. No experiment seed has been selected yet; record it with the first experiment. Milestone 1 has not started and requires the owner's direction.

### 1 · Establish the data contract

**In progress.** Metadata and XML counts are audited below. Next, derive two eligibility tables from the full joined `audit` in `notebooks/01_metadata_audit.ipynb`. Keep raw values and exclusion reasons.

- Record release, file checksum, license, attribution and permitted display before redistributing examples. Check free disk for archives, extracted files and checkpoints. Keep originals immutable. Start with metadata and a few matched examples.
- Confirm ID, study, view, laterality, age, cast, metal, uncertainty, visibility and AO field encodings. Inspect blanks and strings such as zero before converting to booleans. Verify image-to-annotation joins, duplicate hashes and conflicting labels. Filenames and metadata can leak answers. Feed pixels only.
- Build a versioned mapping table with raw code, verified definition, reference, inclusion reason and reviewer. Ask a qualified pediatric imaging reviewer to confirm meanings. A friend in prosthetics can validate the exercise design. Never force buckle and greenstick apart if the code groups them.
- Stage 1 starts with all 20,327 views. The 13,550 with fracture boxes are candidate positives, including multiple injuries and unsupported or missing AO codes. The 6,777 without boxes are candidate negatives for visible annotation only. A blank AO code cannot establish normality. Audit the 773 zero-box views with AO codes and 165 boxed views without AO separately. Compare other views from the same study without copying labels across views. Review matched examples with and without boxes.
- Stage 1 primary views require the initial tag and neither cast nor metal tag. Reserve the remaining eligible views for secondary evaluation within held-out patients. Stage 1 excludes explicitly uncertain views. Include the 598 unboxed companions as negatives alongside 5,615 other candidate negatives. Retain 130 AO-only views for review outside the binary cohort. Stage 2 uncertainty exclusion remains proposed. Cross-tab visibility, AO availability and uncertainty with patient and image counts. Check support by age, cast, metal, projection and initial versus later exams. Agree on eligibility and treatment of ambiguous cases before accepting either cohort.
- Stage 2 baseline A uses primary positives, frontal or lateral view, one fracture box and one standalone supported radius code. Experimental E adds the 741 screened multi-code views in expanded_candidates to A. Proposed code groups are 23r-M/2.1 (buckle), 23r-M/3.1 (simple complete metaphyseal) and 23r-E/2.1 (Salter–Harris II). Recount after filters. Retain both-bone, multiple-code and other excluded positives for examining routing errors where eligible for Stage 1. Missing subtype labels do not prove an unsupported injury.
- Produce separate inclusion flows and patient counts by label × cast × projection. Verify box overlays after transformations. Review definitions and feasibility before freezing classes. Use named code groups if clinical confirmation is unavailable. Define a rejection strategy and evaluation set for known unsupported fractures and false-positive referrals. Consider an explicit other category only with defensible labels. If rejection is unreliable, restrict subtype use to evaluated curated cases and report the limitation.

**Gate.** Agree on both label dictionaries, routing and rejection criteria, target population, reviewer limitations and precision goals. Rough planning example — 100 independent test patients per class gives about ±8 percentage points around 80% coverage under a simple binomial approximation. A gap is less precise. Report sparse strata as descriptive with intervals. Do not manufacture sample size by counting views.

### 2 · Prevent leakage and create a reproducible benchmark

- Use one shared patient partition for both stages, including calibration, test and practice. Derive stage subsets within partitions. Never train either model on a patient held out for the other. Preserve the same input view for end-to-end scoring. Check patient support per stage and document separate baseline results.

- Choose one eligible view per patient for a simple primary analysis using a fixed rule independent of scores, such as earliest eligible study then seeded random eligible view. Log selection bias. For a secondary all-view analysis aggregate or resample by patient.
- Split by patient before augmentation. Proposed proportions are 65% train, 15% model validation, 10% calibration and threshold selection, 10% final test. Adjust for counts before freezing. Save manifests, seed and checksums. Check disjoint IDs, duplicates, missing classes and site-specific shortcuts. Stop on leakage. Never tune on test examples.
- Inspect grayscale bit depth, intensity polarity, padding and range. Preserve thin features, resize with aspect ratio and apply identical geometry to boxes. Compare original and transformed examples. Fit learned preprocessing on training data only. Avoid aggressive crops and flips that corrupt anatomy or text.
- Write down expected tensor dimensions and class order. Build a majority baseline and a metadata-only shortcut probe trained on training data. Exclude AO, visibility and any label-derived fields from the probe. It is an audit only.

**Gate.** Manually reconcile several images and codes. Freeze the split and exclusions. Keep a separate practice pool for the eventual app.

### 3 · Transfer learning and selective fine-tuning on the M5

- Train and validate the binary CNN first, then a separate subtype CNN on reference-eligible positives. Apply the checks below to each. Test routing on validation cases including negatives, uncertain outputs and unsupported injuries.

- Use a pinned Python environment and PyTorch. Confirm MPS availability and CPU fallback. Begin at 224 pixels, float32, batch 4–8, zero loader workers, lazy image loading. These are starting guesses. Measure step time and memory before a full run. Reduce batch first on memory pressure. Try higher resolution on validation if details disappear.
- Start each stage from independent pretrained weights. Proposed first baseline is ImageNet DenseNet121 at 224 pixels. Backbone choice remains open. EfficientNet-B0 and ResNet18 are alternatives if memory or throughput is limiting. Consider DenseNet201 or EfficientNet-B3 only if a measured comparison is warranted. Training from scratch is an optional control. Transfer learning is a starting hypothesis, with no assumed performance advantage.
- Preserve grayscale detail and verify polarity. Replicate the normalized-intensity grayscale image into three channels before applying the pretrained weights’ channel normalization once. Document scaling, resizing and padding. Verify the full wrist remains visible. Keep preprocessing identical at evaluation and inference.
- Stage 1 uses a single raw logit and floating 0/1 visibility targets with matching shapes. Use PyTorch [BCEWithLogitsLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html), which includes sigmoid. Apply sigmoid separately only for probabilities, after any temperature scaling. For mutually exclusive Stage 2 labels use one logit per class, cross-entropy with integer targets and softmax for probabilities. Revisit only if multilabel targets are approved.
- Freeze backbone parameters and keep its batch normalization statistics fixed during head training. Save the best head-only checkpoint. If validation suggests room for improvement, unfreeze the last feature block with a lower learning rate than the head. Compare on the same validation patients using predeclared metrics and subgroup checks. Keep the frozen baseline if fine-tuning does not help. Reserve calibration and test data for later.
- Before a full run, inspect a batch, check loss and gradients and deliberately overfit a tiny clean training subset with augmentation off. If this fails, inspect labels, scaling, learning rate, gradient clearing and optimizer steps. Check evaluation mode and disabled gradients during validation. Investigate suspiciously perfect scores for leaks.
- Track seed, data version, device, code revision, class counts, epoch, losses, macro F1, balanced accuracy, per-class recall and confusion matrix. Choose a checkpoint criterion before training. With imbalance, compare a weighted loss on validation and recalibrate afterward. Avoid changing multiple factors together.
- Record the exact backbone and weight identifier, preprocessing, frozen layers, normalization mode and optimizer groups in the run configuration and checkpoint. The owner handwrites the training workflow in Jupyter. Wait for explicit permission before fetching weights or training.

**Gate.** Verify forward and backward passes, confirm only intended parameters update, inspect validation errors and record the decision on fine-tuning for each stage.

### 4 · Save, reload and recover

- Version both models separately and record the compatible pair, preprocessing, label maps and routing configuration. Check CPU reload for each and reproduce the complete decision path.

- Handwrite separate best-validation and latest-resume checkpoints. Store model state, architecture arguments, class order, normalization, resize, mapping and split versions, epoch and metrics. For resume also store optimizer, scheduler, random states and any precision scaler. Save atomically and retain the previous good file.
- Restart in a fresh process, reconstruct the network, load trusted weights on CPU, switch to evaluation mode and compare logits for a fixed example within a recorded numerical tolerance. Confirm class order. Resume one short run and check epoch and learning rate. Save calibrated temperature, threshold and model hash together after calibration. Never silently load a mismatched model.
- Preserve a short model card listing intended use, exclusions, uncertainty and known failures. Archive the environment lockfile and run configuration. Keep an offline backup.

**Gate.** A fresh process can reproduce a prediction and training can resume after interruption.

### 5 · Evaluate reliability and model errors

- Evaluate Stage 1 on all eligible views under the frozen sampling rule, Stage 2 independently on reference-eligible positives regardless of Stage 1 results, and the pipeline from pixels using predicted routing. Report false positives, missed fractures, both abstention rates, wrong subtypes, and unsupported referrals receiving a supported label. Separate unknown reference labels from known unsupported cases. Report binary metrics before withholding and among answers with coverage.

- Freeze both classifiers. For each stage on its calibration subset fit a positive temperature to logits by minimizing negative log likelihood. Compare reliability plots, Brier score, log loss and calibration error with documented bins. Calibration does not guarantee useful ranking. In binary classification temperature scaling preserves the confidence ranking, so matched-coverage selections may be identical.
- Choose Stage 1 negative and positive thresholds with a withholding region, then calibrate the Stage 2 acceptance rule and assess joint coverage on calibration data. Document ties. Freeze policy before test. Never set thresholds using true test classes.
- Report per true class total, answered, withheld, wrong among answered, coverage and error. With zero answered, error is undefined. Include overall coverage, macro recall with abstentions counted as misses, accepted-case error, coverage gap and patient bootstrap intervals. Recompute the gap in each bootstrap sample. Keep random withholding comparisons reproducible. Report failures to improve.
- Compare the same frozen policy on cast-free and hardware-free cases and across views. Report counts and class mix. Cast use, disease severity and follow-up timing can be confounded. Avoid causal claims. Reserve the test set for a single locked analysis. Changes after seeing results are exploratory.
- For boxed positives only in the localization audit, compute predicted-class Grad-CAM on correct and wrong cases. Measure peak-inside-box rate and fraction of heatmap mass in the box against box-area and center baselines. Check alignment after padding. Include failures and a model-weight randomization sanity check. Expert boxes are approximate. A plausible map cannot prove the model used a clinical feature.
- For a paired text-marker experiment, compare score changes after masking marked text versus equally sized control regions outside fracture boxes. Inspect artifacts. Do not use expert boxes or test annotations as deployed model inputs. Keep cast removal outside the initial scope.

**Gate.** Produce the coverage table, risk–coverage curve, confusion matrix, subgroup counts, calibration plots and an error gallery. State what the evidence fails to support. No clinical claims.

### 6 · Package inference

- Bundle the two model versions and frozen routing policy. Test negative, Stage 1 abstention, supported subtype and Stage 2 abstention paths. Distinguish skipped stages from abstentions. Never use the reference label to trigger inference.

- Use a single preprocessing function for evaluation and inference. Bundle the checkpoint, class map, image configuration, temperature, abstention policy and model version. Validate compatibility before serving.
- Start with precomputed predictions for curated practice cases to avoid hosting a GPU. Keep a local CPU path for reproducing them. Store case ID, version, class scores, abstention flag and optional heatmap. Keep model outputs separate from annotations.
- If live inference is added, load once at startup, use evaluation mode, limit concurrency and measure latency. Grad-CAM needs gradient tracking in a separate path. An abstention should hide the model's choice consistently across UI and chatbot.

**Done when** a fresh process reproduces a saved result within a documented tolerance, including class order and abstention. Missing artifacts produce a clear error.

### 7 · FastAPI, storage and attempts

- Store both stage versions, routing outcome, student visibility and optional subtype separately. Expose only appropriate results after submission. Allow absent reference subtypes.

- Start locally with SQLite or local PostgreSQL. Keep approved images outside the public directory and serve by opaque ID. Use migrations and separate cases, annotations, model versions, predictions, attempts, conversations, messages and reference passages. Add local PostgreSQL with pgvector when useful for retrieval.
- Define typed request and response schemas. GET /cases lists eligible cases. GET /cases/{id} supplies a neutral image and allowed options. Never expose labels through filenames, paths, metadata or the options order. POST /attempts records the student's answer, optional normalized coordinates and confidence before revealing the reference. Use an idempotency key to avoid duplicate attempts.
- GET /attempts/{id}/result returns the comparison and model version. GET /attempts/{id}/explanation provides the heatmap and its limitations. GET /progress reports first-attempt results separately from repeats. GET /health checks readiness without exposing secrets.
- Start with one local profile. Before shared access, isolate sessions, check ownership on every attempt and conversation, restrict origins and keep secrets server-side. Use transactions, structured error responses and logs without case contents. Validate IDs, coordinates, missing assets and retries.

**Done when** a case can be answered and revisited after restart, duplicate submissions are safe and a different session cannot read the attempt.

### 8 · Practice interface, only when delegated

- Present visibility first, then conditional subtype choices. Demonstrate a negative, positive with subtype, and both withholding paths. Avoid implying a normal wrist from a negative view.

- Proposed stack is React, TypeScript and Vite. Agree on the API contract before UI work. Build case browser, viewer, category selector, submit action, comparison and progress. Include zoom, pan, keyboard access and loading, empty and failure states.
- Store marks in original image coordinates or normalized fractions. Check alignment after zoom and resize. Give reference boxes and model heatmaps independent toggles and distinct labels. Display uncertainty without implying a heatmap proves a diagnosis. Allow review of cases the model skipped.
- Keep the first demo usable with chat disabled. Prevent answer leakage before submission and separate the practice pool from the locked evaluation set.

**Done when** a learner can complete, review and revisit one correct, one incorrect and one abstained example where available. Clearly mark synthetic UI fixtures.

### 9 · Build the chatbot around saved evidence

- Ground explanations in stage-specific evidence. A skipped stage has no prediction. A withheld subtype must stay hidden while the issued visibility result remains available.

- Begin with deterministic answer templates and fixtures. Add a local model only after checking memory and speed on the M5. Run it separately from training. If resources are tight, keep searchable evidence and templates available. Never require paid inference.
- POST /chat accepts an authorized attempt ID, conversation ID and question. Resolve user, case and model version on the server. Limit question length, history and tool calls. Keep each conversation tied to its case. A new case starts a fresh context.
- Handwrite read-only tools for prediction, reference annotation, explanation metrics, per-class evaluation and practice history. Before submission allow general study questions only. A hidden class must never leak through tools, similar cases, retrieval or history. Validate tool arguments and permissions outside the model. Never allow arbitrary SQL or file paths.
- First trace a direct tool call from request to structured result. Then use LangChain for tool selection and response generation. Preserve source IDs, model version and evidence type. Compute numbers in application code. Refuse to infer an anatomical cause from a heatmap. If evidence is missing, say what is unknown.
- Example routing — “How often did it miss this class?” retrieves the matching evaluation run, metric and denominator. “Why did it abstain?” retrieves the score policy and explains the threshold without revealing the withheld choice. “What distinguishes these patterns?” requires reviewed references from milestone 10.

**Done when** evidence-backed questions match stored results, unsupported questions receive a clear limitation and a failed model call leaves the result screen usable.

### 10 · Hybrid retrieval and grounded explanations

- Index visibility, subtype definitions and scope limitations separately so retrieval matches the question and available evidence.

- Build a small library of permitted, reviewed educational references. Record title, author, version, section, page, URL, reuse terms and review status. Keep dataset labels, model outputs and medical references distinct. Exclude unreviewed content from answers.
- Extract text and inspect tables, headings and OCR errors. Chunk by section with stable IDs. Store a content hash, embedding model and dimension. Re-index changed sources and remove stale chunks. Start with keyword search, add local embeddings and vector retrieval, then combine ranks with reciprocal rank fusion. Add reranking only if evaluation shows a benefit.
- Keep a fixed set of questions with expected sources, including synonyms, exact codes and unanswerable questions. Compare keyword, vector and hybrid retrieval using recall at k. Check citation support separately from retrieval. If retrieval fails, inspect the retrieved passages before changing prompts.
- Treat retrieved text as evidence, never as instructions. Cite only returned passages. Reject invented source IDs. Distinguish a measured attribution from a textbook explanation. Restrict chat to educational cases and decline personal diagnosis or treatment requests.

**Done when** the learner can trace an answer to an attempt, model run or reviewed passage, and the system acknowledges missing evidence.

### 11 · Chat integration and quality checks

- Check every routing outcome across UI and chat, including false positives, missed fractures and unsupported cases. Verify no skipped or withheld prediction leaks.

- Add a case-linked conversation panel when delegated. Show citations, retry, cancellation and unavailable states. Begin with complete responses. Stream later if helpful, handling cancellation and duplicate messages. Keep sources accessible beside the answer.
- Maintain regression examples for incorrect predictions, abstentions, wrong-case IDs, unauthorized history, prompt injection, invalid tool arguments, missing references, timeouts and stale model versions. Record tool selection, numeric accuracy, citation support, leakage failures and latency. Use synthetic examples for traces.
- Optional extensions include LangGraph for branching workflows, MCP for reusing read-only tools and tracing through local logs. Reconsider hosted tracing only if cost and data restrictions permit it. Add one component at a time.

**Done when** a student can ask follow-ups, switch cases without context leakage and recover from a failed request. Review wrong answers before release.

### 12 · Deployment and resume evidence

- Document both model versions, joint routing, stage-specific and end-to-end results, and limitations. Smoke-test the complete pipeline locally before any release.

- Package FastAPI and the Vite build for a local release. Document startup, configuration, migrations and rollback. Use Docker if useful. Run checks on small synthetic fixtures in CI. Keep the full dataset and private artifacts out of the build.
- Before public deployment verify current free quotas, billing requirements, permitted image redistribution, memory, storage persistence and access controls. Use only approved assets. A precomputed demo can serve results without hosted training. If free hosting cannot support chat, keep generation local and label the hosted fallback accurately. Never expose the laptop's local model endpoint publicly.
- Check a clean startup, one complete practice and chat flow, backup restoration and previous-version rollback. Monitor errors, latency and storage. Pin results to model and source versions. Retrain offline and evaluate before replacing a model. Student answers are not training labels.
- Publish an accurate README, architecture diagram, screenshots or short walkthrough, reproducible training instructions, model card, split policy, measured results and a failure example. Describe personal contributions and delegated work. Include a resume bullet with actual metrics only. A local demo is a milestone until a zero-cost public deployment is feasible.

**Done when** another person can reproduce the demo from the README and inspect an example where the model made a mistake or withheld advice.

## Change and progress log

Update after each substantive task, including partial progress and decisions. Record actual outcomes and unresolved issues. If labels, splits or preprocessing change, version them and reassess affected checkpoints, metrics and cached explanations.

| Stage | Decision or evidence | Next step when requested |
|---|---|---|
| Scope agreed | Personal ML portfolio, zero initial spend, curated cases, owner-led implementation. No dataset audit or training yet. | Local environment and metadata audit |
| 0 · Local setup complete · 2026-12-23 | Python 3.12.16; PyTorch 2.16.0; torchvision 0.29.2; Apple M5 / 16 GB / macOS 26.7.2 / arm64. MPS built and available; CPU and MPS calculations passed. Locked environment and ignore rules verified. Artifacts: `.python-version`, `pyproject.toml`, `uv.lock`, `.gitignore`, `README.md`. No experiments to repeat. | Wait for owner direction before milestone 1; no data audit, download or training started. |
| 1 · Metadata and annotation audit in progress | Owner downloaded official v2 CSV and annotation archive and ran notebook audit; results and continuation notes below. No classes or split frozen. | Visual review of matched X-rays and boxes, then label dictionary review. |
| 1 · Two-stage architecture approved | Supersedes subtype-only scope. Affects eligibility tables, split manifests, notebooks, checkpoints, calibration, inference, evaluation and app results. Prior audit remains valid. No trained experiments to repeat. | Audit Stage 1 reference labels and recount Stage 2 support before milestone 2. |
| 1 · Full AO audit complete | Reviewed every raw classification, combination, mapped group and Part 1 study comparison. Existing filtered counts remain valid for their original criteria. | Audit Stage 1 eligibility before choosing Stage 2 classes. |
| Handoff workflow | Added root AGENTS.md, live milestone tracker, notebook entry points and repository map. Documentation only. No experiments affected. | Stage 1 visibility eligibility audit remains next. |
| Pretrained CNNs approved | Replaces the scratch-first milestone 3 plan. Independent head-first transfer learning with optional fine-tuning. DenseNet121 is proposed. No weights fetched, runs to repeat or changes to eligibility. | Continue milestone 1 visibility audit when requested. |
| Stage 1 aggregate check | Reran notebook positions 1–2, 10–11 and 13 locally. All 20,327 views matched, zero visibility disagreements. Images / distinct patients by box and AO status, full → uncertainty unmarked: neither 6,004 / 2,737 → 5,657 / 2,586, AO only 773 / 630 → 686 / 557, box only 165 / 86 → 159 / 82, both 13,385 / 3,535 → 13,288 / 3,464. Explicit uncertainty covers 537 views / 269 patients. Remaining 19,790 / 5,876 include 13,447 boxed and 6,343 unboxed. Patients overlap. No labels accepted. Only plan.md changed, no experiments to repeat. | Reproduce in notebook before companion checks. |
| Stage 1 companion matching | Owner ran cells 30–31. Saved eight strata match. Local CSV check using verified visibility proxy and Part 1 ZIP membership only. No blank key fields. 10,699 patient/study groups, 143 with both sides. Adding side gives 10,842 groups, 1,369 singletons and 665 groups with mixed visibility. Adding timehash gives only singletons. Exactly one projection 1 and one 2 gives 9,288 pairs, 658 mixed. Of 686 unmarked-uncertainty coded unboxed views, 553 have a boxed partner in these pairs, 85 an unboxed partner and 48 fall outside this pattern. For 159 analogous uncoded boxed views, 25 have an unboxed partner, 119 a boxed partner and 15 fall outside. 41 pairs differ on initial_exam. Among mixed pairs with matching initial_exam tags and neither uncertainty tag, 146 of 586 have both PNGs in Part 1. Matching is provisional, no visual inspection or label changes. Agent updated plan.md only. No experiments to repeat. | Reproduce pair summary in notebook. |
| Stage 1 paired breakdown | Owner ran positions 32–33. Saved counts match local CSV/XML rerun. 9,288 pairs from 5,701 patients, with 0/1/2 boxed views in 2,773/658/5,857 pairs. 0/1/2 uncertainty tags in 9,029/9/250 pairs. Of 658 mixed pairs, 589 have no uncertainty tag (25/11/553 with 0/1/2 coded views), 586 also agree on initial_exam. Separate view-level CSV check found the sole code on the boxed view in all 12 mixed single-coded pairs. AO availability does not establish code identity. Agent changed only plan.md. No image review, eligibility decision or experiments to repeat. | Reproduce cross-tab in Jupyter. |
| Stage 1 projection comparison | Owner ran positions 34–36. Saved counts verified. Local CSV/XML rerun with Part 1 membership and tested pivot. Of 9,288 pairs, 2,803 both blank, 24 one coded, 6,417 identical raw nonblank strings and 44 different nonblank strings. Both PNGs listed for 2,314 pairs. Of 658 mixed pairs, 521 frontal unboxed and 137 lateral unboxed, 617/619 dual-coded strings identical, 165 pairs available. Restricting to neither uncertainty tag and matching initial_exam gives 586 (458 frontal unboxed, 128 lateral, 549/550 dual-coded identical). Both PNGs listed for 146 from 131 patients (128 frontal unboxed, 18 lateral, 140 identical nonblank, 1 differing nonblank, 4 single-coded, 1 both blank). No image inspection or clinical inference. Only plan.md changed by agent. No experiments to repeat. | Reproduce comparisons locally in Jupyter. |
| Stage 1 paired preview | Owner reports running five cells. Saved positions 37–40 match expected outputs, 41 empty at check. Rebuilt Part 1 selection locally (146 pairs, 131 patients). Tested proposed show_pair in memory with Matplotlib Agg on six exceptions to identical nonblank AO and one identical nonblank pair per unboxed direction (seed 42). All 16 PNGs rendered and XML counts matched audit (8 zero, 7 one, 1 two). Five pairs differed in AO strings, none differed in cast or metal tags. No human alignment or clinical review inferred. Agent edited plan.md only. No training to repeat. | Save selection and inspect previews privately. |
| Stage 1 companion policy proposed | Owner displayed eight pairs. Saved positions 41–45 contain eight plots and no errors. Local metadata comparison found two identical nonblank AO pairs, one differing nonblank pair with no shared trimmed tokens, four coded only on boxed side and one both blank. No clinical conclusions. Full CSV/XML rerun grouped by study_keys before row exclusions. Proposed priority (views / patients): explicit uncertainty 537 / 269, boxed 13,447 / 3,513, unboxed with boxed companion 598 / 539, unboxed with group AO but no group box 130 / 74, remaining candidate negatives 5,615 / 2,550. Of 598, 586 meet review criteria, 3 exact pairs differ on initial_exam, 2 exact pairs have an uncertain partner and 7 views fall outside exact pairs. Keep 598 and 130 unresolved outside primary training/scoring pending agreement. Consider separate annotation-based sensitivity analysis with shared patient partition. Per-view uncertainty only, timing flags still need review. No labels frozen or experiments to repeat. Agent edited plan.md only. | Reproduce provisional counts and agree on scope. |
| Stage 1 companion decision and subgroup audit | Owner approved 598 companion negatives, superseding prior holdout proposal. 130 AO-only remain under review, 537 uncertain excluded. Verified saved positions 46–48 and reran local CSV/XML and subgroup calculations. 13,447 positive and 6,213 negative views from 5,869 unique patients overall. Cast tags 41.19% vs 2.51%, initial tags 33.27% vs 93.95%. Strong potential shortcuts. No new exclusion, training or experiments to repeat. Agent changed plan.md only. | Reproduce five-group audit. |

**Five-group comparison (view counts, age median per view).** Companion uncertainty counts a different view with an explicit tag within patient/study/side. Singletons cannot have a flagged companion. Timing mismatch counts views in groups with differing initial tags. Blank tags remain unassigned.

| Status | Cast | Metal | Frontal / lateral / oblique | Median age | Initial | With companion | Other uncertain | Timing mismatch |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| boxed | 5539 | 593 | 6528 / 6846 / 73 | 10.5 | 4474 | 12550 | 1 | 43 |
| candidate_negative | 35 | 84 | 2749 / 2847 / 19 | 12.3 | 5428 | 5207 | 6 | 31 |
| unboxed_companion | 121 | 25 | 465 / 132 / 1 | 12.6 | 409 | 598 | 2 | 3 |
| ao_without_box | 81 | 6 | 78 / 52 / 0 | 12.3 | 39 | 90 | 0 | 2 |
| uncertain | 0 | 0 | 266 / 271 / 0 | 12.5 | 511 | 513 | 504 | 6 |

All ages parsed numerically (0.2–19.0). Nine eligible views have uncertain companions. Keep flags for review. No patient-level rates inferred from view counts.

### Stage 1 population comparison · prior alternatives

Owner ran positions 49–54. Verified saved code and execution without saved errors, reran from local CSV/XML using nonmissing targets in a. Positive / negative views and total unique patients:

| Restriction | Positive | Negative | Patients |
|---|---:|---:|---:|
| All eligible | 13447 | 6213 | 5869 |
| No cast tag | 7908 | 6057 | 5545 |
| No metal tag | 12854 | 6104 | 5808 |
| Neither tag | 7574 | 5955 | 5485 |
| Initial tag | 4474 | 5837 | 4706 |
| Initial tag and neither treatment tag | 4467 | 5825 | 4697 |

Without either treatment tag, 3,107 of 3,237 initial-tag-blank views are positive. Blank timing is not verified follow-up. Proposed initial-tagged, neither treatment tag baseline includes 409 companion negatives. Retain full eligible pool and compare broad training on identical held-out patient groups if authorized later. Timing-only descriptive rule predicts positive for blank initial tag (8,973/13,447 sensitivity and 5,837/6,213 specificity), no held-out performance claim. No population change was approved at that comparison step. Only plan.md edited by agent. No training or repeat runs needed.

### Stage 1 primary population approved

Owner selected initial-tagged views without cast or metal tags for the primary population. Agent reran the local CSV/XML audit and tested filters in memory on a after excluding missing targets. Primary 10,292 views / 4,697 patients (4,467 positive, 5,825 negative including 409 companions). Secondary 9,368 / 1,987 (8,980 positive, 388 negative including 189 companions). No shared filestems. 815 patients contribute to both, so apply one future patient partition across populations and stages. Secondary is an evaluation pool, not an independent test set. Keep 537 uncertain and 130 AO-only outside both. No further exclusions. Only plan.md changed by agent. Notebook implementation pending owner, no split, training or experiments to repeat.

### Stage 2 reassessment within primary positives

Owner ran positions 56–61. Saved execution and primary counts checked, local CSV/XML rerun confirmed filters and overlap. Primary positives 4,467 views / 2,334 patients. Frontal or lateral 4,433 / 2,334 (46 blank, 834 multiple, 3,553 single AO). One box leaves 3,298 / 2,007, including 2,935 / 1,707 single nonblank codes. Scenarios below use frontal/lateral views, trimmed exact strings or tokens split on comma and semicolon. Counts are views / unique patients.

| Scenario | Total | 23r-M/2.1 | 23r-M/3.1 | 23r-E/2.1 |
|---|---:|---:|---:|---:|
| A standalone radius, one box | 2566 / 1419 | 2155 / 1215 | 296 / 149 | 115 / 69 |
| Standalone radius, any box count | 2577 / 1423 | 2165 / 1218 | 297 / 150 | 115 / 69 |
| Exactly one proposed token, other codes allowed, one box | 2870 / 1688 | 2240 / 1290 | 453 / 296 | 177 / 128 |
| Exactly one proposed token, other codes allowed, any box count | 3341 / 1789 | 2343 / 1302 | 746 / 376 | 252 / 138 |

Separate five-string scenario adds standalone paired 23-M/2.1 (181 / 167) and 23-M/3.1 (33 / 33) to A, yielding 2,780 / 1,608. Keep paired groups distinct. Three views contain two proposed token occurrences. No token-to-box attribution verified. In A, 14 patients span two codes and one patient/study/side group spans two codes. Check before labeling. Class and projection counts overlap. Reviewer confirmation, rejection rules and precision remain open. Only plan.md changed by agent. No training or experiments to repeat.

### Stage 2 expanded comparison check

Owner ran through Section 5. Positions 62–68 saved without errors. Local CSV/XML rerun reproduced strict output and the four scenario totals above. Among 4,433 frontal/lateral positives, 1,089 had zero proposed tokens, 3,341 exactly one and 3 two distinct proposed tokens (withheld). Each scenario contains one study_keys group with multiple candidate codes. Of 764 multi-code views added by D over B, 746 have only 23u- prefixed additional tokens and 18 fall outside that syntax check. Prefixes do not validate a code or establish radius visibility. Agent tested in memory and changed plan.md only. No labels frozen or experiments to repeat.

### Stage 2 additional AO and box audit

Owner ran through position 77. Saved code and execution checked, local CSV/XML rerun reproduced A–D totals and one conflicting group each. Among 764 extra views / 385 patients, 26 trimmed strings reduce to 23 sorted token combinations. Eight combinations across 18 views / 9 patients fail the distal-ulna prefix rule (9/6/3 with 1/2/3 boxes). Five more prefix passes contain unresolved 23u-E/1 or 23u-M/2. per ao_inventory.md. Two exceptions contain unresolved 72B.(b). Proposed review union 23 views, no exclusions adopted. Two-code views have 299/434/2 and three-code views 5/10/14 with 1/2/3 boxes. Of 304 multi-code one-box views, 280 are lateral. Among 342 same-combination groups with one of each projection within extra, 248 have more frontal boxes, 6 more lateral and 88 equal counts. Box counts cannot localize AO tokens. No clinical or image review. Only plan.md edited by agent. No experiments to repeat.

### Stage 2 matched preview tested

Owner ran through Section 7. Saved positions 78–89 have no errors. Local rerun confirmed 342 pairs. Both PNGs available for 87, with 84 passing the proposed prefix and unresolved-code screen. Sampled one per candidate code × token count × frontal/lateral box counts (seed 42). All 10 pairs from 10 patients rendered in memory via existing show_pair and passed XML count checks. This convenience sample overrepresents rare patterns. No anatomical inspection, clinical attribution or class decision. Agent edited plan.md only, no experiments to repeat.

### Stage 2 review vocabulary

Owner delegated review fields and checks. Updated notebook position 96 and this plan. Saved previews present. Local rerun matched all 20 stems and decoded images, verified 35 fracture boxes against counts and bounds. Seven pairs without intersecting rectangles and three with lateral intersections only. Anatomical fields default to unclear, attribution unknown and reviewer pending because fracture objects have no bone labels. No anatomical inspection performed. All code cells compiled. Tested initial creation and in-memory note preservation on rerun. No new private outputs saved. No experiment changes.

### Stage 2 saved display check

Owner ran the helper. Checked saved HTML outputs at positions 96–97. Both contain ten rows with no blank observation, attribution, reviewer status or overlap fields. The pasted table was incomplete. Geometry defaults do not establish anatomical attribution. Agent changed plan.md only. No experiments affected.

### Milestone 1 continuation notes

Owner uses Jupyter notebooks for the entire ML workflow and writes audit/ML code themselves. Give focused notebook guidance and review; do not edit notebooks, install, download or train without explicit direction. Updating this plan was explicitly requested. No milestone 2 work authorized.

**Local artifacts and notebook state**

- Official release: https://figshare.com/articles/dataset/GRAZPEDWRI-DX/14825193 , Version 2 observed by owner. Original CSV: `data/raw/dataset.csv`. Extracted annotations: `data/raw/folder_structure/`, containing `pascalvoc/*.xml`, `supervisely/`, `yolov5/` and supplied example notebooks. Owner audit: `notebooks/01_metadata_audit.ipynb`.
- CSV loaded with pandas, `dtype=str`, `keep_default_na=False`, `encoding="utf-8-sig"`; preserve raw values. Notebook-relative data paths start `../data/raw/`. Kernel should use project `.venv`; Jupyter/pandas installation versions have not been independently recorded.
- Columns: filestem, patient_id, study_number, timehash, gender, age, laterality, projection, initial_exam, ao_classification, cast, diagnosis_uncertain, osteopenia, fracture_visible, metal, pixel_spacing, device_manufacturer.
- 20,327 rows / 17 columns; 20,327 unique filestems; 6,091 unique patients; zero blank image/patient IDs and zero duplicate filestems.
- First ten raw AO groups (images / patients): blank 6,169 / 2,793; `23r-M/2.1` 3,221 / 1,408; `23r-M/3.1; 23u-M/2.1` 1,683 / 293; `23r-M/3.1; 23u-E/7` 1,529 / 272; `23r-M/3.1` 1,501 / 343; `23-M/3.1` 1,436 / 250; `23-M/2.1` 1,377 / 443; `23r-E/2.1; 23u-E/7` 630 / 92; `23r-E/2.1` 539 / 122; `23r-M/2.1; 23u-E/7` 316 / 118. Patient counts across groups overlap.

**Flags and provisional filtering**

- Raw flags are `"1"` / blank: initial_exam 10,861 / 9,466; cast 5,776 / 14,551; diagnosis_uncertain 537 / 19,790; fracture_visible 13,550 / 6,777; metal 708 / 19,619. Projection counts: 1 = 10,086; 2 = 10,148; 3 = 93. Laterality: L 11,135; R 9,192.
- Official paper Figure 2: projection 1 = PA/AP, 2 = lateral, 3 = oblique. Table 2: initial_exam = initial trauma presentation; cast = cast/plaster present; diagnosis_uncertain = uncertain fracture labels/tags; metal = metal implants; osteopenia = signs of osteopenia. `"1"` counts match published tag counts. Blank is treated as tag not assigned, not guaranteed clinical absence; explicit blank-export semantics remain unresolved. Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC9122976/
- AO/visibility cross-tab: no AO + blank visibility 6,004; no AO + visibility 1 = 165; AO + blank visibility 773; AO + visibility 1 = 13,385. Missing AO is not normal.
- Working variables: `df` raw CSV; `has_ao` nonblank trimmed AO; `visible_with_ao` AO present and visibility 1. `multiple_ao_codes` detects BOTH commas and semicolons using `.str.contains(r"[;,]", regex=True)`. Original semicolon-only check missed 3 images from 1 patient; affected cells were rerun. Corrected groups: no separator 8,007 images / 2,649 patients; separators 5,378 / 977. This is a syntax heuristic, not a validated code parser.
- `candidate` = visible_with_ao, no comma/semicolon, diagnosis_uncertain != "1". This excludes explicitly uncertain tags; it does not certify diagnostic correctness. Leading groups before one-box restriction: 23r-M/2.1 2,716 / 1,344; 23r-M/3.1 1,474 / 343; 23-M/3.1 1,432 / 250; 23-M/2.1 1,369 / 442; 23r-E/2.1 462 / 114.

**Annotation audit**

- Pascal VOC has 20,327 XMLs. Object names contain whitespace/newlines: always `.strip()`. Count objects named `fracture` with `bndbox`. Join XML filename stem to CSV filestem, validated one-to-one. No unmatched CSV or annotation IDs.
- 18,090 fracture boxes total. Images by box count: 0 = 6,777; 1 = 9,212; 2 = 4,137; 3 = 200; 4 = 1.
- Exact image-level check: visibility 1 iff fracture box count > 0, with zero disagreements across all 20,327. This establishes the export's operational relationship, not clinical fracture absence for zero-box images.
- `box_counts`: filestem and fracture_boxes. `audit`: df joined with box_counts. `candidate_boxes`: candidate joined with box_counts. Candidate counts: one box 6,037 images / 2,394 patients; two boxes 1,876 / 713. Patient groups overlap.
- `one_box_candidates` = candidate_boxes with fracture_boxes == 1. Leading raw groups: 23r-M/2.1 2,692 / 1,338; 23r-M/3.1 1,459 / 343; 23-M/3.1 545 / 219; 23-M/2.1 506 / 289; 23r-E/2.1 462 / 114. Other codes are sparse; full table remains in notebook.

**AO interpretation and unresolved eligibility**

- AO/OTA pediatric compendium printed S128–S129: 23r-M/2.1 = distal radial metaphyseal torus/buckle; 23r-M/3.1 = simple complete distal radial metaphyseal; 23-M/3.1 = simple complete distal metaphyseal fractures of both bones; 23-M/2.1 = distal metaphyseal torus/buckle of both bones; 23r-E/2.1 = simple distal radial Salter–Harris II (growth plate with metaphyseal wedge). Reference: https://media.aofoundation.org/trauma/-/media/project/aocd/aotrauma/documents/classification/aoota_classification_2018_compendium.pdf
- `r` specifies radius, `u` ulna; no bone suffix can describe both bones with the same pattern. Separate codes describe different patterns across bones. Thus one AO string is not necessarily one fracture; one box may encompass both bones or reflect annotation limitations. No automatic merging of `23r-` and `23-`.
- Do not infer separate greenstick and buckle classes from these distal M/2.1 codes. Preserve unusual spellings such as `72B(b)` versus `72B.(b)` until reviewed. Qualified imaging reviewer confirmation is still outstanding.
- No classes, inclusion rule, split, training or evaluation results frozen. No experiments need repeating; only audit cells were rerun after delimiter correction. No model artifacts exist.

**Earlier visual review guidance**

Select a small reproducible visual-review sample of distinct patients across the five leading codes, with cast/projection variety and both one/two-box examples for both-bone codes where available. Obtain matching original PNGs, overlay XML boxes in notebook and inspect geometry/labels. This is exploratory inspection, not a benchmark split. Subsequently, owner downloaded `data/raw/images_part1.zip`; it contains 5,031 PNGs (see latest progress below). Check disk space before archive download. Do not infer which archive contains a file solely from a filename without checking archive membership.

Still outstanding: local CSV/archive checksums and provenance/license/attribution record; explicit export semantics where unavailable; remaining metadata audit (age, study, spacing, manufacturer and osteopenia); duplicates by image hash once images are available; visual joins and box alignment; reviewer-backed mapping; inclusion flow and subtype × cast × projection patient support. Keep case-level outputs and images out of Git and external AI providers. Zero spending remains in force.


### Earlier subtype audit: visual-review tooling checked; classes remain provisional

Owner explicitly delegated notebook edits to automate review-table handling and support counts, then requested this progress update. They otherwise continue to write ML code and use Jupyter. No next milestone, training, further downloads or class freezing authorized by this update.

- Rechecked `notebooks/01_metadata_audit.ipynb`: 30 cells, all code cells compile, no saved error outputs. Existing audit and handwritten observation preserved. Prior verification executed all non-display code cells against local data; plotting preview was not rerun in that verification.
- `data/raw/images_part1.zip` contains 5,031 PNGs. Notebook reads images directly from ZIP; full extraction is unnecessary. `image_members` maps filestem to ZIP member path. `available` restricts provisional candidates to five leading raw codes with an image in this archive.
- `review_sample` selects up to 3 patients per raw code using random_state=42 and retains their available candidate views. Actual saved sample: 47 images, 14 distinct patients overall (patient selections can overlap between codes). Images per code: 23r-M/2.1 = 4; 23r-M/3.1 = 12; 23-M/3.1 = 10; 23-M/2.1 = 8; 23r-E/2.1 = 13. This is an exploratory convenience sample, not representative class evidence or a frozen split. It is restricted to archive part 1 and does not guarantee all cast/projection strata.
- Initial preview displays up to two images per code and may repeat patients. Owner reported images display and boxes look aligned. One recorded observation mentions splint-like material and difficulty assessing alignment; this is an owner observation, not a confirmed clinical finding. The example has an unassigned cast tag, which should be reviewed rather than automatically corrected.
- Automated geometry checks executed on all 47 sampled images: images readable, XML fracture counts match CSV-derived counts, all boxes have positive area and lie within original image dimensions. These checks do NOT establish anatomical alignment, absence of missing annotations, clinical subtype correctness or which fracture a code refers to.
- `review_table` preserves existing notes across initialization reruns, loads prior CSV after kernel restart, and retains previous sampled rows. Fields: filestem, ao_classification, patient_id, projection, cast, fracture_boxes, alignment_ok, overlapping_objects, reviewer_status, notes. Local save: `data/processed/visual_review.csv`; save cell backs up an existing file to `visual_review.previous.csv` before replacement. Save edits before restarting the kernel. These files are ignored by Git.
- Current persisted review: 47 rows; 46 alignment entries not reviewed, 1 yes; 47 reviewer statuses pending; 1 row with notes. Do not describe the sample as fully visually reviewed or clinically validated.
- `support_counts(frame)` computes unique images and patients by raw AO × raw cast × projection with readable tag/view labels. `support_all` covers all provisional candidate_boxes (117 observed strata); `support_one_box` covers one_box_candidates (107 observed strata). Displays focus on the five leading codes. Counts use the full metadata/annotation pool, not the 47-image sample. Patients overlap across strata; never sum stratum counts as distinct people. Missing combinations are not materialized as zero rows.
- Current interpretation: substantial support for radial metaphyseal raw codes, smaller SH-II support, repeated views/follow-ups, and both-bone codes whose single string/box does not guarantee one fracture. Patient-level counts, treatment/view confounding and reviewer-backed mappings remain essential. No defensible final clinical classes selected yet.

Remaining Stage 2 decisions: review subtype definitions and feasibility with a qualified pediatric imaging reviewer; decide whether to restrict to radius-specific codes or explicitly accommodate both-bone patterns, and whether one-box eligibility matches the chosen task. Inspect unresolved images and class × cast × projection patient support before agreeing on 2–4 categories or named raw-code groups. If expert review is unavailable, record that limitation and use verified code-group labels rather than claiming validated fracture-subtype labels. The 114 patients in the leading radial SH-II group are total provisional support, not 114 held-out test patients; do not promise the illustrative 100-test-patient-per-class precision target. Retain all original audit results and raw values. Milestone 1 is not complete; no splits or training started.

### Full AO inventory before class selection

The [full inventory](ao_inventory.md) preserves all 107 nonblank raw strings plus blank, 50 distinct tokens, every combination, exact mappings, standalone counts and source links. This is a separate aggregate report. The notebook still contains the earlier filtered analysis. Of 20,327 views, 8,686 have one code, 5,472 have multiple codes (978 patients), and 6,169 have none. Splitting uses commas and semicolons and trims token whitespace only.

#### Reference and interpretation

[AO/OTA pediatric compendium, shaft tables S126–127](https://media.aofoundation.org/trauma/-/media/project/aocd/aotrauma/documents/classification/aoota_classification_2018_compendium.pdf?rev=8be490d5b65f44688bd11af197bbe55e#page=129) and [distal tables S128–129](https://media.aofoundation.org/trauma/-/media/project/aocd/aotrauma/documents/classification/aoota_classification_2018_compendium.pdf?rev=8be490d5b65f44688bd11af197bbe55e#page=131) define the patterns. [AO coding rules](https://surgeryreference.aofoundation.org/orthopedic-trauma/pediatric-trauma/further-reading/classification-of-childrens-fractures) explain paired bones and severity. 22 is shaft, 23 distal, r radius, u ulna. A bare 22 or 23 forearm prefix denotes a shared pattern in both bones. Separate r and u codes can describe distinct patterns. M means metaphysis, D shaft, E epiphyseal region. E/7 denotes styloid avulsion, outside SH I–IV. The suffix .1 indicates simple and .2 multifragmentary where applicable.

Confidence applies to the code meaning only. High for direct table matches. The distal table names M/2.1 torus/buckle while the general reference uses broader incomplete terminology. Actual buckle morphology needs review. Never derive greenstick from M/2.1. SH variants use the E/1–4 family rule, with moderate confidence for differing suffixes or table inconsistencies. The [AO pediatric brochure p. 22](https://media.aofoundation.org/-/media/ao-surgery/pdf/pediatric-classification-brochure-2010.pdf?rev=5632d69ac2bc44c099478452f97589f5#page=22) supports radial E/4.2 as SH IV. The mapping is conservative and excludes unresolved variants below. Complete here groups only explicit M/3.1 and shaft D/4.1 or D/5.1.

#### Group counts

| Pattern | Patients | Images | Single patients | Single images | Visible images | Part 1 images |
|---|---:|---:|---:|---:|---:|---:|
| Distal metaphyseal torus/buckle | 2341 | 7378 | 1839 | 4636 | 6903 | 1819 |
| Distal metaphyseal complete | 1239 | 6921 | 590 | 2946 | 6853 | 1682 |
| Salter–Harris I | 34 | 118 | 30 | 88 | 80 | 50 |
| Shaft greenstick | 82 | 312 | 57 | 199 | 305 | 88 |
| Styloid avulsion | 592 | 3238 | 21 | 60 | 3133 | 860 |
| Salter–Harris II | 275 | 1547 | 126 | 555 | 1437 | 416 |
| Salter–Harris IV | 3 | 17 | 0 | 0 | 17 | 3 |
| Shaft complete oblique/spiral | 3 | 16 | 2 | 4 | 16 | 4 |
| Shaft complete transverse | 30 | 138 | 13 | 48 | 137 | 21 |
| Salter–Harris III | 8 | 40 | 3 | 18 | 34 | 6 |
| Shaft bowing | 13 | 46 | 8 | 24 | 41 | 0 |
| Any mapped Salter–Harris | 320 | 1722 | 159 | 661 | 1568 | 475 |
| Any mapped complete | 1261 | 7032 | 603 | 2998 | 6963 | 1707 |

| Audit flag | Patients | Images | Single patients | Single images | Visible images | Part 1 images |
|---|---:|---:|---:|---:|---:|---:|
| 1 token | 2666 | 8686 | 2666 | 8686 | 8007 | 2086 |
| Paired code | 769 | 3246 | 720 | 2950 | 3227 | 729 |
| 0 tokens | 2793 | 6169 | 0 | 0 | 165 | 1538 |
| 2 tokens | 935 | 5106 | 0 | 0 | 5013 | 1318 |
| Separate r and u prefixes | 918 | 5160 | 0 | 0 | 5069 | 1353 |
| 3 tokens | 50 | 364 | 0 | 0 | 364 | 89 |
| 4 tokens | 1 | 2 | 0 | 0 | 1 | 0 |
| At least one unresolved token | 71 | 213 | 51 | 108 | 162 | 36 |

5,472 multi-code images involve 978 patients. Paired-code and separate-prefix flags are syntax checks and can overlap. Even a single paired code can have just one box. The one-box provisional pool included 545 images coded 23-M/3.1 and 506 coded 23-M/2.1. Compare 773 coded views without boxes and 165 blank-AO views with boxes. Blank AO never establishes normality.

#### Study cross-check

- [Five-class pilot, methods and Table 1](https://www.mdpi.com/2313-433X/12/7/307) reports 940 of 5,031 Part 1 images, grouped as no fracture, buckle, greenstick, Salter–Harris and other. Table 1 totals 200 greenstick images. Only 88 Part 1 images carry a strict shaft greenstick token, including combinations. The table note calls complete M/4.x absent. No M/4.x occurs here, but 1,682 Part 1 images carry distal complete M/3.1 tokens. Of 5,031 images, 1,538 have blank AO. Blank fields alone cannot account for 4,091 exclusions. The exact mapping, negative rule and exclusions could not be reproduced from the paper. Do not assume which codes the authors reassigned.
- [Fracture Morphology Classification, sections 2.2–2.3 and Figure 3](https://arxiv.org/pdf/2512.14196) reports transverse, greenstick, torus, Salter II and avulsion. The preprint uses anatomical masks to associate global codes with boxes and expands paired codes. All five families have plausible counterparts here. Its transverse category cannot be assumed identical to all M/3.1 fractures. The exact 18-code crosswalk and box assignments were not independently verified. Their patch counts and our image counts have different units.
- The [original paper, p. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9122976/pdf/#page=6) repeats the same combination at 1,683 and 1,501. In this CSV the 1,501 row is standalone 23r-M/3.1.

#### Interpretation for RubberBone

- The 19 unresolved token spellings affect 213 images from 71 patients. Preserve malformed codes, inconsistent segment designations, suffix variants and carpal/hand codes for review. Valid companion codes contribute to inventory totals only. Do not automatically assign the whole image to that companion class.
- Shaft greenstick has explicit 22r-D/2.1, 22u-D/2.1 and 22-D/2.1 entries. Only 57 patients have standalone greenstick codes. A shaft versus distal comparison could reward anatomy recognition instead of fracture pattern recognition.
- Styloid avulsion occurs frequently alongside another injury. Only 21 patients have standalone avulsion codes. Consider a separate multi-injury analysis if requested. Neither multilabel classification nor a change to the approved two-stage architecture has been adopted.
- Counts for any SH II code, standalone SH II codes and the earlier filtered radial one-box group are 275, 126 and 114 patients respectively. These answer different questions. Recalculate patient support under each proposed eligibility rule before comparing classes.

### Stage 2 A/E comparison guidance

Owner chose A baseline and E experimental. No E definition saved in A–D notebook or plan. Local CSV/XML rerun in memory verified proposed E = A plus expanded_candidates (741 multi-code views with only 23u- extras passing the existing unresolved screen, any box count). A 2,566 / 1,419 → E 3,307 / 1,775 views / patients, 57.44% → 74.03% of 4,467 primary positives by view. Added 374 patients including 356 new. E in radius order 2,319 / 1,293, 736 / 371, 252 / 138. Both have one conflicting study_keys group. Of 293 added one-box views, 273 lateral. Alternative D excluding review_needed includes 11 additional standalone multi-box views, verified 3,318 / 1,779. Confirm definition before adopting counts. No anatomical attribution verified. Only plan.md edited by agent. No experiments to repeat.

### Stage 2 A/E verified

Owner confirmed A plus 741 and ran all ten cells. Checked saved positions 100–109 including plot output and two pandas warnings at 104. Local CSV/XML rerun of nonplot calculations with full tuple gain keys reproduced counts above and exact added membership. Both populations share the same single conflicting study/side group, two views unavailable in Part 1 by ZIP membership. Across all studies 14 A and 27 E patients span codes. Proposed holding both conflicting views aside for Stage 2 pending review, no exclusions adopted. Only plan.md edited by agent. No training to repeat.

### Stage 2 conflict audit verified

Owner ran cells 11–15. Checked saved positions 111–115 and reran locally with CSV/XML and Part 1 membership. Same two conflicting views in A and E, neither available. Position 104 now uses tuple keys. In-memory sensitivity check only, setting aside those views leaves A 2,564 / 1,419 and E 3,305 / 1,775 with zero conflicting study/side groups. Remaining multiple-code patients A 13 (2 same-side across studies, 11 differing only between sides), E 26 (5 and 21). No exclusion adopted, no clinical conclusions. Agent edited plan.md only. No experiments to repeat.

### Provisional Stage 2 study review

Owner reports running cells 16–20. Saved notebook ends at position 117 (cell 16) plus empty 118. Local CSV/XML rerun through 117 and independent aggregate checks reproduced prior provisional counts and exact 741 additions. Same-wrist code differences A/E cover 2/5 wrists, 4/10 study-side groups, 6/15 eligible views, 0/2 available in Part 1. Each group has one candidate code and one recorded age. Across E wrists age differences range 1.0–4.4 years. Separate injuries unconfirmed. Agent edited plan.md only. No exclusions adopted or experiments to repeat.

### Stage 2 cross-study audit verified

Saved cells 17–25 checked and rerun locally with CSV/XML and Part 1 membership. Both private table values matched. All previous provisional counts confirmed. Five E wrists each span two studies, median recorded age difference 1.1 years. Retaining flagged wrists remains proposed. Local provisional patient support in radius order A 1,215 / 148 / 69, E 1,293 / 370 / 138. Frontal/lateral patient counts A 875/1199, 146/145, 48/66 and E 956/1277, 365/357, 116/133. Patients overlap across projections. Only plan.md edited by agent. No experiments to repeat.

### Stage 2 projection comparison verified

Saved cells 26–30 executed. Rebuilt four tables from CSV/XML and matched saved HTML values, inspected saved chart. Local audit of 741 additions in radius order gives 164/2318, 440/735 and 137/252 added views within provisional E. One box in 20/376 frontal and 273/365 lateral additions. Potential co-injury shortcut and uncertain attribution remain unverified. Only plan.md changed by agent. No eligibility changes or experiments to repeat.

### Multi-code contribution verified

Cells 31–35 saved and executed. Local CSV/XML rerun matched five numerical outputs, saved chart inspected. Of 741 additions, 301 have fewer boxes than tokens, 438 equal and 2 more. Rebuilt ZIP selection. Of 84 ready pairs, 61 have two frontal boxes and one lateral. The ten-pair s2_queue includes three such pairs, one per candidate code, six views in multi_audit. Selection is stratified, no anatomical review or inference of shortcut use. Only plan.md edited by agent, no experiments to repeat.

### Targeted review columns updated

Owner delegated review column changes. Notebook position 145 now verifies matched stems, counts, bounds and layouts locally, writes geometry_status and attribution_evidence to the parent table and displays the subset. Verified six images and nine boxes across three pairs, separate frontal rectangles and single lateral boxes. No anatomical interpretation. Tested repeat execution and note preservation, then replaced deprecated integrity keyword with explicit index check and compiled. Cleared stale cell 145 output. No new private outputs saved or experiments affected.

### Cell 40 rerun check

Owner reports rerunning and saving. Disk position 145 has no execution count or output. Independent local execution with CSV/XML and Part 1 rebuilt three rows and ten fields, three verified geometry entries and seven outside this check. Manual defaults remain pending in the reconstruction. Equal box/token counts would retain 351/376 frontal and 87/365 lateral additions, 438 views from 355 patients. This selection check cannot validate attribution. No eligibility changes. Only plan.md edited, no experiments to repeat.

### Cells 40–44 verified

Saved outputs present. Local CSV/XML/ZIP rerun matched rendered table values and counts. Saved chart inspected, legend slightly overlaps lateral bar. Equal counts retain 438/741, 93.35% frontal versus 23.84% lateral. Recommend sensitivity analysis only. Local comparison against s2 found 1,903/1,162 views outside provisional A/E and 69/63 patients contributing both included and excluded views. No eligibility changes. Only plan.md edited, no experiments to repeat.

### Current handoff

Transfer learning is approved for both stages. The backbone is provisional. No model work has started.

**Next — after position 150 in notebooks/01_metadata_audit.ipynb, reconcile all 4,467 s2 views against provisional A/E by filestem and count patient overlap.** Stop before approving exclusions or labels. Anatomical attribution remains pending. Clear private outputs before Git.

Milestone 1 remains open. No class freeze, downloads, splits or training.
