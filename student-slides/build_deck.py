#!/usr/bin/env python3
"""Build the student Canvas orientation deck.

Source of truth for the slides is this file; the .pptx is a build output, the
same way faculty/main.pdf is a build output of the LaTeX source. Edit the
CONTENT section below and re-run rather than editing the .pptx by hand, or the
next build will overwrite the change.

    python build_deck.py

Requires python-pptx (`pip install python-pptx`).

Every screenshot is a dashed placeholder box, mirroring the \\figplaceholder
convention in students/main.tex. See README.md for how to swap one for a real
image.
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

OUT = Path(__file__).parent / "USJR-Canvas-Student-Orientation.pptx"

# --- Design constants -------------------------------------------------------
# ACCENT is the institutional colour. Verify it against USJ-R brand guidelines
# and change it here only -- every slide reads from this one constant.
ACCENT = RGBColor(0x1B, 0x5E, 0x3A)   # deep green
ALERT = RGBColor(0xA8, 0x3A, 0x1E)    # reserved for the three "this bites" slides
INK = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x70, 0x70, 0x70)
PAPER = RGBColor(0xFF, 0xFF, 0xFF)
WASH = RGBColor(0xF4, 0xF5, 0xF3)

# Titles in Cambria to sit alongside the manual's Linux Libertine; body in
# Segoe UI because serifs smear under video-call compression, and this deck is
# delivered over a screen share.
FONT_TITLE = "Cambria"
FONT_BODY = "Segoe UI"

W, H = Inches(13.333), Inches(7.5)
MARGIN = Inches(0.75)
BODY_W = W - 2 * MARGIN


def _txbox(slide, x, y, w, h):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return tf


def _style(run, size, bold=False, color=INK, font=FONT_BODY, italic=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = font


def _blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


def _footer(slide, block, number):
    tf = _txbox(slide, MARGIN, H - Inches(0.62), BODY_W, Inches(0.3))
    p = tf.paragraphs[0]
    _style(p.add_run(), 11)
    p.runs[0].text = block
    p.runs[0].font.color.rgb = MUTED
    p2 = tf.add_paragraph()
    r = p2.add_run()
    r.text = ""
    n = _txbox(slide, W - MARGIN - Inches(1.0), H - Inches(0.62), Inches(1.0), Inches(0.3))
    np_ = n.paragraphs[0]
    np_.alignment = PP_ALIGN.RIGHT
    nr = np_.add_run()
    nr.text = str(number)
    _style(nr, 11, color=MUTED)


def _title(slide, text, color=ACCENT, kicker=None):
    y = Inches(0.55)
    if kicker:
        tf = _txbox(slide, MARGIN, y, BODY_W, Inches(0.3))
        r = tf.paragraphs[0].add_run()
        r.text = kicker.upper()
        _style(r, 12, bold=True, color=MUTED)
        r.font.name = FONT_BODY
        y = Inches(0.95)
    tf = _txbox(slide, MARGIN, y, BODY_W, Inches(0.9))
    r = tf.paragraphs[0].add_run()
    r.text = text
    _style(r, 34, bold=True, color=color, font=FONT_TITLE)
    rule = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, MARGIN, y + Inches(0.92), Inches(1.5), Pt(3)
    )
    rule.fill.solid()
    rule.fill.fore_color.rgb = color
    rule.line.fill.background()
    rule.shadow.inherit = False
    return y + Inches(1.25)


def _bullets(slide, items, x, y, w, size=19, gap=10):
    """items: list of (text, level, bold) or plain strings."""
    tf = _txbox(slide, x, y, w, H - y - Inches(0.9))
    first = True
    for item in items:
        text, level, bold = (item if isinstance(item, tuple) else (item, 0, False))
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(gap)
        p.level = level
        if text == "":
            continue
        marker = "" if level == 0 else "- "
        if level == 0:
            dot = p.add_run()
            dot.text = "•  "
            _style(dot, size, color=ACCENT, bold=True)
        else:
            ind = p.add_run()
            ind.text = "      " + marker
            _style(ind, size - 2, color=MUTED)
        r = p.add_run()
        r.text = text
        _style(r, size if level == 0 else size - 2, bold=bold,
               color=INK if level == 0 else MUTED)
    return tf


def _placeholder(slide, x, y, w, h, description):
    """A dashed box standing in for a screenshot not yet captured."""
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    box.fill.solid()
    box.fill.fore_color.rgb = WASH
    box.line.color.rgb = MUTED
    box.line.width = Pt(1.25)
    box.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    box.shadow.inherit = False

    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.3)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "SCREENSHOT NEEDED"
    _style(r, 13, bold=True, color=MUTED)
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(8)
    r2 = p2.add_run()
    r2.text = description
    _style(r2, 12, color=MUTED, italic=True)
    return box


def _band(slide, color):
    b = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    b.fill.solid()
    b.fill.fore_color.rgb = color
    b.line.fill.background()
    b.shadow.inherit = False
    return b


# --- Slide builders ---------------------------------------------------------

def slide_title(prs, n):
    s = _blank(prs)
    _band(s, ACCENT)
    tf = _txbox(s, MARGIN, Inches(2.3), BODY_W, Inches(1.0))
    r = tf.paragraphs[0].add_run()
    r.text = "UNIVERSITY OF SAN JOSE–RECOLETOS"
    _style(r, 14, bold=True, color=PAPER)

    tf = _txbox(s, MARGIN, Inches(2.85), BODY_W, Inches(1.6))
    r = tf.paragraphs[0].add_run()
    r.text = "Getting Started with Canvas"
    _style(r, 52, bold=True, color=PAPER, font=FONT_TITLE)

    tf = _txbox(s, MARGIN, Inches(4.4), BODY_W, Inches(0.6))
    r = tf.paragraphs[0].add_run()
    r.text = "Student Orientation  ·  Online Session  ·  90 minutes"
    _style(r, 20, color=RGBColor(0xD8, 0xE6, 0xDC))

    tf = _txbox(s, MARGIN, Inches(6.3), BODY_W, Inches(0.4))
    r = tf.paragraphs[0].add_run()
    r.text = "[TODO: presenter name, office, and date]"
    _style(r, 13, italic=True, color=RGBColor(0xB9, 0xD0, 0xC0))
    _notes(s, """
