#!/usr/bin/env python3
"""Module 1.4 explainer: chalk-on-glass animated scenes, 1920x1080 @ 30 fps.
Usage: render.py <assets_dir> <out_dir> [scene_id ... | lower] [scene:t,t ...]
assets_dir holds arli.png (portrait), durations.json and order.json (see README)."""
import json, math, os, subprocess, sys
import cairocffi as cairo

W, H, FPS = 1920, 1080, 30
FONT = os.environ.get("VFONT", "Inter")
MONO = os.environ.get("VMONO", "DejaVu Sans Mono")
WHITE = (0.95, 0.96, 0.98); CYAN = (0.25, 0.90, 0.96); MAG = (1.0, 0.33, 0.85)
AMBER = (1.0, 0.71, 0.28); DIM = (0.55, 0.62, 0.72); TEAL = (0.36, 0.86, 0.78)
BOARD = (60, 120, 1230, 840)  # x, y, w, h

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def seg(t, a, b):  # progress of t through [a, b]
    return ease((t - a) / (b - a)) if b > a else float(t >= a)

# ---------------- drawing helpers ----------------
def rgba(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def font(ctx, size, bold=False, mono=False):
    ctx.select_font_face(MONO if mono else FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
def text(ctx, s, x, y, size=36, c=WHITE, a=1.0, bold=False, mono=False, align="left", glow=True):
    if a <= 0.001: return 0
    font(ctx, size, bold, mono)
    w = ctx.text_extents(s)[4]
    if align == "center": x -= w / 2
    elif align == "right": x -= w
    if glow:  # soft neon halo
        for r, ga in ((3, 0.10), (1.5, 0.18)):
            rgba(ctx, c, a * ga)
            for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r)):
                ctx.move_to(x + dx, y + dy); ctx.show_text(s)
    rgba(ctx, c, a); ctx.move_to(x, y); ctx.show_text(s)
    return w
def tw(ctx, s, size, bold=False, mono=False):
    font(ctx, size, bold, mono); return ctx.text_extents(s)[4]
def glow_line(ctx, pts, c, width=4, a=1.0):
    if len(pts) < 2 or a <= 0: return
    for wmul, ga in ((4.0, 0.08), (2.2, 0.16), (1.0, 1.0)):
        rgba(ctx, c, a * ga); ctx.set_line_width(width * wmul)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()
def arrow(ctx, p0, p1, c, width=5, a=1.0, head=22):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy)
    if L < 2 or a <= 0: return
    ux, uy = dx / L, dy / L; h = min(head, L * 0.45)
    base = (p1[0] - ux * h * 0.8, p1[1] - uy * h * 0.8)
    glow_line(ctx, [p0, base], c, width, a)
    left = (p1[0] - ux * h - uy * h * 0.5, p1[1] - uy * h + ux * h * 0.5)
    right = (p1[0] - ux * h + uy * h * 0.5, p1[1] - uy * h - ux * h * 0.5)
    for grow, ga in ((6, 0.12), (0, 1.0)):
        rgba(ctx, c, a * ga); ctx.move_to(*p1); ctx.line_to(*left); ctx.line_to(*right); ctx.close_path()
        if grow: ctx.set_line_width(grow); ctx.stroke_preserve()
        ctx.fill()
def dot(ctx, p, c, r=10, a=1.0):
    for rr, ga in ((r * 2.6, 0.12), (r * 1.6, 0.25), (r, 1.0)):
        rgba(ctx, c, a * ga); ctx.arc(p[0], p[1], rr, 0, 2 * math.pi); ctx.fill()
def lerp(a, b, s): return a + (b - a) * s
def lerpM(A, B, s): return [[lerp(A[i][j], B[i][j], s) for j in range(2)] for i in range(2)]
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def app(M, v): return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])
I = [[1, 0], [0, 1]]

class Plane:
    """Maps math coordinates to screen. origin in px, unit in px."""
    def __init__(self, ox, oy, unit, clip):
        self.ox, self.oy, self.u, self.clip = ox, oy, unit, clip
    def P(self, v): return (self.ox + v[0] * self.u, self.oy - v[1] * self.u)
    def grid(self, ctx, M=I, a=1.0, n=14, base=True):
        x, y, w, h = self.clip
        ctx.save(); rrect(ctx, x, y, w, h, 18); ctx.clip()
        if base:  # faint fixed reference grid
            rgba(ctx, DIM, 0.10 * a); ctx.set_line_width(1)
            for i in range(-n, n + 1):
                p, q = self.P((i, -n)), self.P((i, n)); ctx.move_to(*p); ctx.line_to(*q)
                p, q = self.P((-n, i)), self.P((n, i)); ctx.move_to(*p); ctx.line_to(*q)
            ctx.stroke()
        for i in range(-n, n + 1):  # transformed grid
            ca = 0.55 if i == 0 else 0.22
            for (u0, u1) in (((i, -n), (i, n)), ((-n, i), (n, i))):
                p, q = self.P(app(M, u0)), self.P(app(M, u1))
                rgba(ctx, (0.45, 0.70, 1.0), ca * a); ctx.set_line_width(2.2 if i == 0 else 1.3)
                ctx.move_to(*p); ctx.line_to(*q); ctx.stroke()
        ctx.restore()
    def vec(self, ctx, v, c, a=1.0, start=(0, 0), width=5):
        arrow(ctx, self.P(start), self.P((start[0] + v[0], start[1] + v[1])), c, width, a)
    def poly(self, ctx, pts, c, a=0.25, line=None):
        if a <= 0: return
        ctx.move_to(*self.P(pts[0]))
        for p in pts[1:]: ctx.line_to(*self.P(p))
        ctx.close_path(); rgba(ctx, c, a); ctx.fill_preserve()
        rgba(ctx, line or c, min(1, a * 3)); ctx.set_line_width(2); ctx.stroke()

