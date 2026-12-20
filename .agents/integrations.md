# External integrations / dependencies

As of ADR 0002
(`.agents/decisions/0002-firebase-backend-for-auth-and-progress.md`), this
repo has one hosted backend service — Firebase — used client-side only for
optional login, progress tracking, and the admin panel; lab content itself
requires no account and no secrets to view. All other dependencies below are
unchanged.

| Dependency | Purpose | Referenced in | Local or remote | When needed | Version | Notes |
|---|---|---|---|---|---|---|
| GitHub Pages | Hosts the published site | (no repo-visible config — `docs/` folder convention only) | remote | publish-time | — | Classic branch/`docs`-folder deploy inferred from absence of `.github/workflows/`; not confirmed against actual repo Settings |
| Firebase Web SDK | Client-side auth (email/password) + Firestore access | `docs/assets/js/firebase-client.js`, `auth-header.js`, `docs/account/index.html`, `docs/admin/index.html` (gstatic.com CDN, ES modules) | remote (CDN) | runtime, whenever a visitor logs in / views progress / views `/admin/` | `10.14.1` pinned in each `import` URL | Lab content itself does not depend on this — only the login widget, `/account/`, and `/admin/` do |
| Firebase project (Authentication + Firestore) | Stores user accounts and progress data (`profiles`, `labOpens`, `quizAttempts`) | `docs/assets/js/firebase-config.js` (project identifiers, not secret) | remote, proprietary Google-managed service | runtime + auth-time | — | Access is controlled by `firestore.rules` (repo root), not by the config values, which are intentionally public; only a maintainer with Firebase console access can promote an account to `isAdmin: true`. See `project_docs/integrations/firebase.md` for setup |
| Jekyll 4.4.1 + `jekyll-theme-cayman` 0.2.0 + `webrick` 1.9.2 + `rouge` 4.7.0 | Static site build/serve | `docs/Gemfile`, `docs/Gemfile.lock`, `docs/_config.yml` | local (via Bundler) | build/preview-time | pinned in `Gemfile.lock` | Theme is configured but not applied to any page — see `.agents/publishing.md` |
| `marked.js` 9.1.6 | Renders `lab.md` to HTML in-browser | `docs/lab2/index.html`, `docs/lab3/index.html`, `docs/lab4/index.html` (cdnjs) | remote (CDN) | runtime, in every visitor's browser | pinned in the `<script src>` URL | If cdnjs is unreachable, lab pages fail to render their content (visible fallback error message in `docs/lab2/index.html`) |
| `highlight.js` 11.9.0 | Syntax highlighting of code blocks | same 3 lab pages (cdnjs) | remote (CDN) | runtime | pinned in URL | Same offline-availability caveat |
| Skulpt (`skulpt.min.js` + `skulpt-stdlib.js`) | In-browser Python execution — Lab 2's live editor and Lab 3's Requirement Traceability Checker | `docs/lab2/index.html`, `docs/lab3/index.html` (skulpt.org) | remote (CDN, not vendored) | runtime, Lab 2 + Lab 3 only | unpinned (whatever `skulpt.org` currently serves) | Both pages' Run/Check buttons are non-functional offline or if skulpt.org is unreachable; each page disables the button and shows an error on load failure. Lab 3's checker is text-parsing only (`blocks.swan` → `#pragma requirement` report) — it does not and cannot run the actual generated model, since that requires a compiled native `.dll` via `ctypes`, which no browser-based Python (Skulpt or otherwise) can execute in a browser sandbox; see `docs/lab3/lab.md` Activity 7F |
| CodeMirror 5.65.16 (+ `python.min.js` mode, `dracula` theme) | Code editor widget for Lab 2 | `docs/lab2/index.html` (cdnjs) | remote (CDN) | runtime, Lab 2 only | pinned in URL | |
| `ansys-scadeone-core` | Scade One Python API (`ScadeOne`, `PythonWrapper`) used to generate Python wrappers from Scade One models | `src/lab3/starter/requirements.txt` (`==0.8.2`), `src/lab4/starter/CruiseControl/requirements.txt` (unpinned) | local (pip install) | authoring/regeneration-time, instructor/maintainer only | pinned in Lab 3, **unpinned in Lab 4** (inconsistency, not corrected — would require a maintainer decision on which version to pin) | Also requires a local Scade One Student Edition install (`v261`, per hardcoded install paths) — not just the pip package |
| Ansys Scade One Student Edition (desktop app) | Model editor, simulator, code generator | `docs/lab3/lab.md`, `docs/lab4/lab.md` (install links to ansys.com), `setup_wrapper.py`/`generate_python_wrapper.bat` (hardcoded install path) | local, proprietary desktop install | model-editing, simulation, and code-generation time | no version number stated beyond the `v261` install-path segment | Confirmed this session: does not require registration/license activation for the student edition (corrected from a prior inaccurate lab.md claim) |
| Ruby + Bundler | Runs Jekyll | `readme_local_setup.txt` | local | build/preview-time | not pinned beyond `Gemfile.lock`'s bundler version `4.0.10` | |
| Python 3.12 | Runs the Scade One wrapper-generation/test scripts | `setup_wrapper.py`, `generate_python_wrapper.bat`, both labs' `lab.md` (`py -3 ...`) | local | instructor/maintainer, Lab 3/4 only | explicitly `3.12` | Lab 2 has no stated Python version requirement (stdlib-only, ran successfully under 3.11.3 in this environment) |
| GitHub REST API (`api.github.com`) | Module 2 · Lab 2 repository checker: reads a student's public repo (repo, recursive tree, branches, tags, releases, commits, closed PRs, issues — 8 calls per check) | `docs/m2/lab2/repo-checker.js` | remote | runtime, only when a student clicks **Check repository** | REST v3, `Accept: application/vnd.github+json` | Unauthenticated limit 60 requests/hour **per IP** (a classroom NAT shares it, ≈ 7 checks/hour); optional user-supplied token kept in `sessionStorage`, sent only to `api.github.com`. Read-only. See ADR 0003 |
| FormSubmit (`formsubmit.co`) | Module 2 · Lab 1 CMP upload: emails the student's `.docx` (+ name, email, group, repo URL, message) to the mentor | `docs/m2/lab1/cmp-submit.js` (`MENTOR_EMAIL` constant, currently the placeholder `xxxx@upb.ro`) | remote, third-party free service | runtime, when a student clicks **Send to mentor** | — | Regular multipart POST (attachments are not forwarded via AJAX); redirects back via `_next` to `#cmp-submitted`. **First submission triggers an activation email to `MENTOR_EMAIL`; nothing is forwarded until it is confirmed once.** Student files and personal data pass through this third party. The page enforces `.docx` and ≤ 5 MB client-side only. **Observed down (HTTP 521 from Cloudflare on every URL) on 2026-10-29**, so the form also has an **Email it instead** `mailto:` fallback (no third party; the student attaches the file manually) |
| GCC + gcov 14.1.0 (MinGW-w64, bundled with Scade One Student v261) | M2 Lab 3: compile generated C with `--coverage -fcondition-coverage`, measure statement/branch/MC/DC | `src/m2/lab3/starter/CruiseControl/coverage/run_coverage.py` (auto-located at `<install>/contrib/mingw64/bin/`), `docs/m2/lab3/lab.md` | local, part of the proprietary Scade One install | student run-time | whatever the Scade One install ships | gcov must match the compiler's version. Any GCC 14+ works (validated also with GCC 14.4 in the `gcc:14` Docker image); older GCC → MC/DC skipped |
| gcovr (8.9 verified, Linux) | Optional second HTML report for comparison (`run_coverage.py --gcovr` → `results/coverage/gcovr/`); no longer used by the CI workflow (the built-in `report_html.py` report is always written) | `run_coverage.py` | local pip / CI runner | optional | unpinned | Not needed for the lab; skipped with a message when absent |
| GitHub Actions (`ubuntu-24.04`, `actions/checkout@v4`, `setup-python@v5`, `upload-artifact@v4`) | M2 Lab 3 Activity 3G: coverage gate in the **student's own** repository | `src/m2/lab3/starter/CruiseControl/coverage/ci/coverage.yml` | remote, GitHub-hosted | student CI, optional | action major versions pinned | Not used by this repository (still no `.github/workflows/`). Relies on `gcc-14`/`gcov-14` being on the runner image. **Not executed** in this repo's validation |
| `python-docx` (1.1.0 verified) | Generates the Module 2 · Lab 1 CMP template + reference `.docx` | `src/m2/lab1/tools/build_cmp_docs.py` | local (pip) | maintainer, regeneration-time only | not pinned (no requirements file for this tool) | Students never run it |

