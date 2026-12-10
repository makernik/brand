"""MakerNik colour and type tokens, v1.1 (identity system, round S1, locked).

Light theme only: Nik decided no dark mode at launch, so no dark palette or dark tokens are written.
Writes tokens/colors.json, tokens/colors.css, tokens/type-scale.json and tokens/type-scale.css.
The four core colours are the locked v1.0 brand colours; everything else is a supporting UI colour."""
import json, os
from common import *
from colors import to_oklab

PAPER, STONE, STONE2 = '#F3F0EA', '#DFD9CE', '#D4CDC0'
COPPER_TEXT = '#885236'
COPPER_LIGHT = '#C5896C'
CORE = [
    ('ink-navy', 'Ink navy', NAVY, 'Primary. Default colour of the mark and wordmark; background of reversed versions, favicon and app icons.'),
    ('copper', 'Copper', COPPER, 'Accent only. Used for the mark in one approved variant (horizontal-copper-mark-on-ivory); never the default.'),
    ('warm-ivory', 'Warm ivory', IVORY, 'Light background and reversed foreground (ivory mark and wordmark on navy).'),
    ('graphite', 'Graphite', GRAPHITE, 'One-colour neutral for secondary or subdued use.'),
]
# supporting UI colours: (group, name, value, role)
SUPPORT = [
    ('copper', 'copper-text', COPPER_TEXT, 'Links and small copper-coloured text on ivory, paper or band (AA).'),
    ('copper', 'copper-light', COPPER_LIGHT, 'Copper accent on navy grounds only, e.g. the copper mark of the reversed seal (5.00:1 on navy). Never on ivory.'),
    ('copper', 'copper-tint', mix(IVORY, COPPER, 0.22), 'Pale copper wash for highlights and selection backgrounds; decorative only.'),
    ('surface', 'bg', IVORY, 'Page background (warm ivory, core).'),
    ('surface', 'raised', PAPER, 'Cards, panels, MazeMaker field (paper).'),
    ('surface', 'band', STONE, 'Section bands, secondary-button hover (stone).'),
    ('surface', 'band-strong', STONE2, 'Secondary-button pressed, disabled primary fill (stone strong).'),
    ('surface', 'hairline', mix(IVORY, NAVY, 0.12), 'Decorative dividers and header rule; not a control edge.'),
    ('surface', 'border-control', '#6E7276', 'Input and control outlines (3:1 non-text).'),
    ('surface', 'border-disabled', '#A9A7A1', 'Disabled secondary-button border; decorative.'),
    ('text', 'primary', NAVY, 'Body text and headings (ink navy, core).'),
    ('text', 'secondary', GRAPHITE, 'Secondary text (graphite, core).'),
    ('text', 'tertiary', '#5F6468', 'Meta text, placeholders (AA on ivory).'),
    ('text', 'on-navy', IVORY, 'Text on navy fills, e.g. primary-button label.'),
    ('button-primary', 'fill', NAVY, 'Default fill.'),
    ('button-primary', 'label', IVORY, 'Default label.'),
    ('button-primary', 'hover', '#263748', 'Hover fill.'),
    ('button-primary', 'pressed', '#0B1C2B', 'Pressed fill.'),
    ('button-primary', 'focus-ring', COPPER, 'Focus ring: 2 px, 2 px offset from the button.'),
    ('button-primary', 'disabled-fill', STONE2, 'Disabled fill.'),
    ('button-primary', 'disabled-label', '#6E7276', 'Disabled label.'),
    ('button-secondary', 'border', NAVY, '2 px navy border.'),
    ('button-secondary', 'label', NAVY, 'Navy label; fill transparent.'),
    ('button-secondary', 'hover', STONE, 'Hover fill.'),
    ('button-secondary', 'pressed', STONE2, 'Pressed fill.'),
    ('button-secondary', 'focus-ring', COPPER, 'Focus ring: 2 px, 2 px offset.'),
    ('button-secondary', 'disabled-border', '#A9A7A1', 'Disabled border.'),
    ('button-secondary', 'disabled-label', '#6E7276', 'Disabled label.'),
    ('link', 'text', COPPER_TEXT, 'Link text.'),
    ('link', 'underline', COPPER, '1 px flat-copper underline.'),
    ('link', 'hover-text', NAVY, 'Hover: navy text.'),
    ('link', 'hover-underline', NAVY, 'Hover: 2 px navy underline.'),
    ('link', 'pressed', '#0B1C2B', 'Pressed text.'),
    ('link', 'focus-ring', COPPER, 'Focus ring: 2 px, 2 px offset.'),
    ('focus', 'ring', COPPER, 'Focus ring for all controls: 2 px, 2 px offset (3:1 on ivory).'),
    ('status', 'error', '#A3342A', 'Error text and icons (brick). Replaces MazeMaker red #B91C1C.'),
    ('status', 'success', '#2E6A57', 'Success text and icons (verdigris).'),
    ('status', 'warning', '#7A5A12', 'Warning text and icons (ochre).'),
    ('status', 'info', '#2F5FA7', 'Info text and icons (lapis).'),
    ('maze', 'field', PAPER, 'MazeMaker board background (paper).'),
    ('maze', 'grid-line', mix(PAPER, NAVY, 0.12), 'MazeMaker grid lines; decorative.'),
    ('maze', 'wall', NAVY, 'Maze walls.'),
    ('maze', 'start-exit', COPPER, 'Start and exit markers (flat copper, 3:1 non-text on the field).'),
    ('maze', 'play-ink', '#2F5FA7', 'Player path / ink (lapis). Replaces MazeMaker blue #2563EB (4.08:1, fails AA for text).'),
    ('maze', 'error', '#A3342A', 'Wall hit / error.'),
    ('maze', 'solved', '#2E6A57', 'Solved.'),
]
def _light_dict():
    d = {}
    for g, n, v, r in SUPPORT:
        key = {'button-primary': 'button_primary', 'button-secondary': 'button_secondary'}.get(g, g)
        d.setdefault(key, {})[n] = v
    d['accent'] = {'focus-ring': COPPER, 'copper-text': COPPER_TEXT}
    d['semantic'] = d.pop('status')
    d['button_secondary']['fill'] = 'transparent'
    return d
