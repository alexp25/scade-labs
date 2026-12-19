# Module 2 · Lab 3: Verification, Validation and Coverage (maintainer files)

Published lab: `docs/m2/lab3/` (`lab.md`, `index.html`).
Decision record: `.agents/decisions/0004-m2-lab3-coverage-of-generated-c.md`.

| Path | What it is | Published? |
|---|---|---|
| `starter/CruiseControl/` | Student starter: a byte-identical copy of the git-tracked files of `src/lab4/starter/CruiseControl/`, plus `coverage/`, the kit: `cc_test_driver.c`, `manual_gcov.py`, `run_coverage.py`, `report_html.py`, `coverage_analysis_template.md`, `ci/coverage.yml`, `README.txt`, `.gitignore`. Only copy of the kit. Also ships `jobs/codegen_21687c2/.sjob` (the `CodeGenerationJob_CC` definition; un-ignored in the root `.gitignore`, its output stays ignored). Refresh the copied project if the Lab 4 starter changes | Via the Starter Code button on the page |
| `solution/coverage_findings.md` | Instructor answer key: baseline figures, gap classification, MC/DC sets, failures coverage cannot show | **No — never copy into `docs/`** |
| `solution/scenarios/tc07…tc11*.csv` | Reference gap-closing scenarios (tc11 is *expected* to fail: REQ-02 is not implemented in the shipped model) | **No** |

## After changing anything in `starter/CruiseControl/coverage/`

Check that `docs/m2/lab3/lab.md` (Activities 3A–3G quote file names,
options and output) still matches.

## Re-running the reference analysis

Needs the Lab 4 project with code generated (`jobs/` is gitignored, so it
exists only on a machine where Scade One ran `CodeGenerationJob_CC`) and a
GCC + gcov pair (Scade One Student ships one). Never run the kit inside
`src/`: it writes `coverage/build/`, `coverage/manual/` and
`results/coverage/`. Work on a copy (the kit comes with it):

```
cp -r src/m2/lab3/starter/CruiseControl <tmp>/CruiseControl
cd <tmp>/CruiseControl/coverage
python run_coverage.py                                                 # baseline tc01–tc06
python run_coverage.py --scenarios ../scenarios <repo>/src/m2/lab3/solution/scenarios   # reference closure
```

Expected figures are in `solution/coverage_findings.md`.