Hold this slide while people join. Say the two things that matter before you
start: the session is being recorded, and the recording plus these slides will
be posted in Passport to Canvas afterwards -- so nobody has to frantically take
notes.
""")
    return s


def slide_divider(prs, n, block, title, minutes, gist):
    s = _blank(prs)
    _band(s, WASH)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.25), H)
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()
    bar.shadow.inherit = False

    tf = _txbox(s, Inches(1.2), Inches(2.7), BODY_W, Inches(0.4))
    r = tf.paragraphs[0].add_run()
    r.text = f"{block}   ·   {minutes} MINUTES"
    _style(r, 13, bold=True, color=ACCENT)

    tf = _txbox(s, Inches(1.2), Inches(3.2), Inches(10.5), Inches(1.2))
    r = tf.paragraphs[0].add_run()
    r.text = title
    _style(r, 40, bold=True, color=INK, font=FONT_TITLE)

    tf = _txbox(s, Inches(1.2), Inches(4.5), Inches(9.5), Inches(0.8))
    r = tf.paragraphs[0].add_run()
    r.text = gist
    _style(r, 18, color=MUTED, italic=True)
    _notes(s, f"Section marker. {gist}")
    return s


def slide_bullets(prs, n, block, title, items, notes, kicker=None, color=ACCENT):
    s = _blank(prs)
    y = _title(s, title, color=color, kicker=kicker)
    _bullets(s, items, MARGIN, y, BODY_W)
    _footer(s, block, n)
    _notes(s, notes)
    return s


def slide_figure(prs, n, block, title, items, shot, notes, kicker=None, color=ACCENT):
    s = _blank(prs)
    y = _title(s, title, color=color, kicker=kicker)
    _bullets(s, items, MARGIN, y, Inches(5.6), size=18)
    _placeholder(s, Inches(7.1), y, Inches(5.5), Inches(4.1), shot)
    _footer(s, block, n)
    _notes(s, notes)
    return s


def slide_statement(prs, n, block, big, sub, notes, color=ALERT):
    s = _blank(prs)
    _band(s, WASH)
    tf = _txbox(s, MARGIN, Inches(2.4), BODY_W, Inches(2.0))
    r = tf.paragraphs[0].add_run()
    r.text = big
    _style(r, 40, bold=True, color=color, font=FONT_TITLE)
    tf = _txbox(s, MARGIN, Inches(4.5), Inches(10.0), Inches(1.5))
    r = tf.paragraphs[0].add_run()
    r.text = sub
    _style(r, 20, color=INK)
    _footer(s, block, n)
    _notes(s, notes)
    return s


# --- CONTENT ----------------------------------------------------------------

def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    n = [0]

    def num():
        n[0] += 1
        return n[0]

    slide_title(prs, num())

    B0 = "Opening"
    slide_bullets(
        prs, num(), B0, "What this session is",
        [
            ("This is not a course on Canvas. It is a 90-minute head start.", 0, True),
            "Passport to Canvas is the actual course, and every one of you is already enrolled in it.",
            ("Today we cover only the things you cannot discover by clicking around:", 0, False),
            ("the settings that are invisible until they have already cost you something", 1, False),
            ("the rules about enrollment and grades that are specific to USJ-R", 1, False),
            ("the one workflow -- submitting -- where a mistake has consequences", 1, False),
            "Everything else is in Passport to Canvas and in the student manual.",
        ],
        """
