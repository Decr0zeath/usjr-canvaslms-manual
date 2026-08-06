# Student Orientation Slides

Deck for the **online** student Canvas orientation: a ~90-minute session, one of two
speakers in a 4-hour block (the other covers SIS).

```
build_deck.py                          source of truth for the slides
USJR-Canvas-Student-Orientation.pptx   build output
demo-run-sheet.md                      talk guide for running it as a live demo
sandbox-setup.md                       the demo accounts and courses to build first
sandbox-content.md                     copy-paste text for the three content courses
course-banners/                        card images for three of the sandbox courses
figures/                               screenshots, once captured
```

**If you are presenting live rather than from slides, use `demo-run-sheet.md`.** It walks
the same ground as one continuous browsing session, with click paths and timings. The
deck then serves as the written version to post in Passport afterwards.

**Start with `sandbox-setup.md`.** The deck demos graded work, instructor feedback and
annotations, none of which can be produced during the session — the sandbox has to be
built roughly a week ahead.

## Building

```sh
cd student-slides
python build_deck.py
```

Needs `python-pptx` (`pip install python-pptx`). Output is 28 slides, 16:9,
every slide carrying speaker notes.

**`build_deck.py` is the source; the `.pptx` is a build output.** Editing the deck in
PowerPoint works, but the next build overwrites it — same relationship as
`faculty/main.tex` to `faculty/main.pdf`. Put lasting changes in the script.

The one exception is inserting screenshots (below), which is far easier in PowerPoint.
Once you start doing that, either stop rebuilding or keep the script in step by hand.

## What the deck is scoped to

The session is a **launcher for Passport to Canvas**, not a course on Canvas. The
course teaches the nine modules interactively and every student is already enrolled;
the manual companions it. So the deck deliberately covers only what a student cannot
discover by clicking:

- settings that are invisible until they have already cost something (notifications)
- rules specific to USJ-R (SIS enrollment, Canvas grades vs. official grades)
- the one workflow with consequences (submitting, and confirming the submission)

Chapters 3, 4, 6, 7 and 9 of the student manual are **not** in the deck, nor are
chapter 2's cosmetics, chapter 5 beyond file upload, or chapter 8 beyond "where grades
appear". That is intentional, not an omission to fix. The single exception is a
60-second warning about interrupted quizzes, which is in because the panic reaction
causes real damage.

Blocks are ordered by criticality, so if the SIS speaker overruns you cut from the
back and still keep the essentials. If you fall behind inside the session, take the
time out of block 4 — never out of block 2.

## Structure

| Slides | Block | Min |
| --- | --- | --- |
| 1–5 | Opening: framing, agenda, how to get help, pre-work check | 5 |
| 6–10 | Block 1 — how courses get here, login, missing courses, official grades | 10 |
| 11–16 | Block 2 — contact methods, notifications, favoriting, checkpoint, break | 25 |
| 17–22 | Block 3 — opening, submitting, **confirming**, grades, quiz warning | 20 |
| 23–27 | Block 4 — Passport, the nine modules, help routing, recap | 10 |
| 28 | Questions | 15 |

Slide 13 (notification preferences) and slide 20 (confirming a submission) are the two
that most repay slowing down for.

## The TODOs

Nine bracketed `[TODO: ...]` markers need filling before the session. Grep for them:

```sh
grep -n "TODO" build_deck.py
```

- presenter name, office, date (title slide)
- chat moderator and breakout-room host names (slide 4) — the session depends on these
  being real, named people
- the date the pre-session login email went out (slide 5)
- the time you return from the break (slide 16)
- the Passport completion deadline (slides 24, 27) — set a real one
- **the official student support contact** (slide 26)

That last one is also open in the manual at
`students/sections/11-support-and-troubleshooting.tex:99`. Confirm it once and use the
same answer in both, and set the same address in Admin → Settings → Help Menu Options
so *Report a Problem* routes somewhere real.

## Screenshots

11 slides carry a dashed **SCREENSHOT NEEDED** box describing the shot, mirroring the
`\figplaceholder` convention in `students/main.tex`. To fill one, delete the box in
PowerPoint and drop the image into the same area.

Most of these overlap with placeholders already in the student manual, so capture once
and use in both. `../students/figures/README.md` has the full list and the naming
convention; five views can be copied straight from `../faculty/figures/` rather than
recaptured.

**Capture from a student's view, not a faculty one.** Course *Student View* covers most
of it and contains no real student data at all. Grades, submission confirmations and
annotations need a real student account.

### Redaction

This repository is public, and the session is recorded.

Student names, ID numbers, email addresses and grades must be redacted **in the image,
before insertion**, so the bars are part of the pixels. Never draw a filled shape over
live text in PowerPoint — the text stays selectable underneath and is trivially
recoverable by anyone who opens the file. Slides 7, 12 and 21 are where this is most
likely to bite.

The same rule governs the live session: present from a **dedicated test student
account**, never your admin account and never by masquerading into a real student.
Masquerading on a recorded screen share publishes that student's data permanently.

## Design

Constants live at the top of `build_deck.py`.

- `ACCENT` is the institutional colour, currently a deep green. **Verify it against
  USJ-R brand guidelines** — it is a guess, and every slide reads from that one
  constant, so correcting it is a one-line change.
- `ALERT` (rust) is reserved for the four slides where getting it wrong has
  consequences: the screen-share rule, the wrong login domain, confirming a submission,
  and the quiz warning. Keeping it scarce is what makes it work.
- Titles are Cambria, to sit alongside the manual's Linux Libertine; body text is
  Segoe UI, because serifs smear under video-call compression and this deck is
  delivered over a screen share. Both ship with Office on Windows, so there is no font
  dependency to install.

The manual's ASCII-only rule is a pdfLaTeX constraint and does not apply here — the
deck is XML and uses real typographic characters.

## Running it online

Practical notes that the deck assumes:

- **Do not deliver the session inside Canvas.** Students who cannot log in cannot
  attend. Send the joining link outside Canvas, to the SIS-of-record address.
- **Login and app install are pre-work**, sent 3–5 days ahead with a confirmation form.
  Slide 5 only recaps them. Doing logins live burns the session's scarcest resource on
  the students you cannot see.
- **Staff a chat moderator and a help breakout room.** You cannot present and read chat
  at once, and there is no online equivalent of walking over to a stuck student.
- **Use the poll checkpoints.** They are the only visibility you have into whether the
  room is keeping up.
- **Record it.** The manual's 84 screenshots are still outstanding; a clean screen-share
  recording is a genuine stopgap. Chapter it by topic and link it from Passport.
- **Ask to speak first.** Block 2 is hands-on configuration work, and a cohort two hours
  into a video call will not do it.
- **Queue a pre-recorded fallback for block 3.** If Canvas is slow, switch to video
  rather than narrating a loading spinner to the whole cohort.
