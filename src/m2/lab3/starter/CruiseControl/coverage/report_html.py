"""report_html.py -- the HTML coverage report written by run_coverage.py.

Standard library only. Writes <out>/html/index.html (overview) and one page per
generated .c file (annotated source). Open index.html in any browser; the pages
are self-contained (no internet needed).
"""
import datetime
import html
from pathlib import Path

KINDS = (("S", "Statements"), ("B", "Branches"), ("C", "MC/DC outcomes"), ("F", "Functions"))

CSS = """
:root { --navy:#0D1B2A; --blue:#1565C0; --sky:#1E88E5; --ice:#EEF4FB; --line:#DDE3EA;
        --ok:#2E7D32; --okbg:#E8F5E9; --warn:#B26A00; --warnbg:#FFF4E0; --bad:#C62828; --badbg:#FDECEA;
        --mono:'Cascadia Code','Consolas','DejaVu Sans Mono',monospace; }
* { box-sizing:border-box; }
body { margin:0; font-family:'Segoe UI',Roboto,Helvetica,Arial,sans-serif; color:#1F2933; background:#F6F8FB; }
header { background:var(--navy); color:#fff; padding:1.4rem 2rem 1.2rem; }
header h1 { margin:0 0 .35rem; font-size:1.35rem; font-weight:600; }
header .meta { color:#B0BEC5; font-size:.82rem; line-height:1.6; }
header .meta code { color:#E3F2FD; }
header a { color:#90CAF9; }
main { max-width:1180px; margin:0 auto; padding:1.5rem 2rem 3rem; }
h2 { font-size:1.1rem; margin:2rem 0 .3rem; color:var(--navy); }
p.note { margin:.2rem 0 .8rem; color:#52606D; font-size:.88rem; }
.cards { display:grid; grid-template-columns:repeat(4,1fr); gap:1rem; margin-top:.5rem; }
.card { background:#fff; border:1px solid var(--line); border-radius:8px; padding:1rem 1.1rem; }
.card .label { font-size:.78rem; text-transform:uppercase; letter-spacing:.05em; color:#52606D; }
.card .pct { font-size:1.9rem; font-weight:600; margin:.2rem 0; }
.card .frac { font-size:.82rem; color:#52606D; }
.bar { height:8px; background:#E4E7EB; border-radius:4px; overflow:hidden; min-width:70px; }
.bar > span { display:block; height:100%; }
.hi { color:var(--ok); } .hi .bar>span, .bar>span.hi { background:var(--ok); }
.mid { color:var(--warn); } .bar>span.mid { background:#F0A020; }
.lo { color:var(--bad); } .bar>span.lo { background:var(--bad); }
table { width:100%; border-collapse:collapse; background:#fff; border:1px solid var(--line);
        border-radius:8px; overflow:hidden; font-size:.88rem; }
th { background:var(--ice); text-align:left; font-weight:600; color:var(--navy); padding:.55rem .7rem;
     border-bottom:1px solid var(--line); }
td { padding:.5rem .7rem; border-bottom:1px solid #EEF1F4; vertical-align:middle; }
tr:last-child td { border-bottom:none; }
td.num { text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }
td.cell { min-width:150px; }
td.cell .t { font-size:.8rem; color:#52606D; display:flex; justify-content:space-between; margin-bottom:3px; }
code, .src { font-family:var(--mono); font-variant-ligatures:none; font-feature-settings:'liga' 0, 'calt' 0; }
td code { font-size:.82rem; background:#F1F4F8; padding:.05rem .3rem; border-radius:3px; }
a { color:var(--blue); text-decoration:none; } a:hover { text-decoration:underline; }
.badge { display:inline-block; padding:.12rem .5rem; border-radius:10px; font-size:.76rem; font-weight:600; }
.b-pass { background:var(--okbg); color:var(--ok); } .b-fail { background:var(--badbg); color:var(--bad); }
.b-none { background:#ECEFF1; color:#52606D; }
tr.total td { font-weight:600; background:#FAFBFC; }
.kind { font-size:.76rem; font-weight:600; padding:.1rem .45rem; border-radius:4px; background:#ECEFF1; color:#37474F; }
.k-S { background:var(--badbg); color:var(--bad); } .k-B { background:var(--warnbg); color:var(--warn); }
.k-C { background:#EDE7F6; color:#5E35B1; } .k-F { background:#E3F2FD; color:var(--blue); }
.blank { color:#9AA5B1; font-style:italic; }
/* annotated source */
.toolbar { display:flex; flex-wrap:wrap; gap:1rem; align-items:center; margin:.6rem 0 .8rem; font-size:.86rem; }
.toolbar select { font-size:.86rem; padding:.25rem .4rem; }
.legend span { display:inline-flex; align-items:center; gap:.3rem; margin-right:.9rem; }
.sw { width:14px; height:14px; border-radius:3px; display:inline-block; border:1px solid rgba(0,0,0,.25); }
table.code { font-size:.8rem; border-radius:8px; }
table.code td { padding:0 .6rem; border:none; line-height:1.55; white-space:pre; }
table.code td.ln { color:#9AA5B1; text-align:right; user-select:none; width:1%; border-right:1px solid var(--line); }
table.code td.cnt { text-align:right; width:1%; color:#52606D; border-right:1px solid var(--line); }
table.code td.mk { width:1%; white-space:nowrap; border-right:1px solid var(--line); }
table.code td.src { width:auto; }
table.code td.by { width:1%; white-space:nowrap; color:#7B8794; font-size:.72rem; border-left:1px solid var(--line); }
tr.l-ok td.src, tr.l-ok td.cnt { background:var(--okbg); }
tr.l-part td.src, tr.l-part td.cnt { background:var(--warnbg); }
tr.l-nc td.src, tr.l-nc td.cnt { background:var(--badbg); }
tr.l-nc td.cnt { color:var(--bad); font-weight:600; }
table.code.single td.cnt, table.code.single td.mk { opacity:.3; }
tr:target td { outline:2px solid var(--sky); outline-offset:-2px; }
.m { display:inline-block; font-size:.7rem; font-weight:600; padding:0 .35rem; border-radius:3px; margin-right:.2rem;
     cursor:help; font-family:'Segoe UI',Arial,sans-serif; }
.m-ok { background:#C8E6C9; color:#1B5E20; } .m-bad { background:#FFCDD2; color:#B71C1C; }
.fnlist td { font-size:.84rem; }
footer { color:#7B8794; font-size:.78rem; margin-top:2rem; }
@media (max-width:820px) { .cards { grid-template-columns:repeat(2,1fr); } main { padding:1rem; } }
"""

