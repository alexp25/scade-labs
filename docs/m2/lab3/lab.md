# Module 2 · Lab 3: Verification, Validation and Structural Coverage of Generated C Code

- **Course:** Advanced Critical Software Engineering (Module 2)
- **Lesson:** 3 (Verification of Critical Software with Scade One)
- **Duration:** 2 hours
- **Tools:** Scade One Student (its code generator **and the GCC + gcov compiler it ships with**), Python 3 (standard library only), a text editor. GitHub for the optional Activity 3G.
- **Work mode:** Individual
- **Prerequisites:** [Lab 3](../../lab3/) (the Cruise Control requirements REQ-01, 02, 04, 07, 08), [Lab 4](../../lab4/) (the Cruise Control Scade One project, its scenario CSVs and its code generation job). For Activity 3G, your repository from [Module 2 · Lab 2](../lab2/). Have seen the Module 2 Lesson 3 slides. You can open them at any time with the **Course Slides** button above.

> **⚠️ Your own repository only.** The **Starter Code** button opens this course's GitHub repository (`alexp25/scade-labs`). It is read-only course material: download the starter from it, and never commit, push, create branches or open pull requests in it. Activity 3G and the hand-in use **your own** Module 2 repository, the one you created in your own GitHub account in [Module 2 · Lab 2](../lab2/).

---

# Context

In Lab 4 you ran six scenarios (`tc01` … `tc06`) against the Cruise Control model and got a PASS/FAIL report. That tells you whether the checked outputs were right. It does not tell you whether **six scenarios are enough**:

- Which parts of the software did the scenarios actually *run*, and which parts did they never touch?
- For each part never touched: is a **test** missing, is a **requirement** missing, or is that code never meant to run?

**Structural coverage analysis** answers those questions. You compile the code with instrumentation, replay the requirement-based tests, and the compiler's runtime counts how often every statement, branch and condition was exercised. Anything with a count of zero must be explained.

Scade One can measure coverage on the **model** itself, but model coverage is **not available in the Student edition**. So this lab works one level lower, on the **C code that Scade One generates** from your model. This is the code that would actually run in the car. You use **GCC's `gcov`**, which already ships inside Scade One Student, drive it with your Lab 4 scenarios, and automate the whole thing with a Python script that can also run in CI.

---

# Learning Objectives

By the end of this lab you will be able to:

- Tell **verification** (does the software meet its *specified requirements*?) from **validation** (does it fulfil its *intended use*?) and classify a finding as one or the other.
- Measure **statement**, **branch** and **MC/DC** coverage of generated C code with GCC/gcov, by hand and then automatically from Python.
- Analyse every coverage gap and decide whether it is a **missing test**, a **missing requirement**, or **unreachable/defensive code** that must be justified.
- Close gaps with new **requirement-based** scenarios, without writing tests "for the coverage".
- Explain what coverage **cannot** show, and why 100 % coverage does not mean the software is correct.
- Run verification and coverage as an automated gate (CI).

---

# Recap: V&V and Structural Coverage

A reminder of the lecture vocabulary. It does not replace the lecture. The lecture's running example is an actuator safety interlock. Here the same ideas are applied to the Cruise Control.

- **Verification:** *"Are we building the product right?"* Evidence that the software meets its **specified requirements**: reviews, analyses, and tests with expected results taken from the requirements.
- **Validation:** *"Are we building the right product?"* Evidence that the specified behaviour fits the **intended use**, i.e. what the driver actually needs. A model can pass every verification test and still fail validation if the requirement itself is wrong.
- **Requirements-based testing comes first.** Tests are written *from the requirements*. Coverage is then measured on those tests. It is a measure of **how complete the testing is**, not a way to invent tests. A test written only "to hit line 42", with its expected value copied from the program's output, verifies nothing.
- **Coverage asks:** *have I tested enough?* Every piece of code that never ran is a question you have to answer.

## Coverage criteria

Take the guard that suspends the cruise control in the generated code:

```c
outC->mem3 = brake > swan_lit_float32(10.0) || accel > swan_lit_float32(10.0);
```

