"""Lab 3 settings. All runtime outputs stay inside this laboratory."""

from pathlib import Path
import ctypes
import math
import sys

BASE_DIR = Path(__file__).resolve().parent
LAB_DIR = BASE_DIR.parent
REPO_DIR = LAB_DIR.parents[2]
RECORDING_PATH = BASE_DIR / "recordings" / "recording.wav"
TICK_SECONDS = 0.1
TIMEOUT_SECONDS = 60.0  # Request deadline, including worker startup/imports.
THRESHOLD = 0.5  # Editable shared decision threshold; passed into SCADE, not hardcoded there.
STACK_MIB = 64
LIB_SUFFIX = ".dylib" if sys.platform == "darwin" else ".so"
MODEL_PROJECTS = REPO_DIR / "docs/SCADE_AI_labs/ScadeOne_NN-importer_v0.3-beta"

# The original generated artifacts, not the Lab 2 Raspberry Pi application.
MODELS = {
    "cnn_70_10_20_KT_7_convs": {
        "job": "codegen_bf31e6e", "channels": 1,
        "output": "keras_tensor_104",
    },
    "resnet50_murmur_detection": {
        "job": "codegen_e314c32", "channels": 3,
        "output": "keras_tensor_46",
    },
}
SUPERVISOR_PROJECT = LAB_DIR / "scade" / "AISupervisor"
SUPERVISOR_JOB = "codegen_supervisor"  # Replace with the actual job directory.
SUPERVISOR_EXPORT = LAB_DIR / "scade" / "supervisor_wrapper"
SUPERVISOR_MODULE = "supervisor_wrapper"
SUPERVISOR_CLASS = "supervisor_Supervision"

# Public model interface. No generated internal enum values are used here.
INPUT_DEFAULTS = {
    "request": False, "reset": False, "acknowledge": False,
    "pair_ready": False, "worker_error": False, "timed_out": False,
    "cnn_score": 0.0, "resnet_score": 0.0,
    "threshold": THRESHOLD,
}
OUTPUT_FIELDS = (
    "state_code", "start_analysis", "busy", "result_valid",
    "class_id", "disagreement", "error_code",
)
STATE_NAMES = {0: "IDLE", 1: "STARTING", 2: "WAITING", 3: "ACCEPTED",
               4: "DISAGREEMENT", 5: "ERROR"}
ERROR_NAMES = {0: "NONE", 1: "WORKER_FAILURE", 2: "TIMEOUT", 3: "INVALID_SCORE_OR_THRESHOLD"}


def configured_threshold():
    """Validate the configuration and snapshot the same float32 value SCADE receives."""
    value = float(THRESHOLD)
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("THRESHOLD must be finite and in [0, 1].")
    return ctypes.c_float(value).value
