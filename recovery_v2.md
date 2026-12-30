# Milestone 4 · Raw inference and checkpoint recovery

The [executed local notebook](notebooks/04_recovery.ipynb) verifies both trained ResNet18 models using the frozen v2 manifests and the existing project kernel. The prior benchmark and training work was pushed as commit c8eb84c before recovery began.

## Raw inference

Decoded 887 unique validation views directly from the four original ZIPs. Applied the training resize, intensity scaling, centered padding, ImageNet normalization and float16 rounding at the layer3 boundary. Restored each selected checkpoint with strict state loading. Compared raw-image MPS logits with logits computed from the original cached layer3 features using the same downstream layers.

| Model | Validation representatives | Maximum absolute logit difference | Decisions changed at 0.5 |
|---|---:|---:|---:|
| Visibility | 703 | 0 | 0 |
| Morphology | 342 | 0 | 0 across five labels |

## Recovery

Loaded the last layer4 checkpoint at epoch 6 for each model. Reconstructed AdamW parameter groups, restored optimizer state and CPU RNG, and used the saved RNG to choose the first training minibatch of the next epoch. Repeated one isolated CPU optimization step after serializing and reloading a private copy.

| Model | Replay loss | Model and optimizer states after the step |
|---|---:|---|
| Visibility | 0.04964447 | Bitwise equal |
| Morphology | 0.26712689 | Bitwise equal |

All four original checkpoint SHA-256 digests matched before and after. The CPU replay verifies portable recovery for one optimizer step. Exact continuation of the original MPS run, including GPU dropout RNG and early-stopping trajectory, was outside this check. Raw inference covered validation representatives. The optimizer check accessed only training features. Calibration, test and practice stayed sealed. The scratch copies are private under artifacts/m4.
