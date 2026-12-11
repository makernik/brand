"""Rebuild the MakerNik identity system (v1.1) from the fonts and logo masters in this repository.

    python source/system/build_system.py

Writes tokens/ (colours, type scale), patterns/ (pattern tiles, verification), explorations/reference/seal/ (seal files, reference only),
templates/ (Open Graph SVG + PNG, drafting-hand artwork) and the system figures in guidelines/figures/.
The locked v1.0 logo files in logo/ are only read, never written. Paths are relative to the repository."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import paths
from common import *
import tokens, p_svg, templates, social
import s_draft, s_type, s_color, s_pat, tech, story, s_ui, s_app
from story import verify_seal

FIG = paths.FIGURES
FIGURES = ['system-drafting-hand', 'system-drafting-legibility', 'system-type', 'system-colour', 'system-seal',
           'system-pattern-family', 'system-pattern-composition', 'system-technical-kit', 'system-storyboard',
           'system-storyboard-alternatives', 'system-ui', 'system-applications', 'system-applications-2']

def verification():
    v = s_pat.verification()
    sv = verify_seal()
    sv['ok'] = sv['gaps'] == 0 and sv['overlaps'] == 0 and abs(sv['union_area'] - sv['window_area']) < 1e-6 and abs(sv['sum_area'] - sv['window_area']) < 1e-6
    v['jaali-seal (3 marks + hexagon: jaali repeating unit, story frames 5-7, OG, card, tag)'] = sv
    tiles = {}
    for stem, nm, idx, fam, label in p_svg.PATTERNS: tiles[stem] = p_svg.check_tile(nm, idx)
    return v, tiles

def build():
    for d in (paths.TOKENS, paths.PATTERNS, paths.TEMPLATES, FIG): os.makedirs(d, exist_ok=True)
    tokens.write_colors(paths.TOKENS); tokens.write_type(paths.TOKENS); tokens.write_spacing(paths.TOKENS)
    p_svg.write_patterns(paths.PATTERNS)
    # v1.3.0: the seal is retired as a standalone emblem; its files are reference only
    os.makedirs(paths.SEAL_REF, exist_ok=True)
    for mode in ('two-colour', 'navy', 'reversed'):
        open(os.path.join(paths.SEAL_REF, f'seal-{mode}.svg'), 'w').write(p_svg.seal_svg(mode))
    s_color.two_colour().save(os.path.join(paths.SEAL_REF, 'system-seal.png'))
    v, tiles = verification()
    json.dump(dict(note='Each tiling is an exact cover of a periodic lattice torus (every cell covered exactly once: 0 gaps, 0 overlaps) '
                        'and is checked again in an 18u x 14u window (union area = sum of piece areas = window area). '
                        'rectangular_tiles: the seamless rectangular SVG tile of each pattern, checked the same way (pieces counted once).',
                   tilings=v, rectangular_tiles=tiles),
              open(os.path.join(paths.PATTERNS, 'verification.json'), 'w'), indent=2, default=list)
    templates.build(paths.TEMPLATES)
    social.build(os.path.join(paths.TEMPLATES, 'social'))
    figs = {
        'system-drafting-hand': s_draft.sheet(), 'system-drafting-legibility': s_draft.legibility(), 'system-type': s_type.sheet(),
        'system-colour': s_color.palette_sheet(), 'system-seal': s_color.seal_in_pattern(), 'system-pattern-family': s_pat.family(),
        'system-pattern-composition': s_pat.composition(), 'system-technical-kit': tech.kit(), 'system-storyboard': story.storyboard(),
        'system-storyboard-alternatives': story.alternatives(), 'system-ui': s_ui.ui_sheet_light(),
        'system-applications': s_app.apps_sheet(), 'system-applications-2': s_app.apps_sheet2(),
    }
    for k, im in figs.items(): im.save(os.path.join(FIG, f'{k}.png'))
    return figs

if __name__ == '__main__':
    figs = build()
    for k, im in figs.items(): print(k, im.size)