def matrix(ctx, x, y, M, size=44, a=1.0, cols=(WHITE, WHITE), name=None, hl=None):
    """Draw [[a b][c d]] with round (rl)-style brackets. hl: column index highlighted."""
    if a <= 0: return
    cells = [[fmt(M[i][j]) for j in range(2)] for i in range(2)]
    cw = max(tw(ctx, s, size) for r in cells for s in r) + size * 0.9
    h = size * 2.6
    if name:
        nw = text(ctx, name + " =", x, y + h / 2 + size * 0.35, size, WHITE, a)
        x += nw + size * 0.5
    for side in (0, 1):  # parentheses
        bx = x + side * (2 * cw + size * 0.6)
        rgba(ctx, AMBER, a); ctx.set_line_width(3.2)
        ctx.new_path(); ctx.save(); ctx.translate(bx, y + h / 2); ctx.scale(size * 0.35, h / 2)
        if side == 0: ctx.arc(1, 0, 1, math.radians(125), math.radians(235))
        else: ctx.arc(-1, 0, 1, math.radians(-55), math.radians(55))
        ctx.restore(); ctx.stroke()
    for j in range(2):
        cx = x + size * 0.3 + cw * j + cw / 2
        if hl == j:
            rgba(ctx, cols[j], 0.16 * a); rrect(ctx, cx - cw / 2 + 6, y + 4, cw - 12, h - 8, 12); ctx.fill()
        for i in range(2):
            text(ctx, cells[i][j], cx, y + size * (1.05 + 1.25 * i), size, cols[j], a, align="center")
    return x + 2 * cw + size * 0.9
def panel(ctx, x=830, y=230, w=440, h=480, a=1.0):
    rrect(ctx, x, y, w, h, 20); ctx.set_source_rgba(0.02, 0.03, 0.05, 0.82 * a); ctx.fill_preserve()
    ctx.set_source_rgba(0.45, 0.75, 1.0, 0.18 * a); ctx.set_line_width(1.2); ctx.stroke()
def fmt(v):
    if abs(v - round(v)) < 1e-6: v = int(round(v)); return ("−" + str(-v)) if v < 0 else str(v)
    s = f"{v:.1f}"; return s.replace("-", "−")

# ---------------- frame chrome ----------------
class Chrome:
    def __init__(self, assets):
        self.bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(self.bg)
        g = cairo.RadialGradient(W * 0.38, H * 0.42, 80, W * 0.5, H * 0.5, W * 0.75)
        g.add_color_stop_rgb(0, 0.055, 0.075, 0.12); g.add_color_stop_rgb(1, 0.012, 0.016, 0.03)
        c.set_source(g); c.paint()
        sheen = cairo.LinearGradient(0, 0, W, H)
        sheen.add_color_stop_rgba(0.0, 1, 1, 1, 0.0); sheen.add_color_stop_rgba(0.42, 1, 1, 1, 0.035)
        sheen.add_color_stop_rgba(0.5, 1, 1, 1, 0.0); sheen.add_color_stop_rgba(1, 0.4, 0.6, 1, 0.04)
        c.set_source(sheen); c.paint()
        self.plain = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        cp = cairo.Context(self.plain); cp.set_source_surface(self.bg); cp.paint()
        text(cp, "A(rl)I-math", 60, 78, 30, WHITE, 1, bold=True)
        x, y, w, h = BOARD
        for r, al in ((18, 0.05), (8, 0.08)):  # blue rim glow
            rrect(c, x - r / 2, y - r / 2, w + r, h + r, 28 + r / 2); c.set_source_rgba(0.3, 0.6, 1.0, al); c.set_line_width(r); c.stroke()
        rrect(c, x, y, w, h, 28); c.set_source_rgba(0.02, 0.03, 0.05, 0.85); c.fill_preserve()
        c.set_source_rgba(0.45, 0.75, 1.0, 0.35); c.set_line_width(1.6); c.stroke()
        text(c, "A(rl)I-math", 60, 78, 30, WHITE, 1, bold=True)
        text(c, "Math for ML  ·  Module 1.4  ·  Matrices", 60 + tw(c, "A(rl)I-math", 30, True) + 24, 78, 26, DIM, 1, glow=False)
        self.portrait = None
        p = os.path.join(assets, "arli.png")
        if os.path.exists(p): self.portrait = cairo.ImageSurface.create_from_png(p)
    def draw(self, ctx, t_global, total, scene_t, chapter, caption, portrait=True):
        ctx.set_source_surface(self.bg); ctx.paint()
        # chapter tag top right
        if chapter:
            text(ctx, chapter[0], 1860, 78, 26, AMBER, 1, bold=True, align="right", glow=False)
        # portrait card
        if portrait and self.portrait is not None:
            x, y, s = 1330, 120, 530
            ctx.save(); rrect(ctx, x, y, s, s * 1.05, 26); ctx.clip()
            pw, ph = self.portrait.get_width(), self.portrait.get_height()
            z = 1.0 + 0.04 * min(1.0, t_global / total)
            sc = max(s / pw, s * 1.05 / ph) * z
            ctx.translate(x + s / 2, y + s * 0.525); ctx.scale(sc, sc)
            ctx.set_source_surface(self.portrait, -pw / 2, -ph * 0.47); ctx.paint(); ctx.restore()
            rrect(ctx, x, y, s, s * 1.05, 26); ctx.set_source_rgba(0.45, 0.75, 1.0, 0.45); ctx.set_line_width(1.6); ctx.stroke()
            # name plate
            rrect(ctx, x + 18, y + s * 1.05 - 74, 300, 56, 14); ctx.set_source_rgba(0.02, 0.03, 0.05, 0.78); ctx.fill()
            text(ctx, "Arli Bru", x + 36, y + s * 1.05 - 38, 26, WHITE, 1, bold=True, glow=False)
            text(ctx, "your maths guide", x + 36 + tw(ctx, "Arli Bru", 26, True) + 12, y + s * 1.05 - 38, 20, DIM, 1, glow=False)
        # chapter title + subtitle under portrait
        if chapter:
            tl = wrap(ctx, chapter[1], 530, 40)
            for k, ln in enumerate(tl): text(ctx, ln, 1330, 740 + k * 50, 40, WHITE, 1, bold=True)
            if len(chapter) > 2:
                for k, line in enumerate(chapter[2]):
                    text(ctx, line, 1330, 745 + 50 * len(tl) + k * 44, 30, DIM, 1, glow=False)
        # captions
        if caption:
            lines = wrap(ctx, caption, 1700, 32)
            yy = 1012 if len(lines) == 1 else 995
            for k, ln in enumerate(lines[:2]):
                text(ctx, ln, W / 2, yy + k * 40, 32, WHITE, 0.92, align="center", glow=False)
        # progress bar
        ctx.set_source_rgba(1, 1, 1, 0.08); ctx.rectangle(0, H - 6, W, 6); ctx.fill()
        rgba(ctx, AMBER, 0.9); ctx.rectangle(0, H - 6, W * min(1, t_global / total), 6); ctx.fill()

