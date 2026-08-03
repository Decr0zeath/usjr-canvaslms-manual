# CLAUDE.md

Guidance for Claude Code working in this repository.

## What this is

A **documentation repository**, not a software project. There is no build, no test suite, and no application code. It holds end-user manuals for the Canvas LMS deployment at the University of San Jose–Recoletos (`usjr.instructure.com`).

Do not scaffold package manifests, CI, linters, or test harnesses here. Nothing needs them.

## Layout

```
faculty/        LaTeX source — the manual is authored here
  main.tex        skeleton, \input order, title and TOC
  preamble.tex    geometry, fonts, caption and heading styles
  sections/       01-introduction.tex … 06-final-reminders.tex
  figures/        fig-NN-<slug>.png, plus seal-usjr.png / seal-scs.png
(original) For Faculty/   frozen v1.0 Word document and its released PDF
For Students/   (in progress — empty)
```

## Source of truth

`faculty/sections/*.tex` is authoritative. The `.docx` in `(original) For Faculty/` is the frozen
v1.0 record — **do not edit it, and do not treat it as current**. It was converted once;
there is no converter in the repo and re-deriving the `.tex` from it would discard
hand edits.

`faculty/main.pdf` is a build output and is gitignored. Build with
`cd faculty && latexmk main.tex` (XeLaTeX, selected by `.latexmkrc`).

To answer a question about what the manual says, grep `faculty/sections/` — it is plain
text now, so read it directly rather than opening the PDF.

## Institution-specific facts

These differ from stock Canvas behavior. Do not "correct" them toward the generic Canvas documentation:

- Faculty **cannot create courses**. Courses are provisioned centrally from SIS teaching-load and enrollment data. Faculty customize content and settings only.
- The Canvas Gradebook is a **reference tool**. Final grades are computed and submitted via the institution's official Excel grading sheet.
- **Course Analytics is hidden by default** and must be enabled per course under Settings → Navigation.
- All faculty are enrolled in **Growing with Canvas** (`usjr.instructure.com/courses/106`); this manual is a companion to it, not a replacement.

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

- **XeLaTeX, not pdfLaTeX.** The manual is set in **Cambria Math**, a system-installed
  OpenType font, which only XeLaTeX + `fontspec` can reach. `.latexmkrc` sets
  `$pdf_mode = 5` so plain `latexmk` picks the right engine. Do not switch back to
  pdfLaTeX — the font is the whole point.
- **Cambria Math has only one face.** It ships Regular with no bold and no italic, so
  `\setmainfont` maps `BoldFont`/`ItalicFont`/`BoldItalicFont` onto **Cambria**, whose
  text glyphs are the same design. Do not remove those options: without them XeLaTeX
  synthesises a smeared fake bold, and this manual bolds every Canvas UI name. If you
  change the main font, check the log lists real files for `'bold'` and `'italic'`
  rather than a faked variant.
- **Sizes** live in `preamble.tex` as `\sectionsize`, `\subsectionsize`,
  `\subsubsectionsize` and `\captionsize`: body 12pt, section 20pt bold, subsection
  16pt bold, sub-subheading 14pt bold, figure caption 10pt. All but the section weight
  were read from the original docx style definitions rather than estimated.
- **Otherwise, base packages only.** Beyond `fontspec`, `preamble.tex` uses only
  `graphicx`, `etoolbox` and `hyperref`. That is why headings, captions and page
  geometry are hand-rolled rather than using `titlesec`/`caption`/`geometry`. Do not add
  a package dependency to solve a formatting problem without a strong reason — the local
  MiKTeX here cannot install packages (its package-manager config is broken), so an
  extra dependency will simply fail to build.
- **Long URLs** need the `\UrlBreaks` extension in `preamble.tex` to break at all;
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
- Verify a change with `latexmk main.tex`; the build is currently clean with zero
  undefined references and zero overfull boxes. Keep it that way.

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
- Do not commit `faculty/main.pdf` or `latexmk` artifacts; `.gitignore` covers them.
