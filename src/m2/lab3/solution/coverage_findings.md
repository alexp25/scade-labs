# M2 Lab 3: Instructor reference findings (NOT for students)

Reference answers for the coverage analysis of the **shipped** Lab 4 model
(`src/lab4/starter/CruiseControl/`, code generation job `CodeGenerationJob_CC`,
Swan code generator 2.4.0, `-student`). A student who changed their Lab 4
model (e.g. added the missing `not on` transition) will get different line
numbers and possibly different gaps. Grade the *reasoning*, not the numbers.

Figures below were produced on 2026-12-15 with `run_coverage.py`, using the
MinGW GCC 14.1.0 bundled with Scade One Student v261 (Windows), and
reproduced identically with GCC 14.4.0 in the `gcc:14` Docker image (Linux).

## 1. Baseline, tc01–tc06

| Scenarios | Statements | Branches | MC/DC outcomes | Functions | Checkpoints failed |
|---|---|---|---|---|---|
| tc01–tc06 | 69/80 (86.2 %) | 31/36 (86.1 %) | 27/30 (90.0 %) | 6/7 (85.7 %) | 5 (tc03 ×1, tc04 ×1, tc06 ×3) |

The C driver's throttle values match Lab 4's `results/summary.csv` (Python
wrapper) on all 30 checkpoints, max difference 3.2e-10.

Unique items per scenario: tc01 = 3 (the `cc_disabled`-only path), tc05 = 10
(the only scenario that resumes), **tc02, tc03, tc04, tc06 = 0**. Expected
answer: tc02/tc03/tc04/tc06 add no *structural* coverage, but they are still
needed because they verify *requirements* (tc04 = the REQ-04 "set without res"
trap, tc06 = REQ-01 switch-off). Structural redundancy is not requirement
redundancy. Also note **tc02 and tc05 have no checkpoints at all**: they
execute (cover) the regulator and the resume path but verify nothing.
That is coverage without verification.

## 2. Gap analysis (expected classification)

| # | Gap (file:line) | Why not executed | Classification | Action |
|---|---|---|---|---|
| G1 | `cruise_control_CC_design.c:58`: condition 1 (`accel > 10.0`) never true; branch 2 | No scenario presses the accelerator above 10 while active. Scenario `accel` values are 0–0.6, so the threshold 10.0 is not even in the same range. | **Missing / unclear requirement** (primary) + missing test. The guard is traced to REQ-02 in Lab 4, but REQ-02 is about *speed > 130 km/h*; no requirement states "accelerator override suspends CC". | Write derived requirement **REQ-DER-01**: *WHEN the driver presses the accelerator above the override threshold while CC is active, the CC shall go to `cc_standby`.* Question the 10.0 vs 0–1 pedal range (validation). Test: `tc07_accel_override_suspends.csv`. |
| G2 | `cruise_control_CC_design.c:39`: condition 1 (`brake < 10.0`) never independently false; branch 3 | No scenario presses `res` while still braking. | **Missing test** (REQ-01 + REQ-04: resuming while braking would violate REQ-01) | `tc08_res_while_braking_stays_suspended.csv` |
| G3 | `limiter_CC_design.c:17-18`: `input >= upper_limit` never true | Every scenario has `set_point = 0`, so the regulator demand never exceeds 100 (it saturates only at the *lower* bounds). | **Missing test** for REQ-08 (throttle within [0, max_throttle]): only the lower bound was ever exercised | `tc09_throttle_upper_limit.csv` (`set_point` 120, `v_speed` 20 → clamp at 100; integrator anti-windup also saturates at +100) |
| G4 | `cruise_control_CC_design.c:103-110`: `cruise_control_reset_CC_design()` never called | The driver only calls `init`; reset is called by the host (Lab 4's Python wrapper calls it via `cc.reset()`) | **Missing requirement** (interface/derived), or *deactivated code* if the target never resets | Derived **REQ-DER-02**: *WHEN the host resets the CC, it shall restart in `cc_disabled`.* Test: `tc10_reset_restarts_disabled.csv` (uses the driver's optional `reset` column) |
| G5 | `cruise_control_CC_design.c:19` and `:37`: switch default branch; lines 66/68, 82/84 | The state variables are enums with exactly 2 values and are only ever assigned enum constants; the generator itself comments "this default branch is unreachable" | **Unreachable / defensive code** | Justify; do not test (would need memory corruption). Acceptable answers mention: it is generated defensive code, the justification must be recorded, and a 100 % statement target is therefore unattainable without justification. No certification claim. |