def wrap(ctx, s, maxw, size):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        nxt = (cur + " " + w_).strip()
        if tw(ctx, nxt, size) > maxw and cur: lines.append(cur); cur = w_
        else: cur = nxt
    if cur: lines.append(cur)
    return lines

def board_title(ctx, num, title, a=1.0):
    x, y = BOARD[0] + 44, BOARD[1] + 70
    w = text(ctx, num, x, y, 34, AMBER, a, bold=True)
    text(ctx, title, x + w + 18, y, 34, WHITE, a, bold=True)

# ---------------- scenes ----------------
A = [[1, 3], [2, -1]]
PLOT = (BOARD[0] + 20, BOARD[1] + 100, BOARD[2] - 40, BOARD[3] - 120)

def sc_basis(ctx, t, d):  # block 2
    pl = Plane(430, 700, 95, PLOT)
    pl.grid(ctx, I, seg(t, 0, 1.2))
    pl.poly(ctx, [(0, 0), (1, 0), (1, 1), (0, 1)], TEAL, 0.12 * seg(t, d * 0.55, d * 0.75))
    s1 = seg(t, d * 0.35, d * 0.55); s2 = seg(t, d * 0.6, d * 0.8)
    pl.vec(ctx, (s1, 0), CYAN, 1 if s1 > 0 else 0); pl.vec(ctx, (0, s2), MAG, 1 if s2 > 0 else 0)
    text(ctx, "e₁", *pl.P((0.55, -0.45)), 40, CYAN, s1, bold=True, align="center")
    text(ctx, "e₂", *pl.P((-0.45, 0.45)), 40, MAG, s2, bold=True, align="center")
    text(ctx, "every arrow = a mix of these two", 920, 330, 30, WHITE, seg(t, d * 0.8, d * 0.95), align="center")
def sc_matrix_cols(ctx, t, d):  # block 3
    pl = Plane(430, 700, 95, PLOT)
    pl.grid(ctx, I, 1)
    pl.vec(ctx, (1, 0), CYAN); pl.vec(ctx, (0, 1), MAG)
    text(ctx, "e₁", *pl.P((0.55, -0.45)), 40, CYAN, 1, bold=True, align="center")
    text(ctx, "e₂", *pl.P((-0.45, 0.45)), 40, MAG, 1, bold=True, align="center")
    a = seg(t, d * 0.45, d * 0.7)
    panel(ctx, 830, 250, 420, 220, a); matrix(ctx, 860, 280, A, 52, a, cols=(CYAN, MAG), name="A")
def sc_transform(ctx, t, d):  # block 4
    pl = Plane(430, 640, 80, PLOT)
    s = seg(t, d * 0.25, d * 0.85)
    M = lerpM(I, A, s)
    pl.grid(ctx, M, 1)
    e1, e2 = app(M, (1, 0)), app(M, (0, 1))
    pl.vec(ctx, e1, CYAN); pl.vec(ctx, e2, MAG)
    panel(ctx, 830, 250, 420, 420); text(ctx, "e₁ → (1, 2)", 870, 560, 34, CYAN, seg(t, d * 0.8, d * 0.9))
    text(ctx, "e₂ → (3, −1)", 870, 610, 34, MAG, seg(t, d * 0.85, d * 0.95))
    hl = 0 if t < d * 0.45 else 1
    matrix(ctx, 870, 300, A, 52, 1, cols=(CYAN, MAG), name="A", hl=hl)
