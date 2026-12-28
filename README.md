# pongbar

Monochrome **activity indicator** — a rounded sign with a depth wave where a small bar bounces
inside like a ping-pong ball and always comes home. Seamless looping, **no rotation**.

![preview](assets/preview-3x.gif)

*`preview-3x.gif` — 3× build, 10 s loop (GIF preview runs at 30 ms/frame ≈ 9 s; use CSS/WebP for exact 10 s)*

**Live demo:** https://alxdorf.github.io/pongbar/demo/ · **Repo:** https://github.com/alxdorf/pongbar

- **No rotation**, monotone `#E8ECF3` on transparent background (designed for `#1E1F22` / `#121417`).
- **Seamless loop**: the bar returns to its home position and rests before the loop restarts;
  in the authored 30 s cycle the last frame is pixel-identical to the first, and in the accelerated
  builds the loop step is only ≈ 0.1× a normal frame step (no jump, no teleport).
- **Two speeds**, same authored motion, pure time-lapse:

| build | loop | frames | author cycle | sampling | CSS class |
|---|---|---|---|---|---|
| **3×** (default) | **10.0 s** | 300 | 30 s → ×3 | every 3rd frame (0, 3, …, 897) | `.pongbar` / `.pongbar--3x` |
| **2×** | **15.0 s** | 450 | 30 s → ×2 | every 2nd frame (0, 2, …, 898) | `.pongbar.pongbar--2x` |

Master frame 128 × 128 px @ 30 fps (RGBA), displayed from 24 px up — crisp at 1× and 2× DPR.

## Quick start

```html
<link rel="stylesheet" href="assets/pongbar-3x.css">

<span class="pongbar pongbar--md" role="img" aria-label="Loading"></span>

<!-- 2× build (15 s loop) — include its stylesheet too, both can coexist -->
<link rel="stylesheet" href="assets/pongbar-2x.css">
<span class="pongbar pongbar--2x pongbar--md" role="img" aria-label="Loading"></span>
```

Sizes: `pongbar--sm` 24 px · `--md` 40 px (default) · `--lg` 56 px · `--xl` 96 px,
or any custom size with `style="--size:32px"`.

### Tint mode (light backgrounds / any colour)

The same sprite sheet doubles as an alpha mask — add `pongbar--tint` and set `--color`:

```html
<span class="pongbar pongbar--tint" style="--color:#1F2329;--size:56px"
      role="img" aria-label="Loading"></span>
```

### Drop-in image (no CSS)

```html
<img src="assets/pongbar-3x.webp" width="40" height="40" alt="Loading">
```

Lossless animated WebP with alpha: 300 frames / exactly 10.000 s (3×) and 450 frames / 15.000 s (2×).

## How it works

- **Authored cycle — 30.0 s, 900 frames** (Grasshopper/Rhino sign definition, segment
  `Time 116.78 → 146.78`, `PointCycles = 3`):
  - depth ramp-in 1.8 s: `s 8 → 0`;
  - 3 depth waves, 8.8 s each: `s = 12 · (1 − cos(2π · ph))`, `s ∈ [0 … 24]`;
  - depth ramp-out 1.8 s: `s 0 → 8`;
  - the bar (17 × 4) — physics of bounces inside the moving 40 × 40 opening (restitution 0.82,
    speed cap 30); for `u > 0.92` (last 2.4 s) the bar eases back to its home position and stops.
  - Because both the depth `s` and the bar position return to their start state at `u = 1`,
    frame 899 → frame 0 is a pixel-identical loop.
- **3× / 2× builds** drop frames (time-lapse) — the motion is identical, just faster; the loop stays
  seamless because the landing frames are in the resting zone.
- **CSS** plays the sprite sheet grid (30 columns × 10 or 15 rows) with two `steps()` animations:
  one steps horizontally through a row, one steps vertically through rows. Row duration is exactly
  1 s in both builds, so there is no timing drift; everything is pure CSS (no JS).

## Files

```
assets/
  pongbar.json                    metadata: builds, timings, sprite grids, colours, usage
  pongbar-3x.css                  3× build stylesheet (default) — 10 s
  pongbar-2x.css                  2× build stylesheet — 15 s
  pongbar-3x-sheet.webp / .png    sprite 30 × 10 cells (3840 × 1280), 128 px cells
  pongbar-2x-sheet.webp / .png    sprite 30 × 15 cells (3840 × 1920)
  pongbar-3x.webp                 animated WebP, 300 frames, 10.0 s
  pongbar-2x.webp                 animated WebP, 450 frames, 15.0 s
  preview-3x.gif / preview-2x.gif README previews (30 ms/frame, timing granularity of GIF)
demo/
  index.html                      self-contained showcase (CSS + images inlined as data URIs — opens by double-click via file://)
  index.external.html             same page linking ../assets/* (for GitHub Pages / local server)
tools/
  build_assets.py                 rebuilds every asset from the authored 900 frames
  build_demo.py                   rebuilds demo/index.html (self-contained) from demo/index.external.html
```

> Opening `demo/index.html` directly from disk (`file://…`) works everywhere, including previews and
> sandboxed browsers: it needs no external files. For the multi-file variant use `index.external.html`
> over a local server (`python3 -m http.server`) or GitHub Pages (`…/demo/`).

## Rebuild

```bash
python3 tools/build_assets.py --frames /path/to/authored_frames_900 --out .
```

`--frames` points to the 640 × 640 RGBA frames `f_0000.png … f_0899.png` keyed from the authored
30 s sign animation. The script regenerates the sprite sheets, animated WebP, GIF previews, CSS and JSON.
Then `python3 tools/build_demo.py` rebuilds the self-contained demo page.

## Notes

- Browser support: CSS sprite works in Chrome, Edge, Firefox, Safari (uses `background-position-x/y`
  and `steps()`); tint mode uses CSS `mask-image` plus `*-mask-position-x/y`.
- Accessibility: the indicator is decorative; add `role="img" aria-label="Loading"` (or hide with
  `aria-hidden="true"` when a visible label is present).
- Colours: `#E8ECF3` foreground baked into the sprite; `#E8ECF3` on `#1E1F22` / `#121417` is the
  intended dark UI look; for light UI use tint mode (`#1F2329` on `#F4F1EB`).

## Credits

- Source animation: a Grasshopper/Rhino sign definition (30 s authored cycle: depth wave, bouncing
  bar physics, soft landing), turned into a monochrome indicator.
- The animated sign artwork is an unofficial derivative; all trademarks belong to their respective
  owners; no affiliation or endorsement is implied.
- CSS/JSON/demo code in this folder: MIT (see `LICENSE`).