Set expectations in the first two minutes. Students who think this is
comprehensive will not go do Passport, which is the opposite of what you want.
Say plainly: "I am deliberately skipping most of Canvas today."
""",
    )

    slide_bullets(
        prs, num(), B0, "Agenda",
        [
            ("1.  How your courses actually get here  --  10 min", 0, True),
            ("2.  Three settings to change right now  --  20 min", 0, True),
            ("      Break  --  5 min", 0, False),
            ("3.  Submitting your first assignment  --  20 min", 0, True),
            ("4.  Where to go next, and where to get help  --  10 min", 0, True),
            ("      Questions  --  15 min", 0, False),
            "",
            ("Block 2 is the one to stay awake for. It is the part that prevents "
             "problems later in the semester.", 0, False),
        ],
        """
Flag the break explicitly -- people online need to know when they can step away,
otherwise they step away during block 2.
""",
    )

    slide_bullets(
        prs, num(), B0, "How to get help during this call",
        [
            ("Type questions in the chat at any time.", 0, True),
            ("[TODO: name] is watching chat and will answer or flag them for me.", 1, False),
            ("If you get stuck on a step, join the help breakout room.", 0, True),
            ("[TODO: name] is in there. You will not miss anything -- the recording covers it.", 1, False),
            "",
            ("Do not share your screen in the main room.", 0, True),
            ("Your grades, messages and personal details would be visible to everyone "
             "here, and to anyone who watches the recording later. Share only in the "
             "breakout room.", 1, False),
        ],
        """
Say the screen-share rule out loud even though it is on the slide. Someone will
try it otherwise. If it happens, stop their share immediately -- and remember
the recording will need editing.

Name the moderator and the breakout host. "Ask in chat" fails when students do
not believe anyone is reading it.
""",
        color=ALERT,
    )

    slide_bullets(
        prs, num(), B0, "Before we start: two things you should have done",
        [
            ("Logged in at usjr.instructure.com", 0, True),
            ("This was in the email sent [TODO: date]. React with a check if you got in.", 1, False),
            ("Installed the Canvas Student app on your phone", 0, True),
            ("React with a check if it is installed and signed in.", 1, False),
            "",
            ("Could not do either one?", 0, True),
            ("Put your name and student number in the chat now. We will handle it in "
             "the breakout room -- we are not going to hold up the session for it.", 1, False),
        ],
        """
