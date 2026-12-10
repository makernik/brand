from common import *
def to_oklab(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    c = [x/12.92 if x <= 0.04045 else ((x + 0.055)/1.055)**2.4 for x in c]
    r, g, b = c
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b; m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b; s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l, m, s = [x**(1/3) for x in (l, m, s)]
    return (0.2104542553*l + 0.7936177850*m - 0.0040720468*s, 1.9779984951*l - 2.4285922050*m + 0.4505937099*s, 0.0259040371*l + 0.7827717662*m - 0.8086757660*s)
def from_oklab(L, a, b):
    l = (L + 0.3963377774*a + 0.2158037573*b)**3; m = (L - 0.1055613458*a - 0.0638541728*b)**3; s = (L - 0.0894841775*a - 1.2914855480*b)**3
    r = 4.0767416621*l - 3.3077115913*m + 0.2309699292*s; g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s; bb = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    f = lambda x: 12.92*x if x <= 0.0031308 else 1.055*x**(1/2.4) - 0.055
    return '#' + ''.join(f'{max(0, min(255, round(f(x)*255))):02X}' for x in (r, g, bb))
def setL(h, L, chroma_k=1.0):
    _, a, b = to_oklab(h); return from_oklab(L, a*chroma_k, b*chroma_k)
def find_L(h, bg, target, darker=True, chroma_k=1.0):
    L0 = to_oklab(h)[0]; best = None
    for k in range(400):
        L = L0 - k*0.001 if darker else L0 + k*0.001
        c = setL(h, L, chroma_k)
        if cr(c, bg) >= target: return c
    return None
