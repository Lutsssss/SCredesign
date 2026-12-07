# Theme: minimal

## 1. Mood
Quiet, exact and confident. The content carries the page: wide margins, a strict grid, near-monochrome surfaces
and one blue accent kept for actions and links. Anything decorative goes unless it helps reading.
- **Adjectives:** calm, precise, airy
- **Best for:** SaaS and product sites, documentation, studios and consultancies, portfolios, blogs.
- **Avoid for:** kids and entertainment, loud promotions, brands whose identity depends on many colors.

## 2. Tokens
`:root` is light (default); `[data-theme="dark"]` is the alternate. Set the attribute on `<html>`.
```css
:root {
  --bg:#FAFAFA; --surface:#FFFFFF; --surface-2:#F2F2F2; --text:#111111; --text-muted:#5E5E5E;
  --accent:#2346D8; --accent-hover:#1A36A8; --accent-contrast:#FFFFFF;
  --border:#E6E6E6; --border-strong:#8A8A8A; --success:#1B7A3C; --warning:#8F5B00; --danger:#C02A2A;
  --font-display:"Inter Tight", "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-body:"Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-mono:ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --fs-xs:.75rem; --fs-sm:.875rem; --fs-base:1rem; --fs-lg:1.125rem; --fs-xl:1.375rem;
  --fs-2xl:clamp(1.5rem, 1.2rem + 1vw, 2rem); --fs-3xl:clamp(2rem, 1.5rem + 2vw, 3rem);
  --fs-hero:clamp(2.5rem, 1.6rem + 4vw, 4.5rem); --lh-tight:1.1; --lh-body:1.6;
  --space-1:.25rem; --space-2:.5rem; --space-3:.75rem; --space-4:1rem; --space-5:1.5rem; --space-6:2rem; --space-7:3rem; --space-8:5rem; --space-9:8rem;
  --radius-sm:4px; --radius:6px; --radius-lg:10px; --radius-pill:999px;
  --shadow-sm:0 1px 2px rgb(0 0 0 / .04); --shadow:0 2px 8px rgb(0 0 0 / .06); --shadow-lg:0 12px 32px rgb(0 0 0 / .08);
  --bw:1px; --bw-strong:1px;
  --dur-fast:120ms; --dur:200ms; --dur-slow:320ms; --ease:cubic-bezier(.2, 0, 0, 1); --ease-out:cubic-bezier(0, 0, .2, 1);
  --container:72rem; --measure:65ch;
}
[data-theme="dark"] {
  --bg:#0F0F0F; --surface:#181818; --surface-2:#202020; --text:#EDEDED; --text-muted:#A1A1A1;
  --accent:#8DA6FF; --accent-hover:#B0C1FF; --accent-contrast:#0F0F0F;
  --border:#262626; --border-strong:#6E6E6E; --success:#5BD68A; --warning:#F2B84B; --danger:#FF7A7A;
  --shadow-sm:none; --shadow:0 0 0 1px var(--border); --shadow-lg:0 16px 40px rgb(0 0 0 / .5);
}
```
Measured (lowest across --bg/--surface/--surface-2): light text 16.9, muted 5.8, accent 6.4, white on accent 7.2,
success 4.8, warning 5.1, danger 5.2, border-strong 3.1. Dark text 13.9, muted 6.3, accent 7.0, bg on accent 8.2,
status ≥ 6.4, border-strong 3.2. `--border` is decorative only and never the sole outline of a control.

## 3. Typography
- **Inter Tight** 600 for headings; **Inter** 400 body, 500 labels and buttons, 600 emphasis. Both SIL OFL.
- `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- `<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">`
- Body 16–18px at `--lh-body`, lines capped at `--measure`. Headings `--lh-tight`, sentence case, tracking -0.02em
  at `--fs-2xl` and up. Eyebrows: `--fs-xs`, 500, uppercase, tracking .08em, `--text-muted`. Tables: `tabular-nums`.

