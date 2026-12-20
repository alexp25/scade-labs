# Laboratory 3 - Integrating AI Models into SCADE-Based Systems

In this laboratory, we continue the heart-sound classification application developed in the previous labs. We are going to keep WAV loading and preprocessing in Python, run the two previously exported neural networks in C and build a deterministic supervisor directly in the SCADE One graphical editor.

The supervisor will decide when an analysis may start, whether the returned scores are valid, whether the two models agree, and which result the application may display. We will first simulate these decisions using controlled inputs, then connect the generated supervisor to the Raspberry Pi application.

### Learning outcomes

- Define a small typed interface between AI inference and deterministic control logic.

- Build score validation and model comparison with graphical blocks and connections.

- Build and simulate an automaton with explicit request, result, disagreement and error behavior.

- Generate and compile a stateful supervisor, then call it from Python alongside the two C neural networks.

- Inject faults, inspect cycle traces, and measure the application on a Raspberry Pi 3 Model B with 1 GB RAM.

### Starting point

Use cnn_70_10_20_KT_7_convs and resnet50_murmur_detection from Laboratory 2. The latter is the truncated ResNet50 model ending at its retained early residual block and classification head. We will use the exported float32 candidates, with Normal = 0 and Murmur = 1, and configure the shared decision threshold in config.py. The initial setting THRESHOLD = 0.5 is editable; the SCADE operators receive it as an input.

Therefore, the neural networks are already trained, they are converted as SCADE One models, the equivalent C code was already generated and the Python wrappers are already generated for both Windows and Linux. This laboratory adds a new SCADE control model. No model is retrained. The current task is an educational integration prototype; agreement and deterministic control do not establish clinical validity or a certified medical system.

Work in src/SCADE_AI_labs/lab3. Its raspberry_pi directory contains an independent implementation. Do not edit or run the earlier Lab 2 Raspberry Pi application to complete this laboratory. Copy manually a WAV recording from the dataset into the new recording directory when you reach the deployment exercise.

## 1. AI inference and deterministic supervision

A trained classifier and a supervisor answer different questions. The classifier estimates a score from the recording. The supervisor decides whether the application is allowed to use that score at the current stage of the request. A reproducible inference calculation can still make a wrong prediction, so deterministic execution alone does not establish correctness of the classification.

### A score needs a communication contract

Our models return one float32 sigmoid score each. A score greater than or equal to the threshold input indicates Murmur; a smaller score indicates Normal. A usable response must belong to the current request, arrive before the deadline, contain the scores of both models and pass the numeric checks. A score is not automatically a calibrated probability.

The pair_ready flag means that both native calls returned and the payload is available. It does not mean that SCADE has accepted the scores. Keep availability and validity separate: pair_ready is an input from Python, whereas result_valid is an output from the supervisor.

### Comparing two models

For this exercise, the policy accepts a result only when both scores and threshold lie in \[0, 1\] and both threshold decisions are equal. We do not average scores or select whichever model is more confident. For example, with threshold = 0.5, scores 0.20 and 0.80 produce DISAGREEMENT, with class_id = -1 and result_valid = false. The application asks for review of the recording.

Two agreeing models can share the same errors because they use related data and the same recording pipeline. This comparison illustrates an explicit arbitration policy. It does not prove that the models are independent or that their agreement improves accuracy.

### Wrappers and external calls

| **Technique** | **Role in this laboratory** |
|----|----|
| Python wrapper around C | ctypes translates Python calls and tensors into the generated C interface. Lab 3 uses a small handwritten adapter for the two stateless network roots and an exported PyScadeOne wrapper for the stateful supervisor. |
| External C call from a SCADE model | An alternative architecture can declare an imported operator and supply a matching C implementation. Its interface, state, timing and linking must be defined. This is an extension, not an additional dependency of the main exercise. |
| Python orchestration | The implemented path coordinates native supervisor cycles and an isolated inference worker. No Python function is called from inside the SCADE model. |

## 2. Application architecture and execution

<figure>
<img src="assets/media/image1.png" alt="Python orchestration of the SCADE supervisor and two neural networks" />
<figcaption><p>Figure 1. The supervisor owns the decision policy. Python transports requests, scores and worker status.</p></figcaption>
</figure>

The parent Python process runs the generated supervisor while analysis is active. Its console prompt is blocking only between requests. Pressing Enter produces a one-cycle request pulse. The supervisor produces a one-cycle start_analysis pulse; Python then starts one worker process.

The worker loads one local WAV, applies the inherited preprocessing and renders one spectrogram. It prepares the CNN input and runs its C root, then prepares the ResNet input and runs that C root. The C calls are sequential. A large-stack thread inside the worker accommodates the native temporary arrays. Only the worker imports the scientific libraries and loads the network libraries.

After both calls, the worker returns the two raw scores. It does not decide which classification to accept. The parent process presents the pair of results to the supervisor and keeps the payload unchanged through the terminal state. It waits for the worker process to exit and collects its termination status before allowing another analysis. It then acknowledges the supervisor and clears the inputs for the next request.

### Deadline and execution limits

A monotonic Python timer measures from request submission, including process startup and scientific imports. When the configured deadline expires, Python asserts timed_out; SCADE One chooses the ERROR then. Python waits for the worker process to exit and collects its termination status before allowing another request to start. Using a process also allows a crashed C call to become a worker failure rather than a silent missing response.

We will measure the two-model pipeline again rather than inherit the single-model timing conclusion from Laboratory 2.

## 3. Requirements and decision policy

Use the following identifiers in the model and in the test report. These requirements specify this laboratory prototype and its host protocol.

| **ID** | **Required behavior** |
|----|----|
| AI3-01 | On initialization or reset, the supervisor shall be IDLE, with no valid result and class_id = -1. |
| AI3-02 | A one-cycle request in IDLE shall lead to exactly one STARTING cycle and one start_analysis pulse. Requests while busy or terminal shall not launch another analysis. |
| AI3-03 | The comparator shall mark the score pair valid only if both float32 scores and the float32 threshold satisfy 0.0 \<= value \<= 1.0. NaN, infinity and out-of-range values shall be rejected. |
| AI3-04 | Each score \>= threshold shall map to Murmur (1); every smaller valid score shall map to Normal (0). The host shall pass config.THRESHOLD to supervisor.threshold, connected to compare_models.threshold, and hold it unchanged until acknowledgment. |
| AI3-05 | While WAITING, a ready, valid and agreeing pair without a higher-priority fault shall lead to ACCEPTED and expose the common class with result_valid = true. |
| AI3-06 | While WAITING, a ready, valid and disagreeing pair shall lead to DISAGREEMENT, with result_valid = false and class_id = -1. |
| AI3-07 | A worker failure or a ready pair with an invalid score or threshold in WAITING shall lead to ERROR. Worker failure shall take priority over timeout and invalid data. |
| AI3-08 | When timed_out is asserted in WAITING, the supervisor shall reject a simultaneous otherwise acceptable pair. The host shall stop and collet the termination status of the worker before another request. |
| AI3-09 | Reset shall have highest transition priority in every state. Terminal states shall persist until acknowledge or reset. |
| AI3-10 | The host shall allow one outstanding request, clear old inputs before a new request and hold the request threshold and current response until acknowledgment. No unavailable or previous result shall be displayed as a new accepted class. |

Whenever result_valid is false, class_id must be -1. Never interpret -1 as Normal. DISAGREEMENT and ERROR are distinct outcomes even though both withhold a classification.

## 4. Create the supervisor operator

### 4.1. Define the supervisor interface

Create project AISupervisor under lab3/scade/AISupervisor. Add a Swan module named Supervision. In the module, create a node named supervisor and open it in the graphical editor. Use the interface names below exactly; the supplied Python adapter writes these names before each cycle.

### Inputs to supervisor

