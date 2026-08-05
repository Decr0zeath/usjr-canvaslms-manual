# For Students — released copies

The student manual is **authored in LaTeX** under [`students/`](../students).
Edit the source there, not anything in this folder.

This folder holds released PDFs of the student manual, the way
[`(original) For Faculty/`](../%28original%29%20For%20Faculty) holds the released
faculty document. Nothing has been released yet — the manual is still a draft
awaiting screenshots.

Build the current draft with:

```sh
cd students
latexmk main.tex        # or: pdflatex -interaction=nonstopmode main.tex, 3x
```

Screenshots must be captured from a student account and have all personal data
redacted **in the image** before insertion — see
[`students/figures/README.md`](../students/figures/README.md) and
[CLAUDE.md](../CLAUDE.md).