| Criterion | Satisfied when | Tests needed for this guard |
|---|---|---|
| **Statement** (line) coverage | every statement has executed at least once | 1: any cycle in `cc_active` |
| **Branch** (decision) coverage | every decision has been both true and false | 2: e.g. braking / not braking |
| **MC/DC** (modified condition/decision coverage) | every decision outcome **and** every condition has been shown to change the decision *on its own* | 3 (n + 1 for n conditions): (F, F) → F; (T, F) → T shows `brake`; (F, T) → T shows `accel` |

MC/DC is the criterion that aviation's DO-178C asks for at its most critical software level, and ISO 26262 recommends it for the highest automotive integrity levels. In this course those standards are only context. This lab does not make the project compliant with any of them.

At C level, `||` and `&&` are **short-circuit** operators. GCC therefore counts *branches* for each condition, not only for each `if`. That is why `gcov` reports more branches than you can see `if` statements.

## What an uncovered piece of code can mean

| Classification | Meaning | What you do |
|---|---|---|
| **Missing test** | A requirement covers this behaviour, but no scenario exercises it | Write a scenario from the requirement |
| **Missing / unclear requirement** | The code does something that **no** requirement asks for, or the requirement is ambiguous | Write or clarify the (derived) requirement, then test it |
| **Unreachable / defensive code** | No input can ever reach it (e.g. a `default:` on a 2-value enum) | Justify it in writing. Do not fake a test |
| **Deactivated code** | Reachable, but not used in this configuration | Justify it, or remove it from the configuration |

## Tools for C coverage

| Tool | Statement/Line | Branch | MC/DC | Best use |
|---|---|---|---|---|
| **GCC gcov** | ✅ | ✅ | ⚠️ GCC 14+ only (`-fcondition-coverage`). **Scade One Student ships GCC 14.1**, so you have it | Basic C coverage (**used in this lab**) |
| LCOV | ✅ | ✅ | ❌ mainly reporting over gcov-style data | Nice HTML reports |
| gcovr | ✅ | ✅ | ⚠️ depends on the compiler's coverage data | CI, XML/HTML reports (optional `--gcovr` in this lab, to compare with the built-in HTML report) |
| LLVM llvm-cov | ✅ | ✅ | ⚠️ compiler/version dependent | Clang-based projects |
| OpenCppCoverage | ✅ | ❌ line coverage only | ❌ | Mainly Windows C/C++ |

---

# Part 1: Setup

## Activity 3A: Get the starter and generate the code

**1. Get the starter project.** The **Starter Code** button above opens this lab's starter: the Lab 4 `CruiseControl/` project with the coverage kit added in `coverage/`. Work in it, or copy its `coverage/` folder into your own Lab 4 `CruiseControl/` folder. Either way, you get:

```text
CruiseControl/
├── CruiseControl.sproj, assets/, scenarios/, cc_wrapper/, ...
├── jobs/codegen_<id>/out/code/          ← generated C (step 2)
└── coverage/                            ← the kit
    ├── cc_test_driver.c                 C test driver: replays ONE scenario CSV through the generated code
    ├── manual_gcov.py                   the gcov steps one at a time (Activity 3B)
    ├── run_coverage.py                  Python automation: build → run → verify → gcov → report
    ├── report_html.py                   the HTML report that run_coverage.py writes
    ├── coverage_analysis_template.md    your hand-in
    ├── ci/coverage.yml                  GitHub Actions workflow (Activity 3G)
    ├── README.txt, .gitignore
```

**2. Generate the C code.** Open `CruiseControl/CruiseControl.sproj` in Scade One. The starter already defines the code generation job **`CodeGenerationJob_CC`** (root `CC_design::cruise_control`), the same one you created in Lab 4 Activity 6A. If you use your own Lab 4 project, use the job you created there. **Run** the job (▶). Code generation runs only from the Scade One IDE: the Student edition has no command-line code generator, and `generate_python_wrapper.bat` does **not** generate code (it only wraps code that already exists, and you do not need it in this lab). The generated C files appear in:

