"""Call the real compiled models with zero input; this is not an accuracy test."""

import argparse

import numpy as np

from config import MODELS, NATIVE_MODELS, THRESHOLD
from inference import classify, run_inference


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=tuple(NATIVE_MODELS), help="Default: check both models")
    args = parser.parse_args()
    for name in ([args.model] if args.model else NATIVE_MODELS):
        profile = MODELS[name]
        image = np.zeros(profile["shape"], dtype=np.float32)
        result = run_inference(image, profile)
        classify(result["score"], THRESHOLD)  # Reject NaN/Inf/out-of-range scores.
        print(f"PASS: {name}; real C returned score {result['score']:.6f}")
    print("Native calls passed. Accuracy and Raspberry Pi performance require separate checks.")


if __name__ == "__main__":
    main()