| **Input** | **Swan type** | **Meaning and host behavior** |
|----|----|----|
| request | bool | One-cycle pulse when Enter is pressed in IDLE. Clear on the next supervisor cycle. |
| reset | bool | One-cycle reset command. The console offers it between analyses. In simulation, test it from every state. |
| acknowledge | bool | One-cycle pulse after a terminal result has been displayed and its worker has been reaped. |
| pair_ready | bool | Both raw scores are available for this request. Initially false; hold true until acknowledgment once set. |
| worker_error | bool | WAV, preprocessing, loading, process or C-call failure. Hold true until acknowledgment. |
| timed_out | bool | The request deadline has expired. Hold true until acknowledgment. |
| cnn_score | float32 | Raw score from cnn_70_10_20_KT_7_convs. Initially 0.0; meaningful only with pair_ready. |
| resnet_score | float32 | Raw score from resnet50_murmur_detection. Initially 0.0; meaningful only with pair_ready. |
| threshold | float32 | Shared decision threshold from config.THRESHOLD, finite and in \[0, 1\]. Set before the request and hold unchanged through acknowledgment. |

At startup, you should initialize every Boolean to false and both scores to 0.0 in Python. Zero scores are placeholders until pair_ready is true. They are never accepted merely because they lie in the numeric range. Set the float32 input threshold from config.THRESHOLD before cycling the supervisor.

### Keep one response stable

This minimal model relies on a held response: after setting pair_ready, do not change either score, the request threshold or a fault flag until acknowledge/reset. The terminal state's class and error outputs are computed from those held inputs. This avoids additional latches in the first graphical exercise. If you later connect an asynchronous producer that overwrites inputs, add snapshot registers and request identifiers before removing this assumption.

No request identifier is needed in the supplied host because each request owns a separate worker and pipe, and that worker is gone before a new request starts. This assumption must be revisited if requests are queued or run in parallel.

### 4.2. Define the supervisor outputs

| **Output** | **Swan type** | **Meaning** |
|----|----|----|
| state_code | int32 | A public numeric state code defined by our model, independent of generated internal enum values. |
| start_analysis | bool | True in STARTING only. Python launches the worker on this output. |
| busy | bool | True in STARTING and WAITING; false in all other states. |
| result_valid | bool | True in ACCEPTED only. This is the permission to use class_id. |
| class_id | int32 | 0 = Normal or 1 = Murmur in ACCEPTED; -1 in every other state. |
| disagreement | bool | True in DISAGREEMENT only. The result is inconclusive. |
| error_code | int32 | 0 = NONE; 1 = WORKER_FAILURE; 2 = TIMEOUT; 3 = INVALID_SCORE_OR_THRESHOLD. Nonzero in ERROR only. |

### Create the graphical definitions

1\. Open the supervisor operator interface and add the nine inputs and seven outputs. Create Definition elements from the outputs. Select the operator kind as node, because supervisor retains state between cycles.

2\. The supervisor needs three local flows taken from another operator named compare_models which is going to be created: scores_valid: bool, same_class: bool and cnn_class: int32. Create the local variables with these names within the supervisor operator. The comparison operator also exposes resnet_class: int32 for simulation. You may create a local variable with the same name in the supervisor operator even if no state body is going to use it. Drag and drop the local variables in the graphical editor and create Definition elements for each one.

3\. Create expression elements containing the following constants with explicit types: -1_i32, 0_i32 through 5_i32.

## 5. Build the graphical model comparator

Inside Supervision, create a function named compare_models. Create the float32 inputs cnn_score, resnet_score and threshold. Create the outputs scores_valid: bool, same_class: bool, cnn_class: int32 and resnet_class: int32. We are going to build all comparisons and decisions directly in this diagram.

### Create and place the blocks

1\. Place input Expression elements named cnn_score, resnet_score and threshold on the left. Fan each score out to its numeric-range and classification comparisons. Fan threshold out to both classification comparisons and its own numeric-range checks.

2\. Create four constant Expression elements with explicit data types: 0.0_f32, 1.0_f32, 0_i32 and 1_i32.

3\. Check whether “cnn_score” and “resnet_score” are between 0.0_f32 and 1.0_f32. For each one use a “\<=” and a “\>=” block connected to a logical AND block. These will produce cnn_in_range and resnet_in_range respectively. Check the threshold with the same \>= 0.0_f32 and \<= 1.0_f32 comparisons and a logical AND block. Create a local boolean variable named threshold_in_range and use it as the result of this comparison.

4\. Combine cnn_in_range and resnet_in_range with a logical AND block. Connect that result and threshold_in_range to another AND block, then connect its output to the scores_valid Definition. Thus an invalid threshold also prevents acceptance.

5\. Check whether cnn_score and resnet_score are greater than or equal to threshold. Create the local variables cnn_positive and resnet_positive and connect the outputs of the “\>=” blocks to them.

6\. Use if/then/else blocks for defining cnn_class and resnet_class. If cnn_positive is True, then cnn_class takes the value 1_i32. Otherwise, it takes the value 0_i32. Do it for resnet_positive analogously.

7\. Use an “equal” block to check whether cnn_class and resnet_class are equal. Save the output of the block inside same_class output variable.

### Mathematical behavior

``` text
cnn_in_range = (cnn_score >= 0.0_f32) and (cnn_score <= 1.0_f32)
resnet_in_range = (resnet_score >= 0.0_f32) and (resnet_score <= 1.0_f32)
threshold_in_range = (threshold >= 0.0_f32) and (threshold <= 1.0_f32)
scores_valid = cnn_in_range and resnet_in_range and threshold_in_range
cnn_positive = cnn_score >= threshold
resnet_positive = resnet_score >= threshold
cnn_class = if cnn_positive then 1_i32 else 0_i32
resnet_class = if resnet_positive then 1_i32 else 0_i32
same_class = cnn_class = resnet_class
```

You can see below a part of the implementation of the operator compare_models in SCADE One.

![Graphical numeric checks and threshold comparisons in compare_models](assets/media/image2.png)

### Numeric validity must precede acceptance

The selectors may still produce an integer for invalid scores or threshold. That value is only an intermediate calculation. A WAITING transition is going to require scores_valid before it can reach ACCEPTED or DISAGREEMENT. For example, with threshold = 0.5, scores NaN and 0.20 must produce ERROR, even if the intermediate classes happen to be equal.

Build/check compare_models now. Simulate (cnn_score, resnet_score, threshold) = (0.20, 0.30, 0.5), (0.80, 0.70, 0.4), (0.20, 0.80, 0.3), (0.50, 0.50, 0.55) and (-0.10, 0.30, 0.5). Expected pairs of (scores_valid, same_class) are (true, true), (true, true), (true, false), (true, true) and (false, true). The final example demonstrates why class agreement alone is insufficient.

## 6. Connect the comparator and create the state machine

1\. Open the diagram of the supervisor operator. Place one instance block of Supervision::compare_models outside the automaton so it is evaluated every supervisor cycle.

2\. Connect the inputs cnn_score, resnet_score and threshold of the supervisor operator to the corresponding inputs of the compare_models instance. Connect the four outputs (scores_valid, same_class, cnn_class and resnet_class) to the corresponding four local variables defined earlier.

![Connections from supervisor inputs to compare_models outputs](assets/media/image3.png)

3\. Add one automaton block for creating the state machine. Create six states: IDLE, STARTING, WAITING, ACCEPTED, DISAGREEMENT and ERROR. Set IDLE as the only initial state in its properties.

4\. Arrange the states according to the image below. The transitions between the states will be detailed in section 8. Don’t draw them yet.

![Overview of the six supervisor states](assets/media/image4.png)

The module contains a function for the score calculation and a node for the state machine. The neural networks themselves remain external C computations called by Python. Do not place the complete CNNs inside the supervisor's logical cycle for this exercise.

