# Changelog

## v1.1-system — 2026-12-09

Identity system from round S1, locked by Nik. The mark and wordmark are unchanged from v1.0.

Added
- `tokens/colors.json` and `tokens/colors.css`: the four core brand colours (unchanged, now marked as core)
  plus supporting UI colours: copper-text, copper-light, copper-tint, surfaces, text steps, primary and
  secondary button states, link states, focus ring, status colours and MazeMaker colours, with computed
  WCAG contrast pairs.
- `tokens/type-scale.json` and `tokens/type-scale.css`: one type system for site, app and MazeMaker.
- `fonts/ibm-plex/`: IBM Plex Sans (variable), IBM Plex Sans Condensed Medium, IBM Plex Mono Regular and
  Medium, with OFL.txt.
- `patterns/`: verified pattern tiles for the jaali, star and weave families (navy/ivory and one-colour
  carved), the seal emblem (two-colour, navy, reversed), verification results and a README.
- `templates/`: Open Graph 1200 × 630 template (outlined SVG and example PNG) and drafting-hand artwork.
- `guidelines/identity-system.md` and 13 system figures in `guidelines/figures/`.
- `source/system/`: generator for all of the above (`python source/system/build_system.py`).
- S1 entry in `explorations/index.md`.

Decisions
- Light theme only: no dark mode at launch, and no dark palette or dark tokens in this repository.
- One type system everywhere: Space Grotesk 500 headings, IBM Plex Sans body and UI, Plex Mono labels,
  Plex Sans Condensed 500 annotations. Fraunces is dropped from MazeMaker.
- The "left only" rule applies to lockups; patterns may use all rotations of the mark.

## v1.0-mark

Locked mark (Long Arm, pointing left) and master lockup package: logo files, colour tokens, guidelines.
