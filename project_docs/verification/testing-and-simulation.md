# Testing and simulation

No linter, formatter, type checker, test framework, or CI workflow exists in
this repository. Every validation mechanism below is a plain script a human
runs and reads printed text from, or a manual comparison against a
documented expected value.

## What was actually run during this documentation/investigation session

| Check | Working dir | Command | Result |
|---|---|---|---|
| Jekyll build (×3, after restructure, after lab4 link fixes, after moving `syntax.css`) | `docs/` | `bundle exec jekyll build --destination <tmp>` | **Succeeded all 3 times** — only pre-existing `jekyll-theme-cayman` Sass deprecation warnings, unrelated to this repo's content |
| HTML relative-link check | `docs/` | grep every `href="."` in the 4 `.html` files, confirm target exists | **All resolve** |
| lab.md image-reference check | `docs/` | grep every `img/...` reference in the 3 `lab.md` files, confirm target exists | **All resolve** (see `project_docs/architecture/site-and-publishing.md` for *unused*-but-present images, a separate content-debt note) |
| Lab 2 solution | repo root | `python src/lab2/solution/lab2_cruise_control_solution.py` | **7/7 PASS**, `VALIDATION: ALL REQUIREMENTS MET.` |
| Lab 2 starter (control check) | repo root | `python src/lab2/starter/lab2_cruise_control_starter.py` | **3/7 PASS**, 4 FAIL (TC-01, TC-02, TC-04, TC-06), `VALIDATION: ISSUES FOUND` — expected, confirms the harness discriminates a stub from a working implementation |
| Scade wrapper dependency check | repo root | `python -c "import ansys.scadeone.core"` | **`ModuleNotFoundError: No module named 'ansys'`** — package not installed in this environment |
| Syntax check of all Lab 3/Lab 4 Python files | repo root | `python -m py_compile` on every `.py` in `src/lab3/starter/`, `src/lab3/solution/`, and `src/lab4/starter/CruiseControl/` (incl. generated wrappers and `evaluate_cc_full_report.py`) | **All parse with no syntax errors** — does not prove runtime correctness (needs the sibling `.dll` + a Scade One install) |
| No student-facing solution exposure | `docs/` | grep for `src/` or `solution` across every `.html` and `.md` under `docs/` | **Zero hits** — confirmed no published page links to instructor solution content |

## What could NOT be run, and why

