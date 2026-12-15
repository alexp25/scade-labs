# Portfolio Changelog

A high-level, admin-facing summary of what changed in this portfolio and
when. This is a curated view, not the full maintainer history — it skips
validation notes, file lists, and session narration. Newest first.

> This page is intentionally short per entry. It exists so an admin can see
> "what changed recently" without digging through commit history.

---

## 2026-12-15 — Your work goes in your own GitHub repository

Every lab now says clearly that the course's GitHub repository is
read-only: commits, pushes, branches and pull requests go to a repository
in the student's own GitHub account. SCADE AI Laboratory 2 now has
students fork the course repository and push to their fork, instead of
pushing branches to the course repository.

---

## 2026-12-15 — Program output shown in a dark "terminal" style

On every lab page, samples of what a program prints (for example Lab 2's
expected verification report and Module 2 Lab 3's gcov and coverage
output) now appear on a dark background, so they stand apart from the
commands you type and from code.

---

## 2026-12-15 — Module 2 · Lab 2: Change Management (Lesson 2)

Module 2 · Lab 2 is now "Configuration and Change Management of a Scade One
Project on GitHub" and covers Lessons 1 and 2. New second half: students
take one requirement change from a change request with impact analysis to
an audited release (change control, build management, release management,
functional and physical configuration audit) and write its traceability
chain. The Git section gets diagrams for the four places and for
branch/merge/tag, with an explanation of why Git has four places. The
requirements document (Word or Markdown) is now the first baseline. Lab 1
reminds students to download the plan template. Lab 2's slides button now
opens the Lesson 2 deck.

---

## 2026-12-15 — Module 2 · Lab 3: Verification, Validation and Coverage (new lab)

New lab for Lesson 3. Students measure how well their Lab 4 tests exercise
the C code Scade One generates for the Cruise Control (statement, branch
and MC/DC coverage), using the compiler that already ships with Scade One
Student and a downloadable Python kit. They explain every untested piece
of code, add requirement-based tests, see what coverage cannot catch, and
can run everything automatically on GitHub. The lab has its own starter project: the Lab 4 Cruise Control project with the coverage kit added. The step-by-step gcov run is
a small Python script, so it works the same on Windows, Linux and macOS.
Each run also writes an HTML coverage report to open in a browser, with
the annotated generated code and a view per test scenario.
10-question quiz. Registered on
the portfolio, the admin/account labels and the slides viewer (Lesson 3
deck).

## 2026-10-30 — Module 2: Configuration Management split into two labs

The Module 2 configuration management lab is now two labs. **Lab 1** is the
Configuration Management Plan (IEEE 828 template, upload to the mentor,
quiz); **Lab 2** puts the project on GitHub following that plan and checks
the student's public repository in the page. Lab 2 also teaches Git from
scratch: installing it, connecting it to GitHub, the everyday commands and
how to recover from common mistakes. Also fixed uneven page scrolling
(noticeable on touchpads) on every lab page.

## 2026-10-29 — Module 2 · Lab 1: Configuration Management (new module, new lab)

Started a Module 2 section on the portfolio with its first lab. Students
write a Configuration Management Plan for the Lab 4 Cruise Control project
(downloadable Word template structured on IEEE 828), take a 10-question
quiz on versioning, branching and baselining, then put the project under
configuration on GitHub and check their public repository with an in-page
checker. Registered on the portfolio, the admin/account labels and the
slides viewer. Students can upload their completed plan from the page;
it is emailed to the mentor.

## 2026-09-23 — Lab 6: Software Architecture (new lab)

Added a sixth lab on software architecture, built around the existing Lab 4
Cruise Control model. Students get a short recap of the lecture, then work
through three hands-on exercises using a new live, editable diagram tool
(finish the Cruise Control component diagram, sketch a whole-vehicle view,
and propose an emergency-braking extension). Fully registered across the
site (portfolio card, admin/account labels, quiz).

## 2026-09-23 — Lab 5: condensed to a recap

Reworked Lab 5 (Design Principles) so it no longer reproduces the lecture
slides in full — replaced with a short recap plus a link to the course
slides viewer. The reading, paper citation, and quiz are unchanged.

## 2026-09-23 — Lab 4: added a full-script reference

Students can now expand the two Cruise Control evaluation scripts in full
(collapsed by default) directly on the lab page, instead of only seeing
excerpts. Live in-browser execution isn't possible for these scripts since
they depend on a compiled model wrapper.

## 2026-09-23 — Lab 5: Design Principles (new lab)

Added a fifth lab on software design principles (top-down design,
modularity, strong typing, SOLID, DRY/KISS, model-based design), connecting
the lecture to a real automotive architecture research paper, with a quiz.

## 2026-08-18 — Lab 4: script renames for clarity

Renamed the two Cruise Control Python scripts to names that describe what
they do (`evaluate_cc_full_report.py`, `evaluate_cc_quick_tester.py`). No
behavior change.

## 2026-08-11 — Lab 1: Introduction to Software Engineering (new lab)

Added the first lab in the portfolio — a reading-plus-quiz introduction to
the software engineering lifecycle.

## 2026-08-10 — Lab 3 (Requirements Engineering) introduced; numbering reshuffled

Added a new Lab 3 on requirements engineering and traceability, including
an in-browser requirement-traceability checker and Scade One traceability
screenshots. The former Lab 3.1/3.2 became Lab 4.1, then Lab 4.1 was merged
into Lab 3 and Lab 4.2 became the current Lab 4.

## 2026-07-27 — Lab 4 (then Lab 3.2): evaluation moved to Python

Replaced the Scade One test-harness workflow for the Cruise Control lab
with a Python-driven evaluation script against the generated model wrapper,
fixed to match the real PyScadeOne API.

---

*Earlier platform features (login/registration, progress tracking, and this
admin panel) were added alongside the labs above; see the full maintainer
changelog for exact dates if needed.*
