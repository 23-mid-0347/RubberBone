# Milestone 5 · Calibration and locked test

[Executed notebook](notebooks/05_reliability.ipynb) · [Frozen patient benchmark](benchmark_v2.md) · [Training results](training_v2.md)

Milestone 4 was pushed as d3f086a before this run. Both selected checkpoints and the frozen view manifest were hash-verified. Local Jupyter used MPS and the verified raw preprocessing path. One fixed image per patient per task. Patients can appear in multiple task cohorts, so cohort counts must not be pooled as independent people. No practice images decoded. No training updates or threshold changes after test.

## Calibration protocol

Fit affine sigmoid calibration on 467 primary visibility and 218 supported morphology representatives. Used positive shared slope per model and an intercept per output with quadratic penalty .002 on log slope and mean squared intercept. Fit on CPU with LBFGS. Stage 1 chose a symmetric confidence band targeting at least 80% calibration coverage. Stage 2 chose a shared cutoff on the .05–.80 grid for direct calibration macro F1, preferring the higher cutoff on ties. This objective does not impose a precision or abstention minimum.

Freeze preceded test decoding in a separate kernel execution. Stage 1 routes at .642853 and issues negative at .357147 or below. Stage 2 emits each label with probability at least .17 and abstains when no label meets the cutoff. Full coefficients are in notebook section 2 and private read-only artifacts/m5/frozen_calibration.json. SHA-256 1de57cc9ff30c694527a600c9be1e97e10ad08ee3ccf2cd638110aca8253694c.

## Locked test results

| Task | Representatives | Raw Brier | Calibrated Brier | Raw log loss | Calibrated log loss |
|---|---:|---:|---:|---:|---:|
| Primary visibility |701|.1354|.1312|.4720|.4165|
| Secondary visibility |301|.2491|.2231|1.0114|.6817|
| Direct morphology |337|.1586|.0887|.4828|.2969|

Brier and log loss average over labels for morphology. The pooled reliability graph can hide rare-label failures.

- Primary visibility answered 562/701 (80.2%, 95% Wilson interval 77.1–83.0%) and made 75/562 answered errors (13.3%, 10.8–16.4%). Of 316 positives, 187 routed, 60 received a negative and 69 were withheld. Of 385 negatives, 15 routed and received a morphology label.
- Secondary visibility answered 248/301 (82.4%) and made 71/248 answered errors (28.6%, 23.4–34.5%). Of 286 positives, 171 routed, 68 received a negative and 47 were withheld. Only 15 negative representatives, three falsely routed.
- Direct morphology issued on 337/337. Routed morphology issued on 197/337 (58.5%, 53.1–63.6%). Upstream negative and abstention account for the other 58 and 82 cases. Stage 2 never withheld on supported cases that reached it.
- Exact label-set errors were 199/337 (59.1%) direct and 132/197 (67.0%, 60.2–73.2%) routed. At least one extra label absent from the reference was issued in 190/337 direct and 126/197 routed cases. This is what the notebook table calls “unsupported label among answered.”
- On five exploratory other-reference patients, Stage 2 issued 5/5 directly. One routed and received a label. Routed issuance 1/5 has a 95% interval of 3.6–62.4%. This cohort cannot establish reliable rejection.

| Morphology decision | Macro F1 | Patient bootstrap 95% interval |
|---|---:|---:|
| Raw .5 |.460|.373–.527|
| Calibrated .5 |.286|.236–.337|
| Calibrated .17 direct |.491|.412–.556|
| Calibrated .17 routed |.465|.375–.533|

Bootstrap uses 2,000 seeded patient resamples, preserving joint label vectors. Rare outcomes and the exploratory cohort give wide uncertainty. The lower direct threshold recovered macro F1 at the cost of issuing torus on 336/337, including 73 false positives. Greenstick recall was 4/8 with a 21.5–78.5% interval. Salter II recall was 7/17 direct and 5/17 routed. These findings support holding back learner-facing morphology predictions under this operating policy. Keep dataset references distinct from model outputs.

## Saved evidence

Notebook sections 3–4 contain intervals, coverage, upstream misses, label precision/recall and the two graphs. Aggregate CSVs and PNGs remain local under artifacts/m5. This evaluation compares primary and secondary cohorts plus individual morphology families. It does not estimate finer demographic subgroups or all-view performance. Exact-set comparisons use dataset reference labels.
