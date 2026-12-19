"""Enter requests in the console; run the GUI-generated supervisor and two C models."""

import argparse
import csv
import multiprocessing as mp
from pathlib import Path
import time

import config
from supervisor import Supervisor

SCENARIOS = {
    "normal": (0.20, 0.30), "murmur": (0.80, 0.70),
    "disagree": (0.20, 0.80), "invalid": (float("nan"), 0.70),
    "boundary": None,  # Worker injects the request's threshold into both scores.
}


def worker(send, wav, scenario, threshold):
    """One isolated request; only this process loads scientific libraries/models."""
    try:
        if scenario == "timeout":
            time.sleep(config.TIMEOUT_SECONDS + 5)
        if scenario == "error":
            raise RuntimeError("Injected worker failure")
        if scenario in SCENARIOS:
            result = {"scores": (threshold, threshold) if scenario == "boundary" else SCENARIOS[scenario]}
        else:
            from native_models import analyse_pair
            result = analyse_pair(wav)
        send.send({"ok": True, **result})
    except Exception as error:
        send.send({"ok": False, "detail": str(error)})
    finally:
        send.close()


def stop_worker(process):
    if process is not None and process.pid is not None:
        process.join(timeout=0.2)
        if process.is_alive():
            process.terminate()
            process.join(timeout=1)
        if process.is_alive():
            process.kill()
            process.join()


def analyse(supervisor, wav, scenario, timeout):
    """Freeze one result payload until acknowledgment. No overlapping workers."""
    inputs = dict(config.INPUT_DEFAULTS, request=True, threshold=config.configured_threshold())
    print(f"Request threshold (float32): {inputs['threshold']:.9g}")
    started = time.monotonic()
    context = mp.get_context("spawn")
    process = None
    receiver = None
    previous_state = None
    trace = []
    payload = {}
    try:
        while True:
            # Deadline has priority over a simultaneously observed result.
            if time.monotonic() - started >= timeout:
                inputs["timed_out"] = True
            if receiver is not None and not inputs["pair_ready"] and not inputs["worker_error"]:
                if receiver.poll():
                    try:
                        payload = receiver.recv()
                        if payload["ok"]:
                            inputs.update(pair_ready=True, cnn_score=payload["scores"][0],
                                          resnet_score=payload["scores"][1])
                        else:
                            inputs["worker_error"] = True
                    except (EOFError, KeyError, IndexError, TypeError):
                        inputs["worker_error"] = True
                elif not process.is_alive():
                    inputs["worker_error"] = True
            output = supervisor.tick(inputs)
            trace.append({"tick": len(trace), **inputs, **output})
            inputs["request"] = False  # Exactly one model cycle.
            state = output["state_code"]
            if state != previous_state:
                print(f"State: {config.STATE_NAMES[state]}")
                previous_state = state
            if output["start_analysis"]:
                if process is not None:
                    raise RuntimeError("start_analysis must last exactly one cycle.")
                receiver, sender = context.Pipe(duplex=False)
                process = context.Process(target=worker, args=(sender, str(wav), scenario, inputs["threshold"]))
                process.start()
                sender.close()
            if state in (3, 4, 5):
                break
            time.sleep(config.TICK_SECONDS)
    finally:
        stop_worker(process)  # Reap even after a timeout, crash or Ctrl+C.
        if receiver is not None:
            receiver.close()

    elapsed = time.monotonic() - started
    if inputs["pair_ready"]:
        print(f"Raw scores: CNN={inputs['cnn_score']:.6f}; ResNet={inputs['resnet_score']:.6f}")
    if output["result_valid"]:
        print(f"Accepted result: {('Normal', 'Murmur')[output['class_id']]}")
    elif output["disagreement"]:
        print("Inconclusive: models disagree. Review the recording.")
    else:
        print(f"Analysis error: {config.ERROR_NAMES[output['error_code']]}")
        if payload.get("detail"):
            print(payload["detail"])
    print(f"Request through worker cleanup: {elapsed:.3f} s")
    if "c_seconds" in payload:
        print(f"Sequential C calls: {payload['c_seconds']}")
    directory = config.BASE_DIR / "results"
    directory.mkdir(exist_ok=True)
    path = directory / f"trace_{time.time_ns()}.csv"
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(trace[0]))
        writer.writeheader()
        writer.writerows(trace)
    print(f"Trace: {path}")
    # Worker is gone; now acknowledge the held terminal result.
    supervisor.tick(dict(inputs, acknowledge=True))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wav", type=Path, default=config.RECORDING_PATH)
    parser.add_argument("--scenario", choices=(*SCENARIOS, "error", "timeout"))
    parser.add_argument("--timeout", type=float, default=config.TIMEOUT_SECONDS)
    parser.add_argument("--once", action="store_true", help="Submit one request and exit")
    args = parser.parse_args()
    if args.timeout <= 0 or config.TICK_SECONDS <= 0:
        parser.error("The deadline and tick interval must be positive.")
    threshold = config.configured_threshold()
    supervisor = Supervisor()  # No automatic Python reference fallback.
    supervisor.tick(dict(config.INPUT_DEFAULTS, threshold=threshold))
    if args.scenario:
        print(f"SIMULATED SCORES: {args.scenario}; supervisor is still native SCADE C")
    if args.once:
        analyse(supervisor, args.wav, args.scenario, args.timeout)
        return
    while True:
        command = input("Enter: analyse WAV | r: reset | q: quit > ").strip().lower()
        if command == "q":
            break
        if command == "r":
            supervisor.tick(dict(config.INPUT_DEFAULTS, reset=True, threshold=config.configured_threshold()))
            print("Supervisor reset to IDLE.")
        elif command == "":
            analyse(supervisor, args.wav, args.scenario, args.timeout)


if __name__ == "__main__":
    main()
