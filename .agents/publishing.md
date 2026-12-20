# Publishing

## GitHub Pages / Jekyll

- `docs/` is the GitHub Pages publishing root. No `.github/workflows/*.yml`,
  `CNAME`, or `.nojekyll` exists anywhere in the repo — this is almost
  certainly classic GitHub Pages "Deploy from a branch: `main` / `/docs`"
  (**inference**, not confirmed against the actual GitHub repo Settings).
- `docs/_config.yml`: `theme: jekyll-theme-cayman`, `markdown: kramdown`,
  `highlighter: rouge`. `docs/Gemfile`/`Gemfile.lock` pin `jekyll (4.4.1)`,
  `jekyll-theme-cayman (0.2.0)`, `webrick (1.9.2)`, `rouge (4.7.0)`.
- **The theme is configured but not actually used by any page.** No file
  under `docs/` has Jekyll front matter (`---`) or Liquid tags (`{{ }}` /
  `{% %}`), and `docs/_layouts/` does not exist. Jekyll here just serves the
  static files as-is; `bundle exec jekyll build` succeeds but produces output
  functionally identical to the source `docs/` tree.

## Local preview (from `readme_local_setup.txt`)

```
cd docs
bundle install        # first time only
bundle exec jekyll serve
```
Open `http://localhost:4000/`.

## Root portfolio page (`docs/index.html`)

Plain static HTML (no front matter/Liquid). Four lab cards
(`.lab-num` 1/2/3/4), all active: Lab 1 links `./lab1/`, Lab 2 `./lab2/`,
Lab 3 `./lab3/`, Lab 4 `./lab4/` — all match real directories and
titles/H1s in each `lab.md`.

## Per-lab page mechanism

All four lab pages (`docs/lab1/index.html`, `docs/lab2/index.html`,
`docs/lab3/index.html`, `docs/lab4/index.html`) share one pattern: static
HTML shell → `fetch('lab.md')` → render with `marked.js` (loaded from
cdnjs) into `#lab-content`/`#lesson-content`, plus a client-side TOC
builder. **`lab.md` is therefore the actual published content** — editing
`index.html` changes only the page chrome/widget, not the lesson text.

Per-lab widget divergence (not a bug, just different content per lab):
- Lab 1 has only the reading + a single 10-question `#intro-quiz` — no
  other interactive widget, no starter code, no `src/lab1/`.
