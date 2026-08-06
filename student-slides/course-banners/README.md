# Course Banners

Card images for three of the sandbox courses in `../sandbox-setup.md`. They exist so the
Dashboard demo on slide 7 looks like a real student's Dashboard rather than a wall of
flat colour tiles.

```
make_banners.py                          source
banner-computer-math-prep.png            indigo, a binary tree with one lit traversal
banner-operating-systems.png             teal, processes scheduled on a CPU timeline
banner-electronic-word-processing.png    ochre, a fanned stack of documents
```

Each motif is the subject rather than a generic gesture at it: repeated halving for the
arithmetic of computer maths, time-slicing for an OS course, set text on a page for word
processing. Three distinct hues so no two cards read alike on the Dashboard.

1600×900 PNG, the 16:9 the course card crops to. Regenerate with:

```sh
cd student-slides/course-banners
python make_banners.py
```

Needs Pillow only. The PNGs are build outputs — change the design in the script, not the
images.

## Uploading

**Course → Settings → Course Details → Course Card Image → Upload Image**, then
**Update Course Details** at the bottom. The image becomes the card header on the
Dashboard and on the All Courses list.

They are large enough to double as a front-page banner if you want one: insert the PNG
into the course front page and set it full width.

## Why they look the way they do

Two Canvas behaviours shaped the design:

- **Canvas draws the course name over the card**, so the artwork carries no text of its
  own. Anything written into the image would collide with it.
- **Canvas applies a colour overlay to card images by default** — the one the student
  manual covers under *Viewing or Removing the Color Overlay*, and which students can
  toggle per card. The artwork has to survive being tinted an arbitrary hue, so it uses
  bold geometry on a mid-dark ground rather than fine detail or pale washes.

Worth a beat during the session: toggle the overlay off on one card and let students see
the image underneath. It makes the setting concrete in a way the manual's description
cannot.

Drawn procedurally rather than sourced as photographs — no licensing question, nothing
to attribute, and the three read as a set. Everything renders at 2× and downsamples,
which is where the clean edges come from; Pillow does not antialias its own drawing.

## Adding a fourth

Copy one of the three `build_*` functions. The shared helpers are `canvas()` for the
gradient ground, `glow()` for soft radial light, `grid()` for a faint square grid,
`layer()` for an RGBA layer to composite, `seeded()` for repeatable pseudo-randomness,
and `finish()` to downsample and write. Keep to the same rules: no text, mid-dark ground,
one strong motif that survives a tint.

The remaining sandbox courses are deliberately left without images — a real student's
Dashboard is a mix of cards with and without them, and a full set of custom art would
look less authentic, not more.
