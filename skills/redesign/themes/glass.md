# Theme: glass

## 1. Mood
Futuristic and luminous: frosted, translucent panels float over a slow gradient mesh and catch light along their
top edges. Dark mode comes first, color lives in the background, and the glass stays calm and legible. Glass is a
material for chrome (nav, controls, cards), not for long reading, and it falls back to solid panels gracefully.
- **Adjectives:** luminous, layered, sleek
- **Best for:** AI and SaaS products, developer and creative tools, fintech and crypto, app launches, music and events.
- **Avoid for:** long-form reading, government and healthcare forms, very low-end devices, print-like editorial sites.

## 2. Tokens
`:root` is dark (default); `[data-theme="light"]` is the alternate. Set the attribute on `<html>`; `body` gets no background.
```css
:root {
  --bg:#070912; --surface:#141828; --surface-2:#1C2136; --text:#F4F6FF; --text-muted:#AEB6D4;
  --accent:#A594FF; --accent-hover:#C0B5FF; --accent-contrast:#0A0C18; --accent-2:#22D3EE; /* gradients only */
  --border:rgb(255 255 255 / .10); --border-strong:#7A83A8; --success:#4ADE80; --warning:#FACC15; --danger:#FB7185;
  --glass-bg:rgb(18 22 40 / .62); --glass-bg-hover:rgb(30 36 60 / .66); --glass-border:rgb(255 255 255 / .14);
  --glass-highlight:inset 0 1px 0 rgb(255 255 255 / .12); --glass-blur:20px; --glass-saturate:160%;
  --mesh:radial-gradient(40% 50% at 15% 20%, rgb(124 58 237 / .45), transparent 70%), radial-gradient(35% 45% at 85% 30%,
    rgb(6 182 212 / .35), transparent 70%), radial-gradient(45% 50% at 60% 90%, rgb(219 39 119 / .30), transparent 70%);
  --font-display:"Sora", system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-body:"Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; --font-mono:ui-monospace, Menlo, Consolas, monospace;
  --fs-xs:.75rem; --fs-sm:.875rem; --fs-base:1rem; --fs-lg:1.125rem; --fs-xl:1.375rem; --fs-2xl:clamp(1.5rem, 1.2rem + 1.2vw, 2.25rem);
  --fs-3xl:clamp(2rem, 1.4rem + 2.5vw, 3.5rem); --fs-hero:clamp(2.75rem, 1.6rem + 5vw, 5.5rem); --lh-tight:1.08; --lh-body:1.6;
  --space-1:.25rem; --space-2:.5rem; --space-3:.75rem; --space-4:1rem; --space-5:1.5rem; --space-6:2rem; --space-7:3rem; --space-8:5rem; --space-9:8rem;
  --radius-sm:10px; --radius:16px; --radius-lg:24px; --radius-pill:999px; --bw:1px; --bw-strong:1px; --container:75rem; --measure:66ch;
  --shadow-sm:0 2px 8px rgb(0 0 0 / .25); --shadow:0 10px 30px rgb(0 0 0 / .35); --shadow-lg:0 30px 80px rgb(0 0 0 / .5);
  --dur-fast:150ms; --dur:250ms; --dur-slow:500ms; --ease:cubic-bezier(.2, .8, .2, 1); --ease-out:cubic-bezier(.16, 1, .3, 1);
}
[data-theme="light"] {
  --bg:#EEF1F8; --surface:#FFFFFF; --surface-2:#F5F7FC; --text:#0B0D1A; --text-muted:#4A5070;
  --accent:#5536D6; --accent-hover:#4527B8; --accent-contrast:#FFFFFF; --accent-2:#0891B2;
  --border:rgb(11 13 26 / .08); --border-strong:#737A98; --success:#116A33; --warning:#85500A; --danger:#BE123C;
  --glass-bg:rgb(255 255 255 / .62); --glass-bg-hover:rgb(255 255 255 / .75); --glass-border:rgb(255 255 255 / .7);
  --glass-highlight:inset 0 1px 0 rgb(255 255 255 / .9), 0 0 0 1px rgb(11 13 26 / .06);
  --mesh:radial-gradient(40% 50% at 15% 20%, rgb(167 139 250 / .55), transparent 70%), radial-gradient(35% 45% at 85% 30%,
    rgb(103 232 249 / .45), transparent 70%), radial-gradient(45% 50% at 60% 90%, rgb(249 168 212 / .45), transparent 70%);
  --shadow-sm:0 1px 3px rgb(20 24 60 / .08); --shadow:0 10px 30px rgb(20 24 60 / .10); --shadow-lg:0 30px 70px rgb(20 24 60 / .16);
}
html::before { content:""; position:fixed; inset:-10%; z-index:-1; background:var(--mesh), var(--bg); }
.glass { background:var(--glass-bg); border:1px solid var(--glass-border); box-shadow:var(--glass-highlight), var(--shadow);
  -webkit-backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate)); backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate)); }
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))) { .glass { background:var(--surface); } }
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) { .glass { background:var(--surface); border-color:var(--border-strong); } }
```
Worst case = glass tint over the brightest overlap of two mesh blobs. Dark on glass: text 12.6, muted 6.7, accent 5.3, status ≥ 5.0,
border-strong 3.6; solid surfaces: text ≥ 14.7, muted ≥ 7.9; dark on accent 7.7. Light on glass: text 15.6, muted 6.3, accent 5.9,
status ≥ 5.1, border-strong 3.4; white on accent 7.3. Bare mesh: only `--text` passes everywhere (≥ 6.9), so other text sits on glass or `--bg`.

