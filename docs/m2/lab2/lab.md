# Module 2 · Lab 2 — Configuration and Change Management of a Scade One Project on GitHub

- **Course:** Advanced Critical Software Engineering (Module 2)
- **Lessons:** 1 — Configuration Management Tools; 2 — Change Management and Its Implications
- **Duration:** 2 × 2 hours (session 1: Git and putting the project under configuration; session 2: change management)
- **Tools:** Git and a GitHub account (installation and setup are explained in this lab); Python and the Lab 4 environment to re-run `evaluate_cc_full_report.py`; Scade One to regenerate the wrapper in the build activity
- **Work mode:** Individual
- **Prerequisites:** [Module 2 · Lab 1](../lab1/) (your completed CM plan — if you have not finished it, the template is still available: **[⬇ CMP_template_CruiseControl.docx](../lab1/CMP_template_CruiseControl.docx)**), [Lab 3](../../lab3/) (the Cruise Control requirements) and [Lab 4](../../lab4/) (the Cruise Control Scade One project folder). The **Course Slides** button above opens the Lesson 2 slides (change management); the Lesson 1 slides are on [Lab 1's page](../lab1/).

> **⚠️ Your own repository only.** Every Git and GitHub write in this lab (commit, push, branch, merge, tag, issue, pull request, release) happens in the repository **you** create in your own GitHub account in Activity 2A (for example `<your-username>/cruise-control-cm`). Never in this course's repository (`alexp25/scade-labs`): it is read-only course material. If you take files from it, such as the Lab 4 project, copy them into your own repository.

---

# Context

In [Lab 1](../lab1/) you *decided* how the Cruise Control project is to be configured: which artifacts are configuration items and how they are named, which branches exist, how versions are numbered, and which baselines are created when. A plan on paper does not control anything by itself, though.

This lab has two halves:

1. **Configuration (Lesson 1).** You install and learn **Git** (skip that part if you already use it), then carry the plan out with Git and **GitHub**: you create the repository, put the requirements document, the model and the tests in it, and record the first baseline.
2. **Change management (Lesson 2).** Configuration management tells you *what* the system contains; change management controls *how it evolves*. You take one change to a requirement from a change request all the way to a controlled, audited release — change control, build management, release management and auditing — and record the traceability chain of that change.

At the end, the page **checks your public repository** against the plan.

---

# Learning Objectives

By the end of this lab you will be able to:

- Install and configure Git, connect it to GitHub, and use its everyday commands (status, add, commit, branch, merge, push, pull, tag), and explain why Git keeps changes in four places.
- Lay out a repository so that every configuration item from your plan — starting with the requirements document — has a controlled place, and keep everything else out with `.gitignore`.
- Record a baseline as an annotated tag, and protect the branch that holds the approved configuration.
- Take a change to a requirement through **change control**: change request with impact analysis → authorization → feature branch → traced commits → verification → reviewed pull request → merge.
- Reproduce a **build** from controlled inputs, prepare a **release** from an approved baseline, and **audit** it (functional and physical configuration audit).
- Trace a requirement change through issue, commit, test case, verification evidence and release, using identifiers from your own repository.

---

# Recap — From the Plan to the Repository

**Git** gives versioning and history (repository → commit → branch → merge → tag); **GitHub** adds the control workflow around it (issues, pull requests, reviews, releases). Scade One stays the engineering environment. Each decision in your CMP becomes something concrete in the repository:

| CMP decision (Lab 1) | Implemented on GitHub as | Activity |
|---|---|---|
| Configuration identification (section 2, 8.1) | Repository layout, one place per CI category; `.gitignore` for everything that is *not* a CI | 2A |
| Branching strategy (section 8.2) | `main`, `develop`, `feature/REQ-…` branches; branch protection on `main` | 2B, 2C |
| Versioning (section 8.3) | `vMAJOR.MINOR.PATCH[-rcN]` tags | 2E |
| Baselining (section 8.4) | Annotated `baseline/…` tags (the first one: the requirements document); a GitHub Release with the release manifest | 2B, 2C, 2E |
| Change control and status accounting (section 8.5–8.6) | Issues as change requests with impact analysis, pull requests as reviews, traced commit messages | 2C, 2F |
| Build and release (release manifest in section 8.4, tools in 8.9) | Wrapper regenerated from the tagged model with the recorded tool versions; reviewed `develop → main` pull request, version tag, GitHub Release | 2D, 2E |
| Configuration audits (section 8.7) | Functional and physical configuration audit of the release, recorded in the repository | 2G |

---

# Getting Started with Git

If Git is already installed and configured on your computer and you have used it before, check Step 2 (especially `init.defaultBranch`) and Step 3, then skip ahead to [the activities](#put-the-cruise-control-project-under-configuration). Otherwise, work through all the steps — they take about 20 minutes.

> **Git or GitHub?** **Git** is a program on your computer that records versions of a folder. **GitHub** is a website that hosts Git repositories and adds the collaboration and control features (issues, pull requests, releases). You need both: Git does the versioning locally, and you *push* to GitHub to share it.

## Step 1 — Install Git

**Windows.** Download **Git for Windows** from [git-scm.com/download/win](https://git-scm.com/download/win) and run the installer. The default options are fine; it also installs **Git Bash** (a terminal where every command in this lab works as written) and **Git Credential Manager** (which handles signing in to GitHub, see Step 3). If you prefer the command line:

```powershell
winget install --id Git.Git -e --source winget
```

**macOS.** Open Terminal and run `git --version`. If Git is missing, macOS offers to install the *Command Line Developer Tools* — accept. (With [Homebrew](https://brew.sh): `brew install git`.)

**Linux.** Use your package manager, e.g. `sudo apt install git` (Debian/Ubuntu) or `sudo dnf install git` (Fedora).

Then open a **new** terminal (Git Bash, PowerShell or Terminal) and check:

```bash
git --version
# git version 2.4x.x  — any recent version is fine
```

## Step 2 — Tell Git who you are

Every commit records an author name and email — this is part of the CM record (*who* changed it). Set them once per computer:

```bash
git config --global user.name  "Ana Popescu"
git config --global user.email "ana.popescu@stud.upb.ro"   # use the email of your GitHub account
git config --global init.defaultBranch main                # new repositories start on "main", as in your CMP
git config --global core.editor "code --wait"              # optional: write commit messages in VS Code instead of Vim
git config --global --list                                 # check what you set
```

> If a command ever drops you into a screen full of `~` lines, that is the **Vim** editor. Type `:q!` and press Enter to leave it, then use `git commit -m "message"` to give the message directly.

## Step 3 — GitHub account and signing in from Git

1. Create a free account at [github.com](https://github.com) (or sign in). Pick a professional username — it appears in the URL of the repository you hand in.
2. GitHub **does not accept your account password** for `git push`. The simplest way to authenticate:
   - **Windows:** nothing to do now. The first time you push, Git Credential Manager opens a browser window; sign in to GitHub and authorise it. The login is remembered.
   - **macOS / Linux:** install the [GitHub CLI](https://cli.github.com) and run `gh auth login` once (choose *GitHub.com → HTTPS → Login with a web browser*). It configures Git to use your GitHub login.
3. Alternatives you may meet later: a **personal access token** typed in place of the password, or **SSH keys** (`git@github.com:…` URLs). Either works; this lab uses HTTPS URLs.

## Step 4 — How Git works: four places

**Why four places?** A simpler tool could just save a copy of the folder every time you press a button. Git doesn't, because in a controlled project not every edit has the same status. An idea you are trying out, a change you have decided to submit, a change that is recorded for good, and a change that the team has accepted are different things, and each of them gets its own place:

| Place | Status of a change there | Why it must be separate |
|---|---|---|
| **Working tree** | *draft*: you are still editing | You need freedom to experiment and to break things without affecting anything recorded. |
| **Staging area** | *proposed*: selected for the next commit | One commit should be **one coherent change**. Staging lets you put the model change, its test and the requirement update in the same commit, and leave an unrelated edit for later. |
| **Local repository** | *recorded*: a permanent commit in your history | Recording happens on your computer, offline and quickly. You can commit often and review your own history before anyone else sees it. |
| **Remote (GitHub)** | *shared*: visible to the team, open to review | The shared copy is the **single reference** everyone builds from. It is also where reviews, protected branches and releases control what is accepted. |

This is configuration management on a small scale: a change only moves to a more controlled place through an explicit command, and you can always see where it currently is (`git status`).

<figure class="diagram">
<svg viewBox="0 0 870 270" role="img" aria-labelledby="m2l2-fp-title" xmlns="http://www.w3.org/2000/svg">
<title id="m2l2-fp-title">The four places of Git and the commands that move changes between them</title>
<defs>
<marker id="m2l2-fp-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#0D1B3E"/></marker>
<marker id="m2l2-fp-arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#F57C00"/></marker>
</defs>
<g font-family="Segoe UI, system-ui, sans-serif" text-anchor="middle">
<rect x="20" y="85" width="170" height="90" rx="10" fill="#FFF3E0" stroke="#F57C00" stroke-width="2"/>
<text x="105" y="120" font-size="16" font-weight="700" fill="#0D1B3E">Working tree</text>
<text x="105" y="142" font-size="12" fill="#455A64">your files: draft</text>
<rect x="240" y="85" width="170" height="90" rx="10" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="325" y="120" font-size="16" font-weight="700" fill="#0D1B3E">Staging area</text>
<text x="325" y="142" font-size="12" fill="#455A64">the next commit: proposed</text>
<rect x="460" y="85" width="170" height="90" rx="10" fill="#E8F5E9" stroke="#2E7D32" stroke-width="2"/>
<text x="545" y="120" font-size="16" font-weight="700" fill="#0D1B3E">Local repository</text>
<text x="545" y="142" font-size="12" fill="#455A64">.git folder: recorded</text>
<rect x="680" y="85" width="170" height="90" rx="10" fill="#EDE7F6" stroke="#5E35B1" stroke-width="2"/>
<text x="765" y="120" font-size="16" font-weight="700" fill="#0D1B3E">Remote (GitHub)</text>
<text x="765" y="142" font-size="12" fill="#455A64">"origin": shared</text>
<path d="M105,85 C105,35 325,35 325,82" fill="none" stroke="#0D1B3E" stroke-width="2" marker-end="url(#m2l2-fp-arr)"/>
<text x="215" y="36" font-size="13" font-family="Consolas, monospace" fill="#0D1B3E">git add</text>
<path d="M325,85 C325,35 545,35 545,82" fill="none" stroke="#0D1B3E" stroke-width="2" marker-end="url(#m2l2-fp-arr)"/>
<text x="435" y="36" font-size="13" font-family="Consolas, monospace" fill="#0D1B3E">git commit</text>
<path d="M545,85 C545,35 765,35 765,82" fill="none" stroke="#0D1B3E" stroke-width="2" marker-end="url(#m2l2-fp-arr)"/>
<text x="655" y="36" font-size="13" font-family="Consolas, monospace" fill="#0D1B3E">git push</text>
<path d="M525,175 C525,240 105,240 105,178" fill="none" stroke="#F57C00" stroke-width="2" marker-end="url(#m2l2-fp-arr2)"/>
<text x="315" y="258" font-size="13" font-family="Consolas, monospace" fill="#BF360C">git switch / git restore</text>
<path d="M765,175 C765,225 565,225 565,178" fill="none" stroke="#F57C00" stroke-width="2" marker-end="url(#m2l2-fp-arr2)"/>
<text x="665" y="245" font-size="13" font-family="Consolas, monospace" fill="#BF360C">git fetch / pull / clone</text>
</g>
</svg>
<figcaption>Black arrows move a change towards more control: draft → proposed → recorded → shared. Orange arrows bring content back: <code>switch</code>/<code>restore</code> put committed versions into your files; <code>fetch</code> downloads the team's commits, <code>pull</code> also merges them into your working tree, and <code>clone</code> copies the whole repository once.</figcaption>
</figure>

- **Working tree** — the files you see and edit.
- **Staging area** — the changes you have selected (`git add`) for the next commit. It lets you commit a model change and its matching test together, and leave unrelated edits out.
- **Commit** — a permanent snapshot of the staged files, with author, date, message and a unique ID (the *hash*, e.g. `a73f2c1`). Commits are never changed afterwards; new commits are added on top.
- **Branch** — a movable name pointing to the latest commit of a line of work (`main`, `develop`, `feature/REQ-07-…`).
- **Tag** — a fixed name for one specific commit (`baseline/req-v1.0`, `v1.0.0`). Unlike a branch, it never moves — which is why tags identify baselines and releases.
- **Remote** — the copy on GitHub, called `origin` by default.

## Step 5 — The everyday commands

| Command | What it does |
|---|---|
| `git clone <url>` | Copy a repository from GitHub to your computer (once) |
| `git status` | Show what changed, what is staged and which branch you are on — **run it often** |
| `git add <file or folder>` | Stage changes for the next commit (`git add .` = everything in the current folder) |
| `git commit -m "REQ-07: …"` | Record the staged changes as a commit |
| `git diff` / `git diff --staged` | Show unstaged / staged changes line by line |
| `git log --oneline --graph --all` | Show the history of all branches as a graph |
| `git switch <branch>` | Move to an existing branch |
| `git switch -c <new-branch>` | Create a branch at the current commit and move to it |
| `git branch -a` | List local and remote branches |
| `git merge <branch>` | Bring another branch's commits into the current branch |
| `git push` / `git push -u origin <branch>` | Send commits to GitHub (`-u` the first time, to link the branch) |
| `git pull` | Fetch new commits from GitHub and merge them into the current branch |
| `git tag -a <name> -m "…"` | Create an annotated tag on the current commit; `git push origin <name>` publishes it |
| `git restore <file>` | Throw away unstaged edits to a file (careful — they are lost) |
| `git restore --staged <file>` | Unstage a file, keeping your edits |

The diagram below puts the branch, merge and tag commands on the history they create. It is the exact sequence you will follow in this lab: a requirements baseline, a `develop` branch, one feature branch for a change, and a release.

<figure class="diagram">
<svg viewBox="0 0 900 300" role="img" aria-labelledby="m2l2-cg-title" xmlns="http://www.w3.org/2000/svg">
<title id="m2l2-cg-title">Commit graph of main, develop and a feature branch, with the commands that create each part</title>
<g font-family="Segoe UI, system-ui, sans-serif">
<text x="20" y="65" font-size="14" font-weight="700" fill="#0D1B3E" font-family="Consolas, monospace">main</text>
<text x="20" y="145" font-size="14" font-weight="700" fill="#0D1B3E" font-family="Consolas, monospace">develop</text>
<text x="20" y="225" font-size="13" font-weight="700" fill="#0D1B3E" font-family="Consolas, monospace">feature/REQ-07-…</text>
<line x1="180" y1="60" x2="870" y2="60" stroke="#1565C0" stroke-width="4"/>
<path d="M280,60 C320,60 320,140 360,140 L870,140" fill="none" stroke="#2E7D32" stroke-width="4"/>
<path d="M400,140 C440,140 440,220 480,220 L560,220 C600,220 600,140 640,140" fill="none" stroke="#F57C00" stroke-width="4"/>
<path d="M640,140 C700,140 700,60 760,60" fill="none" stroke="#2E7D32" stroke-width="4"/>
<circle cx="200" cy="60" r="10" fill="#FFFFFF" stroke="#1565C0" stroke-width="4"/>
<circle cx="280" cy="60" r="10" fill="#FFFFFF" stroke="#1565C0" stroke-width="4"/>
<circle cx="760" cy="60" r="10" fill="#1565C0" stroke="#1565C0" stroke-width="4"/>
<circle cx="480" cy="220" r="10" fill="#FFFFFF" stroke="#F57C00" stroke-width="4"/>
<circle cx="560" cy="220" r="10" fill="#FFFFFF" stroke="#F57C00" stroke-width="4"/>
<circle cx="640" cy="140" r="10" fill="#2E7D32" stroke="#2E7D32" stroke-width="4"/>
<rect x="128" y="14" width="144" height="24" rx="12" fill="#FFF8E1" stroke="#F9A825" stroke-width="1.5"/>
<text x="200" y="31" font-size="12" text-anchor="middle" font-family="Consolas, monospace" fill="#0D1B3E">baseline/req-v1.0</text>
<rect x="720" y="14" width="80" height="24" rx="12" fill="#FFF8E1" stroke="#F9A825" stroke-width="1.5"/>
<text x="760" y="31" font-size="12" text-anchor="middle" font-family="Consolas, monospace" fill="#0D1B3E">v1.0.0</text>
<text x="200" y="88" font-size="11" text-anchor="middle" fill="#455A64">commit</text>
<text x="280" y="88" font-size="11" text-anchor="middle" fill="#455A64">commit</text>
<text x="345" y="102" font-size="12" font-family="Consolas, monospace" fill="#2E7D32">git switch -c develop</text>
<text x="428" y="192" font-size="12" text-anchor="end" font-family="Consolas, monospace" fill="#BF360C">git switch -c feature/REQ-07-…</text>
<text x="480" y="250" font-size="12" text-anchor="middle" font-family="Consolas, monospace" fill="#455A64">git commit</text>
<text x="560" y="250" font-size="12" text-anchor="middle" font-family="Consolas, monospace" fill="#455A64">git commit</text>
<text x="612" y="198" font-size="12" fill="#2E7D32">merge = pull request into develop</text>
<text x="712" y="110" font-size="12" fill="#1565C0">merge = pull request into main</text>
<text x="812" y="31" font-size="12" fill="#455A64">git tag -a</text>
<text x="450" y="278" font-size="12" text-anchor="middle" fill="#0D1B3E">Branches, commits and tags stay on your computer until <tspan font-family="Consolas, monospace">git push</tspan> sends them to GitHub (<tspan font-family="Consolas, monospace">git push origin &lt;tag&gt;</tspan> for tags);</text>
<text x="450" y="295" font-size="12" text-anchor="middle" fill="#0D1B3E"><tspan font-family="Consolas, monospace">git pull</tspan> brings back what was merged on GitHub, e.g. after a pull request.</text>
</g>
</svg>
<figcaption>A <b>branch</b> is a moving line of work; a <b>merge</b> joins two lines (on GitHub, through a reviewed pull request); a <b>tag</b> pins one commit forever: the requirements baseline on the first commit, the release on the merge into <code>main</code>. (In Activity 2D you add a short <code>release/1.0</code> branch between <code>develop</code> and <code>main</code> for the build evidence; it is left out here to keep the picture simple.)</figcaption>
</figure>

> **Graphical tools.** VS Code's *Source Control* panel and *GitHub Desktop* run the same commands behind buttons and are fine for everyday work. This lab writes the commands out because they show exactly what happens — and because a CM plan has to describe a procedure precisely.

## Step 6 — Practise in a scratch repository

Before touching the Cruise Control project, try the whole cycle in a throw-away folder (not inside another repository):

```bash
mkdir git-practice
cd git-practice
git init                               # creates the hidden .git folder; you are on branch "main"
echo "REQ-01: the system shall ..." > requirements.md
git status                             # requirements.md is "untracked"
git add requirements.md
git status                             # now listed under "Changes to be committed" (staged)
git commit -m "REQ-01: first requirement"

echo "REQ-02: the system shall ..." >> requirements.md
git diff                               # shows the added line
git commit -am "REQ-02: second requirement"   # -a stages files Git already tracks

git switch -c feature/REQ-03-limit     # a branch for one change
echo "REQ-03: the speed shall be limited ..." >> requirements.md
git commit -am "REQ-03: speed limit"
git switch main                        # REQ-03 is not here yet
git merge feature/REQ-03-limit         # now it is (a "fast-forward": main had no new commits, so it just moves up)
git tag -a v0.1.0 -m "Practice release"

git log --oneline --graph --all        # read the history: commits, branch, tag
```

Make sure you can explain every line of the final `git log` output. Then delete the `git-practice` folder — it was only practice.

## When something goes wrong

| Situation | What to do |
|---|---|
| Edited a file by mistake, not committed | `git restore <file>` |
| Staged a file that should not be in the commit | `git restore --staged <file>` |
| Typo in the last commit message, **not pushed yet** | `git commit --amend -m "correct message"` |
| A commit that is **already pushed** was wrong | `git revert <hash>` — creates a new commit that undoes it; the history stays intact |
| `git push` is rejected ("fetch first") | New commits exist on GitHub: `git pull`, then push again |
| Merge conflict | Open the files Git lists, keep the right lines, delete the `<<<<<<<`, `=======`, `>>>>>>>` markers, then `git add` the files and `git commit` |
| Committed a file that should be ignored | Add it to `.gitignore`, run `git rm --cached <file>`, and commit |

> **The CM rule behind this table:** once something is pushed — and especially once it is tagged as a baseline — you do not rewrite it. You add a new, traceable change on top. Never move or delete a `baseline/…` or `v…` tag, and never force-push (`git push --force`) to `main` or `develop`.

---

# Put the Cruise Control Project Under Configuration

Every step below leaves a trace on GitHub that the checker at the end of this lab can see.

## Activity 2A — Create the repository and its structure

1. On GitHub, click **New repository**, name it e.g. `cruise-control-cm`, choose **Public**, and leave *Add a README file* unticked (you add your own in 2B). Then clone it — GitHub shows the URL on the empty repository's page:

   ```bash
   git clone https://github.com/<your-username>/cruise-control-cm.git
   cd cruise-control-cm
   ```

   Git warns that you cloned an empty repository — that is expected.
2. Arrange it like this. **Keep the Lab 4 `CruiseControl/` folder exactly as it is** — `evaluate_cc_full_report.py` expects `cc_wrapper/` and `scenarios/` next to it:

```text
cruise-control-cm/
├── README.md                    project description, tool versions, how to rebuild & verify
├── .gitignore                   everything that is NOT a configuration item
├── requirements/
│   └── CC_Requirements.docx     the requirements document: REQ-01, 02, 04, 07, 08 from Lab 3 Part 8
│                                (or requirements.md: Word or Markdown, both are fine)
├── CruiseControl/               the Lab 4 Scade One project folder, unchanged
│   ├── CruiseControl.sproj
│   ├── assets/                  CC_design.swan, Car_design.swan, Simulation.swan
│   ├── scenarios/               tc01 … tc06 .csv
│   ├── cc_wrapper/              generated — never edited by hand
│   ├── evaluate_cc_full_report.py, requirements.txt, generate_python_wrapper.bat
│   └── …
├── verification/                summary.csv + plots of the run that supports the verification baseline
└── docs/
    └── CMP_CruiseControl.docx   your plan: the Lab 1 template, completed
```

> **The requirements document is a configuration item, and it comes first.** Put your Lab 3 Part 8 requirements in **one document** under `requirements/`. A Word file (`CC_Requirements.docx`) or a Markdown file (`requirements.md`) are both fine. Give it a short **revision history** table at the top (revision, date, author, change, issue). Every later change to a requirement adds a row there, and that row is the start of the traceability chain in the second half of this lab.
>
> **Two different "requirements" files.** `CruiseControl/requirements.txt` is **not** the requirements document. It is the list of **Python packages** that `evaluate_cc_full_report.py` needs, with pinned versions (`ansys-scadeone-core==0.8.2`, `matplotlib==3.10.5`). It is a *tool configuration* CI (`CC-TOOL-…` in your CMP) and stays next to the script. Keep the versions pinned, so the verification run can be reproduced (see Activity 2D).
>
> Lost your plan? The template is still on [Lab 1's page](../lab1/): **[⬇ CMP_template_CruiseControl.docx](../lab1/CMP_template_CruiseControl.docx)**. Complete it and save it as `docs/CMP_CruiseControl.docx`.

3. A starting `.gitignore` for a Scade One project (adjust it to match section 2 of your CMP):

```text
# Scade One: code-generation jobs, user-specific project state, logs
jobs/
*.sproj.user
*.sproj.editor
pyscadeone.log

# Python
__pycache__/

# Working output — the run that supports a baseline is copied to verification/
CruiseControl/results/
```

## Activity 2B — First commit and the requirements baseline

Commit the requirements document first, on its own, then baseline it: `baseline/req-v1.0` is the reviewed requirements document at revision 1.0. Then add the model and the rest.

```bash
git add README.md .gitignore requirements/
git commit -m "REQ-01 REQ-02 REQ-04 REQ-07 REQ-08: add Cruise Control requirements document rev 1.0"
git tag -a baseline/req-v1.0 -m "Requirements baseline 1.0: requirements/CC_Requirements.docx rev 1.0 (reviewed)"

git add CruiseControl/ docs/
git commit -m "Add Lab 4 Cruise Control model, scenarios and CMP (implements REQ-01..REQ-08)"
git push -u origin main --tags

git switch -c develop
git push -u origin develop
```

> **Annotated tags** (`-a`) record who created the tag, when, and why — that is exactly the information a baseline needs. A lightweight tag is just a name.

On GitHub, go to **Settings → Branches** and add a protection rule for `main` that requires a pull request before merging. This is the policy from section 7 of your CMP, now enforced by the tool.

---

# Change Management: from Request to Controlled Release

Your repository now holds a baseline. This half of the lab (Lesson 2) is about what happens next: the project **changes**, and every change has to enter the approved configuration in a controlled way.

## Recap: why change management

- **Definition.** Change management is the systematic process of *requesting, evaluating, approving, implementing and verifying* modifications to a software system. Its goal: every modification is **justified, controlled, verified and documented** before it becomes part of an approved configuration.
- **Relation to CM.** *Configuration management tells us what the system contains; change management controls how the system evolves.* The baselines from the first half are what change management protects.
- **Why it matters in safety-critical software.** Even a small modification can change behavior, reliability or safety. Example from the lecture: changing a sensor-communication timeout in a Scade One controller changes *when* it enters Safe Mode. So each change is evaluated for its safety impact, only authorized changes are implemented, verification and **regression testing** are repeated, and the approved configuration stays intact.
- **A change is not finished when the model is updated.** It is finished when it has been **verified and traced**.

Change management combines four activities:

| Activity | Objective | In this lab, on GitHub | Activity |
|---|---|---|---|
| **Change control** | Only authorized, sufficiently verified modifications enter the approved configuration | Issue as change request with impact analysis; feature branch; pull request with review; protected `main` | 2C |
| **Build management** | Builds are consistent, traceable and reproducible from *controlled* sources, models, dependencies and tool configuration | Wrapper regenerated from the tagged model with the recorded Scade One version; pinned `requirements.txt`; build record | 2D |
| **Release management** | Only authorized, verified and documented configurations are delivered | Reviewed `develop → main` pull request, version tag, GitHub Release with manifest and verification evidence | 2E |
| **Auditing** | Objective evidence that the configuration and its processes meet the established criteria | Functional and physical configuration audit of the release (FCA / PCA) | 2G |

The four are not separate phases. One change passes through all of them, and auditing can happen during development too, not only after the release:

<figure class="diagram">
<svg viewBox="0 0 900 330" role="img" aria-labelledby="m2l2-cm-title" xmlns="http://www.w3.org/2000/svg">
<title id="m2l2-cm-title">From a change request to a controlled release: the ten steps of one change, grouped by the four change management activities</title>
<defs>
<marker id="m2l2-cm-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#0D1B3E"/></marker>
</defs>
<g font-family="Segoe UI, system-ui, sans-serif" text-anchor="middle">
<rect x="15" y="40" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="90" y="65" font-size="13" font-weight="700" fill="#0D1B3E">1 · Change request</text>
<text x="90" y="85" font-size="11" fill="#455A64">GitHub issue</text>
<rect x="195" y="40" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="270" y="65" font-size="13" font-weight="700" fill="#0D1B3E">2 · Impact analysis</text>
<text x="270" y="85" font-size="11" fill="#455A64">which CIs are affected?</text>
<rect x="375" y="40" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="450" y="65" font-size="13" font-weight="700" fill="#0D1B3E">3 · Authorization</text>
<text x="450" y="85" font-size="11" fill="#455A64">change accepted</text>
<rect x="555" y="40" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="630" y="65" font-size="13" font-weight="700" fill="#0D1B3E">4 · Implement</text>
<text x="630" y="85" font-size="11" fill="#455A64">req doc + model + tests</text>
<rect x="735" y="40" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="810" y="65" font-size="13" font-weight="700" fill="#0D1B3E">5 · Verify</text>
<text x="810" y="85" font-size="11" fill="#455A64">scenarios + regression</text>
<rect x="15" y="150" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="90" y="175" font-size="13" font-weight="700" fill="#0D1B3E">6 · Review</text>
<text x="90" y="195" font-size="11" fill="#455A64">pull request</text>
<rect x="195" y="150" width="150" height="60" rx="8" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="270" y="175" font-size="13" font-weight="700" fill="#0D1B3E">7 · Merge</text>
<text x="270" y="195" font-size="11" fill="#455A64">into develop</text>
<rect x="375" y="150" width="150" height="60" rx="8" fill="#FFF3E0" stroke="#F57C00" stroke-width="2"/>
<text x="450" y="175" font-size="13" font-weight="700" fill="#0D1B3E">8 · Build</text>
<text x="450" y="195" font-size="11" fill="#455A64">from controlled inputs</text>
<rect x="555" y="150" width="150" height="60" rx="8" fill="#E8F5E9" stroke="#2E7D32" stroke-width="2"/>
<text x="630" y="175" font-size="13" font-weight="700" fill="#0D1B3E">9 · Release</text>
<text x="630" y="195" font-size="11" fill="#455A64">approved baseline + tag</text>
<rect x="735" y="150" width="150" height="60" rx="8" fill="#EDE7F6" stroke="#5E35B1" stroke-width="2"/>
<text x="810" y="175" font-size="13" font-weight="700" fill="#0D1B3E">10 · Audit</text>
<text x="810" y="195" font-size="11" fill="#455A64">FCA + PCA</text>
<g fill="none" stroke="#0D1B3E" stroke-width="2" marker-end="url(#m2l2-cm-arr)">
<line x1="165" y1="70" x2="193" y2="70"/>
<line x1="345" y1="70" x2="373" y2="70"/>
<line x1="525" y1="70" x2="553" y2="70"/>
<line x1="705" y1="70" x2="733" y2="70"/>
<path d="M810,100 L810,125 L90,125 L90,148"/>
<line x1="165" y1="180" x2="193" y2="180"/>
<line x1="345" y1="180" x2="373" y2="180"/>
<line x1="525" y1="180" x2="553" y2="180"/>
<line x1="705" y1="180" x2="733" y2="180"/>
</g>
<text x="450" y="22" font-size="13" font-weight="700" fill="#0D1B3E">From request to controlled release</text>
<rect x="95" y="232" width="14" height="14" rx="3" fill="#E3F2FD" stroke="#1565C0" stroke-width="2"/>
<text x="117" y="244" text-anchor="start" font-size="12" fill="#0D1B3E">Change control</text>
<rect x="290" y="232" width="14" height="14" rx="3" fill="#FFF3E0" stroke="#F57C00" stroke-width="2"/>
<text x="312" y="244" text-anchor="start" font-size="12" fill="#0D1B3E">Build management</text>
<rect x="495" y="232" width="14" height="14" rx="3" fill="#E8F5E9" stroke="#2E7D32" stroke-width="2"/>
<text x="517" y="244" text-anchor="start" font-size="12" fill="#0D1B3E">Release management</text>
<rect x="700" y="232" width="14" height="14" rx="3" fill="#EDE7F6" stroke="#5E35B1" stroke-width="2"/>
<text x="722" y="244" text-anchor="start" font-size="12" fill="#0D1B3E">Auditing</text>
<rect x="15" y="265" width="870" height="52" rx="8" fill="#F5F7FA" stroke="#D0D8E8" stroke-width="1.5"/>
<text x="450" y="285" font-size="12" font-weight="700" fill="#0D1B3E">Change traceability: every step leaves an identifier that links back to the requirement</text>
<text x="450" y="306" font-size="12" font-family="Consolas, monospace" fill="#455A64">REQ-07 rev 1.1 → Issue #1 → commits → TC-07 → evidence → PR #2 → build record → v1.0.0 → audit</text>
</g>
</svg>
<figcaption>One change, ten steps. Steps 1–7 are change control (blue). Build (orange), release (green) and audit (purple) turn the merged change into a delivered configuration. The band at the bottom is the traceability chain you write in Activity 2F.</figcaption>
</figure>

## Activity 2C — Change control: change a requirement

The change you will control is a **change to a requirement**, the kind the lecture's example describes ("communication loss must be detected within 200 ms"). Your REQ-07 from Lab 3 says that while cruise control is active, the regulator shall drive the throttle toward `set_point`. It gives no measurable criterion, so it cannot really be verified. The change request: **make REQ-07 measurable**. For example:

> **REQ-07 (rev 1.1)** — WHILE Cruise Control is active, the regulator shall bring `v_speed` to within ±*X* km/h of `set_point` within *N* cycles, and keep it there.

Choose *X* and *N* yourself from the tc02 plot of your Lab 4 run, so that your model meets them. (If you prefer, take another requirement, e.g. a tighter REQ-08 throttle bound. The steps are the same.)

1. **Change request (issue).** On GitHub, open an issue titled `REQ-07: make regulator convergence measurable`. Use this body. The **impact analysis** is the important part: it lists every configuration item the change may touch *before* anyone edits them.

   ```markdown
   ## Change request
   Requirement: REQ-07 (requirements document rev 1.0)
   Description: add a measurable convergence criterion (±X km/h within N cycles).
   Rationale: REQ-07 cannot be verified as written: no pass/fail criterion.

   ## Impact analysis
   - [ ] requirements/CC_Requirements.docx: REQ-07 text, revision 1.1
   - [ ] CruiseControl/scenarios/: new tc07 checking the criterion
   - [ ] CruiseControl/assets/CC_design.swan: change needed? (yes / no, and why)
   - [ ] CruiseControl/cc_wrapper/: regenerate only if the model changes
   - [ ] Regression: tc01–tc06 must still pass
   - [ ] Safety: can the change make the vehicle accelerate or fail to disengage? (answer)

   ## Decision
   Authorized by: <name> on <date>
   ```

   Note the issue number (say `#1`). **Authorization:** you are the only developer, so write the decision yourself and say who would normally authorize it (your CMP section 4, the change control board or the project lead). Remember that `main` is protected, so nothing reaches it without a reviewed pull request.

2. **Feature branch** from `develop`:
   ```bash
   git switch develop
   git pull
   git switch -c feature/REQ-07-measurable-convergence
   ```

3. **Implement: requirement, tests and (if needed) model together.**
   - Edit REQ-07 in the requirements document and add a row to its revision history: `1.1 | <date> | <you> | REQ-07: added convergence criterion | #1`.
   - Add a scenario `CruiseControl/scenarios/tc07_regulator_converges.csv` whose rows are tagged `REQ-07` and check the new criterion.
   - Change the model only if the criterion is not met. Then the wrapper has to be regenerated too (Activity 2D).

   Commit in small, traced steps:
   ```bash
   git add requirements/
   git commit -m "REQ-07: add measurable convergence criterion, requirements rev 1.1 (#1)"
   git add CruiseControl/scenarios/tc07_regulator_converges.csv
   git commit -m "REQ-07: add tc07 scenario verifying convergence (#1)"
   git push -u origin feature/REQ-07-measurable-convergence
   ```

4. **Verify.** Re-run `evaluate_cc_full_report.py`. tc07 must pass, and **tc01–tc06 must still pass**: that is the regression check.

5. **Review and merge.** Open a pull request into `develop` with `Refs #1` and this checklist in the description. Tick each item only when it is true, then merge:
   ```markdown
   - [ ] Requirement text, scenario and (if changed) model agree
   - [ ] Requirements document revision history updated
   - [ ] All scenarios pass (attach or paste summary.csv)
   - [ ] Impact analysis in #1 is complete
   ```

6. **Re-baseline the requirements.** REQ-07 changed, so the requirements baseline changes through a new tag. The old one is never moved:
   ```bash
   git switch develop
   git pull
   git tag -a baseline/req-v1.1 -m "Requirements baseline 1.1: REQ-07 convergence criterion (#1)"
   git push origin baseline/req-v1.1
   ```

## Activity 2D — Build management: reproduce the build

Build management means software is produced **only from controlled inputs**: the tagged model, the pinned dependencies and the recorded tool versions. A build you cannot reproduce cannot be verified again, audited, or fixed later.

1. Start the release line. Your CMP (section 8.2) has a `release/<major>.<minor>` branch for stabilisation: fixes and evidence only, no new features. Create it from the merged `develop`:
   ```bash
   git switch develop
   git pull
   git switch -c release/1.0
   ```
   Then rebuild from what is in the repository, not from what happens to be on your disk:
   - regenerate `CruiseControl/cc_wrapper/` with `generate_python_wrapper.bat` (it names the Scade One version it uses: `v261 … Scade One Student`), *if* the model changed in 2C;
   - install the pinned dependencies: `pip install -r CruiseControl/requirements.txt`;
   - run `python evaluate_cc_full_report.py` from `CruiseControl/`.
2. Copy `results/summary.csv` and `results/plots/` into `verification/`, the evidence for this build.
3. Add a **build record** `verification/BUILD.md`:
   ```markdown
   Build of commit <short hash> on develop, <date>, by <you>
   Inputs:   requirements baseline/req-v1.1, CruiseControl/assets/*.swan at this commit
   Tools:    Ansys Scade One Student v261 (wrapper generation), Python 3.12,
             ansys-scadeone-core==0.8.2, matplotlib==3.10.5
   Wrapper:  regenerated: yes / no (model unchanged)
   Result:   tc01–tc07: <n> PASS, <n> FAIL (verification/summary.csv)
   ```
4. Commit it on the release branch and push:
   ```bash
   git add verification/
   git commit -m "Build record and verification evidence for REQ-07 change (#1)"
   git push -u origin release/1.0
   ```

> **Automating the build.** Doing this by hand once shows you every input a build depends on. In practice a CI pipeline (for example **GitHub Actions**) runs the same steps on every push, executes the tests, and keeps the logs and artifacts. You will set up exactly that in [Module 2 · Lab 3](../lab3/), Part 6.

## Activity 2E — Release management: deliver an approved configuration

Typical release activities: **select** the approved baseline, **confirm** that verification is complete, **prepare** the release package, **obtain** authorization, **assign** an identifier and preserve what was delivered.

1. **Select and confirm.** The candidate is `release/1.0`: `baseline/req-v1.1` plus the passing build record from 2D. Check that every scenario in `verification/summary.csv` passes.
2. **Authorize.** Open a pull request from `release/1.0` into `main`, with `Closes #1` in the description (GitHub closes an issue automatically only when the pull request is merged into the default branch). The approved, merged pull request is the release authorization on record.
3. **Identify.** Tag the merge commit on `main` and publish:
   ```bash
   git switch main
   git pull
   git tag -a v1.0.0 -m "Release 1.0.0: requirements rev 1.1, see release notes"
   git push origin v1.0.0
   ```
4. **Package and preserve.** On GitHub, go to **Releases → Draft a new release** and choose tag `v1.0.0`. In the release notes put:
   - the **release manifest** (Lab 1, Activity 1D), e.g. `v1.0.0 = baseline/req-v1.1 + model at v1.0.0 + Scade One Student v261 + requirements.txt + cc_wrapper regenerated from the tagged model`;
   - the issues it closes (`#1`) and the requirements changed (REQ-07);
   - the verification evidence: attach `verification/summary.csv` (and `BUILD.md`) as release assets.
5. **Close the loop.** Open one more pull request, `main` into `develop`, so that `develop` also contains the build record. Then delete the `feature/…` and `release/1.0` branches. The tags keep everything reachable.

> **A tag identifies a version. It does not prove the version is approved.** `v1.0.0` is only a name. What shows that it may be delivered is the evidence behind it: the reviewed pull request, the passing verification, the build record and the manifest. Activity 2G checks exactly that.

## Activity 2F — Change traceability

The lecture's example chain for a requirement was:

`REQ-SAFE-021 → Issue #47 → Commit a73f… → TEST-021 → Release v2.1`

In change management you trace a **change** to a requirement, so the chain also has to show *which revision* of the requirement, *why* it changed and *who approved* it. Write the chain for your change, using real identifiers from your repository, and add it to your README under a heading **Change traceability**:

```text
REQ-07 rev 1.1 (baseline/req-v1.1)
  → Issue #1 (change request + impact analysis)
  → Commits <hash>, <hash> on feature/REQ-07-measurable-convergence
  → TC-07 (CruiseControl/scenarios/tc07_regulator_converges.csv) + regression tc01–tc06
  → Evidence verification/summary.csv, verification/BUILD.md (commit <hash>)
  → PR #2 (review into develop), PR #3 (release/1.0 into main: release authorization)
  → Release v1.0.0
```

Each arrow must be checkable: open the link or run `git show <hash>` and you land on the next item. This answers the certification question from the lecture: *can we show exactly how this safety requirement changed, and how the change was implemented, verified and released?*

## Activity 2G — Audit your release

Auditing gives **objective evidence** that the configuration and the process behind it meet the defined criteria. Two configuration audits are standard:

- **Functional Configuration Audit (FCA):** does the software do what its requirements say, based on the verification evidence?
- **Physical Configuration Audit (PCA):** does the delivered configuration match its approved documentation, i.e. is what was released exactly what the manifest says?

Audit `v1.0.0` and add the result to your README under a heading **Release audit v1.0.0**:

| Audit | Check | Evidence | OK? |
|---|---|---|---|
| FCA | Every requirement in the released requirements document (REQ-01, 02, 04, 07, 08) has at least one passing scenario | `verification/summary.csv`, `req` column | |
| FCA | The changed requirement REQ-07 rev 1.1 is verified by TC-07 | tc07 row(s) in `summary.csv` | |
| PCA | The requirements document in `v1.0.0` is the one in `baseline/req-v1.1` | `git diff baseline/req-v1.1 v1.0.0 -- requirements/` is empty | |
| PCA | The release notes' manifest matches the tag | baseline tags, tool versions in `BUILD.md`, `requirements.txt` at `v1.0.0` | |
| PCA | The build is reproducible from the tag | fresh `git clone` + `git switch --detach v1.0.0`, regenerate, re-run: same `summary.csv` | |
| Process | The change went through control | issue #1 with impact analysis, reviewed PR, no direct commits on `main` | |

Any "no" is an audit **finding**: open an issue for it. You do not quietly fix the release. Auditing can also be done *during* development (for example on each pull request), not only at release time.

## Activity 2H — Check your repository

Paste the URL of your **public** repository below. The page asks GitHub's API for the current status of the repository (files, branches, tags, releases, commits, pull requests, issues) and checks it against the plan from Lab 1. Fix what fails and check again. It is meant to be run several times.

<div id="repo-checker"><p class="loading">Loading repository checker…</p></div>

| Check | Evidence the checker looks for |
|---|---|
| Public repository | the repository is readable without logging in |
| README / .gitignore | both files at the repository root |
| Requirements | at least one file under `requirements/`: your requirements document (`.docx` or `.md`) |
| Model | a `*.sproj` file and at least one `*.swan` file |
| Test cases | files under a `scenarios/` or `tests/` folder |
| CM Plan | a `.docx` whose name contains `CMP` or `configuration`, under `docs/` |
| Branches | `main` and `develop` |
| Feature work | a `feature/*` branch, or a merged pull request from one |
| Baseline | at least one `baseline/…` tag |
| Version | at least one `vX.Y.Z` (or `vX.Y.Z-rcN`) tag |
| Release | at least one published GitHub Release |
| Review & merge | at least one merged pull request |
| Change request | an issue that mentions a `REQ-…` ID |
| Traced commits | at least 3 commits on the default branch, and at least half of them mention a `REQ-…` ID or an issue `#n` |

> The checker verifies that the *evidence* of your CM process exists. It cannot judge whether your impact analysis, build record, traceability chain or audit are *good*. Your mentor grades those in the README. A green checklist does not mean the project is compliant with any safety standard.

---

# Summary

- **Git** gives identity and history to every change, and its four places separate drafts from proposed, recorded and shared changes. **GitHub** adds the control workflow: issues as change requests, pull requests as reviews, a protected `main`, tags as baselines, releases as delivered configurations.
- A configuration you can show is a **consistent set of tagged CI versions**, starting with the requirements document and reachable from a release.
- **Configuration management** tells you what the system contains; **change management** controls how it evolves:
  - **change control**: only authorized, verified changes enter;
  - **build management**: builds come from controlled inputs, reproducibly;
  - **release management**: only approved, verified configurations are delivered;
  - **auditing**: objective evidence (FCA, PCA) shows that all of this holds.
- Change traceability + baselines + reproducibility = confidence: you can show exactly *what* changed, *why*, *who* approved it, *how* it was verified, and *in which release* it was delivered.

**Hand in:** your repository URL, with all checks passing (or an explanation in the README for any that do not). It must contain `requirements/` (the requirements document with its revision history), `docs/CMP_CruiseControl.docx`, `verification/BUILD.md`, and a README with the **Change traceability** chain (2F) and the **Release audit v1.0.0** table (2G).
