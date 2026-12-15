#!/usr/bin/env python3
"""manual_gcov.py -- Module 2 Lab 3, Activity 3B: one coverage run, step by step.

The four gcov steps, one sub-command each. Every command is PRINTED before it
runs, so you can see exactly what is being done -- the same commands you would
type in a terminal, on Windows, Linux or macOS alike:

  python manual_gcov.py tools                     0. which gcc/gcov and which generated code?
  python manual_gcov.py build                     1. compile (generated code WITH --coverage,
                                                     the driver WITHOUT) and link
  python manual_gcov.py run  <scenario.csv>       2. run ONE scenario (writes the *.gcda counters)
  python manual_gcov.py report [file.c]           3. ask gcov for coverage, write <file>.c.gcov
  python manual_gcov.py clean                     4. delete the *.gcda counters (start from zero)

Everything goes into coverage/manual/. Counters ACCUMULATE: two `run`s
without `clean` in between add up.

Finding gcc, gcov and the generated code is not the point of this activity,
so that part is borrowed from run_coverage.py (same options: --scade-install,
--gcc, --gcov, --codegen-dir). Only the Python standard library is needed.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

from run_coverage import (EXE, HERE, SetupError, find_codegen_dir, find_gcc, find_gcov,
                          find_scade_install, find_swan_include)

WORK = HERE / "manual"
DRIVER = WORK / ("driver" + EXE)
GENERATED = ["cruise_control_CC_design", "regulator_CC_design", "limiter_CC_design"]


def show_and_run(cmd, env):
    """Print the command the way you would type it, then run it with its output visible."""
    print("\n$ " + " ".join(f'"{c}"' if " " in str(c) else str(c) for c in cmd), flush=True)
    rc = subprocess.call([str(c) for c in cmd], env=env, cwd=WORK)
    if rc != 0:
        raise SetupError(f"the command above failed (exit code {rc})")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("step", choices=["tools", "build", "run", "report", "clean"])
    ap.add_argument("target", nargs="?", help="run: the scenario CSV; report: the generated .c file "
                                              "(default cruise_control_CC_design.c)")
    ap.add_argument("--scade-install")
    ap.add_argument("--gcc")
    ap.add_argument("--gcov")
    ap.add_argument("--codegen-dir")
    args = ap.parse_args()

    try:
        WORK.mkdir(exist_ok=True)
        scade = find_scade_install(args.scade_install)
        gcc = find_gcc(args.gcc, scade)
        env = dict(os.environ)
        env["PATH"] = str(gcc.parent) + os.pathsep + env.get("PATH", "")   # MinGW needs its own bin/

        if args.step == "tools":
            # 0. gcc and gcov MUST be the same version (.gcno/.gcda formats change between versions)
            show_and_run([gcc, "--version"], env)
            show_and_run([find_gcov(args.gcov, gcc), "--version"], env)
            print("Generated code:", find_codegen_dir(args.codegen_dir, HERE.parent).resolve())

        elif args.step == "build":
            codegen = find_codegen_dir(args.codegen_dir, HERE.parent).resolve()
            swan = find_swan_include(None, codegen, scade, HERE.parent).resolve()
            print(f"Generated code: {codegen}\nswan_config.h : {swan}")
            inc = ["-std=c99", "-O0", "-g", "-I", codegen, "-I", swan]
            # 1a. the GENERATED files WITH instrumentation: <name>.o + <name>.gcno (the "map" of the code)
            for name in GENERATED:
                show_and_run([gcc] + inc + ["--coverage", "-fcondition-coverage",
                                            "-c", codegen / (name + ".c"), "-o", name + ".o"], env)
            # 1b. the test driver WITHOUT instrumentation -- we measure the generated code, not the test harness
            show_and_run([gcc] + inc + ["-c", HERE / "cc_test_driver.c", "-o", "cc_test_driver.o"], env)
            # 1c. link; --coverage adds gcov's runtime, which writes the *.gcda files at exit
            show_and_run([gcc, "--coverage", "cc_test_driver.o"] + [n + ".o" for n in GENERATED]
                         + ["-o", DRIVER.name], env)
            print(f"\nBuilt {DRIVER}")

        elif args.step == "run":
            if not args.target:
                ap.error("run needs a scenario CSV, e.g. ../scenarios/tc01_cc_disabled_passthrough.csv")
            if not DRIVER.is_file():
                raise SetupError("no driver yet -- run `python manual_gcov.py build` first")
            # 2. the driver prints cycle,throttle; the counters go to the *.gcda files when it exits
            show_and_run([DRIVER, Path(args.target).resolve()], env)
            print("\n*.gcda now:", ", ".join(sorted(p.name for p in WORK.glob("*.gcda"))) or "none")

        elif args.step == "report":
            gcov = find_gcov(args.gcov, gcc)
            codegen = find_codegen_dir(args.codegen_dir, HERE.parent).resolve()
            source = codegen / (args.target or "cruise_control_CC_design.c")
            # 3. -b branches, -c branch counts, -g MC/DC conditions, -o where the .gcno/.gcda are
            show_and_run([gcov, "-b", "-c", "-g", "-o", ".", source], env)
            print(f"\nAnnotated source: {WORK / (source.name + '.gcov')}")

        elif args.step == "clean":
            gcda = sorted(WORK.glob("*.gcda"))
            for p in gcda:
                p.unlink()
            # 4. without .gcda files the next `run` starts counting from zero
            print("deleted:", ", ".join(p.name for p in gcda) or "nothing")
    except SetupError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
