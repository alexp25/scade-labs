# Lab 4 — Implementing a Cruise Control System with Scade One

- **Course:** Software Engineering
- **Lesson:** Model-Based Design with Scade One
- **Duration:** 2–3 hours
- **Tool:** Ansys Scade One (Student Edition)
- **Work mode:** Individual
- **Prerequisites:** [Lab 2 — Applying the SDLC (Python)](../lab2/) (conceptual) · [Lab 3 — Software Requirements Engineering, Scade One &amp; Traceability](../lab3/) (hard prerequisite — Scade One install, Swan basics, and the REQ-01–REQ-08 requirement set all come from there)

> **⚠️ Your work goes in your own repository.** The **Starter Code** button opens this course's GitHub repository (`alexp25/scade-labs`). It is read-only course material: download or copy the files you need, and never commit, push, create branches or open pull requests in it. If you keep your work in Git, use a repository in your own GitHub account.

---

## Context

In Lab 2 you implemented the cruise control safety logic in Python, working through all SDLC phases manually — requirements, decision table, implementation, V&V, and traceability.

In this lab you implement the **same system** in **Scade One** — the industrial model-based design tool used in aerospace, automotive, and railway. You will see how every phase you did by hand in Python maps directly to a Scade One feature:

| What you did manually in Lab 2 | What Scade One provides |
|-------------------------------|------------------------|
| Decision table on paper | Graphical state machine editor |
| Python function with comments | Operator with typed interface |
| `run_tests()` by hand | Simulation and a Python evaluation script (scenario CSVs + result CSVs + charts) |
| Traceability matrix as comments | Built-in requirement tracing |
| `pass` → implement | Code generation (certified C) |

