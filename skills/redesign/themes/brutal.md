# Theme: brutal

## 1. Mood
Neo-brutalism: loud on purpose, honest about structure, and still easy to read. Thick black outlines, hard
offset shadows with zero blur, flat saturated color blocks on a cream page and chunky grotesk type. It feels
like a sticker sheet pinned to a visible grid: playful, but every element has a crisp edge and an obvious job.
- **Adjectives:** bold, playful, direct
- **Best for:** startups and indie products, creative agencies, portfolios, events, newsletters, developer tools with personality.
- **Avoid for:** luxury, banking and insurance, healthcare, legal, government, grief or other sensitive topics.

## 2. Tokens
`:root` is cream (default); `[data-theme="dark"]` swaps ink and paper (set it on `<html>`). Pop colors are fills only, always under black text.
```css
:root {
  --bg:#FFFDF5; --surface:#FFFFFF; --surface-2:#F3EFE2; --text:#000000; --text-muted:#3A3A3A;
  --accent:#2B44FF; --accent-hover:#1A2FD6; --accent-contrast:#FFFFFF;
  --border:#000000; --border-strong:#000000; --success:#0B7A3B; --warning:#8A5300; --danger:#C81E1E;
  --pop-1:#FFD93D; --pop-2:#FF6B6B; --pop-3:#C4B5FD; --pop-4:#7FE0B0; --pop-text:#000000;
  --shadow-color:#000000; --grid-line:rgb(0 0 0 / .06);
  --font-display:"Space Grotesk", "Arial Black", system-ui, sans-serif;
  --font-body:"Space Grotesk", system-ui, -apple-system, "Segoe UI", sans-serif; --font-mono:"Space Mono", ui-monospace, Menlo, monospace;
  --fs-xs:.8125rem; --fs-sm:.9375rem; --fs-base:1.0625rem; --fs-lg:1.25rem; --fs-xl:1.5rem;
  --fs-2xl:clamp(1.75rem, 1.3rem + 1.6vw, 2.5rem); --fs-3xl:clamp(2.25rem, 1.5rem + 3vw, 4rem);
  --fs-hero:clamp(3rem, 1.5rem + 6.5vw, 7rem); --lh-tight:1; --lh-body:1.55;
  --space-1:.25rem; --space-2:.5rem; --space-3:.75rem; --space-4:1rem; --space-5:1.5rem; --space-6:2rem; --space-7:3rem; --space-8:4.5rem; --space-9:7rem;
  --radius-sm:0; --radius:0; --radius-lg:0; --radius-pill:999px;
  --shadow-sm:3px 3px 0 0 var(--shadow-color); --shadow:5px 5px 0 0 var(--shadow-color); --shadow-lg:8px 8px 0 0 var(--shadow-color);
  --bw:3px; --bw-strong:4px;
  --dur-fast:80ms; --dur:150ms; --dur-slow:260ms; --ease:cubic-bezier(.3, 0, .3, 1); --ease-out:cubic-bezier(.2, .9, .3, 1.2);
  --container:78rem; --measure:68ch;
}
[data-theme="dark"] {
  --bg:#121212; --surface:#1E1E1E; --surface-2:#2A2A2A; --text:#FFFDF5; --text-muted:#CFCFCF;
  --accent:#8C9BFF; --accent-hover:#AAB5FF; --accent-contrast:#000000;
  --border:#FFFDF5; --border-strong:#FFFDF5; --success:#5BD68A; --warning:#FFC24B; --danger:#FF7A7A;
  --shadow-color:#FFFDF5; --grid-line:rgb(255 255 255 / .06);
}
```
Measured (lowest across --bg/--surface/--surface-2): cream text 18.3, muted 9.9, accent 5.4, white on accent 6.2,
status ≥ 4.7, borders 18+. Dark text 14.1, muted 9.2, accent 5.6, black on accent 8.3, status ≥ 5.6. Black on pops:
yellow 15.2, red 7.6, violet 11.4, mint 13.2. `--pop-2` as text on cream is only 2.7, so pops never carry text color.

## 3. Typography
- **Space Grotesk** 700 display, 400 body, 500 UI; **Space Mono** 700 for tags, prices and labels. Both SIL OFL.
- `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- `<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Space+Mono:wght@700&display=swap" rel="stylesheet">`
- Headlines 700, `--lh-tight`, tracking -0.03em; short ones may be uppercase. Body 17px, `--lh-body`, never all caps.
- Labels and badges: Space Mono 700, uppercase, `--fs-xs`, tracking .04em. Highlight key words with a `--pop-1` background.

## 4. Layout
- Container `--container`, `padding-inline: clamp(1rem, 4vw, 2rem)`. Page background shows the grid:
  `background-image: linear-gradient(var(--grid-line) 1px, transparent 1px), linear-gradient(90deg, var(--grid-line) 1px, transparent 1px); background-size: 32px 32px;`
- 12-column grid with `--space-5` gaps; blocks snap to it and to the 32px rhythm. Bento-style tiles of different sizes.
- Sections separated by full-width `--bw` black rules and colored bands (a pop fill with black text) rather than space alone;
  section padding `--space-8` (mobile `--space-7`).
- Hero: oversized headline (`--fs-hero`) with one word on a pop highlight, short subline, primary button plus a
  pop-yellow secondary, and a bordered image or product card tilted -2deg with `--shadow-lg`. Optional marquee strip below.
- Density: medium. Boxes are welcome, but each box holds one message.