Create transitions by starting from a source state's connection arrow and finishing on the target state's edge. Enter the guard above the transition. Open its properties to set kind, priority and Restart mode explicitly. These operations are described in Ansys's Creating Automatons guide.

## 7 Define the body of every state

| **State** | **state_code** | **start_analysis** | **busy** | **result_valid** | **disagreement** | **class_id** | **error_code** |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| IDLE | 0_i32 | false | false | false | false | -1_i32 | 0_i32 |
| STARTING | 1_i32 | true | true | false | false | -1_i32 | 0_i32 |
| WAITING | 2_i32 | false | true | false | false | -1_i32 | 0_i32 |
| ACCEPTED | 3_i32 | false | false | true | false | cnn_class local flow | 0_i32 |
| DISAGREEMENT | 4_i32 | false | false | false | true | -1_i32 | 0_i32 |
| ERROR | 5_i32 | false | false | false | false | -1_i32 | Error selector described below |

In each state's inner diagram, place seven output Definitions using the supervisor output names. For a constant output place a typed constant Expression and connect it to the matching Definition of the output. The automaton selects one set of definitions per cycle. Do not add a second driver for those outputs in the parent diagram.

### ACCEPTED and ERROR need two additional connections

In ACCEPTED, place an Expression reading the local variable cnn_class and wire it to class_id. It is also the ResNet class because the entry guard requires same_class. Keep the two input scores and threshold unchanged until acknowledgment so this class remains stable.

In ERROR, build two nested if-then-else selectors. The inner selector uses timed_out as its condition, 2_i32 as its true input and 3_i32 as its false input. The outer selector uses worker_error as its condition, 1_i32 as its true input and the inner selector output as its false input. Connect the outer output to error_code.

``` text
if worker_error then 1_i32 else (if timed_out then 2_i32 else 3_i32)
```

Both fault flags are held by Python until acknowledgment. An invalid score or threshold is the remaining entry reason when neither flag is true. Transition priority and error selection use the same order: reset, worker failure, timeout, invalid data, then disagreement/agreement.

## 8 Draw all transitions and set their priorities

Use Restart mode for every target. No transition actions or final states are needed. For a source with several strong transitions, a smaller priority number has precedence. The same priority number may be used for a weak transition because strong transitions are evaluated first. Be careful while drawing the transitions. The state machine will start looking very loaded and it’s going to be difficult to follow each transition later.

| **Source** | **Target** | **Kind and priority** | **Guard** |
|----|----|----|----|
| IDLE | IDLE | Strong 1 | reset |
| IDLE | STARTING | Weak 1 | request |
| STARTING | IDLE | Strong 1 | reset |
| STARTING | WAITING | Weak 1 | true |
| WAITING | IDLE | Strong 1 | reset |
| WAITING | ERROR | Strong 2 | worker_error |
| WAITING | ERROR | Strong 3 | timed_out |
| WAITING | ERROR | Strong 4 | pair_ready and not scores_valid |
| WAITING | DISAGREEMENT | Strong 5 | pair_ready and scores_valid and not same_class |
| WAITING | ACCEPTED | Strong 6 | pair_ready and scores_valid and same_class |
| ACCEPTED | IDLE | Strong 1 | reset |
| ACCEPTED | IDLE | Strong 2 | acknowledge |
| DISAGREEMENT | IDLE | Strong 1 | reset |
| DISAGREEMENT | IDLE | Strong 2 | acknowledge |
| ERROR | IDLE | Strong 1 | reset |
| ERROR | IDLE | Strong 2 | acknowledge |

With no true outgoing guard, remain in the current state. Do not draw transitions mediated by “request” from WAITING or terminal states. Acknowledge is intentionally ignored while busy. The console does not offer cancellation during an analysis; reset while busy is tested at the model level only.

After implementing the state machine, it should look like this :

![Graphical supervisor automaton in SCADE One](assets/media/image5.png)

**Understand the cycle timing**

A weak transition evaluates the source body now and selects the target for the next cycle. A strong transition selects and evaluates the target body in the current cycle. At most one transition fires per cycle. These distinctions determine exactly when Python observes start_analysis and result_valid.

IDLE to STARTING is weak, and STARTING to WAITING is weak. Therefore STARTING is evaluated once and produces one launch pulse. Making IDLE to STARTING strong would change this timing: its strong entry suppresses the outgoing weak transition in that cycle and can make STARTING last an extra cycle. Keep the kinds in the table.

**Example of normal request with an agreeing response :**

| **Tick** | **Inputs changed before cycle** | **State output** | **Important outputs** |
|----|----|----|----|
| 0 | All defaults; threshold=0.5 held through tick 6 | IDLE | start=false; valid=false; class=-1 |
| 1 | request=true | IDLE | Weak transition selects STARTING |
| 2 | request=false | STARTING | start=true; launch worker once |
| 3 | No response yet | WAITING | busy=true; valid=false |
| 4 | pair_ready=true; scores=0.20, 0.30 | ACCEPTED | valid=true; class=0 this cycle |
| 5 | Hold response unchanged | ACCEPTED | valid=true; class=0 |
| 6 | acknowledge=true; hold response | IDLE | valid=false; class=-1 |
| 7 | Clear all inputs | IDLE | Ready; set threshold from config before the next request |

If the worker already returned before tick 3, its strong decision can make ACCEPTED or DISAGREEMENT the active state at tick 3. The trace may then show IDLE, STARTING, ACCEPTED with no displayed WAITING cycle. The selected WAITING state was still the source of the decision.

**Proposed exercises :**

1\. Simulate the above example and check if the state machine you implemented has the same behavior.

2\. With threshold = 0.5 held in WAITING, set pair_ready=true with scores 0.80 and 0.70 and timed_out=true. Expect ERROR and error_code=2 immediately. Add worker_error=true and expect error_code=1. Add reset=true and expect IDLE, error_code=0 and class_id=-1. This exercise checks the ordering of overlapping guards.

## 9. Simulate the graphical model before exporting

Build/check the project and resolve all typing, multiple-definition and initialization errors. Create a simulation job or harness for Supervision::supervisor using the workflow available in your installed release. Observe every input, the comparator locals and all seven public outputs. For the original score examples in this section and Section 8, explicitly set threshold = 0.5 and keep it stable through acknowledgment.

1\. Reset the operator and apply the tick sequence from Section 8. Keep request high for one cycle only. Confirm that start_analysis is high once.

2\. Repeat the request with scores 0.80 and 0.70. Confirm ACCEPTED, class_id=1 and result_valid=true.

3\. Repeat with 0.20 and 0.80, then reverse the models. Both requests must reach DISAGREEMENT, with no usable class.

4\. Test exactly 0.50 and 0.50, then 0.499 and 0.50. The first pair is accepted as Murmur; the second disagrees. Then set threshold = 0.625 for a new request and test scores 0.625 and 0.625: expect Murmur. With threshold = 0.75, scores 0.60 and 0.70 must both classify as Normal.

5\. Supply a ready pair containing -0.10 or 1.10. Confirm ERROR, error_code=3.

6\. Set worker_error without pair_ready, then repeat with timed_out. Confirm error codes 1 and 2. Test the simultaneous-signal priorities from Section 8.

7\. Pulse request and acknowledge while WAITING. Neither may start a second analysis or end the request. Hold a terminal response for several cycles; acknowledge must return to IDLE.

8\. Apply reset from each state. Then make a new request with pair_ready=false, even if the old numeric scores remain visible. Confirm no class is valid until a new ready response arrives.

## 10 Generate the supervisor C and Python wrapper

Perform this section on the Windows computer with SCADE One installed. The Pi will only compile and run the already generated sources.

1\. Create a Code Generation job named CodeGenerationJob_supervisor and select Supervision::supervisor as its sole root. Keep the default interface with separate inputs and outputs, which the Python wrapper supports. The job grapf should look like this :\
\
![Supervisor code-generation job properties](assets/media/image6.png)

