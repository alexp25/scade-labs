# Architecture

This is a static-content educational repository — the lab content itself is
served with **no** backend or deployment service beyond GitHub Pages; "the
architecture" is: a Jekyll-built static site + a parallel source tree +
legacy archives. As of ADR 0002
(`.agents/decisions/0002-firebase-backend-for-auth-and-progress.md`), the
site additionally has one external backend, added client-side only:
**Firebase** (Authentication + Firestore), used solely for optional login,
progress tracking, and the admin panel — see "Backend (Firebase)" below. Lab
content itself remains fully public and does not require login.

## Real repository structure

```
scade-labs/
├── README.md, readme.txt, readme_local_setup.txt   root pointers + local-run instructions
├── AGENTS.md, CLAUDE.md, .agents/, project_docs/    agent/maintainer documentation (this tree)
├── docs/                 GitHub Pages publishing root (Jekyll site) — PUBLIC
│   ├── Gemfile, Gemfile.lock, _config.yml           Jekyll/theme config
│   ├── index.html                                    portfolio page (static HTML, no front matter)
│   ├── assets/css/syntax.css                         Rouge syntax-highlight CSS (unreferenced by any page — see publishing.md)
│   ├── lab2/{index.html, lab.md}                     Lab 2 page (no img/)
│   ├── lab3/{index.html, lab.md, img/}               Lab 3 page (requirements + Scade One/Swan intro + Limiter/Counter + traceability)
│   ├── lab4/{index.html, lab.md, lab_old.md, img/}   Lab 4 page (Cruise Control design/implementation/traceability; lab_old.md is unused/orphaned)
│   ├── lab5/{index.html, lab.md}                     Lab 5 page (design principles, reading + quiz only, no src/lab5/) — see note below, this tree predates its addition
│   ├── lab6/{index.html, lab.md}                     Lab 6 page (software architecture, reading + hands-on written exercise + quiz, no src/lab6/; the only lab page loading Mermaid.js)
│   ├── m2/lab1/{index.html, lab.md, cmp-submit.js, CMP_template_CruiseControl.docx}  Module 2 · Lab 1 (CM Plan; ID `m2-lab1`; two levels deep → `../../` asset paths — ADR 0003)
│   ├── m2/lab2/{index.html, lab.md, repo-checker.js}  Module 2 · Lab 2 (CM + change management on GitHub, inline SVG diagrams, repo checker; ID `m2-lab2`)
│   ├── m2/lab3/{index.html, lab.md}  Module 2 · Lab 3 (V&V + gcov coverage of generated C; ID `m2-lab3`; starter src/m2/lab3/starter/CruiseControl/ — ADR 0004; slides `docs/courses/m2-lab3.pdf`)
│   ├── courses/{lab1..lab6, m2-lab1, m2-lab2, m2-lab3}.pdf, ieee-828-2012.pdf  published slide decks for the "Course Slides" button + the IEEE 828 standard linked from M2 Lab 1
│   ├── assets/js/{firebase-config.js, firebase-client.js, auth-header.js}  Firebase bootstrap + shared auth/tracking widget (ADR 0002)
│   ├── account/index.html                            login/register + "my progress" page
│   ├── admin/index.html                               admin-only progress view (protected by Firestore rules, not by hiding this URL)
│   └── changelog/{index.html, changelog.md}           admin-only curated changelog (UI-gated only — see note below)
├── firestore.rules       Firestore Security Rules source of truth — hand-pasted into the Firebase console, no deploy pipeline (ADR 0002)
├── src/                  lab source code — NOT published, not linked from docs/
│   ├── lab2/{starter, solution, README.md, .gitignore}
│   ├── lab3/{starter, solution}  (both hold requirements text + a Scade One project — demo.sproj, blocks.swan, test.swant, wrappers, Python test scripts; starter/ has blocks.swan/test.swant flattened, which breaks Scade One's discovery, left as-is per maintainer instruction; solution/ has the correct assets/ layout and actually opens — see .agents/scade-models.md)
│   └── lab4/starter/CruiseControl/  (Swan model + C/Python wrapper; populated/working, doubles as the reference — no separate solution/)
│   └── m2/lab1/{tools/build_cmp_docs.py, solution/CMP_CruiseControl_reference.docx, README.md}  generator for both CMP .docx files + instructor-only reference (never under docs/)
│   └── m2/lab3/{starter/CruiseControl/, solution/{coverage_findings.md, scenarios/}, README.md}  starter = copy of the Lab 4 starter project + coverage/ kit; instructor-only answer key + reference scenarios
├── old/                  tracked legacy archive (old/lab2_old/, old/scade_demo/) — superseded, not linked from any published page
└── scade_demo/           untracked local Scade One codegen job output at repo root — not part of the curriculum, left as-is
```

