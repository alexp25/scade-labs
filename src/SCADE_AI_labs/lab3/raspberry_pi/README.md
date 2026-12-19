# Lab 3 Raspberry Pi application

Use a Raspberry Pi 3 Model B with 1 GB RAM and 64-bit Raspberry Pi OS.
The existing Lab 2 Pi application is not a dependency. Build the graphical
supervisor using the Word handout and `../scade/README.md` first.

From this directory, prepare a separate environment (or activate your
already working scientific environment):

```sh
sudo apt update
sudo apt install --no-install-recommends build-essential file time python3-venv python3-pip libsndfile1 python3-numpy python3-scipy python3-matplotlib
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install --only-binary=:all: "librosa>=0.10"
. .venv/bin/activate
uname -m
getconf LONG_BIT
```

Expect `aarch64` and `64`. These setup commands need target verification.
Use the explicit venv interpreter for pip; do not install into OS Python.
TensorFlow, Keras and PyScadeOne are not needed on the Pi.

Set `THRESHOLD` in `config.py` to the shared threshold selected using
validation data. Its initial value is 0.5; it is not hardcoded in SCADE.
The connection is `config.THRESHOLD` → `supervisor.threshold` →
`compare_models.threshold`, with both SCADE inputs typed float32.
`run.py` snapshots a finite value in [0, 1] for each request, converts it to
float32, supplies it on every cycle and holds it through acknowledgment.
Restart the application after editing the configuration. The model also
checks threshold range; a ready pair with invalid scores or threshold
produces error code 3 (`INVALID_SCORE_OR_THRESHOLD`).

After adding the supervisor's ninth input `threshold`, regenerate the
supervisor C and Python wrapper and rebuild its library. The two neural
network exports and preprocessing are unchanged.

After transferring your supervisor export and setting `SUPERVISOR_JOB`:

```sh
python3 build_native.py --target models --check
python3 build_native.py --target models
python3 check_models.py
python3 check_supervisor.py --reference
python3 check_pipeline.py
python3 build_native.py --target supervisor --check
python3 build_native.py --target supervisor
python3 check_supervisor.py
python3 run.py --once --scenario normal
python3 run.py --once --scenario disagree
python3 run.py --once --scenario invalid
python3 run.py --once --scenario error
python3 run.py --once --scenario timeout --timeout 2
python3 run.py --wav /absolute/path/to/recording.wav
```

`--reference` checks only an executable Python specification. The default
supervisor check and **all** `run.py` invocations require the native SCADE
supervisor; missing exports cause an error. `--scenario` injects scores or
worker events, while the actual SCADE supervisor makes every decision.
The fixed-score scenario expectations in the handout assume an explicit
threshold of 0.5. Changing `THRESHOLD` can change their outcomes. `boundary`
injects the request's threshold into both scores and should accept Murmur
for any valid threshold. The printed report and trace CSV include threshold.
`check_pipeline.py` checks synthetic preprocessing and host process behavior
using the explicitly selected Python specification, not SCADE C.

Press Enter to request analysis, `r` to reset while idle, or `q` to exit.
The console accepts its next command only after a request has completed.
There is one outstanding request; both native models execute sequentially
inside one spawned worker process. Parent code cycles the supervisor every
approximately 100 ms. A monotonic deadline includes process startup,
scientific imports, preprocessing, model loads, and inference. On expiry,
the native supervisor reports TIMEOUT and the host terminates/reaps the
worker before permitting another request. Linux scheduling and process
cleanup can exceed the nominal deadline; this is not a hard real-time loop.

The host holds `threshold`, `pair_ready`, scores and fault flags through the terminal
state until acknowledgment, then clears them for the next request. There
are no overlapping workers or late results reused across requests. The
supervisor assigns a class only for two valid, agreeing scores. Disagreement
is inconclusive; an error never becomes Normal.

Supervisor tests TC-01..16 explicitly set 0.5, independent of user config.
TC-17..23 cover changed classes at 0.75/0.25, equality and disagreement at
0.625, valid endpoints 0/1 and invalid thresholds. Pipeline checks also
verify configuration-to-input propagation and hold, including a decimal
threshold converted to float32. Reference passes are not native SCADE passes.

For performance measurement, use one real request per fresh process:

```sh
/usr/bin/time -v python3 run.py --once --wav /absolute/path/to/recording.wav
find generated -name '*.so' -exec file {} \;
```

Keep wall time and maximum RSS from the external report, the request timer,
CSV trace and both C-call times. `RUSAGE_CHILDREN` is not a sum of simultaneous
parent/child memory: sample parent+worker RSS during execution if you need
combined peak process RAM. Account for OS memory and swapping on the 1 GB
board. Two models do not inherit Lab 2's single-model 60-second result.

The inherited whole-WAV STFT/plot and direct-form Butterworth filter retain
their recording-length, sample-rate and numerical limitations. Preserve the
training plot (axes, title and colorbar), grayscale conversion and distinct
model scaling. The copied grayscale ResNet channels represent the truncated
ResNet50 model used in Lab 2, not the complete ImageNet ResNet50 network.

Build outputs and results are ignored. macOS local builds produce `.dylib`;
rebuild on the Pi for Linux ARM64 `.so`. The supervisor's allocation helper
must be compiled; stateless NN roots do not require those helpers.
