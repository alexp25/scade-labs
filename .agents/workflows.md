# Workflows

Only workflows actually supported by files in this repo. Where the repo only
partially documents a step, that's stated explicitly.

## SCADE AI Lab 2 Word handout review

The published Markdown snapshot is `docs/SCADE_AI_labs/lab2/lab.md`,
converted from the on-disk Word document on 2026-12-09 and moved into the
publishing root at the user's request. Its five images live in the sibling
`Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/`.
The page shell fetches `lab.md`; edit that file to change published content.
Later Word edits require reconversion. The snapshot is the user's current
Word version, not a restoration of the earlier reviewed content. Conversion
and publishing validation are recorded in
`project_docs/labs/scade-ai-lab-2-review-notes.md`.

The student handout is
`src/SCADE_AI_labs/lab2/Lab2_Model_Optimization_and_Export_for_Embedded_Deployment.docx`.
It is separate from the published cruise-control Lab 2. Its 2026-12-06
revision documents patient-group splits from `dataset_manifest.csv`,
validation-only selection, corrected memory/metric calculations, complete
two-model Pi profiles, and a builder that separates the supplied
`Wrappper_` proxy module name from its `Wrapper_` DLL literal. Use its
configuration and builder examples together. The notebook and standalone
Pi sources were not changed during this document-only review and retain
earlier splitting/naming assumptions; do not assume they are synchronized
with the corrected handout.

`Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_copy.docx` is
the user's protected original and must remain untouched. Its SHA-256 is
recorded in `project_docs/labs/scade-ai-lab-2-review-notes.md`. The review
report and instructor key are in
`project_docs/labs/scade-ai-lab-2-document-review.docx`, never under `docs/`.
The handout contains 13 single-choice questions with three options each;
the first three adapt the existing topics and the remaining ten are new.
Actual label/patient metadata, Scade One equivalence, and Pi timing still
need their documented checks. Historical merged-dataset results are
illustrative, not evidence of valid murmur detection on new patients.

## Learner: SCADE AI Lab 2 final quiz

In `docs/SCADE_AI_labs/lab2/`, `lab.md` contains the 11 current questions
and three radio choices each. The shell initializes `initQuiz()` after
Markdown rendering. Select one answer per question and click Check Answers.
Incomplete submissions leave every choice editable and reveal no answers.
Complete submissions show the score and per-question feedback, disable
choices, and offer Try Again, which clears and re-enables all choices.
The optional tracker uses `scade-ai-lab2` / `final-quiz`; no login is
required to use the quiz. This web interaction was added on 2026-12-10;
Word documents are unchanged and are not an automatic source of quiz HTML.

## Learner: portfolio → lab

1. Open `https://alexp25.github.io/scade-labs/` → `docs/index.html`.
2. Click a lab card (`Lab 1` through `Lab 6` in "Laboratories", plus the
   "SCADE AI Labs" and "Module 2" sections — all linked).
3. The lab's `index.html` fetches and renders its sibling `lab.md`.

## Learner: Lab 1 — introduction to software engineering

1. Open `docs/lab1/index.html`. No install/prerequisite step — this lab is
   reading + quiz only.
2. Read Parts 1–7 (IEEE's software engineering definition and its three
   qualifiers, why IT projects fail, software engineering vs. programming,
   characteristics of high-quality software, safety-critical-system needs,
   Model-Based Design, and an introduction to Ansys Scade One).
3. Part 8 points at the assigned external reading (a DOI-linked journal
   article) — not fetched or embedded, just referenced.
4. Take the 10-question `#intro-quiz` (auto-graded, same `initQuiz()`
   scoring widget pattern as Lab 4's reflection quiz — Check Answers/Try
   Again, correct answer embedded in each question's `data-correct`
   attribute).

## Learner: Lab 2 in-browser

1. Open `docs/lab2/index.html`.
2. Read the rendered `lab.md` (requirements → decision table → stub code).
3. Edit `update_cruise_control(...)` in the embedded CodeMirror editor
   (pre-filled from the `STARTER_CODE` literal, identical to
   `src/lab2/starter/lab2_cruise_control_starter.py`).
