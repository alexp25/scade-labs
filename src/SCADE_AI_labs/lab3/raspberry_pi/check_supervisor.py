"""Run the same requirement checks against a reference or the real SCADE supervisor."""

import argparse
import csv
import math

import config


def check(factory):
    rows = []

    def test(tid, req, steps):
        model = factory()
        for tick, (inputs, expected) in enumerate(steps):
            # The original cases explicitly use 0.5, independent of user config.
            inputs = dict(inputs)
            inputs.setdefault("threshold", 0.5)
            actual = model.tick(inputs)
            # Always check the rule that an invalid result has no usable class.
            assert actual["result_valid"] or actual["class_id"] == -1, (tid, tick, actual)
            for key, value in expected.items():
                assert actual[key] == value, (tid, tick, key, value, actual)
            rows.append({"test": tid, "requirement": req, "tick": tick,
                         "inputs": repr(inputs), "expected": repr(expected),
                         "actual": repr(actual), "status": "PASS"})
        print(f"PASS {tid} [{req}]")

    start = [({}, {"state_code": 0}),
             ({"request": True}, {"state_code": 0, "start_analysis": False}),
             ({}, {"state_code": 1, "start_analysis": True, "busy": True}),
             ({}, {"state_code": 2, "start_analysis": False, "busy": True})]
    test("TC-01", "AI3-01 AI3-02", start)
    for tid, a, b, cls in [("TC-02", 0.2, 0.3, 0), ("TC-03", 0.8, 0.7, 1),
                            ("TC-04", 0.5, 0.5, 1), ("TC-05", 0.0, 0.0, 0),
                            ("TC-06", 1.0, 1.0, 1)]:
        payload = {"pair_ready": True, "cnn_score": a, "resnet_score": b}
        test(tid, "AI3-03 AI3-04 AI3-05", start + [
            (payload, {"state_code": 3, "result_valid": True, "class_id": cls}),
            (dict(payload, request=True), {"state_code": 3, "start_analysis": False}),
            (dict(payload, acknowledge=True), {"state_code": 0, "result_valid": False})])
    for index, pair in enumerate([(0.2, 0.8), (0.8, 0.2), (0.499, 0.5)], 7):
        test(f"TC-{index:02}", "AI3-06", start + [
            ({"pair_ready": True, "cnn_score": pair[0], "resnet_score": pair[1]},
             {"state_code": 4, "disagreement": True, "result_valid": False, "class_id": -1})])
    for a, b in [(math.nan, 0.2), (0.2, math.nan), (math.inf, 0.2),
                 (0.2, -math.inf), (-0.01, 0.2), (0.2, 1.01)]:
        test("TC-10", "AI3-03 AI3-07", start + [
            ({"pair_ready": True, "cnn_score": a, "resnet_score": b},
             {"state_code": 5, "error_code": 3, "class_id": -1})])
    test("TC-11", "AI3-07", start + [
        ({"worker_error": True}, {"state_code": 5, "error_code": 1})])
    test("TC-12", "AI3-08", start + [
        ({"timed_out": True, "pair_ready": True, "cnn_score": 0.8, "resnet_score": 0.8},
         {"state_code": 5, "error_code": 2})])
    test("TC-13", "AI3-07 AI3-08", start + [
        ({"worker_error": True, "timed_out": True, "pair_ready": True},
         {"state_code": 5, "error_code": 1})])
    test("TC-14", "AI3-09", start + [
        ({"reset": True, "request": True, "pair_ready": True, "worker_error": True},
         {"state_code": 0, "result_valid": False}),
        ({}, {"state_code": 0})])
    test("TC-15", "AI3-02 AI3-10", start + [
        ({"request": True, "acknowledge": True, "cnn_score": 0.9, "resnet_score": 0.9},
         {"state_code": 2, "result_valid": False, "start_analysis": False}),
        ({"pair_ready": True, "cnn_score": 0.1, "resnet_score": 0.2}, {"state_code": 3}),
        ({"acknowledge": True, "pair_ready": True, "cnn_score": 0.1, "resnet_score": 0.2},
         {"state_code": 0}),
        ({"request": True}, {"state_code": 0, "result_valid": False}),
        ({}, {"state_code": 1}), ({}, {"state_code": 2, "result_valid": False})])
    test("TC-16", "AI3-10", [
        ({"pair_ready": True, "cnn_score": 0.9, "resnet_score": 0.9},
         {"state_code": 0, "result_valid": False})])
    for tid, threshold, a, b, state, cls in [
        ("TC-17", 0.75, 0.6, 0.7, 3, 0),  # Both would be Murmur at 0.5.
        ("TC-18", 0.25, 0.3, 0.4, 3, 1),  # Both would be Normal at 0.5.
        ("TC-19", 0.625, 0.625, 0.625, 3, 1),
        ("TC-20", 0.625, 0.6, 0.7, 4, -1),
        ("TC-21", 0.0, 0.0, 0.0, 3, 1),
        ("TC-22", 1.0, 1.0, 1.0, 3, 1),
    ]:
        payload = {"threshold": threshold, "pair_ready": True, "cnn_score": a, "resnet_score": b}
        request_steps = [(dict(i, threshold=threshold), o) for i, o in start]
        test(tid, "AI3-04 AI3-05 AI3-06", request_steps + [
            (payload, {"state_code": state, "class_id": cls, "result_valid": state == 3}),
            (payload, {"state_code": state, "class_id": cls}),
            (dict(payload, acknowledge=True), {"state_code": 0, "result_valid": False})])
    for threshold in (math.nan, math.inf, -math.inf, -0.01, 1.01):
        test("TC-23", "AI3-03 AI3-07", start + [
            ({"threshold": threshold, "pair_ready": True, "cnn_score": 0.6, "resnet_score": 0.7},
             {"state_code": 5, "error_code": 3, "class_id": -1})])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true", help="Check the Python specification only")
    args = parser.parse_args()
    if args.reference:
        from reference_supervisor import ReferenceSupervisor
        factory = ReferenceSupervisor
        mode = "reference"
    else:
        from supervisor import Supervisor
        factory = Supervisor
        mode = "native"
    rows = check(factory)
    output = config.BASE_DIR / "results" / f"supervisor_{mode}.csv"
    output.parent.mkdir(exist_ok=True)
    with output.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"ALL CHECKS PASSED ({mode}); evidence: {output}")


if __name__ == "__main__":
    main()
