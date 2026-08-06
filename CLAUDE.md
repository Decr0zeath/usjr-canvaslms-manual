# CLAUDE.md

Guidance for Claude Code working in this repository.

## What this is

A **documentation repository**, not a software project. There is no build, no test suite, and no application code. It holds end-user manuals for the Canvas LMS deployment at the University of San Jose–Recoletos (`usjr.instructure.com`).

Do not scaffold package manifests, CI, linters, or test harnesses here. Nothing needs them.

## Layout

```
shared/
  preamble.tex    geometry, fonts, caption and heading styles — BOTH manuals
faculty/        LaTeX source — the faculty manual is authored here
  main.tex        skeleton, \input order, title and TOC
  sections/       01-introduction.tex … 06-final-reminders.tex
  figures/        fig-NN-<slug>.png, plus seal-usjr.png / seal-scs.png
students/       LaTeX source — the student manual, same structure
  main.tex        skeleton, \input order, \figplaceholder macro, title and TOC
  sections/       01-introduction.tex … 11-support-and-troubleshooting.tex
  figures/        README.md only so far — screenshots not yet captured
student-slides/ materials for the live student orientation session
  demo-run-sheet.md    action-by-action guide for delivering it
  sandbox-setup.md     demo accounts and courses to build beforehand
  sandbox-content.md   the grading layer a course import does not carry
  build_deck.py        generates the slide deck (the written version)
  course-banners/      generates course card images
(original) For Faculty/   frozen v1.0 Word document and its released PDF
For Students/   released student PDFs (none yet); source is in students/
```

**`shared/preamble.tex` is shared by both manuals**, pulled in by each `main.tex` with
`\input{../shared/preamble}`. A change there changes both documents — that is the point,
so that the two stay typographically identical. Neither manual has its own preamble.

The relative path resolves against the directory pdflatex runs in, so **both manuals must
be built from inside their own folder** (`faculty/` or `students/`), never from the repo
root. The `figures/` paths already impose the same requirement.

Anything that must differ between the two belongs in that manual's `main.tex`, after the
`\input` line — not in the shared file.

**The student manual's chapters 2--10 follow the nine modules of Passport to Canvas, in
order**, so a student can read the matching chapter alongside the course. Chapter 1
(introduction) and chapter 11 (support and troubleshooting) have no counterpart there.
Keep that mapping when adding or reordering material — it is the manual's organising
principle, and each chapter states its module in an `\emph{Follows ...}` line.

The manual is a draft: the prose is complete and builds clean, but every screenshot is
still outstanding. All 84 figure slots use `\figplaceholder{label}{caption}{shot needed}`,
defined in `students/main.tex`, which draws a framed box in place of the image. These are
real `figure` environments, so figures are numbered and `\figref` resolves before any
image exists, and swapping one for a genuine `\includegraphics` renumbers nothing.
`students/figures/README.md` documents the swap. Delete the macro and the
`\extrafloats` line once no placeholders remain.

Two `% TODO:` markers in chapter 11 flag the support contact and author credit, which
need confirming with the institution.

## The orientation kit

`student-slides/` holds the materials for the live student orientation — a ~90 minute
online session delivered alongside a separate SIS talk. It is **not** part of either
manual and does not build with them.

The session is scoped as a **launcher for Passport to Canvas, not a course on Canvas**.
It covers only what students cannot discover by clicking: notification preferences, the
SIS enrolment model, and confirming a submission. Manual chapters 3, 4, 6, 7 and 9 are
deliberately out of scope — that is a decision, not an omission to fix.

It is delivered as a **live demo from a sandbox student account**, so
`demo-run-sheet.md` is the operative document and the deck is the written version posted
afterwards. `sandbox-setup.md` builds the sandbox from course imports; `sandbox-content.md`
covers only what a Canvas course import does *not* carry — submissions, scores, comments,
filled rubrics and annotations all have to be produced by hand.

