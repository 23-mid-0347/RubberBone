# RubberBone · Wrist Lab

A personal ML portfolio project for practicing pediatric wrist X-ray classification on curated GRAZPEDWRI-DX cases. The aim is to build, evaluate, save and serve a model you understand, then ship a working study app with an optional chatbot. Publication and a formal student study are outside the current goal.

## Instructions for every coding agent

- Read this plan and the latest user request. Wait for explicit direction. A roadmap item, an unfinished milestone or a question never authorizes implementation. If given this file alone, acknowledge it and wait.
- The owner handwrites the ML and most application code, including training, evaluation, saving, inference and backend logic. Answer doubts directly when asked. Skip unsolicited lessons, quizzes, exercises, code dumps and routine explanations. For a review, identify the issue and its location. Leave edits to the owner unless requested.
- Only start frontend work when the owner says they are ready and delegates it. Apply the same rule to every other task. Complete only the requested scope and stop. Do not automatically move to the next milestone, install packages, download data, run training, deploy or edit this plan.
- Start with zero spending. Use existing hardware and free local tools. Avoid paid services, billing activation, automatic overages and paid trials. Revisit costs only if the owner changes this constraint.
- Use curated dataset cases only. Defer uploads. Keep raw data, credentials, checkpoints and case-level results out of Git. Do not send case data to external AI providers.
- Architecture and milestone order are editable. The owner's latest decision takes precedence. When asked to update the plan, record the change, affected artifacts and any experiments that need repeating. Preserve prior results with their original configuration.

## Working scope

A student studies a curated X-ray, picks a category and optionally marks a location. After submission, show the reference annotation, their answer, the model result or abstention, and an optional heatmap. The student can ask about a result, inspect errors and revisit difficult cases. Keep reference labels visible even when model advice is withheld. Use the classifier only on the population it was evaluated on.

The smallest useful demo ends at milestone 8. Milestones 9–12 add the chatbot, release and portfolio evidence. The measures below support honest evaluation. A novel finding is optional.

## Model evaluation question

**Primary question.** On held-out pediatric wrist radiographs with a visible, annotated fracture and a defensible subtype label, does withholding low-confidence model answers reduce errors while preserving coverage across subtypes? Do differences persist on images without casts or hardware?

**Primary endpoint.** At a single threshold chosen to answer about 80% of calibration cases, report the gap between highest and lowest true-subtype coverage in percentage points. Always show the actual class counts, coverage, error among answered cases and overall coverage alongside the gap. Compare with answering every case and random withholding at matched coverage. A trivial model that skips a difficult class can appear excellent. The 80% target is an experimental choice, not a clinical threshold. Show the full risk versus coverage curve as secondary evidence.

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

First task — obtain the official metadata CSV when ready. Handwrite a small audit that prints headers, row count, unique patients, missing IDs and ten most frequent raw AO strings with both image and patient counts. Report image and patient counts separately. No neural network needed yet.

- Record release, file checksum, license, attribution and permitted display before redistributing examples. Check free disk for archives, extracted files and checkpoints. Keep originals immutable. Start with metadata and a few matched examples.
- Confirm ID, study, view, laterality, age, cast, metal, uncertainty, visibility and AO field encodings. Inspect blanks and strings such as zero before converting to booleans. Verify image-to-annotation joins, duplicate hashes and conflicting labels. Filenames and metadata can leak answers. Feed pixels only.
- Build a versioned mapping table with raw code, verified definition, reference, inclusion reason and reviewer. Ask a qualified pediatric imaging reviewer to confirm meanings. A friend in prosthetics can validate the exercise design. Never force buckle and greenstick apart if the code groups them.
- Start with one visible annotated fracture, one unambiguous code and no uncertain diagnosis. Inspect multi-code, missing-box and multi-view records separately. Missing code does not mean normal. Do not train a general fracture detector from a fracture-only cohort.
- Produce an inclusion flow, patient counts per subtype × cast × projection and a random contact sheet with transformed boxes. Select 2–4 supported categories, preferably at least three. If code meanings remain unresolved, predict named code groups only. If support collapses, use localization with subtype-stratified detection errors where possible. If casts are sparse, use projection as the secondary comparison. Document any change before training.

**Gate.** Agree on a label dictionary, target population, reviewer limitations and precision goals. Rough planning example — 100 independent test patients per class gives about ±8 percentage points around 80% coverage under a simple binomial approximation. A gap is less precise. Report sparse strata as descriptive with intervals. Do not manufacture sample size by counting views.

