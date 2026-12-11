# MakerNik patterns (v1.3.0)

All patterns are built from Long Arm's 60° lattice. Without its optical tweaks, Long Arm is a hexiamond:
six cells of the triangular lattice whose side is **u**. The pattern files use that pure lattice mark, so
the pieces meet exactly. (The lockup keeps the master with its tiny optical tweaks.)

Patterns may use all six rotations of the mark, so some pieces point right. The "left only" rule applies
to lockups, not to patterns.

## Files

Each pattern comes in two colourways: navy and ivory (`pattern-<name>.svg`) and one colour, carved
(`pattern-<name>-one-colour.svg`, every piece inset by 0.06u so the ivory ground shows as grooves).
Every file is an SVG `<pattern>` tile repeated over a 4 × 3 swatch; the tile size is in the `<pattern>` element.

| Family | File | Pieces per repeat | Symmetry | Use |
|---|---|---|---|---|
| Jaali | [pattern-jaali.svg](pattern-jaali.svg) | 3 marks + 1 hexagon void (the seal) | translations | Everyday repeats, backgrounds, packaging |
| Jaali | [pattern-jaali-rings.svg](pattern-jaali-rings.svg) | 18 marks + 3 hexagon voids | p3 | Medium-density jaali |
| Jaali | [pattern-jaali-knots.svg](pattern-jaali-knots.svg) | 6 marks + 6 hexagon voids | p3 | Sparse jaali |
| Star | [pattern-star.svg](pattern-star.svg) | 6 marks + 18 rhombi | p6 | Large compositions |
| Star | [pattern-star-rosette.svg](pattern-star-rosette.svg) | 6 marks + 18 rhombi | p6 | Large compositions; rosettes appear as negative space |
| Weave | [pattern-weave.svg](pattern-weave.svg) | 12 marks | p6 | Dense textures, engraving fills |
| Weave | [pattern-weave-large.svg](pattern-weave-large.svg) | 36 marks | p6 | Dense textures with a larger repeat |

Recommendation: **jaali** for everyday repeats, **star** for large compositions, **weave** for dense textures.

## Seal (retired as an emblem, v1.3.0)

The seal is the repeating unit of the jaali: three marks at 0°, 120° and 240° closing a hexagon around a
hexagonal void. As a standalone emblem it is retired, because it is too close to an existing hexagonal mark in
our market. The former seal files (`seal-two-colour.svg`, `seal-navy.svg`, `seal-reversed.svg`) are reference
only and now live in [../explorations/reference/seal/](../explorations/reference/seal/). The seal may still
appear inside the jaali patterns and as a passing step mid-animation; never as an avatar, badge, sticker,
stamp, favicon, app icon, standalone graphic, or a held or end frame.

## How the seal is built

1. Take the pure lattice mark (6 cells) pointing left.
2. Copy it twice and turn the copies 120° and 240° about one lattice vertex.
3. The three marks close a perfect hexagon of side 2u around a hexagonal void of side u.
4. Repeat that hexagon (the seal) by the translations (2, 2) and (−2, 4) in lattice coordinates.
   The result is the jaali screen from round 5.

## Verification

[verification.json](verification.json) holds the results. Two checks are run on every tiling:

1. **Exact cover of a periodic torus.** The tiling is solved on a torus of the triangular lattice with a
   solver (Knuth's Algorithm X). Every torus cell must belong to exactly one piece, so 0 gaps and 0 overlaps.
2. **Window area.** The tiling is expanded into an 18u × 14u window. The union area of the pieces, the sum
   of their areas and the window area must all be equal (252 square units).

The seamless rectangular tiles inside the SVG files are checked the same way (section `rectangular_tiles`).
As a further check, each SVG was rendered and compared with itself shifted by one tile in x and in y: the
mean pixel difference is at most 0.2 (on a 0–255 scale), which is raster rounding.

| Tiling | Lattice cells in the torus | Pieces per repeat | Symmetry | Gaps / overlaps | Result |
|---|---|---|---|---|---|
| weave | 72 | 12 marks | p6 | 0 / 0 | pass |
| weave, large repeat | 216 | 36 marks | p6 | 0 / 0 | pass |
| jaali (seal) | 24 | 3 marks + 1 hexagon | translations | 0 / 0 | pass |
| jaali knots | 72 | 6 marks + 6 hexagons | p3 | 0 / 0 | pass |
| jaali rings | 126 | 18 marks + 3 hexagons | p3 | 0 / 0 | pass |
| star | 72 | 6 marks + 18 rhombi | p6 | 0 / 0 | pass |
| star rosette | 72 | 6 marks + 18 rhombi | p6 | 0 / 0 | pass |
| seal (jaali repeating unit) | 24 | 3 marks + 1 hexagon | translations | 0 / 0 | pass |

Regenerate with `python source/system/build_system.py` from the repository root.