SCRIPT = """
const sel = document.getElementById('scen');
if (sel) sel.addEventListener('change', () => {
  const v = sel.value;
  document.querySelectorAll('tr[data-c]').forEach(tr => {
    tr.classList.remove('l-ok', 'l-part', 'l-nc');
    if (v === 'all') { tr.classList.add(tr.dataset.c); return; }
    const by = (tr.dataset.s || '').split(' ');
    tr.classList.add(by.includes(v) ? 'l-ok' : 'l-nc');
  });
  document.getElementById('scen-note').style.display = v === 'all' ? 'none' : 'inline';
  document.querySelector('table.code').classList.toggle('single', v !== 'all');
});
"""


def _e(s):
    return html.escape(str(s), quote=True)


def _pct(cov, tot):
    return None if tot == 0 else 100.0 * cov / tot


def _level(p):
    return "hi" if p is None or p >= 90 else ("mid" if p >= 75 else "lo")


def _cell(cov, tot):
    p = _pct(cov, tot)
    if p is None:
        return '<td class="cell"><span class="blank">none</span></td>'
    lv = _level(p)
    return (f'<td class="cell"><div class="t"><span>{cov} / {tot}</span><b class="{lv}">{p:.1f}%</b></div>'
            f'<div class="bar"><span class="{lv}" style="width:{p:.1f}%"></span></div></td>')


def _ratio(items, kind, fname=None):
    sel = [c for (k, f, _, _), (c, _) in items.items() if k == kind and (fname is None or f == fname)]
    return sum(sel), len(sel)


