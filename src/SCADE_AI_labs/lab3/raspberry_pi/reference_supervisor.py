"""Executable specification for checks only. The Pi application never imports it."""

from config import INPUT_DEFAULTS
from ctypes import c_float


class ReferenceSupervisor:
    def __init__(self):
        self.state = 0

    def tick(self, values):
        i = dict(INPUT_DEFAULTS, **values)
        a, b, threshold = (c_float(i[key]).value for key in ("cnn_score", "resnet_score", "threshold"))
        valid = 0.0 <= a <= 1.0 and 0.0 <= b <= 1.0 and 0.0 <= threshold <= 1.0
        same = (a >= threshold) == (b >= threshold)
        state = self.state  # Selected state before strong transitions.
        strong = False
        if i["reset"]:
            state = 0
            strong = True
        elif state == 2:
            if i["worker_error"] or i["timed_out"] or (i["pair_ready"] and not valid):
                state = 5
                strong = True
            elif i["pair_ready"]:
                state = 3 if same else 4
                strong = True
        elif state in (3, 4, 5) and i["acknowledge"]:
            state = 0
            strong = True
        error = 0
        if state == 5:
            error = 1 if i["worker_error"] else 2 if i["timed_out"] else 3
        output = {
            "state_code": state, "start_analysis": state == 1,
            "busy": state in (1, 2), "result_valid": state == 3,
            "class_id": int(a >= threshold) if state == 3 else -1,
            "disagreement": state == 4, "error_code": error,
        }
        self.state = state
        if not strong:
            if state == 0 and i["request"]:
                self.state = 1
            elif state == 1:
                self.state = 2
        return output
