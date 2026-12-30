"""Local inference for curated RubberBone v2 wrist PNGs."""

import argparse
from dataclasses import asdict, dataclass
import hashlib
from io import BytesIO
import json
from pathlib import Path

import numpy as np
from PIL import Image
import torch
from torch import nn
from torchvision.models import resnet18


MODEL_HASHES = {
    1: "5192fdd74de5c4fa784d1af6ea40ab2e9f390bda391fd556e625bc7545c614e6",
    2: "95d28b523098617fbc92ebc7911b5882f5d1c1c55502484041487fde260952d5",
}
CALIBRATION_HASH = "1de57cc9ff30c694527a600c9be1e97e10ad08ee3ccf2cd638110aca8253694c"
VIEW_HASH = "3d6eca4d5d9bb67c84c4619fd838e52643f700ab37d258b6dbbeb542b2d6a9df"
LABELS = ("complete_transverse", "greenstick", "torus", "salter_ii", "avulsion")


def verified_bytes(path: Path, expected: str) -> bytes:
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != expected:
        raise ValueError(f"Frozen artifact checksum mismatch for {path.name}")
    return payload


def preprocess_png(payload: bytes) -> np.ndarray:
    """Reproduce the frozen 224-pixel grayscale preprocessing."""
    with Image.open(BytesIO(payload), formats=["PNG"]) as image:
        if image.mode not in {"L", "I;16"}:
            raise ValueError("Expected an 8-bit or 16-bit grayscale PNG")
        scale = 224 / max(image.size)
        width, height = [max(1, round(edge * scale)) for edge in image.size]
        resized = np.asarray(
            image.resize((width, height), Image.Resampling.BILINEAR), dtype=np.float32
        )
    low, high = resized.min(), resized.max()
    if not high > low:
        raise ValueError("Image has no intensity variation after resizing")
    square = np.zeros((224, 224), dtype=np.uint8)
    left, top = (224 - width) // 2, (224 - height) // 2
    square[top:top + height, left:left + width] = np.rint(
        255 * (resized - low) / (high - low)
    )
    return square


@dataclass(frozen=True)
class Prediction:
    visibility: str
    visibility_probability: float
    experimental_morphology: dict[str, float] | None


class InferenceEngine:
    """Load frozen artifacts once and serve single-view predictions."""

    def __init__(self, artifacts: Path, *, device: str = "auto", experimental: bool = False):
        if device == "auto":
            device = "mps" if torch.backends.mps.is_available() else "cpu"
        if device not in {"mps", "cpu"}:
            raise ValueError("Device must be auto, mps or cpu")
        self.device = torch.device(device)
        self.experimental = experimental
        settings = json.loads(
            verified_bytes(artifacts / "m5/frozen_calibration.json", CALIBRATION_HASH)
        )
        if settings["view_hash"] != VIEW_HASH or {
            int(key): value for key, value in settings["models"].items()
        } != MODEL_HASHES:
            raise ValueError("Calibration and benchmark artifacts do not match")
        self.calibration = settings["stages"]
        self.models = {}
        for stage in (1, 2) if experimental else (1,):
            payload = verified_bytes(
                artifacts / f"m3/stage{stage}_best.pt", MODEL_HASHES[stage]
            )
            checkpoint = torch.load(BytesIO(payload), map_location="cpu", weights_only=True)
            labels = ("target",) if stage == 1 else LABELS
            if tuple(checkpoint["labels"]) != labels or checkpoint["benchmark"]["views"] != VIEW_HASH:
                raise ValueError("Checkpoint labels or benchmark do not match")
            model = resnet18(weights=None)
            model.fc = nn.Sequential(nn.Dropout(.1), nn.Linear(512, len(labels)))
            model.load_state_dict(checkpoint["model"], strict=True)
            model = model.eval().to(self.device)
            self.models[stage] = (nn.Sequential(*list(model.children())[:-3]), model)
        self.mean = torch.tensor([.485, .456, .406], device=self.device)[None, :, None, None]
        self.std = torch.tensor([.229, .224, .225], device=self.device)[None, :, None, None]

    @torch.inference_mode()
    def _logits(self, stage: int, tensor: torch.Tensor) -> np.ndarray:
        early, model = self.models[stage]
        features = early(tensor).half().float()
        logits = model.fc(model.avgpool(model.layer4(features)).flatten(1))
        if not torch.isfinite(logits).all():
            raise ValueError("Model returned nonfinite logits")
        return logits[0].cpu().numpy()

    def _probabilities(self, stage: int, tensor: torch.Tensor) -> np.ndarray:
        settings = self.calibration[stage - 1]
        logits = self._logits(stage, tensor)
        scaled = logits * settings["slope"] + np.array(settings["bias"])
        return 1 / (1 + np.exp(-np.clip(scaled, -60, 60)))

    def predict(self, payload: bytes) -> Prediction:
        pixels = preprocess_png(payload)
        image = torch.from_numpy(pixels).to(self.device)[None, None].float() / 255
        tensor = (image - self.mean) / self.std
        probability = float(self._probabilities(1, tensor)[0])
        band = self.calibration[0]["threshold"]
        if probability >= band:
            decision = "visible_fracture"
        elif probability <= 1 - band:
            decision = "no_visible_fracture"
        else:
            decision = "abstain"
        morphology = None
        if self.experimental and decision == "visible_fracture":
            cutoff = self.calibration[1]["threshold"]
            morphology = {
                label: float(score) for label, score in zip(LABELS, self._probabilities(2, tensor))
                if score >= cutoff
            } or None
        return Prediction(decision, probability, morphology)


def main():
    parser = argparse.ArgumentParser(description="Local inference on a curated grayscale wrist PNG")
    parser.add_argument("png", type=Path)
    parser.add_argument("--artifacts", type=Path, default=Path("artifacts"))
    parser.add_argument("--device", choices=("auto", "cpu", "mps"), default="auto")
    parser.add_argument("--experimental-morphology", action="store_true")
    args = parser.parse_args()
    if args.device == "cpu" or (args.device == "auto" and not torch.backends.mps.is_available()):
        torch.set_num_threads(min(torch.get_num_threads(), 4))
    try:
        engine = InferenceEngine(args.artifacts, device=args.device, experimental=args.experimental_morphology)
        result = engine.predict(args.png.read_bytes())
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(2, f"Inference failed: {error}\n")
    print(json.dumps(asdict(result), indent=2))


if __name__ == "__main__":
    main()
