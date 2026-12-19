# Build the supervisor in the Scade One graphical editor

Follow Sections 5–9 of the Word laboratory. Create `AISupervisor/` here,
with module `Supervision`, function `compare_models`, and node `supervisor`.
The operator interface, every comparison/selector wire, all six state
bodies, transition kinds, priorities, and cycle traces are specified there.
`transitions.csv` is the same transition table in an editable format.

Both `supervisor` and `compare_models` have a float32 input named
`threshold`. Wire `supervisor.threshold` to the comparator input; Python
supplies it from `config.THRESHOLD` and holds it for the whole request.
Both score comparisons use `score >= threshold`, without a 0.5 constant.
Check threshold in [0, 1] alongside both score ranges in `scores_valid`.
Invalid threshold data uses the existing ERROR transition/code 3.
Regenerate the supervisor job/wrapper after this interface change, then
rebuild the target library. The original NN exports are unchanged.

No prebuilt graphical project or generated supervisor is supplied. The
exercise is to build it in the GUI, simulate it, generate C, then export its
Python wrapper. `reference_supervisor.py` is an executable specification for
development checks only; `run.py` always requires generated supervisor C.

On Windows, run the C job with `Supervision::supervisor` as its sole root,
using the default separate inputs/outputs interface. Generate the proxy:

```powershell
py -3 generate_wrapper.py --install "C:\Program Files\Ansys Inc\v261\Scade One Student\Scade One" --job CodeGenerationJob_supervisor
```

Use the PyScadeOne package compatible with the installed Scade One release;
this script follows the repository's existing API import path. If your
release relocates `PythonWrapper`, check its installed documentation.
Transfer the project job's complete `out/code/` and `supervisor_wrapper/`.
Set `SUPERVISOR_JOB` in `raspberry_pi/config.py` to its actual `codegen_*`
directory name. The IDE job name and directory ID are different settings.

The Windows allocation helper is required for this stateful supervisor.
`build_native.py` compiles it with its Windows export annotation disabled,
then writes an adapted proxy copy in `raspberry_pi/generated/supervisor/`.
Keep the generated originals unchanged. The native supervisor build must
be checked on the actual export; no export is available in this repository yet.
