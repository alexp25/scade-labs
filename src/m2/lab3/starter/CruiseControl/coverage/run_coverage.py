#!/usr/bin/env python3
"""run_coverage.py -- Module 2 Lab 3: structural coverage of Scade One generated C code.

What it does (every step is an ordinary gcc/gcov command -- in Activity 3B
you run them one at a time with manual_gcov.py before using this script):

  1. finds a GCC + gcov pair (by default the MinGW-w64 GCC that ships inside
     Scade One Student: <install>/contrib/mingw64/bin/gcc.exe);
  2. finds the C code Scade One generated from your Lab 4 Cruise Control
     model (<CruiseControl>/jobs/<codegen job>/out/code/);
  3. compiles the generated files WITH coverage instrumentation
     (--coverage, plus -fcondition-coverage for MC/DC when GCC >= 14) and
     links them with cc_test_driver.c (compiled WITHOUT instrumentation);
  4. replays every scenario CSV (<CruiseControl>/scenarios/*.csv by default)
     through the driver and checks each expected_throttle checkpoint
     (requirements-based VERIFICATION, same tolerance as Lab 4);
  5. runs gcov in JSON mode, once per scenario and once for all scenarios
     together, and reports statement, branch and MC/DC coverage, which
     scenario covers what, and a worklist of everything NOT covered.

Outputs (default <CruiseControl>/results/coverage/):
  coverage_summary.md      human-readable report -- your lab evidence
  verification.csv         every checkpoint: scenario, cycle, req, expected, actual, PASS/FAIL
  coverage_matrix.csv      every coverage item x every scenario (1 = covered by it alone)
  gcov/*.gcov              gcov's annotated copies of the generated sources
  html/index.html          HTML report: overview + annotated source per file (open in a browser)
  gcovr/index.html         only with --gcovr (needs: pip install gcovr)

Exit code: 0 = all gates passed, 1 = a checkpoint failed or a --fail-under
threshold was missed, 2 = setup problem (no compiler, no generated code, ...).

Only the Python standard library is needed (Python 3.8+).
Run `python run_coverage.py --help` for all options.
"""
import argparse
import csv
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from report_html import write_html

HERE = Path(__file__).resolve().parent
DRIVER_SRC = HERE / "cc_test_driver.c"
ROOT_SOURCE = "cruise_control_CC_design.c"   # identifies the Cruise Control codegen output
TOLERANCE = 1e-3                              # same as Lab 4's evaluate_cc_full_report.py
EXE = ".exe" if os.name == "nt" else ""


class SetupError(Exception):
    pass


# ----------------------------------------------------------------------------
# 1. Locating the toolchain, the generated code and the scenarios
# ----------------------------------------------------------------------------
def find_scade_install(explicit):
    candidates = []
    if explicit:
        candidates.append(explicit)
    if os.environ.get("SCADE_ONE_INSTALL"):
        candidates.append(os.environ["SCADE_ONE_INSTALL"])
    for pattern in (r"C:\Program Files\Ansys Inc\v*\Scade One*\Scade One",
                    r"C:\Program Files\ANSYS Inc\v*\Scade One*\Scade One"):
        candidates.extend(sorted(glob.glob(pattern), reverse=True))  # newest version first
    for c in candidates:
        if Path(c).is_dir():
            return Path(c)
    return None


def find_gcc(explicit, scade):
    if explicit:
        p = shutil.which(explicit) or (explicit if Path(explicit).is_file() else None)
        if not p:
            raise SetupError(f"--gcc {explicit!r} not found")
        return Path(p)
    if scade:
        p = scade / "contrib" / "mingw64" / "bin" / ("gcc" + EXE)
        if p.is_file():
            return p
    p = shutil.which("gcc")
    if p:
        return Path(p)
    raise SetupError(
        "No GCC found. Scade One Student ships one in <install>/contrib/mingw64/bin/ -- "
        "pass --scade-install <folder> or --gcc <path-to-gcc>.")


def find_gcov(explicit, gcc):
    """gcov MUST come from the same GCC as the compiler (the data formats differ per version)."""
    if explicit:
        p = shutil.which(explicit) or (explicit if Path(explicit).is_file() else None)
        if not p:
            raise SetupError(f"--gcov {explicit!r} not found")
        return Path(p)
    name = gcc.name.replace("gcc", "gcov")       # gcc.exe -> gcov.exe, gcc-14 -> gcov-14
    p = gcc.parent / name
    if p.is_file():
        return p
    p = shutil.which(name)
    if p:
        return Path(p)
    raise SetupError(f"No gcov next to {gcc} -- pass --gcov <path>.")