## SCADE AI Raspberry Pi runtime

`src/SCADE_AI_labs/raspberry_pi/requirements.txt` lists NumPy >=1.20,
SciPy >=1.7, Matplotlib >=3.5 and librosa >=0.10 (not exact pins).
The README installs NumPy/SciPy/Matplotlib with apt, then installs librosa
with the explicit `.venv/bin/python -m pip` in a system-site-packages venv.
The earlier apt `python3-librosa` instruction failed on the user's Pi and
was removed: Debian's package search, checked 2026-11-30, lists it only in testing/
unstable, not Bookworm/Trixie. `--only-binary=:all:` avoids silently building
heavy dependencies; lack of a matching wheel requires Python/OS diagnostics.
The OS Python's externally-managed protection is preserved (no sudo pip or
--break-system-packages). See the README for primary documentation links.
Package installation on ARM64 has not been exercised. The runtime is
offline after installation and artifact provisioning. It imports neither
TensorFlow/Keras nor the Ansys generator API. Librosa is now used for
loading/STFT/dB/plotting, bringing soundfile and Numba transitively. The
two supplied proxies use only pathlib/ctypes at runtime. Native compilation
requires gcc/libc/libm (build-essential on Raspberry Pi OS), not the Ansys
generator package. `build_models.py` creates target-local native libraries
and adapted proxy copies. The jobs/ global ignore was removed by the
maintainer; local `raspberry_pi/generated/` remains ignored intentionally.
Development-only tensor-parity checks use desktop TensorFlow; TensorFlow
is not a Pi runtime dependency. Soundfile is imported directly only in
smoke checks to write synthetic WAV fixtures.

