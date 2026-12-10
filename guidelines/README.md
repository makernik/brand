# makernik final master lockup package

Mark: Long Arm, pointing left ("<"), the round 5 optical master LA-B turned 60 degrees.
Wordmark: Space Grotesk Medium (OFL), lowercase "makernik", round 9 tuning B letters:
- k: stem kept, arm and leg are straight bands at 60 and 120 degrees, 0.92 x stem wide (arm leaves the stem at 0.28 x-height, leg branches from the arm at 0.5 x-height).
- r: terminal cut 54 units on a 60 degree line. e: terminal cut on a 60 degree line. a: tail spur cut on a 60 degree line.
- i dot: the font's round dot. There is no hexagon dot anywhere in this package.
- kerns after r -34, a -6, e -12 (font units, 1000 per em), tracking +0.02 em.
Right-pointing mark: dropped (reads like a shell prompt). Not in the package, shown only as a don't.

## Units
u = the mark's rhombus side. Mark box 1.98u wide x 2.612u tall. Both strokes are 0.866u thick.
In every SVG, 1 unit = 0.01 u of that lockup's own mark. viewBox includes 1u of clear space on every side.

## Rules
- Clear space: 1u on every side, measured from the ink (lockup, or mark alone).
- Mark to word gap: 0.5u, measured between the mark's box and the word's box.
- Horizontal: mark before the word, mark height = word ascender (2.612u), baselines aligned.
- Stacked: mark centred above the word on its optical centre, mark height = 1.6 x the word ascender.
- Minimum sizes, measured on ink width (no clear space):
  - screen: horizontal 96 px (120 px recommended), stacked 80 px (100 px recommended), mark alone 16 px with the hinted files in small/.
  - print: horizontal 18 mm, stacked 18 mm, mark alone 6 mm.
  - rubber stamp: horizontal 18 mm, stacked 18 mm. Engraving: horizontal 22 mm, stacked 18 mm.
  The stamp and engrave figures come from the round 10 simulation (ink spread 0.12 mm, minimum cut 0.25 mm); a finer-step run of the same simulation on this wordmark gives 15 / 22 / 15 / 17 mm (horizontal stamp, horizontal engrave, stacked stamp, stacked engrave). The screen minimums, the print minimums and the mark-alone 6 mm are judged from renders, not simulated.

## Folders (in this repository)
../logo/svg/        outlined master SVGs: mark, horizontal, stacked x navy (transparent), on-ivory, reversed, graphite, black, white; plus horizontal-copper-mark-on-ivory.svg (the one copper variant)
../logo/png/        the same masters as PNG (mark 800 w, horizontal 2400 w, stacked 1600 w)
../logo/small/      hinted mark PNGs at 16, 24, 32, 48 px: navy-on-ivory, ivory-on-navy, navy and ivory (transparent)
../logo/favicon/    favicon.ico (16, 24, 32, 48 px, hinted, ivory mark on navy tile), favicon-16x16.png, -32x32, -48x48, favicon.svg
../logo/app-icons/  full-bleed navy squares with the ivory mark: 1024 to 72 px, 48 px hinted, maskable 512 and 192, social avatar 800, plus rounded and circle previews
figures/            the figures used on the Page (final-lockup, construction, clearspace, colours, minimum sizes, small sizes, app icons, do's and don'ts)
../logo/contact-sheet.png   the overview of the package
../source/          scripts that build everything (`python source/build_final.py` from the repository root); vendored round 3 to 7 modules are in ../source/lib/