def _page(title, header_html, body_html, script=""):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{_e(title)}</title><style>{CSS}</style></head><body>'
            f'<header>{header_html}</header><main>{body_html}'
            f'<footer>Generated by run_coverage.py on {datetime.datetime.now():%Y-%m-%d %H:%M}. '
            f'Coverage measured by gcov on the generated C code.</footer></main>'
            + (f"<script>{script}</script>" if script else "") + "</body></html>")


def _page_name(fname):
    return fname.replace(".", "_") + ".html"


def _scen_label(name):
    return name.split("_", 1)[0]          # tc01_cc_disabled_passthrough -> tc01


def write_html(out, codegen, gcc_version, mcdc, scenarios, results, totals, per_scen, files, gaps):
    """out: report folder; files: gcov JSON records of the cumulative run; gaps: rows from collect_gaps()."""
    dest = Path(out) / "html"
    dest.mkdir(parents=True, exist_ok=True)
    for old in dest.glob("*.html"):
        old.unlink()
    names = [s.stem for s in scenarios]
    fnames = sorted(files)

    head = (f'<h1>Structural coverage &amp; verification: Cruise Control generated C</h1>'
            f'<div class="meta">Generated code: <code>{_e(codegen)}</code><br>'
            f'Compiler: {_e(gcc_version)} &middot; MC/DC (<code>-fcondition-coverage</code>): '
            f'{"yes" if mcdc else "not supported by this GCC"} &middot; {len(names)} scenario(s)</div>')
    b = []

    # --- summary cards
    b.append('<h2>Coverage, all scenarios together</h2><div class="cards">')
    for kind, label in KINDS:
        cov, tot = _ratio(totals, kind)
        p = _pct(cov, tot)
        lv = _level(p)
        shown = "n/a" if p is None else f"{p:.1f}%"
        b.append(f'<div class="card"><div class="label">{label}</div><div class="pct {lv}">{shown}</div>'
                 f'<div class="bar"><span class="{lv}" style="width:{p or 0:.1f}%"></span></div>'
                 f'<div class="frac">{cov} of {tot} covered</div></div>')
    b.append("</div>")

    # --- verification
    b.append('<h2>1. Verification: do the outputs meet the requirements?</h2>'
             '<p class="note">Every <code>expected_throttle</code> checkpoint of every scenario, '
             'compared with tolerance 0.001. Coverage says what <em>ran</em>; this table says whether '
             'it was <em>right</em>.</p>')
    b.append("<table><tr><th>Scenario</th><th>Cycles</th><th>Checkpoints</th><th>Passed</th>"
             "<th>Failed</th><th>Requirements</th><th>Result</th></tr>")
    for n in names:
        n_cycles, checks = results[n]
        n_fail = sum(c["status"] == "FAIL" for c in checks)
        reqs = sorted({r.strip() for c in checks for r in c["req"].split(",") if r.strip()})
        badge = ('<span class="badge b-none">no checkpoints</span>' if not checks else
                 '<span class="badge b-pass">PASS</span>' if n_fail == 0 else
                 f'<span class="badge b-fail">FAIL ({n_fail})</span>')
        b.append(f'<tr><td><code>{_e(n)}</code></td><td class="num">{n_cycles}</td>'
                 f'<td class="num">{len(checks)}</td><td class="num">{len(checks) - n_fail}</td>'
                 f'<td class="num">{n_fail}</td><td>{_e(", ".join(reqs)) or "-"}</td><td>{badge}</td></tr>')
    b.append("</table>")
    fails = [c for n in names for c in results[n][1] if c["status"] == "FAIL"]
    if fails:
        b.append('<p class="note" style="margin-top:.9rem"><b>Failed checkpoints</b></p>'
                 "<table><tr><th>Scenario</th><th>Cycle</th><th>Requirement</th><th>Expected</th>"
                 "<th>Actual</th><th>Note</th></tr>")
        for c in fails:
            b.append(f'<tr><td><code>{_e(c["scenario"])}</code></td><td class="num">{_e(c["cycle"])}</td>'
                     f'<td>{_e(c["req"])}</td><td class="num">{c["expected"]:.3f}</td>'
                     f'<td class="num lo">{c["actual"]:.3f}</td><td>{_e(c["note"])}</td></tr>')
        b.append("</table>")

    # --- per file
    b.append('<h2>2. Structural coverage per generated file</h2>'
             '<p class="note">Click a file to see its annotated source.</p>')
    b.append("<table><tr><th>File</th>" + "".join(f"<th>{l}</th>" for _, l in KINDS) + "</tr>")
    for fname in fnames + [None]:
        label = (f'<a href="{_page_name(fname)}"><code>{_e(fname)}</code></a>' if fname else "Total")
        cls = ' class="total"' if fname is None else ""
        b.append(f"<tr{cls}><td>{label}</td>" + "".join(_cell(*_ratio(totals, k, fname)) for k, _ in KINDS) + "</tr>")
    b.append("</table>")

    # --- per scenario
    b.append('<h2>3. What each scenario covers on its own</h2>'
             '<p class="note"><em>Unique</em> = items no other scenario covers. A scenario with 0 unique '
             'items adds no structural coverage, but it may still be needed to verify a requirement.</p>')
    b.append("<table><tr><th>Scenario</th>" + "".join(f"<th>{l}</th>" for k, l in KINDS if k != "F")
             + "<th>Unique items</th></tr>")
    for n in names:
        mine = {k for k, (c, _) in per_scen[n].items() if c}
        others = {k for m in names if m != n for k, (c, _) in per_scen[m].items() if c}
        uniq = len(mine - others)
        b.append(f"<tr><td><code>{_e(n)}</code></td>"
                 + "".join(_cell(*_ratio(per_scen[n], k)) for k, _ in KINDS if k != "F")
                 + '<td class="num">' + ('<span class="blank">0</span>' if uniq == 0 else f"<b>{uniq}</b>")
                 + "</td></tr>")
    b.append("</table>")

    # --- gaps
    b.append('<h2>4. Gap worklist: not covered by any scenario</h2>'
             '<p class="note">Classify each gap: <b>missing test</b>, <b>missing requirement</b>, '
             '<b>unreachable / defensive code</b> (justify it) or <b>deactivated code</b>. '
             'The hint is a starting point, not the answer.</p>')
    b.append("<table><tr><th>Where</th><th>Kind</th><th>Source</th><th>Hint</th></tr>")
    kind_label = dict(KINDS)
    for g in gaps:
        b.append(f'<tr><td><a href="{_page_name(g["file"])}#L{g["line"]}"><code>{_e(g["file"])}:{g["line"]}</code></a></td>'
                 f'<td><span class="kind k-{g["kind"]}">{kind_label[g["kind"]]}</span></td>'
                 f'<td><code>{_e(g["text"])}</code></td><td>{_e(g["hint"])}</td></tr>')
    if not gaps:
        b.append('<tr><td colspan="4">Everything is covered.</td></tr>')
    b.append("</table>")

    (dest / "index.html").write_text(_page("Coverage report", head, "".join(b)), encoding="utf-8")
    for fname in fnames:
        _write_source_page(dest, codegen, fname, files[fname], totals, per_scen, names, mcdc)
    return dest / "index.html"


