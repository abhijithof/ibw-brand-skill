# Light and pattern

The colours come from inside the crystal. They are used as light, not as paint.

## Four forms

Pick one. A thin frame can share a layout with a top light, and type-led posts pair a top light with a corner light.

| Form | Build | Use on |
|---|---|---|
| Thin frame | 3 px spectrum line at 70% opacity, 42 px in from the edge, corner radius 22 px, no glow | Speaker posts |
| Top light | Spectrum along the top edge, strongest at the edge, gone by 15% of the height | Most posts |
| Corner light | Green left, blue centre, orange right, rising from the bottom edge at 30% or less | Sponsor posts, announcements |
| Light from the photo | Nothing added | Campaign images, covers |

A keynote post uses one soft yellow-orange patch behind a shoulder, under 30%.

## Top light in any tool (Figma, Illustrator, After Effects)

1. Draw a rectangle slightly wider than the canvas and sit it just above the top edge, so only its soft bottom shows.
2. Fill it with a horizontal gradient. Percentages in the last column are the colour's own opacity:

| Position | Colour | Opacity |
|---|---|---|
| 0% | `#FFA232` | 30% |
| 10% | `#FFA232` | 55% |
| 33% | `#F450B2` | 100% |
| 68% | `#3FCBFF` | 85% |
| 100% | `#D0D81D` | 22% |

3. Blur it by about 7% of the canvas height.
4. Lower the layer until the brightest point on the canvas edge is 25% (photo) or 50% (type-led) of the full colour.

In CSS: `<div class="top-light" style="--strength:.25"></div>` from `templates/ibw.css`.

`assets/backgrounds/` has finished JPGs: `photo-25` (top light at 25%) and `type-50` (top light at 50% plus corner light), both with the pattern at 2%, in four sizes.

## Pattern

`assets/pattern/ibw-block-pattern-tile.svg` repeats without seams in both directions.

- White at 2% on black. 3% is the ceiling.
- One tile is 18% of a 1080 px canvas wide (194 px). Large and sparse, never dense.
- Leave it off covers, documents, photos and busy areas. If the layout works without it, leave it out.

## Wrong

- A full-strength spectrum as a background, a button or a text fill.
- Light on all four edges, or colour blobs in the corners of a post.
- Light that reaches the headline.
- Glowing frames, neon outlines, lens flares, 3D coins, circuit boards and other crypto stock clichés.
- Skipping or reordering colours in the spectrum.

Measured on the real 2026 posts, bright colour covers 0.4% to 7% of the canvas.
