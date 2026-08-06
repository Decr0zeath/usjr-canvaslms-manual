# Sandbox Setup for the Student Orientation

What to create in Canvas before the orientation, and why each piece exists. Every item is
demanded by a specific beat in `demo-run-sheet.md` — nothing is built for its own sake.

Dates are relative to **T**, the orientation date.

**Three courses are imported from existing courses you already have.** That removes most
of the authoring work — but not the grading work. See *What the import does not bring*
below before you plan your evening around it.

---

## 1. Container

- **Sub-account:** `Sandbox — Orientation Demo`, under the root account
- **SIS ID prefix:** `SBX-` on every course, so they are filterable and can never collide
  with a real SIS import

## 2. Accounts

Names are deliberately not plausible as real people — if the People page lands on screen,
nobody should wonder whether they are looking at a real classmate.

| Role | Full name | Login | Email |
| --- | --- | --- | --- |
| Teacher | `Demo Instructor` | `demo.instructor` | `you+demoteacher@gmail.com` |
| Student — **yours on screen** | `Demo Student` | `demo.student01` | `you+demo01@gmail.com` |
| Student — classmate | `Sample Classmate` | `demo.student02` | `you+demo02@gmail.com` |

**The email addresses must be real and deliverable.** The contact-method beat demos adding
*and confirming* an address, and the confirmation link has to arrive. Gmail plus-aliases
all land in one inbox and Canvas treats them as distinct.

Enrol **Demo Student** in the real Passport to Canvas course
(`usjr.instructure.com/courses/107`) so the handoff beat shows the genuine card.

## 3. Courses

Seven. **Three are imports, four are empty shells.**

| # | Name | Code | State | Build |
| --- | --- | --- | --- | --- |
| 1 | Electronic Word Processing (Demo) | `SBX-EWP` | Published, favorited | **Import + grading** |
| 2 | Computer Math Prep (Demo) | `SBX-CMP` | Published, favorited | **Import** |
| 3 | Operating Systems (Demo) | `SBX-OS` | Published, favorited | **Import** |
| 4 | Understanding the Self (Demo) | `SBX-GE101` | Published, favorited | Shell |
| 5 | Purposive Communication (Demo) | `SBX-GE104` | Published, **not favorited** | Shell |
| 6 | Movement Competency Training (Demo) | `SBX-PE101` | Published, **not favorited** | Shell |
| 7 | NSTP 1: Civic Welfare Training (Demo) | `SBX-NSTP101` | **Never published** | Shell |

Four-card Dashboard, three with banners; six-row All Courses list, two unstarred. Which is
what a real load looks like.

Enrol **Demo Student** in all seven, **Sample Classmate** in course 3, **Demo Instructor**
as Teacher in courses 1–3.

Keep the `(Demo)` suffix so nobody mistakes one for a live course.

**Card images** are in `course-banners/` — upload under Settings → Course Details →
Course Card Image. Leave the shells without images; a real Dashboard is a mix.

### Which course carries which beat

| Demo beat | Course |
| --- | --- |
| Dashboard, card images | 1, 2, 3 |
| Star an unfavorited course | 5 or 6 — **shells, nothing needed inside** |
| **Live submission** | **2 — Computer Math Prep** |
| **Grades, comments, rubric, annotation** | **1 — Electronic Word Processing** |
| To-Do list has a real deadline | 3 — Operating Systems |

Electronic Word Processing carrying the feedback beat is a happy accident worth keeping:
marking up a submitted document in DocViewer is exactly what that subject is about, so the
annotation demo lands harder there than anywhere else.

---

## 4. Importing

For each of courses 1–3: **Settings → Import Course Content → Copy a Canvas Course**,
pick the source course, **All content**.

Two things to get right in the import dialog:

- **Tick "Adjust events and due dates."** Shift the dates so they land around **T**.
  Without this, every due date comes across from the original term — the To-Do list will
  be empty, and the assignment you want to submit live may already be past due.
- Import as **Demo Instructor** or as admin, not as the student.

### After each import

- [ ] **Publish the course**
- [ ] Check what came in **unpublished** — modules and assignments often do. Publish the
      ones the demo touches.
- [ ] **Scrub for real data.** This is a recorded screen share, so go looking:
      announcements referencing real students, files containing student work, pages
      naming the previous term or cohort, the original instructor's contact details in
      the syllabus.
- [ ] Verify **logged in as Demo Student**. The teacher's view will not tell you what
      came across as visible.

### What the import does not bring

Course Copy carries content. It does **not** carry any student data:

| Comes across | Does **not** |
| --- | --- |
| Assignments, quizzes, pages | Submissions |
| Modules, files, syllabus | Grades and scores |
| Discussion **topics** | Discussion **replies** |
| Rubrics (the rubric itself) | Rubric **assessments** (a filled-in rubric) |
| | Instructor comments |
| | DocViewer annotations |
| | Quiz attempts |

**So the entire grades-and-feedback beat is still manual.** Submitting as Demo Student,
then grading as Demo Instructor with a rubric, a comment and two annotations, is the same
40 minutes it always was. The import saves you the authoring, not the long pole.

`sandbox-content.md` has the text for exactly that layer.

---

## 5. Per-course setup after import

### Course 1 — Electronic Word Processing (Demo)

**The feedback course. Do this first.**

- [ ] Pick **one** imported assignment with a document submission type — a formatting
      exercise, a letter, a report. This becomes the graded one.
- [ ] Set its due date to **T−21**
- [ ] Submit as Demo Student (file in `sandbox-content.md`)
- [ ] Grade as Demo Instructor: **88/100**, filled rubric, instructor comment, **two
      DocViewer annotations**
- [ ] *Optional:* pick a second assignment, submit as Demo Student, **leave ungraded** —
      this demonstrates "no grade yet" on the same Grades page
- [ ] *Optional:* pick an imported quiz, take it as Demo Student, get one question wrong

### Course 2 — Computer Math Prep (Demo)

**The live submission demo.**

- [ ] Pick **one** imported File Upload assignment
- [ ] Due **T+7**, **allowed attempts 3**, published, **not submitted**
- [ ] Duplicate it, rename `(Practice)`, leave **unpublished** — publish only if the live
      demo goes wrong
- [ ] Put a matching file on the presenting machine's desktop. Name it after the
      assignment; it goes on screen.
- [ ] Confirm nothing else in the course is already submitted by Demo Student

### Course 3 — Operating Systems (Demo)

- [ ] Pick one assignment, due **T+3**, published, **not submitted** — this is what
      populates the Dashboard To-Do list and the Calendar
- [ ] *Optional:* an imported discussion topic — post one reply as Sample Classmate and
      one as Demo Student, so it is not empty

### Courses 4–7 — shells

Create, enrol Demo Student, set state, done. **No content.**

- **4 Understanding the Self** — published, favorited
- **5 Purposive Communication** — published, **not favorited**
- **6 Movement Competency Training** — published, **not favorited**
- **7 NSTP 1** — **never published** (zero work: just don't click Publish)

Courses 5 and 6 are what you star during the demo. A blank shell stars and appears exactly
like a full one.

Course 7 has no demo moment — seeing an unpublished course properly means looking as the
instructor. It costs nothing and buys one honest line while All Courses is on screen:
there is a course you are enrolled in that is not on this page. Log in as Demo Student
beforehand and confirm what it does or does not look like in your instance.

---

## 6. What to deliberately leave undone

Easy to over-prepare and destroy your own demos. On **Demo Student**:

- **Do not add a second contact method** — you add it live
- **Do not touch notification preferences** — leave Canvas defaults
- **Do not favorite courses 5 and 6** — that is the star demo
- **Do not submit Course 2's assignment** — that is the live demo
- **Do not sign in on mobile** if you plan to show the app

## 7. Order of operations

| When | Do |
| --- | --- |
| First | Sub-account, three accounts, seven courses, all enrolments |
| Then | Import courses 1–3, **with date adjustment**. Publish. Scrub. |
| Then | **Course 1: submit, then grade with rubric, comment, annotations** — the long pole |
| Then | Course 2: due date, 3 attempts, practice duplicate, desktop file |
| Then | Course 3: due date. Shells 4–7. Card images. |
| Last | Log in as Demo Student and click the entire run sheet, start to finish |

Two browser profiles side by side — Demo Instructor in one, Demo Student in the other —
is what keeps the grading step from becoming an hour of logging in and out.

## 8. Presenting hygiene

- **Screen-share a clean browser profile** signed in only as Demo Student. Not your
  everyday browser with an admin session one tab over — a stray tab switch on a recorded
  call publishes real student data permanently.
- **Clear or hide the bookmarks bar.**
- **Never masquerade into a real student**, on camera or off.
- **Close the Demo Instructor profile before you present.** The session never needs it.
  Anything teacher-side is answered in words.

## 9. Afterwards

Keep the sub-account. Re-running next term costs an afternoon of regrading rather than a
rebuild, and the accounts stay available for capturing the figures still outstanding in
the student manual — `../students/figures/README.md` notes that Student View cannot
produce the graded-submission and annotation shots, and you will have just built one.

Reset before the next run: unstar courses 5 and 6, delete Course 2's submission, clear
Demo Student's contact methods and notification preferences.
