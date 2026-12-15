"""Native supervisor adapter. Runtime decisions come from generated SCADE C."""

import importlib.util

from config import BASE_DIR, INPUT_DEFAULTS, OUTPUT_FIELDS, SUPERVISOR_CLASS, SUPERVISOR_MODULE


class Supervisor:
    def __init__(self):
        path = BASE_DIR / "generated" / "supervisor" / (SUPERVISOR_MODULE + ".py")
        if not path.is_file():
            raise FileNotFoundError(f"Build the GUI supervisor first; missing {path}")
        spec = importlib.util.spec_from_file_location("lab3_supervisor_proxy", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.operator = getattr(module, SUPERVISOR_CLASS)()
        self.operator.reset()

    def tick(self, inputs):
        for field, default in INPUT_DEFAULTS.items():
            getattr(self.operator.inputs, field)  # Detect interface spelling errors.
            setattr(self.operator.inputs, field, inputs.get(field, default))
        self.operator.cycle()
        return {field: getattr(self.operator.outputs, field) for field in OUTPUT_FIELDS}