2\. Run the job successfully. Record its actual jobs/codegen\_... directory name. It is not necessarily the same as the IDE job name.

3\. From lab3/scade, run generate_wrapper.py using your installed Scade One path and job name. Use the PyScadeOne environment compatible with that installed release.

``` text
py -3 generate_wrapper.py --install "C:\Program Files\Ansys Inc\v261\Scade One Student\Scade One"
```

If you named the code generation job differently, then add the parameter –job “\<code generation job name\>” to the previous command.

The supplied script loads AISupervisor/AISupervisor.sproj, loads its jobs and invokes PythonWrapper with output='supervisor_wrapper'. It follows the existing repository API. Inspect the exported proxy: its root class should be supervisor_Supervision and its public inputs/outputs should match Section 4. If your release changes naming, update the corresponding config.py fields rather than editing generated originals.

### Transfer the complete sources

``` text
lab3/scade/
  AISupervisor/AISupervisor.sproj
  AISupervisor/assets/Supervision.swan
  AISupervisor/jobs/<actual codegen ID>/out/code/*.c
  AISupervisor/jobs/<actual codegen ID>/out/code/*.h
  supervisor_wrapper/supervisor_wrapper.py
  supervisor_wrapper/supervisor_wrapper.c
  supervisor_wrapper/swan_config.h
  supervisor_wrapper/<other generated export files>
```

Transfer the entire generated code and wrapper directories rather than only the root C file. Retain the original headers, manifests and Windows files unchanged. Use your own branch, USB storage or a separate archive. Local student exports are ignored by lab3/scade/.gitignore; for Git transfer, deliberately add the required export directories on your own branch and verify the included files before committing.

A stateful supervisor needs its generated allocation, initialization and reset support. Unlike the two stateless NN roots, it cannot be integrated by simply discarding the wrapper allocation helper. Our native build includes supervisor_wrapper.c and preserves its context pointer API.

## 11 Prepare the Raspberry Pi application

Use the same Raspberry Pi 3 Model B and 64-bit OS as in Laboratory 2. Open the repository on the Pi and change to src/SCADE_AI_labs/lab3/raspberry_pi. All commands below will be run from that directory unless stated otherwise.

``` text
uname -m
getconf LONG_BIT
sudo apt update
sudo apt install --no-install-recommends build-essential file time \
  python3-venv python3-pip libsndfile1 python3-numpy \
  python3-scipy python3-matplotlib
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install --only-binary=:all: "librosa>=0.10"
. .venv/bin/activate
```

Expect aarch64 and 64. If a working environment already contains the required scientific packages, you may activate it instead. This laboratory does not need TensorFlow, Keras or the Scade One API on the Pi. Binary-only installation avoids accidentally compiling large scientific dependencies on the 1 GB board; if no wheel matches, record the package, Python version and OS architecture before changing the environment.

### Set the paths

Copy an unfiltered local dataset WAV to raspberry_pi/recordings/recording.wav. Alternatively, supply --wav /absolute/path/to/recording.wav at runtime. Do not copy the Lab 2 Pi implementation or its generated local output directories.

In config.py, set SUPERVISOR_JOB to the actual codegen directory from the Windows project. Confirm SUPERVISOR_PROJECT, SUPERVISOR_EXPORT, SUPERVISOR_MODULE and SUPERVISOR_CLASS. Keep the same module and operator names from the modeling instructions to avoid unnecessary configuration changes. Set THRESHOLD in this same file, using validation data to choose its value. run.py snapshots and validates it at each request, converts it to float32 and supplies supervisor.threshold on every cycle; the model wires this input directly to compare_models.threshold. Restart the application after editing config.py.

``` python
SUPERVISOR_JOB = "codegen_<your actual ID>"
SUPERVISOR_MODULE = "supervisor_wrapper"
SUPERVISOR_CLASS = "supervisor_Supervision"
THRESHOLD = 0.5  # Editable shared threshold; passed into SCADE
TICK_SECONDS = 0.1
TIMEOUT_SECONDS = 60.0
```

The two NN job IDs are already configured from the supplied Lab 2 generated projects. Their roots are stateless and their array layouts were inspected from the original C headers and generated proxies. The original source wrapper folders use the spelling Wrappper\_\<model\> with three letters p; this is retained in the builder's read-only paths.

## 12 Compile and check the native components

``` text
python3 build_native.py --target models --check
python3 build_native.py --target models
python3 check_models.py
python3 build_native.py --target supervisor --check
python3 build_native.py --target supervisor
python3 check_supervisor.py
```

The --check commands inspect available inputs without compiling or writing. The models target reads the original generated NN jobs and their constants/math resources directly. The supervisor target reads your new generated job and allocation helper. Every library is compiled sequentially with C99, -O2 and position-independent code; Linux links shared libraries with unresolved-symbol checking and libm.

For the supervisor's Windows allocation helper, the compiler disables the \_\_declspec export annotation for this target build. The builder does not rewrite the generated C. It creates a target-local Python proxy copy with its DLL path changed to the new shared library and the cycle/reset return declarations corrected to void. Its allocation function still returns a pointer. If the expected proxy pattern differs, the builder stops and asks you to inspect the actual export.

| **Component**      | **Target-local output under raspberry_pi/generated**  |
|--------------------|-------------------------------------------------------|
| CNN                | cnn_70_10_20_KT_7_convs/libmodel.so                   |
| Truncated ResNet50 | resnet50_murmur_detection/libmodel.so                 |
| Supervisor         | supervisor/libsupervisor.so and supervisor_wrapper.py |

``` text
find generated -name '*.so' -exec file {} \;
```

On the Pi, expect Linux ELF ARM aarch64 libraries. A Windows DLL or macOS dylib cannot run there.

check_models.py transfers zero tensors through the real C roots and checks that the returned scores are finite and in range. This confirms the native call path only. check_supervisor.py runs controlled cycle sequences against your generated supervisor and writes results/supervisor_native.csv. A failed assertion identifies the test, tick, field, expected value and actual outputs.

For preparation without a SCADE export, python3 check_supervisor.py --reference tests the executable Python specification and writes a separately named reference CSV. The ordinary application and default check never silently substitute this specification for the generated SCADE model.

## 13. Review the Python source files and model boundary

| **File** | **What to inspect** |
|----|----|
| config.py | Two model profiles, paths, public supervisor field names, shared THRESHOLD, tick and deadline settings. |
| audio.py | Independent implementation of the inherited WAV, filter, STFT, plot and tensor transformations. |
| native_models.py | Handwritten ctypes C wrapper, typed tensor pointers and sequential C calls on a 64 MiB native thread stack. |
| supervisor.py | Load the generated proxy, create one context, reset once, set every input, including threshold and call exactly one cycle per tick. |
| run.py | Console requests, isolated worker, held response, monotonic deadline, native decisions and CSV trace. |
| build_native.py | Compile original generated sources to new Lab 3 outputs. No dependency on the earlier Pi application. |
| check_supervisor.py | The same requirement checks can target the generated supervisor or the explicitly selected Python specification. |
| check_pipeline.py | Synthetic audio and host process checks using the reference specification; not evidence of SCADE execution. |

### A small wrapper is enough for the stateless networks

The NN C roots each take a pointer to a fixed-size float32 tensor and a pointer to one float32 output array. native_models.py declares these argument types and restype=None, copies a contiguous tensor, calls the root and reads output\[0\]. The actual root symbol is \<model_name\>\_\<model_name\>. There is no model context or reset operation for these two exported networks.

The supervisor is different: its proxy creates native state and retains it across cycles. Instantiate Supervisor once, reset at startup, and reuse it for all ticks and requests. Recreating it for every tick would repeatedly return to IDLE and prevent the state machine from progressing.

