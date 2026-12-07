# Theme: <name>

> Template for `/redesign <name>`. Copy to `themes/<name>.md`, keep all nine sections in this order,
> keep the token names below, and stay within 70–120 lines. The agent applies every theme the same way:
> paste the tokens, load the fonts, then restyle layout, components, motion and imagery from sections 4–7.

## 1. Mood
<2–3 sentences on the feeling and the visual rules that create it.>
- **Adjectives:** <three words>
- **Best for:** <kinds of sites>
- **Avoid for:** <kinds of sites>

## 2. Tokens
`:root` holds the theme's default mode; the alternate mode goes in `[data-theme="dark"]` (or `[data-theme="light"]`
for a dark-first theme). Colors swap through variables, so components never need mode-specific rules.
Put the attribute on `<html>` so tokens that reference other tokens (shadows, mesh) resolve per mode.
```css
:root {
  /* color roles (required) */
  --bg:; --surface:; --surface-2:; --text:; --text-muted:;
  --accent:; --accent-hover:; --accent-contrast:;
  --border:; /* decorative only */ --border-strong:; /* input/control outlines, >= 3:1 */
  --success:; --warning:; --danger:;
  /* type */
  --font-display:; --font-body:; --font-mono:;
  --fs-xs:; --fs-sm:; --fs-base:; --fs-lg:; --fs-xl:; --fs-2xl:; --fs-3xl:; --fs-hero:;
  --lh-tight:; --lh-body:;
  /* space, shape, depth */
  --space-1:; --space-2:; --space-3:; --space-4:; --space-5:; --space-6:; --space-7:; --space-8:; --space-9:;
  --radius-sm:; --radius:; --radius-lg:; --radius-pill:;
  --shadow-sm:; --shadow:; --shadow-lg:;
  --bw:; --bw-strong:;
  /* motion and layout */
  --dur-fast:; --dur:; --dur-slow:; --ease:; --ease-out:;
  --container:; --measure:;
  /* theme-specific extras go last, prefixed by purpose (e.g. --glass-*, --pop-*) */
}
[data-theme="dark"] { /* every color role again, plus any shadow that changes */ }
```
Contrast rules (WCAG 2.x AA): `--text`, `--text-muted`, `--accent` and the three status colors reach 4.5:1 on
`--bg`, `--surface` and `--surface-2`; `--accent-contrast` reaches 4.5:1 on `--accent` and `--accent-hover`;
`--border-strong` and the focus indicator reach 3:1. List the key ratios you measured under the block.

## 3. Typography
- Display / body (/ mono) families, Google Fonts only (SIL OFL or Apache), with the weights actually used.
- The exact `<link>` tags (preconnect + stylesheet with `display=swap`).
- Sizes, line heights, tracking, case rules; fallback stacks live in the tokens.

## 4. Layout
- Max width and side padding; grid (columns, gaps, mobile behavior).
- Section spacing; hero composition; density.

## 5. Components
- **Buttons:** primary, secondary, tertiary; default, hover, active, focus-visible, disabled, loading.
- **Links**, **Cards**, **Nav** (desktop + mobile), **Inputs** (label, focus, error), **Badges**, **Footer**.

## 6. Motion
- What moves; durations; easing; the `prefers-reduced-motion` behavior (final state, no loss of content).

## 7. Imagery & icons
- Photo treatment; illustration style; one free icon set (license) with stroke/size.

## 8. Do / Don't
**Do**
1. 
2. 
3. 
4. 
5. 

**Don't**
1. 
2. 
3. 
4. 
5. 

## 9. Tailwind mapping
```js
// tailwind.config.js (v3). Colors swap via CSS variables, so no `dark:` variants. v4: same names in `@theme inline { --color-bg: var(--bg); ... }`.
export default { theme: { extend: {
  colors: { /* bg, surface, surface-2, fg, muted, accent{DEFAULT,hover,contrast}, border, border-strong, success, warning, danger */ },
  fontFamily: { /* display, sans, mono */ },
  fontSize: { /* hero, 3xl, 2xl */ },
  borderRadius: { /* sm, DEFAULT, lg */ }, boxShadow: { /* sm, DEFAULT, lg */ },
  transitionDuration: { /* fast, DEFAULT, slow */ }, transitionTimingFunction: { /* DEFAULT, out */ },
  maxWidth: { /* container, prose */ },
} } };
```

Sources: <one line naming the MIT/OFL material this theme draws on, or "original work">.
