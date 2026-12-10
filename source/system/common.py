import io, math, cairosvg
from PIL import Image, ImageDraw, ImageFont
NAVY, IVORY, COPPER, GRAPHITE = '#192A3A', '#E9E4DA', '#9B6347', '#41464A'
import os, sys
_SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _SRC not in sys.path: sys.path.insert(0, _SRC)
import paths
OUT = paths.REPO   # repository root (patterns/, tokens/, templates/, guidelines/figures/ live here)
def F(n): return ImageFont.truetype(paths.SPACE_MONO, n)   # labels on the figures
def svg2im(s, w=None):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=w) if w else cairosvg.svg2png(bytestring=s.encode()))).convert('RGB')
def titled(im, title, bar=NAVY, fg=IVORY, h=26):
    out = Image.new('RGB', (im.width, im.height + h), bar); out.paste(im, (0, h))
    ImageDraw.Draw(out).text((10, 5), title, fill=fg, font=F(13)); return out
def hstack(ims, gap=12, bg='white', pad=0):
    W = sum(i.width for i in ims) + gap*(len(ims)-1) + 2*pad; H = max(i.height for i in ims) + 2*pad
    o = Image.new('RGB', (W, H), bg); x = pad
    for i in ims: o.paste(i, (x, pad)); x += i.width + gap
    return o
def vstack(ims, gap=12, bg='white', pad=0):
    W = max(i.width for i in ims) + 2*pad; H = sum(i.height for i in ims) + gap*(len(ims)-1) + 2*pad
    o = Image.new('RGB', (W, H), bg); y = pad
    for i in ims: o.paste(i, (pad, y)); y += i.height + gap
    return o
def fitw(im, w): return im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    c = [x/12.92 if x <= 0.04045 else ((x + 0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0] + 0.7152*c[1] + 0.0722*c[2]
def cr(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi + 0.05)/(lo + 0.05)
def mix(a, b, t):
    a = a.lstrip('#'); b = b.lstrip('#')
    ca = [int(a[i:i+2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i+2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{round(x + (y - x)*t):02X}' for x, y in zip(ca, cb))