Python performs no threshold arbitration in the application. It transfers the configured threshold and both raw scores, prints them as diagnostics and uses result_valid, class_id, disagreement and error_code returned by SCADE. The independent Python specification exists solely to exercise the protocol and expected behavior before the graphical export is available. Threshold selection remains a configuration decision; threshold comparisons and agreement remain in SCADE.

### How to read the application

Read config.py, audio.py and native_models.py first to follow the data. Then read supervisor.py and run.py to follow the request protocol. Finally, inspect the build and verification scripts. Unless a different folder is stated, filenames below refer to lab3/raspberry_pi. Functions nested inside other functions are included because they explain how work and errors cross thread or process boundaries.

In Laboratory 2, run.py selected one model, called run_inference(), and used inference.classify(score, config.THRESHOLD) to obtain the label in Python. In Laboratory 3, Python obtains two raw scores and supplies them, the request threshold and status flags to the generated SCADE supervisor. The comparator SCADE One model checks numeric validity and class agreement. The supervisor decides when a result may be accepted, withheld or reported as an error.

### config.py

keeps the editable settings and public interface names in one place. MODELS registers the CNN first and ResNet second, with their C job IDs and channel counts. That order is also the order of the returned score pair. The file defines recording and generated-artifact paths, THRESHOLD, STACK_MIB, TICK_SECONDS, TIMEOUT_SECONDS, INPUT_DEFAULTS, OUTPUT_FIELDS and readable state/error names. The NN output names record export metadata.

The method infer() reads the scalar output buffer directly.

The configured_threshold() method reads THRESHOLD, converts it to a Python float and reject NaN, infinity or values outside \[0, 1\]. Returns ctypes.c_float(value).value so the host holds the same float32 value that SCADE will compare. run.py calls it before the first tick, at each new analysis and on a console reset. Changing config.py requires restarting the program; the application does not reload the file while running.

Compared with Laboratory 2: MODEL_NAME no longer selects a single network for an analysis. Both registered models are used. THRESHOLD remains configurable, but its decision is applied in SCADE. The tick interval, request deadline, supervisor export settings and public input/output dictionaries support the new state-machine interface. TIMEOUT_SECONDS is an active request deadline; the earlier TIME_LIMIT_SECONDS was used to report whether a completed run met its target.

### audio.py

turns the local WAV into one shared spectrogram image and then creates the two tensor formats expected by the existing networks. This module has no request-state or classification logic. Its scientific imports occur inside the functions so importing the host modules does not load the audio/plotting stack into the parent process.

make_spectrogram(path): load mono audio at the original sample rate with librosa, reject empty/nonfinite audio and rates at or below 1200 Hz, and calculate the recording duration. Apply the inherited order 11, 600 Hz Butterworth low pass filter . Compute the STFT with n_fft=8192, hop_length=512 and win_length=8192, then convert magnitudes to decibels relative to their maximum. Render the original decorated 600 x 400 RGB plot using the noninteractive Agg backend. Close the figure even if rendering fails. Returns the pixels of the spectrogram, the duration of the recording and its sample rate.

make_input(pixels, channels): convert the RGB plot to integer grayscale using the inherited coefficients, resize it to 64 x 64 using half-pixel bilinear interpolation, and divide by 255. For channels=1, return the CNN tensor with shape (64, 64, 1). For channels=3, it replicate grayscale, restores the 0-255 scale and subtracts the ImageNet ResNet BGR means \[103.939, 116.779, 123.68\]. Reject unsupported channel counts or nonfinite tensors and return a contiguous float32 array.

Compared with Laboratory 2: make_spectrogram() brings together load_recording(), filter_recording()/butter_low_pass(), spectrogram_db() and render_spectrogram(); make_input() brings together resize_bilinear() and prepare_model_input(). These are independent Lab 3 implementations. The preprocessing contract is retained. The important integration change is sharing one rendered plot between the two network preparations instead of preparing only the selected model. Adding the supervisor does not require changing the networks' input values.

### native_models.py

Role: provide a small handwritten ctypes bridge to the two inspected, stateless C roots. The process worker uses this module for real inference. It returns scores and timings, leaving score validity, threshold comparisons and agreement to SCADE.

infer(name, image): check that the image has shape (64, 64, channels) for the chosen profile. Load generated/\<model\>/libmodel.so on Linux, find the \<model_name\>\_\<model_name\> symbol, and declare its tensor-pointer and one-element output-pointer arguments. Set restype=None because the C function returns void. Copy contiguous float32 image data into the fixed-size ctypes tensor, call C and return (raw_score, c_call_seconds). The measured interval covers the C call, not library loading or preprocessing. These stateless NN roots have no context allocation or reset call.

analyse_pair(path): call make_spectrogram() once and prepare a result dictionary containing recording duration, sample rate, scores and C-call times. Temporarily set the stack size for a newly created thread to STACK_MIB, start the thread and restore the previous stack setting. Wait for the thread to finish and re-raise any captured exception. Return the completed dictionary, with scores ordered CNN then ResNet.

work(), nested in analyse_pair(): iterate over MODELS, create each network's input tensor, call infer(), append the score and C-call duration, and release the temporary image before the next network. Catch exceptions into the shared errors list so analyse_pair() can raise them in the calling thread. Both C calls run sequentially on this one large-stack thread; the thread does not cycle the supervisor.

### supervisor.py

Role: adapt the generated, stateful supervisor proxy to a small tick(inputs) interface. This file is maintained Python code; it is different from the generated supervisor_wrapper.py. Keep one Supervisor instance across ticks and requests so the C state persists.

Supervisor.\_\_init\_\_(): locate the target-local proxy in generated/supervisor, fail if it is missing, import it from that exact path, instantiate the class named by SUPERVISOR_CLASS and call its reset() method. Construction allocates the native context through the generated proxy. This method does not fall back to the Python reference model when the export is missing.

Supervisor.tick(inputs): visit every field in INPUT_DEFAULTS, verify that the generated proxy exposes it, and assign either the supplied value or its configured default. This includes threshold on every cycle. Call operator.cycle() exactly once, then return a dictionary containing the seven OUTPUT_FIELDS. Inputs omitted from this call receive defaults; the adapter itself does not remember a previous input payload. run.analyse() therefore keeps the full current payload in its own dictionary.

### run.py

Role: connect console requests, the stateful supervisor and one inference process. The parent cycles the supervisor while the child performs the long audio and NN work. SCENARIOS supplies fixed test scores for normal, murmur, disagree and invalid; boundary uses the held request threshold for both scores. Changing THRESHOLD can change fixed-score scenario outcomes.

worker(send, wav, scenario, threshold): run in the spawned child process. For a real request, import analyse_pair() and process the WAV. For controlled scenarios, inject scores, raise an error, or wait long enough to trigger the parent deadline. Send a dictionary through the pipe: ok=True with the result, or ok=False with an exception description. Close the sending end in finally. The threshold argument is used for the boundary scenario; real NN inference returns raw scores without classifying them.

stop_worker(process): if a child was started, first join it briefly to collect normal completion. If it is still alive, terminate it and join again; if necessary, kill it and join without a timeout. Joining collects the child's exit status and releases its process resources, which is what reaping the worker means. Cleanup completes before another request is allowed. This method does not decide the SCADE error code.

analyse(supervisor, wav, scenario, timeout): create fresh inputs, snapshot the validated float32 threshold and pulse request for one cycle. Start a monotonic timer. On each iteration, assert timed_out if the deadline has expired, poll for a result or worker failure, and call supervisor.tick(inputs). Record all public inputs and outputs, then clear request. When SCADE asserts start_analysis, create exactly one spawned process and its one-way pipe. Continue ticking until SCADE reports ACCEPTED, DISAGREEMENT or ERROR.

