"""Small handwritten ctypes wrapper around the two existing stateless C roots."""

import ctypes
import threading
from time import perf_counter

from config import BASE_DIR, LIB_SUFFIX, MODELS, STACK_MIB


def infer(name, image):
    import numpy as np

    channels = MODELS[name]["channels"]
    if image.shape != (64, 64, channels):
        raise ValueError(f"Wrong input shape for {name}: {image.shape}")
    tensor_type = ctypes.c_float * channels * 64 * 64
    output_type = ctypes.c_float * 1
    library = ctypes.CDLL(str(BASE_DIR / "generated" / name / ("libmodel" + LIB_SUFFIX)))
    function = getattr(library, f"{name}_{name}")
    function.argtypes = [ctypes.POINTER(tensor_type), ctypes.POINTER(output_type)]
    function.restype = None  # The generated headers declare void.
    tensor = tensor_type.from_buffer_copy(np.ascontiguousarray(image, dtype=np.float32))
    output = output_type()
    started = perf_counter()
    function(ctypes.byref(tensor), ctypes.byref(output))
    return float(output[0]), perf_counter() - started


def analyse_pair(path):
    """One plot, two tensor formats and two sequential C calls on a large stack."""
    from audio import make_input, make_spectrogram

    pixels, duration, rate = make_spectrogram(path)
    result = {"duration": duration, "sample_rate": rate, "scores": [], "c_seconds": []}
    errors = []

    def work():
        try:
            for name, profile in MODELS.items():
                image = make_input(pixels, profile["channels"])
                score, elapsed = infer(name, image)
                result["scores"].append(score)  # SCADE checks score validity.
                result["c_seconds"].append(elapsed)
                del image
        except Exception as error:
            errors.append(error)

    old_stack = threading.stack_size()
    try:
        threading.stack_size(STACK_MIB * 1024 * 1024)
        thread = threading.Thread(target=work)
        thread.start()
    finally:
        threading.stack_size(old_stack)
    thread.join()
    if errors:
        raise errors[0]
    return result