`build_deck.py` and `course-banners/make_banners.py` are **sources, not scaffolding**:
the `.pptx` and the PNGs are build outputs, the same relationship `faculty/main.tex` has
to `main.pdf`. Edit the script and re-run rather than editing the output. Both need only
one third-party package (`python-pptx`, `Pillow`) and neither is a project manifest — the
"do not scaffold" rule above still stands for everything else.

Course card images carry **no text**, because Canvas draws the course name over the card
and applies a colour overlay to it by default.

## Source of truth

`faculty/sections/*.tex` is authoritative. The `.docx` in `(original) For Faculty/` is the frozen
v1.0 record — **do not edit it, and do not treat it as current**. It was converted once;
there is no converter in the repo and re-deriving the `.tex` from it would discard
hand edits.

`faculty/main.pdf` is a build output and is gitignored. Build with
`cd faculty && latexmk main.tex` (pdfLaTeX, selected by `.latexmkrc`).

**On this machine `latexmk` does not run** — it is a Perl script and Perl is not
installed. MiKTeX is also not on `PATH`; it lives at `D:\MiKTeX\miktex\bin\x64`.
Build directly instead, three passes for the TOC and cross-references:

```sh
PATH="/d/MiKTeX/miktex/bin/x64:$PATH"
cd faculty && pdflatex -interaction=nonstopmode main.tex   # x3
```

To answer a question about what the manual says, grep `faculty/sections/` — it is plain
text now, so read it directly rather than opening the PDF.

## Institution-specific facts

These differ from stock Canvas behavior. Do not "correct" them toward the generic Canvas documentation:

- Faculty **cannot create courses**. Courses are provisioned centrally from SIS teaching-load and enrollment data. Faculty customize content and settings only.
- The Canvas Gradebook is a **reference tool**. Final grades are computed and submitted via the institution's official Excel grading sheet.
- **Course Analytics is hidden by default** and must be enabled per course under Settings → Navigation.
- All faculty are enrolled in **Growing with Canvas** (`usjr.instructure.com/courses/106`); the faculty manual is a companion to it, not a replacement.
- All students are enrolled in **Passport to Canvas** (`usjr.instructure.com/courses/107`), the student counterpart; the student manual companions it the same way.
- **Students do not self-enroll either.** Enrollment follows SIS registration. A missing course means it is unfavorited, unpublished by the instructor, in a future term, not yet synced, or not in the official load — in that order of likelihood.

## Writing conventions

Match the existing manual — it is consistent, so follow it rather than inventing a house style:

- Third person, present tense, addressing faculty ("Faculty may edit...", not "You can edit...").
- Canvas UI elements in **bold**: **Settings**, **Publish**, **Update Course Details**.
- Every figure is captioned and referenced from the body before it appears. Reference it
  with `\figref{fig:label}`, never a literal number — see the LaTeX conventions below.
- Bold is used sparingly for genuine warnings and institutional policy, not for emphasis in general.

## Screenshots and privacy

This repository is **public**. Screenshots come from live faculty accounts with real enrollments.

Student names and other personal data must be redacted **in the image, before insertion**, so the black bars are baked into the pixels. The existing figures (e.g. Figs. 61, 69) do this correctly. Never redact by drawing a filled shape over live text in Word or a PDF editor — the text remains selectable underneath and is trivially recoverable.

Before committing any new figure, confirm the redaction survives being copied out of the PDF.

## LaTeX conventions

- **pdfLaTeX, not XeLaTeX.** Both manuals are set in **Linux Libertine**, loaded with
  `\usepackage[T1]{fontenc}` + `\usepackage{libertine}`. The font ships inside the
  `libertine` TeX package, so there is **no system-font dependency** — this is why the
  engine is plain pdfLaTeX and there is no `fontspec`. `.latexmkrc` sets `$pdf_mode = 1`.
  (It was XeLaTeX + Cambria Math until the font change; that is why older comments and
  commits mention XeLaTeX.)