- **Scade One model simulation itself** (Lab 3's `limiter`/`counter`,
  Lab 4's `cruise_control`/`regulator`/`car`) — requires the Ansys Scade
  One Student Edition desktop application, a proprietary local install
  (hardcoded path `C:\Program Files\Ansys Inc\v261\Scade One Student\Scade
  One` in the repo's own scripts). Not available in this environment.
- **Generated Python-wrapper tests** (`test_counter.py`, `test_limiter.py`,
  `evaluate_cc_quick_tester.py`) — require `ansys-scadeone-core` (not installed here) *and* a
  compiled `.dll` that only Scade One's code generator can produce. Only
  syntax-checked, not executed.
- **Regenerating any wrapper** (`setup_wrapper.py`,
  `generate_python_wrapper.bat`) — same dependency, not attempted.

## Remaining manual validation procedure (documented by the repo itself, not run here)

1. Install Scade One Student Edition (no license/registration needed).
2. `pip install -r requirements.txt` inside `src/lab3/solution/` (Lab 3 —
   use `solution/`, not `starter/`, since `starter/`'s `.swan` files are
   flattened and won't open in Scade One) or `src/lab4/starter/CruiseControl/`
   (Lab 4 — `starter/` is the working project there, no separate `solution/`
   exists).
3. Regenerate the wrapper (`setup_wrapper.py` for Lab 3,
   `generate_python_wrapper.bat` for Lab 4).
4. Run `test_counter.py`/`test_limiter.py` (Lab 3, expect all PASS) or
   `evaluate_cc_full_report.py` (Lab 4, expect a `results/summary.csv` PASS/FAIL
   traceability report plus `results/plots/*.png` charts — the standalone
   `evaluate_cc_quick_tester.py` console demo still exists but is no longer the lesson's
   evaluation path).
5. Open the `.sproj` in Scade One and re-run the built-in simulator against
   the expected values stated per-activity in each lab's `lab.md`.

## Expected results (as stated by the repository — not independently re-verified where Scade One is required)

- Lab 3 limiter: `(5,0,10)→5`, `(20,0,10)→10`, `(-5,0,10)→0`; harness run:
  `value_out = 100.0`.
- Lab 3 counter: cycles `0→0,1→1,2→2,3→3`; wrapper test:
  `expected_sequence = [0,1,2,3,4,5]`.
- Lab 4: build shows 0 errors; manual-mode `throttle` equals `accel`
  (`0.5`); the `evaluate_cc_full_report.py` scenario checkpoints assert `throttle ==
  accel` for the deterministic `cc_disabled`/`cc_standby` cases only —
  `cc_active` regulator behavior is evaluated visually via the generated
  charts, not asserted (no automated diff against Lab 2 exists either way).

## SCADE AI Raspberry Pi pipeline — historical local validation, 2026-11-24

This section records the original soundfile/custom-STFT/SOS implementation.
The current librosa revision is described in the following section.

The new `src/SCADE_AI_labs/raspberry_pi/check_pipeline.py` is a standalone
assert/PASS smoke-check script. Run from repo root with
`.venv/bin/python src/SCADE_AI_labs/raspberry_pi/check_pipeline.py`, or use
the configured Pi Python environment inside that directory. All checks
passed locally: WAV PCM16/PCM24/float loading, stereo-to-mono/native rate,
11th-order Butterworth agreement with the notebook's direct form at 4 kHz,
finite SOS filtering at 2/44.1/48 kHz, STFT/silence/plot/tensor properties,
CNN and ResNet normalization, HWC ctypes transfer, proxy reset/cycle,
label boundary/invalid scores, worker exceptions, and integrated reporting.
A temporary **Python stub** supplied proxy behavior and a stub score
supplied the runner integration. Neither is real generated-model evidence.
The check process imported no TensorFlow/Keras/librosa/Numba. All five
runtime/check Python modules also passed `py_compile`.

A separate desktop-only comparison read all 16 existing `.keras` ZIP
configs and confirmed profile names, 64x64x1/3 shapes and one sigmoid output.
Synthetic recordings at 4000 Hz/3.4 s, 44100 Hz/2 s, 4000 Hz/0.08 s and
2000 Hz/62 s gave **exactly equal** dB matrices and 600x400 RGB renderings
against librosa STFT/amplitude_to_db/specshow in the same environment.
The reference rendering used 6x4 inches at 100 dpi, implementing the
notebook's intended pixel size in place of its invalid three-item figsize.
All profiles' final tensors exactly matched TensorFlow's PNG grayscale
decode, bilinear resize and notebook CNN/ResNet input preparation. No
saved-model inference, retraining or artifact replacement was performed.
These results establish preprocessing agreement for the tested samples
and software environment, not agreement across different fonts/renderers.

The desktop used NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, librosa
1.0.0 and TensorFlow 2.21.0. Those last two libraries are only references
for development checks, not Raspberry Pi dependencies. Runtime imports
are NumPy, SciPy, Matplotlib/Agg and soundfile, plus Python standard
library and the eventual generated proxy.

The existing cruise-control browser/standalone starter content was
compared with its pre-existing terminal blank-line difference ignored.
Both AI notebooks' JSON and code-cell syntax were checked, as was
`git diff --check`. No published-site or notebook content was edited by
this pipeline task; no Jekyll build or proprietary-tool check applies.

**Still pending:** actual model/proxy files, Linux ARM64 loader/native
library compatibility, Scade support for quantized graph operations,
target package installation, generated C execution/accuracy, and actual
Pi peak RAM and <=60-second full-process wall time. These cannot be
inferred from the stub checks or laptop preprocessing comparison. The
README/configuration explain where to add artifacts and set the actual
proxy identifiers. `/usr/bin/time -v python3 run.py` on the Pi captures
complete process wall time and peak RSS; the internal timer starts before
scientific imports and ends after classification. Record first-run
font-cache overhead and repeated fresh-process results. The initial
64 MiB native worker stack is configurable and not a measured requirement.

## SCADE AI Raspberry Pi pipeline — librosa revision, 2026-11-29

At the user's request, runtime loading now calls `librosa.load(path,
sr=None)`; filtering uses Lab 1's direct `butter_low_pass` helper with
`butter`/`lfilter`; spectrograms use `librosa.stft`, `amplitude_to_db` and
`display.specshow`. The previous direct soundfile reader, SOS filter,
custom FFT implementation and cropped mesh were removed. Librosa and its
Numba/soundfile dependencies are now part of the Pi environment. TensorFlow
remains a desktop-only reference; NumPy implements Lab 2's tensor values.

Updated smoke checks passed locally, including loader equality, exact
notebook filter/STFT agreement and existing wrapper-stub/reporting checks.
All runtime/check Python modules compiled. A separate desktop comparison
extracted the actual Lab 1 filter/spectrogram functions, correcting only
the notebook's invalid figure-size expression to 6x4 inches at 100 dpi.
Three-second synthetic WAVs at 4 and 8 kHz gave exactly equal loaded and
filtered samples and RGB plot pixels. All 16 profiles' tensors exactly
matched Lab 2's TensorFlow grayscale PNG decoding, resize, normalization
and ResNet preparation. Notebook JSON/code syntax, the existing browser/
standalone starter content (ignoring its terminal blank-line difference),
and `git diff --check` also passed. No real model inference or generated
artifacts were produced or modified.

The direct-coefficient filter inherits the notebook's possible instability
at high sample rates. The full complex STFT and Matplotlib mesh are now
allocated; earlier custom memory-saving claims no longer apply. Imports,
librosa/Numba initialization and first-use cache costs remain inside the
runner's timing scope. Actual Pi RAM, <=60-second wall time and generated-C
execution/ARM64 deployment are still unverified.

## SCADE AI Raspberry Pi pipeline — native builder, 2026-11-30

The two complete generated jobs are now tracked, together with original
Windows proxy packages under `src/SCADE_AI_labs/lab2/Code gen <name>/`.
Hand-maintained `raspberry_pi/build_models.py` validates manifests/resources,
compiles the existing C/weights/math and creates adapted local proxy copies
in ignored `generated/<native-name>/`. The CNN and ResNet profiles are
configured; the previous CNN name remains an alias. The English README
documents clone/install/build/check/WAV/timing steps on Pi, assuming the
maintainer commits and pushes the required job files.

Actual validation on macOS ARM64:

- Read-only input checks passed for both models, including invocation from
  outside the repository; missing inputs produced a specific missing path.
- The new builder compiled/linked both real models and produced local
  `.dylib` libraries plus adapted Python copies. `check_native.py` exercised
  both through `run_inference` with zero HWC float32 tensors and the native
  worker thread. Scores: CNN 0.049382150173187256 and ResNet
  0.3624531626701355. Finite [0,1] scores were checked; these samples do not
  assess accuracy or define exact cross-platform expected values.
- Existing `check_pipeline.py` passed and all runtime/check Python modules
  compiled. Every README shell block passed `sh -n` syntax checking.
- Original Ansys proxy/C/DLL/manifest/vendor-header bytes matched Git.
  Required source jobs and constants/imported math were confirmed tracked;
  all local build artifacts were confirmed ignored. Existing browser/
  standalone starter content matched with its terminal blank line ignored.
  `git diff --check` passed. No published source or notebook was changed.

The actual Linux linker path uses gcc C99/-O2/-fPIC/-shared/-Wl,-z,defs/-lm;
that path has not been run in this macOS environment. Pi package installs,
Linux ARM64 loading/inference, real-data accuracy, peak RAM and complete
process wall time <=60 s still need to be verified on the Pi. Local
native output remains ignored and must be rebuilt on the target. No
Scade One GUI or model-code regeneration was performed.

## Do not claim

- That Scade One GUI simulation/regeneration or Raspberry Pi execution was
  validated. Local macOS native C calls are recorded separately above;
  they do not establish Linux/Pi behavior or target performance.
- That a linter, type checker, formatter, or CI pipeline exists or was run —
  none exist in this repository.

## SCADE AI Lab 3 supervision checks

AI3-01..10 and TC-01..16 are specified in the Word handout under
`src/SCADE_AI_labs/lab3/`. The same plain Python assertions can target an
explicit reference specification or the learner's generated supervisor;
CSV filenames distinguish them. Only reference supervisor behavior was
locally exercised, alongside actual NN C calls and synthetic host checks.
No GUI/export/target execution is implied. Full evidence and remaining
checks: `project_docs/labs/scade-ai-lab-3-integration.md`.
