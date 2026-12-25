# Sunshine in My Bag: Style Guide

## About
Sunshine in My Bag is a nonprofit, with a club branch at UNC-Chapel Hill, that gives care packages to women going through chemotherapy.

## Principle
**Lead with the work.** Patients, deliveries and results come first. Pink identifies us; it does not decorate the page. If an element would look at home in a candy store, leave it out. Warmth comes from the people in the photos, soft blush backgrounds and a few hand-drawn touches.

Every page should answer three questions quickly: what we do, what it has achieved, and how to give.

### What we took from other cancer nonprofits
- **National Breast Cancer Foundation:** a real photo and a short statement first, then a plain mission statement, then proof of trust before the larger ask.
- **Living Beyond Breast Cancer:** Donate as a solid block in the corner of the header; serif headlines on quiet neutral backgrounds.
- **Susan G. Komen:** results stated as countable numbers, and donations tied to what they do for patients. (From its published impact pages; its home page could not be opened for review.)

## Color

| Name | Hex | Use |
|---|---|---|
| White | `#FFFFFF` | Header, photo mats |
| Blush | `#FCEFF3` | Hero text side, page headings |
| Paper | `#FBF8F6` | Page background |
| Tint | `#F8E3EA` | One quiet section per page at most |
| Berry | `#A8195A` | Donate, links, the donate band |
| Dark Berry | `#7F1043` | Hover on Berry |
| Plum | `#3D1228` | Text, impact band, footer |
| Soft Plum | `#6B4A5A` | Captions |
| Rose | `#F08CAE` | Hand-drawn line under headings, never text |
| Petal | `#F8BFD0` | Small text and numbers on Plum only |
| Line | `#DCCBD1` | Thin dividing rules |

- Berry means "give" or "go". Do not use it as decoration.
- Yellow (`#F6C453`) appears only in the logo and the care-package drawings.
- No gradients. Blush and Tint are the only large pink areas; keep Paper between them.

## Typography

| Role | Typeface | Web stack |
|---|---|---|
| H1, H2, large numbers | Minion Display | `"Minion Display", "EB Garamond", Georgia, serif` |
| Subheads, nav, names, large intro text | Minion Pro | `"Minion Web", "EB Garamond", serif` |
| Italics (captions, roles) | Palatino Italic | `"Palatino LT", "Palatino Linotype", Palatino, serif` |
| Body, buttons | Franklin Gothic | `"Franklin Gothic Book", "Libre Franklin", sans-serif` |

| Level | Desktop | Mobile |
|---|---|---|
| Impact number | up to 204px | 104px |
| H1 | up to 70px (home 62px) | 40px (home 37px) |
| H2 | up to 46px | 31px |
| H3 | 23px | 23px |
| Body | 18px, line height 1.55 | 17px |

- Tracking: headlines `-0.028em`, subheads `-0.02em`, body `-0.008em`.
- Text is left-aligned. Center only the board portraits and the legal line.
- Minion and Palatino are commercial. Confirm a web license before launch. Their files live in `site/assets/fonts/`, which is not in git.

## Logo
- `assets/logo.svg`: full lockup, for header and print.
- `assets/logo-mark.svg`: hand-drawn bag and sun, for favicon and social avatars.
- The logo and its care-package drawings are the one playful element, so keep everything around them plain.
- Keep clear space of half the mark's width. Use on white or Paper. Do not stretch or recolor. The home page animation below is the only one.

## Donating
- The header Donate block stays on screen on every page and every device.
- The home page hero has a Donate button, and every page ends with the Berry donate band.
- Every Donate link goes straight to the Givebutter form, with no page in between.
- Say "Donate". Do not disguise the ask or add urgency we can't back up.
- Do not say what a dollar amount buys until we have real costs.

## Impact numbers
Use these everywhere, and update them in one pass.

| Number | Meaning |
|---|---|
| Over 1,000 | Care packages delivered |
| Over 100 | Chemotherapy patients surveyed |
| Over 80 | Students in the UNC-Chapel Hill club |
| 2020 | Registered nonprofit since |

One number leads and the rest support it. Do not give them equal weight.

## Layout
- Max content width 1200px. The hero photo runs to the edge of the screen.
- Home page order: hero, impact, how the work happens, what is inside, founder quote, club, donate.
- Separate items with thin rules and space. No cards or outlined boxes.
- Corners: square photos, 3px on buttons.

## Components
- **Primary button:** flat Berry, white text. Hover: Dark Berry.
- **Button on Berry:** white with Berry text.
- **Header:** logo left, links right, Donate block at the far edge.
- **Footer:** Plum, with contact and social links.
- **Hand-drawn line:** Rose, under page titles and one or two section headings per page. It does not move.
- **Photo mat:** 9px white border with a hairline pink edge, straight, no shadow.
- **Partner bar:** one slow row of logos on the Recognition page, with a Pause control.
- **News feature:** large picture or video, outlet logo, the outlet's own headline, date and photo credit.
- **Not used:** awnings, stripes, scallops, floating hearts, sparkles, particles of any kind, tilted frames, text ribbons, button shine, shadows.

## Motion
Smooth and quiet. Motion guides the eye down the page; it never makes anyone wait or competes with a patient's photo.

- **One curve:** every transition uses `--ease`, `cubic-bezier(.45,0,.15,1)`. It eases in, then settles slowly.
- **Speeds:** links and buttons 0.25s, menu, nav underline and page changes 0.4s, sections 0.8s.
- **Packing the bag (home):** eight items hop into the logo once on load, in under four seconds, without hiding the headline, photo or Donate button.
- **Sections:** rise 26px and fade in once, when reached. Lists follow 0.09s apart. Anything on screen at load is never hidden.
- **Headings:** the hand-drawn line draws itself once.
- **Between pages:** the header holds still, its underline glides to the new tab and the page cross-fades (in browsers that support it).
- **Partner bar (Recognition):** 40 seconds per loop. It stops on hover, on keyboard focus and with its Pause control.
- Never take over scrolling, and never loop anything for more than five seconds without a pause control.
- With reduced motion on, all of this is off and the logos become a plain list.

## Imagery
- Real patients, deliveries, members and package contents. No stock photos.
- Show photos straight and uncropped where possible, with a factual caption. Do not name patients.
- Hospital settings are welcome when the photo is ours. They show where the work happens.
- Portraits of recipients only with written consent.

## Voice
- Write our tax status as 501(a) everywhere.
- Plain, specific and calm. Say what happened, how many, and where.
- Speak about "women going through chemotherapy", not "victims" or "sufferers".
- Avoid battle language, pity and exclamation points around patients.
- Make no medical claims, and cite a source for health statistics.

## Accessibility
- Meet WCAG 2.1 AA contrast.
- Visible focus states, alt text on images, tap targets at least 44px.
- Never rely on color alone to carry meaning.