L = _light_dict()   # light theme tokens, keyed as the S1 sheets expect
def rgb(h): h = h.lstrip('#'); return [int(h[i:i+2], 16) for i in (0, 2, 4)]
def pairs():
    P = []
    def add(fg, bg, use, need, allowed=True):
        r = cr(fg, bg); P.append(dict(fg=fg, bg=bg, use=use, ratio=round(r, 2), need=need, passes=r >= need, allowed=allowed))
    add(NAVY, IVORY, 'body text on ivory', 4.5); add(NAVY, PAPER, 'body text on card', 4.5); add(NAVY, STONE, 'body text on band', 4.5)
    add(GRAPHITE, IVORY, 'secondary text on ivory', 4.5); add(GRAPHITE, STONE, 'secondary text on band', 4.5); add('#5F6468', IVORY, 'tertiary (meta) text on ivory', 4.5)
    add(COPPER_TEXT, IVORY, 'copper-text links on ivory', 4.5); add(COPPER_TEXT, PAPER, 'copper-text on card', 4.5); add(COPPER_TEXT, STONE, 'copper-text on band', 4.5)
    add(COPPER, IVORY, 'flat copper non-text (large text, icons, focus ring, underline) on ivory', 3.0)
    add(COPPER, PAPER, 'flat copper non-text on card', 3.0); add(COPPER, STONE, 'flat copper non-text on band', 3.0)
    add(COPPER, IVORY, 'flat copper as normal text (not allowed)', 4.5, False); add(COPPER, NAVY, 'flat copper on navy (not allowed)', 3.0, False)
    add(COPPER_LIGHT, NAVY, 'copper-light accent on navy', 3.0)
    add(IVORY, NAVY, 'primary button label', 4.5); add(IVORY, '#263748', 'primary button hover label', 4.5); add(IVORY, '#0B1C2B', 'primary button pressed label', 4.5)
    add(NAVY, STONE, 'secondary button hover label', 4.5); add(NAVY, STONE2, 'secondary button pressed label', 4.5)
    add('#6E7276', IVORY, 'input border / control outline on ivory', 3.0); add('#6E7276', PAPER, 'input border on card', 3.0)
    for k, v in (('error', '#A3342A'), ('success', '#2E6A57'), ('warning', '#7A5A12'), ('info', '#2F5FA7')):
        add(v, IVORY, f'{k} text on ivory', 4.5); add(v, PAPER, f'{k} text on card', 4.5)
    add('#B91C1C', IVORY, 'MazeMaker red today (replaced by brick)', 4.5); add('#2563EB', IVORY, 'MazeMaker blue today (replaced by lapis; fails AA for text)', 4.5)
    add(NAVY, PAPER, 'maze walls on field', 3.0); add(COPPER, PAPER, 'maze start/exit on field', 3.0); add('#2F5FA7', PAPER, 'play ink on field', 3.0)
    return P