```text
CruiseControl/jobs/codegen_<id>/out/code/
    cruise_control_CC_design.c / .h    the state machine (cc_disabled / cc_enabled → cc_active / cc_standby)
    regulator_CC_design.c / .h         the PI regulator
    limiter_CC_design.c / .h           the limiter used twice inside the regulator
    swan_types.h, swan_consts.*, swan_sensors.h, swan_types.c
```

Open `cruise_control_CC_design.c` and find the two `switch` statements and the transition guards from Lab 4's state table. **Do not edit generated files.** They are regenerated from the model.

**3. Find the compiler.** Scade One Student includes a MinGW-w64 GCC and its gcov, in `<install>/contrib/mingw64/bin/`. The kit's scripts find them on their own. Check what they found, from `CruiseControl/coverage/` (use `py -3` instead of `python` if that is how Python starts on your Windows machine):

```text
python manual_gcov.py tools
```

You should see `gcc … 14.1.0`, `gcov … 14.1.0` and the folder of your generated code. If the install is somewhere unusual, add `--scade-install "<folder containing contrib/ and resources/>"`. On Linux or macOS, use `--gcc gcc-14` (any GCC 14 or newer).

**4. Read the driver.** Open `cc_test_driver.c`. It calls `cruise_control_init_CC_design()` once, then calls `cruise_control_CC_design()` once per CSV row with the inputs `on, v_speed, brake, accel, res, set_point`, and prints `cycle,throttle`. That is the same thing Lab 4's Python wrapper did through the DLL. The driver also supports an optional **`reset`** column. When it is `True`, the driver calls `cruise_control_reset_CC_design()` before that cycle.

---

# Part 2: Coverage by Hand

## Activity 3B: One manual gcov run

Do this once step by step, so that you know what the script in Part 3 automates. `manual_gcov.py` runs **one gcov step per command**. Before running each compiler or gcov command, it **prints** it exactly as you would type it, so read the `$ …` lines. Python handles the differences between Windows, Linux and macOS (paths, `.exe`, the `PATH` that MinGW needs). The commands themselves are the same everywhere. From `CruiseControl/coverage/`:

```text
python manual_gcov.py build
python manual_gcov.py run ../scenarios/tc01_cc_disabled_passthrough.csv
python manual_gcov.py report
```

What each step runs (all files go to `coverage/manual/`):

| Step | Command it prints | What it produces |
|---|---|---|
| `build` | `gcc -std=c99 -O0 -g -I <code> -I <swan_config.h dir> --coverage -fcondition-coverage -c <code>/cruise_control_CC_design.c -o cruise_control_CC_design.o` (and the same for `regulator_…` and `limiter_…`) | `.o` files, plus a `.gcno` for each: the "map" of the code (lines, branches, conditions) |
| | `gcc … -c cc_test_driver.c -o cc_test_driver.o`, **without** `--coverage` | the test driver, not instrumented |
| | `gcc --coverage cc_test_driver.o cruise_control_CC_design.o … -o driver` | the test program, linked with gcov's runtime |
| `run <csv>` | `driver <csv>` | the `cycle,throttle` lines; at exit, the counters go to the `*.gcda` files |
| `report [file.c]` | `gcov -b -c -g -o . <code>/cruise_control_CC_design.c`<br>(`-b` branches, `-c` counts, `-g` MC/DC conditions, `-o` where the `.gcno`/`.gcda` are) | a summary, and `cruise_control_CC_design.c.gcov` |
| `clean` | *(deletes the `*.gcda` files)* | the counters start again from zero |

`report` prints the summary and writes `manual/cruise_control_CC_design.c.gcov`, an annotated copy of the source:

```output
       12:   19:  switch (outC->mem2) {          ← executed 12 times
branch  0 taken 0                                ← a switch case never taken
    #####:   20:    case SSM_st_cc_enabled_SSM1 : ← ##### = NEVER executed
    #####:   39:          outC->mem3 = res && brake < swan_lit_float32(10.0);
condition outcomes covered 0/4                   ← MC/DC: no condition shown independent
condition  0 not covered (true false)
        -:   67:          /* this default branch is unreachable */   ← "-" = not executable
```

**Answer in your template (section 1, or as notes):**