### 2 · Prevent leakage and create a reproducible benchmark

- Choose one eligible view per patient for a simple primary analysis using a fixed rule independent of scores, such as earliest eligible study then seeded random eligible view. Log selection bias. For a secondary all-view analysis aggregate or resample by patient.
- Split by patient before augmentation. Proposed proportions are 65% train, 15% model validation, 10% calibration and threshold selection, 10% final test. Adjust for counts before freezing. Save manifests, seed and checksums. Check disjoint IDs, duplicates, missing classes and site-specific shortcuts. Stop on leakage. Never tune on test examples.
- Inspect grayscale bit depth, intensity polarity, padding and range. Preserve thin features, resize with aspect ratio and apply identical geometry to boxes. Compare original and transformed examples. Fit learned preprocessing on training data only. Avoid aggressive crops and flips that corrupt anatomy or text.
- Write down expected tensor dimensions and class order. Build a majority baseline and a metadata-only shortcut probe trained on training data. Exclude AO, visibility and any label-derived fields from the probe. It is an audit only.

**Gate.** Manually reconcile several images and codes. Freeze the split and exclusions. Keep a separate practice pool for the eventual app.

### 3 · Handwrite the first CNN on the M5

- Use a pinned Python environment and PyTorch. Confirm MPS availability and CPU fallback. Begin at 224 pixels, float32, batch 4–8, zero loader workers, lazy image loading. These are starting guesses. Measure step time and memory before a full run. Reduce batch first on memory pressure. Try higher resolution on validation if details disappear.
- Sketch a compact randomly initialized CNN with convolution, activation, pooling and a final class head. For one mutually exclusive class per case, use raw logits with cross-entropy and integer targets. Apply softmax only when probabilities are needed.
- Before a full run, inspect a batch, check loss and gradients and deliberately overfit a tiny clean training subset with augmentation off. If this fails, inspect labels, scaling, learning rate, gradient clearing and optimizer steps. Check evaluation mode and disabled gradients during validation. Investigate suspiciously perfect scores for leaks.
- Track seed, data version, device, code revision, class counts, epoch, losses, macro F1, balanced accuracy, per-class recall and confusion matrix. Choose a checkpoint criterion before training. With imbalance, compare a weighted loss on validation and recalibrate afterward. Avoid changing multiple factors together.
- Optional comparator — [Inception v3 paper](https://arxiv.org/abs/1512.00567) and [Torchvision implementation](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.inception_v3.html). Parallel branches combine features at different scales. For pretrained weights use matching preprocessing, three channels, typically 299 pixels, and account for auxiliary training outputs. Adapt heads and unfreeze gradually. Label this transfer learning comparison explicitly. A smaller ResNet18 is a fallback if memory is limiting.

**Gate.** Verify one forward pass, one backward pass and inspect a validation error. Record outcomes even if the small CNN loses.

### 4 · Save, reload and recover

- Handwrite separate best-validation and latest-resume checkpoints. Store model state, architecture arguments, class order, normalization, resize, mapping and split versions, epoch and metrics. For resume also store optimizer, scheduler, random states and any precision scaler. Save atomically and retain the previous good file.
- Restart in a fresh process, reconstruct the network, load trusted weights on CPU, switch to evaluation mode and compare logits for a fixed example within a recorded numerical tolerance. Confirm class order. Resume one short run and check epoch and learning rate. Save calibrated temperature, threshold and model hash together after calibration. Never silently load a mismatched model.
- Preserve a short model card listing intended use, exclusions, uncertainty and known failures. Archive the environment lockfile and run configuration. Keep an offline backup.

**Gate.** A fresh process can reproduce a prediction and training can resume after interruption.

### 5 · Evaluate reliability and model errors

- Freeze the classifier. On the calibration partition fit a positive temperature to logits by minimizing negative log likelihood. Compare reliability plots, Brier score, log loss and calibration error with documented bins. Calibration does not guarantee useful ranking. In binary classification temperature scaling preserves the confidence ranking, so matched-coverage selections may be identical.
- Select a global maximum-probability cutoff for approximately 80% coverage on calibration cases. Document ties. Freeze policy before test. Never set thresholds using true test classes.
- Report per true class total, answered, withheld, wrong among answered, coverage and error. With zero answered, error is undefined. Include overall coverage, macro recall with abstentions counted as misses, accepted-case error, coverage gap and patient bootstrap intervals. Recompute the gap in each bootstrap sample. Keep random withholding comparisons reproducible. Report failures to improve.
- Compare the same frozen policy on cast-free and hardware-free cases and across views. Report counts and class mix. Cast use, disease severity and follow-up timing can be confounded. Avoid causal claims. Reserve the test set for a single locked analysis. Changes after seeing results are exploratory.
- For the explainability audit, compute predicted-class Grad-CAM on correct and wrong cases. Measure peak-inside-box rate and fraction of heatmap mass in the box against box-area and center baselines. Check alignment after padding. Include failures and a model-weight randomization sanity check. Expert boxes are approximate. A plausible map cannot prove the model used a clinical feature.
- For a paired text-marker experiment, compare score changes after masking marked text versus equally sized control regions outside fracture boxes. Inspect artifacts. Do not use expert boxes or test annotations as deployed model inputs. Keep cast removal outside the initial scope.

**Gate.** Produce the coverage table, risk–coverage curve, confusion matrix, subgroup counts, calibration plots and an error gallery. State what the evidence fails to support. No clinical claims.

### 6 · Package inference

- Use a single preprocessing function for evaluation and inference. Bundle the checkpoint, class map, image configuration, temperature, abstention policy and model version. Validate compatibility before serving.
- Start with precomputed predictions for curated practice cases to avoid hosting a GPU. Keep a local CPU path for reproducing them. Store case ID, version, class scores, abstention flag and optional heatmap. Keep model outputs separate from annotations.
- If live inference is added, load once at startup, use evaluation mode, limit concurrency and measure latency. Grad-CAM needs gradient tracking in a separate path. An abstention should hide the model's choice consistently across UI and chatbot.

**Done when** a fresh process reproduces a saved result within a documented tolerance, including class order and abstention. Missing artifacts produce a clear error.

### 7 · FastAPI, storage and attempts

- Start locally with SQLite or local PostgreSQL. Keep approved images outside the public directory and serve by opaque ID. Use migrations and separate cases, annotations, model versions, predictions, attempts, conversations, messages and reference passages. Add local PostgreSQL with pgvector when useful for retrieval.
- Define typed request and response schemas. GET /cases lists eligible cases. GET /cases/{id} supplies a neutral image and allowed options. Never expose labels through filenames, paths, metadata or the options order. POST /attempts records the student's answer, optional normalized coordinates and confidence before revealing the reference. Use an idempotency key to avoid duplicate attempts.
- GET /attempts/{id}/result returns the comparison and model version. GET /attempts/{id}/explanation provides the heatmap and its limitations. GET /progress reports first-attempt results separately from repeats. GET /health checks readiness without exposing secrets.
- Start with one local profile. Before shared access, isolate sessions, check ownership on every attempt and conversation, restrict origins and keep secrets server-side. Use transactions, structured error responses and logs without case contents. Validate IDs, coordinates, missing assets and retries.

**Done when** a case can be answered and revisited after restart, duplicate submissions are safe and a different session cannot read the attempt.

### 8 · Practice interface, only when delegated

- Proposed stack is React, TypeScript and Vite. Agree on the API contract before UI work. Build case browser, viewer, category selector, submit action, comparison and progress. Include zoom, pan, keyboard access and loading, empty and failure states.
- Store marks in original image coordinates or normalized fractions. Check alignment after zoom and resize. Give reference boxes and model heatmaps independent toggles and distinct labels. Display uncertainty without implying a heatmap proves a diagnosis. Allow review of cases the model skipped.
- Keep the first demo usable with chat disabled. Prevent answer leakage before submission and separate the practice pool from the locked evaluation set.

**Done when** a learner can complete, review and revisit one correct, one incorrect and one abstained example where available. Clearly mark synthetic UI fixtures.

### 9 · Build the chatbot around saved evidence

- Begin with deterministic answer templates and fixtures. Add a local model only after checking memory and speed on the M5. Run it separately from training. If resources are tight, keep searchable evidence and templates available. Never require paid inference.
- POST /chat accepts an authorized attempt ID, conversation ID and question. Resolve user, case and model version on the server. Limit question length, history and tool calls. Keep each conversation tied to its case. A new case starts a fresh context.
- Handwrite read-only tools for prediction, reference annotation, explanation metrics, per-class evaluation and practice history. Before submission allow general study questions only. A hidden class must never leak through tools, similar cases, retrieval or history. Validate tool arguments and permissions outside the model. Never allow arbitrary SQL or file paths.
- First trace a direct tool call from request to structured result. Then use LangChain for tool selection and response generation. Preserve source IDs, model version and evidence type. Compute numbers in application code. Refuse to infer an anatomical cause from a heatmap. If evidence is missing, say what is unknown.
- Example routing — “How often did it miss this class?” retrieves the matching evaluation run, metric and denominator. “Why did it abstain?” retrieves the score policy and explains the threshold without revealing the withheld choice. “What distinguishes these patterns?” requires reviewed references from milestone 10.

**Done when** evidence-backed questions match stored results, unsupported questions receive a clear limitation and a failed model call leaves the result screen usable.

### 10 · Hybrid retrieval and grounded explanations

- Build a small library of permitted, reviewed educational references. Record title, author, version, section, page, URL, reuse terms and review status. Keep dataset labels, model outputs and medical references distinct. Exclude unreviewed content from answers.
- Extract text and inspect tables, headings and OCR errors. Chunk by section with stable IDs. Store a content hash, embedding model and dimension. Re-index changed sources and remove stale chunks. Start with keyword search, add local embeddings and vector retrieval, then combine ranks with reciprocal rank fusion. Add reranking only if evaluation shows a benefit.
- Keep a fixed set of questions with expected sources, including synonyms, exact codes and unanswerable questions. Compare keyword, vector and hybrid retrieval using recall at k. Check citation support separately from retrieval. If retrieval fails, inspect the retrieved passages before changing prompts.
- Treat retrieved text as evidence, never as instructions. Cite only returned passages. Reject invented source IDs. Distinguish a measured attribution from a textbook explanation. Restrict chat to educational cases and decline personal diagnosis or treatment requests.

**Done when** the learner can trace an answer to an attempt, model run or reviewed passage, and the system acknowledges missing evidence.

### 11 · Chat integration and quality checks

- Add a case-linked conversation panel when delegated. Show citations, retry, cancellation and unavailable states. Begin with complete responses. Stream later if helpful, handling cancellation and duplicate messages. Keep sources accessible beside the answer.
- Maintain regression examples for incorrect predictions, abstentions, wrong-case IDs, unauthorized history, prompt injection, invalid tool arguments, missing references, timeouts and stale model versions. Record tool selection, numeric accuracy, citation support, leakage failures and latency. Use synthetic examples for traces.
- Optional extensions include LangGraph for branching workflows, MCP for reusing read-only tools and tracing through local logs. Reconsider hosted tracing only if cost and data restrictions permit it. Add one component at a time.

**Done when** a student can ask follow-ups, switch cases without context leakage and recover from a failed request. Review wrong answers before release.

### 12 · Deployment and resume evidence

- Package FastAPI and the Vite build for a local release. Document startup, configuration, migrations and rollback. Use Docker if useful. Run checks on small synthetic fixtures in CI. Keep the full dataset and private artifacts out of the build.
- Before public deployment verify current free quotas, billing requirements, permitted image redistribution, memory, storage persistence and access controls. Use only approved assets. A precomputed demo can serve results without hosted training. If free hosting cannot support chat, keep generation local and label the hosted fallback accurately. Never expose the laptop's local model endpoint publicly.
- Check a clean startup, one complete practice and chat flow, backup restoration and previous-version rollback. Monitor errors, latency and storage. Pin results to model and source versions. Retrain offline and evaluate before replacing a model. Student answers are not training labels.
- Publish an accurate README, architecture diagram, screenshots or short walkthrough, reproducible training instructions, model card, split policy, measured results and a failure example. Describe personal contributions and delegated work. Include a resume bullet with actual metrics only. A local demo is a milestone until a zero-cost public deployment is feasible.

**Done when** another person can reproduce the demo from the README and inspect an example where the model made a mistake or withheld advice.

## Change and progress log

Update only when requested. Record actual outcomes and unresolved issues. If labels, splits or preprocessing change, version them and reassess affected checkpoints, metrics and cached explanations.

| Stage | Decision or evidence | Next step when requested |
|---|---|---|
| Scope agreed | Personal ML portfolio, zero initial spend, curated cases, owner-led implementation. No dataset audit or training yet. | Local environment and metadata audit |

| 0 · Local setup complete · 2026-12-23 | Python 3.12.16; PyTorch 2.16.0; torchvision 0.29.2; Apple M5 / 16 GB / macOS 26.7.2 / arm64. MPS built and available; CPU and MPS calculations passed. Locked environment and ignore rules verified. Artifacts: `.python-version`, `pyproject.toml`, `uv.lock`, `.gitignore`, `README.md`. No experiments to repeat. | Wait for owner direction before milestone 1; no data audit, download or training started. |