## 3. Final run, tc01–tc11

| Scenarios | Statements | Branches | MC/DC outcomes | Functions | Checkpoints failed |
|---|---|---|---|---|---|
| tc01–tc06 + `solution/scenarios/tc07–tc11` | 76/80 (95.0 %) | 34/36 (94.4 %) | **30/30 (100 %)** | **7/7 (100 %)** | 8 (tc03 ×1, tc04 ×1, tc06 ×3, tc11 ×3) |

Remaining gaps = exactly G5 (2 switch defaults, 4 lines), all justified.

Reproduce from a copy of the Lab 4 project with the kit in `CruiseControl/coverage/`:

```
python run_coverage.py --scenarios ../scenarios <repo>/src/m2/lab3/solution/scenarios
```

## 4. Failures coverage cannot show (Activity 3F, the key lesson)

| Scenario / cycle | Requirement | Observed | Why coverage is blind |
|---|---|---|---|
| tc06 / 9–11 | REQ-01 (switch-off) | throttle stays at regulator output 0.0; CC never leaves `cc_enabled` | The `cc_enabled → cc_disabled` (`not on`) transition from Lab 4's design table **does not exist in the model**, so no code exists for it. You cannot fail to execute code that was never generated. |
| tc11 / 6–8 | REQ-02 (speed > 130 km/h) | throttle 0.0, CC stays active at 136–139 km/h | No generated code compares `v_speed` with 130; `v_speed` only feeds the regulator. Missing implementation. 100 % MC/DC still reached. |
| tc03, tc04 / 7 | REQ-02/REQ-04 transition cycle | throttle 0.0 (regulator) on the braking cycle, `accel` only from the next cycle | `until` transitions are **weak**: the active state's body runs, then the transition fires. All code *is* executed, just in an order the requirement writer did not expect. A **strong** transition (`unless`) would switch in the same cycle. This is a *validation* question: is a one-cycle delay acceptable for the driver? Then make the requirement precise. |

## 5. MC/DC sets (GCC reports masking MC/DC)

| Decision | Vector | Outcome | Shows independence of | Scenario / cycle |
|---|---|---|---|---|
| `brake > 10 \|\| accel > 10` | (F, F) | F | both (baseline) | tc02 cycles 2–14 (any active cycle) |
| | (T, –) | T | `brake > 10` | tc03 cycle 7 |
| | (F, T) | T | `accel > 10` | tc07 cycle 7 |
| `res && brake < 10` | (F, –) | F | `res` | tc03 cycles 8–13 (standby, no res) |
| | (T, T) | T | both (baseline) | tc05 cycle 11 |
| | (T, F) | F | `brake < 10` | tc08 cycle 8 |

n + 1 = 3 vectors per two-condition decision.

## 6. Verification vs validation (expected reflection points)

- **Verification** findings: tc06 (REQ-01 not met), tc11 (REQ-02 not met), G2/G3 (requirements not tested).
- **Validation** findings: G1 (does an "accel > 10" override make sense with a 0–1 pedal? Is it what the driver expects?), the one-cycle transition delay, the missing reset requirement.
- 100 % coverage of generated code shows that every generated statement/branch was exercised by requirement-based tests; it says nothing about missing code, wrong requirements, or correctness of outputs that are not checked (tc02/tc05). Model coverage (Scade's own, not in the Student edition) measures the same question at model level; C-level coverage of generated code is the fallback used here.
