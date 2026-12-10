# Templates (v1.1)

## Open Graph, 1200 × 630

- [og-1200x630.svg](og-1200x630.svg): the template. The lockup, tagline (Space Grotesk 500, outlined) and
  address (drafting hand) are vector outlines, so it renders the same without any font installed.
  To change the text, edit the `<g id="tagline">` and `<g id="address">` groups by regenerating
  (`python source/system/build_system.py`) or in a vector editor.
- [og-example-1200x630.png](og-example-1200x630.png): the example render. The tagline is placeholder copy.

Spec: [../guidelines/identity-system.md](../guidelines/identity-system.md#8-open-graph-template-1200--630).

## Drafting hand

[drafting-hand/](drafting-hand/): the lattice narrow single-stroke hand (locked) and the constructed-outline
version (large engraving and signage). Each has a specimen sheet and one SVG per glyph (lowercase, figures,
symbols), x-height 100 units, baseline at y = 140. Transparent background, navy strokes.
The hand is artwork, not a font; for live text use IBM Plex Sans Condensed 500.
