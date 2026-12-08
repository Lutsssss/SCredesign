# Theme: editorial

## 1. Mood
A Scandinavian studio site in 2026: paper-white pages, black ink, one sober grotesk, and type doing all the work. A giant
wordmark opens the page, a statement set as large as a headline follows, and tiny labels (years, 01–04) hold the details.
Photos are calm and monochrome, one dark section breaks the rhythm, and the scroll feels slow and fluid without being hijacked.
- **Adjectives:** editorial, fluid, assured
- **Best for:** architecture and interior studios, agencies, photographers, designers, consultancies, premium craft brands.
- **Avoid for:** e-commerce catalogs, dashboards, kids and entertainment, brands that live on bright color.

## 2. Tokens
`:root` is light (default); `[data-theme="dark"]` is the alternate. Set it on `<html>`, or on one `<section>` for the dark break.
```css
:root {
  --bg:#F1F0EC; --surface:#F7F6F3; --surface-2:#E7E5E0; --text:#141414; --text-muted:#5C5B57;
  --accent:#141414; --accent-hover:#3A3A37; --accent-contrast:#F7F6F3;
  --border:#DAD8D2; --border-strong:#7F7D77; --success:#2B6436; --warning:#7E5200; --danger:#AE2219;
  --font-display:"Geist", "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-body:"Geist", "Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-mono:"Geist Mono", ui-monospace, Menlo, Consolas, monospace;
  --fs-xs:.75rem; --fs-sm:.875rem; --fs-base:1rem; --fs-lg:1.125rem; --fs-xl:1.5rem; --fs-2xl:clamp(1.75rem, 1.2rem + 2vw, 3rem);
  --fs-3xl:clamp(2rem, 1.1rem + 3.4vw, 4.5rem); --fs-hero:clamp(5rem, 1rem + 17vw, 18rem); --lh-tight:1.04; --lh-body:1.55;
  --space-1:.25rem; --space-2:.5rem; --space-3:.75rem; --space-4:1rem; --space-5:1.5rem; --space-6:2rem; --space-7:4rem; --space-8:7rem; --space-9:11rem;
  --radius-sm:0; --radius:2px; --radius-lg:2px; --radius-pill:999px; --bw:1px; --bw-strong:1px;
  --shadow-sm:none; --shadow:none; --shadow-lg:0 24px 60px rgb(0 0 0 / .12);
  --dur-fast:180ms; --dur:350ms; --dur-slow:900ms; --ease:cubic-bezier(.65, 0, .35, 1); --ease-out:cubic-bezier(.16, 1, .3, 1);
  --container:96rem; --measure:60ch;
}
[data-theme="dark"] {
  --bg:#111110; --surface:#191918; --surface-2:#232321; --text:#EDECE8; --text-muted:#A3A29D;
  --accent:#EDECE8; --accent-hover:#FFFFFF; --accent-contrast:#111110;
  --border:#2C2C2A; --border-strong:#76756F; --success:#7BC48A; --warning:#E0B055; --danger:#F2897F;
}
html, [data-theme] { background:var(--bg); color:var(--text); }
```
Measured (lowest across --bg/--surface/--surface-2): light text 14.6, muted 5.4, accent 14.6, paper on accent 10.6, status ≥ 5.4,
border-strong 3.3. Dark text 13.3, muted 6.2, accent 13.3, ink on accent 16.0, status ≥ 6.5, border-strong 3.4.
Links share the ink color, so they are always underlined. `--border` is decorative only.

## 3. Typography
- **Geist** (SIL OFL) for everything: 400 for the statement and body, 500 for labels, links and buttons, 600 only for the wordmark.
- `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- `<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap" rel="stylesheet">`
- Wordmark at `--fs-hero`, line-height .85, tracking -0.06em. Statement at `--fs-3xl`, 400, `--lh-tight`, tracking -0.03em, ≤ 30 words.
- Labels: `--fs-xs`/`--fs-sm`, 500, sentence case (no uppercase), `--text-muted`, `font-variant-numeric: tabular-nums` for years and 01–04.

## 4. Layout
- Container `--container`, `padding-inline: clamp(1rem, 3vw, 2.5rem)`; 12-column grid, gap `--space-5`; one column under 720px.
- Page rhythm: wordmark hero (wordmark fills the width, one label row under it), statement starting at column 4,
  free project grid, dark services section, FAQ, contact. Section padding `--space-9` (mobile `--space-7`).
- Project grid: images of different sizes placed off-grid on purpose (span 4 at col 1, span 6 at col 7 lower down, and so on),
  each with a caption row: name left, year right.
- Sticky pairs: section title in columns 1–4 with `position: sticky; top: var(--space-7)`, numbered list in columns 6–12 scrolling past it.
- Density: very low. Never more than one statement, one image row or one list in view.

## 5. Components
- **Primary button:** ink pill, `--accent` bg, `--accent-contrast` text, 500, padding .75rem 1.25rem, min-height 44px, trailing "→"
  that slides 4px on hover; hover `--accent-hover`; active `scale(.98)`; focus-visible `outline: 2px solid var(--accent); outline-offset: 3px`;
  disabled opacity .45; loading keeps width + `aria-busy="true"`.