## Offline / reproducibility concerns worth flagging to a maintainer

- Lab 2's live-editor path (Skulpt + CodeMirror + marked.js + highlight.js)
  depends on 3 different CDNs (skulpt.org, cdnjs.cloudflare.com ×3) with no
  local fallback/vendoring — a maintainer wanting a fully offline-capable
  lab would need to vendor these. Lab 3's Requirement Traceability Checker
  adds the same skulpt.org dependency (no CodeMirror — plain `<textarea>`),
  same caveat.
- `ansys-scadeone-core` version drift between Lab 3 (pinned) and Lab 4
  (unpinned) means a fresh install of Lab 4's wrapper generator could pick
  up a newer/incompatible API version than what `cc_wrapper.py` was
  generated against — the repo's own `lab.md` already warns "the exact class
  name and instantiation method depend on your Scade One version."

## SCADE AI Lab 3 runtime and authoring dependencies

The separate Lab 3 Pi runtime uses the same scientific dependency families
(NumPy, SciPy, Matplotlib, librosa), ctypes and Python multiprocessing. No
TensorFlow/Keras/PyScadeOne is imported by its deployed host/worker. Original
NN jobs/resources and vendor headers are read-only local build inputs.
Windows Scade One plus a compatible PyScadeOne install is needed to author
and export the new supervisor; target runtime uses only compiled libraries
and a copied proxy. Its allocation helper is required and compiled with a
Windows-annotation macro, without changing original generated files.

The initial document builder additionally needs python-docx and Pillow;
these are authoring-only, not Pi dependencies. No remote runtime service or
new website/CDN integration is added. Pi package installation remains
unverified. See `project_docs/labs/scade-ai-lab-3-integration.md`.

## SCADE AI Lab 3 published shell

Since 2026-12-21, docs/SCADE_AI_labs/lab3/ reuses the AI Lab 2 pinned
marked/highlight.js CDNs and optional shared auth/progress integration.
CURRENT_LAB_ID and quiz tracking use scade-ai-lab3 / final-quiz. No new
external dependency or slides widget was added.
