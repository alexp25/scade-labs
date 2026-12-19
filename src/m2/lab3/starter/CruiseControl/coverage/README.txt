Module 2 Lab 3 -- coverage kit for the Cruise Control generated C code
======================================================================

This "coverage" folder is part of the Module 2 Lab 3 starter project (the Lab 4
CruiseControl project with this kit added). To use your own Lab 4 project
instead, copy this folder into your CruiseControl/ folder:

    CruiseControl/
    |-- CruiseControl.sproj, assets/, scenarios/, cc_wrapper/, ...
    |-- jobs/<codegen job>/out/code/      <- created by Scade One code generation
    `-- coverage/                         <- this folder
        |-- cc_test_driver.c              C test driver: replays one scenario CSV
        |-- manual_gcov.py                the gcov steps one at a time (Activity 3B)
        |-- run_coverage.py               build + run + verify + gcov + report
        |-- report_html.py                the HTML report (used by run_coverage.py)
        |-- coverage_analysis_template.md your hand-in, fill it in
        |-- ci/coverage.yml               optional GitHub Actions workflow (Activity 3G)
        `-- .gitignore                    ignores build/ and manual/

Then, from CruiseControl/coverage/ (on Windows, "py -3" works instead of "python"):

    python manual_gcov.py tools           which gcc/gcov/generated code was found?
    python manual_gcov.py build           Activity 3B, step by step: build,
    python manual_gcov.py run ../scenarios/tc01_cc_disabled_passthrough.csv
    python manual_gcov.py report          ... run one scenario, ask gcov
    python manual_gcov.py clean           ... delete the counters

    python run_coverage.py                everything, automated (Activity 3C)

It uses the GCC and gcov that ship INSIDE Scade One Student
(<install>/contrib/mingw64/bin) -- nothing else to install.
Only the Python standard library is needed.

Results go to CruiseControl/results/coverage/:
    html/index.html         the HTML report -- open it in a browser (overview,
                            annotated source per file, per-scenario view)
    coverage_summary.md     the report (verification + coverage + gap worklist)
    verification.csv        every expected_throttle checkpoint, PASS/FAIL
    coverage_matrix.csv     which scenario covers which line/branch/condition
    gcov/*.gcov             annotated generated sources

Useful options (python run_coverage.py --help for all):
    --scenarios ../scenarios/tc01_cc_disabled_passthrough.csv   only some scenarios
    --scade-install "C:\Program Files\Ansys Inc\v261\Scade One Student\Scade One"
    --codegen-dir <folder>         if the generated code is somewhere else
    --gcovr                        gcovr's HTML report too, for comparison (needs: pip install gcovr)
    --fail-under-branches 90       exit code 1 if branch coverage < 90 %
    --export-generated             copy generated code to coverage/generated/ (for CI)

Exit code: 0 all gates passed, 1 a checkpoint failed or a threshold was
missed, 2 setup problem (no compiler / no generated code / ...).
