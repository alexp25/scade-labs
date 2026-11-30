# Heart-sound classification on Raspberry Pi

The steps below run on a **Raspberry Pi 3 Model B with 1 GB RAM and 64-bit
Raspberry Pi OS**, after the sources and C code-generation jobs have been
added, committed, and pushed to the repository from the Mac.

The pipeline loads a WAV from the SD card, filters it, generates its
spectrogram with librosa, prepares the image, and runs the C model through
the Python wrapper. The result is **Normal (0)** or **Murmur (1)**.
SCADE One, TensorFlow, Keras, and the `.keras` files are not required on the Pi.

## 1. Check the system architecture

```sh
uname -m
getconf LONG_BIT
```

The expected results are `aarch64` and `64`. Compilation runs directly on
the Pi so that the resulting library matches its system.

## 2. Install the compiler and Python libraries

```sh
sudo apt update
sudo apt install --no-install-recommends \
  git build-essential file time python3-venv python3-pip libsndfile1 \
  python3-numpy python3-scipy python3-matplotlib
```

Distribution packages provide the main scientific libraries without
compiling them on the Pi. Librosa is installed into the virtual environment
in step 3. Do not assume an apt package named `python3-librosa` is available:
it is absent from the Debian Bookworm/Trixie package suites listed in the
[Debian package search](https://packages.debian.org/search?keywords=python3-librosa).
Librosa uses soundfile/Numba dependencies; the application itself loads
recordings through `librosa.load(path, sr=None)`.

## 3. Clone the repository and create the Python environment

```sh
cd ~
git clone https://github.com/alexp25/scade-labs.git
cd ~/scade-labs/src/SCADE_AI_labs/raspberry_pi
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install --only-binary=:all: "librosa>=0.10"
. .venv/bin/activate
python3 -c "import numpy, scipy, matplotlib, librosa; print('Imports OK')"
```

If the repository is already cloned, replace the clone command with
`git -C ~/scade-labs pull --ff-only`.

`--system-site-packages` allows the environment to reuse packages installed
through apt. The explicit `.venv/bin/python -m pip` commands install into
the project environment, even if it has not been activated yet. Librosa's
[installation documentation](https://librosa.org/doc/latest/install.html)
describes installation through PyPI.

`--only-binary=:all:` requests prebuilt wheels for packages that need
installing, avoiding compilation of dependencies such as llvmlite on the
1 GB Pi. If pip reports that no matching distribution exists, record the
package name, Python version, and OS architecture rather than immediately
attempting a source build. Compatibility depends on the available wheels
for the device's Python/OS combination.

For a separate environment without system packages, create a regular venv
and run its Python with `-m pip install --only-binary=:all: -r requirements.txt`.
The installation commands have not been executed on a Raspberry Pi as
part of local validation.

### If dependency installation fails

- `Unable to locate package python3-librosa`: use the corrected apt command
  in step 2 and install librosa through the venv in step 3.
- `externally managed environment`: pip is targeting the OS-managed
  interpreter. Use `.venv/bin/python -m pip ...`; do not use `sudo pip` or
  bypass the protection with `--break-system-packages`. This follows the
  [externally managed environments specification](https://packaging.python.org/en/latest/specifications/externally-managed-environments/).

For an existing clone/environment, rerun the venv creation and explicit
venv pip commands above without deleting the environment. To check which
interpreter is being used:

```sh
.venv/bin/python -c "import sys; print(sys.executable); print('Inside venv:', sys.prefix != sys.base_prefix)"
.venv/bin/python -c "import librosa; print('librosa:', librosa.__version__)"
```

`Inside venv` should be `True`. If installation still fails, collect the
full pip error and these diagnostics:

```sh
cat /etc/os-release
python3 --version
uname -m
.venv/bin/python -m pip --version
```

## 4. Check and compile both models

From the `raspberry_pi` directory, with the virtual environment active:

```sh
python3 build_models.py --check
python3 build_models.py
```

The first command checks the required files without writing any output.
The second compiles both models sequentially and automatically prepares
copies of the Python proxies. No manual changes to the wrappers or their
fields are needed.

| Available model | C job | Input tensor | Output |
| --- | --- | --- | --- |
| `cnn_70_10_20_KT_7_convs` | `codegen_bf31e6e` | 64×64×1 float32 | `keras_tensor_104` |
| `resnet50_murmur_detection` | `codegen_e314c32` | 64×64×3 float32 | `keras_tensor_46` |

To compile a single model:

```sh
python3 build_models.py --model cnn_70_10_20_KT_7_convs
python3 build_models.py --model resnet50_murmur_detection
```

The script locates the repository relative to its own location. It uses:

- all sources from `<project>/jobs/<job>/out/code/`;
- `<project>/resources/constants.c`, containing the weights/constants;
- `<project>/keras_lib/resources/math_imported.c`;
- the generated headers and `swan_config.h` from the original wrapper.

The projects are under
`docs/SCADE_AI_labs/ScadeOne_NN-importer_v0.3-beta/`. The original wrappers
are under `src/SCADE_AI_labs/lab2/Code gen <model>/Wrappper_<model>/`.
The check includes the `swan_cg_files.txt` manifest; if a file is missing,
the script reports its path. In that case, check that the job files were
also committed and pushed to GitHub, then update the copy on the Pi.

On Linux, the compiler receives `-std=c99 -O2 -fPIC -shared -Wl,-z,defs`,
the two header directories, and `-lm`. `-ffast-math` is not enabled.
The sources are compiled sequentially; the script does not launch
parallel compilation jobs.

The two `Wrappper_*.c` files contain auxiliary allocation functions with
Windows-specific syntax. The proxies for these two stateless models call
the models' C functions directly; those auxiliary functions are not needed
in the Linux library and are excluded from compilation. The original C,
Python, DLL, and Ansys header files remain unchanged.

The outputs have the following structure:

```text
generated/
  cnn_70_10_20_KT_7_convs/
    libWrappper_cnn_70_10_20_KT_7_convs.so
    Wrappper_cnn_70_10_20_KT_7_convs.py
  resnet50_murmur_detection/
    libWrappper_resnet50_murmur_detection.so
    Wrappper_resnet50_murmur_detection.py
```

The proxy copies use the new library instead of the Windows DLL and set
`restype = None`, matching the C functions declared as `void`. The
input/output interfaces, `reset()`, and `cycle()` are preserved. These
outputs are ignored locally through `.gitignore` and rebuilt on each device.

Check the library format:

```sh
find generated -name '*.so' -exec file {} \;
```

Two **ELF, 64-bit, ARM aarch64** libraries should be reported. A macOS
library or Windows DLL cannot run on the Pi. The script also supports
local compilation on macOS for verification, producing `.dylib` files;
run the script again on the Pi to produce `.so` files.

## 5. Check the pipeline and calls to the real C code

```sh
python3 check_pipeline.py
python3 check_native.py
```

`check_pipeline.py` uses synthetic audio and a stub proxy to check
preprocessing, tensor transfer, threshold handling, and reporting.

`check_native.py` loads the **real C libraries**, transfers one float32
image filled with zeros to each model, and calls each model through its
wrapper in a thread with a configured stack. It checks that the score is
finite and in [0, 1]. A `PASS` result confirms that the call works; it does
not measure classification accuracy or performance on a real recording.

You can check a single model:

```sh
python3 check_native.py --model resnet50_murmur_detection
```

## 6. Copy the WAV and select the model

```sh
mkdir -p ~/heart_sounds
nano config.py
```

Copy the recording to `~/heart_sounds/recording.wav`, then set the correct
absolute path for your user and the desired model in `config.py`:

```python
RECORDING_PATH = Path("/home/pi/heart_sounds/recording.wav")
MODEL_NAME = "resnet50_murmur_detection"
THRESHOLD = 0.5
```

Replace `/home/pi` if your user has a different name. For the CNN:

```python
MODEL_NAME = "cnn_70_10_20_KT_7_convs"
```

Both model configurations are already populated. The older name
`70_10_20_KT_cnn_7_convs` is retained as an alias for the CNN. The other
profiles in `MODELS` require their own C sources and proxy configuration;
the current script only compiles the two models in the table.

The entire recording is loaded at its original sample rate as float32 mono.
The 600 Hz filter requires a sample rate **greater than 1200 Hz**.
No segmentation, truncation, or resampling is applied.

## 7. Run classification and measure time and memory

```sh
python3 run.py
/usr/bin/time -v python3 run.py
```

The report includes the Normal (0)/Murmur (1) class, score, model, recording
duration, stage timings, and peak process memory.

The internal timer starts before library imports and includes WAV loading,
filtering, STFT/plotting, resizing/normalization, native library loading,
reset, thread setup, input copying, and inference. It stops after the class
has been determined, before reporting and process shutdown. The 60-second
target is reported, not enforced by interrupting execution.

To assess the duration of the **entire process**, read these fields in the
`/usr/bin/time -v` report:

- `Elapsed (wall clock) time`: must be at most 60 seconds;
- `Maximum resident set size`: peak resident memory, in KiB on Linux.

The first run may include Matplotlib font caches or librosa/Numba
initialization. Keep that result and repeat the runs in fresh processes
for both models. Compilation in step 4 is a separate preparation step and
is not part of the time taken to classify a WAV.

After a restart, reactivate the environment with:

```sh
cd ~/scade-labs/src/SCADE_AI_labs/raspberry_pi
. .venv/bin/activate
/usr/bin/time -v python3 run.py
```

## Preprocessing and validation limits

The code follows Lab 1: `librosa.load(..., sr=None)`, the
`butter_low_pass` helper using `butter`/`lfilter` (order 11, 600 Hz),
`librosa.stft` (FFT/window 8192, hop 512),
`librosa.amplitude_to_db(..., ref=np.max)`, and `librosa.display.specshow`.
The plot preserves the axes, title, colorbar, and 0–1000 Hz range.
Its size is 6×4 inches at 100 dpi, correcting the invalid
`figsize=(600, 400, "px")` expression in the notebook. The image stays in memory.

As in Lab 2, the CNN receives grayscale/255; ResNet receives grayscale
replicated across three channels, at the 0–255 scale, with BGR means
subtracted. The NumPy conversion/resize implementation avoids importing
TensorFlow and has been compared with the notebook's preprocessing.
A score >= 0.5 produces Murmur (1) at the default threshold.

The direct-coefficient filter inherits the notebook's possible numerical
instability at high sample rates. The WAV, complex STFT, dB matrix, and plot
mesh occupy memory proportional to the recording duration and sample rate.
The native thread stack is configurable through `stack_mb` (initially
64 MiB). There is no memory/time guarantee for arbitrarily large recordings.

Compilation and basic C calls have been verified locally on macOS ARM64.
Pi installation, the Linux ARM64 build, Pi memory usage, accuracy on real
data, and the 60-second target still need to be verified on the device.
SCADE One regeneration is not required for the steps above.
