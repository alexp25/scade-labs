# Module 2 · Lab 3: Verification, Validation and Structural Coverage of Generated C Code

Lab ID `m2-lab3`, route `/m2/lab3/`, Module 2 Lesson 3 ("verification → CI/CD
→ automation"). Created 2026-12-15. Design rationale:
`.agents/decisions/0004-m2-lab3-coverage-of-generated-c.md`.

Students measure statement, branch and MC/DC coverage of the C code that
Scade One generates from the Lab 4 Cruise Control model. They use the
GCC 14 + gcov pair bundled with Scade One Student, drive it with the Lab 4
scenario CSVs, automate it with a Python script, explain every gap, close
gaps with requirement-based scenarios, see what coverage cannot find, and
optionally run the whole thing as a GitHub Actions gate.

## Sources

The instructor's lesson notes (given in the creation session, not a file):
Lesson 3 = verification → CI/CD → automation; Lab 3 = V&V + coverage on
generated C code (GCC gcov) using the test scenarios; verification =
specified requirements, validation = intended use; "which parts run, which
don't, and why — is there a missing requirement?"; Scade model coverage is
not in the Student edition; "figure out how to use Python to do that"; plus
the tool comparison table (gcov, LCOV, gcovr, llvm-cov, OpenCppCoverage).
The Lesson 3 deck ("Verification of Critical Software with Scade One") was added later the same day as `docs/courses/m2-lab3.pdf`. The lab links to it in three places: the actuator-interlock running example, the "same logical execution cycle" note in 3F, and regression testing with baselines in 3G.

## Files

| Path | Role | Published |
|---|---|---|
| `docs/m2/lab3/lab.md` | Lesson content (single source of truth) | yes |
| `docs/m2/lab3/index.html` | Shell copied from M2 Lab 2 + Lab 1's `initQuiz()` (retargeted to `#vv-quiz`); Course Slides button → `docs/courses/m2-lab3.pdf` | yes |
| `src/m2/lab3/starter/CruiseControl/` | Starter project: byte-identical copy of the git-tracked Lab 4 starter project plus `jobs/codegen_21687c2/.sjob` (job definition only) and `coverage/`, the kit: `cc_test_driver.c`, `manual_gcov.py`, `run_coverage.py`, `report_html.py`, `coverage_analysis_template.md`, `ci/coverage.yml`, `README.txt`, `.gitignore` | via the Starter Code button (GitHub) |
| `src/m2/lab3/solution/coverage_findings.md` | Instructor answer key | **no** |
| `src/m2/lab3/solution/scenarios/tc07–tc11` | Reference gap-closing scenarios | **no** |
| `src/m2/lab3/README.md` | Maintainer notes | no |

## Structure

| Part | Activity | Content |
|---|---|---|
| Recap | n/a | V vs V; requirements-based testing first; statement/branch/MC/DC on the real `brake > 10 \|\| accel > 10` guard; four gap classifications; tool table |
| 1 | 3A | Get the starter (kit in `CruiseControl/coverage/`, job `CodeGenerationJob_CC` predefined via `jobs/codegen_21687c2/.sjob`), run the job in the Scade One IDE, check the bundled GCC/gcov with `python manual_gcov.py tools` |
| 2 | 3B | One step-by-step run with `manual_gcov.py` (`build` / `run <csv>` / `report [file.c]` / `clean`, each printing the gcc/gcov command it runs; OS-independent): instrumented compile, driver, `gcov -b -c -g`, reading `.gcov`, accumulation of `.gcda` |
| 3 | 3C | `run_coverage.py` baseline: verification table, coverage per file, per-scenario contribution (unique items), gap worklist |
| 4 | 3D | Classify every gap. One worked example (limiter upper bound → missing REQ-08 test); the rest are guided questions only |
| 5 | 3E | New requirement-based scenarios (`expected` from requirements, never from output; derived requirements get IDs) |
| 5 | 3F | What coverage cannot show: tc06 (missing transition), REQ-02 over-speed (not implemented), weak-transition one-cycle delay; MC/DC vector sets |
| 6 | 3G (optional) | `--export-generated`, copy `ci/coverage.yml` to `.github/workflows/`, PR check, artifact; gate is red until failures are resolved |
| n/a | 3H | `#vv-quiz`, 10 self-authored questions, key `bcadcadbac`, recorded as `recordQuizAttempt('m2-lab3', 'vv-quiz', …)` |

## The kit (`run_coverage.py`)

- Discovery: Scade install (`--scade-install`, `SCADE_ONE_INSTALL`, or
  `C:\Program Files\Ansys Inc\v*\Scade One*\Scade One`); gcc
  (`--gcc` → bundled MinGW → PATH); gcov next to that gcc (`gcc`→`gcov` in
  the file name); generated code (`--codegen-dir` → newest
  `jobs/*/out/code` containing `cruise_control_CC_design.c` →
  `coverage/generated/`); `swan_config.h` (codegen dir → `--swan-include` →
  `<install>/resources/include` → `cc_wrapper/`).
- MC/DC is enabled when a probe compile with `-fcondition-coverage`
  succeeds (GCC 14+). Otherwise it reports "n/a".
- Outputs to `<CruiseControl>/results/coverage/` (already gitignored by
  M2 Lab 2's `.gitignore`): `coverage_summary.md`, `verification.csv`,
  `coverage_matrix.csv`, `gcov/*.gcov`, `html/` (built-in HTML report, always), optional `gcovr/` via `--gcovr`.
- Exit 0 = gates passed, 1 = checkpoint failed / threshold missed, 2 = setup.
- The driver supports an optional `reset` CSV column (calls
  `cruise_control_reset_CC_design()` before that cycle). Lab 4's
  `evaluate_cc_full_report.py` ignores the extra column.

## Grading model

Instructor-graded `coverage_analysis.md` (from the template) plus new
scenario CSVs, committed to the student's M2 repository via a pull request.
Grade the reasoning (classification + justification), not exact
percentages, which depend on each student's model. Quiz auto-graded. The
Activity 3G check is optional.

## Validation performed

See `.agents/testing.md` → "Module 2 · Lab 3". In short: the kit was run
end-to-end on Windows with the Scade-bundled GCC 14.1.0 and on Linux in
the `gcc:14` Docker image (GCC 14.4.0), with identical figures. The C
driver matches Lab 4's Python-wrapper results on all 30 checkpoints.
gcovr's HTML (then `--html`, now `--gcovr`) was verified with gcovr 8.9 (Linux only). The Activity 3B
`manual_gcov.py` steps were run on Windows and on Linux (same figures). The GitHub Actions workflow and the
page in a real browser were **not** run.