## Backend (Firebase)

Per ADR 0002, `docs/` now optionally talks to a Firebase project client-side
(Firebase Web SDK loaded from `gstatic.com` as ES modules — no bundler, no
Firebase CLI, no build step). This does not change the Jekyll/static-hosting
model above; it is an additional runtime dependency loaded by the browser.

- **Auth**: Firebase Authentication, email/password only.
- **Data** (Firestore): three collections — `profiles/{uid}` (email,
  `isAdmin` flag), `labOpens/{uid}_{labId}` (per-user, per-lab open counts),
  `quizAttempts/{autoId}` (append-only score log for quizzes, Lab 2's
  code-run "test" results, and — as of Lab 6 — each diagram canvas's
  `✓ Check` click, `quizId: "diagram-1"`/`"diagram-2"`, same shape and same
  `window.recordQuizAttempt()` call as an actual quiz).
- **Admin model**: `isAdmin` can only be set to `true` via a maintainer
  manually editing the document in the Firebase console — no application
  code path can set it, so a client can never self-promote. Every read of
  another user's data is gated by `firestore.rules`' `isAdmin()` function,
  which re-derives admin status from the caller's own `profiles` document on
  the server side. `docs/admin/index.html`'s client-side redirect/checks are
  a UX convenience, not the actual security boundary.
- **Lab content stays public**: login is required only to record progress
  and to view `/admin/`; no lab page redirects anonymous visitors.
- **`/changelog/` is UI-gated only, not truly secured**: unlike `/admin/`
  (whose data lives in Firestore and is enforced server-side by
  `firestore.rules`), `docs/changelog/changelog.md` is a static file under
  the public `docs/` publishing root. `index.html`'s `isAdmin` check only
  controls whether the page *renders* it — anyone who fetches
  `changelog.md`'s raw URL directly gets its contents with no auth check at
  all. It is deliberately kept to a short, high-level, non-sensitive summary
  (no solution content, no per-student data) for this reason — never put
  anything in it that would matter if read without logging in.
- Full setup/operational detail: `project_docs/integrations/firebase.md`.

## Publishing architecture

`docs/` is served by GitHub Pages. No `.github/workflows/`, `CNAME`, or
`.nojekyll` file exists, so this is almost certainly the classic "Deploy from
branch `main` / folder `/docs`" GitHub Pages mode (inference from absence of a
build workflow — not confirmed against the actual GitHub repo settings).

Jekyll (`jekyll-theme-cayman`, configured in `docs/_config.yml` /
`docs/Gemfile`) is present but **not actually applied to any page**: no page
under `docs/` has YAML front matter or Liquid tags (`{{ }}`/`{% %}`), and
`docs/_layouts/` does not exist. Every `.html` file (portfolio + 3 lab pages)
is a fully self-contained static HTML document with inline `<style>` and a
client-side `fetch('lab.md')` + `marked.js` render step. Jekyll here mainly
acts as a static-file build/serve tool, not a templating engine. Full detail:
[`publishing.md`](publishing.md).

## Source-vs-generated boundary

- **Hand-authored, edit freely:** `.swan`/`.swant` files, `.sproj` (plain JSON
  project manifests), `lab.md`, lab `index.html` shells, `setup_wrapper.py`,
  `test_counter.py`/`test_limiter.py`/`evaluate_cc_quick_tester.py`, `generate_python_wrapper.bat`,
  `readme.txt`, `requirements.txt`.
