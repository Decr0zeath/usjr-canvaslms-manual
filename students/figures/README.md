# Figures — For Students

Screenshots still to be captured. Every place one belongs is marked in
`../sections/*.tex` with a `% FIGURE:` comment describing the shot.

## Capture from a student's view

Take these from a **student** perspective, not a faculty one. Two ways:

- **Student View** — the *Student View* button in a course (faculty Fig. 39).
  Easiest, and it contains no real student data at all. It cannot show a real
  graded submission with feedback, so a few shots need the second method.
- **A real student account** — needed for Grades, submission confirmations, and
  instructor feedback.

## Redaction

This repository is **public**. Student names, ID numbers, email addresses and
grades must be redacted **in the image, before insertion**, so the black bars
are part of the pixels.

Never draw a filled shape over live text in Word or a PDF editor — the text
stays selectable underneath and is trivially recoverable. After building, copy
text out of the PDF over a redacted area and confirm nothing comes with it.

## Reusable from the faculty manual

These views are identical for students, so the existing PNGs can be copied
across from `../../faculty/figures/` rather than recaptured:

| Faculty figure | Use for |
| --- | --- |
| `fig-04-courses-panel-and-all-courses-button.png` | Courses panel, §3.3 |
| `fig-05-all-courses-view-and-starred-courses.png` | All Courses list, §3.3 |
| `fig-72-canvas-inbox.png` | Canvas Inbox, §5.3 |
| `fig-73-canvas-calendar.png` | Calendar, §5.4 |
| `seal-usjr.png`, `seal-scs.png` | Colophon, §8.3 |

Copy them in rather than referencing across directories, so each manual stays
self-contained.

## Naming

`fig-NN-<slug>.png`, numbered in the order they appear. The prefix records
original order and is **not** what determines the printed number — that follows
position in the document. Reference figures with `\figref{fig:label}`, never a
literal number.
