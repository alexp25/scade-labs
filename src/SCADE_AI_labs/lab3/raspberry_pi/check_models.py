"""Real generated C calls on zero tensors; ABI smoke check, not an accuracy test."""

import threading
import math

import numpy as np

from config import MODELS, STACK_MIB
from native_models import infer


def main():
    errors = []

    def work():
        try:
            for name, profile in MODELS.items():
                image = np.zeros((64, 64, profile["channels"]), dtype=np.float32)
                score, elapsed = infer(name, image)
                assert math.isfinite(score) and 0 <= score <= 1, score
                print(f"PASS {name}: score={score:.9g}; C call={elapsed:.3f} s")
        except Exception as error:
            errors.append(error)

    threading.stack_size(STACK_MIB * 1024 * 1024)
    thread = threading.Thread(target=work)
    thread.start()
    thread.join()
    if errors:
        raise errors[0]
    print("Native call checks passed. Accuracy and Pi timing require separate evidence.")


if __name__ == "__main__":
    main()
