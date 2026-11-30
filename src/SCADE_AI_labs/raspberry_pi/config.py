"""Edit this file to choose the recording and generated Lab 2 model."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RECORDING_PATH = Path("/home/student/GitHub Projects/scade-labs/src/SCADE_AI_labs/raspberry_pi/recordings/29045_AV_murmur.wav")
MODEL_NAME = "resnet50_murmur_detection"
THRESHOLD = 0.5  # Score >= threshold means Murmur (1); otherwise Normal (0).
TIME_LIMIT_SECONDS = 60.0

# Notebook model names; the renamed Scade One CNN is also registered below.
# No .keras file is loaded on the Pi. Only NATIVE_MODELS can currently be built.
MODEL_NAMES = (
    "70_10_20_cnn_2_blocks",
    "70_10_20_cnn_3_blocks",
    "70_10_20_cnn_4_blocks",
    "85_5_10_cnn_2_blocks",
    "85_5_10_cnn_3_blocks",
    "85_5_10_cnn_4_blocks",
    "90_5_5_cnn_2_blocks",
    "90_5_5_cnn_3_blocks",
    "90_5_5_cnn_4_blocks",
    "70_10_20_KT_cnn_5_convs",
    "70_10_20_KT_cnn_6_convs",
    "70_10_20_KT_cnn_7_convs",
    "resnet50_murmur_detection",
    "resnet50_murmur_detection_copy",
    "resnet50_murmur_detection_copy_pruned",
    "resnet50_murmur_detection_copy_int8",
)

MODELS = {}
for name in MODEL_NAMES:
    is_resnet = name.startswith("resnet50_")
    MODELS[name] = {
        "shape": (64, 64, 3 if is_resnet else 1),  # height, width, channels
        "preprocessing": "resnet" if is_resnet else "grayscale",
        "wrapper_dir": BASE_DIR / "generated" / name,
        "wrapper_module": "model_wrapper",  # module filename without .py
        "operator_class": "ROOT_OPERATOR",  # replace using the generated proxy
        "input_field": "INPUT_FIELD",       # model.inputs.<name>
        "output_field": "OUTPUT_FIELD",     # model.outputs.<name>
        "output_index": 0,  # use None if the wrapper returns a scalar
        "stack_mb": 64,  # native CNN stack; tune after inspecting generated C
    }

# These two models now have complete generated C jobs in the repository.
NATIVE_MODELS = {
    "cnn_70_10_20_KT_7_convs": {
        "job": "codegen_bf31e6e",
        "output_field": "keras_tensor_104",
    },
    "resnet50_murmur_detection": {
        "job": "codegen_e314c32",
        "output_field": "keras_tensor_46",
    },
}

# The CNN was renamed for Scade One; keep the earlier notebook name as an alias.
MODELS["cnn_70_10_20_KT_7_convs"] = dict(MODELS["70_10_20_KT_cnn_7_convs"])
for name, native in NATIVE_MODELS.items():
    MODELS[name].update({
        "wrapper_dir": BASE_DIR / "generated" / name,
        "wrapper_module": f"Wrappper_{name}",
        "operator_class": f"{name}_{name}",
        "input_field": "input_layer",
        "output_field": native["output_field"],
    })
MODELS["70_10_20_KT_cnn_7_convs"] = MODELS["cnn_70_10_20_KT_7_convs"]
