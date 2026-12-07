# Theme: luxe

## 1. Mood
Editorial and unhurried, like a printed magazine or a boutique hotel. A high-contrast serif sets the voice, a
restrained geometric sans handles everything functional, and antique gold appears in small doses on warm cream
or deep espresso. Space is the luxury: fewer things per screen, larger images, slower motion.
- **Adjectives:** refined, warm, assured
- **Best for:** hospitality, fashion and jewelry, fine dining and wine, architecture, real estate, premium personal brands.
- **Avoid for:** dashboards and dense tools, discount retail, large catalogs, kids, urgent or emergency services.

## 2. Tokens
`:root` is warm cream (default); `[data-theme="dark"]` is deep espresso, equally first-class. Set it on `<html>`.
```css
:root {
  --bg:#F5EFE4; --surface:#FBF7F0; --surface-2:#EFE7D8; --text:#1C1813; --text-muted:#5F574B;
  --accent:#7A5C1F; --accent-hover:#5F4716; --accent-contrast:#FBF7F0;
  --border:#E3D9C6; --border-strong:#8A7B60; --success:#2F6B45; --warning:#87580F; --danger:#9E2B25;
  --ornament:#C6A15B; /* hairlines and flourishes only, never text */
  --font-display:"Cormorant Garamond", "Cormorant", Garamond, "Times New Roman", serif;
  --font-body:"Jost", "Futura", "Century Gothic", system-ui, sans-serif; --font-mono:ui-monospace, Menlo, Consolas, monospace;
  --fs-xs:.75rem; --fs-sm:.875rem; --fs-base:1.0625rem; --fs-lg:1.25rem; --fs-xl:1.5rem;
  --fs-2xl:clamp(1.75rem, 1.3rem + 1.5vw, 2.5rem); --fs-3xl:clamp(2.5rem, 1.8rem + 3vw, 4rem);
  --fs-hero:clamp(3rem, 1.8rem + 5.5vw, 6.5rem); --lh-tight:1.05; --lh-body:1.75;
  --space-1:.25rem; --space-2:.5rem; --space-3:1rem; --space-4:1.5rem; --space-5:2rem; --space-6:3rem; --space-7:4.5rem; --space-8:7rem; --space-9:10rem;
  --radius-sm:0; --radius:2px; --radius-lg:2px; --radius-pill:999px;
  --shadow-sm:none; --shadow:0 18px 40px -24px rgb(28 24 19 / .25); --shadow-lg:0 40px 80px -40px rgb(28 24 19 / .35);
  --bw:1px; --bw-strong:1px;
  --dur-fast:200ms; --dur:450ms; --dur-slow:900ms; --ease:cubic-bezier(.22, .61, .36, 1); --ease-out:cubic-bezier(.16, 1, .3, 1);
  --container:76rem; --measure:62ch;
}
[data-theme="dark"] {
  --bg:#100E0B; --surface:#1A1713; --surface-2:#221E19; --text:#F3ECDF; --text-muted:#B5AA96;
  --accent:#D2B275; --accent-hover:#E2C68F; --accent-contrast:#100E0B;
  --border:#2E2820; --border-strong:#7C705C; --success:#8FCB9B; --warning:#E6B865; --danger:#E8877C;
  --ornament:#A8884F; --shadow:0 0 0 1px var(--border); --shadow-lg:0 40px 80px -40px rgb(0 0 0 / .7);
}
```
Measured (lowest across --bg/--surface/--surface-2): cream text 14.4, muted 5.8, accent 5.1, cream on accent 5.8,
status ≥ 4.9, border-strong 3.3. Espresso text 14.1, muted 7.2, accent 8.2, espresso on accent 9.5, status ≥ 6.4,
border-strong 3.4. Inverted footer (cream on #1C1813) 15.4. Bright gold (#C6A15B) fails as text on cream: ornament only.

## 3. Typography
- **Cormorant Garamond** 500 and 600, italic 500 (display, pull quotes); **Jost** 400 body, 500 labels. Both SIL OFL.
- `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- `<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@400;500&display=swap" rel="stylesheet">`
- Display at `--fs-2xl` and up only (Cormorant is too delicate below ~24px); tracking -0.01em, `--lh-tight`.
  Italic for one key word or a pull quote, not whole headings. Body Jost 17–18px, `--lh-body`, max `--measure`.
- Labels, nav, buttons, eyebrows: Jost 500, uppercase, `--fs-xs`/`--fs-sm`, tracking .16em. Numerals: `lining-nums`.

## 4. Layout
- Container `--container`, `padding-inline: clamp(1.25rem, 6vw, 4rem)`; editorial text column at `--measure`.
- 12-column grid, gap `--space-5`; asymmetric compositions (7/5, offset columns, images bleeding off one edge).
- Section padding `--space-9` (mobile `--space-7`). Separate chapters with a 1px `--ornament` rule, 4rem wide, centered.
- Hero: full-bleed photograph (or a 7/5 split with tall 4:5 image), eyebrow, display headline with one italic word,
  one sentence, one outline button. Headline sits on a calm area of the image or on `--bg`, never on busy detail.
- Density: very low. Three items per row at most; one hero image per screen.

## 5. Components
- **Primary button:** `--accent` bg, `--accent-contrast` text, Jost 500 uppercase `--fs-sm` tracking .16em, padding
  1rem 2.25rem, `--radius`, min-height 48px. Hover `--accent-hover` over `--dur`; active opacity .9; focus-visible
  `outline: 1px solid var(--accent); outline-offset: 4px`; disabled opacity .4; loading: label fades, thin line spinner.
- **Secondary (outline):** transparent, 1px `--text` border, `--text`; hover fills `--text` with `--bg` text.
  **Tertiary:** uppercase text link, 1px underline growing from the left on hover. **Prose links:** `--accent`, underlined.
- **Card:** no box. Image (4:5 or 3:2) on top, eyebrow, Cormorant title at `--fs-xl`, one muted line; hover slowly
  scales the image 1.03 inside its frame. Boxed variant: `--surface`, 1px `--border`, padding `--space-6`.
- **Nav:** transparent over the hero, `--bg` with 1px `--border` after scroll; logotype centered or left, uppercase
  links at `--fs-xs`, one outline button. Mobile: full-screen overlay in `--bg`, links in Cormorant `--fs-2xl`.
- **Inputs:** underline style: no box, 1px bottom `--border-strong`, label above in uppercase `--fs-xs`; focus turns
  the line `--accent` and 2px plus a focus-visible outline; errors in `--danger` with text, never color alone.
- **Badges:** uppercase Jost 500 `--fs-xs`, tracking .14em, 1px `--border-strong`, no fill, `--radius-sm`.
- **Footer:** inverted band (`--text` bg, `--bg` text), a large Cormorant italic sign-off, newsletter field, link columns.

## 6. Motion
- Moves: image reveals (opacity 0 to 1 with scale 1.04 to 1), headings rising 12px line by line (stagger 90ms),
  underline growth, nav background on scroll, image zoom on card hover. Parallax at most 6% and only on hero media.
- Durations: `--dur-fast` hover color, `--dur` state changes, `--dur-slow` reveals (up to 1.2s for hero imagery).
- Easing: `--ease-out` for entrances, `--ease` elsewhere. No bounce, no spring, nothing faster than 150ms.
- Reduced motion: disable parallax, zoom and staggered reveals; show final state with a plain opacity fade ≤ 200ms or none.

## 7. Imagery & icons
- Photos: warm grade, deep but not crushed shadows, natural textures (linen, stone, wood); large and full-bleed;
  consistent 4:5 portraits and 3:2 landscapes. Subtle grain is fine; filters and vignettes are not.
- Illustration: fine line engravings or monograms in `--ornament`, used once or twice per page.
- Icons: **Phosphor** "Light" weight (MIT), 20px, `currentColor`; keep them rare, words do most of the work.

## 8. Do / Don't
**Do**
1. Give one element per screen the spotlight: an image, a headline or a quote.
2. Use the gold as a signature: links, one rule, one button, not every border.
3. Pair huge serif headlines with small, wide-tracked uppercase labels.
4. Let photography fill edges and leave text areas calm.
5. Slow everything down slightly; nothing should snap.

**Don't**
1. Set gold or champagne text on cream; it falls under 3:1 and looks washed out.
2. Use Cormorant for body copy, buttons or anything under 20px.
3. Fake gold with metallic gradients, foil textures or glitter.
4. Crowd the page with badges, discounts, counters or pop-ups.
5. Use rounded pill buttons, heavy shadows or bouncy easing.

## 9. Tailwind mapping
```js
// tailwind.config.js (v3). Colors swap via CSS variables, so no `dark:` variants. v4: same names in `@theme inline { --color-bg: var(--bg); ... }`.
export default { theme: { extend: {
  colors: { bg: 'var(--bg)', surface: 'var(--surface)', 'surface-2': 'var(--surface-2)', fg: 'var(--text)',
    muted: 'var(--text-muted)', accent: { DEFAULT: 'var(--accent)', hover: 'var(--accent-hover)', contrast: 'var(--accent-contrast)' },
    border: 'var(--border)', 'border-strong': 'var(--border-strong)', ornament: 'var(--ornament)',
    success: 'var(--success)', warning: 'var(--warning)', danger: 'var(--danger)' },
  fontFamily: { display: 'var(--font-display)', sans: 'var(--font-body)', mono: 'var(--font-mono)' },
  fontSize: { hero: 'var(--fs-hero)', '3xl': 'var(--fs-3xl)', '2xl': 'var(--fs-2xl)' },
  borderRadius: { sm: 'var(--radius-sm)', DEFAULT: 'var(--radius)', lg: 'var(--radius-lg)' },
  boxShadow: { sm: 'var(--shadow-sm)', DEFAULT: 'var(--shadow)', lg: 'var(--shadow-lg)' },
  transitionDuration: { fast: 'var(--dur-fast)', DEFAULT: 'var(--dur)', slow: 'var(--dur-slow)' },
  transitionTimingFunction: { DEFAULT: 'var(--ease)', out: 'var(--ease-out)' },
  maxWidth: { container: 'var(--container)', prose: 'var(--measure)' }, letterSpacing: { label: '.16em' },
} } };
```

Sources: adapted from ui-ux-pro-max (Next Level Builder, MIT) colors.csv "Luxury/Premium Brand", typography.csv "Luxury Serif", "Luxury Minimalist" and "Classic Elegant", styles.csv "Editorial Grid / Magazine"; palette, specs and wording original.
