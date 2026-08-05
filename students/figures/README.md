# Figures — For Students

84 screenshots are still to be captured. Every place one belongs already has a
**figure placeholder** in `../sections/*.tex`: a framed box, numbered and
captioned like a real figure, describing the shot needed.

Because the placeholders are real `figure` environments, the document builds,
numbers its figures, and resolves `\figref` cross-references before any image
exists. Nothing renumbers when you swap one in.

## Replacing a placeholder

Find the placeholder in the section file:

```latex
\figplaceholder{fig:global-navigation-menu}{Global Navigation Menu}{The global
  navigation menu expanded, with Account, Dashboard, Courses, Calendar, Inbox,
  History and Help visible.}
```

Drop the image in this folder and swap the macro for the usual environment,
keeping **the same label and the same caption**:

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.85\linewidth]{figures/fig-01-global-navigation-menu.png}
  \caption{Global Navigation Menu}
  \label{fig:global-navigation-menu}
\end{figure}
```

The third argument — the description of the shot — is drafting scaffolding and
is simply dropped.

Once every placeholder is gone, delete the `\figplaceholder` definition and the
`\extrafloats` line from `students/main.tex`.

## Capture from a student's view

Take these from a **student** perspective, not a faculty one. Two ways:

- **Student View** — the *Student View* button in a course (faculty Fig. 39).
  Easiest, and it contains no real student data at all. It cannot show a real
  graded submission with feedback, so a few shots need the second method.
- **A real student account** — needed for Grades, submission confirmations,
  instructor annotations, and the mobile app chapter.

## Redaction

This repository is **public**. Student names, ID numbers, email addresses and
grades must be redacted **in the image, before insertion**, so the black bars
are part of the pixels.

Never draw a filled shape over live text in Word or a PDF editor — the text
stays selectable underneath and is trivially recoverable. After building, copy
text out of the PDF over a redacted area and confirm nothing comes with it.

Placeholders whose description ends "Redact any personal data before insertion"
are the ones where this is most likely to bite.

## Reusable from the faculty manual

These views are identical for students, so the existing PNGs can be copied
across from `../../faculty/figures/` rather than recaptured:

| Faculty figure | Use for |
| --- | --- |
| `fig-04-courses-panel-and-all-courses-button.png` | Courses panel, §2.7 |
| `fig-05-all-courses-view-and-starred-courses.png` | All Courses list, §2.7 |
| `fig-72-canvas-inbox.png` | Canvas Inbox, §3.3 |
| `fig-73-canvas-calendar.png` | Calendar, §3.4 |
| `seal-usjr.png`, `seal-scs.png` | Colophon, §11.10 |

Copy them in rather than referencing across directories, so each manual stays
self-contained.

## Naming

`fig-NN-<slug>.png`, numbered in the order they appear. The prefix records
original order and is **not** what determines the printed number — that follows
position in the document. Reference figures with `\figref{fig:label}`, never a
literal number.