Run both polls and actually read the numbers aloud. If login is below ~85%, you
have an SIS sync problem, not a student problem -- note it and escalate after
the session.

Do not troubleshoot individuals here. Route them to the breakout room. This is
the discipline that keeps you on time.
""",
    )

    # ---- Block 1
    B1 = "Block 1  ·  How Canvas works here"
    slide_divider(prs, num(), "BLOCK 1", "How your courses actually get here", 10,
                  "Three things that are specific to USJ-R and that you cannot work out by clicking.")

    slide_figure(
        prs, num(), B1, "You do not enroll yourself",
        [
            ("Your Canvas account and your course list are both generated from "
             "official registration data in the Student Information System.", 0, True),
            "A course appears in Canvas because the registration behind it exists -- not the other way around.",
            "You cannot add a course in Canvas. There is no button for it, and asking for one will not help.",
            ("This is why a missing course is almost never a Canvas problem.", 0, True),
        ],
        "The student Dashboard with several course cards visible. Redact any personal data before insertion.",
        """
This is the single most useful idea in the session. Everything in the next slide
follows from it.

Connect it to the SIS talk they just heard (or are about to): the SIS is
upstream, Canvas is downstream.
""",
    )

    slide_figure(
        prs, num(), B1, "Log in at the right place",
        [
            ("usjr.instructure.com", 0, True),
            "Use your institutional credentials -- the same ones you use for other university systems.",
            "",
            ("canvas.instructure.com is a different system.", 0, True),
            ("A free personal account made there is not connected to the university "
             "and will never contain your USJ-R courses. If you made one, abandon it.", 1, False),
            "",
            "Use a current version of Chrome, Firefox, Edge or Safari.",
        ],
        "The login page at usjr.instructure.com, showing the institutional sign-in.",
        """
Every semester a handful of students sign up at canvas.instructure.com, see an
empty dashboard, and conclude Canvas is broken. Sixty seconds here saves a dozen
support tickets.
""",
        color=ALERT,
    )

    slide_figure(
        prs, num(), B1, "\"A course is missing\"",
        [
            ("Work through these in order -- most likely first:", 0, True),
            ("1.  It is not favorited. It exists, it is just not on your Dashboard. "
             "You can fix this yourself -- see block 2.", 1, False),
            ("2.  Your instructor has not published it yet. Wait, or ask them.", 1, False),
            ("3.  It is in a future term and has not opened yet.", 1, False),
            ("4.  Your enrollment has not synced to Canvas yet. Give it time.", 1, False),
            ("5.  It is not on your official load. This is a registration matter, "
             "not a Canvas one.", 1, False),
            "",
            ("Only number 1 is something you can fix. For 2 ask your instructor; "
             "for 3-5 talk to the registrar.", 0, True),
        ],
        "Courses > All Courses, showing the full course list with the star column.",
        """
Emphasise the ordering. Students jump straight to "the system is broken" when
the answer is usually a missing star.

Tell them where each one goes: instructor for publishing, registrar for
registration. Sending everything to LMS support is the default failure mode.
""",
    )

    slide_statement(
        prs, num(), B1,
        "Canvas grades are not your official grades.",
        "The Canvas Gradebook is a reference tool. Your official grades are computed "
        "and submitted through the university's official grading sheet. What you see "
        "in Canvas can be incomplete, ungraded, or weighted differently -- treat it as "
        "a progress indicator, never as your final standing.",
        """
Say this in the session, not just in the manual, or you will field it all
semester -- usually in week 15 when it is too late to matter.

Pre-empt the follow-up: "so is Canvas wrong?" No -- it is accurate about what
your instructor entered. It is just not the official record.
""",
    )

    # ---- Block 2
    B2 = "Block 2  ·  Set these up now"
    slide_divider(prs, num(), "BLOCK 2", "Three settings to change right now", 20,
                  "Do these with me. This is the part of the session that pays for itself.")

    slide_figure(
        prs, num(), B2, "Step 1  ·  Add a contact method",
        [
            ("Account > Settings > Ways to Contact", 0, True),
            "Your institutional email is already there.",
            "Add a second email you actually check daily, and confirm it from the confirmation message Canvas sends.",
            "",
            ("An unconfirmed address receives nothing.", 0, True),
            ("This is the most common reason notifications silently fail.", 1, False),
        ],
        "Account > Settings showing the Ways to Contact panel. Redact the email addresses before insertion.",
        """