def sc_v_before(ctx, t, d):  # block 5
    pl = Plane(380, 720, 80, PLOT)
    pl.grid(ctx, I, 1)
    s1, s2, s3 = seg(t, d * 0.25, d * 0.45), seg(t, d * 0.45, d * 0.65), seg(t, d * 0.65, d * 0.85)
    if s1: pl.vec(ctx, (s1, 0), CYAN)
    if s2: pl.vec(ctx, (s2, 0), CYAN, start=(1, 0))
    if s3: pl.vec(ctx, (0, s3), MAG, start=(2, 0))
    v_a = seg(t, d * 0.85, d * 0.95)
    if v_a: pl.vec(ctx, (2, 1), AMBER, v_a, width=4)
    text(ctx, "v = (2, 1) = 2·e₁ + 1·e₂", 1230, 300, 40, AMBER, seg(t, 0, d * 0.25), bold=True, align="right")
def sc_v_after(ctx, t, d):  # block 6
    pl = Plane(330, 760, 75, PLOT)
    pl.grid(ctx, A, 1)
    panel(ctx, 840, 220, 430, 430); matrix(ctx, 870, 245, A, 44, 1, cols=(CYAN, MAG), name="A")
    s1, s2, s3 = seg(t, d * 0.35, d * 0.55), seg(t, d * 0.55, d * 0.72), seg(t, d * 0.75, d * 0.95)
    if s1: pl.vec(ctx, (1 * s1, 2 * s1), CYAN)
    if s2: pl.vec(ctx, (1 * s2, 2 * s2), CYAN, start=(1, 2))
    if s3: pl.vec(ctx, (3 * s3, -1 * s3), MAG, start=(2, 4))
    text(ctx, "2·(1, 2) + 1·(3, −1)", 870, 460, 38, WHITE, seg(t, d * 0.5, d * 0.7), bold=True)
def sc_v_land(ctx, t, d):  # block 7
    pl = Plane(330, 760, 75, PLOT)
    pl.grid(ctx, A, 1)
    panel(ctx, 840, 220, 430, 430); matrix(ctx, 870, 245, A, 44, 1, cols=(CYAN, MAG), name="A")
    pl.vec(ctx, (1, 2), CYAN); pl.vec(ctx, (1, 2), CYAN, start=(1, 2)); pl.vec(ctx, (3, -1), MAG, start=(2, 4))
    s = seg(t, 0.2, 1.4)
    if s: pl.vec(ctx, (5 * s, 3 * s), AMBER, width=4)
    dot(ctx, pl.P((5, 3)), AMBER, 11, seg(t, 1.2, 1.6))
    text(ctx, "(5, 3)", *(lambda p: (p[0] + 22, p[1] - 18))(pl.P((5, 3))), 34, AMBER, seg(t, 1.2, 1.6), bold=True)
    text(ctx, "2·(1, 2) + 1·(3, −1)", 870, 460, 38, WHITE, 1, bold=True)
    text(ctx, "Av = (5, 3)", 870, 545, 56, AMBER, seg(t, 1.4, 2.0), bold=True)
    text(ctx, "same recipe, new ingredients", 870, 610, 28, DIM, seg(t, d * 0.45, d * 0.6), glow=False)
def rows_view(ctx, t, d, phase):
    x0, y0 = 140, 330
    end = matrix(ctx, x0, y0, A, 60, 1, name="A")
    text(ctx, "v = (2, 1)", end + 70, y0 + 95, 52, AMBER, 1, bold=True)
    hl_y = [y0 + 63, y0 + 138]
    for i, (row, res) in enumerate((("(1, 3) · (2, 1) = 1·2 + 3·1 = 5", "5"), ("(2, −1) · (2, 1) = 2·2 − 1·1 = 3", "3"))):
        if phase == 0: a = 0
        else: a = seg(t, d * (0.12 + 0.38 * i), d * (0.3 + 0.38 * i))
        if a > 0 and phase == 1:
            act = 1 if (t > d * (0.12 + 0.38 * i) and t < d * (0.5 + 0.38 * i)) else 0
            if act:
                ctx.set_source_rgba(*TEAL, 0.14); rrect(ctx, x0 + 130, hl_y[i] - 48, 300, 66, 12); ctx.fill()
        text(ctx, row, 140, 640 + 80 * i, 44, WHITE if phase == 1 else DIM, a if phase == 1 else 1, mono=False)
def sc_rows_intro(ctx, t, d):  # block 8
    rows_view(ctx, t, d, 0)
    text(ctx, "each row  ·  v", 140, 640, 44, TEAL, seg(t, d * 0.5, d * 0.75), bold=True)
def sc_rows_calc(ctx, t, d):  # block 9
    rows_view(ctx, t, d, 1)
    text(ctx, "Av = (5, 3)  ✓", 140, 860, 50, AMBER, seg(t, d * 0.82, d * 0.95), bold=True)