4. Click ▶ Run — Skulpt executes the code in-browser and prints the 7-test
   PASS/FAIL report + validation banner.

## Learner: Lab 2 locally

1. Download/open `src/lab2/starter/lab2_cruise_control_starter.py`.
2. Implement the stub.
3. `python lab2_cruise_control_starter.py` — same 7 test cases, printed to
   the console instead of the browser.

## Learner: Lab 3 — requirements, Scade One/Swan, and traceability (9 parts)

1. Open `docs/lab3/index.html`. Install Scade One Student Edition (no
   registration/license step required — corrected in an earlier session, see
   `.agents/publishing.md` history) and complete the QuickStart video, per
   the lab's Prerequisites section.
2. **Part 1:** read the EARS pattern table, then take the 4-question
   Activity 1A quiz (`#ears-pattern-quiz`) — auto-graded, same client-side
   scoring widget as the closing reflection quiz, scoped to its own
   container/radio-name prefix so the two quizzes don't interfere.
3. **Parts 2–3 (Limiter):** write REQ-LIM-02/03 (given REQ-LIM-01 as a
   worked example), then build the `limiter` operator in Scade One (Swan
   module creation, Definition-vs-Expression/instance-block concepts,
   interface, logic, simulation), then link REQ-LIM-01 to it via the
   Requirements panel (Activity 2G — the first real `#pragma requirement`
   the student writes), then build and run `limiter_harness`.
4. **Parts 4–5 (Counter):** same pattern for REQ-CNT-01/02 and the `counter`
   operator (sequential logic, `pre`), including linking both REQ IDs
   (Activity 4F) and running `counter_harness`.
5. **Part 6:** comparison table, combinatorial vs sequential.
6. **Part 7:** generate code + Python wrapper for both operators, write
   `test_limiter.py`/`test_counter.py` (each test tuple now carries a `req`
   field, same pattern as Lab 2), run both.
7. **Part 8:** write the Cruise Control requirement set — rewrite Lab 2's
   REQ-02/REQ-04 as EARS, write two new IDs REQ-07/REQ-08 for behavior that
   only exists once Lab 4's model separates the regulator/limiter out, and
   sanity-check against the state table.
8. **Part 9 ("How Traceability Works in Scade One"):** read the
   `#pragma requirement` mechanism explanation and the real `CC_design.swan`
   excerpt (`reQ2` vs `REQ-02` casing gap, used as a worked lesson), then the
   "From a requirement to a test case" walkthrough (REQ-01 → a
   scenario-CSV row, in the same shape `evaluate_cc_full_report.py` consumes), then
   sketch a test case for REQ-07 (Activity 9A) — free text, not auto-graded.
9. Take the 7-question reflection quiz (question topics: EARS pattern
   recognition, the `#pragma requirement` mechanism, the `reQ2`/`REQ-02`
   gap, and what ties an `evaluate_cc_full_report.py` scenario row back to a
   requirement).
10. The two auto-graded quizzes (Activity 1A, 4 questions; reflection, 7
    questions) are the only automated checks in this lab. The actual
    deliverable — REQ IDs, the built/traced Scade One model, and the
    Activity 9A test-case sketch — is instructor-graded against
    `src/lab3/solution/requirements.md` and the working Scade One project
    under `src/lab3/solution/` (`starter/` has the same files but doesn't
    open in Scade One — see `.agents/scade-models.md`).

## Learner: Lab 4 — Cruise Control design, implementation &amp; traceability

1. Complete [Lab 3](../lab3/) first — Lab 4 has no separate Scade One
   install step, and assumes the REQ-01–REQ-08 requirement set from Lab 3
   Part 8 is already written.
2. Parts 1–2: orientation recap (brief — Lab 3 already covered the tool),
   car plant model simulation.
3. Parts 3–4: create the `cruise_control` project/interface, build the
   state machine (`cc_disabled`/`cc_enabled`/`cc_active`/`cc_standby`), then
   the `regulator` PI controller (reusing the `limiter` operator from
   Lab 3).
