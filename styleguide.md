# Sunshine in My Bag: Style Guide

> Look and feel follows the [Lush Pink Oven theme](https://dribbble.com/shots/23784752-Bakery-Pink-Shopify-Theme): soft pinks, framed photos, sparkles and striped accents, made calmer and more editorial for a nonprofit.

## About
Sunshine in My Bag is a nonprofit, and a club at UNC, that gives care packages to women going through chemotherapy.

## Vibe
Pink, feminine, professional and eye-catching. Think fashion editorial for the look, established nonprofit for the substance.

- **Fashion:** large photography, elegant serif headlines, generous white space, soft shapes.
- **Professional:** clear navigation, consistent grid, plain language, easy paths to donate and get involved.

## Color

| Name | Hex | Use |
|---|---|---|
| Blush | `#FDE6EE` | Section backgrounds |
| Petal | `#F8BFD0` | Frames, stripes, shapes |
| Rose | `#F08CAE` | Nav band, accents (Plum text only) |
| Berry | `#A8195A` | Buttons, links |
| Plum | `#3D1228` | Headlines, body text, footer |
| Cream | `#FFF9F6` | Page background |
| Sunshine | `#F6C453` | The sun and small highlights (never text on light) |

Text pairs: Plum on Cream, Blush or Rose; Berry on Cream or Blush; Cream on Berry or Plum.

## Typography

| Role | Typeface | Web stack |
|---|---|---|
| Display (H1, H2) | Minion Display | `"Minion Display", "EB Garamond", Georgia, serif` |
| Subheads, nav, names | Minion Pro Semibold | `"Minion Pro", "EB Garamond", serif` |
| All italics (taglines, roles, captions) | Palatino Italic | `"Palatino LT", "Palatino Linotype", Palatino, serif` |
| Body, forms, buttons | Franklin Gothic | `"Franklin Gothic Book", "Libre Franklin", sans-serif` |

- Tight everywhere: display `-0.035em`, Minion subheads `-0.04em`, body `-0.012em`, word spacing `-0.02em` in body, kerning on.
- EB Garamond and Libre Franklin are the Google Fonts fallbacks. Minion and Palatino files live in `site/assets/fonts/`, which is not in git.
- Minion and Palatino are commercial: confirm a web license before launch.

| Level | Desktop | Mobile |
|---|---|---|
| H1 | 68px | 42px |
| H2 | 46px | 32px |
| H3 | 28px | 22px |
| Body | 18px | 16px |

Body line height 1.6, headline line height 1.1.

## Logo
- `assets/logo.svg`: full lockup, for header and print.
- `assets/logo-mark.svg`: hand-drawn bag and sun, for favicon and social avatars.
- Keep clear space of half the mark's width. Use on Cream, Blush or white. Do not stretch or recolor.

## Motifs
- Scalloped or thick Petal photo frames, slightly tilted.
- Four-point sparkles, used sparingly.
- Striped, scalloped awning that fades out of the header, with no shadow.
- Hand-drawn lines that echo the logo.

## Layout
- Max content width 1200px, 12-column grid (1 column on mobile).
- Spacing on an 8px scale. Sections get 96px vertical padding (56px on mobile).
- Alternate Cream and Blush sections.
- Pill shape for buttons, small 6px corners on photo frames.

## Components
- **Primary button:** flat Berry pill, white text, no shadow. Hover: Plum fill.
- **Secondary button:** Berry outline and text. Hover: Blush fill.
- **No cards:** use type, space and photos. No boxed panels with colored edges.
- **Header:** logo left, links center or right, "Donate" button always visible.
- **Footer:** Plum background, Cream text, contact and social links.

## Imagery
- Warm, natural light; real members, packages and package contents.
- Portraits of recipients only with written consent.
- Avoid clinical or hospital-stock imagery.

## Voice
- Warm, direct and hopeful.
- Speak about "women going through chemotherapy", not "victims" or "sufferers".
- Avoid battle language by default; not everyone relates to it.
- Make no medical claims.

## Accessibility
- Meet WCAG 2.1 AA contrast.
- Visible focus states, alt text on images, tap targets at least 44px.
- Never rely on color alone to carry meaning.