def _write_source_page(dest, codegen, fname, rec, totals, per_scen, names, mcdc):
    try:
        src = (Path(codegen) / fname).read_text(errors="replace").splitlines()
    except OSError:
        src = []
    lines = {ln["line_number"]: ln for ln in rec["lines"]}
    by = {}                                           # line -> indices of scenarios that execute it alone
    for i, n in enumerate(names):
        for (k, f, line, _), (c, _) in per_scen[n].items():
            if k == "S" and f == fname and c:
                by.setdefault(line, []).append(i)

    head = (f'<h1><code>{_e(fname)}</code></h1><div class="meta"><a href="index.html">&larr; back to the overview</a>'
            f' &middot; ' + " &middot; ".join(
                f'{label}: {c}/{t}' for (k, label) in KINDS for c, t in [_ratio(totals, k, fname)])
            + "</div>")
    b = []
    funcs = sorted(rec.get("functions", []), key=lambda fn: fn["start_line"])
    if funcs:
        b.append('<h2>Functions</h2><table class="fnlist"><tr><th>Function</th><th>Calls</th><th>Lines</th></tr>')
        for fn in funcs:
            cnt = fn["execution_count"]
            b.append(f'<tr><td><a href="#L{fn["start_line"]}"><code>{_e(fn["name"])}</code></a></td>'
                     f'<td class="num {"lo" if cnt == 0 else ""}">{cnt if cnt else "never called"}</td>'
                     f'<td class="num">{fn["start_line"]}&ndash;{fn["end_line"]}</td></tr>')
        b.append("</table>")

    opts = "".join(f'<option value="{i}">{_e(n)} only</option>' for i, n in enumerate(names))
    b.append('<h2>Annotated source</h2><div class="toolbar">'
             f'<label>Scenario: <select id="scen"><option value="all">all scenarios together</option>{opts}</select></label>'
             '<span id="scen-note" style="display:none;color:#52606D">statements only: green = executed by this scenario; counts and markers (faded) are for all scenarios</span>'
             '<span class="legend"><span><i class="sw" style="background:var(--okbg)"></i>covered</span>'
             '<span><i class="sw" style="background:var(--warnbg)"></i>executed, but a branch or MC/DC outcome is missing</span>'
             '<span><i class="sw" style="background:var(--badbg)"></i>never executed</span></span></div>'
             '<p class="note">Count = times the line ran (all scenarios). <span class="m m-ok">B 2/2</span> branches taken, '
             '<span class="m m-bad">C 2/4</span> MC/DC condition outcomes shown independent &mdash; hover a marker for details. '
             'Right column: scenarios that execute the line on their own.</p>')
    b.append('<table class="code">')
    for no, text in enumerate(src, 1):
        ln = lines.get(no)
        if ln is None:
            b.append(f'<tr id="L{no}"><td class="ln">{no}</td><td class="cnt"></td><td class="mk"></td>'
                     f'<td class="src">{_e(text)}</td><td class="by"></td></tr>')
            continue
        marks, partial = [], False
        brs = ln.get("branches", [])
        if brs:
            taken = sum(br["count"] > 0 for br in brs)
            tip = "\n".join(f"branch {i}: " + (f"taken {br['count']}x" if br["count"] else "NEVER taken")
                            for i, br in enumerate(brs))
            ok = taken == len(brs)
            partial |= not ok
            marks.append(f'<span class="m {"m-ok" if ok else "m-bad"}" title="{_e(tip)}">B {taken}/{len(brs)}</span>')
        for cond in ln.get("conditions", []) if mcdc else []:
            n_cond = cond["count"] // 2
            tips = []
            for k in range(n_cond):
                miss = [v for v, lst in (("true", cond["not_covered_true"]), ("false", cond["not_covered_false"]))
                        if k in lst]
                tips.append(f"condition {k}: " + ("shown independent both ways" if not miss
                                                  else "NOT shown independent when " + " / ".join(miss)))
            ok = cond["covered"] == cond["count"]
            partial |= not ok
            marks.append(f'<span class="m {"m-ok" if ok else "m-bad"}" title="{_e(chr(10).join(tips))}">'
                         f'C {cond["covered"]}/{cond["count"]}</span>')
        cls = "l-nc" if ln["count"] == 0 else ("l-part" if partial else "l-ok")
        idx = by.get(no, [])
        who = " ".join(_scen_label(names[i]) for i in idx)
        full = ", ".join(names[i] for i in idx)
        b.append(f'<tr id="L{no}" class="{cls}" data-c="{cls}" data-s="{" ".join(map(str, idx))}">'
                 f'<td class="ln">{no}</td><td class="cnt">{ln["count"] if ln["count"] else "#####"}</td>'
                 f'<td class="mk">{"".join(marks)}</td><td class="src">{_e(text)}</td>'
                 f'<td class="by" title="{_e(full)}">{_e(who)}</td></tr>')
    b.append("</table>")
    (dest / _page_name(fname)).write_text(_page(fname, head, "".join(b), SCRIPT), encoding="utf-8")
