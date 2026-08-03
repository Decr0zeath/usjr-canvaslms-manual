# The manual is set in CMU Concrete, a system-installed OpenType font, so it
# must be built with XeLaTeX. This makes plain `latexmk main.tex` do the right
# thing; no -pdfxe flag needed.
$pdf_mode = 5;