4. Part 5: build/simulate, manual state-hierarchy trace.
5. Part 6 (Python evaluation script — detailed below): code generation,
   Python wrapper, scenario CSVs, `evaluate_cc_full_report.py`, charts.
6. Part 7: link REQ-01/02/04/07/08 to the relevant model elements via the
   Requirements panel (Activity 7A) — the real shipped `CC_design.swan`
   only has one such link (`reQ2` on the top node, casing-mismatched
   against `REQ-02`), explicitly flagged as a thing to *not* repeat, not a
   template to copy uncritically — then the reflection quiz (Activity 7B).

### Part 6 detail — Python evaluation script

1. Generate the code-generation job + Python wrapper (Activities 6A/6B —
   requires local Scade One, same prerequisite as the modeling workflow).
2. Define each test scenario as a CSV file under `scenarios/` (one row per
   simulation cycle; `set_point` is a real model input authored by hand per
   Activity 4E's "rising edge of `on` locks `set_point = v_speed`" rule;
   optional `expected_throttle`/`req`/`note` columns mark checkpoint rows).
   Six examples ship in `src/lab4/starter/CruiseControl/scenarios/`
   (`tc01`…`tc06`), each 12-14 cycles with `v_speed` ramped gradually rather
   than jumped between two values.
3. Run `evaluate_cc_full_report.py` — it prints progress per scenario as it runs, drives
   the wrapper cycle-by-cycle per scenario, writes `results/<tid>_trace.csv`,
   checks checkpoint rows, and writes `results/summary.csv` (the
   traceability report, REQ-tagged, PASS/FAIL, same banner style as Lab 2)
   plus `results/plots/<tid>.png` — two stacked subplots: `throttle`/
   `v_speed`/`set_point`/`brake` on top, boolean inputs (`on`/`set`/`res`)
   plus a Python-re-derived `cc state` (not read from the model) on the
   bottom. It also prints a final list of every file it generated.
4. Compare `results/summary.csv` and the charts to Lab 2's verification
   report (Activity 6F).

## Learner: Lab 6 — software architecture

1. Open `docs/lab6/index.html`. No install/prerequisite step — a short
   recap + two hands-on diagram exercises + quiz. Recommended: have
   already seen the Lesson 6 lecture/slides (this lab does not re-teach
   them — see the "Recap" section, ~7 short bullets, not a slide
   reproduction) and complete [Lab 4](../lab4/) first, since Parts 1–2
   assume you already know the Cruise Control system's *interface* (what
   it takes in, what it outputs) — not its internals.
2. Read the Context, Learning Objectives, and Recap — the Recap is a
   reminder of vocabulary already covered in the lecture (why architecture
   matters, the ISO/IEC/IEEE 42010 definition, architecture vs design, the
   four elements, quality attributes, requirements-driven architecture,
   and a one-paragraph pointer to the lecture's medical-monitoring
   example), not new teaching content — nothing to produce here.
3. **Part 1 (hands-on):** Activity 1A opens with a bullet list describing
   exactly how signals flow through the whole vehicle system (Driver →
   HMI → shared bus → Cruise Control ECU → actuator → vehicle → sensor,
   closing the loop; HMI status back to Driver) — the Cruise Control
   system is treated as a single "ECU" box, using only its already-known
   Lab 4 interface, not re-derived internals. **Draw the 11 connections
   listed** on the 9-box canvas (Driver/HMI, three sensors, the bus, the
   ECU, the actuator, the vehicle), then click **✓ Check** for an
   auto-graded (self-graded, client-side) count of found/missing
   connections. Explicitly caveated in `lab.md` as a Drawflow stand-in,
   not real SysML tool output.
