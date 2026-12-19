# SCADE AI Lab 2 Word review

## Markdown snapshot on 9 December 2026

Converted the current on-disk Word document into Markdown. At the user’s
subsequent request, moved it to `docs/SCADE_AI_labs/lab2/lab.md`, with five
images in the sibling
`Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/`.
This is a format conversion of the current user-edited version, not a
restoration of the earlier reviewed content. Word remains the source for
this snapshot; later Word edits require reconversion.

Pandoc conversion used a temporary preprocessing copy to preserve code
paragraphs as 25 fenced code blocks, including original spaces and tabs.
Markdown round-trip checks verified every source paragraph and table-cell
text (ignoring formatting whitespace), all seven tables, and all five
image references with byte-identical extracted files. Both the source
Word document and protected `_copy.docx` hashes remained unchanged. No
code was executed and no website or generated model artifact changed.

## Earlier Word review

Reviewed on 6 December 2026. The original handout in
`src/SCADE_AI_labs/lab2/Lab2_Model_Optimization_and_Export_for_Embedded_Deployment.docx`
was revised. The instructor report is
`project_docs/labs/scade-ai-lab-2-document-review.docx`; it records 31
findings, student impact, applied corrections, remaining limits, sources,
and the answer key. Neither the report nor its key belongs in `docs/`.

The handout's Final Questions chapter contains 13 questions: three
adapted existing topics plus ten new questions, with A/B/C alternatives
and one correct choice each. The student handout contains no marked key.

## Protected original

Do not edit
`src/SCADE_AI_labs/lab2/Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_copy.docx`.
The protected copy and original were identical before editing. The copy's
SHA-256 was checked before and after the task:

`e5c292657e17761616c18bf8e01f1d57d8129dc494826f6fa61b468c116b4376`

## Workflow changes and source boundaries

The handout now separates the 2022 murmur experiment from the inherited
2016/2022 mixed-label integration demonstration. The 2016 normal/abnormal
labels do not establish audible murmur absence/presence. Authentic source
metadata must determine labels and patient identity; no data was relabeled
or repartitioned during this review.

Its new splitting example copies from an immutable source using a CSV
manifest (`image_path`, `patient_id`, `class_name`), keeps each patient's
recordings together, and writes membership/class-count evidence. Nominal
split ratios are approximate image ratios because groups differ in size.
Model and threshold selection use validation data. Historical test-driven
comparisons remain exploratory.

The embedded Pi configuration and builder are paired corrected examples
for the actual supplied snapshot. They record `Wrappper_<model>` as the
source proxy module and `Wrapper_<model>.dll` as its original library
literal. Local adapted copies keep those actual module identifiers and
load a target-built library. Original generated artifacts must not be
hand-edited. Other notebook models require their own artifacts.

The separate notebook, Raspberry Pi source files/README, importer, and
generated files were inspected but not edited. Their earlier file-level
split, placeholder, and proxy-name assumptions are not automatically
synchronized with this Word-only revision. Follow-up source maintenance
must reconcile these deliberately recorded differences. At the time of the Word review there was no AI Lab 2 published page.
The later Markdown publication is recorded above; the unrelated
cruise-control Lab 2 remains unchanged.

## Validation and limits

The original handout rendered to 55 pages. Both revised Word documents
were rendered with the bundled Codex Python and LibreOffice renderer;
page images and PDFs are temporary QA artifacts only. The final handout
has 42 pages and the report has 9 pages. Every final page was visually
inspected; unchanged render images were confirmed byte-identical across
the final formatting pass. All five original image bytes were preserved.
The DOCX ZIP integrity checks and 29 shell-command paragraph syntax checks
also passed, with student-specific placeholders substituted for parsing.

Checks passed for Python syntax, 13 questions/39 options and keyed
answers, image retention, memory units, and the CNN/ResNet arithmetic.
ResNet storage is 92,873 float32 values, or 362.785 KiB, excluding optimizer
state. The seven runtime modules were extracted into a temporary layout.
Their native builder passed read-only checks against both actual supplied
jobs, including manifests and proxy paths.