analyse() completion: always stop/reap the worker and close the receiving pipe, including after an exception or Ctrl+C. On normal terminal completion, print the native decision, raw scores and available timings, then write results/trace\_\<timestamp\>.csv. Keep scores, threshold, readiness and fault flags unchanged through the acknowledgment tick. Acknowledge only after worker cleanup and return the terminal output dictionary. The CSV ends at the terminal decision; the acknowledgment tick is not appended. Elapsed request time includes cleanup, while the deadline is checked during the polling loop.

main(): parse --wav, --scenario, --timeout and --once; check positive deadline/tick settings and validate the threshold. Create one native Supervisor, perform an initial tick, then either analyse once or handle the console loop. Enter requests an analysis, r resets between requests and q exits. Reuse the same supervisor for later requests. The console does not accept a reset command while analyse() is running.

Compared with Laboratory 2: the old runner performed one synchronous, single-model analysis and classified its score in Python. The Lab 3 runner adds repeated requests, an isolated inference process, periodic supervisor calls, held response data, an enforced timeout, terminal acknowledgment and CSV traces. It displays the class returned by SCADE only when result_valid is true. Its timing report differs from the earlier per-stage report; measure parent and worker memory as described later in the laboratory.

### build_native.py

Role: compile original generated C inputs into local Lab 3 libraries. Run it on the target architecture. --check validates inputs without compiling or writing target outputs. --target selects models, supervisor or all. Build inputs are the original NN jobs and the new supervisor export; the earlier Pi application is not imported or executed.

require(paths): check that every listed path is a file and raise FileNotFoundError naming the first missing build input. Other build functions use this small helper before invoking the compiler.

compile_library(sources, includes, library): choose Linux shared-library or macOS dynamic-library options, create the destination directory and invoke gcc with C99, -O2, position-independent code, include paths and the math library. Remove Windows \_\_declspec annotations through a compiler macro. Run the compiler with check=True so a failed build stops the script. It does not enable fast-math, which would undermine the NaN/Inf checks used by this exercise.

build_models(check): visit both configured NN jobs, locate their generated C and resources, and verify headers and manifest entries. The original source wrapper folders use the spelling Wrappper\_\<model\> with three p characters. In check mode, report the inputs found. Otherwise compile each model to generated/\<model\>/libmodel.so on Linux. No adapted NN Python proxy is needed because native_models.py calls the C roots directly.

build_supervisor(check): locate the supervisor's job output, generated Python proxy, allocation helper C file and runtime header. Check that the configured root class and expected proxy patterns exist. In build mode, compile the generated supervisor C together with the allocation helper, then create a target-local proxy copy. In that copy, replace the Windows DLL name with the local library name and change cycle/reset return declarations to None. Keep the allocation return type as a pointer. Original generated files are preserved. This adapts the target binding; it does not generate a missing C job or add a new input to an old export.

main(): parse --target and --check and dispatch to build_models() and/or build_supervisor(). The configured SUPERVISOR_JOB must be the actual codegen directory ID; it is not necessarily the IDE job name accepted by generate_wrapper.py.

Compared with Laboratory 2: build_models.py built NN libraries and adapted their Python proxies. Lab 3 separates the shared compiler helper from the two build targets, calls NN roots directly, and adds a stateful supervisor target with its allocation helper. After changing a graphical operator or its interface, regenerate the affected C/export on Windows and rebuild the target outputs. Recompiling an old export does not incorporate model changes.

### reference_supervisor.py

Role: provide an executable Python specification for explicitly selected checks. The production runner uses Supervisor from supervisor.py and never imports this reference as a fallback. The reference duplicates expected policy so host logic can be exercised independently of the generated model.

ReferenceSupervisor.\_\_init\_\_(): set the stored state to IDLE (public code 0). Each test can construct a fresh instance to begin from a known state.

ReferenceSupervisor.tick(values): merge defaults and supplied inputs, convert scores and threshold to float32, and calculate range validity and class agreement. Apply reset first, then strong WAITING decisions in fault/timeout/invalid-data order, then agreement/disagreement or terminal acknowledgment. Produce the same seven public outputs as SCADE. Apply weak IDLE-to-STARTING and STARTING-to-WAITING updates after forming the current outputs so their timing matches the intended graphical design. Return the output dictionary while retaining state for the next call.

Compared with Laboratory 2: this is a new protocol specification for the new state machine and comparator. Passing its tests validates the Python specification and host assumptions. It does not demonstrate that the graphical model has the right wires, transition kinds or generated behavior.

### check_supervisor.py

Role: run the same cycle-level requirements checks against the native supervisor or, only with --reference, the Python specification. This test suite does not call either neural network; it injects scores and protocol flags to isolate the control policy.

check(factory): build the test sequences and use factory() to obtain a new supervisor for each case. TC-01 through TC-16 cover startup timing, agreement, disagreement, invalid scores, failures, timeout/reset priorities, acknowledgment and stale-result prevention. TC-17 through TC-23 add configurable-threshold cases, equality, terminal hold, valid endpoints and invalid thresholds. Return a list of passing tick records with requirement identifiers.

test(tid, req, steps), nested in check(): construct one model, enumerate the supplied input/expected-output steps, and explicitly use threshold=0.5 when a step does not supply another value. On each tick, check that a nonvalid result exposes class_id=-1, then compare the specified outputs. Record passing rows and print PASS after the whole sequence passes. A failed assertion stops execution and reports the test ID, zero-based tick, field, expected value and actual outputs. Repeated TC-10/TC-23 IDs represent numeric variants of the same requirement case.

main(): parse --reference, choose the appropriate factory, call check(), and write results/supervisor_native.csv or results/supervisor_reference.csv only if every assertion succeeds. If the suite stops at TC-10, a CSV from a previous successful run is not evidence for the failed run. The default invocation requires the generated supervisor and has no automatic fallback.

Compared with Laboratory 2: the earlier checks exercised one-model preprocessing, proxy transfer and Python classification. This new file tests the generated state machine and comparator through their public interface, including exact cycle timing and faults. For example, a ready pair containing NaN must enter ERROR in the same WAITING cycle through a strong transition guarded by pair_ready and not scores_valid.

### check_pipeline.py

Role: test preprocessing and the parent/worker protocol without requiring native supervisor execution. It deliberately imports ReferenceSupervisor. Controlled score scenarios bypass real NN calls; the missing-file case enters the real worker path and fails before a valid inference result can be produced.

main(): create a temporary three-second, 4 kHz synthetic WAV; check RGB/tensor shapes, float32 scaling and a white-image boundary. Run the normal, murmur, disagreement, invalid-score, worker-error and timeout scenarios through run.analyse() with fresh reference supervisors. Temporarily patch config.THRESHOLD for predictable fixtures and additional nondefault-threshold cases. Verify invalid configuration rejection and missing-WAV error propagation. Temporary WAV files are removed when the temporary-directory scope ends; analyse() still writes its usual trace CSVs under results/.

ObservedSupervisor.\_\_init\_\_(), defined inside main(): initialize the reference state and an empty thresholds list. This small test-only subclass records what the host actually sends rather than only testing the comparison formula.

ObservedSupervisor.tick(inputs): append the received threshold and delegate to ReferenceSupervisor.tick(). main() checks that every recorded value, including the acknowledgment tick, equals the held float32 snapshot. Additional cases at 0.875/0.125 change the accepted class; 0.625/0.3 exercise boundary equality and float32 conversion.

Compared with Laboratory 2: the earlier check_pipeline.py used a stub model proxy to check tensor transfer, Python labels and the single-run report. The Lab 3 check adds spawned-process outcomes, timeout handling, acknowledgment and threshold propagation. It is host/reference evidence, separate from check_supervisor.py against native C and check_models.py against real NN roots.

### check_models.py

Role: smoke-test the two real compiled NN entry points independently of the supervisor. Zero inputs test the binding and basic output range; they are not representative audio tensors or an accuracy evaluation.

