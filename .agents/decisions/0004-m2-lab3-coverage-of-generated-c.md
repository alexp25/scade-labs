# ADR 0004: M2 Lab 3 measures structural coverage on the generated C code, with the GCC bundled in Scade One, orchestrated by a stdlib-only Python script

**Date:** 2026-12-15 (Module 2 · Lab 3 creation session).

## Context

Lesson 3 of Module 2 (verification → CI/CD → automation) needs a lab on
verification vs validation and structural coverage ("have I tested
enough?"). Scade One's own **model coverage is not available in the
Student edition**, which is the edition students have. The instructor
asked for coverage at **C level** on the generated code, using the Lab 4
test scenarios, ideally driven from Python.

Findings that shaped the decision:

- Scade One Student v261 ships a MinGW-w64 toolchain at
  `<install>/contrib/mingw64/bin/` containing **`gcc.exe` 14.1.0 and the
  matching `gcov.exe`**. GCC 14 is the first GCC with
  `-fcondition-coverage` / `gcov --conditions` (masking MC/DC). So every
  student already has statement, branch and MC/DC coverage tooling, with
  nothing to install.
- `swan_config.h` (needed to compile generated code) is at
  `<install>/resources/include/` and also in Lab 4's `cc_wrapper/`.
- The generated code lives in `CruiseControl/jobs/codegen_<id>/out/code/`,
  which is gitignored (and listed as "not a CI" in M2 Lab 1's CMP).
- The shipped Lab 4 model has defects that make a strong lesson: no
  `cc_enabled → cc_disabled` transition (tc06 fails), no `v_speed > 130`
  check for REQ-02, and an `accel > 10.0` guard traced to REQ-02 that no
  scenario reaches.

## Decisions

1. **Coverage on the generated C, not the model.** Compile the generated
   files with `--coverage -fcondition-coverage`; link with a small
   hand-written **C test driver** (`cc_test_driver.c`) compiled *without*
   instrumentation, which replays one Lab 4 scenario CSV per process.
   A C driver rather than ctypes on an instrumented DLL: simpler, no
   DLL-unload timing for `.gcda` writes, identical on Windows and Linux.
2. **Python orchestrates, gcov measures.** `run_coverage.py` is
   standard-library only (students already have Python from Labs 3–4;
   no pip access is assumed). It parses `gcov --json-format --stdout`
   (GCC ≥ 9), runs gcov once per scenario (who covers what) and once for
   all scenarios (totals; MC/DC independence pairs can span tests, so
   per-scenario results are not unioned for the totals). The HTML report
   is built in (`report_html.py`, stdlib, always written to
   `results/coverage/html/`): gcovr needs pip (it could not even be installed
   on the maintainer's Windows machine) and knows nothing about scenarios or
   requirements. gcovr stays optional (`--gcovr`, writes `gcovr/`) for
   comparison; LCOV/llvm-cov are only described in the lab.
3. **Verification and coverage in one run.** The script also checks every
   `expected_throttle` checkpoint (same 1e-3 tolerance as Lab 4), so the
   lab can contrast "covered" with "verified", and its exit code is a CI
   gate (`--fail-under-*`).
4. **Kit shipped in an M2 Lab 3 starter project.** *(Amended the same
   day. Originally `src/m2/lab3/starter/coverage/` was packed into a
   generated `docs/m2/lab3/coverage_kit.zip` by `src/m2/lab3/tools/
   build_kit_zip.py`. The maintainer asked for the kit to be in a starter
   project, and no student had downloaded the repository yet, so the zip and
   its packer were removed. A short-lived variant put the kit inside
   `src/lab4/starter/`; the maintainer rejected it: Lab 4 stays unchanged.)*
   `src/m2/lab3/starter/CruiseControl/` is a byte-identical copy of the
   git-tracked files of `src/lab4/starter/CruiseControl/` plus `coverage/`
   (the only copy of the kit). The M2 Lab 3 page links to it with a Starter
   Code button. The copy must be refreshed if the Lab 4 starter changes. No
   generated Scade code is added; the only file under `jobs/` is the job
   definition `jobs/codegen_21687c2/.sjob` (un-ignored for this starter
   only), so `CodeGenerationJob_CC` exists when the project is opened.
   Students run it in the IDE (no command-line code generation in the
   Student edition).
5. **CI in the student's repo, not this repo.** `ci/coverage.yml` is a
   GitHub Actions workflow students copy into their M2 Lab 2 repository.
   Because `jobs/` is not committed, `--export-generated` copies the
   generated code to `coverage/generated/`, committed as a *generated* CI.
   This repository itself still has no `.github/workflows/`.
6. *(Superseded the same day: the maintainer added `docs/courses/m2-lab3.pdf` and the page now has the standard Course Slides button.)* **No Lesson 3 slide deck yet**, so the page has no Course Slides button
   (deviation from ADR 0003's "each M2 lab has slides"). Add the
   `course-slides-slot` + script and `docs/courses/m2-lab3.pdf` when the
   deck is supplied.

## Consequences

- The lab depends on the generated function/struct names of the Lab 4
  model (`cruise_control_CC_design`, `outC_cruise_control_CC_design`, its
  `init`/`reset`). If the Lab 4 node interface changes, update
  `src/m2/lab3/starter/CruiseControl/coverage/cc_test_driver.c` (and refresh
  the copied project) and re-check `lab.md`.
- Coverage figures depend on the generator version and on each student's
  model. The lab grades reasoning, not exact numbers.
- Nothing in the lab is a certification claim; MC/DC/DO-178C/ISO 26262 are
  context only.