- **Tool-generated, do not hand-edit:** `*_wrapper.py` (`counter_wrapper.py`,
  `limiter_wrapper.py`, `cc_wrapper.py`), `cc_wrapper.c`, `cc_wrapper.def`,
  `*.dll`, `py_wrapper_files.txt`, `swan_cg_files.txt` — all identified by an
  explicit `generated by PyScadeOne Wrapper 1.0` banner as their first line (or,
  for the manifests, by content matching the generator's own output list).
  `swan_config.h` is Ansys-supplied vendor runtime code (copyright header, no
  student-facing edit activity). `resources/main_inputs.sd` is a binary
  Scade One "SimulationData" resource, not hand-editable text.
  Full detail: [`scade-models.md`](scade-models.md).

## Current vs. legacy boundary

- **Current/active:** `docs/lab2/`, `docs/lab3/`, `docs/lab4/` and their
  matching `src/lab2/`, `src/lab3/`, `src/lab4/`; also `docs/lab1/`,
  `docs/lab5/`, `docs/lab6/` (all reading/quiz/written-exercise-only, no
  matching `src/labN/`) — all linked from `docs/index.html`.
- **Module 2 (since 2026-10-29; split into two labs 2026-10-30):** `docs/m2/lab1/`
  + `src/m2/lab1/` (CM plan) and `docs/m2/lab2/` (GitHub + checker), its
  own portfolio section. Source PDFs in `project_docs/courses/m2/`
  (unpublished originals); the IEEE 828 copy is also published as
  `docs/courses/ieee-828-2012.pdf` at the maintainer's direction. See ADR 0003.
  Since 2026-12-15 also `docs/m2/lab3/` + `src/m2/lab3/` (V&V and
  structural coverage of the Lab 4 generated C code; ADR 0004).
- **Legacy/out of scope:** `old/lab2_old/` and `old/scade_demo/` (tracked,
  superseded), and root `scade_demo/` (untracked local SCADE codegen job
  output). None are referenced from any published page (verified: no
  `old/`/`scade_demo` hits anywhere under `docs/`).
- **Orphaned but still inside the published tree:** `docs/lab4/lab_old.md`
  is a stale earlier draft of `lab.md`, not fetched by any `index.html`
  (only `lab.md` is fetched) — a latent risk if a future editor edits the
  wrong file. Left in place (not explicitly asked to delete legacy content).

## Constraints agents must preserve

- Each lab's `lab.md` is the single source of truth for its content — its
  sibling `index.html` only provides the page shell, quiz/editor widget, and
  `fetch('lab.md')` call. Never edit rendered/cached HTML output as if it were
  source.
- Lab 2's browser-embedded `STARTER_CODE` (in `docs/lab2/index.html`) is
  currently a byte-for-byte duplicate (aside from CRLF/LF) of
  `src/lab2/starter/lab2_cruise_control_starter.py` — if you change one, change
  the other.
- Never place instructor solution content (`src/*/solution/`) under `docs/`.
- Licensed third-party documents go under `docs/` only with explicit
  maintainer approval (the IEEE 828 PDF has it, see ADR 0003).
- Never hand-edit generated Scade One wrapper/codegen output (see above).

## SCADE AI Lab 2 published source added on 2026-12-09

`docs/SCADE_AI_labs/lab2/index.html` fetches its sibling `lab.md`, a moved
snapshot of the current Word handout. Five images are stored beside it in
`Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/`.
This adds no build system or backend: it uses the existing static page
pattern and optional shared auth (`scade-ai-lab2`). The portfolio links to
it; account/admin recognize its ID. Word and Markdown are manually
synchronized. Internal review/answer-key files remain in `project_docs/`.
Since 2026-12-10 the web handout has an 11-question client-side practice
quiz, with public `data-correct` attributes as in AI Lab 1; the shell
handles grading/reset and optional `final-quiz` attempt recording.

## SCADE AI Lab 3 draft integration laboratory added 2026-12-12

`src/SCADE_AI_labs/lab3/` contains the editable English Word handout and an
independent Pi application. The new graphical supervisor is built by the
learner in Scade One (no prebuilt model/export supplied). Python cycles
its generated C around a single isolated worker executing both NN roots
sequentially. No website route or Markdown handout is published. The old
`src/SCADE_AI_labs/raspberry_pi/` runtime is not imported/executed/modified.
Original Lab 2 NN jobs and vendor headers remain read-only build inputs.
Details: `project_docs/labs/scade-ai-lab-3-integration.md`.

## SCADE AI Lab 3 publication update 2026-12-21

The draft handout now also has a published Markdown snapshot and static
shell at docs/SCADE_AI_labs/lab3/, linked from the SCADE AI portfolio.
Seven original images live in assets/media; the seven-question practice
quiz follows AI Lab 2. Auth/progress ID is scade-ai-lab3. No build system,
backend, native source or slides change. The Word source remains editable
and unchanged by conversion; lab.md is the site's rendered content source.