def sc_cols_rows(ctx, t, d):  # block 10
    a1, a2 = seg(t, 0.2, 1.0), seg(t, d * 0.45, d * 0.6)
    for k, (head, body, c, a) in enumerate((("COLUMNS", "what the machine does to space", CYAN, a1),
                                            ("ROWS", "how to compute it fast", TEAL, a2))):
        x, y = 140 + k * 560, 330
        if a <= 0: continue
        rrect(ctx, x, y, 500, 440, 24); ctx.set_source_rgba(*c, 0.07 * a); ctx.fill_preserve()
        ctx.set_source_rgba(*c, 0.5 * a); ctx.set_line_width(2); ctx.stroke()
        text(ctx, head, x + 40, y + 90, 48, c, a, bold=True)
        for j, ln in enumerate(wrap(ctx, body, 420, 36)):
            text(ctx, ln, x + 40, y + 170 + j * 50, 36, WHITE, a, glow=False)
        icon = "e₁ → col 1,  e₂ → col 2" if k == 0 else "row · v  =  one entry"
        text(ctx, icon, x + 40, y + 380, 30, DIM, a, glow=False)

S = [[1, 1], [0, 1]]; R = [[0, -1], [1, 0]]
def sc_compose(ctx, t, d):  # block 11
    text(ctx, "AB v  =  A( B( v ) )", 640, 420, 72, WHITE, seg(t, 0.2, 1.0), bold=True, align="center")
    a = seg(t, d * 0.5, d * 0.7)
    if a:
        p0, p1 = (860, 520), (430, 520)
        arrow(ctx, p0, (lerp(p0[0], p1[0], a), 520), AMBER, 5, 1)
        text(ctx, "read right to left: B first, then A", 640, 600, 36, AMBER, a, align="center")
def mini(ctx, cx, cy, first, second, labels, t, d, color, title):
    u = 85; pl = Plane(cx, cy, u, (cx - 250, cy - 260, 500, 420))
    s1, s2 = seg(t, d * 0.15, d * 0.45), seg(t, d * 0.5, d * 0.8)
    M = mul(lerpM(I, second, s2), lerpM(I, first, s1))
    pl.grid(ctx, M, 1, n=6, base=True)
    pl.vec(ctx, app(M, (1, 0)), color, width=6)
    text(ctx, title, cx, cy - 290, 34, WHITE, 1, bold=True, align="center")
    step = labels[0] if t < d * 0.5 else labels[1]
    text(ctx, step, cx, cy + 210, 30, DIM, 1, align="center", glow=False)
    return app(M, (1, 0))
def sc_order(ctx, t, d):  # block 12
    l = mini(ctx, 360, 600, S, R, ("1. shear", "2. rotate"), t, d, CYAN, "shear, then rotate")
    r = mini(ctx, 960, 600, R, S, ("1. rotate", "2. shear"), t, d, MAG, "rotate, then shear")
    a = seg(t, d * 0.82, d * 0.95)
    text(ctx, "e₁ → " + "(" + fmt(l[0]) + ", " + fmt(l[1]) + ")", 360, 900, 34, CYAN, a, bold=True, align="center")
    text(ctx, "e₁ → " + "(" + fmt(r[0]) + ", " + fmt(r[1]) + ")", 960, 900, 34, MAG, a, bold=True, align="center")
def sc_neq(ctx, t, d):  # block 13
    text(ctx, "RS", 470, 560, 110, CYAN, seg(t, 0, 0.5), bold=True, align="center")
    text(ctx, "≠", 675, 560, 120, AMBER, seg(t, 0.4, 0.9), bold=True, align="center")
    text(ctx, "SR", 880, 560, 110, MAG, seg(t, 0.6, 1.1), bold=True, align="center")
    text(ctx, "socks, then shoes  ✓      shoes, then socks  ✗", 675, 720, 36, WHITE, seg(t, d * 0.45, d * 0.65), align="center", glow=False)