def find_codegen_dir(explicit, project):
    if explicit:
        d = Path(explicit)
        if not (d / ROOT_SOURCE).is_file():
            raise SetupError(f"{d} does not contain {ROOT_SOURCE}")
        return d
    jobs = [Path(p).parent for p in glob.glob(str(project / "jobs" / "*" / "out" / "code" / ROOT_SOURCE))]
    if jobs:
        return max(jobs, key=lambda d: (d / ROOT_SOURCE).stat().st_mtime)  # newest code generation
    exported = HERE / "generated"
    if (exported / ROOT_SOURCE).is_file():
        return exported
    raise SetupError(
        f"No generated code found under {project / 'jobs'}. In Scade One, run the code "
        "generation job of your Lab 4 project (CodeGenerationJob_CC) first, or pass --codegen-dir.")


def find_swan_include(explicit, codegen, scade, project):
    candidates = [Path(explicit)] if explicit else []
    candidates.append(codegen)
    if scade:
        candidates.append(scade / "resources" / "include")
    candidates.append(project / "cc_wrapper")             # Lab 4's wrapper folder has a copy
    for d in candidates:
        if (d / "swan_config.h").is_file():
            return d
    raise SetupError(
        "swan_config.h not found. It is in <Scade One install>/resources/include -- "
        "pass --scade-install or --swan-include.")


def collect_scenarios(args_scenarios, project):
    items = args_scenarios or [str(project / "scenarios")]
    found = []
    for item in items:
        p = Path(item)
        if p.is_dir():
            found.extend(sorted(p.glob("*.csv")))
        elif any(ch in item for ch in "*?["):
            found.extend(sorted(Path(x) for x in glob.glob(item)))
        elif p.is_file():
            found.append(p)
        else:
            raise SetupError(f"scenario {item!r} not found")
    unique = []
    for p in found:
        if p.resolve() not in [u.resolve() for u in unique]:
            unique.append(p)
    if not unique:
        raise SetupError("no scenario CSV files found")
    return unique