> **Lab 3 connection:** Lab 3 introduced Scade One from scratch (installation, Swan basics, combinatorial vs sequential logic, typed operator declarations, the simulator, Python test scripts) and had you write REQ-01–REQ-08 for this exact system in EARS syntax (reusing Lab 2's REQ-01/02/04 IDs, plus new REQ-07/08 for the regulator and throttle limiter that only exist in this Scade One model). This lab applies those same tool skills to a realistic safety-critical system. Keep your Lab 3 requirement set open — Activity 7A below asks you to trace model elements back to those REQ IDs, and Part 6's `evaluate_cc_full_report.py` scenarios tag each checkpoint with the same IDs. Refer back to [Lab 3](../lab3/) if any tool concept is unfamiliar.

---

## Prerequisites

**Complete [Lab 3](../lab3/) first.** It covers everything you need for this lab: installing Scade One Student Edition, creating a project, declaring typed inputs/outputs, drawing block diagrams, running the simulator, building Python test scripts, and — critically — the REQ-01–REQ-08 requirement set this lab builds and traces. There is no separate Scade One installation step here; if you skipped Lab 3's install instructions, go do that first.

---

## Objectives

By the end of this lab you will be able to:

- Create a Scade One project with a correctly typed operator interface
- Model the cruise control decision table as a graphical state machine
- Run the built-in Scade One simulator to verify behaviour
- Write a Python evaluation script, driven by scenario files, that calls the generated C code to reproduce the test cases from Lab 2 and reports results as CSV files and charts
- Explain how model-based design replaces the manual traceability you maintained in Lab 2

---

## Structure

| Part | Topic | Time |
|------|-------|------|
| 1 | Scade One orientation | 15 min |
| 2 | Car model simulation (plant exploration) | 20 min |
| 3 | Project setup & Cruise Control interface design | 20 min |
| 4 | State machine design | 30 min |
| 5 | Simulation & manual verification | 20 min |
| 6 | Python evaluation script (scenarios, CSV, charts) | 45 min |
| 7 | Traceability & reflection | 15 min |

---

## Project Structure

Open the **Model Explorer** and you will see the `CruiseControl` project split into three packages. Only one of them is what you actually design in this lab — the other two exist purely to let you exercise and observe it.

| Package | Contains | Role | Part of the deliverable? |
|---------|----------|------|---------------------------|
| **`Car_design`** | `car` — a vehicle plant model (throttle/brake in, speed/rpm/gear out) | A **stand-in for a real vehicle**, provided so you have something to drive your controller against in simulation. In a real project this would be the actual car (or a certified hardware-in-the-loop test bench) — never a Scade model. You inspect it in Part 2 but do not modify it. | **No** — simulation aid only |
| **`CC_design`** | `cruise_control` (the state machine), `regulator` (PI controller), `limiter` | **This is the model you build in this lab.** It is the cruise control system itself — the only part with real-world scope, and the only part that would actually run on a vehicle's ECU. Parts 3–4 have you design it; Part 6 generates code from it. | **Yes — this is what you hand in** |
| **`Simulation`** | `main` (closed-loop), `main_manual` (open-loop, Part 2) | Top-level wiring nodes that connect `cruise_control` to `car` purely so both can be driven together inside the Scade One simulator. They exist for **simulation and learning only**. | **No** — never code-generated for a target; a shipped system would not contain them |

> **Why this matters:** when you generate code in Part 6 (Activity 6A), you target **`cruise_control`** itself, not `main` — because `cruise_control` is the only node that represents real, deployable behaviour. `car` and the `Simulation` wiring nodes are scaffolding that helps you *see* your controller work; they are not something you would ship, certify, or compile into the final target code. Keep this distinction in mind for the Activity 7B reflection question on what "the model" means for certification purposes.

---

## The System (recap from Lab 2)

You are modelling the `cruise_control` operator — the top-level cruise control node visible in Scade One. The system has **three states** (`OFF`, `SUSPENDED`, `ACTIVE`) and the following interface:


<!-- ![System Modeling in Scade One](img/scade_system_model.png) -->

<!-- <p align="center">
  <img src="img/scade_system_model.png" width="600">
</p> -->

 <!-- <img src="img/scade_cc_model.png" width="100%"> -->


**Inputs:**

| Name | Type | Description |
|------|------|-------------|
| `set` | `bool` | Driver presses activate |
| `v_speed` | `float32` | Current vehicle speed (km/h) |
| `brake` | `float32` | Brake pedal (0.0 – 1.0) |
| `accel` | `float32` | Accelerator pedal (0.0 – 1.0) |
| `on` | `bool` | CC system on/off |
| `res` | `bool` | Driver explicitly reactivates after SUSPENDED |

**Output:**

| Name | Type | Description |
|------|------|-------------|
| `throttle` | `float32` | Throttle command to engine (0.0 – 1.0) |

> **Note:** This interface matches the `cruise_control` node shown in the Scade One screenshot. The full system also contains a `regulator` suboperator (PI controller) — you will stub that in Part 4 and optionally implement it in Part 7.




---

## Part 1 — Scade One Orientation

> **If you completed Lab 3**, you already know this environment. Confirm you can locate the four elements below, then go straight to Part 3.

- **Model Explorer** (left panel) — project tree: packages, operators, types
- **Workspace / Block Diagram** (centre) — graphical design canvas
- **Inputs / Outputs / Local Variables** panel — operator interface declarations
- **Design / Simulation** toggle (bottom toolbar) — switch between edit and run mode

> If any of these are unfamiliar, revisit **[Lab 3](../lab3/)** before continuing. The concepts you practised there (typed operators, block diagrams, simulation, test harnesses) are used directly in Parts 3–6 below.

---

## Part 2 — Car Model Simulation

Before building the cruise controller, you will simulate the **car plant model** that is already included in the project. Understanding how the car responds to throttle is essential context for everything that follows: it tells you what the `regulator` needs to do and why the `set_point` and PI constants matter.

The `car` operator is a discrete-time model of vehicle longitudinal dynamics. It takes `throttle` as input and outputs `v_speed` — the same signal your cruise controller will monitor. Simulating it in isolation first lets you answer questions like: *how much throttle holds 80 km/h? how quickly does the car accelerate?*

### Activity 2-1 — Inspect the car operator

1. In the **Model Explorer**, expand the project tree and double-click the `car` operator to open it in the workspace

<img src="img/scade_car_model.png" width="100%">

2. Identify its interface:

   | Port | Direction | Type | Range | Meaning |
   |------|-----------|------|-------|---------|
   | `throttle_percent` | input | `float32` | 0 – 100 | Throttle as a percentage of maximum |
   | `brake` | input | `float32` | 0 – 1 | Brake pedal position |
   | `speed` | output | `float32` | - | Resulting vehicle speed (km/h) |
   | `rpm` | output | `float32` | ≥ 0 | Engine speed (RPM) |
   | `gear` | output | `int32` | ≥ 0 | Current gear |



3. Look at the block diagram inside — you will see the physics approximation: speed change per cycle depends on the throttle force minus aerodynamic drag. Find the `pre` operator — this is the memory element that carries speed from one cycle to the next (same concept as the `Counter` in Lab 3)

### Activity 2-2 — Wire the car operator to a simulation context

To simulate `car` interactively you need a top-level node that instantiates it. Open the `main_manual` node — it already has an `accel` input and a `car` instance, but the pedal signal (0–1) must be scaled to the `throttle_percent` input (0–100) before wiring.

   > Note the range: `throttle_percent` is 0–100, **not** 0–1. The accelerator pedal in your model is 0–1, so you will need to scale it before connecting.

**Add the scale block:**

<img src="img/scade_car_simulation_add_operator.png" width="100%">

1. In the **Model Explorer**, open `main_manual`
2. Right-click the canvas → **Add Block → Arithmetic → Multiply** to insert a `*` block
3. Connect the `accel` input signal (0.0 – 1.0) to the **first** input port of the multiplier
4. Right-click the **second** input port of the multiplier → **Add Constant** → enter `100.0`

   > This converts the normalised pedal value to a throttle percentage: pedal `0.5` → `throttle_percent = 50`.

5. Connect the multiplier's output to `car.throttle_percent`
6. Connect `car.v_speed` to the `v_speed` output port of `main_manual`

The diagram should now look like:

```
accel ──┐
        ✕ ── [× 100.0] ──→ car.throttle_percent
100.0 ──┘

```

<img src="img/scade_car_simulation_operator.png" width="100%">


7. Run **Design → Generate** (F7) — confirm 0 errors before continuing

### Activity 2-3 — Step through the simulation manually

1. With `main_manual` open, switch to **Simulation** mode (bottom toolbar)
2. Set `accel = 0.0`, press **Step** several times — confirm `v_speed` stays at `0.0` (no force, no movement)


<img src="img/scade_car_simulation_step.png" width="100%">


3. Work through the scenarios below, pressing **Step** after each input change and recording the `v_speed` output. The multiplier block converts your `accel` input to `throttle_percent` automatically:

   | Steps | `accel` input | Effective `throttle_percent` | Observation to record |
   |-------|---------------|------------------------------|-----------------------|
   | 1–5   | `0.0` | 0   | At rest — speed must stay 0 |
   | 6–15  | `0.5` | 50  | Speed climbs — count cycles to reach ~40 km/h |
   | 16–30 | `1.0` | 100 | Full throttle — record the max speed approached |
   | 31–40 | `0.0` | 0   | Throttle off — observe coasting/deceleration |
   | 41–60 | adjust | adjust × 100 | Find the `accel` value that keeps `v_speed` *steady* near 80 km/h |

4. Record the `accel` value that produces a steady 80 km/h — this is the operating point the PI regulator will work around. A `accel` of ~0.3–0.4 is typical, meaning `throttle_percent` ≈ 30–40

> **Why this matters:** The cruise controller you build in Parts 3–5 will feed its `throttle` output into this same `car` model. Knowing the plant's behaviour now means you can reason about your controller's correctness — if the regulator outputs `0.8` throttle at 80 km/h, you know from this exercise whether that is physically plausible.

---

## Part 3 — Project setup & Cruise Control interface design

### Activity 3A — Create the project

1. Open Scade One → **File → New Project**
2. Name the project `CruiseControl`
3. Inside the project, create a **package** named `CC_design`
4. Inside `CC_design`, create a **node** (operator) named `cruise_control`

<!-- > **Naming rule (SDR 1–3 from the training document):** names should match the SRS, each word starts with uppercase, separators only used with ALL\_CAPS constants. -->

### Activity 3B — Declare the interface

 <!-- <img src="img/scade_create_operator_crop.png" width="100%"> -->

  <img src="img/scade_cc_model_interface.png" width="100%">


In the `cruise_control` operator, declare the inputs and output from the table above. Use `bool` and `float32` as types.

Your interface panel should look like this when complete:

```
Inputs:   set (bool)  |  v_speed (float32)  |  brake (float32)
          accel (float32)  |  on (bool)  |  res (bool)

Outputs:  throttle (float32)
```

> **Question (write in your lab notes):** Compare this interface to `update_cruise_control()` in Lab 2. Which inputs correspond to `driver_activates`, `driver_reactivates`, and `brake_pressed`? What is new?

### Activity 3C — Add a local state variable

Add a **local variable** `set_point` of type `float32` to store the target cruise speed. This will be updated when the driver sets a new speed.

---

## Part 4 — State Machine Design

### Activity 4A — Create the state machine

In the `cruise_control` body, insert a **State Machine** block. Create the four states matching the model:


<img src="img/scade_cc_model.png" width="100%">

| State | Level | Meaning |
|-------|-------|---------|
| `cc_disabled` | top-level | System off — throttle follows `accel` directly |
| `cc_enabled` | top-level, composite | Outer state: CC is on. Contains the two inner states below. |
| `cc_active` | inner (inside `cc_enabled`) | CC actively regulating — `regulator` block drives `throttle` |
| `cc_standby` | inner (inside `cc_enabled`) | CC suspended — waiting for explicit `res` to reactivate |

> `cc_enabled` is a **composite state**. When the system enters it, Scade One automatically enters the initial inner state `cc_active`. Brake/accel events move between `cc_active` and `cc_standby` *without* leaving `cc_enabled`. The system only returns to `cc_disabled` when `on` goes false.

### Activity 4B — Draw the transitions

Add transitions following your decision table from Lab 2. Map each row to a transition guard:

| From | Guard condition | To | REQ |
|------|-----------------|----|-----|
| `cc_disabled` | `on` | `cc_enabled` (enters `cc_active`) | REQ-01 |
| `cc_active` | `brake > 10.0 or accel > 10.0` | `cc_standby` | REQ-02, REQ-04 |
| `cc_standby` | `res and brake < 10.0` | `cc_active` | REQ-04 |
| `cc_enabled` | `not on` | `cc_disabled` | REQ-01 |

> **⚠️ Key rule:** The `cc_standby` → `cc_active` transition requires **both** `res = true` and `brake < 10.0`. `res` signals explicit driver intent to reactivate — the system will not resume on its own. This is the same trap as TC-05 in Lab 2: omitting the `res` guard causes the car to resume CC unexpectedly.

### Activity 4C — Add state actions

In each state, set the `throttle` output:

- `cc_disabled`: `throttle = accel` (driver controls throttle directly)
- `cc_active`: `throttle` = output of the `regulator` suboperator (fed `set_point` and `v_speed`)
- `cc_standby`: `throttle = accel` (same as disabled — accelerator takes over while suspended)

> Start with a **stub** for the `regulator`: connect a constant `0.5` to `throttle` inside `cc_active`. This lets you complete and simulate the state machine in Part 5 before tackling the controller maths. Replace the stub with the real operator in Activity 4D below.

### Activity 4D — Implement the `regulator` operator

The `regulator` is a **Proportional-Integral (PI) controller**. It computes the throttle needed to keep `v_speed` at `set_point` by combining two correction terms:

| Term | What it does |
|------|-------------|
| **P** (proportional) | Reacts to the *current* error — big gap → big correction |
| **I** (integral) | Reacts to *accumulated* past error — eliminates steady-state offset that P alone cannot fix |

**Mathematical formulation:**

```
ε(k)     = set_point − v_speed          -- error this cycle

P(k)     = Kp * ε(k)                   -- proportional term

I(k)     = I(k−1) + ε(k) * Ts      -- integral accumulator (uses pre)
           (only if throttle was NOT saturated at k−1, see anti-windup below)

raw(k)   = P(k) + Ki * I(k)            -- combined output

throttle = clamp(raw, 0.0, 1.0)        -- saturate to valid range

We shall use the following constants:
  Kp     = 0.08    (proportional gain)
  Ki     = 0.005   (integral gain)
  Ts = 0.20 s  (sampling period — one simulation cycle)
```

> The PI constants are determined by various methods (experimental, mathematical) to optimize the plant response (in our case the car model). The sampling period is determined according to the dynamic characteristics.


**Create the `regulator` operator in Scade One:**

<img src="img/scade_controller_model.png" width="100%">

1. In the **Model Explorer**, right-click `CC_design` → **New Node** → name it `regulator`
2. Declare its interface:

   | Port | Direction | Type |
   |------|-----------|------|
   | `set_point` | input | `float32` |
   | `speed` | input | `float32` |
   | `throttle` | output | `float32` |

3. **Error block** — add a **Subtract** block: `error = set_point − speed`

4. **Proportional term** — add a **Multiply** block and a constant `0.08`: `p_term = 0.08 * error`

5. **Integral accumulator** — this is the sequential part (uses `pre`, just like `Counter` in Lab 3):
   - Add an **Add** block: `i_acc = pre(i_acc) + error * 0.20`
   - The `pre(i_acc)` carries the accumulated error from the previous cycle
   - Set the initial value of `pre(i_acc)` to `0.0`

6. **Anti-windup** — when `throttle` is already saturated (at 0.0 or 1.0), continuing to accumulate error makes the integral grow unboundedly (*windup*), causing overshoot. Disable accumulation when saturated:

   ```
   saturated = (pre(raw) >= 1.0) or (pre(raw) <= 0.0)
   i_acc = if saturated
           then pre(i_acc)          -- hold: don't accumulate while clamped
           else pre(i_acc) + error * 0.20
   ```

   > In Scade One, implement this with an **if/else** block feeding into the accumulator loop.

7. **Combine and clamp** — add blocks for:
   - `raw = p_term + 0.005 * i_acc`
   - `throttle = max(0.0, min(1.0, raw))` — use **Min** and **Max** blocks, or an **if/else** chain

8. **Instantiate inside `cc_active`** — go back to `cruise_control`, enter `cc_active`, delete the stub constant, and drag a `regulator` instance from the Model Explorer. Wire:
   - `set_point` → `regulator.set_point`
   - `v_speed` → `regulator.speed`
   - `regulator.throttle` → `throttle` output

> **Lab 3 connection:** The `pre(i_acc)` loop in step 5 is the same pattern as the `Counter` operator from Lab 3 — a feedback wire through `pre` creates the sequential memory. The only difference is that here the feedback is inside a sub-operator rather than the top-level node.

### Activity 4E — Handle `set_point`

`set_point` is a **local variable** (not an input). It captures the current vehicle speed at the moment `on` first goes true, then holds that value:

```
set_point = if (on and not pre(on))
            then v_speed          -- rising edge of 'on': lock in current speed
            else pre(set_point)   -- all other cycles: hold previous value
```

> `pre` returns the value from the previous clock cycle — the sequential memory concept from Lab 3. This is the graphical equivalent of `self.set_point` in the Python implementation from Lab 2.

---

## Part 5 — Simulation & Manual Verification

Scade One's interactive **Simulator** lets you drive inputs by hand and watch outputs and state highlights in real time — use it in this part to build intuition about the state machine before automating anything.

> Scade One also supports in-tool **Test Harnesses** (`.swant` files, the same mechanism you used for `counter`/`limiter` in Lab 3) for automated sequence checking. This lab uses a **Python evaluation script** instead (Part 6): test scenarios live in plain CSV files, the script drives the generated model cycle-by-cycle, writes CSV results, and plots the dynamic behaviour over time — giving you the same automation with reporting and traceability closer to what you built in Lab 2.

### Activity 5A — Build and validate the model

Before simulating, Scade One must compile the model and report any structural errors.

1. Click **Design → Generate** (or press **F7**) to trigger the build
2. Watch the **Output** panel at the bottom — look for:
   - Type mismatches (e.g. connecting a `float32` wire to a `bool` port)
   - Unconnected output ports (every output of every operator must be wired)
   - Missing initial value on variables that use `pre` (Scade One requires an explicit initialiser)
3. Fix any errors reported before continuing — the simulator will not launch on a model with build errors
4. A successful build shows **0 errors** in the output panel; warnings about unused variables can be ignored for now

> **What you get for free:** In Lab 2 you had to run your Python code before discovering type errors. Scade One's type checker catches these at build time — before any execution. Note down any errors it catches for Activity 3D.

### Activity 5B — Launch the simulator and set initial values

<img src="img/scade_testing_main.png" width="100%">

1. Click the **Simulation** toggle in the bottom toolbar (or press **Ctrl+F5**) to switch from Design mode to Simulation mode
2. The workspace highlights the currently active state — confirm `cc_disabled` is highlighted (it is the initial state)
3. In the **Inputs** panel on the left, set the starting values:

   | Input | Initial value | Reason |
   |-------|--------------|--------|
   | `on` | `false` | CC off at start |
   | `brake` | `0.0` | No braking |
   | `accel` | `0.5` | Driver holding accelerator at 50% |
   | `v_speed` | `0.0` | Vehicle not yet moving |
   | `res` | `false` | No reactivation request |

4. Press **Step** (▶|) once to execute the first clock cycle
5. Confirm: `throttle` output equals `accel` (`0.5`) — in `cc_disabled` the accelerator passes through directly

### Activity 5C — Trace the state hierarchy by hand

Before running full scenarios, spend 5 minutes stepping through the state machine to build intuition about the composite structure:

1. With `on = false` — confirm you are in `cc_disabled`. `throttle` mirrors `accel`.
2. Set `on = true`, press **Step** — the system enters `cc_enabled` and immediately drops into `cc_active` (the initial inner state). Both `cc_enabled` and `cc_active` should highlight simultaneously in the workspace.
3. Observe `throttle` — it is now driven by the `regulator` block. With `v_speed = 0` and `set_point = 0` the output will be near zero; that is expected.
4. Set `v_speed = 80.0`, press **Step** — the regulator now has a non-zero speed signal. Note the `throttle` value.
5. Set `brake = 15.0`, press **Step** — the guard `brake > 10.0` fires. The active state moves from `cc_active` to `cc_standby`, *still inside `cc_enabled`*. `throttle` now equals `accel`.
6. Set `brake = 0.0`, `res = false`, press **Step** — the system stays in `cc_standby` (the reactivation guard `res and brake < 10.0` requires `res = true`).
7. Set `res = true`, press **Step** — the system returns to `cc_active`. `throttle` returns to regulator output.
8. Set `on = false`, press **Step** — the system exits `cc_enabled` entirely and returns to `cc_disabled`.

> **Key observation:** Steps 5–6 are the graphical equivalent of TC-05 from Lab 2. In Python you had to read the code carefully to find the bug. Here, the *active state highlight* in the workspace makes the problem immediately visible.

---

## Part 6 — Python Evaluation Script

Scade One can generate C code from your model and expose it via a Python wrapper. Instead of building a Scade One test harness for it, this lab **evaluates the generated model with a Python script**: test scenarios live in CSV files (just like Lab 2's test cases lived as data, only now in files instead of inline tuples), the script drives the wrapper cycle-by-cycle, writes a CSV of results, prints a traceability report, and plots the dynamic input/output behaviour over time.

> **Lab 3 connection:** In Lab 3 you built Python test scripts for the `Counter` and `Limiter` operators using this exact API — the same `PythonWrapper`, the same `.cycle()` method, the same attribute-based input/output access. The only difference here is that `cruise_control` is stateful (state machine), so the *sequence* of cycles matters for multi-cycle scenarios — which is exactly why scenarios are stored as short cycle-by-cycle sequences rather than single input/output pairs. Refer to [Lab 3, Part 7](../lab3/#part-7-python-test-script) if the wrapper setup is unfamiliar.

**Reference:** [Testing Scade One models with Python](https://innovationspace.ansys.com/knowledge/forums/topic/testing-scade-one-models-with-python/)

### Activity 6A — Create and Run a Code Generation Job

Code generation in Scade One is job-based, not a menu command.

1. Open the **Job Explorer** panel (left sidebar)
2. Right-click your project → **New Job → Code Generation**
3. Name it e.g. `CodeGenerationJob_CC`
4. In the **Code Generation Properties** panel, set **Root declarations** to your `cruise_control` operator
5. Click **Run** (▶) and wait for status **Completed**


<img src="img/scade_code_generation.png" width="100%">

The generated code appears in the job's output folder (click the **Generated code** node in the job graph).

### Activity 6B — Generate the Python Wrapper

After the code generation job completes, use `PythonWrapper` to build a Python-callable DLL from the generated C code.

**Install the required Python package first:**

```text
pip install ansys-scadeone-core==0.8.2
```

Or with a `requirements.txt`:

```text
# requirements.txt
ansys-scadeone-core==0.8.2
matplotlib
```

```text
pip install -r requirements.txt
py -3 -m pip install -r requirements.txt --user
```

Then create `setup_wrapper.py` in your project folder and run it once:

```python
# setup_wrapper.py — run once to produce the Python wrapper

from ansys.scadeone.core import ScadeOne
from ansys.scadeone.core.svc.pywrapper.python_wrapper import PythonWrapper

SCADE_INSTALL = r"C:\Program Files\ANSYS Inc\v251\SCADE"  # adjust to your install
PROJECT_DIR   = r"path\to\your\CruiseControl.sproj"       # path to your .sproj file

app = ScadeOne(install_dir=SCADE_INSTALL)
prj = app.load_project(PROJECT_DIR)
prj.load_jobs()

# PythonWrapper takes the job name as a string, not a job object
PythonWrapper(prj, "CodeGenerationJob_CC").generate()

print("Wrapper generated.")
```

```text
py -3 setup_wrapper.py
```

This produces a class for `cruise_control`. The class name follows the pattern `<operator>_<wrapper>` — check the generated file to confirm the exact name before writing the tests.

### Activity 6C — Define Test Scenarios in Files

In Lab 2, each test case was a tuple hardcoded inline in the test script. Here, each scenario is instead a small **CSV file** under a `scenarios/` folder — one file per test case, one row per simulation cycle. Storing scenarios as data (not code) means you can add or edit a test without touching the evaluation script, and — because `cruise_control` is stateful — a scenario can describe a short *sequence* of cycles (e.g. "activate, then brake, then try to resume without `res`") instead of a single input/output pair.

Each row sets the operator's inputs for that cycle — including `set_point`, worked out by hand when the scenario is authored by applying Activity 4E's "rising edge of `on` locks `set_point = v_speed`" rule to that row's `on`/`v_speed` history, since `cruise_control` takes `set_point` as a plain input rather than computing it internally (see `CC_design.swan`). The optional `expected_throttle` / `req` / `note` columns mark **checkpoint rows** — cycles where the throttle value is fully predictable (e.g. `cc_disabled`/`cc_standby` always mirror `accel`) and therefore worth asserting. Cycles where `cc_active`'s regulator is converging are left unchecked here — you evaluate those visually from the chart in Activity 6E instead.

Project layout:

```text
CruiseControl/
├── scenarios/
│   ├── tc01_cc_disabled_passthrough.csv
│   ├── tc02_cc_active_regulates.csv
│   ├── tc03_brake_suspends.csv
│   ├── tc04_set_without_res_stays_suspended.csv
│   ├── tc05_res_resumes.csv
│   └── tc06_cc_off.csv
├── results/              <- created by evaluate_cc_full_report.py: trace CSVs, summary.csv, plots/
├── evaluate_cc_full_report.py
└── evaluate_cc_quick_tester.py   <- optional lightweight console demo, see Activity 6F
```

Example — `tc04_set_without_res_stays_suspended.csv`, the graphical equivalent of TC-05's trap in Lab 2 (REQ-04: `set` alone must not resume regulation, only explicit `res`):

```text
cycle,on,set,v_speed,brake,accel,res,set_point,expected_throttle,req,note
1,True,False,0.0,0.0,0.300,False,0.000,,,activate
2,True,False,80.0,0.0,0.300,False,0.000,,,cc_active
3,True,False,80.0,15.0,0.300,False,0.000,,,brake -> cc_standby
4,True,True,80.0,0.0,0.300,False,0.000,0.300,REQ-04,set alone (no res) must NOT resume regulation
```

`set_point` locks to `v_speed` on row 1 (the rising edge of `on`, while `v_speed` is still `0.0`) and then holds `0.000` for the rest of the file — it only changes if the scenario deactivates and reactivates `on` at a different speed, which none of the six scenarios below do.

Create the remaining five scenario files the same way, one per row of the transition table in Activity 4B plus the `cc_disabled`/`cc_off` cases — reuse the REQ tags from that table so the `req` column stays traceable back to Part 4.

Each scenario runs 12–14 cycles rather than the minimal 3–4-row trace shown above: instead of jumping `v_speed` directly between two values, the input ramps up or down gradually cycle-by-cycle — mimicking a car accelerating under the throttle or decelerating under the brake — so the Activity 6E chart shows a realistic-looking trajectory instead of a single step. The checkpoint rows (`expected_throttle`/`req`/`note` filled in) still land on the same transition cycles described in Activity 4B; the extra ramp cycles around them are unchecked context, not new assertions.

| Scenario | Cycles | What it exercises | REQ |
|---|---|---|---|
| `tc01_cc_disabled_passthrough.csv` | 12 | CC never enabled; accel pedal is pressed and released — throttle must mirror `accel` on every cycle | REQ-01 |
| `tc02_cc_active_regulates.csv` | 14 | `on` rising edge locks `set_point`; `v_speed` ramps smoothly from 0 up to cruise while `cc_active` — throttle is the regulator's output, checked visually via the Activity 6E chart, not asserted | — (chart only) |
| `tc03_brake_suspends.csv` | 13 | Activate, ramp to near-cruise speed, then `brake > 10.0` moves `cc_active → cc_standby` mid-run — throttle falls back to mirroring `accel` for every remaining braking cycle | REQ-02, REQ-04 |
| `tc04_set_without_res_stays_suspended.csv` | 13 | Same brake-suspend setup, then `set` alone (no `res`) is applied — must **not** resume regulation, the TC-05 trap from Lab 2 | REQ-02, REQ-04 |
| `tc05_res_resumes.csv` | 14 | Same brake-suspend setup, then `res` with `brake < 10.0` moves `cc_standby → cc_active` — the regulator's resumed convergence is checked visually, not asserted | — (chart only) |
| `tc06_cc_off.csv` | 12 | Activate, ramp to cruise, then `on = False` disables CC entirely — throttle mirrors `accel` again for every remaining cycle, including as the driver's pedal changes | REQ-01 |

### Activity 6D — Write the Python Evaluation Script

Inputs and outputs are grouped under `.inputs.<name>` / `.outputs.<name>` on the generated object, and the cycle method is `.cycle()` — same API as Lab 3's wrapper tests. As in Activity 6B, the job name passed to `PythonWrapper` is a string, not `prj.get_job(...)`.

Each scenario CSV's `set_point` column already encodes the Activity 4E "rising edge of `on` locks `set_point = v_speed`" rule (worked out once when the scenario was authored — see Activity 6C), so `run_cycle()` just feeds that column straight into `cc.inputs.set_point` every cycle; no derivation logic is needed here. The scenario CSVs' `set` column is a separate thing: it is not part of this model's interface — only `on` and `res` affect `set_point`/state — and is accepted by `run_cycle()` purely to keep the call site self-documenting.

Create `evaluate_cc_full_report.py`:

```python
# evaluate_cc_full_report.py
# Runs every scenario in scenarios/*.csv against the generated cruise_control
# wrapper, logs the per-cycle trace to results/<tid>_trace.csv, checks any
# expected_throttle checkpoints, and writes a traceability summary to
# results/summary.csv. Plotting is added in Activity 6E.

import csv
import glob
import os
import sys
from pathlib import Path

from ansys.scadeone.core import ScadeOne
from ansys.scadeone.core.svc.pywrapper.python_wrapper import PythonWrapper

SCADE_INSTALL = r"C:\Program Files\ANSYS Inc\v251\SCADE"
PROJECT_DIR   = r"path\to\your\CruiseControl.sproj"
WRAPPER_NAME  = "cc_wrapper"

app = ScadeOne(install_dir=SCADE_INSTALL)
prj = app.load_project(PROJECT_DIR)
prj.load_jobs()
gen = PythonWrapper(prj, "CodeGenerationJob_CC", output=WRAPPER_NAME)
gen.generate()

# Instantiate generated operator class — check cc_wrapper/cc_wrapper.py if
# the class name differs for your Scade One version/project (pattern is
# <operator>_<design>, same convention as Lab 3's wrapper classes).
sys.path.insert(0, str(Path(__file__).parent / WRAPPER_NAME))
from cc_wrapper import cruise_control_CC_design  # noqa: E402

cc = cruise_control_CC_design()

SCENARIOS_DIR, RESULTS_DIR, TOLERANCE = "scenarios", "results", 1e-3


def run_cycle(on, _set_flag, v_speed, brake, accel, res, set_point):
    """Set inputs, run one cycle, return throttle output."""
    cc.inputs.on, cc.inputs.v_speed = on, v_speed
    cc.inputs.brake, cc.inputs.accel, cc.inputs.res = brake, accel, res
    cc.inputs.set_point = set_point
    cc.cycle()
    return cc.outputs.throttle


def run_scenario(path):
    tid = os.path.splitext(os.path.basename(path))[0]
    cc.reset()
    trace, checks = [], []

    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            throttle = run_cycle(
                row["on"] == "True", row["set"] == "True", float(row["v_speed"]),
                float(row["brake"]), float(row["accel"]), row["res"] == "True",
                float(row["set_point"]),
            )
            trace.append({**row, "throttle": f"{throttle:.3f}"})
            if row["expected_throttle"]:
                expected = float(row["expected_throttle"])
                passed = abs(throttle - expected) <= TOLERANCE
                checks.append({
                    "tid": tid, "cycle": row["cycle"], "req": row["req"],
                    "note": row["note"], "expected": expected,
                    "actual": throttle, "status": "PASS" if passed else "FAIL",
                })

    with open(os.path.join(RESULTS_DIR, f"{tid}_trace.csv"), "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=trace[0].keys())
        writer.writeheader()
        writer.writerows(trace)

    return tid, trace, checks


if __name__ == "__main__":
    os.makedirs(RESULTS_DIR, exist_ok=True)
    all_checks = []

    for path in sorted(glob.glob(os.path.join(SCENARIOS_DIR, "*.csv"))):
        tid, trace, checks = run_scenario(path)
        all_checks.extend(checks)

    with open(os.path.join(RESULTS_DIR, "summary.csv"), "w", newline="") as f:
        fields = ["tid", "cycle", "req", "note", "expected", "actual", "status"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(all_checks)

    print("=" * 70)
    print("  VERIFICATION REPORT -- cruise_control (Scade One, scenario files)")
    print("=" * 70)
    for c in all_checks:
        print(f"  [{c['req']:8s}] {c['tid']:38s} | expected={c['expected']:.3f} "
              f"actual={c['actual']:.3f} | {c['status']}")
    n_fail = sum(1 for c in all_checks if c["status"] == "FAIL")
    print("=" * 70)
    print("VALIDATION: ALL REQUIREMENTS MET." if n_fail == 0
          else f"VALIDATION: ISSUES FOUND ({n_fail} failing).")
```

> **API note:** The exact class name and instantiation method depend on your Scade One version — check the generated wrapper file. The pattern above follows the `ansys.scadeone.core` API from the [reference documentation](https://innovationspace.ansys.com/knowledge/forums/topic/testing-scade-one-models-with-python/).

`results/summary.csv` is your traceability artifact for this lab — the direct equivalent of Lab 2's traceability matrix (Part 4, Activity 4C), except generated automatically from the `req` column in each scenario file instead of typed by hand.

### Activity 6E — Visualize Runtime Behaviour

The checkpoint rows in Activity 6D only assert the deterministic cases (`cc_disabled`/`cc_standby`, where `throttle == accel`). To evaluate the regulator while `cc_active` — where `throttle` changes gradually cycle by cycle as the PI controller converges — add a plotting step that turns each scenario's trace into a chart.

One chart isn't enough to read a scenario at a glance: `throttle`/`v_speed` alone don't show *why* the regulator behaved that way — you have to cross-reference the CSV to see when `on`/`set`/`res`/`brake` changed. Split the figure into two stacked subplots instead:

- **Top** — the dynamic, continuous quantities: `throttle`, `v_speed` and `set_point` (both in the same units, so they share an axis and are only distinguishable by line style), and `brake` on its own axis.
- **Bottom** — the discrete inputs/state that drive the automaton: the boolean inputs `on`/`set`/`res`, and the automaton's own state (`cc_disabled`/`cc_standby`/`cc_active`).

`set_point` is already in the trace as of Activity 6D — it's just the scenario CSV's own `set_point` column, carried through by `trace.append({**row, ...})`, no extra work needed. The automaton's actual internal state is different: it isn't observable through `cc.outputs` at all (only `throttle` is exposed), so it has to be **re-derived** in Python before it can be plotted, using the same guards as the Activity 7A transition table (`on`; `brake > 10.0 or accel > 10.0`; `res and brake < 10.0`). Treat that derived state as a plotting aid, not a verified model output — it's a second, independent implementation of the same guards, kept in sync by hand, not something read back from the generated model.

Update `run_cycle()` to also return the derived state, and thread it through `run_scenario()` into the trace:

```python
_prev_on, _cc_state = False, "active"


def run_cycle(on, _set_flag, v_speed, brake, accel, res, set_point):
    """Set inputs, run one cycle, return (throttle, state)."""
    global _prev_on, _cc_state
    if on and not _prev_on:
        _cc_state = "active"  # entering cc_enabled resets the inner state
    _prev_on = on

    if on:
        if brake > 10.0 or accel > 10.0:
            _cc_state = "standby"
        elif res and brake < 10.0:
            _cc_state = "active"
        state = _cc_state
    else:
        state = "disabled"

    cc.inputs.on, cc.inputs.v_speed = on, v_speed
    cc.inputs.brake, cc.inputs.accel, cc.inputs.res = brake, accel, res
    cc.inputs.set_point = set_point
    cc.cycle()
    return cc.outputs.throttle, state
```

In `run_scenario()`, unpack the extra return value, reset `_cc_state` alongside `_prev_on`, and store `state` in each trace row:

```python
_prev_on, _cc_state = False, "active"
...
throttle, state = run_cycle(
    row["on"] == "True", row["set"] == "True", float(row["v_speed"]),
    float(row["brake"]), float(row["accel"]), row["res"] == "True",
    float(row["set_point"]),
)
trace.append({**row, "throttle": f"{throttle:.3f}", "state": state})
```

Now add the two-subplot `plot_scenario()`:

```python
import matplotlib.pyplot as plt

PLOTS_DIR = os.path.join(RESULTS_DIR, "plots")
_STATE_LEVELS = ["disabled", "standby", "active"]


def plot_scenario(tid, trace):
    cycles = [int(r["cycle"]) for r in trace]
    throttle = [float(r["throttle"]) for r in trace]
    v_speed = [float(r["v_speed"]) for r in trace]
    set_point = [float(r["set_point"]) for r in trace]
    brake = [float(r["brake"]) for r in trace]
    on = [1 if r["on"] == "True" else 0 for r in trace]
    set_flag = [1 if r["set"] == "True" else 0 for r in trace]
    res = [1 if r["res"] == "True" else 0 for r in trace]
    state = [_STATE_LEVELS.index(r["state"]) for r in trace]

    fig, (ax1, ax3) = plt.subplots(2, 1, sharex=True, figsize=(7, 6))

    # Top: throttle, v_speed / set_point (same units, same axis), and brake.
    ax1.plot(cycles, throttle, color="tab:blue", label="throttle")
    ax1.set_ylabel("throttle", color="tab:blue")
    ax1.set_title(tid)

    ax2 = ax1.twinx()
    ax2.plot(cycles, v_speed, color="tab:orange", label="v_speed")
    ax2.plot(cycles, set_point, color="tab:orange", linestyle="--", label="set_point")
    ax2.set_ylabel("v_speed / set_point", color="tab:orange")
    ax2.legend(loc="upper left", fontsize=8)

    ax6 = ax1.twinx()
    ax6.spines["right"].set_position(("outward", 60))
    ax6.plot(cycles, brake, color="tab:brown", label="brake")
    ax6.set_ylabel("brake", color="tab:brown")

    # Bottom: boolean inputs (on/set/res) plus the derived cc state.
    ax3.step(cycles, on, where="post", color="tab:green", label="on")
    ax3.step(cycles, set_flag, where="post", color="tab:purple", label="set")
    ax3.step(cycles, res, where="post", color="tab:red", label="res")
    ax3.set_ylim(-0.2, 1.2)
    ax3.set_yticks([0, 1])
    ax3.set_ylabel("inputs (bool)")
    ax3.set_xlabel("cycle")
    ax3.legend(loc="upper left", fontsize=8)

    ax4 = ax3.twinx()
    ax4.step(cycles, state, where="post", color="tab:gray",
              linestyle="--", label="cc state")
    ax4.set_ylim(-0.2, len(_STATE_LEVELS) - 0.8)
    ax4.set_yticks(range(len(_STATE_LEVELS)))
    ax4.set_yticklabels(_STATE_LEVELS)
    ax4.set_ylabel("cc state (derived)")

    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS_DIR, f"{tid}.png"))
    plt.close(fig)
```

Call `plot_scenario(tid, trace)` at the end of `run_scenario()`, and create `PLOTS_DIR` alongside `RESULTS_DIR` in `__main__`. Each PNG has two stacked subplots sharing a cycle axis: `throttle`/`v_speed`/`set_point`/`brake` on top, `on`/`set`/`res`/derived `cc state` on the bottom — this is what lets you *see* dynamic behaviour (e.g. the regulator's gradual convergence toward `set_point` in `tc02_cc_active_regulates.png`, or exactly which cycle's `brake` spike flips the bottom chart's state trace from `active` to `standby` in `tc03_brake_suspends.png`) that a single expected-value assertion cannot capture.

Finally, have the script tell you exactly which files it produced, so you don't have to guess names or dig through `results/` by hand, and print progress **as each scenario runs** instead of staying silent until the final report — useful once you have more than a couple of scenario files, and essential once a run takes long enough that you want to know it's still making progress. Have `plot_scenario()` return the PNG path, have `run_scenario()` print a `[i/N] Running <tid> ...` line plus a per-scenario checkpoint summary and return both the trace CSV path and the plot path alongside `checks`, and collect everything (plus `results/summary.csv`) into a `generated_files` list printed at the end of `__main__`:

```python
def plot_scenario(tid, trace):
    ...
    plot_path = os.path.join(PLOTS_DIR, f"{tid}.png")
    fig.savefig(plot_path)
    plt.close(fig)
    return plot_path


def run_scenario(path, index=None, total=None):
    ...
    tid = os.path.splitext(os.path.basename(path))[0]
    prefix = f"[{index}/{total}] " if index else ""
    print(f"{prefix}Running {tid} ...")

    ...  # cc.reset(), the reset globals, and the cycle loop as before

    trace_path = os.path.join(RESULTS_DIR, f"{tid}_trace.csv")
    with open(trace_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=trace[0].keys())
        writer.writeheader()
        writer.writerows(trace)

    plot_path = plot_scenario(tid, trace)

    if checks:
        n_fail = sum(1 for c in checks if c["status"] == "FAIL")
        print(f"    {len(trace)} cycles, {len(checks)} checkpoint(s): "
              f"{len(checks) - n_fail} passed, {n_fail} failed")
    else:
        print(f"    {len(trace)} cycles, no checkpoints - see chart for regulator behaviour")

    return checks, [trace_path, plot_path]


if __name__ == "__main__":
    os.makedirs(PLOTS_DIR, exist_ok=True)
    all_checks, generated_files = [], []

    scenario_paths = sorted(glob.glob(os.path.join(SCENARIOS_DIR, "*.csv")))
    for i, path in enumerate(scenario_paths, start=1):
        checks, files = run_scenario(path, i, len(scenario_paths))
        all_checks.extend(checks)
        generated_files.extend(files)

    summary_path = os.path.join(RESULTS_DIR, "summary.csv")
    with open(summary_path, "w", newline="") as f:
        ...  # write all_checks as before
    generated_files.append(summary_path)

    # ... existing VERIFICATION REPORT / VALIDATION printout ...

    print("=" * 70)
    print("  GENERATED FILES -- inspect these for details")
    print("=" * 70)
    for f in generated_files:
        print(f"  {f}")
```

### Activity 6F — Run and Compare

Run:

```text
python evaluate_cc_full_report.py
```

<img src="img/python_run_eval.png" width="100%">

The script's own **GENERATED FILES** printout lists every trace CSV, plot PNG, and `results/summary.csv` it just wrote — use it to jump straight to the right file instead of browsing `results/` by hand. Inspect `results/summary.csv` (the PASS/FAIL traceability report) and the charts in `results/plots/`. Compare the summary to Lab 2's verification report. Write 2–3 sentences: what is the same, and what is different about testing via generated C plus scenario files vs. testing your Python implementation directly?

### Full script reference

The activities above built `evaluate_cc_full_report.py` up in pieces across Activities 6D-6F. The complete file is collapsed below for reference -- expand it to read the whole script in one place.

> **Why there's no live editor here (unlike Lab 2):** both scripts below import `cc_wrapper` -- a compiled native DLL produced by Scade One's code generator (Activities 6A/6B) -- and `evaluate_cc_full_report.py` additionally needs a local Scade One install (`ansys.scadeone.core`) and `matplotlib`. Running them means loading and calling into that DLL on your machine. A browser-based Python editor like Lab 2's (which runs Skulpt, a pure-Python-in-browser interpreter with no ability to load native DLLs or drive a local Scade One install) cannot do that, so these are shown as **read-only reference text** -- to actually run them, install Scade One, generate the wrapper (Activities 6A/6B), and run them locally as described above.

<details>
<summary><strong>evaluate_cc_full_report.py</strong> -- full script (click to expand)</summary>

<pre><code class="language-python"># evaluate_cc_full_report.py
# Instructor reference for Lab 4 Part 6 (Activities 6C-6F).
# Runs every scenario in scenarios/*.csv against the generated cruise_control
# wrapper, logs the per-cycle trace to results/&lt;tid&gt;_trace.csv, checks any
# expected_throttle checkpoints, writes a traceability summary to
# results/summary.csv, and plots each scenario&#x27;s dynamic behaviour to
# results/plots/&lt;tid&gt;.png.
#
# NOTE: the generated wrapper (cc_wrapper/cc_wrapper.py) exposes the
# cruise_control operator as a class named after the root operator and the
# design file it was generated from (cruise_control_CC_design here), with
# inputs/outputs grouped under .inputs / .outputs rather than as direct
# attributes. The exact class name and grouping depend on your Scade One
# version and the operator you target for code generation - check the
# generated wrapper file and adjust the import/instantiation below and
# run_cycle() accordingly, same caveat as lab.md&#x27;s Activity 6D.
#
# The cruise_control node takes set_point as a plain input rather than
# computing it internally (see assets/CC_design.swan). Each scenario CSV&#x27;s
# &quot;set_point&quot; column already encodes Activity 4E&#x27;s &quot;rising edge of on locks
# set_point = v_speed&quot; rule (worked out once when the scenario was authored),
# so this script just feeds that column straight into cc.inputs.set_point
# every cycle - no derivation logic needed here. The CSVs&#x27; &quot;set&quot; column is
# a separate thing: it is not part of this model&#x27;s interface (only &quot;on&quot; and
# &quot;res&quot; affect set_point/state) and is kept only for traceability/logging.
#
# The wrapper only exposes &quot;throttle&quot; as an output - the automaton&#x27;s actual
# state (cc_disabled/cc_active/cc_standby) is internal to the generated
# model and not observable through cc.outputs. The &quot;state&quot; column in the
# trace/plot is therefore NOT read from the model: it is a Python-side
# re-derivation of the state, driven off the same on/brake/accel/res guards
# as the Activity 7A transition table, kept only so the chart can show
# roughly where the automaton should be. Treat it as a plotting aid, not a
# verified model output - it can drift from the model&#x27;s real state if the
# guards above are ever changed in CC_design.swan without updating this file.
#
# Requires a local Scade One install + a regenerated wrapper; cannot be run
# in an environment without Scade One (see .agents/testing.md).

import csv
import glob
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from ansys.scadeone.core import ScadeOne
from ansys.scadeone.core.svc.pywrapper.python_wrapper import PythonWrapper

SCADE_INSTALL = r&quot;C:\Program Files\Ansys Inc\v261\Scade One Student\Scade One&quot;
PROJECT_DIR = r&quot;CruiseControl.sproj&quot;
WRAPPER_NAME = &quot;cc_wrapper&quot;

app = ScadeOne(install_dir=SCADE_INSTALL)
prj = app.load_project(PROJECT_DIR)
prj.load_jobs()
JOB_NAME = &quot;CodeGenerationJob_CC&quot;
gen = PythonWrapper(prj, JOB_NAME, output=WRAPPER_NAME)
gen.generate()

# Instantiate generated operator class - check cc_wrapper/cc_wrapper.py if
# the class name differs for your Scade One version/project (pattern is
# &lt;operator&gt;_&lt;design&gt;, same convention as Lab 3&#x27;s wrapper classes).
sys.path.insert(0, str(Path(__file__).parent / WRAPPER_NAME))
from cc_wrapper import cruise_control_CC_design  # noqa: E402

cc = cruise_control_CC_design()

SCENARIOS_DIR, RESULTS_DIR, TOLERANCE = &quot;scenarios&quot;, &quot;results&quot;, 1e-3
PLOTS_DIR = os.path.join(RESULTS_DIR, &quot;plots&quot;)

_prev_on, _cc_state = False, &quot;active&quot;


def run_cycle(on, _set_flag, v_speed, brake, accel, res, set_point):
    &quot;&quot;&quot;Set inputs, run one cycle, return (throttle, state).

    _set_flag (the scenario CSV&#x27;s &quot;set&quot; column) is not part of this model&#x27;s
    interface - see the NOTE at the top of this file - and is accepted only
    to keep the call site in run_scenario() self-documenting.

    state is re-derived in Python from the same guards as the Activity 7A
    transition table (on; brake &gt; 10.0 or accel &gt; 10.0; res and brake &lt;
    10.0) - see the NOTE at the top of this file for why this is a display
    aid, not a value read from the model.
    &quot;&quot;&quot;
    global _prev_on, _cc_state
    if on and not _prev_on:
        _cc_state = &quot;active&quot;  # entering cc_enabled resets the inner state
    _prev_on = on

    if on:
        if brake &gt; 10.0 or accel &gt; 10.0:
            _cc_state = &quot;standby&quot;
        elif res and brake &lt; 10.0:
            _cc_state = &quot;active&quot;
        state = _cc_state
    else:
        state = &quot;disabled&quot;

    cc.inputs.on, cc.inputs.v_speed = on, v_speed
    cc.inputs.brake, cc.inputs.accel, cc.inputs.res = brake, accel, res
    cc.inputs.set_point = set_point
    cc.cycle()
    return cc.outputs.throttle, state


_STATE_LEVELS = [&quot;disabled&quot;, &quot;standby&quot;, &quot;active&quot;]


def plot_scenario(tid, trace):
    cycles = [int(r[&quot;cycle&quot;]) for r in trace]
    throttle = [float(r[&quot;throttle&quot;]) for r in trace]
    v_speed = [float(r[&quot;v_speed&quot;]) for r in trace]
    set_point = [float(r[&quot;set_point&quot;]) for r in trace]
    brake = [float(r[&quot;brake&quot;]) for r in trace]
    on = [1 if r[&quot;on&quot;] == &quot;True&quot; else 0 for r in trace]
    set_flag = [1 if r[&quot;set&quot;] == &quot;True&quot; else 0 for r in trace]
    res = [1 if r[&quot;res&quot;] == &quot;True&quot; else 0 for r in trace]
    state = [_STATE_LEVELS.index(r[&quot;state&quot;]) for r in trace]

    fig, (ax1, ax3) = plt.subplots(2, 1, sharex=True, figsize=(7, 6))

    # Top: throttle, v_speed / set_point (same units, same axis), and brake.
    ax1.plot(cycles, throttle, color=&quot;tab:blue&quot;, label=&quot;throttle&quot;)
    ax1.set_ylabel(&quot;throttle&quot;, color=&quot;tab:blue&quot;)
    ax1.set_title(tid)

    ax2 = ax1.twinx()
    ax2.plot(cycles, v_speed, color=&quot;tab:orange&quot;, label=&quot;v_speed&quot;)
    ax2.plot(cycles, set_point, color=&quot;tab:orange&quot;, linestyle=&quot;--&quot;, label=&quot;set_point&quot;)
    ax2.set_ylabel(&quot;v_speed / set_point&quot;, color=&quot;tab:orange&quot;)
    ax2.legend(loc=&quot;upper left&quot;, fontsize=8)

    ax6 = ax1.twinx()
    ax6.spines[&quot;right&quot;].set_position((&quot;outward&quot;, 60))
    ax6.plot(cycles, brake, color=&quot;tab:brown&quot;, label=&quot;brake&quot;)
    ax6.set_ylabel(&quot;brake&quot;, color=&quot;tab:brown&quot;)

    # Bottom: boolean inputs (on/set/res) plus the derived cc state.
    ax3.step(cycles, on, where=&quot;post&quot;, color=&quot;tab:green&quot;, label=&quot;on&quot;)
    ax3.step(cycles, set_flag, where=&quot;post&quot;, color=&quot;tab:purple&quot;, label=&quot;set&quot;)
    ax3.step(cycles, res, where=&quot;post&quot;, color=&quot;tab:red&quot;, label=&quot;res&quot;)
    ax3.set_ylim(-0.2, 1.2)
    ax3.set_yticks([0, 1])
    ax3.set_ylabel(&quot;inputs (bool)&quot;)
    ax3.set_xlabel(&quot;cycle&quot;)
    ax3.legend(loc=&quot;upper left&quot;, fontsize=8)

    ax4 = ax3.twinx()
    ax4.step(cycles, state, where=&quot;post&quot;, color=&quot;tab:gray&quot;,
              linestyle=&quot;--&quot;, label=&quot;cc state&quot;)
    ax4.set_ylim(-0.2, len(_STATE_LEVELS) - 0.8)
    ax4.set_yticks(range(len(_STATE_LEVELS)))
    ax4.set_yticklabels(_STATE_LEVELS)
    ax4.set_ylabel(&quot;cc state (derived)&quot;)

    fig.tight_layout()
    plot_path = os.path.join(PLOTS_DIR, f&quot;{tid}.png&quot;)
    fig.savefig(plot_path)
    plt.close(fig)
    return plot_path


def run_scenario(path, index=None, total=None):
    global _prev_on, _cc_state
    tid = os.path.splitext(os.path.basename(path))[0]
    prefix = f&quot;[{index}/{total}] &quot; if index else &quot;&quot;
    print(f&quot;{prefix}Running {tid} ...&quot;)

    cc.reset()
    _prev_on, _cc_state = False, &quot;active&quot;
    trace, checks = [], []

    with open(path, newline=&quot;&quot;) as f:
        for row in csv.DictReader(f):
            throttle, state = run_cycle(
                row[&quot;on&quot;] == &quot;True&quot;, row[&quot;set&quot;] == &quot;True&quot;, float(row[&quot;v_speed&quot;]),
                float(row[&quot;brake&quot;]), float(row[&quot;accel&quot;]), row[&quot;res&quot;] == &quot;True&quot;,
                float(row[&quot;set_point&quot;]),
            )
            trace.append({**row, &quot;throttle&quot;: f&quot;{throttle:.3f}&quot;, &quot;state&quot;: state})
            if row[&quot;expected_throttle&quot;]:
                expected = float(row[&quot;expected_throttle&quot;])
                passed = abs(throttle - expected) &lt;= TOLERANCE
                checks.append({
                    &quot;tid&quot;: tid, &quot;cycle&quot;: row[&quot;cycle&quot;], &quot;req&quot;: row[&quot;req&quot;],
                    &quot;note&quot;: row[&quot;note&quot;], &quot;expected&quot;: expected,
                    &quot;actual&quot;: throttle, &quot;status&quot;: &quot;PASS&quot; if passed else &quot;FAIL&quot;,
                })

    trace_path = os.path.join(RESULTS_DIR, f&quot;{tid}_trace.csv&quot;)
    with open(trace_path, &quot;w&quot;, newline=&quot;&quot;) as f:
        writer = csv.DictWriter(f, fieldnames=trace[0].keys())
        writer.writeheader()
        writer.writerows(trace)

    plot_path = plot_scenario(tid, trace)

    if checks:
        n_fail = sum(1 for c in checks if c[&quot;status&quot;] == &quot;FAIL&quot;)
        print(f&quot;    {len(trace)} cycles, {len(checks)} checkpoint(s): &quot;
              f&quot;{len(checks) - n_fail} passed, {n_fail} failed&quot;)
    else:
        print(f&quot;    {len(trace)} cycles, no checkpoints - see chart for regulator behaviour&quot;)

    return checks, [trace_path, plot_path]


if __name__ == &quot;__main__&quot;:
    os.makedirs(PLOTS_DIR, exist_ok=True)
    all_checks = []
    generated_files = []

    scenario_paths = sorted(glob.glob(os.path.join(SCENARIOS_DIR, &quot;*.csv&quot;)))
    for i, path in enumerate(scenario_paths, start=1):
        checks, files = run_scenario(path, i, len(scenario_paths))
        all_checks.extend(checks)
        generated_files.extend(files)

    summary_path = os.path.join(RESULTS_DIR, &quot;summary.csv&quot;)
    with open(summary_path, &quot;w&quot;, newline=&quot;&quot;) as f:
        fields = [&quot;tid&quot;, &quot;cycle&quot;, &quot;req&quot;, &quot;note&quot;, &quot;expected&quot;, &quot;actual&quot;, &quot;status&quot;]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(all_checks)
    generated_files.append(summary_path)

    print(&quot;=&quot; * 70)
    print(&quot;  VERIFICATION REPORT -- cruise_control (Scade One, scenario files)&quot;)
    print(&quot;=&quot; * 70)
    for c in all_checks:
        print(f&quot;  [{c[&#x27;req&#x27;]:8s}] {c[&#x27;tid&#x27;]:38s} | expected={c[&#x27;expected&#x27;]:.3f} &quot;
              f&quot;actual={c[&#x27;actual&#x27;]:.3f} | {c[&#x27;status&#x27;]}&quot;)
    n_fail = sum(1 for c in all_checks if c[&quot;status&quot;] == &quot;FAIL&quot;)
    print(&quot;=&quot; * 70)
    print(&quot;VALIDATION: ALL REQUIREMENTS MET.&quot; if n_fail == 0
          else f&quot;VALIDATION: ISSUES FOUND ({n_fail} failing).&quot;)

    print(&quot;=&quot; * 70)
    print(&quot;  GENERATED FILES -- inspect these for details&quot;)
    print(&quot;=&quot; * 70)
    for f in generated_files:
        print(f&quot;  {f}&quot;)
</code></pre>

</details>

A lighter alternative ships alongside it: `evaluate_cc_quick_tester.py` drives the same generated `cc_wrapper` for 1000 cycles, using a small ad hoc Python integrator to stand in for `v_speed` (not the real `Car_design` plant), and just prints a live trace to the console -- no scenario files, no CSVs, no charts, no PASS/FAIL assertions. Useful as a quick sanity check right after code generation, before writing the scenario-driven evaluation above.

<details>
<summary><strong>evaluate_cc_quick_tester.py</strong> -- full script (click to expand)</summary>

<pre><code class="language-python">import time
from cc_wrapper.cc_wrapper import cruise_control_CC_design

# cc_wrapper.cc_wrapper only exposes the CC_design controller (class
# cruise_control_CC_design, inputs v_speed/brake/accel/on/res/set_point,
# output throttle) - it does not include the Car_design plant, so there is
# no generated vehicle to close the loop against. v_speed is therefore
# driven here by a small ad hoc Python integrator for demo purposes only;
# it is not the real Car_design.swan model (see evaluate_cc_full_report.py, which
# instead replays pre-computed v_speed traces from scenarios/*.csv).
m = cruise_control_CC_design()

t_switch = 200
v_speed = 0.0

for cycle in range(1000):

    m.inputs.accel = 70.0 if cycle &lt; t_switch else 0.0
    m.inputs.brake = 0.0

    # activate cruise control 110 km/h
    m.inputs.on = cycle &gt;= t_switch
    m.inputs.res = cycle == t_switch

    m.inputs.set_point = 110.0
    m.inputs.v_speed = v_speed

    m.cycle()

    # simplified plant: throttle accelerates, drag decelerates
    v_speed = max(0.0, v_speed + 0.02 * m.outputs.throttle - 0.01 * v_speed)

    print(
        cycle,
        &quot;speed:&quot;, str(int(v_speed)),
        &quot;throttle:&quot;, str(int(m.outputs.throttle)),
        &quot;cc:&quot;, str(m.inputs.on)
    )

    time.sleep(0.05)
</code></pre>

</details>

---

## Part 7 — Traceability & Reflection

### Activity 7A — Traceability in Scade One

In Lab 2 you maintained a traceability matrix as a Python comment. In Scade One, open the **Requirements** panel and link the following model elements to their REQ IDs — the same mechanism you already practiced in [Lab 3, Activities 2G and 4F](../lab3/#part-9-how-traceability-works-in-scade-one) on the Limiter and Counter:

| Model element | REQ |
|---------------|-----|
| The `cruise_control` node itself | REQ-01, REQ-02, REQ-04 (top-level: the whole state machine implements these) |
| Transition `cc_disabled` → `cc_enabled` (guard: `on`) | REQ-01 |
| Transition `cc_enabled` → `cc_disabled` (guard: `not on`) | REQ-01 |
| Transition `cc_active` → `cc_standby` (guard: `brake > 10.0 or accel > 10.0`) | REQ-02, REQ-04 |
| Transition `cc_standby` → `cc_active` (guard: `res and brake < 10.0`) | REQ-04 |
| The `regulator` node | REQ-07 |
| The `limiter` instances inside `regulator` | REQ-08 |

> This is what Lab 9 of the original SCADE Suite training covered. In Scade One the workflow is the same but integrated into the model editor.

**Check your own work against the reference model.** As explained in [Lab 3, Part 9](../lab3/#part-9-how-traceability-works-in-scade-one), linking a requirement writes a `#pragma requirement <ID> #end` annotation directly into the `.swan` source, right before the linked element. The reference `CC_design.swan` in this course's repository already has one such annotation on the top-level node:

```swan
node #pragma requirement reQ2 #end cruise_control (v_speed:float32; ...)
```

Look closely: this reads `reQ2`, not `REQ-02`. That's a real casing/spelling mismatch against this course's own canonical ID (`REQ-02`, used everywhere else — Lab 2, Lab 3, the `evaluate_cc_full_report.py` scenario CSVs' `req` column). Scade One doesn't validate pragma text, so this link *looks* present in the Requirements panel but won't match a search — or a script — looking for `REQ-02`. **Don't repeat this mistake in your own model:** after linking each requirement above, re-open the Requirements panel (or inspect the generated `.swan`) and confirm the ID text matches your Lab 3 spelling exactly, including the hyphen and the two-digit zero-padding (`REQ-02`, not `REQ2`, `Req-02`, or `reQ2`).

### Activity 7B — Reflection Quiz

<style>
  #reflection-quiz { margin-top: 1rem; }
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

<div id="reflection-quiz">
  <div class="quiz-q" data-correct="b">
    <strong>Q1 — Design phase: what changes when the state machine IS the implementation?</strong>
    <label class="quiz-option"><input type="radio" name="q1" value="a"><span>Designers can skip the requirements phase — the model auto-generates them</span></label>
    <label class="quiz-option"><input type="radio" name="q1" value="b"><span>The risk of the implementation drifting from the design is eliminated — changing the model changes what executes</span></label>
    <label class="quiz-option"><input type="radio" name="q1" value="c"><span>Code reviews become unnecessary since the graphical model is self-evidently correct</span></label>
    <label class="quiz-option"><input type="radio" name="q1" value="d"><span>Testing is replaced by static analysis of the state machine diagram</span></label>
  </div>
  <div class="quiz-q" data-correct="c">
    <strong>Q2 — What does Scenario S-03 (set=true, res=false, from not_regulating) verify?</strong>
    <label class="quiz-option"><input type="radio" name="q2" value="a"><span>That the regulator resumes using the speed stored by the set signal</span></label>
    <label class="quiz-option"><input type="radio" name="q2" value="b"><span>That the brake input correctly moves the system to not_regulating</span></label>
    <label class="quiz-option"><input type="radio" name="q2" value="c"><span>That explicit reactivation (res) is required to leave not_regulating — set alone must not be enough</span></label>
    <label class="quiz-option"><input type="radio" name="q2" value="d"><span>That the system turns off cleanly when on=false is applied after a suspension</span></label>
  </div>
  <div class="quiz-q" data-correct="b">
    <strong>Q3 — What does "certified code generator" mean under DO-178C / ISO 26262?</strong>
    <label class="quiz-option"><input type="radio" name="q3" value="a"><span>Each generated C file is manually reviewed by a certified engineer before use</span></label>
    <label class="quiz-option"><input type="radio" name="q3" value="b"><span>The generator toolchain has been formally qualified, so its C output is trusted without line-by-line review</span></label>
    <label class="quiz-option"><input type="radio" name="q3" value="c"><span>The certification applies to the model only — the generated code has no special status</span></label>
    <label class="quiz-option"><input type="radio" name="q3" value="d"><span>The C code is automatically flashed to and tested on target hardware during generation</span></label>
  </div>
  <div class="quiz-q" data-correct="c">
    <strong>Q4 — Which SDLC phase does Scade One most directly replace compared to Lab 2?</strong>
    <label class="quiz-option"><input type="radio" name="q4" value="a"><span>Requirements — the model auto-derives requirements from state transitions</span></label>
    <label class="quiz-option"><input type="radio" name="q4" value="b"><span>Verification — simulation is more thorough than manual test execution</span></label>
    <label class="quiz-option"><input type="radio" name="q4" value="c"><span>Implementation — certified C is generated from the model, removing the separate hand-coding step</span></label>
    <label class="quiz-option"><input type="radio" name="q4" value="d"><span>Deployment — Scade One directly programs embedded targets without an intermediate build</span></label>
  </div>
  <div>
    <button id="quiz-submit" type="button">Check Answers</button>
    <button id="quiz-reset" type="button">Try Again</button>
    <span id="quiz-score"></span>
  </div>
</div>

---

## Optional Extension — Closed-Loop Car Simulation

If you finish early, connect your completed `cruise_control` operator to the `car` plant model to observe closed-loop behaviour.

> As in **Project Structure** above: the `main` node you build here lives in the `Simulation` package, purely to let you watch `cruise_control` and `car` run together in the simulator. It is not part of the deliverable model and is not what Part 6 generates code from.

1. Open (or create) a `main` top-level node that instantiates both `cruise_control` and `car`
2. Wire the outputs of `cruise_control` into `car`:
   - `cruise_control.throttle * 100` → `car.throttle_percent` (same scaling as in Part 2)
3. Wire `car.speed` back into `cruise_control.v_speed` — this closes the feedback loop
4. Expose `on`, `brake`, `accel`, `res` as top-level inputs
5. Simulate: set `on = true`, `v_speed = 0`, press **Step** repeatedly and watch `car.speed` climb toward `set_point`

> This is the closed-loop simulation covered in Lab 11 of the original SCADE Suite training. The full PI regulator from Activity 4D is required for this to converge — the stub constant will not regulate speed.

---

## Connection to the Original SCADE Suite Training

This lab covers a simplified version of the full cruise control case study from the SCADE Suite training document (Labs 1–13). The mapping is:

| Original training lab | What you did in this lab |
|-----------------------|--------------------------|
| Lab 1 — System decomposition | Part 1 orientation + Part 3 interface design |
| Lab 4–5 — Operator design | Parts 3–4: cruise_control interface and state machine |
| Lab 6 — Regulation operator | Optional extension: PI regulator |
| Lab 8 — CruiseControl state machine | Part 4: cc_disabled / cc_enabled / cc_standby states |
| Lab 9 — Requirements traceability | Activity 7A: linking REQ IDs to model elements |
| Lab 11 — Closed-loop simulation | Parts 5–6: simulation and Python test script |

> **Key takeaway:** The full SCADE Suite training takes 13 labs across several days. Scade One modernises and integrates all of these into a single tool. What you built in this lab in 2–3 hours is the core of what safety engineers spend weeks on in industrial projects — the difference is scale, not concept.
