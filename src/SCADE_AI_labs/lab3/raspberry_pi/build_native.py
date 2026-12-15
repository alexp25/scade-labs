"""Compile existing NN jobs and the student's exported supervisor, independently of Lab 2 runtime."""

import argparse
from pathlib import Path
import re
import subprocess
import sys

import config


def require(paths):
    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(f"Missing build input: {path}")


def compile_library(sources, includes, library):
    if sys.platform == "linux":
        linking = ["-shared", "-Wl,-z,defs"]
    elif sys.platform == "darwin":
        linking = ["-dynamiclib"]
    else:
        raise RuntimeError("Compile on Raspberry Pi/Linux or macOS for local checks.")
    library.parent.mkdir(parents=True, exist_ok=True)
    # __declspec appears in Windows-generated allocation helpers. Its removal
    # affects the build only; the original generated files are never rewritten.
    command = ["gcc", "-std=c99", "-O2", "-fPIC", "-D__declspec(x)=", *linking]
    for directory in includes:
        command.extend(["-I", str(directory)])
    command.extend([*map(str, sources), "-lm", "-o", str(library)])
    subprocess.run(command, check=True)  # Sequential translation units; no fast-math.
    print(f"Built {library}", flush=True)


def build_models(check):
    for name, profile in config.MODELS.items():
        project = config.MODEL_PROJECTS / name
        code = project / "jobs" / profile["job"] / "out" / "code"
        # Source proxy folders retain the actual three-p spelling from Lab 2.
        wrapper = config.REPO_DIR / "src/SCADE_AI_labs/lab2" / f"Code gen {name}" / f"Wrappper_{name}"
        resources = [project / "resources/constants.c", project / "keras_lib/resources/math_imported.c"]
        require([*resources, wrapper / "swan_config.h", wrapper / "swan_cg_files.txt",
                 code / f"{name}_{name}.h"])
        for line in (wrapper / "swan_cg_files.txt").read_text().splitlines():
            if line.strip() and not (code / line).is_file() and not (wrapper / line).is_file():
                raise FileNotFoundError(f"Missing generated source: {code / line}")
        sources = sorted(code.glob("*.c"))
        if not sources:
            raise FileNotFoundError(f"No C files in {code}")
        print(f"{name}: checked {len(sources) + len(resources)} C sources", flush=True)
        if not check:
            destination = config.BASE_DIR / "generated" / name / ("libmodel" + config.LIB_SUFFIX)
            compile_library(sources + resources, [code, wrapper], destination)


def build_supervisor(check):
    code = config.SUPERVISOR_PROJECT / "jobs" / config.SUPERVISOR_JOB / "out/code"
    export = config.SUPERVISOR_EXPORT
    module = config.SUPERVISOR_MODULE
    require([export / f"{module}.py", export / f"{module}.c", export / "swan_config.h"])
    sources = sorted(code.glob("*.c"))
    if not sources:
        raise FileNotFoundError(f"Export the supervisor job first: no C sources in {code}")
    proxy = (export / f"{module}.py").read_text()
    # Inspect before adapting: allocation returns a pointer and must keep it.
    if proxy.count(f'"{module}.dll"') != 1:
        raise ValueError("Expected one supervisor DLL literal; inspect the exported proxy.")
    for method in ("cycle_fct", "reset_fct"):
        if proxy.count(f"self.{method}.restype = ctypes.c_void_p") != 1:
            raise ValueError(f"Unexpected {method} return declaration; inspect the generated proxy.")
    if not re.search(rf"^class {re.escape(config.SUPERVISOR_CLASS)}\s*[:(]", proxy, re.M):
        raise ValueError("Set SUPERVISOR_CLASS to the actual generated root class.")
    print(f"Supervisor: checked {len(sources)} generated C sources and allocation helper", flush=True)
    if check:
        return
    destination = config.BASE_DIR / "generated/supervisor"
    library = destination / ("libsupervisor" + config.LIB_SUFFIX)
    # Unlike the stateless networks, the supervisor needs its allocation helper.
    compile_library(sources + [export / f"{module}.c"], [code, export], library)
    proxy = proxy.replace(f'"{module}.dll"', f'"{library.name}"')
    for method in ("cycle_fct", "reset_fct"):
        proxy = proxy.replace(f"self.{method}.restype = ctypes.c_void_p",
                              f"self.{method}.restype = None")
    proxy = "# Target-local copy adapted by Lab 3 build_native.py; regenerate to replace.\n" + proxy
    (destination / f"{module}.py").write_text(proxy)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("models", "supervisor", "all"), default="all")
    parser.add_argument("--check", action="store_true", help="Read-only input checks")
    args = parser.parse_args()
    if args.target in ("models", "all"):
        build_models(args.check)
    if args.target in ("supervisor", "all"):
        build_supervisor(args.check)


if __name__ == "__main__":
    main()