## 4. Layout
- Container `--container` with `padding-inline: clamp(1rem, 5vw, 2.5rem)`; prose never wider than `--measure`.
- 12-column grid, gap `--space-5`; 4 columns under 640px. Prefer 5/7 or 4/8 splits over centering everything.
- Section padding `--space-8` (mobile `--space-7`); related items `--space-4` to `--space-5` apart.
- Hero: left-aligned headline at `--fs-hero` (max ~14ch), one muted supporting line, one primary and one secondary
  button; a product screenshot to the right or full width below. No background imagery.
- Density: low. One idea per section; separate with space, not with rules or boxes.

## 5. Components
- **Primary button:** `--accent` bg, `--accent-contrast` text, 500, `--radius`, padding .625rem 1.125rem, min-height 44px.
  Hover `--accent-hover`; active `translateY(1px)`; focus-visible `outline: 2px solid var(--accent); outline-offset: 2px`;
  disabled opacity .45 with no hover; loading keeps its width, shows a spinner and sets `aria-busy="true"`.
- **Secondary:** transparent, `--text`, 1px `--border-strong`; hover bg `--surface-2`. **Tertiary:** text link + arrow.
- **Links:** `--accent`, underline 1px with `text-underline-offset: .2em`; hover thickens to 2px.
- **Card:** `--surface`, 1px `--border`, `--radius-lg`, padding `--space-6`, flat at rest; clickable cards gain
  `--border-strong` and `--shadow` on hover.
- **Nav:** 64px, `--bg`, 1px bottom `--border` once scrolled; logo left, 3–6 links in `--text-muted` (current page
  `--text` with `aria-current="page"`), one primary button right. Mobile: disclosure button opening a full-width list.
- **Inputs:** 44px tall, `--surface`, 1px `--border-strong`, `--radius`; visible label above; focus border `--accent`
  plus 3px ring `color-mix(in srgb, var(--accent) 25%, transparent)`; error border `--danger` with message and icon below.
- **Badges:** `--fs-xs`, 500, pill, `--surface-2` bg, `--text-muted` text; status badges use the status color + 6px dot.
- **Footer:** `--bg`, 1px top `--border`, 3–4 link columns at `--fs-sm` in `--text-muted`, one legal line.

## 6. Motion
- Moves: color and border shifts on hover, button press, menu open, one fade-up per section on first view
  (opacity 0 to 1, `translateY(8px)` to 0). Only `opacity` and `transform` are animated.
- Durations: `--dur-fast` hover and press, `--dur` menus, `--dur-slow` reveals; stagger ≤ 60ms, at most 4 items.
- Easing: `--ease-out` for entrances, `--ease` for state changes. No bounce, no parallax.
- Reduced motion: `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important;
  animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; } }`
  so content renders in its final state.

## 7. Imagery & icons
- Photos: natural light, neutral or slightly desaturated grade, plenty of negative space; one aspect ratio per row.
- Product screenshots in a 1px `--border` frame with `--radius-lg`; no device mockups, no stock people.
- Illustration: avoid; if needed, single-weight line drawings in `--text` with one accent detail.
- Icons: **Lucide** (ISC), stroke 1.5, 20px in UI and 16px inline, `currentColor`.

## 8. Do / Don't
**Do**
1. Let whitespace do the grouping; increase spacing before adding a divider.
2. Keep the accent for interactive things only, so it always means "you can act here".
3. Align everything to the grid and to a shared left edge.
4. Use two or three type sizes per section and let weight do the rest.
5. Keep hover and focus states clearly visible even though the palette is quiet.

**Don't**
1. Use mid-grey text below 4.5:1 for "elegance"; it reads as unfinished.
2. Add a second accent color, gradients or colored section backgrounds.
3. Stack soft drop shadows on every card.
4. Center every block of text; long centered copy looks templated.
5. Fill empty space with stock photos or icon grids.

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

Sources: adapted from ui-ux-pro-max (Next Level Builder, MIT) styles.csv rows "Minimalism & Swiss Style" and "Swiss Modernism 2.0", typography.csv "Minimal Swiss"; palette, specs and wording original.
