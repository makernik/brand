# Templates (v1.2.1)

## Open Graph, 1200 × 630

- [og-1200x630.svg](og-1200x630.svg): the template. The lockup, tagline (Space Grotesk 500, outlined) and
  address (drafting hand) are vector outlines, so it renders the same without any font installed.
  To change the text, edit the `<g id="tagline">` and `<g id="address">` groups by regenerating
  (`python source/system/build_system.py`) or in a vector editor.
- [og-example-1200x630.png](og-example-1200x630.png): the example render. 

Spec: [../guidelines/identity-system.md](../guidelines/identity-system.md#8-open-graph-template-1200--630).

## Drafting hand

[drafting-hand/](drafting-hand/): the lattice narrow single-stroke hand (locked) and the constructed-outline
version (large engraving and signage). Each has a specimen sheet and one SVG per glyph (lowercase, figures,
symbols), x-height 100 units, baseline at y = 140. Transparent background, navy strokes.
The hand is artwork, not a font; for live text use IBM Plex Sans Condensed 500.

## Social profile templates

[social/](social/): seven banner and preview files (six templates, plus a desktop preview check), with a [contact sheet](social/contact-sheet.png).
Spec and zones: [../guidelines/identity-system.md](../guidelines/identity-system.md#13-social-v120).

| Template | Size | Kind |
|---|---|---|
| `linkedin-personal-1584x396` | 1584 x 396 | Personal, endorsed |
| `linkedin-company-1512x256` | 1512 x 256 | Brand, full (primary; LinkedIn's current upload spec) |
| `linkedin-company-1128x191` | 1128 x 191 | Brand, full (desktop preview check only) |
| `x-header-1500x500` | 1500 x 500 | Brand, full |
| `youtube-2560x1440` (+ `-guide.png`) | 2560 x 1440 | Personal, endorsed |
| `facebook-personal-851x315` | 851 x 315 | Personal, endorsed |
| `github-social-preview-1280x640` | 1280 x 640 | Brand, full |

- Each `.svg` is the editable source: the lockup and texture are vector outlines, and the text is live
  (`font-family` Space Grotesk 500, IBM Plex Sans 400). Install the fonts from [../fonts/](../fonts/) to open it
  correctly. Edit the text, or regenerate with `python source/system/build_system.py`.
- Each `.png` is the example render, with all text outlined so it does not depend on installed fonts.
- Brand templates (LinkedIn company, X header) carry the provisional MakerNik tagline "Apps and builds from
  the workshop.". The GitHub preview carries a placeholder repo name and description.
- Personal templates (LinkedIn personal, YouTube, Facebook) show "Your positioning line, one or two lines" with a
  "PLACEHOLDER" label: Nik's own positioning line under option A, still to be decided.
