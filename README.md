# USJ-R Canvas LMS Manual

User manuals for the **Canvas LMS** deployment at the **University of San Jose–Recoletos (USJ-R)**, hosted at [usjr.instructure.com](https://usjr.instructure.com).

This repository holds the source and released copies of the manuals so revisions are tracked, reviewable, and easy to redistribute each term.

## Manuals

| Manual | Status | Format |
| --- | --- | --- |
| [For Faculty](./For%20Faculty) | Released — 36 pages, 70 figures | `.docx` (source), `.pdf` (distribution) |
| [For Students](./For%20Students) | In progress | — |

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

### For Students

Not yet written. The intended scope is the student-side counterpart: finding courses, submitting assignments, taking quizzes, reading feedback and grades, and using the calendar and Inbox.

## Planned: migration to LaTeX

The faculty manual is currently authored in Word. The plan is to move authoring to **LaTeX**, with the `.docx` retired to a historical copy and the PDF becoming a build artifact.

Motivation: meaningful diffs in review, consistent cross-references and figure numbering (the manual already carries 70 numbered figures), and a reproducible build instead of a manual "Save as PDF" step.

This has not started — the `.docx` remains the source of truth until it does. See [CLAUDE.md](./CLAUDE.md) for the proposed layout and conventions.

## Contributing

- Keep the `.docx` and `.pdf` in step — a content change means re-exporting the PDF in the same commit.
- Screenshots must have student names and other personal data redacted **before** the image is inserted, so the redaction is part of the pixels. Never draw a shape over live text in the PDF.
- Describe *what changed in the manual* in commit messages (e.g. "faculty: document Course Analytics being hidden by default"), not just "update docx".

## Scope and accuracy

Written against Canvas as deployed at USJ-R as of 2026. Canvas ships changes continuously and the institution's configuration may change, so screenshots and menu paths drift. Report anything stale via an issue.

## License

Institutional documentation for USJ-R. All USJ-R names, seals, and branding remain the property of the University of San Jose–Recoletos.
