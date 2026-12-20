# SCADE AI Lab 3 integration laboratory

Created on 2026-12-12 at `src/SCADE_AI_labs/lab3/`. This is the AI course's
third laboratory, independent of the existing requirements course's
`src/lab3/` and `docs/lab3/`.

## Deliverables and publication boundary

- Editable English handout:
  `Lab3_Integrating_AI_Models_into_SCADE_Based_Systems.docx`.
- `tools/build_handout.py`: reproducible initial Word authoring source;
  Python plus python-docx/Pillow. Manual Word edits take precedence after
  delivery; do not overwrite them by regenerating from stale builder text.
- `scade/`: exact GUI construction/export instructions, sixteen-row
  transition table, and Windows `generate_wrapper.py`.
- `raspberry_pi/`: separate application, scientific preprocessing,
  handwritten NN ctypes adapter, native build driver, supervisor proxy
  adapter, executable reference specification and plain assert/PASS checks.

No PowerPoint, Lab 3 Markdown handout, website route or public lab content
was added. The new project is intentionally constructed in the GUI by the
instructor/student; there is no prebuilt `.sproj`, `.swan`, generated
supervisor C, or supervisor proxy in this delivery. The Word guide gives
every interface, comparison/selector wire, state body and transition.

## Connection to AI Lab 2 and protected sources

Read `docs/SCADE_AI_labs/lab2/lab.md` in full and inspected the existing
Pi runtime and the real original model interfaces before authoring. Kept
the practical instructional voice and WAV-to-spectrogram contract.

`src/SCADE_AI_labs/raspberry_pi/` is read-only background for this task:
the new runtime neither imports nor executes it and copies none of its
local libraries or recording. The native builder reads the original NN
jobs under `docs/SCADE_AI_labs/ScadeOne_NN-importer_v0.3-beta/`, with
constants/math resources and the vendor headers/manifests in the actual
`src/SCADE_AI_labs/lab2/Code gen <name>/Wrappper_<name>/` folders.
It does not depend on the older Pi builder's inconsistent `Wrapper_` paths.
All 43 snapshotted files in the old Pi folder, original NN wrapper exports,
and AI Lab 2 published handout/shell retained their pre-task SHA-256 hashes.
Existing uncommitted changes to Lab 2 wrappers and other user work were
preserved; they must not be attributed to this task.

## Architecture and interface

Parent Python keeps one native supervisor instance and cycles it around
every 100 ms while a request is active. Console Enter pulses `request` for
one cycle. One spawned process performs complete audio preprocessing and
both C NN calls sequentially, with one large-stack thread for inference.
The parent never imports scientific libraries during ordinary execution.

Graphical module `Supervision` contains function `compare_models` and node
`supervisor`. Inputs are `request`, `reset`, `acknowledge`, `pair_ready`,
`worker_error`, `timed_out` (bool), and `cnn_score`, `resnet_score`, `threshold` (float32).
Outputs are `state_code`, `class_id`, `error_code` (int32), and
`start_analysis`, `busy`, `result_valid`, `disagreement` (bool).

States: IDLE=0, STARTING=1, WAITING=2, ACCEPTED=3, DISAGREEMENT=4,
ERROR=5. IDLE→STARTING and STARTING→WAITING are **weak**, ensuring one
STARTING body activation/launch pulse. Reset and WAITING decisions are
**strong**; the current cycle uses the target state's outputs. Restart
targets throughout. Fault order: reset, worker error, timeout, invalid
pair, disagreement, agreement. Score validity is inclusive [0,1] range
conjunction including threshold validity; classification uses score >= threshold.
Python supplies the editable config.THRESHOLD through the supervisor input
to compare_models; it is snapshotted as float32 and held through acknowledgment. Only ACCEPTED has a usable class;
every other state exposes -1. Disagreement withholds the classification.

The host holds both scores/readiness/fault flags through the terminal
state until acknowledgment. Terminal outputs depend on this held payload;
the first exercise intentionally does not add result latches or IDs.
There is one outstanding request; its worker/pipe is destroyed before the
next request. Asynchronous producers or queued requests require revisiting
those assumptions. Reset during active inference is a GUI test only;
the console offers reset between requests. A monotonic deadline asserts
`timed_out`; the native policy rejects the response; Python terminates and
reaps the worker before accepting another request. Linux scheduling and
cleanup are not a hard real-time guarantee.

Preprocessing independently implements native-rate mono librosa loading,
order-11 Butterworth 600 Hz direct-form filtering, STFT 8192/hop512,
relative dB, the original decorated 600x400 plot, integer grayscale and
half-pixel resize. CNN gets float32 64x64x1 /255; the truncated ResNet gets
float32 64x64x3 replicated grayscale at 0–255 minus BGR means. The inherited
plot-time convention and direct-filter/whole-recording limitations remain
explicit. No resampling, segmentation or new training. The shared decision threshold
is configurable rather than fixed in the SCADE graph.

## Generated boundaries

