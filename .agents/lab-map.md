# Lab map

Published portfolio: https://alexp25.github.io/scade-labs/ (`docs/index.html`
has 6 cards: Lab 1, Lab 2, Lab 3, Lab 4, Lab 5, Lab 6 — all linked from
portfolio cards. Lab 5's `LAB_TITLES` registration in `docs/admin/` and
`docs/account/` remains incomplete, out of scope for this session's Lab 6
work — see the Lab 5 column below. Lab 6's registration was completed in
full in the same session it was created.). All 6 lab pages also have a
"Course Slides" header button (`docs/assets/js/course-slides.js`) opening
`docs/courses/labN.pdf` in an in-page viewer with a download link — see
"Course slides (PDF viewer)" in `.agents/publishing.md`.

## Active labs

| | Lab 1 | Lab 2 | Lab 3 | Lab 4 | Lab 5 | Lab 6 |
|---|---|---|---|---|---|---|
| Title | Introduction to Software Engineering | Applying the SDLC: Cruise Control Safety System | Software Requirements Engineering, Scade One & Traceability | Implementing a Cruise Control System with Scade One | Software Design Principles in Safety-Critical Software Engineering and Best Practices | Software Architecture |
| Directory | `docs/lab1/` (no `src/lab1/` — reading + quiz only) | `docs/lab2/` + `src/lab2/` | `docs/lab3/` + `src/lab3/` | `docs/lab4/` + `src/lab4/` | `docs/lab5/` (no `src/lab5/` — reading + quiz only) | `docs/lab6/` (no `src/lab6/` — reading + hands-on written exercise + quiz) |
| Objective | Introduce the IEEE definition of software engineering, the SDLC, safety-critical-system requirements (predictability, traceability), Model-Based Design, and Ansys Scade One, ahead of the hands-on labs | Apply full SDLC (requirements→design→impl→V&V) to a cruise-control state machine, in pure Python | Learn EARS requirement writing, Scade One/Swan basics, and requirement traceability, all on two small components (Limiter, Counter) built and traced within this lab; also write the Cruise Control requirement set (REQ-01/02/04/07/08) used in Lab 4 | Model the full cruise-control system (state machine + PI regulator + car plant) in Scade One, trace REQ-01–REQ-08 to it, and cross-check against Lab 2 | Teach Top-Down Design, Modularity/Information Hiding, Traceability by Design, Strong Typing/Determinism, SOLID, DRY, KISS, and Model-Based Design, then have students recognize these principles in a real automotive interface-modeling research paper | Teach what software architecture is, how it differs from design, and how it's driven by requirements, then have students place the Lab 4 Cruise Control system (as a single known component) into a whole-vehicle SysML-style system view and extend it with an Automatic Emergency Braking feature |
| Main tech | None — reading + client-side quiz | Python 3 (stdlib only), Skulpt (in-browser Python) | Scade One Student Edition, Swan, Python 3.12 + `ansys-scadeone-core==0.8.2` (Parts 2–7, 9); pen/paper or text editor for the pure-requirements parts (Parts 1, 8) | Same as Lab 3, `ansys-scadeone-core` (unpinned) | None — reading + client-side quiz | None — a condensed recap (no diagrams — points back at the lecture instead of reproducing it) + client-side quiz; Drawflow (jsdelivr, chosen over React Flow since that library has no CDN `<script>` build and this repo has no bundler), the first lab page in the repo to load it, powers a drag-and-connect, auto-graded canvas (`localStorage`-persisted per diagram) for Parts 1–2's two exercise diagrams (both system-level — an internal CC-component breakdown existed in an earlier revision, removed as "too confusing," see `project_docs/changelog.md`), which ship with boxes placed but zero connections — drawing and self-checking them is the actual hands-on deliverable |
| Student entry point | `docs/lab1/index.html` (instructions + 10-question quiz) | `docs/lab2/index.html` (live CodeMirror+Skulpt editor) | `docs/lab3/index.html` (instructions + two independent auto-graded quizzes) | `docs/lab4/index.html` (instructions + reflection quiz) | `docs/lab5/index.html` (instructions + 10-question quiz) | `docs/lab6/index.html` (instructions, two auto-graded Drawflow diagrams, written exercise, 10-question quiz) |
| Starter materials | none | `src/lab2/starter/lab2_cruise_control_starter.py` | `src/lab3/starter/` — `requirements_template.md` (REQ IDs with `TODO` blanks, incl. Activity 9A test-case sketch) **plus** a Scade One project (`demo.sproj`, `blocks.swan`, `test.swant`, `counter_wrapper/`, `limiter_wrapper/`, `test_counter.py`, `test_limiter.py`, `setup_wrapper.py`, `requirements.txt`) — **`blocks.swan`/`test.swant` sit flat here (not under `assets/`), so Scade One does not discover them and this project opens empty; left as-is per maintainer instruction, see `.agents/scade-models.md`** | `src/lab4/starter/CruiseControl/` (`assets/{CC_design,Car_design,Simulation}.swan`, `cc_wrapper/`, `evaluate_cc_full_report.py`, `scenarios/*.csv`, `evaluate_cc_quick_tester.py`, `generate_python_wrapper.bat`, `readme.txt`, `requirements.txt`) — populated, working, no separate `solution/` | none | none — Lab 6 references Lab 4's known interface but does not read or modify any file under `src/lab4/` |
| Solution/reference | none (no exercise, only a quiz with answers embedded in `data-correct` attributes) | `src/lab2/solution/lab2_cruise_control_solution.py` (instructor-only) | `src/lab3/solution/requirements.md` (EARS answer set, unrelated to the Scade project below) **plus** `src/lab3/solution/{demo.sproj, assets/blocks.swan, assets/test.swant, counter_wrapper/, limiter_wrapper/, test_counter.py, test_limiter.py, setup_wrapper.py, requirements.txt}` — the same Scade One project as `starter/`, but with the correct `assets/` layout, so it actually opens in Scade One. **Use this one, not `starter/`, when you need a working project.** | see Starter materials above — `src/lab4/starter/CruiseControl/` doubles as the reference | none (no exercise, only a quiz with answers embedded in `data-correct` attributes) | none — Part 2's written tables are free-form, instructor-graded, no fixed answer key beyond matching the real model's nodes/signatures; both diagrams (Parts 1 and 2) are self-graded client-side against each `flowgraph` fence's own `expected` edge list (see `project_docs/labs/lab-6-architecture.md` → "Auto-grading") |
| Model files | none | none (pure Python) | `blocks.swan`: `function limiter(...)`, `node counter(...)` + `const init` (no requirement pragmas shipped — Activities 2G/4F have students add their own via the Requirements panel, not committed to this repo) | `CC_design.swan`: `node cruise_control` (nested automaton, `#pragma requirement reQ2` on the top node) + `node regulator` + `node limiter`; `Car_design.swan`: vehicle plant; `Simulation.swan`: closed-loop + open-loop wiring | none | none (references Lab 4's model files, modifies none) |
| Test/validation mechanism | Single auto-graded quiz (`#intro-quiz`, 10 questions, based on the assigned reading), same `initQuiz()` scoring widget pattern as Lab 4 | Embedded `run_tests()`, 7 hardcoded cases (TC-01…TC-07), PASS/FAIL printed in-browser or via `python lab2_cruise_control_starter.py` | Two auto-graded quizzes (`#ears-pattern-quiz`, Part 1 Activity 1A, 4 questions; `#reflection-quiz`, 7 questions), both wired by a generalized `initQuiz(containerId)` in `docs/lab3/index.html`; plus Scade One test harnesses (`limiter_harness`, `counter_harness` in `test.swant`) and `test_limiter.py`/`test_counter.py` (manual PASS/FAIL, no CI). No automated check of the written REQ IDs or the Activity 9A test-case sketch — instructor review against `src/lab3/solution/requirements.md` | Manual simulation + `evaluate_cc_full_report.py`, driven by scenario CSV files under `scenarios/` (writes per-scenario trace CSVs, a `results/summary.csv` PASS/FAIL report, and `results/plots/*.png` charts). `evaluate_cc_quick_tester.py` (live console printout, no assertions) still exists alongside it. No `.swant` harness ships; `lab.md` Part 5 only briefly mentions Scade One test harnesses. Both scripts' full source is now shown in `lab.md` (end of Part 6, "Full script reference") inside collapsed `<details>` blocks — read-only reference text, not a live editor, since both import the compiled `cc_wrapper` DLL that a browser Python interpreter can't load | Single auto-graded quiz (`#design-quiz`, 10 questions, matching `Lab 5.pdf`'s exact question wording, option order, and answer key), same `initQuiz()` scoring widget pattern as Lab 1/4 | Single auto-graded quiz (`#architecture-quiz`, 10 questions, self-authored — no instructor quiz file was supplied for this lab, unlike Lab 5's `Lab 5.pdf`), same `initQuiz()` scoring widget pattern; **plus** two self-graded Drawflow diagrams (Activities 1A/2D) — a "✓ Check" button diffs the student's drawn connections against each `flowgraph` fence's `expected` list and reports found/missing/unexpected by node name, client-side only, not reported to `recordQuizAttempt`/Firestore. Part 2's written tables remain instructor-graded only |
| Published route | `/lab1/` | `/lab2/` | `/lab3/` | `/lab4/` | `/lab5/` | `/lab6/` |
| Status | Active, complete | Active, complete | Active — substantially restructured this session (absorbed the former Lab 4.1's Scade One/Swan/Limiter/Counter content, added a `#pragma requirement`/traceability deep-dive using real `CC_design.swan` excerpts); not yet exercised by a real student | Active, complete but: 4 orphaned images in `img/`, orphaned `lab_old.md`, unpinned dependency version, only 1 of 4 traceability links from Activity 7A actually present in the shipped `.swan` (`#pragma requirement reQ2` on the top node only, and that pragma's casing doesn't match Lab 3's `REQ-02` spelling — pre-existing gap, now explicitly taught as a lesson in both Lab 3 Part 9 and Lab 4 Activity 7A rather than silently left unmentioned) | Created earlier this session from `Slides 5 with notes.pdf`, `Article for lesson 5.pdf` (Hackenbeck et al. 2025, IFAC-PapersOnLine 59-25), and `Lab 5.pdf` (quiz + answer key); portfolio card exists but `lab6` was **not** added to `docs/admin/index.html`/`docs/account/index.html`'s `LAB_TITLES` maps, and `.agents/workflows.md` was not updated for it — left as-is this session, not in scope for the Lab 6 task | Active, complete — created this session from `Slides 6 with notes.pdf`; fully registered (portfolio card, both `LAB_TITLES` maps, this table, `.agents/workflows.md`); went through several same-session revisions per feedback (condensed the lecture recap from a 9-part slide reproduction to ~7 bullets; removed an internal CC-component-breakdown part entirely as "too confusing" and renumbered the remaining two system-level parts down to Part 1/2 — see `project_docs/changelog.md` for the full sequence); quiz is self-authored (no instructor quiz file supplied); not yet exercised by a real student |

Lab 1's source content is `Study_lab 1 2.pdf` (the 10-question quiz) and
`Slides 1 2.pdf` (the lecture slides on IEEE's software engineering
definition, the SDLC, safety-critical-system needs, Model-Based Design, and
Ansys Scade One) — both supplied by the instructor, not committed to the
repo. `docs/lab1/lab.md` synthesizes the slide content into prose sections
and reproduces the quiz verbatim with answers baked into `data-correct`.

## Numbering

This session made two numbering changes, in two passes:

1. **First pass:** the former Lab 3.1 (Scade One basics) and Lab 3.2 (cruise-control model) were renumbered to Lab 4.1/Lab 4.2, to make room for a new Lab 3 (pure requirements engineering) ahead of them.
2. **Second pass (this structure):** Lab 4.1's entire Scade One/Swan/Limiter/Counter content was merged into Lab 3 (per explicit user direction — "lab 3 should contain requirements + Scade One intro + the limiter/counter examples + traceability mechanics"), and Lab 4.1 was retired. Lab 4.2 was renumbered to plain **Lab 4** (no longer needs a decimal, since there is only one Scade One lab left). The portfolio is now **Lab 1 (disabled) / Lab 2 / Lab 3 / Lab 4** — four cards, no decimals.

Both passes **break previously published external links** — `/lab3_1/`, `/lab3_2/`, `/lab4_1/`, `/lab4_2/` all now 404 (GitHub Pages has no redirect mechanism configured in this repo). See `project_docs/changelog.md`'s two newest entries for the full detail of each pass.

## Legacy / superseded (not linked from any published page)

| Path | Tracked? | What it is |
|---|---|---|
| `old/lab2_old/` | Yes | Earlier version of the Lab 2 Python exercise (superseded by `src/lab2/`) |
| `old/scade_demo/` | Yes | Earlier Scade demo/project2 models, predates `src/lab3`/`src/lab4` |
| `scade_demo/` (repo root) | **No** — untracked | Local Scade One codegen job output (`CruiseControl/jobs/codegen_*/...`, a `.zip`) — WIP/scratch, not curriculum content |

## Module 2 — Advanced Critical Software Engineering

Own portfolio section in `docs/index.html` (below "SCADE AI Labs"); layout
decided in `.agents/decisions/0003-module-2-labs-and-github-checker.md`.

| | M2 · Lab 1 | M2 · Lab 2 |
|---|---|---|
| Title | A Configuration Management Plan for a Scade One Project | Putting a Scade One Project Under Configuration on GitHub |
| Directory | `docs/m2/lab1/` (+ `cmp-submit.js`) + `src/m2/lab1/` | `docs/m2/lab2/` (+ `repo-checker.js`); no `src/m2/lab2/` |
| Objective | Draft a Configuration Management Plan along IEEE 828 Annex D (identification, branching, versioning, baselining) for the **Lab 4 Cruise Control** project | Install and learn Git ("Getting Started with Git", Steps 1–6: install per OS, `git config`, GitHub sign-in via Git Credential Manager / `gh auth login`, the four places, command table, scratch-repo practice, recovery table), then carry out the Lab 1 plan: put the Cruise Control project under CM on a public GitHub repo (baseline tag, branches, issue → PR → release, traceability chain) |
| Main tech | Word `.docx` template generated by `python-docx`; FormSubmit / `mailto:` upload to the mentor | Git + GitHub (student side); client-side GitHub REST API checker |
| Student entry point | `docs/m2/lab1/index.html` | `docs/m2/lab2/index.html` |
| Starter materials | `docs/m2/lab1/CMP_template_CruiseControl.docx` (partially filled, red TODOs) | the student's own Lab 1 CMP and Lab 4 `CruiseControl/` folder |
| Solution/reference | `src/m2/lab1/solution/CMP_CruiseControl_reference.docx` (instructor-only); both generated by `src/m2/lab1/tools/build_cmp_docs.py` | none — the checker rules are the reference |
| Model files | none of its own | none of its own — students commit their Lab 4 `CruiseControl/` folder into their own repo |
| Test/validation mechanism | `#cm-quiz` (10 questions, self-authored, `initQuiz()` pattern), recorded via `recordQuizAttempt('m2-lab1', 'cm-quiz', …)`. CMP content is instructor-graded; students email the `.docx` to the mentor from the page (Activity 1E upload form → FormSubmit → `MENTOR_EMAIL`, placeholder `xxxx@upb.ro`; `mailto:` fallback) | `repo-checker.js` (14 rules against the student's public repo via the GitHub API), recorded via `recordQuizAttempt('m2-lab2', 'repo-check', …)`. No quiz |
| Published route | `/m2/lab1/` (slides: `docs/courses/m2-lab1.pdf`) | `/m2/lab2/` (slides: `docs/courses/m2-lab2.pdf`, a copy of the same Lesson 1 deck) |
| Status | Active — created 2026-10-29, split from the original single lab 2026-10-30; registered on portfolio, both `LAB_TITLES` maps, slides viewer; not yet exercised by a real student or in a real browser | Active — created 2026-10-30 from the original lab's Part 2; same registration and same caveats |

Activity numbering was kept across the split: Lab 1 has Activities 1A–1F,
Lab 2 has Activities 2A–2E.

Full overviews: `project_docs/labs/m2-lab1-configuration-management.md`,
`project_docs/labs/m2-lab2-github-configuration.md`.

## SCADE AI Lab 2

Published source added on 2026-12-09 at `docs/SCADE_AI_labs/lab2/`
(`index.html` + `lab.md` + five images), linked from the SCADE AI portfolio
section. ID: `scade-ai-lab2`, registered in account/admin title maps.
Subject: CNN optimization, model export through Scade One, and Raspberry Pi
inference measurements. Word source remains under `src/SCADE_AI_labs/lab2/`;
the protected `_copy.docx` stays untouched. This is separate from the
cruise-control Lab 2. Its 11 current Final Questions are a single-choice
practice quiz (33 radio inputs), with feedback, scoring and reset; optional
tracking uses `scade-ai-lab2` / `final-quiz`. See `project_docs/labs/scade-ai-lab-2-review-notes.md` for source and
validation boundaries.

## SCADE AI Lab 3 draft handout and independent application

Title: Integrating AI Models into SCADE-Based Systems. Entry point is the
Word handout under `src/SCADE_AI_labs/lab3/`, not `docs/lab3/` (which remains
the separate requirements course). `scade/` specifies the graphical
comparator/automaton and export workflow; `raspberry_pi/` supplies the
independent host, NN C adapter, native builder and checks. No GUI project or
generated supervisor is supplied; the instructor/student builds it from
the detailed Word guide. No Lab 3 website or PowerPoint added. See
`project_docs/labs/scade-ai-lab-3-integration.md` for validation boundaries.
