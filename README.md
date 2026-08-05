# USJ-R Canvas LMS Manual

User manuals for the **Canvas LMS** deployment at the **University of San Jose–Recoletos (USJ-R)**, hosted at [usjr.instructure.com](https://usjr.instructure.com).

This repository holds the source and released copies of the manuals so revisions are tracked, reviewable, and easy to redistribute each term.

## Manuals

| Manual | Status | Source |
| --- | --- | --- |
| [For Faculty](./faculty) | Released — 73 figures | LaTeX (`faculty/`) |
| [For Students](./students) | Draft — text complete, awaiting screenshots | LaTeX (`students/`) |

The faculty manual is authored in **LaTeX** under [`faculty/`](./faculty). The
original Word document and its released PDF are kept in
[`(original) For Faculty/`](./%28original%29%20For%20Faculty) as the record of version 1.0.

### For Faculty — *USJ-R Canvas LMS Simple Manual*

A step-by-step reference for navigating, managing, and optimizing courses in Canvas. It is written as a companion to the **Growing with Canvas** course (`usjr.instructure.com/courses/106`), which all faculty are enrolled in — the manual summarizes the key workflows, the course covers them in depth.

Contents:

1. **Introduction** — purpose, learning objectives
2. **Course Setup and Content Management** — dashboard and Courses tab, course creation flow, publishing, course settings, home page design, modules, uploading content
3. **Online Assessments and Rubrics** — assignments, quizzes, rubrics, SpeedGrader feedback
4. **Gradebook Management and Analytics** — navigating the gradebook, grading and posting policies, late/missing/excused work, import/export, analytics and reports
5. **Student Engagement Tools** — announcements, Conversations/Inbox, calendar and scheduling
6. **Final Reminders** — recommendations, support, document scope

Two institution-specific notes the manual makes clear, since they differ from stock Canvas:

- **Faculty do not create courses.** Courses are provisioned centrally from SIS teaching-load and enrollment data. If a course is missing from the Dashboard, verify the load in SIS first, then contact an LMS administrator.
- **The Canvas Gradebook is a reference tool, not the system of record.** Final grades are computed and submitted through the official institutional Excel grading sheet.

### For Students — *USJ-R Canvas LMS Simple Manual*

The student-side counterpart, authored in LaTeX under [`students/`](./students). It is a companion to the **Passport to Canvas** course (`usjr.instructure.com/courses/107`), which all students are enrolled in, in the same way the faculty manual companions **Growing with Canvas**.

**Status: draft.** The text is complete and builds cleanly at 59 pages; the screenshots have not been captured yet. All 84 figure slots carry a **placeholder** — a framed, numbered, captioned box describing the shot needed — so the document builds and cross-references resolve before any image exists, and nothing renumbers when one is swapped in. See [`students/figures/README.md`](./students/figures/README.md).

**Chapters 2–10 follow the nine modules of Passport to Canvas, in order**, so the manual and the course can be used side by side. Chapters 1 and 11 have no counterpart in the course.

| Chapter | Passport module |
| --- | --- |
| 1. **Introduction** — access, scope, how enrollment works | — |
| 2. **Global Navigation** — dashboard views, course cards, to-dos, all courses, favoriting, contact methods, time zone, notification preferences, personal files, reporting a problem, Canvas Guides | 1 |
| 3. **Communication Tools** — messaging, reading messages, calendars, personal events, Scheduler appointments, announcements, observer pairing codes | 2 |
| 4. **Navigating a Course** — home pages, course stream, syllabus, grades, custom navigation, modules and their locks | 3 |
| 5. **Assignments** — viewing, file upload, text entry, website URL, media, confirming a submission, rubrics, due dates, peer reviews, cloud and group assignments | 4 |
| 6. **Quizzes** — opening, details, locking, time limits, tools, submitting, retaking, results — for both Classic and **New Quizzes** | 5 |
| 7. **Discussions** — settings, index, replying, images, attachments | 6 |
| 8. **Grades and Feedback** — grades, comments, rubric results, annotations, hidden grades, what-if scores, official grades | 7 |
| 9. **Peer Interactions** — groups, group space, Google and O365 collaborations, Conferences (BigBlueButton) | 8 |
| 10. **The Canvas Student App** — install, dashboard, settings, assignments, quizzes, discussions, grades | 9 |
| 11. **Support and Troubleshooting** — missing courses, failed submissions, interrupted quizzes, conference audio, notifications, support routing | — |

Institution-specific notes it makes clear, since they differ from stock Canvas:

- **Students do not self-enroll.** Enrollment flows from SIS registration; a missing course is a registration or publishing matter, not a Canvas fault.
- **The Canvas Total is indicative only.** Official final grades are computed on the institution's Excel grading sheet and released through official channels.

## Building

Requires a TeX distribution (TeX Live, MiKTeX, MacTeX) with the `libertine`
package, which is part of every full installation. **No system fonts need to be
installed** — Linux Libertine is carried by the package itself, so the manuals
build identically on Windows, macOS and Linux.

The document is built with **pdfLaTeX**. `faculty/.latexmkrc` selects the engine,
so no flag is needed:

```sh
cd faculty
latexmk main.tex          # produces main.pdf via pdfLaTeX
latexmk -C                # remove build artifacts
```

`latexmk` is a Perl script. Without Perl installed, run pdfLaTeX directly instead
— three passes, so the table of contents and figure cross-references resolve:

```sh
cd faculty
pdflatex -interaction=nonstopmode main.tex   # repeat 3x
```

The preamble sticks to packages that ship with every distribution, so there is
nothing else to install.

Typography: Linux Libertine throughout, body 12pt, section 20pt bold, subsection
16pt bold, sub-subheading 14pt bold, figure captions 10pt, 1.15 line spacing.

`faculty/main.pdf` is a build output and is not committed.

Layout:

```
shared/
  preamble.tex      page geometry, fonts, caption and heading styles —
                    shared by both manuals via \input{../shared/preamble}
faculty/
  main.tex          document skeleton and \input order
  sections/*.tex    one file per chapter — the prose lives here
  figures/*.png     73 numbered figures, plus the two institutional seals
students/
  main.tex          document skeleton and \input order
  sections/*.tex    eight chapters — the prose lives here
  figures/          screenshots, not yet captured
```

Both manuals share one preamble, so they stay typographically identical and there
is no second copy to keep in sync. Because the `\input` path is relative, **build
from inside `faculty/` or `students/`**, not from the repo root — the `figures/`
paths require the same.

## Contributing

- **Edit the `.tex` files**, not the `.docx`. The Word document is the frozen v1.0 record.
- **Never write a figure number by hand.** Use `\figref{fig:some-label}`, which renders
  as "Fig. 12" and renumbers itself. Figures are numbered by position, so inserting one
  mid-chapter silently shifts every number after it — this is exactly what the move to
  LaTeX was for.
- Screenshots must have student names and other personal data redacted **before** the
  image is inserted, so the redaction is part of the pixels. Never draw a shape over
  live text.
- Describe *what changed in the manual* in commit messages (e.g. "faculty: document
  Course Analytics being hidden by default"), not just "update tex".

## Scope and accuracy

Written against Canvas as deployed at USJ-R as of 2026. Canvas ships changes continuously and the institution's configuration may change, so screenshots and menu paths drift. Report anything stale via an issue.

## License

Institutional documentation for USJ-R. All USJ-R names, seals, and branding remain the property of the University of San Jose–Recoletos.
