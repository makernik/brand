"""Repo-relative locations for the MakerNik brand generator.

Every script resolves files through this module, so the build works from any checkout
location and from any working directory.  Import it before any vendored round module.
"""
import os, sys

SOURCE = os.path.dirname(os.path.abspath(__file__))        # <repo>/source
LIB = os.path.join(SOURCE, 'lib')                           # vendored round 3-7 modules
DATA = os.path.join(LIB, 'data')                            # vendored round 4 data (pickles, json)
REPO = os.path.dirname(SOURCE)
LOGO = os.path.join(REPO, 'logo')                           # generated: svg, png, small, favicon, app-icons, contact sheet
FIGURES = os.path.join(REPO, 'guidelines', 'figures')       # generated: guideline figures
FONTS = os.path.join(REPO, 'fonts')
SPACE_GROTESK = os.path.join(FONTS, 'SpaceGrotesk-VariableFont_wght.ttf')          # wordmark (outlined)
SPACE_MONO = os.path.join(FONTS, 'labels', 'SpaceMono-Regular.ttf')               # labels on the figures only
PLEX = os.path.join(FONTS, 'ibm-plex')                                           # IBM Plex Sans (variable), Sans Condensed Medium, Mono Regular/Medium

SYSTEM = os.path.join(SOURCE, 'system')                                          # identity system generator (v1.1)
PATTERNS = os.path.join(REPO, 'patterns')                                        # generated: pattern tiles, verification
SEAL_REF = os.path.join(REPO, 'explorations', 'reference', 'seal')               # generated: seal files, reference only (v1.3.0)
TOKENS = os.path.join(REPO, 'tokens')                                            # generated: colour and type tokens
TEMPLATES = os.path.join(REPO, 'templates')                                      # generated: Open Graph template, drafting-hand artwork

# vendored modules first; source/ after, so its high-resolution fontglyph (48 / 32 segments
# per curve) shadows any other copy, exactly as in the original build
for p in (LIB, SOURCE):
    if p in sys.path: sys.path.remove(p)
    sys.path.insert(0, p)
