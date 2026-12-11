# MakerNik brand

The locked MakerNik brandmark (v1.0, tag `v1.0-mark`) and identity system (v1.1, tag `v1.1-system`).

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

## Identity system (v1.1)

The system around the locked mark and wordmark, from round S1. Full rules: [guidelines/identity-system.md](guidelines/identity-system.md).

- **Drafting type:** the lattice narrow single-stroke hand, as SVG artwork ([templates/drafting-hand/](templates/drafting-hand/)).
- **Type:** one system everywhere: Space Grotesk 500 for headings, IBM Plex Sans for body and UI, Plex Mono for labels,
  Plex Sans Condensed 500 for annotations. Fraunces is dropped from MazeMaker.
- **Colour:** the four core brand colours plus supporting UI colours (copper-text, surfaces, interactive states,
  status colours, MazeMaker colours), with computed contrast ratios. Light theme only: no dark mode at launch.
- **Patterns:** jaali, star and weave families, verified in code ([patterns/](patterns/)). The seal is retired as a standalone emblem and kept as reference only ([explorations/reference/seal/](explorations/reference/seal/)).
- **Templates:** Open Graph 1200 × 630 ([templates/](templates/)) and social profile templates (seven files) ([templates/social/](templates/social/)).

| What | Where |
|---|---|
| Colour tokens (JSON, CSS), core and supporting | [tokens/colors.json](tokens/colors.json), [tokens/colors.css](tokens/colors.css) |
| Type scale (JSON, CSS) | [tokens/type-scale.json](tokens/type-scale.json), [tokens/type-scale.css](tokens/type-scale.css) |
| IBM Plex fonts (OFL 1.1) | [fonts/ibm-plex/](fonts/ibm-plex/) |
| Pattern tiles | [patterns/](patterns/) |
| Seal files, reference only (retired as an emblem) | [explorations/reference/seal/](explorations/reference/seal/) |
| Identity system guidelines and figures | [guidelines/identity-system.md](guidelines/identity-system.md), [guidelines/figures/](guidelines/figures/) |
| Open Graph template and drafting-hand artwork | [templates/](templates/) |
| Social profile templates (LinkedIn, X, YouTube, Facebook, GitHub) | [templates/social/](templates/social/) |
| Change history | [CHANGELOG.md](CHANGELOG.md) |

## Fonts and licence

- The wordmark is supplied as outlined vector artwork, so no font needs to be installed to use the logo.
- [fonts/SpaceGrotesk-VariableFont_wght.ttf](fonts/SpaceGrotesk-VariableFont_wght.ttf) is the source font of the
  wordmark, unmodified, under the SIL Open Font License 1.1 ([fonts/OFL.txt](fonts/OFL.txt)).
- [fonts/labels/](fonts/labels/) holds Space Mono Regular (OFL 1.1), used only for the labels on the guideline figures.
- [fonts/ibm-plex/](fonts/ibm-plex/) holds IBM Plex Sans (variable), IBM Plex Sans Condensed Medium and IBM Plex Mono Regular
  and Medium (OFL 1.1, Reserved Font Name "Plex"), the body, label and annotation faces of the identity system.
- The MakerNik logo and brand assets are © 2026 Nik Chaphalkar, all rights reserved; they are not open source.
  See [LICENSE](LICENSE).

## Repository layout

```
logo/           final master files: svg, png, small, favicon, app-icons, contact sheet
source/         generator scripts (source/lib/ = vendored modules from rounds 3–7)
tokens/         colour tokens (JSON, CSS) and type scale (JSON, CSS)
fonts/          Space Grotesk (+ OFL); labels/ Space Mono (+ OFL); ibm-plex/ IBM Plex Sans, Condensed, Mono (+ OFL)
patterns/       verified pattern tiles (jaali, star, weave), verification results
explorations/reference/seal/  seal files, reference only (retired as a standalone emblem)
templates/      Open Graph 1200 × 630 template, social profile templates (templates/social/), drafting-hand artwork
guidelines/     usage rules and figures (logo); identity-system.md and the system figures
explorations/   contact sheets of rounds 1–10 and S1 with an index and Page links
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

## Regenerating the identity system

```sh
python source/system/build_system.py
```

(Same virtual environment as above.) This rebuilds `tokens/`, `patterns/`, `templates/` and the `system-*.png`
figures in `guidelines/figures/`. It reads the locked logo SVGs in `logo/svg/` and never writes to `logo/`.

## History

The explorations that led here are indexed in [explorations/index.md](explorations/index.md).