A synthetic 100-patient/400-file dataset checked grouping, class coverage,
membership, all copies, source preservation, and accidental rerun rejection.
A synthetic training history checked that the plot helper saves a populated
accuracy/recall figure before showing it and closes the figure. The
extracted audio modules passed synthetic WAV, filter, STFT, tensor, stub
proxy, threshold, error, and integrated-report checks using the existing
repository environment. The expected noninteractive plotting warning did
not affect the saved figure. Repository whitespace and existing
cruise-control browser/starter consistency checks passed.

No training, real-data repartition, new accuracy evaluation, C compilation
or real native inference, Scade One regeneration/import, Pi installation,
Linux ARM64 execution, timing, or RAM-fit validation was performed. No
generated model/runtime artifact was produced in the repository. No
Jekyll build applies because published source was unchanged.

## GitHub Pages preparation on 9 December 2026

Moved the Markdown snapshot (renamed `lab.md`) and its five-image asset
folder from `src/SCADE_AI_labs/lab2/` to `docs/SCADE_AI_labs/lab2/`.
The original Markdown/assets no longer remain in `src/`. File hashes
confirmed that moving did not change their contents; both Word files are
also unchanged.

Added the matching static `index.html`, a portfolio card, and
`scade-ai-lab2` account/admin labels. The shell follows AI Lab 1 with
marked 9.1.6, highlight.js 11.9.0, TOC/scroll-spy and optional shared auth.
It includes a Markdown download and a no-JavaScript fallback; it does not
publish the instructor review/key or add a new quiz grader. No new CDN,
backend, build pipeline, slides file, or model artifact was introduced.

Validation: exact page-version Markdown rendered with marked 9.1.6;
headless Chrome over a local HTTP server verified all five loaded images,
seven tables, 25 code blocks, 34 TOC entries, navigation to Final Questions,
portfolio-to-lab navigation, and local page/download/asset links. Desktop
and 390-pixel mobile screenshots were inspected; mobile has no horizontal
page overflow. No browser page errors occurred. All inline scripts in the
four changed HTML pages passed Node syntax checks. Repository whitespace
checks passed. Authenticated Firebase writes were not exercised.

The prescribed `bundle exec jekyll build` was attempted from `docs/` but
could not run: system Ruby 2.6 lacks locked Bundler 4.0.10. No dependency
lock or system Ruby installation was changed. No commit, push, or remote
GitHub Pages deployment was performed. After commit/push to the configured
publishing branch, the intended route is
`https://alexp25.github.io/scade-labs/SCADE_AI_labs/lab2/`.

## Interactive Final Questions on 10 December 2026

Updated only the web quiz in `docs/SCADE_AI_labs/lab2/lab.md` and its page
shell. The current user-edited file contained 11 questions (old labels
1–6, 8–12), not the earlier 13-question snapshot. Preserved all 11 question
texts and 33 answer texts, renumbered consecutively, and converted choices
into grouped radio inputs. Content before Final Questions is byte-identical
to the version at the start of this edit. Word files and AI Lab 1 are unchanged.

Following AI Lab 1, the quiz offers Check Answers, per-question feedback,
a total score, and Try Again. It validates completeness before grading,
so incomplete submissions remain editable and reveal no answers. Completed
submissions disable the actual radio inputs; reset clears choices, feedback
and score and re-enables inputs. Fieldsets/legends, keyboard focus styling
and textual feedback support keyboard and screen-reader use. Optional
tracking uses `scade-ai-lab2` / `final-quiz`. Answer attributes are public,
as in the existing client-side practice quizzes; no instructor report was
published.

Headless Chrome on a local HTTP server verified the 11 question texts and
33 choices against the pre-edit file, single-choice mouse/keyboard behavior,
empty and partial submissions, scores 11/11, 0/11 and 6/11, grading locks,
reset, and tracker arguments through a stub (no real Firebase writes).
Desktop/mobile screenshots were inspected; 390-pixel mobile layout has no
horizontal page overflow. Seven tables and five images remain; JavaScript
syntax checks and browser page-error checks passed. `git diff --check`
passed. Jekyll build was attempted from `docs/` but remains blocked by
missing locked Bundler 4.0.10 under system Ruby 2.6. No push/deploy occurred.