## 3. Typography
- **Sora** 500/600 display (tracking -0.03em, `--lh-tight`); **Inter** 400 body at 16–17px, 500 UI, 600 emphasis. Both SIL OFL.
- `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- `<link href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">`
- One hero word may use a gradient fill (`--accent` to `--accent-2`, `background-clip: text`) with plain `--text` declared first.

## 4. Layout
- Container `--container`, `padding-inline: clamp(1rem, 4vw, 2rem)`; 12-column bento grid of mixed-size glass cards, gap `--space-4`–`--space-5`.
- Section padding `--space-8` (mobile `--space-7`); let the mesh show between sections. Depth: mesh, glass, content; ≤ 6 blurred elements per viewport.
- Hero: headline and subline over the mesh, primary + glass secondary button, then a large floating glass product panel
  overlapped by one or two small glass chips. Never glass on glass: inside a glass card use `--surface-2`.

## 5. Components
- **Primary button:** solid `--accent` with `--accent-contrast` (CTAs are not glass), 600, `--radius-pill`, padding .75rem 1.375rem,
  min-height 44px. Hover `--accent-hover` + glow `0 0 24px color-mix(in srgb, var(--accent) 35%, transparent)`; active `scale(.98)`;
  focus-visible `outline: 2px solid var(--accent); outline-offset: 3px`; disabled opacity .45; loading keeps width + `aria-busy`.
- **Secondary:** `.glass` pill, `--text`; hover `--glass-bg-hover`. **Tertiary and links:** `--accent`, underlined in body copy.
- **Card:** `.glass`, `--radius-lg`, padding `--space-6`; hover `translateY(-2px)`, brighter border. **Modals/menus:** `.glass`
  with `--glass-blur: 28px` over a `rgb(0 0 0 / .5)` scrim.
- **Nav:** floating `.glass` pill, `position: sticky; top: var(--space-4)`, 56px; links `--text-muted`, current `--text`.
  Mobile: the pill expands into a sheet whose link list sits on solid `--surface`.
- **Inputs:** solid `--surface-2` (never translucent), 1px `--border-strong`, `--radius`, 44px; focus border `--accent` +
  3px ring at 30% accent; placeholder `--text-muted`; error `--danger` border with message and icon.
- **Badges:** `.glass` pill, `--fs-xs` 500, status color text + 6px dot. **Footer:** plain `--bg`, top `--border`, muted links, no glass.

