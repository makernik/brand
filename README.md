# MakerNik brand

The locked foundation of the MakerNik brandmark, version 1.0 (tag `v1.0-mark`).

![makernik horizontal lockup](logo/png/horizontal-on-ivory-2400w.png)

- **Mark:** Long Arm, pointing left ("<"), built on a 60° lattice. Its geometry comes from Mughal jaali and
  Spanish tile logic, not from literal motifs.
- **Wordmark:** Space Grotesk "makernik" (lowercase) with the tuning B letters: a k with arm and leg on 60°
  lines, an r cut, an e terminal cut and an a tail spur. The i dot is round.
- **Parent brand:** MakerNik. **Sub-brand:** NikHelps (not yet designed).

## Logo files

| What | Where |
|---|---|
| Master SVGs (outlined): mark, horizontal, stacked | [logo/svg/](logo/svg/) |
| Master PNGs: mark 800 w, horizontal 2400 w, stacked 1600 w | [logo/png/](logo/png/) |
| Hinted small mark, 16 / 24 / 32 / 48 px | [logo/small/](logo/small/) |
| Favicon (`favicon.ico`, PNG sizes, `favicon.svg`) | [logo/favicon/](logo/favicon/) |
| App icons, maskable icons, social avatar | [logo/app-icons/](logo/app-icons/) |
| Overview of the package | [logo/contact-sheet.png](logo/contact-sheet.png) |

Each master comes in navy (transparent), on ivory, reversed (ivory on navy), graphite, black and white.
There is one copper variant, `logo/svg/horizontal-copper-mark-on-ivory.svg`, because copper is an accent only.

Defaults: [horizontal-navy.svg](logo/svg/horizontal-navy.svg) · [stacked-navy.svg](logo/svg/stacked-navy.svg) ·
[mark-navy.svg](logo/svg/mark-navy.svg) · [favicon.ico](logo/favicon/favicon.ico)

## Palette

| Colour | Hex | RGB | Role |
|---|---|---|---|
| Ink navy | `#192A3A` | 25, 42, 58 | Primary |
| Copper | `#9B6347` | 155, 99, 71 | Accent only |
| Warm ivory | `#E9E4DA` | 233, 228, 218 | Light background, reversed foreground |
| Graphite | `#41464A` | 65, 70, 74 | One-colour neutral |

Machine-readable: [tokens/colors.json](tokens/colors.json) and [tokens/colors.css](tokens/colors.css) (CSS custom properties).

## Usage rules (summary)

Unit **u** is the mark's rhombus side.

- Clear space: 1u on every side, measured from the ink.
- Gap between mark and word: 0.5u.
- Horizontal: mark before the word, mark height = word ascender, baselines aligned.
- Stacked: mark centred above the word on its optical centre, mark height = 1.6 × word ascender.
- Minimum sizes (ink width): screen, horizontal 96 px, stacked 80 px, mark alone 16 px (hinted files).
  Print, horizontal and stacked 18 mm, mark alone 6 mm. Rubber stamp 18 mm; engraving 22 mm horizontal,
  18 mm stacked.
- Don't: point the mark right, mirror or rotate it, recolour it outside the palette, use copper as the
  default, rebuild or re-space the wordmark, or add effects.

Full rules and figures: [guidelines/README.md](guidelines/README.md) and [guidelines/figures/](guidelines/figures/).

## Fonts and licence

- The wordmark is supplied as outlined vector artwork, so no font needs to be installed to use the logo.
- [fonts/SpaceGrotesk-VariableFont_wght.ttf](fonts/SpaceGrotesk-VariableFont_wght.ttf) is the source font of the
  wordmark, unmodified, under the SIL Open Font License 1.1 ([fonts/OFL.txt](fonts/OFL.txt)).
- [fonts/labels/](fonts/labels/) holds Space Mono Regular (OFL 1.1), used only for the labels on the guideline figures.
- The MakerNik logo and brand assets are © 2026 Nik Chaphalkar, all rights reserved; they are not open source.
  See [LICENSE](LICENSE).

## Repository layout

```
logo/           final master files: svg, png, small, favicon, app-icons, contact sheet
source/         generator scripts (source/lib/ = vendored modules from rounds 3–7)
tokens/         colour tokens (JSON, CSS)
fonts/          Space Grotesk (+ OFL); labels/ Space Mono (+ OFL)
guidelines/     usage rules and figures
explorations/   contact sheets of rounds 1–10 with an index and Page links
```

## Regenerating the logo files

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r source/requirements.txt
python source/build_final.py
```

This rebuilds `logo/` (svg, png, small, favicon, app-icons, contact sheet) and `guidelines/figures/` from the
fonts in `fonts/`. The output was checked byte for byte against the locked v1.0 package. Paths are relative to
the repository, so it works from any checkout location and any working directory.

## History

The explorations that led here are indexed in [explorations/index.md](explorations/index.md).
