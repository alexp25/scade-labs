"""Synthetic preprocessing and host protocol checks; no SCADE validation claim."""

from pathlib import Path
import tempfile
from unittest.mock import patch
from ctypes import c_float

import numpy as np
import soundfile as sf

import config
from audio import make_input, make_spectrogram
from reference_supervisor import ReferenceSupervisor
from run import analyse


def main():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "synthetic.wav"
        rate = 4000
        t = np.arange(rate * 3) / rate
        samples = (0.2 * np.sin(2 * np.pi * 100 * t)).astype(np.float32)
        sf.write(path, samples, rate)
        pixels, duration, actual_rate = make_spectrogram(path)
        assert pixels.shape == (400, 600, 3) and pixels.dtype == np.uint8
        assert duration == 3 and actual_rate == rate
        cnn, resnet = make_input(pixels, 1), make_input(pixels, 3)
        assert cnn.shape == (64, 64, 1) and cnn.dtype == np.float32
        assert resnet.shape == (64, 64, 3) and resnet.dtype == np.float32
        assert 0 <= cnn.min() <= cnn.max() <= 1
        np.testing.assert_allclose(resnet, cnn * 255 - [103.939, 116.779, 123.68], atol=1e-5)
        # A constant white image gives a useful independent scaling check.
        white = np.full((400, 600, 3), 255, dtype=np.uint8)
        np.testing.assert_array_equal(make_input(white, 1), np.ones((64, 64, 1), np.float32))
        for scenario, state, error in [("normal", 3, 0), ("murmur", 3, 0),
                                       ("disagree", 4, 0), ("invalid", 5, 3),
                                       ("error", 5, 1), ("timeout", 5, 2)]:
            with patch.object(config, "THRESHOLD", 0.5):
                output = analyse(ReferenceSupervisor(), path, scenario,
                                 0.6 if scenario == "timeout" else 10)
            assert output["state_code"] == state and output["error_code"] == error
        class ObservedSupervisor(ReferenceSupervisor):
            def __init__(self):
                super().__init__()
                self.thresholds = []

            def tick(self, inputs):
                self.thresholds.append(inputs["threshold"])
                return super().tick(inputs)

        for threshold, scenario, expected_class in [(0.875, "murmur", 0),
                                                     (0.125, "normal", 1),
                                                     (0.625, "boundary", 1),
                                                     (0.3, "boundary", 1)]:
            observed = ObservedSupervisor()
            with patch.object(config, "THRESHOLD", threshold):
                output = analyse(observed, path, scenario, 10)
            assert output["result_valid"] and output["class_id"] == expected_class
            assert observed.thresholds and set(observed.thresholds) == {c_float(threshold).value}
        for invalid in (float("nan"), float("inf"), -0.01, 1.01):
            with patch.object(config, "THRESHOLD", invalid):
                try:
                    config.configured_threshold()
                except ValueError:
                    pass
                else:
                    raise AssertionError("Invalid configured threshold accepted")
        # A real file failure must propagate through the process protocol.
        missing = analyse(ReferenceSupervisor(), path.with_name("missing.wav"), None, 30)
        assert missing["state_code"] == 5 and missing["error_code"] == 1
        print("PASS: synthetic WAV/tensors, process outcomes and configured threshold propagation/hold")
        print("This script does not execute or validate the graphical SCADE supervisor.")


if __name__ == "__main__":
    main()