1. With `tc01` alone, what percentage of the lines of `cruise_control_CC_design.c` were executed? Which **state** of the automaton was never entered, and why? Look at the `on` column of `tc01`.
2. Why is `cc_test_driver.c` compiled **without** `--coverage`?
3. Now run `python manual_gcov.py run ../scenarios/tc03_brake_suspends.csv` **without** `clean`, then `python manual_gcov.py report` again. What happened to the line percentage and to the counts? (They **accumulate** over runs until you delete the `.gcda` files.) Run `clean`, `run` tc01 and `report` once more to check.
4. `report` looks at one file at a time. With only tc01's counters, run `python manual_gcov.py report limiter_CC_design.c`. Why is the limiter at 0%? Then `run` tc03 again and repeat the report. Which line of `manual/limiter_CC_design.c.gcov` is still `#####`? You will come back to it in Activity 3D.

> **Why gcov must match gcc:** the `.gcno`/`.gcda` formats change between GCC versions. Always use the `gcov` that comes with the compiler that built the code. Here that is the pair inside Scade One.

---

# Part 3: Automating It with Python

## Activity 3C: Baseline run with the Lab 4 scenarios

Doing this by hand for every scenario, every model change and every review is slow and error-prone. **Automation** makes it repeatable. `run_coverage.py` performs exactly the steps of Activity 3B and adds the analysis:

1. finds the Scade One GCC/gcov, the newest generated code under `jobs/`, and `swan_config.h`;
2. compiles the generated code with `--coverage -fcondition-coverage` and the driver without it;
3. **verification:** replays every CSV in `../scenarios/` and compares every `expected_throttle` checkpoint (tolerance 0.001, as in Lab 4);
4. **coverage:** runs `gcov --json-format` *once per scenario*, so it knows which scenario covers what, and once for all scenarios together, then parses the JSON in Python;
5. writes the reports and returns an exit code that CI can use.

```text
cd CruiseControl/coverage
python run_coverage.py
```

```output
==========================================================================
  VERIFICATION (requirements-based checkpoints)
==========================================================================
  tc01_cc_disabled_passthrough                  12 cycles   12 checks  PASS
  tc02_cc_active_regulates                      14 cycles    0 checks  no checkpoints
  ...
==========================================================================
  STRUCTURAL COVERAGE (all scenarios together)
==========================================================================
  statements         .. / ..     ..%
  branches           .. / ..     ..%
  MC/DC outcomes     .. / ..     ..%
  functions          .. / ..     ..%
```

Open **`CruiseControl/results/coverage/html/index.html`** in your browser. It is the HTML report: the same content as `coverage_summary.md` (next to it), with coverage bars and links into the code:

| Section | What it tells you |
|---|---|
| 1. Verification | per scenario: checkpoints passed/failed, requirements traced |
| 2. Structural coverage | statements / branches / MC/DC / functions, per generated file |
| 3. What each scenario covers on its own | coverage of each scenario alone, and how many items **only** that scenario covers |
| 4. Gap worklist | every statement, branch, MC/DC outcome and function that **no** scenario covered, with the source line and a hint. Click a row to jump to that line |

Click a file name to open its **annotated source**:

- line colours: **green** covered, **amber** executed but a branch or MC/DC outcome is missing, **red** (`#####`) never executed;
- the **count** column says how many times the line ran;
- markers such as **`B 3/4`** (branches taken) and **`C 3/4`** (MC/DC condition outcomes shown independent). Hover over a marker to see *which* branch or condition is missing;
- the right column lists the scenarios that execute the line on their own;
- the **Scenario** list at the top shows what **one** scenario covers on its own (statements only).