`build_native.py --target models` compiles the original stateless NN roots
directly; the new handwritten ctypes adapter declares their actual arrays
and void return. No original generated Python proxy is needed at runtime.

The stateful supervisor must be generated on Windows after GUI modeling.
The user sets the actual codegen directory ID in `config.py`; this is
distinct from the IDE job name accepted by `generate_wrapper.py`.
`build_native.py --target supervisor` includes its exported allocation C
helper, removes `__declspec` only through a compiler macro, and derives an
ignored local proxy copy with native library path and void cycle/reset
returns. Allocation still returns a pointer. Unexpected proxy patterns
fail explicitly. Compatibility with the actual new export remains pending.

All local libraries/proxy copies live under ignored
`raspberry_pi/generated/`; CSV output is under ignored `results/`. Student
Scade project/export folders are also locally ignored; Git transfer needs
deliberate staging on the student's branch. No generated originals were
hand-edited, no binaries were added to the deliverable source tree in Git.

## Verification actually performed

On local macOS ARM64, using the existing scientific venv for application
checks and bundled Codex Python/LibreOffice for document work:

- Python syntax checks on all twelve maintained `.py` files.
- Native model input checks and actual compilation of both jobs by the
  **new** builder. Actual zero-input C calls passed: CNN approximately
  0.0493821502, truncated ResNet approximately 0.362453163. These are ABI
  smoke results, not accuracy or target timing expectations.
- `check_supervisor.py --reference`: sixteen test IDs including six
  invalid-number variants, startup/launch timing, agreement, both forms
  of disagreement, threshold boundaries, fault/reset priorities,
  acknowledgment, busy requests and old-result clearing. Only the Python
  executable specification was the backend.
- `check_pipeline.py`: synthetic 3 s/4 kHz WAV, image shape/scaling checks,
  simulated score/error/timeout process outcomes and missing-file error
  propagation. Again, the supervisor backend was explicitly the reference.
- A separate temporary real-pair check ran both actual generated NN C
  roots on a synthetic WAV through the host process protocol, with the
  Python reference supervisor. It reached ACCEPTED; this is integration
  evidence for the NN/host path, not SCADE supervisor execution.
- Independent random RGB image comparison with TensorFlow PNG grayscale,
  bilinear resize and ResNet preparation: **exact array equality** for
  both Lab 3 tensor formats. TensorFlow was development-only.
- All sixteen Word transition rows match `scade/transitions.csv`; public
  fields/requirements checked; seven handout shell command groups parsed
  with `sh -n`. Unrelated cruise-control browser/starter content still
  matches apart from existing terminal whitespace.
- DOCX rendered with the bundled runtime into 23 page PNGs; every page
  visually reviewed, with final changed pages reviewed after formatting
  corrections. Two diagrams retained; temporary render/PDF files are not
  deliverables. Word content is editable, including tables and code text.
- Repository whitespace and protected-source hash checks.
- Expected missing-export errors checked for the supervisor builder,
  default supervisor check and application; no fallback occurred. The
  installed PyScadeOne source was inspected to confirm that its
  `target_dir` appends the output name, matching the export driver's path.

## Pending checks and limits

No Scade One installation was available. PyScadeOne import was attempted
but the local Python/.NET bridge could not find a CoreCLR runtime. No GUI
simulation, model compilation, C generation or real supervisor export was
performed. `run.py` and default supervisor checks require that export and
have no reference fallback. Do not claim these native supervisor paths
passed merely because the reference passed.

No Raspberry Pi package installation, Linux ARM64 build/run, real dataset
accuracy evaluation, clinical validation, 1 GB fit or 60 s timing was
established. Actual target measurements must include worker memory and
system overhead; external maximum-RSS statistics are not automatically the
peak simultaneous sum of parent and child RSS. There is no safety-standard
compliance or importer qualification claim.

## Configurable threshold revision on 2026-12-13

The user had edited the Word handout, including the compare_models inputs
and equations. Revised that exact document in place with real Word
insertions/deletions, preserving those edits and all unrelated content;
did not regenerate from the initial builder. Rejecting all revisions
reconstructs every original user paragraph exactly. Non-document/settings
ZIP members remain byte-identical. Temporary accepted/rejected copies and
renders stay outside the repository.

The editable shared `config.THRESHOLD` (initial value 0.5) is validated and
snapshotted as float32 at request start. The host writes it on every cycle
to the new supervisor input, held through acknowledgment. The GUI guide
wires it directly to compare_models.threshold. Both comparisons use the
input; [0,1] range checks include threshold. Error code 3 is now named
INVALID_SCORE_OR_THRESHOLD. No additional state/transition/error number is
needed. No NN preprocessing, weights or generated artifacts changed.
Regenerate/rebuild the supervisor job and proxy to expose its ninth input.

