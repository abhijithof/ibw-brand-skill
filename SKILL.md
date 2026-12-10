---
name: ibw-brand
description: Design anything for India Blockchain Week (IBW) on brand - speaker, keynote, sponsor, partner and campaign posts, event covers, banners, stage screens, stories, decks, web pages, tickets, badges, print and venue pieces for IBW, IBW Conference and IBW Demo Day. Holds the official logos, Jost font, colours, gradient and pattern limits, working templates and a brand checker. Use it whenever a request mentions IBW, India Blockchain Week, IBW Conference or Demo Day and the output is something people will see, even if the user only says "make a post for this speaker", "put this sponsor on a banner" or "check if this is on brand".
---

# IBW brand

India Blockchain Week is dark, quiet and confident. One subject in white and full colour on true black, a little light from the crystal at one edge, and nothing else competing.

Three ideas decide every case this file does not cover:

1. **The subject leads.** A face, a name or a partner's logo is the brightest thing on the canvas.
2. **Light stays at the edge.** Colour comes in from one edge and is gone before it reaches the content.
3. **Texture is felt, not read.** The block pattern sits at 2%. If someone points at it, it is too strong.

The most common mistake is too much: a loud gradient and a visible pattern. The team has already rejected that look. When unsure, turn it down.

## How to work

1. **Name the piece and its size.** Use the table below.
2. **Collect the facts.** Names, titles, companies, dates, venue, tier and logos must come from the user or the team. If something is missing, ask. Never invent a speaker, quote, sponsor, date, venue or number.
3. **Look at the matching image** in `assets/examples/`. These are real IBW pieces and the best guide to the feel.
4. **Build it.** If you can run Python, start from a template. Otherwise follow the numbers in `references/formats.md` in your own tool.
5. **Look at the result at full size and at phone size**, then go through the checklist at the end of this file.
6. **Hand over** the file, its size, anything you assumed, and any open decision it touches.

| Piece | Size | Template | Look at | Details |
|---|---|---|---|---|
| Speaker post | 1080x1350, also 1080x1080, 1080x1920, 1600x900 | `speaker-post` | `speaker-post.jpg` | formats.md |
| Keynote post | 1080x1350 | `keynote-post` | `keynote-post.jpg` | formats.md |
| Sponsor or partner post | 1080x1080 | `sponsor-post` | `sponsor-post.jpg` | formats.md |
| Event cover | 1920x1080 | `event-cover` | `event-cover.jpg` | formats.md |
| Campaign post | 1920x1200 | `campaign-post` | `campaign-post.jpg` | formats.md |
| Type-led announcement | 1080x1350, also 1080x1080, 1080x1920, 1600x900 | `announcement` | `sponsor-post.jpg` for the light | formats.md |
| Stage screen | 4608x1536 | none, build from the rules | `stage-keynote.jpg`, `stage-panel.jpg` | formats.md |
| Print and venue | per item | none | `print-photo-op.jpg`, `print-entry-wall.jpg` | print-and-documents.md |
| Deck, web page, document | per item | none | none | print-and-documents.md |

```bash
python scripts/render.py --list                     # every template and its slots
python scripts/render.py speaker-post out.png --size 1080x1080 \
  --set "first=FIRST" --set "last=LAST" --set "role=Role | Company" --set "photo=cutout.png"
python scripts/check.py out.png                     # add --print for venue pieces
```

`render.py` also writes an editable HTML file beside the PNG. A line starting with `FIX:` is a fault to solve, not a warning to pass on. For a layout the templates do not cover, reuse the classes in `templates/ibw.css` instead of writing new effects.

## The rules

### Logo
Full rules, sizes and file list: `references/logo.md`. Read it before placing any logo outside a template.