## 6. Motion
- Moves: hover lift and border glow, nav pill morphing into its menu (View Transitions or `transform`), cards fading
  up 16px on first view, the mesh drifting slowly (40s `transform` loop on `html::before`).
- Durations: `--dur-fast` hover, `--dur` menus, `--dur-slow` entrances and morphs; `--ease` for state, `--ease-out` for entrances.
- Reduced motion: freeze the mesh, drop lifts, morphs and pointer effects; state changes become instant.

## 7. Imagery & icons
- Photos: dark, high-key product shots or abstract 3D renders lit in the mesh colors; add a `--bg` gradient scrim under text.
- Illustration: soft 3D shapes, gradient orbs, thin wireframes; screenshots inside glass frames; no flat clip-art.
- Icons: **Lucide** (ISC) stroke 1.5 at 20px, or **Phosphor** "Duotone" (MIT) tinted with `--accent`.

## 8. Do / Don't
**Do**
1. Put the color in the mesh and keep the glass neutral and quiet.
2. Give every glass panel a 1px light border and a top highlight so its edge reads.
3. Test the solid fallback and `prefers-reduced-transparency` before shipping.
4. Keep CTAs solid and high-contrast; glass is for secondary chrome.
5. Check contrast against the brightest part of the mesh, not the average.

**Don't**
1. Put grey body text on thin glass over a bright blob.
2. Nest glass inside glass, blur long scrolling lists, or animate `backdrop-filter`.
3. Use 10% white glass over a busy photo; the text loses its ground.
4. Add neon glows everywhere; one glow per view is plenty.
5. Ship without the `@supports` fallback; some browsers and power-saving modes drop the blur.

## 9. Tailwind mapping
```js
// tailwind.config.js (v3). Colors swap via CSS variables, so no `dark:` variants. v4: same names in `@theme inline { --color-bg: var(--bg); ... }`.
export default { theme: { extend: {
  colors: { bg: 'var(--bg)', surface: 'var(--surface)', 'surface-2': 'var(--surface-2)', fg: 'var(--text)',
    muted: 'var(--text-muted)', accent: { DEFAULT: 'var(--accent)', hover: 'var(--accent-hover)', contrast: 'var(--accent-contrast)', 2: 'var(--accent-2)' },
    border: 'var(--border)', 'border-strong': 'var(--border-strong)', glass: { DEFAULT: 'var(--glass-bg)', border: 'var(--glass-border)' },
    success: 'var(--success)', warning: 'var(--warning)', danger: 'var(--danger)' },
  fontFamily: { display: 'var(--font-display)', sans: 'var(--font-body)', mono: 'var(--font-mono)' },
  fontSize: { hero: 'var(--fs-hero)', '3xl': 'var(--fs-3xl)', '2xl': 'var(--fs-2xl)' },
  borderRadius: { sm: 'var(--radius-sm)', DEFAULT: 'var(--radius)', lg: 'var(--radius-lg)' },
  boxShadow: { sm: 'var(--shadow-sm)', DEFAULT: 'var(--shadow)', lg: 'var(--shadow-lg)', glass: 'var(--glass-highlight)' },
  backdropBlur: { glass: 'var(--glass-blur)' }, backgroundImage: { mesh: 'var(--mesh)' },
  transitionDuration: { fast: 'var(--dur-fast)', DEFAULT: 'var(--dur)', slow: 'var(--dur-slow)' },
  transitionTimingFunction: { DEFAULT: 'var(--ease)', out: 'var(--ease-out)' }, maxWidth: { container: 'var(--container)', prose: 'var(--measure)' },
} } };
```

Sources: adapted from ui-ux-pro-max (Next Level Builder, MIT) styles.csv "Glassmorphism" and "Liquid Glass", typography.csv "Spatial Clear"; layering and restraint rules adapted from ecc liquid-glass-design (Affaan Mustafa, MIT) for the web; palette, specs and wording original.