# ----------------------------------------------------------------------------
# 2. Building
# ----------------------------------------------------------------------------
def run(cmd, env, cwd=None, check=True):
    proc = subprocess.run([str(c) for c in cmd], env=env, cwd=cwd,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    if check and proc.returncode != 0:
        raise SetupError("command failed:\n  " + " ".join(f'"{c}"' for c in cmd) +
                         "\n" + proc.stdout + proc.stderr)
    return proc


def supports_condition_coverage(gcc, env, workdir):
    probe = workdir / "probe.c"
    probe.write_text("int f(int a, int b) { return a && b; }\n")
    proc = run([gcc, "-fcondition-coverage", "-c", probe, "-o", workdir / "probe.o"],
               env, check=False)
    for leftover in ("probe.c", "probe.o", "probe.gcno"):
        try:
            (workdir / leftover).unlink()
        except OSError:
            pass
    return proc.returncode == 0


def build(gcc, env, codegen, swan_include, build_dir, mcdc):
    obj_dir = build_dir / "obj"
    if build_dir.exists():
        shutil.rmtree(build_dir)
    obj_dir.mkdir(parents=True)
    common = ["-std=c99", "-O0", "-g", "-I", codegen, "-I", swan_include]
    cov = ["--coverage"] + (["-fcondition-coverage"] if mcdc else [])
    sources = sorted(codegen.glob("*.c"))
    objects = []
    for src in sources:
        obj = obj_dir / (src.stem + ".o")
        run([gcc] + common + cov + ["-c", src, "-o", obj], env)
        objects.append(obj)
    driver_obj = build_dir / "cc_test_driver.o"          # NOT instrumented
    run([gcc] + common + ["-c", DRIVER_SRC, "-o", driver_obj], env)
    exe = build_dir / ("cc_test_driver" + EXE)
    run([gcc, "--coverage", driver_obj] + objects + ["-o", exe], env)
    return exe, obj_dir, sources


# ----------------------------------------------------------------------------
# 3. Running scenarios (verification) and collecting coverage
# ----------------------------------------------------------------------------
def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def run_scenario(exe, env, scenario):
    proc = run([exe, scenario], env, check=False)
    if proc.returncode != 0:
        raise SetupError(f"driver failed on {scenario.name}:\n{proc.stderr}")
    outputs = {r["cycle"]: float(r["throttle"]) for r in csv.DictReader(proc.stdout.splitlines())}
    checks = []
    for row in read_csv(scenario):
        exp = (row.get("expected_throttle") or "").strip()
        if not exp:
            continue
        actual = outputs[row["cycle"]]
        checks.append({
            "scenario": scenario.stem, "cycle": row["cycle"], "req": row.get("req", ""),
            "expected": float(exp), "actual": actual,
            "status": "PASS" if abs(actual - float(exp)) <= TOLERANCE else "FAIL",
            "note": row.get("note", ""),
        })
    return len(outputs), checks


def clear_gcda(obj_dir):
    for f in obj_dir.glob("*.gcda"):
        f.unlink()


def gcov_json(gcov, env, obj_dir, sources, mcdc):
    """Return {basename: file-record} from gcov's JSON format (GCC >= 9)."""
    proc = run([gcov, "--json-format", "--stdout", "--branch-probabilities", "--branch-counts",
                "--object-directory", obj_dir] + list(sources) + (["--conditions"] if mcdc else []),
               env, cwd=obj_dir)
    files = {}
    decoder = json.JSONDecoder()
    text, pos = proc.stdout, 0
    while pos < len(text):                      # one JSON document per source file
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos >= len(text):
            break
        doc, pos = decoder.raw_decode(text, pos)
        for rec in doc.get("files", []):
            name = Path(rec["file"]).name
            if name.endswith(".c") and rec.get("lines"):
                files[name] = rec
    return files


def coverage_items(files):
    """Flatten gcov JSON into {item_id: (covered: bool, info)}.

    item kinds: S (statement = executable line), B (branch outcome),
    C (MC/DC condition outcome), F (function entered at least once).
    """
    items = {}
    for fname, rec in files.items():
        for fn in rec.get("functions", []):
            items[("F", fname, fn["start_line"], fn["name"])] = (fn["execution_count"] > 0, fn)
        for ln in rec["lines"]:
            n = ln["line_number"]
            items[("S", fname, n, "")] = (ln["count"] > 0, ln)
            for i, br in enumerate(ln.get("branches", [])):
                items[("B", fname, n, f"b{i}")] = (br["count"] > 0, ln)
            for ci, cond in enumerate(ln.get("conditions", [])):
                n_cond = cond["count"] // 2
                for k in range(n_cond):
                    items[("C", fname, n, f"d{ci}c{k}T")] = (k not in cond["not_covered_true"], ln)
                    items[("C", fname, n, f"d{ci}c{k}F")] = (k not in cond["not_covered_false"], ln)
    return items


def gcov_text_reports(gcov, env, obj_dir, sources, dest, mcdc):
    dest.mkdir(parents=True, exist_ok=True)
    for old in dest.glob("*.gcov"):
        old.unlink()
    flags = ["--branch-probabilities", "--branch-counts"] + (["--conditions"] if mcdc else [])
    run([gcov] + flags + ["--object-directory", obj_dir] + list(sources), env, cwd=dest)


# ----------------------------------------------------------------------------
# 4. Reporting
# ----------------------------------------------------------------------------
KIND_NAMES = {"S": "statements", "B": "branches", "C": "MC/DC outcomes", "F": "functions"}


def ratio(items, kind, fname=None):
    sel = [cov for (k, f, _, _), (cov, _) in items.items() if k == kind and (fname is None or f == fname)]
    return sum(sel), len(sel)


def pct(cov, tot):
    return "n/a" if tot == 0 else f"{100.0 * cov / tot:.1f}%"


def source_lines(codegen, fname):
    try:
        return (codegen / fname).read_text(errors="replace").splitlines()
    except OSError:
        return []


def describe_gap(kind, detail, text, fn_name):
    """A short hint for the gap worklist. A hint, not an answer -- you still decide WHY."""
    t = text.strip()
    if kind == "F":
        return f"function {detail} is never called by any scenario"
    if kind == "C":
        m = re.match(r"d(\d+)c(\d+)([TF])", detail)
        cond, val = int(m.group(2)), "true" if m.group(3) == "T" else "false"
        return f"condition {cond} never shown to independently make the decision {val}"
    if kind == "B":
        if t.startswith("switch"):
            return "a switch case (often the 'default:' one) is never taken"
        return f"branch {detail[1:]} never taken"
    if t.startswith("default") or "unreachable" in t:
        return "default case: the generator marks it unreachable"
    return f"line never executed (in {fn_name})"


def is_after_default(src, line):
    """True for the 'break;' that closes a 'default:' case (looks back past comments)."""
    for k in range(line - 2, max(line - 5, -1), -1):
        t = src[k].strip()
        if t.startswith("default"):
            return True
        if t and not t.startswith(("/*", "*", "//")):
            return False
    return False


def collect_gaps(codegen, totals):
    """Every item no scenario covered, one row each (a never-called function is one row)."""
    gaps = []
    dead_fns = {(f, info["name"]): info for (k, f, _, _), (c, info) in totals.items() if k == "F" and not c}
    for key in sorted(totals, key=lambda k: (k[1], k[2], "FSBC".index(k[0]), k[3])):
        kind, fname, line, detail = key
        covered, info = totals[key]
        if covered:
            continue
        if kind == "S" and (fname, info.get("function_name")) in dead_fns:
            continue                              # reported once, on the function row
        src = source_lines(codegen, fname)
        text = src[line - 1] if 0 < line <= len(src) else ""
        fn_name = info.get("function_name", info.get("name", "")) if isinstance(info, dict) else ""
        hint = describe_gap(kind, detail if kind != "F" else info["name"], text, fn_name)
        if kind == "F":
            hint += f" (lines {info['start_line']}-{info['end_line']} never executed)"
        elif kind == "S" and is_after_default(src, line):
            hint = "closes the default case above"
        gaps.append({"file": fname, "line": line, "kind": kind, "text": text.strip(), "hint": hint})
    return gaps


def write_reports(out, codegen, gcc_version, mcdc, scenarios, results, totals, per_scen, gaps):
    out.mkdir(parents=True, exist_ok=True)
    all_checks = [c for _, (_, checks) in results.items() for c in checks]

    with open(out / "verification.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["scenario", "cycle", "req", "expected", "actual", "status", "note"])
        w.writeheader()
        w.writerows(all_checks)

    names = [s.stem for s in scenarios]
    with open(out / "coverage_matrix.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kind", "file", "line", "item", "covered_by_all"] + names)
        for key in sorted(totals, key=lambda k: (k[1], k[2], k[0], k[3])):
            kind, fname, line, detail = key
            row = [KIND_NAMES[kind], fname, line, detail, int(totals[key][0])]
            row += [int(per_scen[n].get(key, (False, None))[0]) for n in names]
            w.writerow(row)

    md = []
    md.append("# Coverage report -- Cruise Control generated C code\n")
    md.append(f"- Generated code: `{codegen}`")
    md.append(f"- Compiler: {gcc_version}; MC/DC (`-fcondition-coverage`): {'yes' if mcdc else 'not supported by this GCC'}")
    md.append(f"- Scenarios ({len(scenarios)}): " + ", ".join(f"`{n}`" for n in names) + "\n")

    md.append("## 1. Verification -- do the outputs meet the requirements?\n")
    md.append("| Scenario | Cycles | Checkpoints | Passed | Failed | Requirements |")
    md.append("|---|---|---|---|---|---|")
    for s in scenarios:
        n_cycles, checks = results[s.stem]
        n_fail = sum(c["status"] == "FAIL" for c in checks)
        reqs = sorted({r.strip() for c in checks for r in c["req"].split(",") if r.strip()})
        md.append(f"| `{s.stem}` | {n_cycles} | {len(checks)} | {len(checks) - n_fail} | {n_fail} | {', '.join(reqs) or '-'} |")
    fails = [c for c in all_checks if c["status"] == "FAIL"]
    if fails:
        md.append("\nFailed checkpoints:\n")
        for c in fails:
            md.append(f"- `{c['scenario']}` cycle {c['cycle']} [{c['req']}]: expected {c['expected']:.3f}, "
                      f"actual {c['actual']:.3f} -- {c['note']}")
    md.append("")

    md.append("## 2. Structural coverage -- all scenarios together\n")
    md.append("| File | Statements | Branches | MC/DC outcomes | Functions |")
    md.append("|---|---|---|---|---|")
    fnames = sorted({k[1] for k in totals})
    for fname in fnames + [None]:
        cells = []
        for kind in ("S", "B", "C", "F"):
            cov, tot = ratio(totals, kind, fname)
            cells.append(f"{cov}/{tot} ({pct(cov, tot)})" if tot else "-")
        label = f"`{fname}`" if fname else "**Total**"
        md.append(f"| {label} | " + " | ".join(cells) + " |")
    md.append("")

    md.append("## 3. What each scenario covers on its own\n")
    md.append("*Unique* = items that no other scenario covers. A scenario with 0 unique items adds no "
              "structural coverage -- it may still be needed for a requirement.\n")
    md.append("| Scenario | Statements | Branches | MC/DC outcomes | Unique items |")
    md.append("|---|---|---|---|---|")
    for n in names:
        cells = [pct(*ratio(per_scen[n], k)) for k in ("S", "B", "C")]
        mine = {k for k, (c, _) in per_scen[n].items() if c}
        others = {k for m in names if m != n for k, (c, _) in per_scen[m].items() if c}
        md.append(f"| `{n}` | " + " | ".join(cells) + f" | {len(mine - others)} |")
    md.append("")

    md.append("## 4. Gap worklist -- not covered by any scenario\n")
    md.append("For each gap decide: **missing test** (a requirement exists, no scenario exercises it), "
              "**missing requirement** (the code does something no requirement asks for), "
              "**unreachable / defensive code** (justify it), or **deactivated code**.\n")
    md.append("| File:line | Kind | Source | Hint | Your classification |")
    md.append("|---|---|---|---|---|")
    for g in gaps:
        shown = g["text"].replace("|", "\\|")
        if len(shown) > 70:
            shown = shown[:67] + "..."
        md.append(f"| {g['file']}:{g['line']} | {KIND_NAMES[g['kind']]} | `{shown}` | {g['hint']} | |")
    if not gaps:
        md.append("| - | - | - | everything is covered | |")
    md.append("")
    md.append("Annotated sources: `gcov/*.gcov` (`#####` = line never executed, "
              "`branch N taken 0` = branch never taken, `condition N not covered (true/false)` = MC/DC gap).\n")

    (out / "coverage_summary.md").write_text("\n".join(md), encoding="utf-8")
    return all_checks


def console_summary(scenarios, results, totals):
    print()
    print("=" * 74)
    print("  VERIFICATION (requirements-based checkpoints)")
    print("=" * 74)
    for s in scenarios:
        n_cycles, checks = results[s.stem]
        n_fail = sum(c["status"] == "FAIL" for c in checks)
        verdict = "no checkpoints" if not checks else ("PASS" if n_fail == 0 else f"FAIL ({n_fail})")
        print(f"  {s.stem:44s} {n_cycles:3d} cycles  {len(checks):3d} checks  {verdict}")
    print("=" * 74)
    print("  STRUCTURAL COVERAGE (all scenarios together)")
    print("=" * 74)
    for kind in ("S", "B", "C", "F"):
        cov, tot = ratio(totals, kind)
        print(f"  {KIND_NAMES[kind]:16s} {cov:4d} / {tot:<4d} {pct(cov, tot):>7s}")
    print("=" * 74)


def run_gcovr_html(gcov, env, codegen, obj_dir, out):
    probe = run([sys.executable, "-m", "gcovr", "--version"], env, check=False)
    if probe.returncode != 0:
        print("  --gcovr: gcovr is not installed (pip install gcovr); skipped.")
        return
    html = out / "gcovr"
    if html.exists():
        shutil.rmtree(html)
    html.mkdir(parents=True)
    run([sys.executable, "-m", "gcovr", "--gcov-executable", gcov, "--root", codegen,
         "--html-details", html / "index.html", "--print-summary", obj_dir], env, cwd=obj_dir)
    print(f"  gcovr report: {html / 'index.html'}")


# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", default=str(HERE.parent),
                    help="the Lab 4 CruiseControl folder (default: the folder containing coverage/)")
    ap.add_argument("--codegen-dir", help="folder with the generated .c/.h (default: newest jobs/*/out/code, then coverage/generated)")
    ap.add_argument("--scenarios", nargs="+", help="scenario CSV files, folders or globs (default: <project>/scenarios)")
    ap.add_argument("--scade-install", help="Scade One install folder (the one containing contrib/ and resources/)")
    ap.add_argument("--gcc", help="C compiler to use (default: Scade One's bundled MinGW gcc, then gcc on PATH)")
    ap.add_argument("--gcov", help="gcov matching that compiler (default: next to the compiler)")
    ap.add_argument("--swan-include", help="folder containing swan_config.h")
    ap.add_argument("--out", help="report folder (default: <project>/results/coverage)")
    ap.add_argument("--no-mcdc", action="store_true", help="do not use -fcondition-coverage")
    ap.add_argument("--gcovr", action="store_true",
                    help="also write gcovr's HTML report to <out>/gcovr/ (needs: pip install gcovr); "
                         "the built-in report in <out>/html/ is always written")
    ap.add_argument("--fail-under-statements", type=float, default=0, metavar="PCT")
    ap.add_argument("--fail-under-branches", type=float, default=0, metavar="PCT")
    ap.add_argument("--fail-under-mcdc", type=float, default=0, metavar="PCT")
    ap.add_argument("--export-generated", action="store_true",
                    help="copy the generated .c/.h (and swan_config.h) into coverage/generated/ so they can be "
                         "committed and used by CI, where jobs/ and Scade One do not exist")
    args = ap.parse_args()

    try:
        project = Path(args.project).resolve()
        scade = find_scade_install(args.scade_install)
        gcc = find_gcc(args.gcc, scade)
        gcov = find_gcov(args.gcov, gcc)
        codegen = find_codegen_dir(args.codegen_dir, project).resolve()
        swan_include = find_swan_include(args.swan_include, codegen, scade, project).resolve()
        scenarios = collect_scenarios(args.scenarios, project)
        out = Path(args.out).resolve() if args.out else project / "results" / "coverage"
        build_dir = HERE / "build"

        env = dict(os.environ)
        env["PATH"] = str(gcc.parent) + os.pathsep + env.get("PATH", "")   # MinGW needs its own bin/
        gcc_version = run([gcc, "--version"], env).stdout.splitlines()[0]

        print(f"Compiler      : {gcc}\n                {gcc_version}")
        print(f"gcov          : {gcov}")
        print(f"Generated code: {codegen}")
        print(f"swan_config.h : {swan_include}")
        print(f"Scenarios     : {len(scenarios)} file(s)")

        if args.export_generated:
            dest = HERE / "generated"
            dest.mkdir(exist_ok=True)
            for f in list(codegen.glob("*.c")) + list(codegen.glob("*.h")) + [swan_include / "swan_config.h"]:
                if f.resolve() != (dest / f.name).resolve():
                    shutil.copy2(f, dest / f.name)
            print(f"Exported generated code to {dest} -- commit it as a GENERATED configuration item.")

        build_dir.mkdir(exist_ok=True)
        mcdc = not args.no_mcdc and supports_condition_coverage(gcc, env, build_dir)
        if not args.no_mcdc and not mcdc:
            print("NOTE: this GCC has no -fcondition-coverage (needs GCC 14+); MC/DC is skipped.")

        exe, obj_dir, sources = build(gcc, env, codegen, swan_include, build_dir, mcdc)

        results, per_scen = {}, {}
        for s in scenarios:                       # each scenario alone -> who covers what
            clear_gcda(obj_dir)
            results[s.stem] = run_scenario(exe, env, s)
            per_scen[s.stem] = coverage_items(gcov_json(gcov, env, obj_dir, sources, mcdc))

        clear_gcda(obj_dir)                       # all scenarios together -> the totals
        for s in scenarios:
            run_scenario(exe, env, s)
        total_files = gcov_json(gcov, env, obj_dir, sources, mcdc)
        totals = coverage_items(total_files)
        gcov_text_reports(gcov, env, obj_dir, sources, out / "gcov", mcdc)

        gaps = collect_gaps(codegen, totals)
        all_checks = write_reports(out, codegen, gcc_version, mcdc, scenarios, results, totals, per_scen, gaps)
        html_index = write_html(out, codegen, gcc_version, mcdc, scenarios, results, totals, per_scen,
                                total_files, gaps)
        console_summary(scenarios, results, totals)
        if args.gcovr:
            run_gcovr_html(gcov, env, codegen, obj_dir, out)
        print(f"  {len(gaps)} coverage gap(s) listed in {out / 'coverage_summary.md'}")
        print(f"  HTML report: {html_index}   <- open it in a browser")
    except SetupError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    failed = []
    if any(c["status"] == "FAIL" for c in all_checks):
        failed.append("verification checkpoint(s) failed")
    for kind, limit in (("S", args.fail_under_statements), ("B", args.fail_under_branches),
                        ("C", args.fail_under_mcdc)):
        cov, tot = ratio(totals, kind)
        if limit and tot and 100.0 * cov / tot < limit:
            failed.append(f"{KIND_NAMES[kind]} {pct(cov, tot)} < {limit}%")
    if failed:
        print("GATE FAILED: " + "; ".join(failed))
        return 1
    print("GATE PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
