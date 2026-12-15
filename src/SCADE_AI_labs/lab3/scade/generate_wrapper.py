"""Run on Windows AFTER building the graphical supervisor and executing its C job."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", required=True, type=Path, help="Installed Scade One directory")
    parser.add_argument("--project", type=Path,
                        default=Path(__file__).parent / "AISupervisor/AISupervisor.sproj")
    parser.add_argument("--job", default="CodeGenerationJob_supervisor", help="IDE job name, not directory ID")
    args = parser.parse_args()
    from ansys.scadeone.core import ScadeOne
    from ansys.scadeone.core.svc.pywrapper.python_wrapper import PythonWrapper

    app = ScadeOne(install_dir=str(args.install))
    project = app.load_project(args.project.resolve())
    project.load_jobs()
    # This API appends the output name to target_dir itself.
    PythonWrapper(project, args.job, output="supervisor_wrapper",
                  target_dir=Path(__file__).resolve().parent).generate()
    print("Exported supervisor_wrapper. Preserve these files unchanged when transferring.")


if __name__ == "__main__":
    main()