- Place the files in `assets/logos/`. Never redraw, retype, trace or generate the logo or the crystal, and never ask an image model to draw them: it will get them wrong. Add the real file on top afterwards.
- Default: `ibw2026-main-on-dark`, top-left. Centre it only on sponsor posts, covers, stage screens and backdrops.
- `on-dark` files go on dark backgrounds, `on-light` files on white. The crystal is always in full colour.
- Clear space on every side: 2x, where x is one tenth of the crystal's height. Minimum width 120 px or 30 mm.
- No stretching, recolouring, rotating, outlining, shadows, glows or boxes, and never on a bright colour.

### Colour

| Role | Hex |
|---|---|
| Black: posts, screens, film | `#000000` |
| Ground: documents, web, panels | `#111111` |
| White: logo and type | `#FFFFFF` |
| Surface / Line / Muted text | `#1A1A1A` / `#2B2B2B` / `#9B9B9B` |
| Spectrum, in this fixed order | `#FFF42F` 10%, `#FFA232` 31.25%, `#F450B2` 46.88%, `#3FCBFF` 71%, `#D0D81D` 96% |

About 80% dark, 15% white, 5% colour. The spectrum is never a background, a text fill or a flat panel.

### Light and pattern
How to build them in any tool: `references/light-and-pattern.md`.

| Setting | With a photo or frame | Type-led (sponsor, announcement) |
|---|---|---|
| Strength at the edge | 25% | 50%, the ceiling |
| Reach | gone by 15% of the height | gone by 15% of the height |
| Corner light | none | up to 30% in the bottom corners |

- Yellow and lime fade out at the two ends, otherwise the light turns olive.
- Pattern: white at 2%, never above 3%. Posts and screens only, never on covers, documents or photos. It is optional.
- On a campaign image the light comes from the scene. Add no gradient on top.

### Type
One family: **Jost** (`assets/fonts/`), upright. The italic belongs to the logo. Sizes for a 1080 px wide post:

| Use | Weight | Size | Tracking | Case |
|---|---|---|---|---|
| Name | SemiBold 600 | 104-110 | -2% | capitals |
| Headline | Bold 700 | 96-120 | -2% | capitals |
| Role or detail | Regular 400 | 41 | -1% | sentence |
| Chip | SemiBold 600 | 36-38 | +9% | capitals |
| Kicker | Medium 500 | 30 | +9% | capitals |
| Caption | Regular 400 | 22, Muted | 0 | sentence |

Write roles as `Role | Company`. Keep copy short: one message per piece, no hype words.

### Photos
- Use the real photo of the person, cut out cleanly. Never generate, redraw, restyle or swap a face.
- Choose a photo with complete shoulders. A sleeve cut off by the original frame leaves a hard edge on black.
- Colour on posts, black and white on stage screens. The photo fades to black under the name.

## Not decided yet

As of December 2026 these wait for the team. Use the value shown, and say in your hand-over that it is not final.

| Open point | Use for now |
|---|---|
| Event logo for Conference and Demo Day without the white banner | `stacked`. `oneline` for wide, low spaces. The banner version is what was published in 2026 |
| Gradient at 25% and 50%, pattern at 2% | These limits |
| Print colours | Convert to CMYK and approve a printed proof first |
| One-colour version of the crystal | Does not exist. Ask; do not make one |

**Other editions and events.** The logo files say 2026. For another year, ask for the new file instead of editing the year. The forums held alongside IBW have their own identities and are not covered here.

## Checklist before hand-over

1. Is the subject the first thing you see at phone size?
2. Are the logos the supplied files, undistorted, with clear space, on a dark and calm area?
3. Does the light stop before it reaches the logo type and the headline?
4. Is the pattern hard to notice? Is the background true black on digital pieces?
5. Is everything set in upright Jost, with no text over a face?
6. Is every name, title, company, date and logo exactly as supplied? Check the spelling letter by letter.
7. Does `check.py` pass? It measures colour only, so it does not replace the other six points.

If a request breaks a rule ("make the gradient pop more"), say which rule and offer the nearest version inside it: 50% instead of 25%, a corner light, or a larger subject. If the user still wants it, do it and note that it is off-guide.