Do this one live on your test student account, slowly. It is the prerequisite
for step 2 -- notification preferences are meaningless without a confirmed
contact method.

Poll checkpoint at the end: "react when your second address is confirmed."
""",
    )

    slide_figure(
        prs, num(), B2, "Step 2  ·  Set notification preferences",
        [
            ("Account > Notifications", 0, True),
            "Canvas defaults are not sensible for everyone. Set them once, now.",
            "",
            ("Notify immediately:", 0, True),
            ("Announcements, Due Date changes, Grading, Conversation Messages", 1, False),
            ("Daily summary:", 0, True),
            ("Course Content, Discussions", 1, False),
            ("Turn off:", 0, True),
            ("anything you know you will ignore -- noise trains you to ignore all of it", 1, False),
        ],
        "The Account > Notifications page with the frequency controls visible.",
        """
This is the highest-value slide in the deck. Slow down.

The recommended settings are a starting point, not policy -- say so. The point
is that they choose deliberately rather than inherit defaults.

Longest poll checkpoint here. Expect this step to take the most time, and
protect it if you are running behind: cut from block 4, not from here.
""",
    )

    slide_figure(
        prs, num(), B2, "Step 3  ·  Favorite your courses",
        [
            ("Courses > All Courses, then click the star next to each course.", 0, True),
            "Starred courses appear on your Dashboard. Unstarred ones do not -- but they still exist and you are still enrolled.",
            "",
            ("Star every course on your load today.", 0, True),
            ("This is the fix for the most common \"my course is missing\" case, and "
             "it takes ten seconds.", 1, False),
            "",
            "Courses from past terms can be left unstarred to keep the Dashboard clean.",
        ],
        "The All Courses list with several courses starred as favorites.",
        """
Have them do it right now for their whole load. This single action closes the
most common support ticket you will otherwise receive in week 1.

Poll checkpoint: "react when all your courses are starred."
""",
    )

    slide_bullets(
        prs, num(), B2, "Checkpoint",
        [
            ("Before the break -- react in the meeting if you have done all three:", 0, True),
            "",
            ("A second contact method, added and confirmed", 1, False),
            ("Notification preferences, set deliberately", 1, False),
            ("Every course on your load, starred", 1, False),
            "",
            ("Not there yet? Join the breakout room during the break and we will "
             "finish it with you.", 0, True),
        ],
        """
Read the completion rate aloud. If it is under about 70%, spend three more
minutes here and take it out of block 4 -- these three settings matter more than
the Passport walkthrough.

Then call the break clearly: "back at [time]."
""",
    )

    slide_statement(
        prs, num(), B2,
        "Five minute break.",
        "Back at [TODO: time]. The help breakout room is open now if you did not "
        "finish the three settings.",
        """
Actually take it, and actually come back on time. Online sessions lose people
permanently at a break that overruns.
""",
        color=ACCENT,
    )

    # ---- Block 3
    B3 = "Block 3  ·  Submitting work"
    slide_divider(prs, num(), "BLOCK 3", "Submitting your first assignment", 20,
                  "The one workflow where getting it wrong has real consequences.")

    slide_figure(
        prs, num(), B3, "Opening an assignment",
        [
            ("Find assignments through the course's Modules page, the Assignments "
             "page, your Dashboard To-Do list, or the Calendar.", 0, True),
            "The assignment page shows the instructions, the due date, the points, and how you are expected to submit.",
            "",
            ("Read the submission type before you start.", 0, True),
            ("A file upload assignment will not accept typed text, and an assignment "
             "restricted to PDF will reject a .docx.", 1, False),
        ],
        "An assignment page showing instructions, due date, points, and the Start Assignment button.",
        """
