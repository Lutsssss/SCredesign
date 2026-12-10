# Theme: glass

## 1. Mood
Apple Liquid Glass (iOS 26, macOS Tahoe), not 2020 glassmorphism. Controls and panels are clear lenses floating over
vivid content: they bend what sits behind them, catch a specular rim of light along their edges, and take their tint
from whatever passes underneath. Shapes are capsules and large concentric corners; the layout is Apple-calm, with few
elements, a lot of space and huge headlines. Glass is for chrome (nav, controls, chips, cards), never for long reading,
and it falls back to solid panels gracefully. Visual references: the liquidglassdesign.com gallery, apple.com, Apple HIG "Materials".
- **Adjectives:** clear, fluid, premium
- **Best for:** product and app launches, consumer tech, SaaS and AI tools, fintech, music and events, portfolios.
- **Avoid for:** long-form reading, government and healthcare forms, very low-end devices, print-like editorial sites.

## 2. Tokens
`:root` is dark (default); `[data-theme="light"]` is the alternate. Set the attribute on `<html>`; `body` gets no background.
`data-theme="light"` or `"dark"` also works on a single glass element: that is how glass re-tints to the content behind it (see Layout).
```css
:root, [data-theme="dark"] {
  --bg:#000000; --surface:#1C1C1E; --surface-2:#2C2C2E; --text:#F5F5F7; --text-muted:#B4B4BA;
  --accent:#4DA8FF; --accent-hover:#7ABEFF; --accent-contrast:#000000; --accent-2:#BF5AF2; /* gradients only */
  --border:rgb(255 255 255 / .10); --border-strong:#929298; --success:#30D158; --warning:#FFD60A; --danger:#FF8079;
  --glass-bg:rgb(22 22 26 / .62); --glass-bg-hover:rgb(36 36 42 / .66); --glass-border:rgb(255 255 255 / .12);
  --glass-highlight:inset 0 1px 0 rgb(255 255 255 / .22), inset 0 -1px 0 rgb(255 255 255 / .06);
  --glass-rim:linear-gradient(135deg, rgb(255 255 255 / .6), rgb(255 255 255 / .08) 35%, rgb(255 255 255 / 0) 60%, rgb(255 255 255 / .25));
  --glass-blur:14px; --glass-saturate:190%; --glass-spring:cubic-bezier(.34, 1.56, .64, 1);
  --mesh:radial-gradient(40% 50% at 15% 20%, rgb(10 132 255 / .55), transparent 70%), radial-gradient(35% 45% at 85% 30%,
    rgb(191 90 242 / .45), transparent 70%), radial-gradient(45% 50% at 60% 90%, rgb(255 55 95 / .40), transparent 70%);
  --font-display:-apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", system-ui, "Segoe UI", sans-serif;
  --font-body:-apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", system-ui, "Segoe UI", Roboto, sans-serif;
  --font-mono:ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --fs-xs:.75rem; --fs-sm:.875rem; --fs-base:1.0625rem; --fs-lg:1.1875rem; --fs-xl:1.5rem; --fs-2xl:clamp(1.75rem, 1.3rem + 1.5vw, 2.5rem);
  --fs-3xl:clamp(2.25rem, 1.5rem + 3vw, 4rem); --fs-hero:clamp(3rem, 1.6rem + 6vw, 6.5rem); --lh-tight:1.05; --lh-body:1.5;
  --space-1:.25rem; --space-2:.5rem; --space-3:.75rem; --space-4:1rem; --space-5:1.5rem; --space-6:2rem; --space-7:3rem; --space-8:5rem; --space-9:8rem;
  --radius-sm:12px; --radius:22px; --radius-lg:32px; --radius-pill:999px; --bw:1px; --bw-strong:1px; --container:75rem; --measure:62ch;
  --shadow-sm:0 2px 8px rgb(0 0 0 / .25); --shadow:0 12px 32px rgb(0 0 0 / .32); --shadow-lg:0 32px 80px rgb(0 0 0 / .45);
  --dur-fast:150ms; --dur:280ms; --dur-slow:500ms; --ease:cubic-bezier(.2, .8, .2, 1); --ease-out:cubic-bezier(.16, 1, .3, 1);
}
[data-theme="light"] {
  --bg:#F5F5F7; --surface:#FFFFFF; --surface-2:#FAFAFC; --text:#1D1D1F; --text-muted:#5E5E63;
  --accent:#0060C0; --accent-hover:#0052A6; --accent-contrast:#FFFFFF; --accent-2:#FF9F0A;
  --border:rgb(29 29 31 / .08); --border-strong:#707075; --success:#18692E; --warning:#7F4C00; --danger:#B80018;
  --glass-bg:rgb(255 255 255 / .62); --glass-bg-hover:rgb(255 255 255 / .74); --glass-border:rgb(255 255 255 / .7);
  --glass-highlight:inset 0 1px 0 rgb(255 255 255 / .95), inset 0 -1px 0 rgb(255 255 255 / .4), 0 0 0 1px rgb(29 29 31 / .05);
  --glass-rim:linear-gradient(135deg, rgb(255 255 255 / 1), rgb(255 255 255 / .3) 35%, rgb(255 255 255 / 0) 60%, rgb(255 255 255 / .7));
  --mesh:radial-gradient(40% 50% at 15% 20%, rgb(100 210 255 / .60), transparent 70%), radial-gradient(35% 45% at 85% 30%,
    rgb(255 159 10 / .45), transparent 70%), radial-gradient(45% 50% at 60% 90%, rgb(255 100 130 / .45), transparent 70%);
  --shadow-sm:0 1px 3px rgb(0 0 0 / .08); --shadow:0 12px 32px rgb(0 0 0 / .10); --shadow-lg:0 32px 70px rgb(0 0 0 / .16);
}
html::before { content:""; position:fixed; inset:-10%; z-index:-1; background:var(--mesh), var(--bg); }
.glass { position:relative; color:var(--text); background:var(--glass-bg); border:1px solid var(--glass-border);
  box-shadow:var(--glass-highlight), var(--shadow);
  -webkit-backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate)); backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate)); }
/* specular rim: bright top-left, faint bottom-right. Uses ::before, so extra decoration goes on ::after. */
.glass::before { content:""; position:absolute; inset:-1px; padding:1px; border-radius:inherit; pointer-events:none; background:var(--glass-rim);
  -webkit-mask:linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite:xor;
  mask:linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); }
/* lens: real refraction of the background, for controls and chips (short text only).
   shortcut: noise lens = liquid wobble, not Apple's exact edge-bending lens, and SVG backdrop filters render in Chromium only (Safari keeps the
   -webkit- blur). On React 19 + Tailwind v4, upgrade to Liquid Glass UI (end of section 9) if the user approves the download. */
.glass--lens { backdrop-filter:url(#lg-lens) blur(3px) saturate(var(--glass-saturate)); }
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))) { .glass { background:var(--surface); } }
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .glass { background:var(--surface); border-color:var(--border-strong); -webkit-backdrop-filter:none; backdrop-filter:none; } .glass::before { display:none; } }
```
Put the lens filter once, right after `<body>`:
```html
<svg width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute">
  <filter id="lg-lens" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
    <feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="1" seed="4" result="noise"/>
    <feGaussianBlur in="noise" stdDeviation="3" result="map"/>
    <feDisplacementMap in="SourceGraphic" in2="map" scale="28" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
</svg>
```
Worst case = glass tint over the overlap of two mesh blobs at full strength, with no blur. Dark on glass: text 11.9, muted 6.3,
accent 5.2, status ≥ 5.3, border-strong 4.2 (hover tint: ≥ 4.7, border 3.8); solid surfaces: text ≥ 12.8, muted ≥ 6.7; dark on accent 8.4.
Light on glass: text 12.9, muted 5.0, accent 4.7, status ≥ 5.2, border-strong 3.8; white on accent 6.1.
Bare mesh: only `--text` passes everywhere (≥ 5.8), so other text sits on glass or `--bg`.