- **Keep the T1 encoding.** `[T1]{fontenc}` is what selects the 8-bit Libertine faces
  and hyphenates accented words correctly; the OT1 default would break both. The
  package supplies real Bold, Italic and Bold Italic, which matters because this manual
  bolds every Canvas UI name. After a font change, check the log shows
  `T1/LinuxLibertineT-TLF` in `b/n` and `m/it` rather than a substituted shape.
- **Body text is ASCII.** Only comments contain non-ASCII characters. Keep it that way —
  write `--`, `` ` ``/`'` quotes and `$\rightarrow$` rather than pasting Unicode
  en-dashes, curly quotes or arrows, which pdfLaTeX will reject.
- **Sizes** live in `shared/preamble.tex` as `\sectionsize`, `\subsectionsize`,
  `\subsubsectionsize` and `\captionsize`: body 12pt, section 20pt bold, subsection
  16pt bold, sub-subheading 14pt bold, figure caption 10pt. All but the section weight
  were read from the original docx style definitions rather than estimated.
  **Line spacing is 1.15** via a bare `\linespread{1.15}`, matching the original Word
  document — LaTeX's default leading is already what Word calls "single".
- **Otherwise, base packages only.** `shared/preamble.tex` uses only `fontenc`,
  `libertine`, `graphicx`, `etoolbox`, `enumitem` and `hyperref`. That is why headings,
  captions and page
  geometry are hand-rolled rather than using `titlesec`/`caption`/`geometry`, and why
  the 1.15 spacing is a `\linespread` rather than `setspace`. Do not add a package
  dependency to solve a formatting problem without a strong reason — installing new
  packages on the local MiKTeX is unreliable, so an extra dependency may simply fail
  to build.
- **Long URLs** need the `\UrlBreaks` extension in `shared/preamble.tex` to break at all;
  Canvas links have few natural break points and will otherwise run into the margin.
  Write them as `\url{...}`, not `\href{url}{url}`.
- **Cross-references:** `\figref{fig:label}` renders "Fig. 12". `\ref{sec:label}` for
  sections. Never hard-code a number.
- **Body indent:** `main.tex` sets `\leftskip` to `\bodyindent` for running text.
  Headings reset it via `\leftskip0pt` in their `\@startsection` style argument, and
  `figure` resets it via `\AtBeginEnvironment`. Anything else that must sit flush or
  centred (the colophon in chapter 6) needs its own `\leftskip`/`\rightskip` reset.
- **Adding a figure:** drop the image in `faculty/figures/` and add a `figure`
  environment with `\caption` and a `\label{fig:...}`. Numbering follows position
  automatically. The `fig-NN-` filename prefix records original order and is not
  what determines the printed number.
- Verify a change by rebuilding; the build is currently clean with zero undefined
  references and zero overfull boxes. Keep it that way. There are 3 underfull hboxes,
  all of them long `\url{}` lines in chapter 6 — cosmetic, and inherent to breaking a
  URL that has no natural break points.

## Known conversion caveat

The `.tex` was generated from the `.docx` by pairing images and captions in document
order. Word anchors floating images independently of the text flow, so a pair placed
side by side can appear in the XML in the opposite order to how it reads. Exactly one
such pair was found and corrected (Figs. 3 and 4); every other figure was checked
against the released PDF and matches. If a figure ever looks wrong for its caption,
this is the reason — compare against `(original) For Faculty/*.pdf`.

## Committing

- Describe the documentation change, not the file operation: `faculty: document Course
  Analytics hidden by default`, not `update tex`.
- **Never add a `Co-Authored-By` trailer, and never sign commits as Claude or any other
  tool.** Commits here are authored by the repository owner alone.
- Do not commit `faculty/main.pdf` or `latexmk` artifacts; `.gitignore` covers them.