TYPE = [
    # token, family, weight, desktop size/line, tracking, mobile size/line, use
    ('display', 'display', 500, 56, 60, -0.02, 40, 44, 'Hero headlines'),
    ('h1', 'display', 500, 40, 46, -0.015, 32, 38, 'Page titles'),
    ('h2', 'display', 500, 30, 36, -0.01, 26, 32, 'Section headings'),
    ('h3', 'display', 500, 22, 28, 0, 20, 26, 'Sub-section headings, card titles'),
    ('body-lg', 'text', 400, 18, 28, 0, 18, 28, 'Lead paragraphs'),
    ('body', 'text', 400, 16, 26, 0, 16, 26, 'Body text'),
    ('small', 'text', 400, 14, 21, 0, 14, 21, 'Small text, captions under photos'),
    ('ui', 'text', 500, 15, 20, 0, 15, 20, 'Buttons, navigation, form labels'),
    ('label', 'mono', 400, 13, 18, 0.02, 13, 18, 'Labels, data, metadata'),
    ('caption', 'mono', 400, 12, 16, 0.02, 12, 16, 'Figure captions, fine print'),
    ('annotation', 'annotation', 500, 13, 16, 0.01, 13, 16, 'Drawing annotations; live-text stand-in for the drafting hand'),
]
FAMILIES = {
    'display': ("'Space Grotesk', system-ui, sans-serif", 'Space Grotesk', 500),
    'text': ("'IBM Plex Sans', system-ui, sans-serif", 'IBM Plex Sans', None),
    'mono': ("'IBM Plex Mono', ui-monospace, monospace", 'IBM Plex Mono', 400),
    'annotation': ("'IBM Plex Sans Condensed', 'IBM Plex Sans', sans-serif", 'IBM Plex Sans Condensed', 500),
}
def write_colors(out):
    P = pairs()
    core = [dict(name=n, slug=s, css_variable=f'--makernik-{s}', hex=h, rgb=rgb(h), role=r) for s, n, h, r in CORE]
    sup = [dict(name=n, group=g, css_variable=f'--makernik-{g}-{n}' if not n.startswith(g) else f'--makernik-{n}', hex=v, rgb=rgb(v), tier='supporting', role=r) for g, n, v, r in SUPPORT]
    # css variable names: group-name, but avoid doubling (copper-text -> --makernik-copper-text)
    for e in sup:
        g = e['group']; n = e['name']
        e['css_variable'] = '--makernik-' + (n if n.split('-')[0] == g.split('-')[0] else f'{g}-{n}')
    names = [e['css_variable'] for e in core + sup]; assert len(names) == len(set(names)), names
    doc = dict(brand='MakerNik', version='1.1', theme='light', colors=core,   # v1.0 key, kept: the four core brand colours
               note='Light theme only. Nik decided no dark mode at launch; a dark draft from round S1 exists outside this repository for later.',
               core_colors=core, supporting_colors=sup, contrast_pairs=P,
               rules={
                 'copper-flat': 'Non-text accents, underlines, focus rings (2 px, 2 px offset), icons at 16 px or larger, and large text only (24 px regular or 19 px bold and up). Never body or link text, never on navy (2.98:1).',
                 'copper-text': 'Links and small copper text on ivory, paper or band.',
                 'copper-light': 'Copper accent on navy grounds only.',
                 'metallic-copper': 'Foil or metallic ink is a physical material, not a hex value. Compare against a physical swatch (Pantone 876 C is a starting reference).'})
    json.dump(doc, open(os.path.join(out, 'colors.json'), 'w'), indent=2, ensure_ascii=False); open(os.path.join(out, 'colors.json'), 'a').write('\n')
    L = ['/* MakerNik colour tokens, v1.1 (identity system). Light theme only.',
         '   Core = the four locked v1.0 brand colours. Supporting = UI colours locked in v1.1.',
         '   Contrast ratios: colors.json (contrast_pairs). */', ':root {', '  /* core brand colours (locked v1.0) */']
    for e in core: L.append(f"  {e['css_variable']}: {e['hex']};")
    grp = None
    for e in sup:
        if e['group'] != grp: grp = e['group']; L.append(f'  /* supporting: {grp} */')
        L.append(f"  {e['css_variable']}: {e['hex']};")
    L += ['}', '']
    open(os.path.join(out, 'colors.css'), 'w').write('\n'.join(L))
    return core, sup, P