## 3. Typography
- Apple devices get **SF Pro** through `-apple-system`; everyone else gets **Inter** (SIL OFL). Never self-host SF Pro: Apple's license limits it to Apple platforms.
- Display 600/700, tracking -0.025em, `--lh-tight`, short lines; body 400 at 17px (`--fs-base`), 500 UI, 600 emphasis.
- `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- `<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">`
- Headlines are plain `--text`. One hero word may use a gradient fill (`--accent` to `--accent-2`, `background-clip: text`) with plain `--text` declared first.

## 4. Layout
- Apple-calm: one idea per section, headline of 8 words or fewer, one-line subline, a lot of empty space. Section padding `--space-9` (mobile `--space-7`).
- Hero: centered headline and subline, primary + glass secondary button, then one large product visual with one or two floating glass chips over it.
- Container `--container`, `padding-inline: clamp(1rem, 4vw, 2rem)`; text blocks stop at `--measure`. Features go in a bento grid of glass cards, gap `--space-4`–`--space-5`.
- Glass needs something to bend: keep the vivid mesh, a full-bleed photo or a colorful product shot behind it. Glass over flat grey is just a grey box.
- Adaptive tint: glass takes the mode of what is behind it. Over a bright photo or section, put `data-theme="light"` on the glass element itself; over dark content, `data-theme="dark"`.
- Concentric corners: inner radius = outer radius - padding (a 32px card with 12px padding holds 20px items).
- Depth: background, glass, content; ≤ 6 blurred elements per viewport. Never glass on glass: inside a glass card use `--surface-2`.

## 5. Components
- **Primary button:** solid `--accent` pill with `--accent-contrast` text, like Apple's tinted prominent glass: `box-shadow: inset 0 1px 0 rgb(255 255 255 / .35), var(--shadow-sm)`.
  600, padding .75rem 1.375rem, min-height 44px. Hover `--accent-hover`; active `scale(.96)` with `--glass-spring`;
  focus-visible `outline: 2px solid var(--accent); outline-offset: 3px`; disabled opacity .45; loading keeps width + `aria-busy`.
