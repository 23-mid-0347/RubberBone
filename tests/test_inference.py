import hashlib
from io import BytesIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

import numpy as np
from PIL import Image
import torch

from rubberbone.inference import InferenceEngine, Prediction, preprocess_png, verified_bytes


def png(array):
    stream = BytesIO()
    Image.fromarray(array).save(stream, format="PNG")
    return stream.getvalue()


class InferenceTests(unittest.TestCase):
    def test_portrait_and_landscape_padding(self):
        portrait = np.arange(8 * 4, dtype=np.uint16).reshape(8, 4)
        for array in (portrait, portrait.T):
            output = preprocess_png(png(array))
            self.assertEqual(output.shape, (224, 224))
            self.assertEqual(output.dtype, np.uint8)
            self.assertEqual(output.max(), 255)
            border = output[:, :56] if array.shape == (8, 4) else output[:56, :]
            self.assertFalse(border.any())

    def test_invalid_inputs(self):
        for payload in (
            b"invalid PNG",
            png(np.zeros((8, 8), dtype=np.uint16)),
            png(np.zeros((8, 8, 3), dtype=np.uint8)),
        ):
            with self.subTest(length=len(payload)), self.assertRaises((OSError, ValueError)):
                preprocess_png(payload)

    def test_checksum_rejects_changed_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "model.pt"
            path.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                verified_bytes(path, hashlib.sha256(b"expected").hexdigest())

    def test_morphology_gates_and_withholding(self):
        torch.set_num_threads(1)
        engine = InferenceEngine.__new__(InferenceEngine)
        engine.device = torch.device("cpu")
        engine.mean = torch.zeros((1, 3, 1, 1))
        engine.std = torch.ones((1, 3, 1, 1))
        engine.calibration = [{"threshold": .65}, {"threshold": .17}]
        image = png(np.arange(16, dtype=np.uint8).reshape(4, 4))
        for experimental, probability, decision in [
            (False, .9, "visible_fracture"),
            (True, .5, "abstain"),
            (True, .1, "no_visible_fracture"),
        ]:
            engine.experimental = experimental
            engine._probabilities = Mock(return_value=[probability])
            self.assertEqual(engine.predict(image), Prediction(decision, probability, None))
            self.assertEqual(engine._probabilities.call_count, 1)
        engine.experimental = True
        engine._probabilities = Mock(side_effect=[[.9], [.1] * 5])
        self.assertEqual(engine.predict(image), Prediction("visible_fracture", .9, None))
        self.assertEqual(engine._probabilities.call_count, 2)


if __name__ == "__main__":
    unittest.main()
