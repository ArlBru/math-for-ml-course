"""Draw the glass panel that covers the Module 1.1 board text in the intro clip.

The intro's reference image shows "VECTORS: the atoms of ML" on the board; this panel
replaces it with the Module 1.4 title. Writes out/boardpatch.png (1920x1080, transparent).
"""
import cairocffi as cairo
import render as R

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080)
c = cairo.Context(s)
x, y, w, h = 550, 255, 440, 440
for i in range(14, 0, -1):  # feathered edge
    R.rrect(c, x - i, y - i, w + 2 * i, h + 2 * i, 20 + i)
    c.set_source_rgba(0.02, 0.035, 0.06, 0.07)
    c.fill()
R.rrect(c, x, y, w, h, 18)
c.set_source_rgba(0.015, 0.03, 0.05, 0.97)
c.fill()
T = (0.45, 0.95, 0.92)
R.text(c, "MATRICES:", x + 35, y + 120, 66, T, 1, bold=True)
c.set_source_rgba(*T, 0.9)
c.set_line_width(3)
c.move_to(x + 35, y + 143)
c.line_to(x + 385, y + 143)
c.stroke()
R.text(c, "machines that", x + 35, y + 235, 50, T, 1)
R.text(c, "move space", x + 35, y + 305, 50, T, 1)
s.write_to_png("out/boardpatch.png")