Demo on your test student account. If Canvas is slow, switch to the pre-recorded
fallback rather than narrating a loading spinner to the whole cohort.
""",
    )

    slide_figure(
        prs, num(), B3, "Submitting a file",
        [
            ("Click Start Assignment, choose the File Upload tab, then Choose File.", 0, True),
            "Select your file, then click Submit Assignment. The upload is not the submission -- the Submit button is.",
            "",
            ("Watch for:", 0, True),
            ("file type restrictions listed on the assignment page", 1, False),
            ("large files on a slow connection -- start early, not at 11:58pm", 1, False),
            "",
            "Canvas also supports text entry, a website URL, and media recordings. Same pattern, different tab.",
        ],
        "The file upload submission panel with a file selected and the Submit Assignment button visible.",
        """
Hammer the "upload is not submission" point -- students walk away after choosing
the file and believe they have submitted.

Mention the other submission types in one sentence and move on. They are
self-evident once you have seen one.
""",
    )

    slide_figure(
        prs, num(), B3, "Confirm it actually submitted",
        [
            ("After submitting, check the right sidebar for the Submitted heading "
             "and the date and time.", 0, True),
            "You will also receive a submission confirmation notification -- another reason step 2 mattered.",
            "",
            ("If you cannot see a submission timestamp, you have not submitted.", 0, True),
            ("\"I submitted it\" and \"I uploaded a file\" are different claims, and "
             "only one of them leaves a record your instructor can see.", 1, False),
            "",
            "You can resubmit before the due date if resubmissions are allowed.",
        ],
        "The submission confirmation in the assignment sidebar, showing Submitted with a timestamp.",
        """
The most important slide in block 3. Tell them to make checking the timestamp a
habit, every single time.

This is also your answer, all semester, to disputes about whether something was
handed in.
""",
        color=ALERT,
    )

    slide_figure(
        prs, num(), B3, "Where grades and feedback appear",
        [
            ("Grades in the course navigation shows scores for that course. "
             "Grades in the global menu shows all courses at once.", 0, True),
            "Feedback is not only the number. Look for instructor comments, rubric results, and annotations left directly on your submitted file.",
            "",
            ("A missing grade usually means it is simply not graded yet, or your "
             "instructor is holding grades until everyone has submitted.", 0, True),
            "",
            "And remember -- this is not your official grade.",
        ],
        "The student Grades page for a course. Redact names, scores and any personal data before insertion.",
        """
Point out that students routinely miss the comments and annotations entirely and
see only the score -- which means they miss the actual teaching.

Close the loop back to the official-grades slide.
""",
    )

    slide_bullets(
        prs, num(), B3, "One warning about quizzes",
        [
            ("We are not covering quizzes today -- Passport to Canvas does, and "
             "nothing is due this week.", 0, True),
            "",
            ("But if a quiz is ever interrupted -- your connection drops, the page "
             "freezes, your laptop dies:", 0, True),
            "",
            ("Contact your instructor immediately.", 1, True),
            ("Do not refresh repeatedly, and do not keep starting new attempts. "
             "You can burn through your allowed attempts and make the situation "
             "much worse.", 1, False),
            "",
            "Your instructor can see the log of what happened, and can usually help -- if you tell them promptly.",
        ],
        """
Sixty seconds, no more. This is the one piece of quiz content worth pre-empting
because the panic reaction genuinely causes damage.
""",
        color=ALERT,
    )

    # ---- Block 4
    B4 = "Block 4  ·  What next"
    slide_divider(prs, num(), "BLOCK 4", "Where to go next", 10,
                  "The part where you actually learn Canvas properly.")

    slide_figure(
        prs, num(), B4, "Passport to Canvas",
        [
            ("usjr.instructure.com/courses/107", 0, True),
            "You are already enrolled. If you do not see it on your Dashboard, star it -- Courses > All Courses.",
            "",
            ("Nine modules, hands-on, with practice activities. This is where you "
             "actually learn Canvas -- today was only the head start.", 0, True),
            "",
            ("Complete it by [TODO: deadline].", 0, True),
        ],
        "The Passport to Canvas course card as it appears on the student Dashboard.",
        """