4. **Part 2 (hands-on):** propose an Emergency Braking Controller +
   Obstacle/Distance Sensor extension — new component/interface table, an
   arbitration description (both new components join the system as
   participants on the same shared bus every existing component already
   uses — no special override wire; arbitration happens at the Powertrain
   Actuator, where both commands are actually consumed), two proposed EARS
   requirements (REQ-09/REQ-10, explicitly marked "proposed — not
   implemented in the shipped model"), a prose description of how it would
   extend Lab 4's scenario-CSV simulation approach, and (Activity 2D) an
   11-box, 14-connection canvas that re-draws Part 1's 11 connections plus
   3 new ones (`Obstacle→Bus`, `Bus→Emergency`, `Emergency→Bus`), also
   auto-graded. **No file under `src/lab4/` is created or modified.**
5. Read the Summary, then take the 10-question `#architecture-quiz`
   (self-authored — no instructor quiz file was supplied for this lab,
   unlike Lab 5's `Lab 5.pdf`), same `initQuiz()` scoring widget pattern as
   every other lab.
6. **Both exercise diagrams (Parts 1–2) are an interactive, auto-graded
   canvas, not pictures** — Drawflow (loaded from jsdelivr by
   `docs/lab6/index.html` — the first lab page in this repo to load it;
   chosen over React Flow because React Flow has no plain `<script>` CDN
   build and this repo has no bundler) places each fence's `nodes` on a
   canvas with zero connections; **✓ Check** diffs the student's drawn
   connections (by node key, not Drawflow's internal numeric ids — robust
   across reloads) against the fence's `expected` edge list; **↺ Reset**
   clears the canvas back to the unconnected starting layout, including
   zoom/pan. Each canvas also has zoom controls and a draggable minimap
   overview. The diagram layout/connections themselves persist only in the
   browser's own `localStorage` (`lab6-flow-<index>`) — but every
   **✓ Check** click also calls `window.recordQuizAttempt('lab6',
   'diagram-1'/'diagram-2', correctCount, total)`, the exact same function
   and Firestore `quizAttempts` collection the `#architecture-quiz` uses —
   a no-op if nobody is signed in, same as the quiz. The Recap section has
   no diagrams at all, by design — it
   points back at the lecture instead of reproducing its figures.

An earlier revision of this lab had a **third** part (and a Part 1 ahead
of the two above) that broke the Cruise Control system down into its
internal components (Controller/Regulator/Limiter) as a separate diagram
exercise. Per explicit feedback that this was too confusing, that part
was **removed entirely** — not fixed — since Lab 4 already builds and
explains that internal design; this lab treats it as a known black box
throughout. See `project_docs/changelog.md` for the full revision
sequence.

## Maintainer: comparing student work against reference

1. `src/lab2/solution/lab2_cruise_control_solution.py` is the instructor-only
   reference for Lab 2 — never expose it under `docs/`.
2. `src/lab3/solution/requirements.md` is the instructor-only reference
   answer set for Lab 3 — same rule.
3. For Lab 4, `src/lab4/starter/CruiseControl/` is the reference Scade One
   project/wrapper — populated, working files that double as both starter
   and reference (no separate `solution/`). For Lab 3, use
   **`src/lab3/solution/`**, not `src/lab3/starter/` — both hold the same
   Scade One project, but `starter/`'s `blocks.swan`/`test.swant` are
   flattened out of `assets/`, which breaks Scade One's file discovery
   (the project opens empty there). `solution/` has the correct `assets/`
   layout and is the one that actually works — see `.agents/scade-models.md`.

## Maintainer: generating a Python wrapper for a Scade One model

**Requires a local Scade One installation — cannot be run in this
environment (see `.agents/testing.md`).**
1. `pip install -r requirements.txt` (`ansys-scadeone-core`, pinned `==0.8.2`
   for Lab 3, unpinned for Lab 4 — document this inconsistency, don't
   silently pin it without maintainer confirmation).
2. Lab 3: `py -3 setup_wrapper.py`, run from **`src/lab3/solution/`** (not
   `starter/` — see above), regenerates `counter_wrapper/`,
   `limiter_wrapper/`. Lab 4: run `generate_python_wrapper.bat`
   (regenerates `cc_wrapper/`).
3. Run the corresponding test script: `test_counter.py`/`test_limiter.py`
   for Lab 3 (locally-runnable once wrappers exist); for Lab 4,
   `evaluate_cc_full_report.py` (scenario-CSV-driven, writes `results/summary.csv` +
   charts) or `evaluate_cc_quick_tester.py` (still present, a live demo printout, not an
   assertion-based check).

## Maintainer: publishing a changed lab

1. Edit `docs/labN/lab.md` (the actual published content).
2. If Lab 2, also update `src/lab2/starter/lab2_cruise_control_starter.py`
   AND the `STARTER_CODE` literal in `docs/lab2/index.html` together — they
   must stay identical (see `.agents/architecture.md`).
3. `cd docs && bundle exec jekyll build` (or `serve`) to preview locally
   before pushing.
4. Push to `main` — GitHub Pages republishes from `/docs` (inferred deploy
   mechanism, see `.agents/publishing.md`).

## Maintainer: adding a new lab

Inferred from the existing labs' shared shape — see `.agents/publishing.md`
→ "Adding a new lab". Lab 3 went through this twice in close succession:
first added as a standalone requirements lab (requiring the two existing
Scade One labs to renumber 3.1→4.1, 3.2→4.2 to make room ahead of them),
then — per explicit follow-up user direction — had Lab 4.1's entire Scade
One/Swan/Limiter/Counter content merged into it, retiring Lab 4.1 and
renumbering Lab 4.2 down to plain Lab 4. See `project_docs/changelog.md`'s
two newest entries for the full list of files each pass touched (portfolio
page, both labs' prerequisite text, Firebase `LAB_TITLES` maps in
`docs/admin/index.html`/`docs/account/index.html`, every `.agents/` and
`project_docs/` file that named the old paths).

Lab 6 (reading + hands-on written exercise, no `src/lab6/`) is a worked
example of this procedure done in full within one session: portfolio card
in `docs/index.html`, `lab6` added to both `LAB_TITLES` maps, this file,
`.agents/lab-map.md`, `.agents/architecture.md`, `.agents/domain.md`,
`.agents/verification.md`, `.agents/testing.md`,
`project_docs/labs/lab-6-architecture.md`, and
`project_docs/labs/portfolio-map.md` were all updated together — contrast
with Lab 5 (created earlier the same day), which still lacks its
`LAB_TITLES` entries and a `.agents/workflows.md` section as of this
writing.

## Rule: students never write to the course repository

Every lab's `lab.md` carries a `> **⚠️ Your work goes in your own
repository.** …` (or `**⚠️ Your own repository only.**`) blockquote,
right after the metadata bullet list (SCADE AI labs: after the intro). It
says the course repository (`alexp25/scade-labs`) is read-only course
material, and that every commit, push, branch, pull request, tag, issue or
release happens in a repository in the student's own GitHub account. The
wording is tailored: plain (Labs 1, 5, 6), with the Starter Code button
(Labs 2, 3, 4), the student's CM repository (M2 Labs 1–3; M2 Lab 3's 3G
step and hand-in also say "your own"), the student's fork (SCADE AI Labs
1–2). SCADE AI Lab 2 uses a **fork** (`<your-username>/scade-labs`, same
name so its later paths stay valid) for the computer → Raspberry Pi
transfer; it used to have students branch and push in the course
repository itself. A new lab must include the notice, and any instruction
that writes to GitHub must name the student's own repository.

## Learner: Module 2 · Lab 1 — configuration management plan

1. Prerequisites: Lab 3 requirements and the Lab 4 `CruiseControl/` project
   folder; Word (or any `.docx` editor).
2. Read the IEEE 828 Annex D outline table, work through Activities 1A–1D
   (identification, branching, versioning, baselining), download
   `CMP_template_CruiseControl.docx`, complete every red TODO and enrich the
   given content (1E), send it to the mentor with the upload form at the
   end of 1E (FormSubmit, or the **Email it instead** `mailto:` fallback),
   take `#cm-quiz` (1F).

## Learner: Module 2 · Lab 2 — configuration and change management on GitHub

Two sessions: 1–3 below are Lesson 1 (configuration), 4–5 are Lesson 2
(change management).

1. Prerequisites: the completed CMP from M2 Lab 1 (the page re-links the
   template `../lab1/CMP_template_CruiseControl.docx`), the Lab 4
   `CruiseControl/` folder; a GitHub account.
2. "Getting Started with Git" (skippable if already set up): install Git,
   set `user.name`/`user.email`/`init.defaultBranch main`, sign in to GitHub
   (Git Credential Manager on Windows, `gh auth login` elsewhere), read the
   four-places model and the command table, run the Step 6 practice in a
   throw-away `git-practice/` folder.
3. Create a public repo with `requirements/` (the requirements document,
   `.docx` or `.md`, with a revision history; `CruiseControl/requirements.txt`
   is the Python deps file, not this), the unchanged Lab 4 `CruiseControl/`
   folder, `verification/`, `docs/CMP_CruiseControl.docx` and a Scade-aware
   `.gitignore` (2A); tag `baseline/req-v1.0` on the requirements document,
   create `develop`, protect `main` (2B).
4. Change management on one change to REQ-07 (make it measurable): issue
   with impact analysis → `feature/REQ-07-…` → requirement rev 1.1 + `tc07`
   scenario → regression run → reviewed PR into `develop` →
   `baseline/req-v1.1` (2C); `release/1.0` + rebuild from controlled inputs
   + `verification/BUILD.md` (2D); PR `release/1.0 → main`, `v1.0.0`, GitHub
   Release with manifest and evidence, merge `main` back into `develop` (2E);
   change traceability chain in the README (2F); FCA/PCA audit table in the
   README (2G).
5. Paste the repo URL into the checker (Activity 2H), fix failures, re-check.

## Learner: Module 2 · Lab 3: verification, validation and coverage

1. Prerequisites: the Lab 4 `CruiseControl/` project with code generated
   (`CodeGenerationJob_CC` → `jobs/*/out/code/`), Scade One Student
   installed (for its bundled GCC/gcov), Python 3.
2. 3A: the M2 Lab 3 starter (`src/m2/lab3/starter/CruiseControl/`) is
   the Lab 4 project with `coverage/` and the predefined
   `CodeGenerationJob_CC` (`jobs/codegen_21687c2/.sjob`); students run the
   job in the IDE, then work in it, or copy `coverage/` into their own
   `CruiseControl/`. 3B: one
   step-by-step instrumented build + `gcov -b -c -g` with
   `python manual_gcov.py tools|build|run|report|clean` (prints each command;
   same on Windows/Linux/macOS). 3C: `python run_coverage.py` baseline. 3D: classify every gap in
   `coverage_analysis_template.md`. 3E: new requirement-based scenario CSVs
   in `CruiseControl/scenarios/`, re-run. 3F: failures coverage cannot show
   + MC/DC vector sets. 3G (optional): `--export-generated`, copy
   `ci/coverage.yml` to `.github/workflows/`, PR. 3H: `#vv-quiz`.
3. Hand-in: `coverage_analysis.md` + new scenarios (+ kit) committed to the
   M2 repository through a pull request.

## Maintainer: changing the Module 2 · Lab 3 coverage kit

1. Edit `src/m2/lab3/starter/CruiseControl/coverage/`.
2. Re-run the kit on a **copy** of the Lab 4 project (both the baseline and
   the `solution/scenarios` run, see `src/m2/lab3/README.md`) and update
   `docs/m2/lab3/lab.md` and `src/m2/lab3/solution/coverage_findings.md`
   if output, options or figures changed.

## Maintainer: regenerating the Module 2 · Lab 1 CMP documents

1. Edit content in `src/m2/lab1/tools/build_cmp_docs.py` (plain text = same
   in both documents; `R(reference, template)` = differs).
2. From the repo root: `python src/m2/lab1/tools/build_cmp_docs.py` (needs
   `python-docx`). It rewrites `docs/m2/lab1/CMP_template_CruiseControl.docx`
   and `src/m2/lab1/solution/CMP_CruiseControl_reference.docx`.
3. If CI paths / tag names / branch names change, update `docs/m2/lab1/lab.md`,
   `docs/m2/lab2/lab.md` and the checker rules in `docs/m2/lab2/repo-checker.js`
   together.

## Incomplete/partially documented workflows

- **Updating requirements/traceability**: Lab 2's process (edit lab.md's
  REQ/decision-table/matrix, keep the `req`/`tid` fields in the Python test
  tuples in sync) is inferable from its structure but not written down as a
  maintainer procedure anywhere. Lab 4's Requirements-panel workflow
  (Activity 7A) is described for students but the reference solution itself
  only partially followed it (see `.agents/verification.md`) — there is no
  maintainer note reconciling that gap.
- **Running the cruise-control car simulation end-to-end**: `Simulation.swan`
  wires `Car_design` + `CC_design` together (`node main`), but there is no
  documented command/script that runs this closed-loop simulation
  automatically outside the Scade One simulator UI — `evaluate_cc_quick_tester.py` only drives
  the standalone `cruise_control` wrapper, not the combined car+CC
  simulation.

## Learner SCADE AI Lab 3 Word-first workflow

Read the new Word handout under `src/SCADE_AI_labs/lab3/`. Build the
comparator and six-state supervisor in the Scade One graphical editor,
simulate the supplied traces, generate C and export its Python wrapper on
Windows. Transfer that export and job, set the actual codegen directory ID
in `raspberry_pi/config.py`, then build/check models and supervisor with
the new local builder. Run injected scenarios before the real WAV.
The existing Lab 2 Pi implementation must remain unchanged and is not a
runtime dependency. The handout and README list exact commands.

Word remains editable source for future Markdown conversion. The initial
`tools/build_handout.py` is reproducible, but must not overwrite subsequent
manual Word edits. No site or PowerPoint is part of this task. Details:
`project_docs/labs/scade-ai-lab-3-integration.md`.

### AI Lab 3 threshold configuration

Set `THRESHOLD` in the new lab's config.py, restart the application, and
connect supervisor.threshold to compare_models.threshold in the GUI.
Hold it through the terminal response/acknowledgment. After adding this
input, regenerate the supervisor C/wrapper and rebuild its library. Only
the supervisor export changes; existing NN artifacts remain usable.
The current Word handout preserves the user's edits and contains tracked
insertions/deletions for this update; the initial builder is not its
authoritative source after manual Word edits.

### AI Lab 3 source walkthrough expanded on 2026-12-20

Chapter 13 of the instructor-edited Word handout now explains each function
and method in the twelve maintained Python files, including nested helpers,
and the supplied generated supervisor proxy. Each file has an explicit
comparison with the Lab 2 single-model implementation. Follow the complete
request walkthrough to connect the worker, threshold snapshot, native tick
and acknowledgment. These are tracked Word insertions; no runtime behavior
changed. Do not regenerate the handout from the initial authoring script,
which intentionally remains unchanged after manual instructor revisions.

### AI Lab 3 final questions updated on 2026-12-21

The current instructor-edited chapter 19 contains seven retained questions
(numbers 1, 2, 3, 5, 6, 7 and 8). Each now has three English answer options,
with exactly one explicitly marked [Correct]. Preserve the instructor's
selection/numbering rather than restoring removed questions. This private
Word edit uses Track Changes and is not published to docs/.

### AI Lab 3 publication workflow from 2026-12-21

Read the public snapshot at docs/SCADE_AI_labs/lab3/ (lab.md plus shell and
assets/media). Update the Word authoring source first when requested, then
reconvert and review code fences, images, tables and the seven-question
practice quiz. Both representations must be deliberately synchronized.
The website now exists; the earlier Word-only/no-site statements describe
the initial delivery. Do not regenerate the manually edited Word document
from build_handout.py. See .agents/publishing.md for the current route.
