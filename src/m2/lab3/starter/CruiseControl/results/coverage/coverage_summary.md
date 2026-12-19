# Coverage report -- Cruise Control generated C code

- Generated code: `C:\WORKSPACE\proiecte\scade-labs\src\m2\lab3\starter\CruiseControl\jobs\codegen_21687c2\out\code`
- Compiler: gcc.exe (Rev3, Built by MSYS2 project) 14.1.0; MC/DC (`-fcondition-coverage`): yes
- Scenarios (6): `tc01_cc_disabled_passthrough`, `tc02_cc_active_regulates`, `tc03_brake_suspends`, `tc04_set_without_res_stays_suspended`, `tc05_res_resumes`, `tc06_cc_off`

## 1. Verification -- do the outputs meet the requirements?

| Scenario | Cycles | Checkpoints | Passed | Failed | Requirements |
|---|---|---|---|---|---|
| `tc01_cc_disabled_passthrough` | 12 | 12 | 12 | 0 | REQ-01 |
| `tc02_cc_active_regulates` | 14 | 0 | 0 | 0 | - |
| `tc03_brake_suspends` | 13 | 7 | 6 | 1 | REQ-02, REQ-04 |
| `tc04_set_without_res_stays_suspended` | 13 | 7 | 6 | 1 | REQ-02, REQ-04 |
| `tc05_res_resumes` | 14 | 0 | 0 | 0 | - |
| `tc06_cc_off` | 12 | 4 | 1 | 3 | REQ-01 |

Failed checkpoints:

- `tc03_brake_suspends` cycle 7 [REQ-02,REQ-04]: expected 0.300, actual 0.000 -- brake > 10.0 moves cc_active -> cc_standby; throttle falls back to accel
- `tc04_set_without_res_stays_suspended` cycle 7 [REQ-02,REQ-04]: expected 0.300, actual 0.000 -- brake -> cc_standby
- `tc06_cc_off` cycle 9 [REQ-01]: expected 0.300, actual 0.000 -- on=false -> cc_enabled -> cc_disabled; throttle mirrors accel again
- `tc06_cc_off` cycle 10 [REQ-01]: expected 0.500, actual 0.000 -- 
- `tc06_cc_off` cycle 11 [REQ-01]: expected 0.200, actual 0.000 -- 

## 2. Structural coverage -- all scenarios together

| File | Statements | Branches | MC/DC outcomes | Functions |
|---|---|---|---|---|
| `cruise_control_CC_design.c` | 49/59 (83.1%) | 28/32 (87.5%) | 24/26 (92.3%) | 2/3 (66.7%) |
| `limiter_CC_design.c` | 6/7 (85.7%) | 3/4 (75.0%) | 3/4 (75.0%) | 1/1 (100.0%) |
| `regulator_CC_design.c` | 14/14 (100.0%) | - | - | 3/3 (100.0%) |
| **Total** | 69/80 (86.2%) | 31/36 (86.1%) | 27/30 (90.0%) | 6/7 (85.7%) |

## 3. What each scenario covers on its own

*Unique* = items that no other scenario covers. A scenario with 0 unique items adds no structural coverage -- it may still be needed for a requirement.

| Scenario | Statements | Branches | MC/DC outcomes | Unique items |
|---|---|---|---|---|
| `tc01_cc_disabled_passthrough` | 25.0% | 5.6% | 3.3% | 3 |
| `tc02_cc_active_regulates` | 73.8% | 58.3% | 60.0% | 0 |
| `tc03_brake_suspends` | 82.5% | 72.2% | 73.3% | 0 |
| `tc04_set_without_res_stays_suspended` | 82.5% | 72.2% | 73.3% | 0 |
| `tc05_res_resumes` | 85.0% | 83.3% | 86.7% | 10 |
| `tc06_cc_off` | 73.8% | 58.3% | 60.0% | 0 |

## 4. Gap worklist -- not covered by any scenario

For each gap decide: **missing test** (a requirement exists, no scenario exercises it), **missing requirement** (the code does something no requirement asks for), **unreachable / defensive code** (justify it), or **deactivated code**.

| File:line | Kind | Source | Hint | Your classification |
|---|---|---|---|---|
| cruise_control_CC_design.c:19 | branches | `switch (outC->mem2) {` | a switch case (often the 'default:' one) is never taken | |
| cruise_control_CC_design.c:37 | branches | `switch (outC->mem1) {` | a switch case (often the 'default:' one) is never taken | |
| cruise_control_CC_design.c:39 | branches | `outC->mem3 = res && brake < swan_lit_float32(10.0);` | branch 3 never taken | |
| cruise_control_CC_design.c:39 | MC/DC outcomes | `outC->mem3 = res && brake < swan_lit_float32(10.0);` | condition 1 never shown to independently make the decision false | |
| cruise_control_CC_design.c:58 | branches | `outC->mem3 = brake > swan_lit_float32(10.0) \|\| accel > swan_lit_f...` | branch 2 never taken | |
| cruise_control_CC_design.c:58 | MC/DC outcomes | `outC->mem3 = brake > swan_lit_float32(10.0) \|\| accel > swan_lit_f...` | condition 1 never shown to independently make the decision true | |
| cruise_control_CC_design.c:66 | statements | `default :` | default case: the generator marks it unreachable | |
| cruise_control_CC_design.c:68 | statements | `break;` | closes the default case above | |
| cruise_control_CC_design.c:82 | statements | `default :` | default case: the generator marks it unreachable | |
| cruise_control_CC_design.c:84 | statements | `break;` | closes the default case above | |
| cruise_control_CC_design.c:103 | functions | `void cruise_control_reset_CC_design(` | function cruise_control_reset_CC_design is never called by any scenario (lines 103-110 never executed) | |
| limiter_CC_design.c:17 | branches | `if (input >= upper_limit) {` | branch 0 never taken | |
| limiter_CC_design.c:17 | MC/DC outcomes | `if (input >= upper_limit) {` | condition 0 never shown to independently make the decision true | |
| limiter_CC_design.c:18 | statements | `output = upper_limit;` | line never executed (in limiter_CC_design) | |

Annotated sources: `gcov/*.gcov` (`#####` = line never executed, `branch N taken 0` = branch never taken, `condition N not covered (true/false)` = MC/DC gap).