- **Secondary:** `.glass.glass--lens` pill, `--text`; hover `--glass-bg-hover`. **Icon buttons:** 44px glass circles. **Tertiary and links:** `--accent`, underlined in body copy.
- **Card:** `.glass`, `--radius-lg`, padding `--space-6`; hover `translateY(-2px)` and `--glass-bg-hover`. **Modals/menus:** `.glass`
  with `--glass-blur: 24px` over a `rgb(0 0 0 / .4)` scrim.
- **Nav:** floating `.glass` capsule, centered, `position: sticky; top: var(--space-4)`, 52px; links `--text-muted`, current `--text`
  on a brighter glass selection pill. Mobile: the capsule expands into a sheet whose link list sits on solid `--surface`.
- **Tabs and segmented controls:** glass track; the selected option is a brighter glass pill that slides between options (`transform`).
- **Inputs:** solid `--surface-2` (never translucent), 1px `--border-strong`, `--radius-sm`, 44px; focus border `--accent` +
  3px ring at 30% accent; placeholder `--text-muted`; error `--danger` border with message and icon.
- **Badges:** `.glass` pill, `--fs-xs` 500, status color text + 6px dot. **Footer:** plain `--bg`, top `--border`, muted links, no glass.

## 6. Motion
- Moves feel liquid: buttons squish on press (`scale(.96)`, `--glass-spring`), the nav capsule morphs into its menu (View Transitions or `transform`),
  selection pills slide between tabs, cards fade up 16px on first view, the mesh drifts slowly (40s `transform` loop on `html::before`).
- Durations: `--dur-fast` hover and press, `--dur` menus and pills, `--dur-slow` entrances and morphs; `--ease` for state, `--ease-out` for entrances.
- Animate `transform` and `opacity` only, never `backdrop-filter` or the lens filter.
- Reduced motion: freeze the mesh, drop lifts, springs, morphs and pointer effects; state changes become instant.

## 7. Imagery & icons
- Behind glass: vivid gradient wallpapers in the mesh colors, full-bleed lifestyle or product photos, colorful 3D renders.
- Product shots: big and centered on `--bg` (black, or `#F5F5F7` in light mode), Apple-style; add a `--bg` gradient scrim under text on photos.
- Icons: **Lucide** (ISC) stroke 1.75 at 20px with round caps, close to SF Symbols, or **Phosphor** "Regular"/"Fill" (MIT). Never ship SF Symbols on the web (Apple license).

## 8. Do / Don't
**Do**
1. Put the color behind the glass (mesh, photo, product) and keep the glass itself clear and quiet.
2. Give every glass shape its specular rim and top highlight: the lit edge is what reads as Liquid Glass, not the blur.
3. Use capsules, concentric corners, big headlines and few elements per view.
4. Re-tint glass to the content behind it with `data-theme` on the glass element.
5. Test the solid fallback and `prefers-reduced-transparency`, and check contrast against the brightest part of the background.

**Don't**
1. Ship 2020 glassmorphism: thick 30px frost, flat 10% white boxes with no rim, purple-to-pink everything.
2. Nest glass inside glass, blur long scrolling lists, or animate `backdrop-filter`.
3. Put grey body text on glass over a busy photo, or use the lens on paragraphs.
4. Add neon glows; one soft accent glow per view at most.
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
  transitionTimingFunction: { DEFAULT: 'var(--ease)', out: 'var(--ease-out)', spring: 'var(--glass-spring)' },
  maxWidth: { container: 'var(--container)', prose: 'var(--measure)' },
} } };
```
Keep `.glass`, `.glass::before` and `.glass--lens` as plain CSS in the global stylesheet; Tailwind utilities cannot express the rim mask or the lens.

**True lens on React 19 + Tailwind v4:** for controls that must really refract in every browser (button, tabs, switch, slider, select, dialog, toast), offer [Liquid Glass UI](https://liquidglass.onemorethink.dev/docs) (MIT, WebGL2, no npm dependency). It is a download: ask first, then run the shadcn command from its docs (all components, or one component's own command) and read its `/llms.txt` for the props. Copy its files verbatim and customise only through props and classes. Keep the CSS `.glass` above for cards, nav and panels, and keep its lens to a few controls per view: it is one canvas, but each lens costs GPU on phones. Without WebGL2 it shows plain CSS, which must still pass contrast; reduced motion stops its springs. List the added files in the report. Other stacks keep the SVG lens.

Sources: visual direction from Apple Liquid Glass (WWDC 2025, Apple Human Interface Guidelines "Materials") and the liquidglassdesign.com
gallery; Apple system colors as the palette base. Adapted from ui-ux-pro-max (Next Level Builder, MIT) styles.csv "Liquid Glass" and ecc
liquid-glass-design (Affaan Mustafa, MIT) for layering and restraint; lens technique is the standard SVG `feDisplacementMap` approach; specs and wording original.