Updated code, checks, README guides and the initial authoring source. The
initial builder still must not overwrite manual Word edits. Existing test
fixtures explicitly set 0.5 so changing user config does not invalidate
expected outputs. TC-17..23 cover changed classes at 0.75/0.25, equality and
disagreement at 0.625, valid endpoints 0/1 and five invalid-threshold values.
The pipeline additionally checks actual config-to-input propagation/hold
with spawned workers, including 0.3 float32 equality. Its fixed-score
scenarios retain their scores; only boundary injects the configured value.

Reference supervisor and host tests passed locally. Pipeline cases at
thresholds 0.875 and 0.125 verify changed classes for the fixed-score
scenarios. Actual generated-supervisor behavior remains unverified without
a new export. The current marked-up handout and temporary accepted view
both render to 22 pages; all marked-up pages were visually reviewed.

## Chapter 13 source walkthrough on 2026-12-20

Expanded the user's current Word document in place, preserving all existing
content and instructor screenshots. Added 81 tracked paragraphs covering
the twelve maintained Python files and the available generated supervisor
proxy, including nested helpers, constructors, properties and lifecycle
methods. Each file explains its role and the relevant change from the
Lab 2 single-model implementation. A final request walkthrough connects
preprocessing, sequential NN calls, pipe delivery, supervisor ticks,
threshold hold, cleanup and acknowledgment.

No Python file or generated artifact changed. The initial authoring script
remains an initial-generation tool; it does not contain later Word edits
and must not overwrite this reviewed handout. Maintainer workflow/testing
notes and the changelog record this documentation-only update.

Validation: AST name coverage, 162 unique insertion elements including
paragraph marks, tracking enabled, exact original document XML recovered
by rejection, unchanged non-document/settings ZIP members, and unchanged
Lab 2 runtime/Lab 3 Python hashes. Bundled rendering produced 32 pages;
all final page images were visually reviewed. No application, native
supervisor or Pi execution was performed for this revision.

## Final-question options on 2026-12-21

Updated only chapter 19 of the latest instructor-edited handout. Its seven
remaining questions retain their text and numbering (1, 2, 3, 5, 6, 7, 8).
Added A/B/C options in English with exactly one bold [Correct] option per
question, plus a short instruction. Topics cover readiness versus validity,
NaN rejection, transition timing, fault priority, native state lifecycle,
allocation helpers and held-response assumptions. No removed question was
restored and no answer key was placed in published docs/.

True Word changes comprise 44 insertion elements and seven paragraph-format
revisions keeping questions with their options. Prior edits/revisions and
all images are preserved; rejection of this task's revisions exactly
recovers the original document XML. Structural/count/preservation checks
passed. All 29 rendered pages were visually reviewed. Python/model/build
files are unchanged and application tests were not rerun. The initial
handout builder remains unchanged and must not overwrite manual Word edits.

## SCADE AI Lab 3 publication on 2026-12-21

Route: /SCADE_AI_labs/lab3/; published source:
`docs/SCADE_AI_labs/lab3/lab.md`, fetched by its sibling index.html.
Converted the current instructor-edited Word handout without modifying it.
Retained 12 tables, seven original embedded images and all current lesson
text; reconstructed twelve fenced code groups with their original spacing.
Normalized heading levels and split the two accidentally merged file headings
in chapter 13. Corrected the timing unit typo (0.424 s is approximately 1.7%
of 24.6 s, not 1.7 s). No removed chapter/question was restored.

The seven current final questions (1, 2, 3, 5, 6, 7, 8) and 21 options use
the established single-choice practice widget: one keyed answer per question,
feedback after submission, score, reset and optional progress tracking.
Their answer text is unchanged except removal of visible [Correct] markers;
correctness data is inspectable client-side, as in AI Lab 2. This does not
publish the separate instructor review reports or source solutions.

The shell reuses marked 9.1.6/highlight.js 11.9.0, TOC and sidebar scroll-spy,
with auth paths ../../assets/js/. No new CDN, slides or deployment workflow.
Added the third SCADE AI portfolio card and scade-ai-lab3 title mappings in
account/admin. Header links download the Markdown and open the lab source.
Word remains editable authoring material; the public lab.md is the file
actually rendered on the site. Reconvert and review after future Word edits;
the initial build_handout.py must not overwrite those edits.

## SCADE AI Lab 3 publication checks on 2026-12-21

Local HTTP/headless Chrome: twelve tables, twelve code blocks matching the
Word code groups, seven loaded original images, 51 TOC entries, seven exact
question texts and 21 exact option texts (without visible answer markers).
Checked empty/partial submission, exclusive radio selection, 7/7, 0/7 and
4/7 grading, locking/reset, keyboard selection and optional tracking through
a stub (no authenticated writes). Desktop/390px mobile and project-prefix
routing checked; screenshots reviewed, no page errors or horizontal overflow.
Source DOCX remains byte-identical. Git whitespace and image/reference checks
apply. No runtime, generated C or Pi revalidation is implied by these checks.

Jekyll build attempted with the existing lockfile; local system Ruby 2.6
cannot find the required Bundler 4.0.10. Did not alter dependencies/lockfile.
The static page was exercised directly through HTTP; live Pages status is
verified separately after publication.