main(): configure a STACK_MIB thread stack, start work() in that thread, wait for completion and re-raise any captured error. Print completion only after both native calls pass. This check needs the two local NN libraries but does not need the supervisor export.

work(), nested in main(): create a zero float32 tensor of the correct channel count for each model, call infer(), assert that the returned score is finite and in \[0, 1\], and print the score and C-call time. Catch failures into the errors list so main() can raise them after joining the thread.

Compared with Laboratory 2: this replaces the purpose of check_native.py, using the new direct NN bridge instead of the generated NN proxy adapter. It checks score range as a diagnostic but does not implement the application's two-model acceptance policy. That policy remains in SCADE.

### Follow one complete request

Start in run.main(), which creates Supervisor once. run.analyse() snapshots config.THRESHOLD and sends request. When the SCADE output start_analysis becomes true, the host launches run.worker(). For real audio, the worker calls native_models.analyse_pair(), which calls audio.make_spectrogram() once, audio.make_input() twice and infer() for each network. The child sends both raw scores back through the pipe.

The parent places those scores in cnn_score/resnet_score, asserts pair_ready and continues calling Supervisor.tick(). The generated C supervisor uses compare_models to validate the scores and threshold, obtain the two classes and detect disagreement. Its state machine selects the public terminal outcome. The host then collects the worker, displays and records that outcome, and pulses acknowledge with the held payload before accepting another request. A Python exception or deadline expiry becomes an input flag; SCADE determines the corresponding ERROR outcome.

## 14. Preserve preprocessing and keep the request loop small

The input contract remains the one learned by the Laboratory 2 models. Changing it changes the meaning of the inference experiment even when the network weights stay the same.

| **Stage** | **Retained behavior** |
|----|----|
| WAV | librosa mono float32 loading at the original rate, with no segmentation, truncation or resampling. |
| Filter | Order-11 Butterworth low-pass at 600 Hz, direct coefficients and lfilter. Sample rate must exceed 1200 Hz. |
| STFT and plot | 8192 FFT/window, hop 512, amplitude-to-dB relative to max; 6 x 4 inch plot at 100 dpi, axes/title/colorbar and 0–1000 Hz range retained. |
| Shared image | Integer grayscale conversion of the RGB plot, then half-pixel bilinear resize to 64 x 64. One rendered plot is shared by the two model preparations. |
| CNN | 64 x 64 x 1 float32 grayscale divided by 255. |
| ResNet | 64 x 64 x 3 float32 replicated grayscale restored to the 0–255 scale |

The inherited spectrogram plotting call retains its original time-axis convention. Do not silently change its rendering parameters in this integration exercise: plots are model inputs.

### Host loop in pseudocode

``` text
snapshot config.THRESHOLD as float32; clear response and pulse request
repeat:
    observe worker response or worker failure
    assert timed_out when the request deadline expires
    cycle the native supervisor with the current inputs and held threshold
    if start_analysis: launch one worker
    if terminal state: stop polling
    wait approximately one tick interval
stop and reap the worker
display the native supervisor result and save the trace
pulse acknowledge, then clear inputs before a new request
```

The worker boundary keeps a long native inference call from blocking supervisor ticks. The process is created once per request and performs both inferences; the program does not build a queue, a web server or a continuous microphone stream.

## 15. Run controlled integration scenarios

Start with simulated scores while still using the real generated SCADE supervisor. These scenarios let you choose an outcome without searching the dataset for a particular model disagreement. The table uses config.THRESHOLD = 0.5 for the fixed-score scenarios. Changing the threshold can change their classifications. The boundary scenario always injects the current request threshold into both scores.

``` text
python3 run.py --once --scenario normal
python3 run.py --once --scenario murmur
python3 run.py --once --scenario boundary
python3 run.py --once --scenario disagree
python3 run.py --once --scenario invalid
python3 run.py --once --scenario error
python3 run.py --once --scenario timeout --timeout 2
```

| **Scenario** | **Injected behavior**        | **Expected terminal output**  |
|--------------|------------------------------|-------------------------------|
| normal       | 0.20, 0.30                   | ACCEPTED; valid=true; class=0 |
| murmur       | 0.80, 0.70                   | ACCEPTED; valid=true; class=1 |
| boundary     | threshold, threshold         | ACCEPTED; class=1             |
| disagree     | 0.20, 0.80                   | DISAGREEMENT; class=-1        |
| invalid      | NaN, 0.70                    | ERROR; code=3; class=-1       |
| error        | Worker raises an exception   | ERROR; code=1; class=-1       |
| timeout      | Worker waits beyond deadline | ERROR; code=2; worker reaped  |

### Then analyse the local WAV

``` text
python3 run.py --wav < absolute path to .wav recording>
```

You can skip giving the path to the recording as a parameter if you change the RECORDING_PATH variable from config.py according to the name and location of the recording file.

Press Enter once and wait for the outcome. Press Enter again to repeat the analysis of the same file. The next prompt appears only after cleanup and acknowledgment. Use r to reset between analyses and q to leave the application. For a new recording, restart with another --wav path or change RECORDING_PATH in config.py.

The program prints the float32 request threshold, raw scores, state changes, the accepted class or reason for withholding it, request duration and both C-call times when available. It writes one results/trace\_\<timestamp\>.csv per request, including every public input (including threshold) and output at each tick. The last row is the terminal decision before acknowledgment.

With --once, the process exits after one request, which makes fresh-process measurements convenient. It does not declare that an accepted score matches the recording's ground truth.

## 16. Verify requirements using cycle tests

Run check_supervisor.py after every change to the graphical model and regenerate/recompile first. Each test resets the operator by constructing a new instance, sends documented inputs and asserts the public outputs. TC-10 contains six invalid-number variants. TC-01 through TC-16 explicitly supply threshold = 0.5 regardless of config.py. TC-17 through TC-23 exercise nondefault thresholds, exact boundaries, terminal hold and invalid threshold values.

| **Test** | **Case** | **Requirement IDs** |
|----|----|----|
| TC-01 | Startup, weak request timing, one launch pulse and WAITING | AI3-01, AI3-02 |
| TC-02 | Agreeing Normal, terminal hold and acknowledgment | AI3-03, 04, 05 |
| TC-03 | Agreeing Murmur, terminal hold and acknowledgment | AI3-03, 04, 05 |
| TC-04 | Both scores exactly 0.5; explicit threshold=0.5 | AI3-03, 04, 05 |
| TC-05/06 | Both scores 0.0 / both 1.0 | AI3-03, 04, 05 |
| TC-07/08 | Disagreement in either model order | AI3-06 |
| TC-09 | 0.499 versus 0.5; explicit threshold=0.5 | AI3-06 |
| TC-10 | NaN in either model, positive/negative infinity, values outside \[0,1\] | AI3-03, AI3-07 |
| TC-11 | Worker failure without a ready pair | AI3-07 |
| TC-12 | Timeout simultaneous with an agreeing ready pair | AI3-08 |
| TC-13 | Worker failure has priority over timeout | AI3-07, AI3-08 |
| TC-14 | Reset has priority over request, readiness and fault | AI3-09 |
| TC-15 | Busy ignores request/acknowledge; a new request has no valid old result | AI3-02, AI3-10 |
| TC-16 | An unsolicited pair in IDLE is ignored | AI3-10 |
| TC-17/18 | Threshold 0.75 changes 0.60/0.70 to Normal; threshold 0.25 changes 0.30/0.40 to Murmur | AI3-04, AI3-05 |
| TC-19/20 | At threshold 0.625: exact equality accepts Murmur; 0.60/0.70 disagrees | AI3-04, AI3-05, AI3-06 |
| TC-21/22 | Valid threshold endpoints 0.0 and 1.0, with scores equal to the threshold | AI3-03, AI3-04 |
| TC-23 | NaN, infinity or an out-of-range threshold rejects a ready score pair | AI3-03, AI3-07 |