- **Secondary / tertiary:** text + "→", underlined (`text-underline-offset: .25em`), hover moves the arrow. No outlined boxes.
- **Links:** `--text`, 1px underline; hover 2px. **Project card:** no box: image (`--radius-sm`) in `overflow: hidden`, caption row
  `--fs-sm`, name `--text`, year `--text-muted`; hover scales the image to 1.03 over `--dur-slow`.
- **Nav:** small wordmark left, 3–5 links right at `--fs-sm`, current page underlined; no CTA box, no bar background.
  `position: sticky` on `--bg`. Mobile: a "Menu" text button opening a full-screen list at `--fs-2xl`.
- **FAQ and services:** numbered rows (`01`, `02`… in `--text-muted`), 1px top `--border`, `<details>`/`<summary>` with a "+" rotating to "×".
- **Inputs:** underline fields: transparent, 1px bottom `--border-strong`, 44px, label above at `--fs-sm`; focus bottom border 2px
  `--text`; error `--danger` border with message and icon. **Badges:** plain label in parentheses, e.g. "(2025)".
- **Footer:** dark section, contact email at `--fs-2xl`, the wordmark again at full width, one legal line.

## 6. Motion
- Moves: the wordmark rises into place on load (inside `overflow: hidden`, `translateY(100%)` to 0, `--dur-slow`, `--ease-out`);
  the statement sharpens as it enters (`opacity .2; filter: blur(8px); translateY(24px)` to clear); images drift slowly
  (112% tall inside an `overflow: hidden` frame, `translateY(-6%)` to 0); list rows fade in over the bottom 15% of the screen and out over the top 15%
  (opacity .3 at the very edge), so every row in the reading area stays at full contrast.
- Scroll-driven in CSS only: `@supports (animation-timeline: view()) { .reveal { animation: reveal linear both; animation-timeline: view();
  animation-range: entry 10% cover 35%; } }`. Without support, everything shows in its final state. Native scroll, no scroll-jacking.
- Durations: `--dur-fast` hover, `--dur` menus and accordions, `--dur-slow` the wordmark; `--ease` for state, `--ease-out` for entrances.
- Reduced motion: no animations or blur; every element renders in its final state.

## 7. Imagery & icons
- Real projects only, shot with natural light; black and white or muted color, one grade across the site; sharp corners, no frames.
- Mix wide architectural views and close material details. No stock people, no 3D renders presented as real work.
- Icons: almost none; arrows are the text "→". If needed, **Lucide** (ISC) stroke 1.25 at 16px, `currentColor`.

## 8. Do / Don't
**Do**
1. Let type be the image: giant wordmark, oversized statement, tiny labels.
2. Number sections and rows (01–04) and set numbers and years in tabular figures.
3. Break the page once with a dark section (`data-theme="dark"` on the section).
4. Pair a sticky title with a scrolling list for services and FAQ.
5. Write the statement about the client's need, not "We are a studio that…".

**Don't**
1. Add a color accent, gradients, shadows or rounded cards.
2. Animate every section or hijack the scroll; scroll stays native and fast.
3. Grey labels below 4.5:1 or set them under 12px.
4. Use stock photos or fake projects; the work is the proof.
5. Ship scroll animations without the `@supports` guard and the reduced-motion state.

## 9. Tailwind mapping
```js
// tailwind.config.js (v3). Colors swap via CSS variables, so no `dark:` variants. v4: same names in `@theme inline { --color-bg: var(--bg); ... }`.
export default { theme: { extend: {
  colors: { bg: 'var(--bg)', surface: 'var(--surface)', 'surface-2': 'var(--surface-2)', fg: 'var(--text)',
    muted: 'var(--text-muted)', accent: { DEFAULT: 'var(--accent)', hover: 'var(--accent-hover)', contrast: 'var(--accent-contrast)' },
    border: 'var(--border)', 'border-strong': 'var(--border-strong)',
    success: 'var(--success)', warning: 'var(--warning)', danger: 'var(--danger)' },
  fontFamily: { display: 'var(--font-display)', sans: 'var(--font-body)', mono: 'var(--font-mono)' },
  fontSize: { hero: 'var(--fs-hero)', '3xl': 'var(--fs-3xl)', '2xl': 'var(--fs-2xl)' },
  borderRadius: { sm: 'var(--radius-sm)', DEFAULT: 'var(--radius)', lg: 'var(--radius-lg)' },
  boxShadow: { sm: 'var(--shadow-sm)', DEFAULT: 'var(--shadow)', lg: 'var(--shadow-lg)' },
  transitionDuration: { fast: 'var(--dur-fast)', DEFAULT: 'var(--dur)', slow: 'var(--dur-slow)' },
  transitionTimingFunction: { DEFAULT: 'var(--ease)', out: 'var(--ease-out)' },
  maxWidth: { container: 'var(--container)', prose: 'var(--measure)' },
} } };
```

Sources: visual direction from a "Webdesign 2026" before/after TikTok by @webdesigndorsten (an architecture studio site); scroll-driven
animations are the native CSS `animation-timeline` feature; palette, specs and wording original.
