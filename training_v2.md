# ResNet18 training · frozen v2

[Executed notebook](notebooks/03_resnet18.ipynb) · [Approved patient benchmark](benchmark_v2.md)

**Validation only.** Model selection used the same validation representatives reported here. Keep the test, practice and calibration partitions sealed. No performance estimate for the complete routed application yet.

| Model | Training views | Validation patients | Always-positive F1 | Best head | Best layer4 | Selected epoch within layer4 |
|---|---:|---:|---:|---:|---:|---:|
| Visibility | 6,155 | 703 | .620 | .670 | .789 | 5 |
| Morphology (macro) | 2,531 | 342 | .301 | .355 | .418 | 4 |

| Validation output | Reference positive | Predicted positive | True positive | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Visibility |316|300|243|.810|.769|.789|
| Complete / transverse |55|90|33|.367|.600|.455|
| Greenstick |6|7|1|.143|.167|.154|
| Torus |274|240|216|.900|.788|.840|
| Salter II |20|98|14|.143|.700|.237|
| Avulsion |37|102|28|.275|.757|.403|

Stage 1 specificity .853, 330 true negatives, 57 false positives, 73 misses. Stage 2 uses direct supported representatives. The labels overlap. Always predicting torus alone gives torus F1 .890, above this model's .840, but macro F1 only .178. A fixed sigmoid cutoff of .5 is an uncalibrated diagnostic for training. Greenstick has six positives. Salter II yields 84 false positives. Keep these outputs experimental. No clinical use.

## Run record

- Apple MPS, Python 3.12.16, torch 2.16.0, torchvision 0.29.2. [ImageNet weights](https://download.pytorch.org/models/resnet18-f37072fd.pth), SHA-256 f37072fd47e89c5e827621c5baffa7500819f7896bbacec160b1a16c560e07ec. Frozen manifests validated at startup. Private artifacts under `artifacts/m3/`. No new packages.
- Filter by primary training or validation representative membership before decoding. Read 7,042 distinct PNGs from four ZIPs. Bilinear resize longest edge to 224, per-view min-max scaling to uint8, black centered padding, replicate grayscale through ImageNet normalization. No augmentation, cropping or box inputs. Cache identical frozen layer3 activations in float16 and pooled features in float32. Computation in float32. No box transforms needed. Stage 2 output order follows the table.
- Seeds 2027 and 2028. Training positives 2,650 and [530,60,1979,169,295]. Per-output negative/positive loss weights from training only. Disposable 12-view probes reduced loss .858 to .019 and .918 to .001. AdamW, decay .001, gradient norm limit 5 with nonfinite checks. Dropout .1. Head on CPU at .002, batch 64. Stop after four epochs without strict improvement or 15 epochs. Both ran 10. If any validation label F1 below .90, restore best head and try six epochs on MPS, batch 32, head .0005 and layer4 .00005, fixed BN statistics. These were engineering choices for a bounded first run. No guarantee of bitwise MPS repeatability.
- Overfitting evident. Stage 1 fine-tuning loss fell from .228 to .151 between epochs 5 and 6 while validation loss rose .581 to .784. Stage 2 validation loss rose from .819 at epoch 4 to 1.003 at 6. Keep earlier selected states. Do not tune on locked test.
- Notebook sections 1–3 prepare features, 4–6 train, 7 reloads on CPU and graphs. Run in separate kernel sessions using the private feature cache. To inspect graphs without retraining run 1, 4 and 7 with original cache available. Full reruns overwrite run artifacts. Preserve them first. CSV histories and metrics, learning.png and validation.png are local. Best checkpoints include full model states, labels and manifest hashes. Last checkpoints include optimizer and RNG states. Exact recovery and full raw-input parity are separate Milestone 4 checks.

## Verification

Fresh kernel CPU reload from cached layer3 features reproduced per-label F1 within 0.000001. Frozen parameters and running statistics matched a newly initialized ImageNet backbone. The initial check used the raw weight dictionary, which omits batch counters. Comparing with torchvision's initialized state resolved that check without retraining. Both graphs are embedded. All seven code cells executed and notebook schema validated.

| Private checkpoint | SHA-256 |
|---|---|
| stage1_best.pt | 5192fdd74de5c4fa784d1af6ea40ab2e9f390bda391fd556e625bc7545c614e6 |
| stage1_last.pt | 4f521b89a41ae47ecbf7d1c02ec3d7c13a045a2edde9a310300c8f67c9a9441e |
| stage2_best.pt | 95d28b523098617fbc92ebc7911b5882f5d1c1c55502484041487fde260952d5 |
| stage2_last.pt | 314789a460dc2e1644d47364b87d2bfe3dd8470bb7ba580536e588303ab54067 |
