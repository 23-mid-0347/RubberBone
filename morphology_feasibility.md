# Five-label morphology feasibility

[Plan](plan.md) · [Contract v1](metadata_audit.md#data-contract-v1) · [AO inventory](ao_inventory.md)

**Five-label direction approved.** [Reproduce the working screen](notebooks/01_metadata_audit.ipynb). Keep the independent binary visibility ResNet18. Adapt the full-image ResNet18 to predict five overlapping AO families on primary positive views. Report greenstick as exploratory. Do not use external YOLO for routing, protected practice, calibration or benchmark scores. No models were run.

## Source audit

Reviewed six Python files against GitHub commit [0eb1274](https://github.com/multimodallearning/FractureMorphologyClassification/tree/0eb1274b4302fa6b0b569d8357482dcf8f426064), including both preprocessing files. The [paper, Table 1](https://arxiv.org/pdf/2512.14196) reports macro F1 0.6771 for full images, 0.7630 for reference crops and at best 0.2786 for predicted crops. These results cannot establish performance on our patient split.

- [Dataset](https://github.com/multimodallearning/FractureMorphologyClassification/blob/0eb1274b4302fa6b0b569d8357482dcf8f426064/experiments/datasets.py#L130-L195) reads nonmissing image AO strings directly. No segmentation masks or detector required for this branch. It loads images into memory, repeats grayscale into three channels and applies random transforms even to shared validation/test subsets. Stream images on the 16 GB Mac and augment training only.
- [Training script](https://github.com/multimodallearning/FractureMorphologyClassification/blob/0eb1274b4302fa6b0b569d8357482dcf8f426064/experiments/multilabel_on_full_image.py) uses 384 × 224 height × width, batch 64, 200 epochs maximum and shuffled batches. Despite the paper's ImageNet description, it explicitly passes `pretrained=False`. It splits image indices 80/10/10 and estimates class weights from the entire underlying dataset via `train_dataset.dataset.labels`. Use our shared patient split, training-only weights and normalization, ImageNet head-first strategy and conditional layer4 tuning. This is an adaptation. The published run configuration cannot be inferred with certainty.
- [Model](https://github.com/multimodallearning/FractureMorphologyClassification/blob/0eb1274b4302fa6b0b569d8357482dcf8f426064/experiments/models.py#L148-L225) uses dropout 0.1, five logits, weighted BCEWithLogitsLoss and sigmoid with a 0.5 decision point. Select checkpoints on validation, check thresholds on calibration and report per-label counts, precision, recall and F1 plus macro F1 and routed misses. No positive subtype result means no supported label issued. Keep the visibility result.

## AO mapping and local support

[Source dictionary and normalization](https://github.com/multimodallearning/FractureMorphologyClassification/blob/0eb1274b4302fa6b0b569d8357482dcf8f426064/experiments/utils.py#L10-L97). Each stem below expands to three exact variants by inserting nothing, r or u before the hyphen. All 18 strings contribute in dictionary order. Each numeric cell is views / distinct patients. Memberships overlap.

| Index and paper label | AO stems | Repository rule on all coded views | Exact complete primary positives | Proposed stricter screen |
|---|---|---:|---:|---:|
| 0 Transverse | 22-D/4.1 and 23-M/3.1 | 7,020 / 1,259 | 916 / 457 | 899 / 454 |
| 1 Greenstick | 22-D/2.1 | 312 / 82 | 102 / 51 | 101 / 51 |
| 2 Torus | 23-M/2.1 | 7,383 / 2,341 | 3,359 / 1,783 | 3,318 / 1,773 |
| 3 SalterII | 23-E/2.1 | 1,541 / 274 | 265 / 145 | 263 / 144 |
| 4 Avulsion | 23-E/7 | 3,250 / 594 | 512 / 260 | 501 / 256 |
| Any mapped family | | 13,908 / 3,462 | 4,316 / 2,248 | 4,263 / 2,237 |

Local read-only reconstruction joined dataset.csv and partition_input_v1.csv one-to-one on image stem and patient, matching all 20,327 rows. Parsed the dictionary as data and independently reproduced the string rules without executing external code. These are metadata counts assuming all images available, not counts from training.

1. The repository skips missing AO, splits commas and semicolons, removes spaces and repairs some punctuation and incomplete codes. Of 14,158 coded views, 250 have no mapped family and would receive all zeros. Normalization changes five-label vectors on 21 views from four patients relative to trimmed exact matching. The dictionary excludes 23r-E/2.2, which the broader inventory includes. Never infer normality from missing or unmapped AO.
2. For exact complete support, start with 4,467 v1 primary positive views. Require every trimmed comma/semicolon token to match the dictionary, without guessing corrections. This leaves 4,316 views. No one-box or single-code restriction.
3. For the proposed screen retain projections 1 and 2 (4,283 views), then set aside 20 views whose patient/study/side group has multiple distinct nonblank raw AO strings anywhere in the full CSV. This deliberately conservative sensitivity check may exclude legitimate differences. It leaves 795 multi-family views from 400 patients and 418 patients with multiple families across views. Of 51 greenstick patients, 14 contribute a multi-family greenstick view. A 15% test share gives roughly eight greenstick patients before practice and representative selection.
4. The paper's Transverse group combines distal metaphyseal complete (887 views) and shaft transverse (14), with two views in both. Display the combined definition explicitly. Do not claim every metaphyseal fracture is transverse. Image codes do not establish the visible morphology of each box or side. No independent clinical review.

The proposed screen retains 2,560 v1 A views and includes 106 former unsupported views from 62 patients. Rebuild roles, rejection references, label IDs, one-view scoring, overlap and practice targets before splitting. Never reuse v1 numeric IDs for v2. No revised export yet.

## Detector decision

[YOLO repository](https://github.com/ammarlodhi255/yolov10-fracture-detection) links [Figshare v1](https://doi.org/10.6084/m9.figshare.26343553.v1). [Release metadata](https://api.figshare.com/v2/articles/26343553) lists seven files (e.pt, c.pt and five best.pt entries). Its license fields are null while [DataCite](https://api.datacite.org/dois/10.6084/m9.figshare.26343553.v1) records [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The repository has a root MIT license and [bundled AGPLv3 source](https://github.com/ammarlodhi255/yolov10-fracture-detection/blob/2f6a6af95d77b2e731758f63a872fcdd0080a519/src/LICENSE). Confirm the exact file, attribution and runtime obligations before distribution. No weights fetched, integrity, class order and MPS compatibility untested.

The [split notebook](https://github.com/ammarlodhi255/yolov10-fracture-detection/blob/2f6a6af95d77b2e731758f63a872fcdd0080a519/notebooks/split.ipynb) randomly selects images without patient grouping or a recorded seed. There is no verified patient manifest for these weights. Actual overlap is unknown. Only consider a separate nonbenchmark demonstration after provenance and license review, or train a detector on our split later with explicit authorization. A detector box cannot be linked to any specific full-image prediction. The future tutor must distinguish model outputs from post-submission dataset references and keep case data local.