The CSV provides test-to-requirement evidence for the selected backend. A reference CSV validates only the Python specification, not your SCADE One diagram. A native CSV validates the observed generated-C behavior for these cases.

For host checks, run python3 check_pipeline.py. It creates a synthetic WAV, checks the tensor formats, exercises all process outcomes with the explicitly selected reference supervisor and verifies missing-file error propagation, configuration validation and threshold propagation/hold through acknowledgment.

## 17. Measure execution on the one GB board

``` text
/usr/bin/time -v python3 run.py --once --wav /absolute/path/to/recording.wav
```

Record the complete wall time, the application's request time, each C-call time and the memory report. Keep the first run, which may initialize plotting and scientific-library caches, then repeat fresh-process runs. Do not include compilation in inference time.

A valid output looks like this :

![Raspberry Pi run with scores, timings and resource measurements](assets/media/image7.jpg)

The output shows that it took ~0.086s to run the C code CNN and ~0.338s to run the C code ResNet, which together account for approximately 0.424 s, or 1.7% of the total 24.6 s needed to run the whole application.

The remaining time includes worker startup, library imports, audio loading and preprocessing, spectrogram generation, tensor preparation, native library loading, communication, and worker cleanup.

The approximately 0.62-second difference between the total command duration and the request duration includes operations outside the application’s request timer: program and supervisor initialization, reporting, CSV writing, acknowledgment, and program shutdown.

Maximum resident set size = 226364 KB corresponds to approximately 221 MiB of reported peak resident memory. This is encouraging for the 1 GB board, but it should not be interpreted as the peak simultaneous memory consumption of the parent process, worker, and operating system combined.

The parent remains relatively small, while the worker holds scientific libraries, WAV data, STFT/plot arrays, the model libraries and native stack. Sequential model calls avoid concurrent inference threads, but both libraries may remain mapped in the same worker. The 64 MiB stack setting is an allocation choice, not a measured total memory bound.

## 19. Final questions

<div id="scade-ai-quiz">
<p>Select one answer for each question, then choose <strong>Check Answers</strong>. Each question has exactly one correct answer.</p>
<div class="quiz-q" data-correct="b">
<p class="quiz-question" id="ai3-q1">1. Why are pair_ready and result_valid different signals?</p>
<div role="radiogroup" aria-labelledby="ai3-q1">
<label class="quiz-option"><input type="radio" name="ai3-q1" value="a"> <span>A. Both signals mean that the two models agree; result_valid is only a delayed copy of pair_ready.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q1" value="b"> <span>B. pair_ready indicates that both raw scores are available; result_valid permits use of an accepted classification. A ready pair can still be invalid, disagree, or arrive after the deadline.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q1" value="c"> <span>C. pair_ready starts the worker, while result_valid indicates only that the worker process has exited.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-q" data-correct="c">
<p class="quiz-question" id="ai3-q2">2. What happens when cnn_score is NaN and resnet_score is 0.20? Which blocks and transition prevent acceptance?</p>
<div role="radiogroup" aria-labelledby="ai3-q2">
<label class="quiz-option"><input type="radio" name="ai3-q2" value="a"> <span>A. NaN is treated as zero, so both models classify the recording as Normal and the result is accepted.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q2" value="b"> <span>B. The supervisor ignores the CNN score and accepts the ResNet classification because 0.20 is in range.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q2" value="c"> <span>C. With pair_ready=true in WAITING and no higher-priority fault, the &gt;=0 and &lt;=1 range checks make scores_valid=false. The strong transition guarded by pair_ready and not scores_valid selects ERROR with error_code=3.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-q" data-correct="a">
<p class="quiz-question" id="ai3-q3">3. Why do the two weak transitions produce one start_analysis pulse? What changes if IDLE to STARTING is made strong?</p>
<div role="radiogroup" aria-labelledby="ai3-q3">
<label class="quiz-option"><input type="radio" name="ai3-q3" value="a"> <span>A. The weak transitions evaluate STARTING once before selecting WAITING for the next cycle, producing one start_analysis pulse. Making IDLE-to-STARTING strong changes entry timing and can keep STARTING active for an extra cycle, repeating the pulse.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q3" value="b"> <span>B. Weak transitions prevent the STARTING body from executing. Making the first transition strong therefore provides the only possible start_analysis pulse.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q3" value="c"> <span>C. Weak and strong transitions always produce identical outputs in the same cycles; changing the first transition cannot affect start_analysis.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-q" data-correct="b">
<p class="quiz-question" id="ai3-q4">5. Which outcome wins when an acceptable response and timed_out appear together? What if worker_error is also true?</p>
<div role="radiogroup" aria-labelledby="ai3-q4">
<label class="quiz-option"><input type="radio" name="ai3-q4" value="a"> <span>A. A valid agreeing pair takes priority, so the supervisor selects ACCEPTED even when timed_out or worker_error is true.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q4" value="b"> <span>B. With reset=false, timed_out takes priority over an otherwise acceptable pair: ERROR, error_code=2. If worker_error is also true, it has higher priority: ERROR, error_code=1.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q4" value="c"> <span>C. A timeout produces DISAGREEMENT, and adding worker_error changes the decision to ACCEPTED if both classes match.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-q" data-correct="c">
<p class="quiz-question" id="ai3-q5">6. Why is the supervisor instantiated once, while each request uses a fresh inference process?</p>
<div role="radiogroup" aria-labelledby="ai3-q5">
<label class="quiz-option"><input type="radio" name="ai3-q5" value="a"> <span>A. Recreating the supervisor on every tick preserves its native state automatically, while keeping one worker alive is required for acknowledgment.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q5" value="b"> <span>B. The supervisor is recreated for every request because its C code is stateless; the worker stores all six supervisor states.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q5" value="c"> <span>C. One supervisor instance retains native control state across ticks and requests. A fresh worker isolates each inference request and is cleaned up before another starts, preventing overlapping work and releasing its resources.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-q" data-correct="a">
<p class="quiz-question" id="ai3-q6">7. Why is the generated allocation helper needed for the supervisor but unnecessary for the two inspected stateless NN roots?</p>
<div role="radiogroup" aria-labelledby="ai3-q6">
<label class="quiz-option"><input type="radio" name="ai3-q6" value="a"> <span>A. The supervisor needs an allocated native context to retain state between cycles. The inspected stateless NN roots receive tensor/output pointers directly and do not require a persistent model context.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q6" value="b"> <span>B. The allocation helper stores both networks&#x27; learned weights inside the supervisor; the NN roots obtain their weights from that context.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q6" value="c"> <span>C. The allocation helper is needed only for Windows DLL filenames and can be omitted from the Raspberry Pi supervisor build without affecting its state.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-q" data-correct="b">
<p class="quiz-question" id="ai3-q7">8. What would have to change if the response inputs could be overwritten before acknowledgment?</p>
<div role="radiogroup" aria-labelledby="ai3-q7">
<label class="quiz-option"><input type="radio" name="ai3-q7" value="a"> <span>A. No change is required: remaining in ACCEPTED automatically freezes the Python input dictionary and all comparator outputs.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q7" value="b"> <span>B. Add response snapshot registers or latches so the accepted class and error information remain stable until acknowledgment. If independent producers or queued requests are introduced, also match responses to requests using identifiers.</span></label>
<label class="quiz-option"><input type="radio" name="ai3-q7" value="c"> <span>C. Remove pair_ready and recompute class_id from whichever scores are currently present; acknowledgment will recover the original result.</span></label>
</div>
<p class="quiz-feedback" aria-live="polite"></p>
</div>
<div class="quiz-controls"><button id="quiz-submit" type="button">Check Answers</button> <button id="quiz-reset" type="button" hidden>Try Again</button> <span id="quiz-score" role="status" aria-live="polite"></span></div>
</div>
