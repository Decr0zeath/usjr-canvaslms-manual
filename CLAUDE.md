# CLAUDE.md

Guidance for Claude Code working in this repository.

## What this is

A **documentation repository**, not a software project. There is no build, no test suite, and no application code. It holds end-user manuals for the Canvas LMS deployment at the University of San Jose–Recoletos (`usjr.instructure.com`).

Do not scaffold package manifests, CI, linters, or test harnesses here. Nothing needs them.

## Layout

```
For Faculty/    USJ-R Canvas LMS - Simple Manual.docx   <- source of truth
                USJ-R Canvas LMS - Simple Manual.pdf    <- exported for distribution
For Students/   (in progress — empty)
```

## Source of truth

The `.docx` is authoritative; the `.pdf` is an export of it. They must be committed together — a PDF that lags the docx is the main failure mode in a repo like this.

Both are binary, so `git diff` says nothing useful. To inspect content, read the PDF with the Read tool (it takes a `pages` range) rather than trying to diff. To answer a question about what the manual says, read the relevant pages — do not infer from filenames or from this file's summary.

Chapter-to-page map for the faculty manual (36 pages): §1 Introduction p2 · §2 Course Setup p3–21 · §3 Assessments and Rubrics p22–28 · §4 Gradebook and Analytics p29–33 · §5 Engagement Tools p34–35 · §6 Final Reminders p36.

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
- Every figure is numbered and captioned `Fig. N. Caption` and is referenced from the body text as `(Fig. N)` before it appears. Inserting a figure mid-document renumbers everything after it — check the cross-references.
- Bold is used sparingly for genuine warnings and institutional policy, not for emphasis in general.

## Screenshots and privacy

This repository is **public**. Screenshots come from live faculty accounts with real enrollments.

Student names and other personal data must be redacted **in the image, before insertion**, so the black bars are baked into the pixels. The existing figures (e.g. Figs. 61, 69) do this correctly. Never redact by drawing a filled shape over live text in Word or a PDF editor — the text remains selectable underneath and is trivially recoverable.

Before committing any new figure, confirm the redaction survives being copied out of the PDF.

## Planned LaTeX migration

The user intends to move authoring from Word to LaTeX. **This has not started.** Until it does, edit the `.docx`; do not treat the repo as if it were already a TeX project.

When it does start, the intended shape:

```
faculty/main.tex, sections/*.tex, figures/*.png
students/main.tex, ...
```

with `latexmk -pdf` producing the PDF, LaTeX `\label`/`\ref` replacing manual figure numbering, and the `.docx` moved to an `archive/` directory rather than deleted. `.gitignore` already covers LaTeX build artifacts.

Do not begin this migration unless asked — it is a decision the user is still weighing, and a half-migrated manual is worse than either endpoint.

## Committing

- Describe the documentation change, not the file operation: `faculty: document Course Analytics hidden by default`, not `update docx`.
- Never commit a content change to the `.docx` without the re-exported `.pdf` alongside it.