## 5. Components
- **Primary button:** `--accent` bg, `--accent-contrast` text, 700, `--bw` solid `--border`, `--shadow`, padding .75rem 1.25rem, min-height 48px.
  Hover `translate(-2px, -2px)` + `--shadow-lg`; active `translate(5px, 5px)` with no shadow (it presses into its shadow); focus-visible
  `outline: 3px solid var(--accent); outline-offset: 4px`; disabled `--surface-2`, `--text-muted`, dashed border, no shadow; loading `aria-busy`.
- **Secondary:** same shape, `--pop-1` fill, `--pop-text`. **Tertiary and links:** `--accent`, 2px underline; hover adds a `--pop-1` highlight with `--pop-text`.
- **Card:** `--surface`, `--bw` border, `--shadow`, padding `--space-5`; optional header band in a pop color with a
  bottom border. Clickable cards lift like buttons. One featured card per section may rotate ±1deg.
- **Nav:** `--surface`, bottom `--bw` border, logo in a pop-filled box, bold links; current link gets a `--pop-1` box
  with border. Mobile: full-width drawer, each link a bordered row, 56px tall.
- **Inputs:** 48px, `--surface`, `--bw` border, no radius; label above in Space Mono; focus adds `--shadow-sm` in
  `--accent` plus the focus outline; error: `--danger` border, `--pop-2` tinted message box with black text and an icon.
- **Badges:** Space Mono 700 `--fs-xs` uppercase, 2px border, pop fill, pill or square, may rotate -2deg.
- **Footer:** `--text` bg with `--bg` text (cream on black 20.6), a giant wordmark, link columns, bordered newsletter box.

## 6. Motion
- Moves: hover lift, press-into-shadow, stickers wiggling once on hover (rotate ±3deg), marquee strips, cards
  dropping in with a slight overshoot. Snappy and mechanical; only `transform` and `opacity`.
- Durations: `--dur-fast` press, `--dur` hover, `--dur-slow` entrances, marquee ~30s/loop; easing `--ease` (state), `--ease-out` (entrances).
- Reduced motion: stop marquees (show static text), remove wiggle and drop-ins; keep instant color/shadow state changes.

## 7. Imagery & icons
- Photos: high contrast, cut-outs or tight crops in a `--bw` black frame with `--shadow`; duotone with a pop color allowed.
- Illustration: flat shapes in pop colors with 3px black outlines, stickers, hand-drawn arrows and scribbles.
- Icons: **Phosphor** "Bold" weight (MIT) or **Lucide** (ISC) at stroke 2.5, 24px, black, often inside a bordered pop square.

## 8. Do / Don't
**Do**
1. Use the same border width and shadow offset everywhere; consistency is what makes it look designed.
2. Keep text black on pop fills and pop fills behind short text only.
3. Make every interactive element press physically into its shadow.
4. Limit each screen to two or three pop colors plus black, cream and the blue accent.
5. Keep body copy plain and comfortable; the shouting belongs to headlines and blocks.

**Don't**
1. Blur shadows, add gradients or use soft grey borders; that is just a default UI with a thick outline.
2. Put white or colored text on yellow, mint or violet fills.
3. Mix border widths (1px here, 3px there) or random shadow directions.
4. Rotate everything; tilt one or two elements per section at most.
5. Drop the grid: misalignment reads as broken, not raw.

## 9. Tailwind mapping
```js
// tailwind.config.js (v3). Colors swap via CSS variables, so no `dark:` variants. v4: same names in `@theme inline { --color-bg: var(--bg); ... }`.
export default { theme: { extend: {
  colors: { bg: 'var(--bg)', surface: 'var(--surface)', 'surface-2': 'var(--surface-2)', fg: 'var(--text)',
    muted: 'var(--text-muted)', accent: { DEFAULT: 'var(--accent)', hover: 'var(--accent-hover)', contrast: 'var(--accent-contrast)' },
    border: 'var(--border)', 'border-strong': 'var(--border-strong)',
    pop: { 1: 'var(--pop-1)', 2: 'var(--pop-2)', 3: 'var(--pop-3)', 4: 'var(--pop-4)', text: 'var(--pop-text)' },
    success: 'var(--success)', warning: 'var(--warning)', danger: 'var(--danger)' },
  fontFamily: { display: 'var(--font-display)', sans: 'var(--font-body)', mono: 'var(--font-mono)' },
  fontSize: { hero: 'var(--fs-hero)', '3xl': 'var(--fs-3xl)', '2xl': 'var(--fs-2xl)' },
  borderRadius: { sm: 'var(--radius-sm)', DEFAULT: 'var(--radius)', lg: 'var(--radius-lg)' },
  boxShadow: { sm: 'var(--shadow-sm)', DEFAULT: 'var(--shadow)', lg: 'var(--shadow-lg)' },
  borderWidth: { DEFAULT: 'var(--bw)', strong: 'var(--bw-strong)' },
  transitionDuration: { fast: 'var(--dur-fast)', DEFAULT: 'var(--dur)', slow: 'var(--dur-slow)' },
  transitionTimingFunction: { DEFAULT: 'var(--ease)', out: 'var(--ease-out)' },
  maxWidth: { container: 'var(--container)', prose: 'var(--measure)' },
} } };
```

Sources: adapted from ui-ux-pro-max (Next Level Builder, MIT) styles.csv "Neubrutalism" and "Neo Brutalism (Mobile)", typography.csv "Neo Brutalism Mobile (Space Grotesk Bold)" and "Brutalist Raw"; palette, specs and wording original.
