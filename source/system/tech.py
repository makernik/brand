"""Technical-drawing language kit. Coordinates in u, y DOWN (as in the master SVG, /100)."""
import math
from common import *
from drafting import HANDS, svg_paths
from s_draft import SB
MK = [(x/100, y/100) for x, y in [(298, 103.46), (296, 100), (200, 100), (100, 273.21), (150, 359.81), (248.49, 361.25), (250.49, 357.78), (200, 273.21)]]
PURE = [(3, 1), (2, 1), (1, 1 + 3**0.5), (1.5, 1 + 1.5*3**0.5), (2.5, 1 + 1.5*3**0.5), (2, 1 + 3**0.5)]
STY = {
  'blueprint': dict(bg=NAVY, obj=IVORY, objfill=None, con='#5C7186', dim=IVORY, lab=IVORY, pt=IVORY, term='arrow', hand='lattice'),
  'pencil':    dict(bg=IVORY, obj=NAVY, objfill=mix(IVORY, NAVY, 0.10), con='#A9A7A1', dim='#885236', lab='#885236', pt=GRAPHITE, term='open', hand='pantograph'),
  'lattice':   dict(bg=IVORY, obj=NAVY, objfill=NAVY, con='#B9B7B0', dim=GRAPHITE, lab=GRAPHITE, pt=COPPER, term='tick', hand='lattice'),
}
class Pen:
    def __init__(self, S, ox, oy, st):
        self.S, self.ox, self.oy, self.st = S, ox, oy, STY[st] if isinstance(st, str) else st; self.o = []
    def P(self, p): return (self.ox + p[0]*self.S, self.oy + p[1]*self.S)
    def line(self, a, b, c, w=1.0, dash=None):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        self.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + ' stroke-linecap="round"/>')
    def poly(self, pts, fill, stroke=None, w=1.0):
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in map(self.P, pts)) + 'Z'
        self.o.append(f'<path d="{d}" fill="{fill or "none"}"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="miter"' if stroke else '') + '/>')
    def point(self, p, c, r=3.2):
        x, y = self.P(p); self.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{self.st["bg"]}" stroke="{c}" stroke-width="1.2"/>')
    def label(self, txt, p, size=12, c=None, anchor='middle', dy=0, hand=None):
        hand = hand or self.st['hand']; H = HANDS[hand]; Ls, adv = H.layout(txt, sb=SB[hand][0])
        x, y = self.P(p); w = adv*size
        x0 = x - w/2 if anchor == 'middle' else (x - w if anchor == 'end' else x)
        self.o.append(svg_paths(Ls, H.sw, size, x0, y + dy, c or self.st['lab']))
    def term(self, at, toward, c, w):
        x, y = self.P(at); tx, ty = self.P(toward); a = math.atan2(ty - y, tx - x); kind = self.st['term']
        if kind in ('arrow', 'open'):
            L = 9; s = math.radians(15)
            p1 = (x + L*math.cos(a + s), y + L*math.sin(a + s)); p2 = (x + L*math.cos(a - s), y + L*math.sin(a - s))
            if kind == 'arrow': self.o.append(f'<path d="M{x:.1f},{y:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}Z" fill="{c}"/>')
            else: self.o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{x:.1f},{y:.1f} L{p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>')
        else:  # 60 degree oblique tick
            L = 6; b = a + math.radians(60)
            self.o.append(f'<line x1="{x - L*math.cos(b):.1f}" y1="{y - L*math.sin(b):.1f}" x2="{x + L*math.cos(b):.1f}" y2="{y + L*math.sin(b):.1f}" stroke="{c}" stroke-width="{w*1.6}"/>')
    def dim(self, a, b, off, txt, size=12, ext=True):
        """aligned dimension between a and b, offset (u) to the left of a->b"""
        c = self.st['dim']; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = dy/L, -dx/L
        A = (a[0] + nx*off, a[1] + ny*off); B = (b[0] + nx*off, b[1] + ny*off)
        if ext:
            g = 0.08*(1 if off > 0 else -1); e = 0.12*(1 if off > 0 else -1)
            self.line((a[0] + nx*g, a[1] + ny*g), (A[0] + nx*e, A[1] + ny*e), c, 0.8); self.line((b[0] + nx*g, b[1] + ny*g), (B[0] + nx*e, B[1] + ny*e), c, 0.8)
        self.line(A, B, c, 1.0); self.term(A, B, c, 1.0); self.term(B, A, c, 1.0)
        M = ((A[0] + B[0])/2 + nx*0.16*(1 if off > 0 else -1), (A[1] + B[1])/2 + ny*0.16*(1 if off > 0 else -1))
        ang = math.degrees(math.atan2(dy, dx))
        if ang > 90 or ang < -90: ang += 180
        x, y = self.P(M); H = HANDS[self.st['hand']]; Ls, adv = H.layout(txt, sb=SB[self.st['hand']][0]); w = adv*size
        self.o.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">{svg_paths(Ls, H.sw, size, -w/2, size*0.5, self.st["lab"])}</g>')
    def arc(self, c0, r, a0, a1, txt=None, size=12):
        c = self.st['dim']; x, y = self.P(c0); R = r*self.S
        p0 = (x + R*math.cos(math.radians(a0)), y - R*math.sin(math.radians(a0))); p1 = (x + R*math.cos(math.radians(a1)), y - R*math.sin(math.radians(a1)))
        self.o.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{R:.1f},{R:.1f} 0 0 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{c}" stroke-width="1"/>')
        if txt:
            am = math.radians((a0 + a1)/2); self.label(txt, ((x + (R + 16)*math.cos(am) - self.ox)/self.S, (y - (R + 16)*math.sin(am) - self.oy)/self.S), size, dy=size*0.5)
    def lattice(self, x0, y0, x1, y1, c, w=0.6, dash='3 4'):
        s3 = 3**0.5
        ys = [1 + k*s3/2 for k in range(-12, 14)]
        for y in ys:
            if y0 <= y <= y1: self.line((x0, y), (x1, y), c, w, dash)
        for k in range(-20, 24):  # lines through (k, 1) at 60 and 120
            for sgn in (1, -1):
                # x = k + sgn*(y-1)/s3
                pa = (k + sgn*(y0 - 1)/s3, y0); pb = (k + sgn*(y1 - 1)/s3, y1)
                self.line(pa, pb, c, w, dash)
    def svg(self, W, H):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{self.st["bg"]}"/>' + ''.join(self.o) + '</svg>'
def kit_panel(style, W=424, H=560):
    st = STY[style]; S = 92; pen = Pen(S, 20 - 0.0*S, -20, style)
    # frame for the mark: u range x 0.2..4.4, y 0.3..4.9
    pen.ox = 40 - 0.5*S; pen.oy = 30 - 0.4*S
    pen.o.append(f'<clipPath id="c{style}"><rect x="0" y="0" width="{W}" height="{int(H*0.70)}"/></clipPath><g clip-path="url(#c{style})">')
    pen.lattice(-1, -1, 7, 6, st['con'])
    pen.o.append('</g>')
    pen.poly(MK, st['objfill'], st['obj'], 2.0)
    for p in PURE: pen.point(p, st['pt'])
    # subdivision ticks on the top edge (quarters of 1u)
    for k in range(1, 4):
        x = 2 + k/4; pen.line((x, 1), (x, 0.88), st['dim'], 1)
    s3 = 3**0.5; yb = 1 + 1.5*s3
    pen.dim((1.5, yb), (2.5, yb), -0.32, '1u', 12)
    pen.dim((1.0, yb), (2.98, yb), -0.78, '1.98u', 12)
    pen.dim((2.98, 1), (2.98, 3.6125), 0.5, '2.612u', 12)
    # stroke thickness: long-arm edges extended above the top edge, measured square to them
    for base in ((2, 1), (3, 1)):
        pen.line(base, (base[0] + 0.5*0.95, base[1] - s3/2*0.95), st['con'] if style != 'lattice' else GRAPHITE, 0.8, '4 3')
    q = (2 + 0.5*0.62, 1 - s3/2*0.62); r = (q[0] + 0.75, q[1] + 0.433)
    pen.dim(q, r, 0.0, '0.866u', 11, ext=False)
    # 60 degrees outside the top-left corner, between the top edge extended and the long arm's outer edge
    pen.line((2, 1), (1.25, 1), st['con'] if style != 'lattice' else GRAPHITE, 0.8, '4 3')
    pen.arc((2, 1), 0.55, 180, 240, '60°', 12)
    # assembly sequence strip
    y0 = H*0.72; seq = []
    sx = 0.30*S; offs = [20, 150, 290]
    rh = [(2, 1), (3, 1), (2.5, 1 + s3/2), (1.5, 1 + s3/2)]
    long_ = [(2, 1), (3, 1), (2, 1 + s3), (1, 1 + s3)]
    short = [(1, 1 + s3), (2, 1 + s3), (2.5, 1 + 1.5*s3), (1.5, 1 + 1.5*s3)]
    for n, parts in enumerate([[rh], [long_], [long_, short]]):
        p2 = Pen(sx*1.25, offs[n] - 0.6*sx*1.25, y0 - 0.6*sx*1.25 + 10, style)
        for q in parts: p2.poly(q, st['objfill'] if style != 'blueprint' else None, st['obj'], 1.3)
        pen.o += p2.o
        pen.label(['1  rhombus u', '2  long arm, 2u', '3  short arm, 1u'][n], ((offs[n] - pen.ox)/S, (y0 + 132 - pen.oy)/S), 11, anchor='start')
        if n < 2: pen.o.append(f'<text x="0" y="0"/>')
    for x in (126, 266):
        pen.o.append(f'<path d="M{x},{y0+60} l14,0 m-5,-4 l5,4 l-5,4" fill="none" stroke="{st["dim"]}" stroke-width="1.2"/>')
    return svg2im(pen.svg(W, H))
def kit():
    names = {'blueprint': 'A · BLUEPRINT: ivory lines on navy, filled arrows', 'pencil': 'B · PENCIL: graphite construction, copper dimensions', 'lattice': 'C · LATTICE-NATIVE: 60° ticks, copper construction points'}
    return hstack([titled(kit_panel(k), names[k], h=24) for k in ['blueprint', 'pencil', 'lattice']], 14, 'white')
if __name__ == '__main__': kit().save('/tmp/s1_kit.png')