Dm = [[2, 1], [0, 1.5]]
def sc_det_area(ctx, t, d):  # block 14
    pl = Plane(330, 760, 110, PLOT)
    s = seg(t, d * 0.35, d * 0.75)
    M = lerpM(I, Dm, s)
    pl.grid(ctx, M, 1)
    sq = [app(M, p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
    pl.poly(ctx, sq, AMBER, 0.22)
    pl.vec(ctx, app(M, (1, 0)), CYAN); pl.vec(ctx, app(M, (0, 1)), MAG)
    area = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    panel(ctx, 860, 260, 400, 280); text(ctx, f"area = {area:.2f}".rstrip("0").rstrip("."), 890, 330, 48, AMBER, 1, bold=True)
    a = seg(t, d * 0.72, d * 0.9)
    text(ctx, "det = ad − bc", 890, 430, 48, WHITE, a, bold=True)
    text(ctx, "= 2·1.5 − 1·0 = 3", 890, 500, 40, WHITE, a)
def sc_det_cases(ctx, t, d):  # block 15
    cases = (("stretch", [[2, 0], [0, 3]], "det = 6", CYAN), ("rotate", R, "det = 1", MAG), ("shear", S, "det = 1", TEAL))
    for k, (name, M, lab, c) in enumerate(cases):
        a = seg(t, 0.2 + k * d * 0.22, 0.9 + k * d * 0.22)
        cx, cy = 260 + k * 400, 640
        pl = Plane(cx - 40, cy + 60, 55, (cx - 180, cy - 280, 360, 420))
        rrect(ctx, cx - 180, cy - 280, 360, 420, 18); ctx.set_source_rgba(1, 1, 1, 0.03 * a); ctx.fill()
        pl.grid(ctx, lerpM(I, M, a), a, n=6, base=False)
        pl.poly(ctx, [app(lerpM(I, M, a), p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], c, 0.25 * a)
        text(ctx, name, cx, cy - 300, 34, WHITE, a, bold=True, align="center")
        text(ctx, lab, cx, cy + 190, 38, c, a, bold=True, align="center")
Z = [[1, 2], [2, 4]]
def sc_det_zero(ctx, t, d):  # block 16
    pl = Plane(600, 640, 60, PLOT)
    s = seg(t, d * 0.15, d * 0.6)
    M = lerpM(I, Z, s)
    pl.grid(ctx, M, 1)
    pl.poly(ctx, [app(M, p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], AMBER, 0.25)
    matrix(ctx, 140, 230, Z, 44, 1, name="M")
    a = seg(t, d * 0.6, d * 0.75)
    panel(ctx, 790, 230, 470, 210, a); text(ctx, "det = 1·4 − 2·2 = 0", 815, 290, 44, AMBER, a, bold=True)
    text(ctx, "flattened onto a line", 820, 350, 34, WHITE, a, glow=False)
    text(ctx, "information lost", 820, 400, 34, MAG, seg(t, d * 0.8, d * 0.9), bold=True)

CODE = [("import numpy as np", None),
        ("A = np.array([[1, 3], [2, -1]])", None),
        ("v = np.array([2, 1])", None),
        ("print(A @ v)", "[5 3]"),
        ("print(2*A[:, 0] + 1*A[:, 1])", "[5 3]"),
        ("print([A[0] @ v, A[1] @ v])", "[5, 3]"),
        ("R = np.array([[0, -1], [1, 0]])", None),
        ("S = np.array([[1, 1], [0, 1]])", None),
        ("print(R @ S)", "[[0 -1] [1 1]]"),
        ("print(S @ R)", "[[1 -1] [1 0]]"),
        ("Z = np.array([[1, 2], [2, 4]])", None),
        ("print(np.linalg.det(Z))", "0.0")]
def code_window(ctx, nlines, out_upto, hl=None, a=1.0):
    x, y, w, h = BOARD[0] + 40, BOARD[1] + 110, BOARD[2] - 80, BOARD[3] - 150
    rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(0.04, 0.05, 0.08, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(0.45, 0.75, 1.0, 0.3); ctx.set_line_width(1.5); ctx.stroke()
    for k, c in enumerate(((1, 0.37, 0.35), (1, 0.75, 0.2), (0.3, 0.8, 0.35))):
        ctx.set_source_rgb(*c); ctx.arc(x + 30 + 26 * k, y + 28, 8, 0, 2 * math.pi); ctx.fill()
    text(ctx, "m14_matrices.py", x + w / 2, y + 36, 24, DIM, 1, align="center", glow=False, mono=True)
    yy = y + 95
    for k, (ln, out) in enumerate(CODE):
        if k >= nlines: break
        if hl is not None and k in hl:
            ctx.set_source_rgba(*AMBER, 0.12); ctx.rectangle(x + 16, yy - 32, w - 32, 44); ctx.fill()
        text(ctx, f"{k + 1:>2}", x + 30, yy, 26, (0.35, 0.4, 0.5), 1, mono=True, glow=False)
        text(ctx, ln, x + 90, yy, 27, WHITE, 1, mono=True, glow=False)
        if out is not None and k < out_upto:
            text(ctx, "→ " + out, x + 660, yy, 27, AMBER, 1, mono=True, glow=False)
        yy += 48
def sc_code1(ctx, t, d):  # block 17
    n = int(len(CODE) * seg(t, 0.3, d * 0.95))
    code_window(ctx, max(1, n), 0)
def sc_code2(ctx, t, d):  # block 18
    k = 3 + int(seg(t, 0, d * 0.7) * 7)
    hl = {3, 4, 5} if t < d * 0.55 else {8, 9}
    code_window(ctx, len(CODE), k, hl)
def sc_code3(ctx, t, d):  # block 19
    code_window(ctx, len(CODE), len(CODE) if t > 0.6 else 10, {11})
import random
random.seed(14)
CLOUD = [(random.uniform(-3.2, 3.2), (0.28 if k % 2 else -0.28) + random.gauss(0, 0.09), k % 2) for k in range(80)]
Wt = [[0.75, 0], [0, 3.4]]
def cloud(ctx, pl, M, a=1.0):
    for x, y, c in CLOUD:
        dot(ctx, pl.P(app(M, (x, y))), CYAN if c else MAG, 5, a)
def sc_ml1(ctx, t, d):  # block 20
    text(ctx, "Wx + b", 640, 470, 140, AMBER, seg(t, 0.2, 1.2), bold=True, align="center")
    text(ctx, "every dense layer", 640, 580, 40, WHITE, seg(t, d * 0.4, d * 0.6), align="center", glow=False)
def sc_ml2(ctx, t, d):  # block 21
    pl = Plane(650, 570, 110, PLOT)
    s = seg(t, d * 0.25, d * 0.75)
    M = lerpM(I, Wt, s)
    pl.grid(ctx, M, 0.8)
    cloud(ctx, pl, M)
    a = seg(t, d * 0.8, d * 0.95)
    if a:
        ctx.set_dash([14, 10]); glow_line(ctx, [(110, 570), (1240, 570)], AMBER, 3, a); ctx.set_dash([])
        text(ctx, "now one straight line separates them", 650, 890, 34, AMBER, a, align="center")
    text(ctx, "W moves the data", 650, 290, 38, WHITE, seg(t, 0.1, 0.8), bold=True, align="center")
def sc_ml3(ctx, t, d):  # block 22
    k = seg(t, 0.0, d * 0.75)
    M = [[lerp(0.1, 0.6, k) + 0.15 * math.sin(t * 7) * (1 - k), lerp(-0.4, 0.2, k)], [lerp(0.9, 0.35, k), lerp(0.5, 2.4, k) + 0.2 * math.sin(t * 5) * (1 - k)]]
    matrix(ctx, 300, 330, M, 64, 1, name="W")
    text(ctx, "training = learning which machine to build", 640, 700, 40, AMBER, seg(t, d * 0.25, d * 0.45), bold=True, align="center")

SCENES = {  # id: (draw, chapter, caption)
    "02": (sc_basis, ("Chapter 1", "Two arrows tell the whole story", ["e₁ and e₂ build every vector"]), "Every arrow in the plane is built from two: e₁, one step right, and e₂, one step up."),
    "03": (sc_matrix_cols, ("Chapter 1", "Two arrows tell the whole story", ["e₁ and e₂ build every vector"]), "Tell me where a machine sends e₁ and e₂, and you know where it sends everything."),
    "04": (sc_transform, ("Chapter 1", "Two arrows tell the whole story", ["column 1 = where e₁ lands", "column 2 = where e₂ lands"]), "Column 1 is where e₁ lands. Column 2 is where e₂ lands."),
    "05": (sc_v_before, ("Chapter 2", "Follow the recipe", ["Av as a mix of columns"]), "Take v = (2, 1): two steps of e₁ and one step of e₂."),
    "06": (sc_v_after, ("Chapter 2", "Follow the recipe", ["Av as a mix of columns"]), "e₁ moved to (1, 2), e₂ to (3, −1). So v goes to 2·(1, 2) + 1·(3, −1)."),
    "07": (sc_v_land, ("Chapter 2", "Follow the recipe", ["Av as a mix of columns"]), "That lands at (5, 3). Same recipe, new ingredients."),
    "08": (sc_rows_intro, ("Chapter 3", "Rows and dot products", ["the fast way to compute"]), "Same answer the school way: each row of A, dotted with v."),
    "09": (sc_rows_calc, ("Chapter 3", "Rows and dot products", ["the fast way to compute"]), "(1, 3)·(2, 1) = 5 and (2, −1)·(2, 1) = 3. Module 1.2, working for you."),
    "10": (sc_cols_rows, ("Chapter 3", "Rows and dot products", ["the fast way to compute"]), "Columns: what the machine does to space. Rows: how to compute it fast."),
    "11": (sc_compose, ("Chapter 4", "Order matters", ["AB = do B first, then A"]), "AB means do B first, then A. Read it right to left, like a function."),
    "12": (sc_order, ("Chapter 4", "Order matters", ["AB = do B first, then A"]), "Shear then rotate: e₁ points straight up. Rotate then shear: up and to the right."),
    "13": (sc_neq, ("Chapter 4", "Order matters", ["AB = do B first, then A"]), "Different answers. Order matters, just like socks and shoes."),
    "14": (sc_det_area, ("Chapter 5", "The determinant", ["how much area changes"]), "The unit square becomes a parallelogram. Its area is the determinant."),
    "15": (sc_det_cases, ("Chapter 5", "The determinant", ["how much area changes"]), "Stretch by 2 and 3: area × 6. Rotation or shear: area kept, det = 1."),
    "16": (sc_det_zero, ("Chapter 5", "The determinant", ["how much area changes"]), "det = 0: the plane is squashed onto a line, and the information is gone."),
    "17": (sc_code1, ("Demo", "Check it in code", ["NumPy, a few lines"]), "Let's check all of it in code."),
    "18": (sc_code2, ("Demo", "Check it in code", ["NumPy, a few lines"]), "A @ v = [5 3]. Columns and rows agree. RS and SR differ."),
    "19": (sc_code3, ("Demo", "Check it in code", ["NumPy, a few lines"]), "And the squash matrix has determinant 0, as promised."),
    "20": (sc_ml1, ("Chapter 6", "Why ML cares", ["every layer is a machine"]), "Every dense layer in a neural network is Wx + b."),
    "21": (sc_ml2, ("Chapter 6", "Why ML cares", ["every layer is a machine"]), "W moves your data into a new space, where the next layer sees the pattern more easily."),
    "22": (sc_ml3, ("Chapter 6", "Why ML cares", ["every layer is a machine"]), "Training is just learning which machine to build."),
}

def card(ctx, t, d, kind):
    ctx.set_source_surface(CH.plain); ctx.paint()
    a = seg(t, 0.1, 0.8) * (1 - seg(t, d - 0.5, d))
    if kind == "title":
        text(ctx, "MODULE 1.4  ·  MATH FOR ML", W / 2, 360, 32, AMBER, a, bold=True, align="center")
        text(ctx, "Matrices", W / 2, 520, 150, WHITE, a, bold=True, align="center")
        text(ctx, "machines that move space", W / 2, 610, 54, CYAN, a, align="center")
        text(ctx, "with Arli Bru", W / 2, 720, 34, DIM, a, align="center", glow=False)
    else:
        text(ctx, "NEXT  ·  MODULE 1.5", W / 2, 400, 34, AMBER, a, bold=True, align="center")
        text(ctx, "Eigenvectors", W / 2, 540, 130, WHITE, a, bold=True, align="center")
        text(ctx, "the arrows a machine never turns", W / 2, 630, 48, CYAN, a, align="center")
        text(ctx, "@arliworld", W / 2, 760, 40, MAG, a, bold=True, align="center")

RECAP = [("A matrix is a verb: it moves space", CYAN), ("Columns = where e₁ and e₂ land", MAG),
         ("Av = follow the recipe", AMBER), ("det = how much area changes", TEAL)]
def outro(ctx, t, d):
    ctx.set_source_surface(CH.plain); ctx.paint()
    if CH.portrait is not None:
        x, y, s = 120, 150, 700
        ctx.save(); rrect(ctx, x, y, s, s * 1.1, 30); ctx.clip()
        pw, ph = CH.portrait.get_width(), CH.portrait.get_height()
        z = 1.0 + 0.05 * t / d; sc = max(s / pw, s * 1.1 / ph) * z
        ctx.translate(x + s / 2, y + s * 0.55); ctx.scale(sc, sc)
        ctx.set_source_surface(CH.portrait, -pw / 2, -ph * 0.47); ctx.paint(); ctx.restore()
        rrect(ctx, x, y, s, s * 1.1, 30); ctx.set_source_rgba(0.45, 0.75, 1.0, 0.45); ctx.set_line_width(1.6); ctx.stroke()
    text(ctx, "Recap", 920, 250, 60, WHITE, seg(t, 0.2, 0.8), bold=True)
    for k, (ln, c) in enumerate(RECAP):
        a = seg(t, 0.6 + k * d * 0.09, 1.2 + k * d * 0.09)
        dot(ctx, (935, 345 + k * 95 - 12), c, 8, a)
        text(ctx, ln, 970, 345 + k * 95, 40, WHITE, a, glow=False)
    a = seg(t, d * 0.5, d * 0.6)
    rrect(ctx, 920, 760, 860, 120, 22); ctx.set_source_rgba(*AMBER, 0.08 * a); ctx.fill_preserve()
    ctx.set_source_rgba(*AMBER, 0.5 * a); ctx.set_line_width(2); ctx.stroke()
    text(ctx, "Next: eigenvectors, the arrows a machine never turns", 950, 832, 31, AMBER, a, bold=True)
    cap = "Next time: the special arrows a machine stretches but never turns." if t > d * 0.5 else "A matrix is a verb. Read its columns, follow the recipe, watch the determinant."
    for k, ln in enumerate(wrap(ctx, cap, 1700, 32)[:2]):
        text(ctx, ln, W / 2, 1000 + k * 40, 32, WHITE, 0.92, align="center", glow=False)
    fa = min(1, t / 0.3)
    if fa < 1: ctx.set_source_rgba(0, 0, 0, 1 - fa); ctx.paint()

def lower_third(path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    rrect(ctx, 80, 860, 760, 130, 22); ctx.set_source_rgba(0.02, 0.03, 0.05, 0.82); ctx.fill_preserve()
    ctx.set_source_rgba(0.45, 0.75, 1.0, 0.45); ctx.set_line_width(1.6); ctx.stroke()
    rgba(ctx, AMBER); ctx.rectangle(80, 880, 8, 90); ctx.fill()
    text(ctx, "Arli Bru", 115, 918, 46, WHITE, 1, bold=True)
    text(ctx, "A(rl)I-math  ·  Math for ML, Module 1.4", 115, 962, 30, CYAN, 1, glow=False)
    surf.write_to_png(path)

def render(scene_id, dur, t0, total, out, stills=()):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    n = int(round(dur * FPS))
    def frame(t):
        if scene_id in ("title", "end"): card(ctx, t, dur, scene_id)
        elif scene_id == "outro": outro(ctx, t, dur)
        else:
            fn, ch, cap = SCENES[scene_id]
            CH.draw(ctx, t0 + t, total, t, ch, cap)
            ctx.save(); x, y, w, h = BOARD; rrect(ctx, x, y, w, h, 28); ctx.clip()
            board_title(ctx, ch[0].replace("Chapter ", "0") if ch[0] != "Demo" else "▶", ch[1])
            fn(ctx, t, dur); ctx.restore()
    if stills:
        for k, t in enumerate(stills):
            frame(t); surf.write_to_png(f"{out}_{k}.png")
        return
    tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        frame(i / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)

if __name__ == "__main__":
    assets, outdir = sys.argv[1], sys.argv[2]
    args = sys.argv[3:]
    stills = [a for a in args if ":" in a]; ids = [a for a in args if ":" not in a]
    CH = Chrome(assets)
    durs = json.load(open(os.path.join(assets, "durations.json")))  # id -> seconds (incl. presenter clips)
    order = json.load(open(os.path.join(assets, "order.json")))
    total = sum(durs[k] for k in order); starts, acc = {}, 0
    for k in order: starts[k] = acc; acc += durs[k]
    os.makedirs(outdir, exist_ok=True)
    if "lower" in ids: lower_third(os.path.join(outdir, "lower.png")); ids.remove("lower")
    if stills:
        for s in stills:
            sid, ts = s.split(":"); render(sid, durs[sid], starts[sid], total, os.path.join(outdir, "still_" + sid), [float(x) for x in ts.split(",")])
    else:
        for sid in ids: render(sid, durs[sid], starts[sid], total, os.path.join(outdir, sid + ".mp4"))