def write_type(out):
    scale = [dict(token=t, family=f, weight=w, size_px=s, line_px=l, tracking_em=tr, mobile_size_px=ms, mobile_line_px=ml, use=u) for t, f, w, s, l, tr, ms, ml, u in TYPE]
    doc = dict(brand='MakerNik', version='1.1',
               note='One type system everywhere: site, app, MazeMaker (Fraunces dropped). Wordmark is outlined artwork, never live type. The drafting hand is SVG artwork for graphics; Plex Sans Condensed 500 is its live-text stand-in. No uppercase tracked micro-type.',
               licence='All OFL 1.1 (fonts/ and fonts/ibm-plex/).',
               families={k: dict(stack=v[0], name=v[1]) for k, v in FAMILIES.items()},
               breakpoint_desktop_px=768, scale=scale)
    json.dump(doc, open(os.path.join(out, 'type-scale.json'), 'w'), indent=2, ensure_ascii=False); open(os.path.join(out, 'type-scale.json'), 'a').write('\n')
    def rule(e, mob):
        s, l = (e['mobile_size_px'], e['mobile_line_px']) if mob else (e['size_px'], e['line_px'])
        return (f"  --makernik-type-{e['token']}: {e['weight']} {s}px/{l}px var(--makernik-font-{e['family']}); "
                f"--makernik-type-{e['token']}-tracking: {e['tracking_em']}em;")
    L = ['/* MakerNik type scale, v1.1. Load: Space Grotesk 500; IBM Plex Sans 400, 500; IBM Plex Sans Condensed 500; IBM Plex Mono 400.',
         '   Mobile sizes are the defaults; desktop sizes apply from 768 px. */', ':root {']
    for k, v in FAMILIES.items(): L.append(f'  --makernik-font-{k}: {v[0]};')
    for e in scale: L.append(rule(e, True))
    L += ['}', '@media (min-width: 768px) {', '  :root {']
    for e in scale:
        if (e['mobile_size_px'], e['mobile_line_px']) != (e['size_px'], e['line_px']): L.append('  ' + rule(e, False))
    L += ['  }', '}', '']
    open(os.path.join(out, 'type-scale.css'), 'w').write('\n'.join(L))
if __name__ == '__main__':
    os.makedirs(paths.TOKENS, exist_ok=True)
    core, sup, P = write_colors(paths.TOKENS); write_type(paths.TOKENS)
    for e in core + sup: print(e['css_variable'], e['hex'])
    for p in P: print(f"{p['ratio']:>6} {'PASS' if p['passes'] else 'fail'} {p['need']} {p['fg']} on {p['bg']}  {p['use']}")

# ---- spacing scale, v1.1.1 (approved by Nik; additive) -------------------------------------
SPACE = [(1, 4), (2, 8), (3, 16), (4, 24), (5, 32), (6, 48), (7, 64)]
RADIUS = 2
def write_spacing(out):
    scale = [dict(token=f'space-{n}', css_variable=f'--makernik-space-{n}', value_px=v, base_multiple=v//4) for n, v in SPACE]
    doc = dict(brand='MakerNik', version='1.1.1', base_px=4, scale=scale,
               radius=dict(token='radius', css_variable='--makernik-radius', value_px=RADIUS),
               rules={
                 'equal-or-double': 'Gaps within one composition are equal, or one is double the other. Valid pairs: 4/8, 8/16, 16/32, 24/48, 32/64.',
                 'no-1.5x': 'Never put 16 next to 24, or any other pair outside the valid list, in the same composition.',
                 'tokens-only': 'Components use token names only, never raw px or hex values.'})
    p = os.path.join(out, 'spacing.json')
    json.dump(doc, open(p, 'w'), indent=2, ensure_ascii=False); open(p, 'a').write('\n')
    L = ['/* MakerNik spacing scale, v1.1.1. 4 px base.',
         '   Gaps within one composition are equal or one is double the other:',
         '   valid pairs 4/8, 8/16, 16/32, 24/48, 32/64. Never a 1.5x pair such as 16/24. */', ':root {']
    for e in scale: L.append(f"  {e['css_variable']}: {e['value_px']}px;")
    L += [f'  --makernik-radius: {RADIUS}px;', '}', '']
    open(os.path.join(out, 'spacing.css'), 'w').write('\n'.join(L))