- Lab 2 additionally embeds a live CodeMirror + Skulpt Python editor.
- Lab 3 embeds **two independent** quiz widgets (`#ears-pattern-quiz` in
  Part 1, `#reflection-quiz` near the end) — `docs/lab3/index.html`'s
  `initQuiz(containerId)` is written to support more than one quiz on the
  same page (each container scopes its own `.quiz-submit`/`.quiz-reset`/
  `.quiz-score` and its questions' radio-button `name` prefixes) — plus a
  third, unrelated fixed widget: the **Requirement Traceability Checker**
  (`#trace-checker-section`), a Skulpt-powered in-browser Python tool that
  parses a pasted/uploaded `blocks.swan` for `#pragma requirement` links
  (mirrors `test_limiter_advanced.py`/`test_counter_advanced.py`'s
  `parse_operator`/`print_requirement_report`, ported to run without file
  I/O). It cannot run the actual generated model — that needs a compiled
  `.dll`, impossible in a browser sandbox — and says so on the page. See
  `docs/lab3/lab.md` Activity 7F and `.agents/integrations.md`.
- Lab 4 embeds a single reflection-quiz widget (same underlying pattern,
  single container).

## Course slides (PDF viewer)

Every lab page (`docs/lab1/index.html` … `docs/lab6/index.html`) now has a
"Course Slides" button in its header, wired via the shared
`docs/assets/js/course-slides.js` script — same slot pattern as
`auth-header.js`'s `#auth-slot`: each page's header has a
`<div id="course-slides-slot" data-base="../"></div>`, and
`window.CURRENT_LAB_ID` (already set for the progress-tracking feature)
doubles as the PDF filename lookup key. Clicking the button opens a modal
with an `<iframe>` PDF viewer plus a `download` link; no library dependency,
just the browser's native PDF rendering.

- **Published PDFs:** `docs/courses/lab1.pdf` … `docs/courses/lab6.pdf` —
  these are what the button actually links to and must exist for the widget
  to work.
- **Source/canonical copies:** `project_docs/courses/Slides 1.pdf` …
  `Slides 6.pdf` (original instructor filenames, spaces included). These are
  **not** served by GitHub Pages (`project_docs/` is outside the publishing
  root — see `.agents/decisions/0001-canonical-docs-location.md`), so the
  `docs/courses/labN.pdf` copies must be kept in sync by hand whenever a
  slide deck changes; there is no build step that generates one from the
  other.

## Duplicate/at-risk sources of truth

- `docs/lab4/lab_old.md` — an old draft of `lab.md`, **not fetched by any
  `index.html`** (only `lab.md` is). Orphaned; a future editor could
  mistakenly edit it expecting it to affect the site. Left in place (not
  explicitly asked to delete legacy content) but do not edit it expecting any
  effect.
- Lab 2's embedded `STARTER_CODE` in `docs/lab2/index.html` duplicates
  `src/lab2/starter/lab2_cruise_control_starter.py` byte-for-byte (aside from
  CRLF/LF). Keep both in sync if you change either.
- `readme.txt` and `readme_local_setup.txt` (repo root) both independently
  document the same local-run procedure — low risk, but if one changes,
  update the other.
- `docs/admin/index.html` and `docs/account/index.html` each carry their own
  `LAB_TITLES` map (`labId → display title`) — a third independent place lab
  names/IDs live, separate from `docs/index.html`'s cards and each lab's own
  `CURRENT_LAB_ID`. All three must agree on the `labId` strings (`lab2`,
  `lab3`, `lab4`).
- `docs/changelog/index.html` and `changelog.md` — an admin-only curated
  changelog, linked from `docs/admin/index.html`. Gated the same way as
  `/admin/` (redirect if logged out, `isAdmin` check against the caller's
  own `profiles` doc) but **not actually protected**, because
  `changelog.md` is a plain static file under the public `docs/` root —
  the gate only controls whether the page renders it, not who can fetch it
  directly. Keep its content to a short, high-level summary; never put
  solution content or per-student data in it. This is a deliberate,
  narrow exception to ADR 0001 (`.agents/decisions/0001-canonical-docs-location.md`)
  — it's a curated, purpose-written summary for in-site display, not a copy
  of `project_docs/changelog.md`, so it does not leak maintainer-only detail.
- `docs/courses/labN.pdf` vs `project_docs/courses/Slides N.pdf` — same
  slide deck, two copies (published vs. source-named). Update both when a
  deck changes; see "Course slides (PDF viewer)" above.

## Adding a new lab (inferred safe procedure, based on the existing labs' shared shape — not separately documented anywhere in the repo)

1. Create `docs/labN/` with `index.html` (copy an existing lab's shell) and
   `lab.md`; add `img/` only if you have screenshots.
2. Create `src/labN/` with `solution/` (and `starter/` only if the lab has a
   student code stub, as Lab 2 does — Lab 3 and Lab 4 instead ship a single
   populated `starter/` Scade One project that doubles as the reference;
   Lab 3's `starter/` additionally has a `TODO`-blanked requirements
   template, since part of that lab's deliverable is free text).
3. Add a card to `docs/index.html` (`.lab-num`, title, `href="./labN/"`).
4. If the new lab needs to slot in *before* an existing numbered lab,
   decide whether to renumber the labs after it or use a sub-number/decimal
   scheme — renumbering breaks any already-published external links
   (GitHub Pages has no redirect mechanism here), so this is a real
   trade-off, not just a mechanical choice. If renumbering, every place in
   "Duplicate/at-risk sources of truth" above must be updated together, plus
   every `.agents/`/`project_docs/` file that names the old path.
5. Update `.agents/lab-map.md` and the corresponding `project_docs/labs/`
   page.

## Known publishing debt (verified, not yet fixed unless noted)

- `docs/assets/css/syntax.css` exists but is referenced by no page (no
  `docs/_layouts/`, no page links it) — dead CSS, harmless.
- `docs/lab3/img/scade_generate_python_wrapper.png` — present, never
  referenced in `lab3/lab.md`.
- `docs/lab4/img/` — 4 images never referenced anywhere
  (`scade_create_operator.png`, `scade_create_test_harness.png`,
  `scade_test_harness.png`, `scade_testing.png`), plus 2 more
  (`scade_system_model.png`, `scade_create_operator_crop.png`) referenced only
  inside HTML comments (never actually rendered).
- **Restructured across two sessions (not bug fixes — deliberate, user-approved
  restructures):** the portfolio originally used "3.1"/"3.2" for the two
  Scade One labs (`docs/lab3_1/`, `docs/lab3_2/`). A first pass renumbered
  these to Lab 4.1/Lab 4.2 (`docs/lab4_1/`, `docs/lab4_2/`) to make room for
  a new plain "Lab 3" (requirements engineering) ahead of them. A second
  pass merged Lab 4.1's entire Scade One/Swan/Limiter/Counter content into
  Lab 3, retired Lab 4.1, and renumbered Lab 4.2 down to plain **Lab 4**
  (`docs/lab4/`) — since there is now only one Scade One lab left, it no
  longer needs a decimal. Both passes **break previously published external
  links**: `/lab3_1/`, `/lab3_2/`, `/lab4_1/`, `/lab4_2/` all now 404
  (GitHub Pages has no redirect mechanism configured in this repo). See
  `project_docs/changelog.md`'s newest entries for the full detail of each
  pass.

## Lab page shell: TOC scroll-spy

Every lab `index.html` has its own copy of `initScrollSpy()`. When it
highlights the active TOC entry it adjusts only the sidebar's `scrollTop`;
do not use `scrollIntoView()` there — it also scrolls the page and, with
`html { scroll-behavior: smooth }`, fights the reader's own scrolling
(fixed 2026-10-30). Keep the copies identical when editing one.

## Module sub-sections (`docs/m2/`, and the pre-existing `docs/SCADE_AI_labs/`)

- Module 2 labs live at `docs/m2/labN/` (ADR 0003). Pages are two levels
  deep: back button `../../`, `auth-slot`/`course-slides-slot`
  `data-base="../../"`, `../../assets/js/*`. `CURRENT_LAB_ID` is `m2-labN`,
  so `course-slides.js` serves `docs/courses/m2-labN.pdf` with no widget
  change. Cross-links to the original labs are `../../labN/`.
- `docs/courses/m2-lab1.pdf` is a hand-made copy of
  `project_docs/courses/m2/M2 Slides 1.pdf` (Lesson 1). `docs/courses/m2-lab2.pdf`
  was a second copy of it until 2026-12-15, when the maintainer replaced it
  with the **Lesson 2 deck** ("Change Management and Its Implications"),
  added directly to `docs/courses/` with no original under
  `project_docs/courses/m2/`. M2 Lab 2 covers Lessons 1–2, so its page
  links to Lab 1 for the Lesson 1 slides (`course-slides.js` only knows
  `<labId>.pdf`). Do not re-copy the Lesson 1 deck over `m2-lab2.pdf`.
- `LAB_TITLES` in `docs/admin/index.html` and `docs/account/index.html`
  include `"m2-lab1"`, `"m2-lab2"` and `"m2-lab3"`.
- `docs/courses/m2-lab3.pdf` is the Lesson 3 deck ("Verification of
  Critical Software with Scade One"), added directly to `docs/courses/` by
  the maintainer on 2026-12-15. There is no original under
  `project_docs/courses/m2/`. `docs/m2/lab3/index.html` has the same
  slot/script wiring as `docs/m2/lab2/index.html`.
- **Output samples convention (all lab pages):** a fenced block tagged
  ```` ```output ```` (what a program prints) renders in a dark terminal style
  (`#lab-content pre code.language-output`, defined in every lab
  `index.html`: `docs/lab1`–`lab6`, `docs/m2/lab1`–`lab3`,
  `docs/SCADE_AI_labs/lab1`–`lab2`) and is skipped by highlight.js (the
  highlight loop selects `pre code:not(.language-output)`). Use
  ```` ```text ```` for commands to type and folder trees. A new lab page
  must copy both the CSS rule and the selector. Current uses: Lab 2
  "Expected Output", M2 Lab 3 (3B gcov annotated source, 3C console output).
- M2 Lab 3 publishes no download: its kit is in its starter project
  (`src/m2/lab3/starter/CruiseControl/coverage/`, linked by the page's Starter
  Code button). Never put generated Scade code / `swan_config.h` in `docs/`.
- `docs/m2/lab1/CMP_template_CruiseControl.docx` is **generated** (by
  `src/m2/lab1/tools/build_cmp_docs.py`) — do not edit the `.docx` by hand.
- `docs/courses/ieee-828-2012.pdf` is a published copy of
  `project_docs/courses/m2/828-2012 1.pdf` (university-licensed; published
  at the maintainer's direction for course use, ADR 0003), linked from
  `docs/m2/lab1/lab.md` ("The IEEE 828 CMP outline").

## SCADE AI Lab 2 publication on 2026-12-09

- Route: `/SCADE_AI_labs/lab2/`; shell:
  `docs/SCADE_AI_labs/lab2/index.html`; fetched content: sibling `lab.md`.
  This is the moved Word-to-Markdown snapshot, not another Markdown copy.
- Five original images remain in the sibling
  `Lab2_Model_Optimization_and_Export_for_Embedded_Deployment_assets/media/`
  directory; references are relative and survive the project base path.
- Shell follows AI Lab 1: marked 9.1.6, highlight.js 11.9.0, TOC and
  sidebar-only scroll-spy, optional shared auth at `../../assets/js/`.
  Lab 2 has no MathJax dependency and no new CDN dependencies.
- Portfolio card and both account/admin title maps use `scade-ai-lab2`.
  Since 2026-12-10, the 11 current Final Questions use single-choice radio
  inputs and Check Answers/Try Again controls. `lab.md` holds question
  markup and `data-correct` values; the page shell holds scoped styling
  and `initQuiz()`. This is a client-side practice quiz like AI Lab 1;
  correctness values are inspectable in the public HTML. The separate
  instructor review/report stays private. The Markdown download requires
  no login.
- No slides file/widget or deployment workflow was added. Existing classic
  branch/`docs` publishing remains unchanged. Local browser checks do not
  establish that changes have reached GitHub Pages; commit/push and the
  configured GitHub Pages build are still needed.

## SCADE AI Lab 3 publication on 2026-12-21

Route: /SCADE_AI_labs/lab3/; published source:
`docs/SCADE_AI_labs/lab3/lab.md`, fetched by its sibling index.html.
Converted the current instructor-edited Word handout without modifying it.
Retained 12 tables, seven original embedded images and all current lesson
text; reconstructed twelve fenced code groups with their original spacing.
Normalized heading levels and split the two accidentally merged file headings
in chapter 13. Corrected the timing unit typo (0.424 s is approximately 1.7%
of 24.6 s, not 1.7 s). No removed chapter/question was restored.

The seven current final questions (1, 2, 3, 5, 6, 7, 8) and 21 options use
the established single-choice practice widget: one keyed answer per question,
feedback after submission, score, reset and optional progress tracking.
Their answer text is unchanged except removal of visible [Correct] markers;
correctness data is inspectable client-side, as in AI Lab 2. This does not
publish the separate instructor review reports or source solutions.

The shell reuses marked 9.1.6/highlight.js 11.9.0, TOC and sidebar scroll-spy,
with auth paths ../../assets/js/. No new CDN, slides or deployment workflow.
Added the third SCADE AI portfolio card and scade-ai-lab3 title mappings in
account/admin. Header links download the Markdown and open the lab source.
Word remains editable authoring material; the public lab.md is the file
actually rendered on the site. Reconvert and review after future Word edits;
the initial build_handout.py must not overwrite those edits.