`coverage_matrix.csv` (item × scenario) and `gcov/*.gcov` (gcov's own annotated sources, the format you met in 3B) hold the raw data behind it.

**Answer in your template (section 1):**

1. Record the baseline figures.
2. Which scenarios have **0 unique items**? Should you delete them? Look at *what they verify* before you answer.
3. `tc02` and `tc05` have **no checkpoints**. They make the regulator and the resume path *execute*. What do they *verify*?
4. Some checkpoints fail. Note them: you will come back to them in Part 5.

---

# Part 4: Gap Analysis

## Activity 3D: Explain every gap

For **every** row of the gap worklist, find out *why* no scenario reached it and classify it with the table from the recap. Use the Lab 4 state table, the scenario CSVs, your Lab 3 requirements, and the annotated source pages of the HTML report (or `gcov/*.gcov`). Fill section 2 of the template.

**Worked example: `limiter_CC_design.c`, `if (input >= upper_limit)` never true.**

- *What does the code do?* The limiter clamps a value to `[lower_limit, upper_limit]`. The regulator uses it twice: on the output (`[0, 100]`) and on its integrator (`[-100, 100]`).
- *Why never true?* Look at the scenarios: every one has `set_point = 0.000`. The regulator demand is therefore never above 100. Only the **lower** bounds are ever hit.
- *Which requirement?* **REQ-08:** the throttle shall remain within `[0, max_throttle]`. The requirement has **two** bounds, and the test set only ever verified one of them.
- *Classification:* **missing test.**
- *Action:* a scenario with `set_point` far above `v_speed` (e.g. 120 vs 20), with `expected_throttle = 100` once the CC is active, traced to REQ-08.

**Now do the others yourself.** Questions to guide you:

- For each **MC/DC** gap: which condition is never shown to change the decision on its own, and in which direction? What would the driver have to do for that to happen? Does any of your requirements say what *should* happen then?
- Find the requirement that Lab 4 traced each transition guard to. Re-read that requirement: does the guard implement what it *says*? Compare the values that appear in the guard with the values that appear in the scenarios.
- A **function** never called: who calls it in real use? (Hint: what did `cc.reset()` do in Lab 4's script?) Which requirement describes that behaviour?
- A **`default:`** that is never reached: what values can the `switch` variable take? Read the comment the code generator put there.

---

# Part 5: Closing the Gaps, and What Coverage Cannot See

## Activity 3E: New requirement-based scenarios

For every gap classified *missing test* or *missing requirement*, write a new scenario CSV in `CruiseControl/scenarios/` (`tc07_….csv`, `tc08_….csv`, …; continue from the next free number if you already added `tc07` in Module 2 · Lab 2), using the same columns as Lab 4 (add a `reset` column only if you need it). Rules:

1. **Expected values come from the requirement, never from the program's output.** If the requirement does not let you derive an expected value, that is a finding. Write or clarify the requirement first (EARS, as in Lab 3) and give it an ID (e.g. `REQ-DER-01` for a *derived* requirement).
2. Tag every checkpoint with the requirement ID in the `req` column, so the traceability you built in Labs 3 and 4 extends to the new tests.
3. Re-run `python run_coverage.py` after each new scenario and watch the gap list shrink.

Fill sections 3 and 4 of the template. For every gap you **cannot** and **should not** close, write the justification.

> **Your Lab 4 tools still work:** `evaluate_cc_full_report.py` reads the same `scenarios/` folder, so the new CSVs also produce Lab 4-style plots.

## Activity 3F: What coverage cannot tell you

You should now have very high coverage, and still some **failing checkpoints**. Look at each one.

1. **`tc06_cc_off`** (REQ-01, switching the CC off): which transition of Lab 4's state table should handle it? Find it in the generated code. Why does the coverage report show **no gap** for it?
2. Write a scenario for **REQ-02** ("IF vehicle speed exceeds 130 km/h, THEN the CC shall deactivate"). **Predict** the result before you run it. Then search the generated code for any comparison involving `v_speed`.
3. **`tc03`/`tc04`, cycle 7:** every line involved *was* executed, yet the checkpoint fails. Look at the throttle on cycle 7 and on cycle 8. Swan has **weak** transitions (`until`: the state body runs first, then the transition fires) and **strong** ones (`unless`: the transition fires first). Which kind does `CC_design.swan` use? The lecture's interlock requirements state explicitly that each one *applies within the same logical execution cycle*. Do REQ-02/REQ-04 say anything about timing? Is a one-cycle delay acceptable for a driver who presses the brake? Is that a verification question or a validation question?
4. **MC/DC sets:** for `brake > 10.0 || accel > 10.0` and `res && brake < 10.0`, list the minimal set of condition vectors and the scenario/cycle that supplies each one (template section 6).

> **The key lesson:** coverage measures the code that **exists**. It cannot point at code that is **missing**, at a requirement that was **never implemented**, or at outputs that are **never checked**. Only requirement-based tests with expected values (verification) and a critical look at the requirements themselves (validation) can catch those.

Complete template section 5 (failures coverage could not show) and section 7 (verification vs validation).

---

# Part 6: Automation in CI (optional)

## Activity 3G: Make it a gate on every push

The last step of the lesson: **verification → CI/CD → automation**. It is the lecture's *regression testing with controlled baselines*: re-run the impacted tests after every change, and keep the evidence with the configuration that produced it. The same script runs on a GitHub-hosted Linux machine for every push and pull request. That machine has no Scade One and no `jobs/` folder, because your CMP keeps `jobs/` out of the repository. So:

1. Export the generated code once, after code generation:

    ```text
    python run_coverage.py --export-generated
    ```

    This copies the generated `.c/.h` and `swan_config.h` into `coverage/generated/`. Commit it as a **generated configuration item** (Module 2 Lab 1): never edited by hand, re-exported every time the model changes.
2. Copy `coverage/ci/coverage.yml` to **`.github/workflows/coverage.yml`** at the root of **your own** Module 2 repository (the one in your GitHub account with `CruiseControl/` at its root, never the course repository).
3. Commit the workflow, the kit, your new scenarios and `coverage_analysis.md` on a branch, as your CMP says, and open a pull request.
4. In the pull request's **Checks** tab, open the `coverage` run. Download the `coverage-report` artifact and open `html/index.html` in it.

The workflow fails if **a checkpoint fails** or coverage drops below `--fail-under-statements 90` / `--fail-under-branches 90`. With the failures from Activity 3F still in the model, **the check is red, and it should be.** The gate turns green only when the model is fixed and re-exported, or when a failure is resolved through change control. Think about which of the two is appropriate for each failure.

*Not compulsory:* add `--fail-under-mcdc 100` and see what happens. Which justified gaps would you need a formal exclusion mechanism for?

---

# Activity 3H: Quiz

<style>
  #vv-quiz { margin-top: 1rem; }
  .quiz-q { margin-bottom: 1.1rem; padding: 1.15rem 1.25rem; background: var(--white); border: 1px solid var(--border); border-radius: 8px; }
  .quiz-q strong { display: block; margin-bottom: .7rem; color: var(--navy); font-size: .97rem; }
  .quiz-option { display: flex; align-items: flex-start; gap: .55rem; padding: .42rem .55rem; border-radius: 5px; cursor: pointer; transition: background .13s; user-select: none; font-size: .92rem; }
  .quiz-option:hover { background: var(--ice); }
  .quiz-option input { margin-top: .22rem; flex-shrink: 0; accent-color: var(--blue); }
  .quiz-option.correct { background: #E8F5E9; color: #1B5E20; font-weight: 600; border-radius: 5px; }
  .quiz-option.wrong   { background: #FFEBEE; color: #B71C1C; text-decoration: line-through; border-radius: 5px; }
  .quiz-option.reveal  { background: #FFF8E1; color: #BF360C; font-weight: 600; border-radius: 5px; }
  #quiz-submit { margin-top: .75rem; padding: .55rem 1.5rem; background: var(--blue); color: var(--white); border: none; border-radius: 6px; font-size: .9rem; font-weight: 600; cursor: pointer; transition: background .15s; }
  #quiz-submit:hover:not(:disabled) { background: var(--sky); }
  #quiz-submit:disabled { opacity: .45; cursor: default; }
  #quiz-score { display: inline-block; margin-left: 1rem; font-size: 1rem; font-weight: 700; vertical-align: middle; }
  #quiz-reset { display: none; margin-left: .75rem; padding: .55rem 1.1rem; background: transparent; color: var(--muted); border: 1px solid var(--border); border-radius: 6px; font-size: .88rem; cursor: pointer; transition: color .15s, border-color .15s; vertical-align: middle; }
  #quiz-reset:hover { color: var(--blue); border-color: var(--sky); }
</style>

<div id="vv-quiz">
  <div class="quiz-q" data-correct="b">
    <strong>Q1: A test shows that the throttle mirrors the accelerator while the CC is disabled, exactly as REQ-01 states. What kind of evidence is this?</strong>
    <label class="quiz-option"><input type="radio" name="q1" value="a"><span>Validation: it shows the product is right for the driver</span></label>
    <label class="quiz-option"><input type="radio" name="q1" value="b"><span>Verification: it shows the software meets a specified requirement</span></label>
    <label class="quiz-option"><input type="radio" name="q1" value="c"><span>Structural coverage</span></label>
    <label class="quiz-option"><input type="radio" name="q1" value="d"><span>Configuration audit</span></label>
  </div>
  <div class="quiz-q" data-correct="c">
    <strong>Q2: In <code>if (x) { y = 1; }</code>, <code>x</code> is true in every test. What do you get?</strong>
    <label class="quiz-option"><input type="radio" name="q2" value="a"><span>100 % statement and 100 % branch coverage</span></label>
    <label class="quiz-option"><input type="radio" name="q2" value="b"><span>50 % statement and 50 % branch coverage</span></label>
    <label class="quiz-option"><input type="radio" name="q2" value="c"><span>100 % statement coverage, but only 50 % branch coverage</span></label>
    <label class="quiz-option"><input type="radio" name="q2" value="d"><span>100 % MC/DC</span></label>
  </div>
  <div class="quiz-q" data-correct="a">
    <strong>Q3: What is the minimum number of test vectors that achieves MC/DC for <code>brake &gt; 10 || accel &gt; 10</code>?</strong>
    <label class="quiz-option"><input type="radio" name="q3" value="a"><span>3: (F,F), (T,F), (F,T)</span></label>
    <label class="quiz-option"><input type="radio" name="q3" value="b"><span>2: one true, one false</span></label>
    <label class="quiz-option"><input type="radio" name="q3" value="c"><span>4: every combination</span></label>
    <label class="quiz-option"><input type="radio" name="q3" value="d"><span>1: any vector that makes it true</span></label>
  </div>
  <div class="quiz-q" data-correct="d">
    <strong>Q4: In a <code>.gcov</code> file, a line is shown as <code>#####:   66:        default :</code>. What does it mean?</strong>
    <label class="quiz-option"><input type="radio" name="q4" value="a"><span>The line is a comment</span></label>
    <label class="quiz-option"><input type="radio" name="q4" value="b"><span>The line failed a test</span></label>
    <label class="quiz-option"><input type="radio" name="q4" value="c"><span>The line was optimised away by the compiler</span></label>
    <label class="quiz-option"><input type="radio" name="q4" value="d"><span>The line is executable but was never executed</span></label>
  </div>
  <div class="quiz-q" data-correct="c">
    <strong>Q5: The generated code has a <code>default:</code> case on a 2-value state enum, commented "this default branch is unreachable". What should you do about this coverage gap?</strong>
    <label class="quiz-option"><input type="radio" name="q5" value="a"><span>Edit the generated C file to remove it</span></label>
    <label class="quiz-option"><input type="radio" name="q5" value="b"><span>Write a scenario that corrupts the state variable</span></label>
    <label class="quiz-option"><input type="radio" name="q5" value="c"><span>Record a justification (unreachable / defensive code) instead of inventing a test</span></label>
    <label class="quiz-option"><input type="radio" name="q5" value="d"><span>Ignore it, since coverage gaps never matter</span></label>
  </div>
  <div class="quiz-q" data-correct="a">
    <strong>Q6: A requirement's transition was never modelled, so the generated code has no code for it. What will structural coverage report?</strong>
    <label class="quiz-option"><input type="radio" name="q6" value="a"><span>Nothing: coverage can only measure code that exists; a requirement-based test is needed to find it</span></label>
    <label class="quiz-option"><input type="radio" name="q6" value="b"><span>A compiler warning</span></label>
    <label class="quiz-option"><input type="radio" name="q6" value="c"><span>An uncovered branch where the transition should be</span></label>
    <label class="quiz-option"><input type="radio" name="q6" value="d"><span>0 % function coverage</span></label>
  </div>
  <div class="quiz-q" data-correct="d">
    <strong>Q7: You need an <code>expected_throttle</code> value for a new scenario. Where must it come from?</strong>
    <label class="quiz-option"><input type="radio" name="q7" value="a"><span>It can be left empty, as coverage is what counts</span></label>
    <label class="quiz-option"><input type="radio" name="q7" value="b"><span>From the program's actual output, so the test passes</span></label>
    <label class="quiz-option"><input type="radio" name="q7" value="c"><span>From the coverage report</span></label>
    <label class="quiz-option"><input type="radio" name="q7" value="d"><span>From the requirement (and if the requirement does not define it, the requirement must be clarified first)</span></label>
  </div>
  <div class="quiz-q" data-correct="b">
    <strong>Q8: Why is the test driver (<code>cc_test_driver.c</code>) compiled without <code>--coverage</code>?</strong>
    <label class="quiz-option"><input type="radio" name="q8" value="a"><span>gcov cannot instrument a <code>main()</code> function</span></label>
    <label class="quiz-option"><input type="radio" name="q8" value="b"><span>Only the generated code is under analysis; test code would distort the figures</span></label>
    <label class="quiz-option"><input type="radio" name="q8" value="c"><span>The driver is generated by Scade One</span></label>
    <label class="quiz-option"><input type="radio" name="q8" value="d"><span>It makes the driver faster</span></label>
  </div>
  <div class="quiz-q" data-correct="a">
    <strong>Q9: <code>tc02</code> executes most of the regulator code but has no <code>expected_throttle</code> checkpoints. What does it contribute?</strong>
    <label class="quiz-option"><input type="radio" name="q9" value="a"><span>Coverage (execution) but no verification evidence: nothing is checked</span></label>
    <label class="quiz-option"><input type="radio" name="q9" value="b"><span>Full verification of REQ-07</span></label>
    <label class="quiz-option"><input type="radio" name="q9" value="c"><span>Validation of REQ-07</span></label>
    <label class="quiz-option"><input type="radio" name="q9" value="d"><span>Nothing at all</span></label>
  </div>
  <div class="quiz-q" data-correct="c">
    <strong>Q10: In the CI workflow, when should the coverage job fail a pull request?</strong>
    <label class="quiz-option"><input type="radio" name="q10" value="a"><span>Never; CI should only produce reports</span></label>
    <label class="quiz-option"><input type="radio" name="q10" value="b"><span>Only when the C code does not compile</span></label>
    <label class="quiz-option"><input type="radio" name="q10" value="c"><span>When a requirement checkpoint fails or coverage drops below the agreed threshold</span></label>
    <label class="quiz-option"><input type="radio" name="q10" value="d"><span>Whenever any line is uncovered, including justified unreachable code</span></label>
  </div>
  <div>
    <button id="quiz-submit" type="button">Check Answers</button>
    <button id="quiz-reset" type="button">Try Again</button>
    <span id="quiz-score"></span>
  </div>
</div>

---

# Summary

- **Verification** checks the software against its specified requirements; **validation** checks the requirements against the intended use. Coverage analysis feeds both: a gap is either a missing test (verification) or a question about the requirements (validation).
- **Structural coverage** (statement → branch → MC/DC) measures how thoroughly the requirement-based tests exercised the generated code. Every gap gets an explanation: a new test, a new or clarified requirement, or a written justification.
- **Coverage cannot find missing code, unimplemented requirements, or unchecked outputs.** High coverage with failing or absent checkpoints is not a pass.
- Coverage of the **generated C code**, measured with the GCC/gcov pair shipped with Scade One, takes the place of model coverage that the Student edition does not provide. Automated with Python, the same run becomes a **CI gate** on every change.

**Hand in:** commit `coverage_analysis.md` (from the template), your new scenario CSVs and the coverage kit to **your own** Module 2 repository (in your GitHub account) through a pull request, following your CMP. If you did Activity 3G, the pull request also shows the `coverage` check.
