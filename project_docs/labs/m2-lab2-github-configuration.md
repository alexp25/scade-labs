# Module 2 · Lab 2 — Configuration and Change Management of a Scade One Project on GitHub

Published at `/m2/lab2/` (`docs/m2/lab2/`). Lab ID `m2-lab2`. Created
2026-10-30 by splitting the original single M2 lab at the maintainer's
request: this is its former Part 2, the CM plan stayed in
[M2 Lab 1](m2-lab1-configuration-management.md). Decisions behind the layout
and the checker: `.agents/decisions/0003-module-2-labs-and-github-checker.md`.

## Sources

Lesson 1 slides (as M2 Lab 1) and the instructor brief's second half:
"project, requirements, included into GitHub — request status from GitHub;
parser, evaluate input; public GitHub repo ⇒ paste their link into the
checker". Since 2026-12-15 also the **Lesson 2 deck** ("Change Management
and Its Implications": change control, build management, release
management, auditing with FCA/PCA, change traceability), which is
`docs/courses/m2-lab2.pdf` (the maintainer replaced the former Lesson 1
copy with it), and the maintainer's review notes of the same day: diagram
for the four places plus a "why four places" introduction, a second diagram
with branch/merge/tag, the template reminder, the requirements document
(Word or Markdown) in the baseline with the Python deps file kept separate,
and the trace activity moved into a new change-management part.

## Files

| Path | Role | Published |
|---|---|---|
| `docs/m2/lab2/lab.md` | Lesson content (single source of truth) | yes |
| `docs/m2/lab2/index.html` | Shell copied from M2 Lab 1 (no quiz function, checker CSS) | yes |
| `docs/m2/lab2/repo-checker.js` | GitHub checker (`fetchSnapshot`, pure `evaluateRepo`, UI) | yes |

No `src/m2/lab2/` — there is no student code and no reference solution;
the checker rules are the reference.

## Structure

Renamed 2026-12-15 to **"Configuration and Change Management of a Scade
One Project on GitHub"** (H1, `<title>`, header, footer, portfolio card,
`LAB_TITLES` in `docs/account/`; the admin label stays "M2 Lab 2"). Header
meta: Lessons 1–2, 2 × 2 hours.

- Context (two halves), objectives, a recap table mapping each CMP decision
  (sections 2, 8.1–8.7, 8.9) to its GitHub mechanism and activity.
- **Getting Started with Git** (numbered Steps, not Activities): Step 1
  install (Git for Windows / `winget`, macOS developer tools / Homebrew,
  apt/dnf), Step 2 `git config` (incl. `init.defaultBranch main`, leaving
  Vim), Step 3 GitHub account + HTTPS sign-in, **Step 4 four places**: a
  "Why four places?" table (draft / proposed / recorded / shared, and why
  each must be separate) + inline SVG diagram (add/commit/push forward,
  switch/restore and fetch/pull/clone back) + the term list, **Step 5**
  command table + a commit-graph SVG (`main` / `develop` /
  `feature/REQ-07-…`, `baseline/req-v1.0` and `v1.0.0` tags, merges as pull
  requests, push/pull note), Step 6 scratch-repo practice, recovery table.
- **Put the Cruise Control Project Under Configuration** (Lesson 1): 2A
  repo layout + `.gitignore`; `requirements/` holds **the requirements
  document** (`CC_Requirements.docx` or `requirements.md`, with a revision
  history); callout that `CruiseControl/requirements.txt` is the pinned
  Python deps file (a `CC-TOOL` CI), not the requirements document;
  template re-link. 2B commit + `baseline/req-v1.0` on the requirements
  document, `develop`, branch protection.
- **Change Management: from Request to Controlled Release** (Lesson 2):
  recap (definition, CM vs change management, why it matters, the four
  activities table) + a flow SVG (10 steps coloured by activity, with a
  change-traceability band). Activities on one change, "make REQ-07
  measurable" (±X km/h within N cycles, values chosen from the student's
  tc02 plot):
  - 2C change control — issue body template with impact analysis and
    decision, feature branch, requirement rev 1.1 + `tc07` scenario,
    regression run, PR review checklist, `baseline/req-v1.1`;
  - 2D build management — `release/1.0` branch, rebuild from controlled
    inputs (wrapper regenerated only if the model changed, pinned deps),
    `verification/BUILD.md` build record; pointer to M2 Lab 3 Part 6 for
    GitHub Actions;
  - 2E release management — PR `release/1.0 → main` with `Closes #1` as the
    authorization, `v1.0.0`, GitHub Release with manifest and evidence
    assets, merge `main` back into `develop`; "a tag is not approval";
  - 2F change traceability (was 2D) — chain from REQ-07 rev 1.1 to
    `v1.0.0`, in the README;
  - 2G audit — FCA/PCA/process checklist table in the README, findings
    become issues;
  - 2H checker (was 2E), unchanged rules.
- Summary; hand-in = repository URL with the requirements document, the
  CMP, `verification/BUILD.md`, and the README's traceability chain and
  audit table.

Diagrams are inline `<svg>` inside `<figure class="diagram">` in `lab.md`
(no blank lines inside, so `marked` passes them through as one HTML
block; marker IDs prefixed `m2l2-` to stay unique in the page), styled by a
`.diagram` rule in `docs/m2/lab2/index.html`. No diagram library.

## Checker rules (`evaluateRepo`, 14 rules)

public · README.md + .gitignore at root · `requirements/` has a file ·
`*.sproj` + `*.swan` anywhere · file under a `scenarios/` or `tests/` folder ·
`docs|documentation/**/*{cmp,configuration}*.docx` · branches `main` +
`develop` (also accepts `dev`/`development`) · a `feature/*` branch or a merged
PR from one · a `baseline/*` tag · a `vX.Y.Z[-rcN]` tag · ≥1 GitHub Release ·
≥1 merged PR · an issue (not PR) mentioning `REQ-…` · ≥3 commits on the default
branch and ≥50 % mention `REQ-…` or `#n`.

REQ ID regex: `\bREQ-(?:[A-Z]+-)*\d+\b` (matches `REQ-07`, `REQ-LIM-01`,
`REQ-SAFE-021`). API calls per check: 8 (repo, recursive tree, branches,
tags, releases, commits, closed pulls, issues; `per_page=100`, no paging).
Limits: only the default branch's last 100 commits, first 100 of each list.
Recorded as `recordQuizAttempt('m2-lab2', 'repo-check', passed, 14)` (was
`m2-lab1` before the split; the lab was unpublished/uncommitted then, so no
stored progress is affected). Optional token kept in `sessionStorage` under
`m2-lab2-gh-token`.

## Grading model

Automated: the checker (evidence of the CM process exists). It cannot judge
the quality of the plan (graded on the Lab 1 `.docx`), nor the impact
analysis, build record, traceability chain or audit table (graded by the
mentor in the README). The `requirements` rule's hint now says "requirements
document (Word or Markdown)"; the rule itself is unchanged. No claim of
compliance with any safety standard is made or implied.

## Validation performed

See `.agents/testing.md` → "Module 2 · Lab 1" (checker logic and live API
run, 2026-10-29) and "Module 2 · Labs 1–2 — after the split" (2026-10-30,
including the Git section), and "Module 2 · Lab 2 — change management part"
(2026-12-15).
Not exercised in a real browser; not exercised against a real student
repository that follows the lab end-to-end.
