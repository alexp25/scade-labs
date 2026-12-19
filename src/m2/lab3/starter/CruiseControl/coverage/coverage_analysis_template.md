# Coverage Analysis: Cruise Control Generated C Code

| | |
|---|---|
| Student | *name* |
| Repository / commit | *URL, short commit hash (or tag) of the model that was measured* |
| Scade One version | *e.g. Scade One Student v261, Swan code generator 2.4.0* |
| Compiler / gcov | *first line of `gcc --version`, from the report header* |
| Date | |

## 1. Baseline: the Lab 4 scenarios (tc01–tc06)

Copy the figures from `results/coverage/coverage_summary.md`.

| Scenarios | Statements | Branches | MC/DC outcomes | Functions | Checkpoints failed |
|---|---|---|---|---|---|
| tc01–tc06 | | | | | |

Which scenario adds **no** unique coverage? Is it still needed? Why?

> *answer*

## 2. Gap analysis (Activity 3D)

One row per entry of the gap worklist. **Classification** is one of:
*Missing test* (a requirement exists, no scenario exercises it) ·
*Missing / unclear requirement* (the code does something no requirement asks for) ·
*Unreachable / defensive code* (no input can reach it, so justify it) ·
*Deactivated code* (reachable, but not used in this configuration).

| # | File:line | Kind | Why is it not executed? | Classification | Action (scenario / requirement / justification) |
|---|---|---|---|---|---|
| G1 | | | | | |
| G2 | | | | | |
| G3 | | | | | |

## 3. New scenarios (Activity 3E)

| Scenario file | Requirement(s) traced | Gap(s) closed | Checkpoints PASS / FAIL |
|---|---|---|---|
| `tc07_…csv` | | | |

New or clarified requirements you had to write (ID + EARS text):

> *REQ-… : …*

## 4. Final run

| Scenarios | Statements | Branches | MC/DC outcomes | Functions | Checkpoints failed |
|---|---|---|---|---|---|
| all | | | | | |

Remaining gaps and their justification:

> *answer*

## 5. Failures that coverage could not show (Activity 3F)

For each failing checkpoint: which requirement, what the model does instead, and
**why** structural coverage did not reveal it.

| Scenario / cycle | Requirement | Observed vs expected | Why coverage is blind to it |
|---|---|---|---|
| | | | |

## 6. MC/DC test set (Activity 3F)

For `brake > 10.0 || accel > 10.0` and `res && brake < 10.0`: the minimal set of
condition vectors, and the scenario/cycle that provides each one.

| Decision | Vector (A, B) | Outcome | Shows independence of | Scenario / cycle |
|---|---|---|---|---|
| | | | | |

## 7. Reflection: verification vs validation

1. Which of your findings are **verification** findings (does the code meet the stated requirements)?
   Which are **validation** findings (is it the right behaviour for a driver)?
2. 100 % statement coverage of *generated* code: what does it prove about the *model*, and what does it not prove?

> *answer*