Give a real deadline. "At your own pace" means never.

If you can, show the course card on screen and walk them to it -- the click path
matters more than the URL.
""",
    )

    slide_bullets(
        prs, num(), B4, "The nine modules",
        [
            ("1.  Global navigation and account setup", 1, False),
            ("2.  Communication tools", 1, False),
            ("3.  Navigating a course", 1, False),
            ("4.  Assignments", 1, False),
            ("5.  Quizzes", 1, False),
            ("6.  Discussions", 1, False),
            ("7.  Grades and feedback", 1, False),
            ("8.  Working with classmates", 1, False),
            ("9.  The Canvas Student mobile app", 1, False),
            "",
            ("The student manual follows the same nine modules in the same order, "
             "so you can read the matching chapter alongside each one.", 0, True),
        ],
        """
Point out the mapping explicitly -- it is the manual's whole organising
principle, and students who know about it use the manual as a lookup tool rather
than reading it front to back.
""",
    )

    slide_bullets(
        prs, num(), B4, "Where to get help",
        [
            ("Something is wrong with a course's content, or a grade", 0, True),
            ("Ask your instructor. They control the course.", 1, False),
            ("A course is missing, or your load is wrong", 0, True),
            ("Registrar. This is a registration matter, not a Canvas one.", 1, False),
            ("Canvas itself is broken -- a page will not load, a tool will not open", 0, True),
            ("Help > Report a Problem, from the global navigation menu.", 1, False),
            ("[TODO: confirm the official student support contact and add it here]", 1, False),
            ("How do I do X in Canvas?", 0, True),
            ("Passport to Canvas first, then the student manual, then Canvas Guides.", 1, False),
        ],
        """
Routing is the point of this slide. If everything comes to LMS support, you
become the bottleneck for problems you cannot actually solve.

Confirm the support contact before you present -- this TODO is also open in the
manual (chapter 11), so resolve it once and use it in both.
""",
    )

    slide_bullets(
        prs, num(), B4, "Five things to remember",
        [
            ("1.  Log in at usjr.instructure.com -- never canvas.instructure.com.", 0, True),
            ("2.  Courses come from your registration. Missing course? Check the star first.", 0, True),
            ("3.  Canvas grades are not your official grades.", 0, True),
            ("4.  Always confirm the submission timestamp.", 0, True),
            ("5.  Finish Passport to Canvas by [TODO: deadline].", 0, True),
            "",
            ("The recording, these slides, and the student manual will be posted in "
             "Passport to Canvas.", 0, False),
        ],
        """
If you are out of time, this is the slide to land on. Read all five aloud --
repetition at the close is what actually sticks.
""",
    )

    s = _blank(prs)
    _band(s, ACCENT)
    tf = _txbox(s, MARGIN, Inches(2.9), BODY_W, Inches(1.3))
    r = tf.paragraphs[0].add_run()
    r.text = "Questions"
    _style(r, 52, bold=True, color=PAPER, font=FONT_TITLE)
    tf = _txbox(s, MARGIN, Inches(4.2), Inches(10.0), Inches(1.2))
    r = tf.paragraphs[0].add_run()
    r.text = ("Type in the chat, or unmute. The help breakout room stays open "
              "for 15 minutes after we finish.")
    _style(r, 19, color=RGBColor(0xD8, 0xE6, 0xDC))
    _notes(s, """
Have your moderator feed you the chat questions -- typed Q&A runs slower than
spoken, so start reading questions rather than waiting for silence to break.

Keep the breakout room open afterwards. That is where the students who could not
log in finally get sorted out.
""")
    num()

    prs.save(OUT)
    shots = sum(
        1
        for slide in prs.slides
        for shape in slide.shapes
        if shape.has_text_frame and "SCREENSHOT NEEDED" in shape.text_frame.text
    )
    print(f"wrote {OUT}")
    print(f"  {len(prs.slides._sldIdLst)} slides, {shots} screenshot placeholders")


if __name__ == "__main__":
    build()
