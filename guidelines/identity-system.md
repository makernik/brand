# MakerNik identity system (v1.1)

The visual identity system around the locked mark and wordmark, from round S1 (locked by Nik).
The mark (Long Arm, pointing left) and the wordmark (Space Grotesk, tuning B) are unchanged from v1.0.

Exploration Page: [MakerNik identity system: round S1](https://cursor.com/canvas/store-c8fd07e1-c453-4a10-92d3-332b1e5f1f39/61c9e206-dc7f-4516-8ab2-c14a339f3147)

Two decisions Nik added when locking S1:

- **Light theme only.** No dark mode at launch, so this repository has no dark palette or dark tokens.
  A dark draft from S1 exists outside this repository, for later.
- **One type system everywhere** (site, app, MazeMaker): Space Grotesk 500 for headings, IBM Plex Sans for
  body and UI, Plex Mono for labels, Plex Sans Condensed 500 for annotations. Fraunces is dropped from MazeMaker.

Everything is built from Long Arm's 60° lattice. Unit **u** is the mark's rhombus side.

## 1. Drafting type

The drafting hand is **B, lattice narrow single stroke**: width 0.46 x-height, stroke 0.12 x-height,
squared bowls, the k on 60° and 120° lines like the wordmark's k, slashed zero.

![Drafting hands](figures/system-drafting-hand.png)

- Use it as SVG artwork in graphics: annotations, drawing labels, taglines on images, stamps.
  It is not a webfont. For live text, **IBM Plex Sans Condensed 500** is the stand-in.
- It has lowercase, figures and a few symbols (`. , : - · / ° × ± ø #`). No uppercase yet.
- Spacing: normal side bearing 0.16 x-height. Tight spacing (0.09) only from about 11 px x-height up.
- The constructed-outline version (C) is kept for large engraving and signage, from about 24 px x-height.
- m, n, r and k stay distinct: the r arm stops early, so "rn" never reads as "m".

![Drafting legibility](figures/system-drafting-legibility.png)

Artwork: [../templates/drafting-hand/](../templates/drafting-hand/) (specimens and one SVG per glyph).

## 2. Text pairing and type scale

| Role | Face | Weights |
|---|---|---|
| Headings | Space Grotesk | 500 |
| Body and UI | IBM Plex Sans | 400, 500 |
| Labels, data | IBM Plex Mono | 400 |
| Annotations | IBM Plex Sans Condensed | 500 |

All OFL 1.1, in [../fonts/](../fonts/) and [../fonts/ibm-plex/](../fonts/ibm-plex/). The wordmark is outlined
artwork and is never set as live type.

![Type system](figures/system-type.png)

| Token | Face, weight | Desktop size / line | Mobile size / line | Tracking |
|---|---|---|---|---|
| display | Space Grotesk 500 | 56 / 60 | 40 / 44 | −0.02 em |
| h1 | Space Grotesk 500 | 40 / 46 | 32 / 38 | −0.015 em |
| h2 | Space Grotesk 500 | 30 / 36 | 26 / 32 | −0.01 em |
| h3 | Space Grotesk 500 | 22 / 28 | 20 / 26 | 0 |
| body-lg | IBM Plex Sans 400 | 18 / 28 | 18 / 28 | 0 |
| body | IBM Plex Sans 400 | 16 / 26 | 16 / 26 | 0 |
| small | IBM Plex Sans 400 | 14 / 21 | 14 / 21 | 0 |
| ui | IBM Plex Sans 500 | 15 / 20 | 15 / 20 | 0 |
| label | IBM Plex Mono 400 | 13 / 18 | 13 / 18 | +0.02 em |
| caption | IBM Plex Mono 400 | 12 / 16 | 12 / 16 | +0.02 em |
| annotation | IBM Plex Sans Condensed 500 | 13 / 16 | 13 / 16 | +0.01 em |

Sizes in px. Desktop applies from 768 px. No uppercase tracked micro-type.
Tokens: [../tokens/type-scale.json](../tokens/type-scale.json), [../tokens/type-scale.css](../tokens/type-scale.css).

## 3. Colour and contrast

![Colour](figures/system-colour.png)

**Core brand colours (locked v1.0):** ink navy `#192A3A` (primary), copper `#9B6347` (accent only),
warm ivory `#E9E4DA` (light ground), graphite `#41464A` (one-colour neutral).

**Supporting UI colours (v1.1):** for interfaces only; they are not brand colours for the logo.

| Group | Token | Hex |
|---|---|---|
| Copper | copper-text | `#885236` |
| Copper | copper-light (on navy grounds only) | `#C5896C` |
| Copper | copper-tint | `#D8C8BA` |
| Surface | bg (ivory) / raised (paper) / band (stone) / band-strong | `#E9E4DA` / `#F3F0EA` / `#DFD9CE` / `#D4CDC0` |
| Surface | hairline / control edge / disabled edge | `#D0CEC7` / `#6E7276` / `#A9A7A1` |
| Text | primary / secondary / tertiary / on navy | `#192A3A` / `#41464A` / `#5F6468` / `#E9E4DA` |
| Status | error (brick) / success (verdigris) / warning (ochre) / info (lapis) | `#A3342A` / `#2E6A57` / `#7A5A12` / `#2F5FA7` |
| MazeMaker | field / grid line / wall / start-exit / play ink | `#F3F0EA` / `#D9D8D5` / `#192A3A` / `#9B6347` / `#2F5FA7` |

Computed WCAG contrast (4.5:1 for text, 3:1 for large text and non-text graphics):

| Pair | Colours | Ratio | Needs | Result |
|---|---|---|---|---|
| body text on ivory | #192A3A on #E9E4DA | 11.56 | 4.5 | pass |
| body text on card | #192A3A on #F3F0EA | 12.88 | 4.5 | pass |
| body text on band | #192A3A on #DFD9CE | 10.43 | 4.5 | pass |
| secondary text on ivory | #41464A on #E9E4DA | 7.53 | 4.5 | pass |
| secondary text on band | #41464A on #DFD9CE | 6.80 | 4.5 | pass |
| tertiary (meta) text on ivory | #5F6468 on #E9E4DA | 4.72 | 4.5 | pass |
| copper-text links on ivory | #885236 on #E9E4DA | 5.01 | 4.5 | pass |
| copper-text on card | #885236 on #F3F0EA | 5.58 | 4.5 | pass |
| copper-text on band | #885236 on #DFD9CE | 4.52 | 4.5 | pass |
| flat copper non-text (large text, icons, focus ring, underline) on ivory | #9B6347 on #E9E4DA | 3.88 | 3.0 | pass |
| flat copper non-text on card | #9B6347 on #F3F0EA | 4.32 | 3.0 | pass |
| flat copper non-text on band | #9B6347 on #DFD9CE | 3.50 | 3.0 | pass |
| flat copper as normal text (not allowed) | #9B6347 on #E9E4DA | 3.88 | 4.5 | fail (not allowed) |
| flat copper on navy (not allowed) | #9B6347 on #192A3A | 2.98 | 3.0 | fail (not allowed) |
| copper-light accent on navy | #C5896C on #192A3A | 5.00 | 3.0 | pass |
| primary button label | #E9E4DA on #192A3A | 11.56 | 4.5 | pass |
| primary button hover label | #E9E4DA on #263748 | 9.62 | 4.5 | pass |
| primary button pressed label | #E9E4DA on #0B1C2B | 13.64 | 4.5 | pass |
| secondary button hover label | #192A3A on #DFD9CE | 10.43 | 4.5 | pass |
| secondary button pressed label | #192A3A on #D4CDC0 | 9.27 | 4.5 | pass |
| input border / control outline on ivory | #6E7276 on #E9E4DA | 3.83 | 3.0 | pass |
| input border on card | #6E7276 on #F3F0EA | 4.26 | 3.0 | pass |
| error text on ivory | #A3342A on #E9E4DA | 5.38 | 4.5 | pass |
| error text on card | #A3342A on #F3F0EA | 5.99 | 4.5 | pass |
| success text on ivory | #2E6A57 on #E9E4DA | 5.00 | 4.5 | pass |
| success text on card | #2E6A57 on #F3F0EA | 5.57 | 4.5 | pass |
| warning text on ivory | #7A5A12 on #E9E4DA | 5.02 | 4.5 | pass |
| warning text on card | #7A5A12 on #F3F0EA | 5.60 | 4.5 | pass |
| info text on ivory | #2F5FA7 on #E9E4DA | 5.00 | 4.5 | pass |
| info text on card | #2F5FA7 on #F3F0EA | 5.57 | 4.5 | pass |
| MazeMaker red today (replaced by brick) | #B91C1C on #E9E4DA | 5.11 | 4.5 | pass |
| MazeMaker blue today (replaced by lapis; fails AA for text) | #2563EB on #E9E4DA | 4.08 | 4.5 | fail |
| maze walls on field | #192A3A on #F3F0EA | 12.88 | 3.0 | pass |
| maze start/exit on field | #9B6347 on #F3F0EA | 4.32 | 3.0 | pass |
| play ink on field | #2F5FA7 on #F3F0EA | 5.57 | 3.0 | pass |

Copper-text on band (4.52) passes with a thin margin: keep copper links off stone bands where possible.
Metallic copper (foil, metallic ink, real copper) is a physical material, not a hex value. Compare against a
physical swatch; Pantone 876 C is a starting reference. Flat digital copper is a reddish brown, not orange
(OKLCH hue 47°, chroma 0.084).

Tokens: [../tokens/colors.json](../tokens/colors.json), [../tokens/colors.css](../tokens/colors.css).

### Copper usage rules

- **Flat copper `#9B6347`**: large text only (24 px regular or 19 px bold and up), underlines, focus rings,
  and icons or accents at 16 px or larger. Never body or link text (3.88:1 on ivory), never on navy (2.98:1).
- **Copper-text `#885236`**: links and any small copper-coloured text (5.01:1 on ivory).
- **Copper-light `#C5896C`**: copper accents on navy grounds generally (5.00:1 on navy). Never on ivory.
- Copper stays an accent: one copper element per view where possible.

### Seal (retired as an emblem)

![Seal only inside the jaali pattern](figures/system-seal.png)

The **seal** is three marks at 0°, 120° and 240° closing a hexagon around a hexagonal void. It is retired as a
standalone emblem (v1.3.0) because it is too close to an existing hexagonal mark in our market. It is kept as a
reference idea only; the old files are in [../explorations/reference/seal/](../explorations/reference/seal/).
The Long Arm mark and the wordmark are unchanged, and the mark stays one colour.

- **OK:** as the repeating unit inside the patterns (the jaali is built from seals).
- **OK:** as a passing step mid-animation, which does not hold (see section 7).
- **Never:** an avatar, badge, sticker, stamp, favicon, app icon or standalone graphic.
- **Never:** a held frame or an end frame.

## 4. Interactive states (light)

| Control | Default | Hover | Pressed | Focus | Disabled |
|---|---|---|---|---|---|
| Primary button | navy fill, ivory label (11.56) | fill `#263748` (9.62) | fill `#0B1C2B` (13.64) | 2 px copper ring, 2 px offset (3.88) | fill `#D4CDC0`, label `#6E7276` |
| Secondary button | transparent, 2 px navy border, navy label (11.56) | fill `#DFD9CE` (10.43) | fill `#D4CDC0` (9.27) | same ring | border `#A9A7A1`, label `#6E7276` |
| Link | copper-text, 1 px copper underline (5.01) | navy text, 2 px navy underline (11.56) | `#0B1C2B` | same ring | — |

Input outlines use the control edge `#6E7276` (3.83 on ivory). Hairlines `#D0CEC7` are decorative only.

![UI layer](figures/system-ui.png)

## 5. Patterns

![Pattern family](figures/system-pattern-family.png)

Three families, each generated and verified in code ([../patterns/README.md](../patterns/README.md)):

- **Jaali** (mark + hexagon void): everyday repeats.
- **Star** (mark + rhombi): large compositions, where ivory rosettes appear as negative space.
- **Weave** (marks only): dense textures and engraving fills.

The Mughal jaali and Spanish tile influence is in the logic (a structural void; a motif that completes across
tile joints), not in borrowed motifs.

![Pattern composition](figures/system-pattern-composition.png)

**Left-only rule:** "don't point the mark right" applies to **lockups**. Patterns may use all six rotations
of the mark, so some pieces in a pattern point right.

## 6. Technical-drawing kit

![Technical kit](figures/system-technical-kit.png)

The **lattice-native** style (C) on ivory:

- Line weights: object 2 px; dimension 1 px; extension 0.8 px; construction 0.6 px dashed 3/4.
- Dimension terminators: 60° oblique ticks from the lattice.
- Construction points: open circles at lattice vertices, outlined in copper (graphics only, never text).
- Labels in the drafting hand, in u, mm or degrees.
- The blueprint style (A) is only for navy grounds.

## 7. Animation storyboard

![Storyboard](figures/system-storyboard.png)

Construction to tessellation, eight frames, about 7 s:

| Frame | What happens | Time |
|---|---|---|
| 1 | The mark appears | 0–0.6 s |
| 2 | Lattice lines and construction points draw out from the mark | 0.6–1.4 s |
| 3 | Dimensions extend: 1.98u, 2.612u, 60° | 1.4–2.2 s |
| 4 | The mark splits into its 6 cells; one rhombus (u) lights in copper | 2.2–3.0 s |
| 5 | Two more marks rotate in and close the seal. The seal does not hold: it closes and immediately continues outward into the jaali, with no pause | 3.0–3.6 s |
| 6 | Without a pause, the seal repeats outward into the jaali | 3.6–5.0 s |
| 7 | A larger star of seals emerges within the jaali field; the rest of the field fades | 5.0–6.2 s |
| 8 | The field clears and the horizontal lockup resolves | 6.2–7.0 s |

Reduced motion: show frame 8 still. Keep copper to one element per frame. Alternatives: assembly (loaders,
1–1.5 s) and pantograph trace (project intros).

![Storyboard alternatives](figures/system-storyboard-alternatives.png)

## 8. Open Graph template (1200 × 630)

![Open Graph example](../templates/og-example-1200x630.png)

- Ivory field. `horizontal-navy.svg` at 400 px file width (360 px ink, 1u clear space built in), placed at 72, 64.
- Tagline: Space Grotesk 500, 64 px, navy, two lines, at x 80; the line boxes start at y 270 and y 344 (baseline = top + 63 px).
- One 2 px copper dimension line with end ticks below the tagline: the only copper.
- Address (or project detail) in drafting hand B, graphite, x-height 22 px.
- Right: a 420 px wide carved jaali panel, ivory on navy.
- For a project page, swap the tagline for the project title and the panel for that project's drawing.

Files: [../templates/og-1200x630.svg](../templates/og-1200x630.svg) (all text outlined) and
[../templates/og-example-1200x630.png](../templates/og-example-1200x630.png). The tagline is "Apps and
builds from the workshop.", the current provisional MakerNik tagline (live on the site). It replaced the retired
placeholder "Digital and physical maker" in v1.2.1.

## 9. Header and theme colour

- `theme-color`: `#E9E4DA` (ivory), so the browser bar continues the ivory header.
- Desktop header (80 px bar): `logo/svg/horizontal-navy.svg` at 32 px file height (138 px wide, 124 px ink).
- Mobile header (64 px bar): the same file at 28 px (108 px ink, above the 96 px minimum).
- Keep the horizontal lockup on mobile. The mark alone drops the name; it is for icons only.

## 10. Dark mode

Not at launch: light only. A dark draft from round S1 exists outside this repository for later; it is not
part of v1.1.

## 11. Applications

![Applications](figures/system-applications.png)

![Applications](figures/system-applications-2.png)

Placeholder copy throughout. No voice or tagline has been decided.

## 12. Spacing (v1.1.1)

Scale on a 4 px base ([../tokens/spacing.json](../tokens/spacing.json), [../tokens/spacing.css](../tokens/spacing.css)):

| Token | Value |
|---|---|
| `--makernik-space-1` | 4 px |
| `--makernik-space-2` | 8 px |
| `--makernik-space-3` | 16 px |
| `--makernik-space-4` | 24 px |
| `--makernik-space-5` | 32 px |
| `--makernik-space-6` | 48 px |
| `--makernik-space-7` | 64 px |
| `--makernik-radius` | 2 px |

**Equal-or-double rule:** gaps within one composition are equal, or one is double the other. Valid pairs
are 4/8, 8/16, 16/32, 24/48 and 32/64. Never put 16 next to 24, or any other 1.5x pair, in the same composition.

Examples:
- A card with 16 px padding (`space-3`) sits in a layout with a 32 px gap between sections (`space-5`).
- A card with 24 px padding (`space-4`) sits in a layout with a 48 px gap between sections (`space-6`).
- Not allowed: 16 px card padding next to a 24 px gap.

Components use token names only, never raw px or hex values.

## 13. Social (v1.2.0)

### Architecture: option A, "endorsed"

- **Personal profiles lead with Nik.** His avatar is always his headshot. The banner carries his positioning
  line, large, with a small MakerNik lockup lower-right as an endorsement.
- **Company and brand accounts use the full brand:** the circle mark avatar (`logo/app-icons/social-avatar-800.png`),
  the full horizontal lockup and the pattern band.
- **The mark alone** is only for an avatar, a favicon or a small sign-off. It is never the logo on a personal banner.
- **Headshot and mark together** only as a byline on content Nik publishes (carousels, article covers, talk
  slides). The headshot circle and his name go at the top; a small lockup goes at the foot as the sign-off,
  at least 32 px apart. Never put the headshot in or over the mark, and never pair them as an avatar.
- **Why:** LinkedIn favours people, and Nik's credibility is what MakerNik LLC sells.

### Account split (current default, may change)

| Account | Type | Avatar | Banner template |
|---|---|---|---|
| LinkedIn, Nik (profile and posts) | Personal, endorsed | Headshot | `linkedin-personal-1584x396` |
| LinkedIn, MakerNik company page | Brand, full | Circle mark | `linkedin-company-1128x191` |
| X | Brand, full | Circle mark | `x-header-1500x500` |
| YouTube | Personal, endorsed | Headshot | `youtube-2560x1440` |
| Facebook | Personal, endorsed | Headshot | `facebook-personal-851x315` |
| GitHub `makernik` | Brand, full (display name "MakerNik") | Circle mark | `github-social-preview-1280x640` for repo previews |

### Handles and names

- Handle: lowercase `makernik` everywhere. If it is taken on a platform, use `makernikllc`, and use that one
  fallback consistently on every platform.
- In running text the name is "MakerNik". Use "MakerNik LLC" for legal use only.

### Templates

Files are in [../templates/social/](../templates/social/). Each has an SVG source (live text, font-family names)
and a PNG example (text outlined). Brand copy is provisional placeholder text. A contact sheet of all seven files is
[../templates/social/contact-sheet.png](../templates/social/contact-sheet.png).

| Template | Dimensions | Files | Safe and clear zones (px, from top-left) | Notes |
|---|---|---|---|---|
| LinkedIn personal | 1584 x 396 | `linkedin-personal-1584x396.svg`, `.png` | Headshot: keep 0-440 x 200-396 clear. Phone-app photo: keep 274-552 x 200-396 clear. Top 48 px clear (status bar). Content inside x 232-1352. | Positioning line top-left; lockup lower-right on a plate over the texture. Shows the placeholder "Your positioning line, one or two lines" in graphite with a "PLACEHOLDER" label. Name is not on the banner (LinkedIn shows it). |
| LinkedIn company page (primary) | 1512 x 256 | `linkedin-company-1512x256.svg`, `.png` | Page avatar: keep 0-240 x 120-256 clear. | Full horizontal lockup, tagline "Apps and builds from the workshop." in IBM Plex Sans (graphite), navy pattern band. 1512 x 256 is LinkedIn's current Page cover upload spec. |
| LinkedIn company page, desktop preview check | 1128 x 191 | `linkedin-company-1128x191.svg`, `.png` | Page avatar: keep 0-176 x 80-191 clear. | Same design at the desktop render size. A check only: do not upload it, because it is below the 1512 x 256 upload size. |
| X header | 1500 x 500 | `x-header-1500x500.svg`, `.png` | Avatar: keep 0-400 x 300-500 clear. Key content in the central band 1500 x 360 (y 70-430), and x 232-1300 for the mobile side crop. | Full brand. Tagline "Apps and builds from the workshop.", set on two lines. |
| YouTube | 2560 x 1440 | `youtube-2560x1440.svg`, `.png`, `-guide.png` | Key content inside the centred 1546 x 423 safe area (x 507-2053, y 509-931). Texture may fill the canvas. | Personal, endorsed. Shows the placeholder positioning line. The guide PNG overlays the safe, tablet (1855 x 423) and desktop (2560 x 423) areas. The headshot avatar does not overlap the banner, so there is no extra clear zone. |
| Facebook personal | 851 x 315 | `facebook-personal-851x315.svg`, `.png` | Profile photo: keep 0-220 x 160-315 clear. Key content inside the central 560 px (x 145-705), which also fits the central 640 px. | Personal, endorsed. Shows the placeholder positioning line. |
| GitHub social preview | 1280 x 640 | `github-social-preview-1280x640.svg`, `.png` | 48 px margin on all sides. | Full brand. Repo name and description are placeholders. |

Personal headline (option A): under option A the headline on the personal templates (LinkedIn personal, YouTube,
Facebook) is Nik's own positioning copy, not the MakerNik tagline. It is still to be decided. Until then the
templates show "Your positioning line, one or two lines" in graphite (7.53 on ivory, AA) with a graphite
"PLACEHOLDER" label in IBM Plex Mono. The text keeps the size and position of the final line. Remove the label
when the real line is set. The brand templates and the Open Graph template use the MakerNik tagline.

Build rules for the templates:
- Ivory `#E9E4DA` ground, light only. Navy for the lead text, graphite for supporting lines. No copper text; copper
  is not used on these templates except in the YouTube guide overlay (`#885236`, reference only).
- Space Grotesk 500 for the positioning line, the X tagline and repo name; IBM Plex Sans 400 for supporting lines; IBM Plex
  Mono 500 for guide labels. All text meets WCAG AA (navy 11.56 and graphite 7.53 on ivory).
- The lockup is the outlined horizontal lockup with the mark pointing left, never retyped.
- The texture is the jaali tiling from [../patterns/](../patterns/): band-strong `#D4CDC0` marks on ivory
  on personal templates (low contrast, never behind text); ivory marks on navy on brand templates.
- Spacing uses the 4/8/16/24/32/48/64 scale, with at most two gap values per template (g and 2g). Radius is 2 px.
- Platform crop and overlap figures are approximations: LinkedIn publishes only the sizes, and the zones above
  come from live measurements and third-party guides, taken conservatively. Check on a phone after uploading.

## NikHelps

The lattice, the seal, the drafting hand and the functional colours can be re-weighted for a practical repair
sub-brand without a new geometry. Nothing NikHelps-specific is designed here.
