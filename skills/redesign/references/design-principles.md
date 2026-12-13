# Design Principles for /redesign

Read this once before touching the site, then apply it page by page. These are defaults: the user's brief and the site's existing brand win when they conflict. Values are starting points; once chosen, keep them identical across every page.

## 1. Design direction

- Audit before editing: scan CSS, Tailwind config and components for colors, fonts, sizes, spacing, radii, shadows, breakpoints and the icon library. Near-duplicates (12 greys, 9 font sizes) become the token cleanup list.
- Keep the brand: logo, brand colors, typefaces and voice stay unless the user asks for a new theme. You may shift tints and shades of brand colors to meet contrast; report it.
- Reuse the project's framework, component library, icon set and routing. Never add a dependency just for a visual flourish.
- Do not rewrite page content unless asked; vague microcopy (button labels, empty and error messages) may be tightened, and marketing headlines/CTAs may follow `conversion.md`. List every copy change in the report.
- A requested theme overrides the "AI-default tells" below where they clash (e.g. `glass` uses glassmorphism on purpose).
- Name the subject, the audience and the site's primary job in one line each. Distinctive choices come from the subject (its materials, vocabulary, imagery), not from a trend.
- Write a short plan before coding: 4–6 named hex values, typefaces and their roles, a one-sentence layout concept with alignment (left or centered), and 2–3 principles specific to this site.
- Commit to one tone: editorial, utilitarian, technical, warm, playful, refined, industrial, dense-and-calm. Tools and dashboards stay quiet and scannable; portfolios, launches and editorial pages may be expressive.
- Test the plan: if a similar prompt for an unrelated site would produce the same plan, replace the generic part and note why.
- Spend boldness in one place per page (a type treatment, an image crop, a grid break, one motion moment); keep everything else disciplined. Before finishing, remove one decorative element.
- Structure is information: borders, dividers, numbering, eyebrow labels and badges appear only when they encode something real. Numbered markers only for real sequences.
- Avoid the generic "AI-generated" defaults unless the brief or brand explicitly calls for them:
  - purple-to-blue (or any decorative) gradient washes on white, floating blobs, glassmorphism without a reason;
  - Inter, Roboto or the system stack everywhere, chosen by habit;
  - centered headline + subline + two buttons over a gradient or atmospheric stock photo, and centered text everywhere else;
  - emoji standing in for icons;
  - grids of identical rounded cards, one radius on everything, the same faint grey shadow under each, cards nested in cards;
  - a tracked ALL-CAPS eyebrow above every heading; one headline word picked out in color or italics;
  - "big number + small label" stat strips, 01/02/03 on non-sequences, `A · B · C` meta strings, an arrow glyph on every link;
  - stock looks: cream background + high-contrast serif + terracotta; near-black + one acid accent; hairline broadsheet with zero radius;
  - fade-and-slide-up on every section, hover lift on every card;
  - vague hero copy, and UI text that describes features the controls already show.

## 2. Design tokens

- Build tokens before restyling any page. One source of truth: CSS custom properties in one file (`:root` in `tokens.css` or the global stylesheet), mapped into Tailwind via `@theme` (v4) or `theme.extend` (v3) when Tailwind is used.
- Two layers: primitives (`--blue-600`) and semantic roles (`--color-accent`). Components use semantic tokens only; themes swap semantic values only. No raw hex or ad-hoc px in components.
- Color roles: `bg`, `surface`, `surface-raised`, `text`, `text-muted`, `border`, `border-strong`, `accent`, `accent-hover`, `on-accent`, `focus`, `success`, `warning`, `danger`, `info`, plus a subtle background for each state.
- Type: `--font-display`, `--font-body` (and `--font-mono` only if code or data is shown); a size scale `--text-xs` to `--text-5xl`; line heights; weights.
- Spacing on a 4px base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Dense UI lives in 8–32, standard pages in 16–64, spacious marketing in 24–128.
- Radius: `sm` 4–6px, `md` 8–12px, `lg` 16–24px, `full`. Pick by element size and hierarchy, not one value for everything.
- Shadows: 3–4 elevation levels, layered and low-alpha, e.g. `0 1px 2px rgb(0 0 0 / .06), 0 4px 12px rgb(0 0 0 / .08)`.
- Motion: `--dur-fast` 120ms, `--dur-base` 200ms, `--dur-slow` 320ms; `--ease-out: cubic-bezier(.22,1,.36,1)`, `--ease-in: cubic-bezier(.4,0,1,1)`, `--ease-in-out: cubic-bezier(.65,0,.35,1)`.
- z-index scale: 0 base, 10 sticky, 20 dropdown, 40 overlay, 100 modal, 1000 toast.
- Breakpoints: reuse the project's; otherwise 640 / 768 / 1024 / 1280.
- Define light and dark together. Switch with `[data-theme="dark"]` and/or `@media (prefers-color-scheme: dark)`; set `color-scheme` accordingly. If a toggle exists, apply the saved theme before first paint to avoid a flash.
- Tailwind: write complete static class names (never `bg-${c}-500`) so purging keeps them.
- Replace legacy one-off values with the nearest token as you touch each page; do not leave two parallel systems.

## 3. Typography

- One or two families. If two, make them clearly different (serif display + sans body, or sans + mono for data). Keep the brand's fonts when they exist; when free to choose, pick for the subject, not out of habit.
- Scale ratio: 1.2 for dense UI, 1.25–1.333 for marketing, up to 1.5 for expressive display. Fluid display sizes with `clamp()`, e.g. `clamp(2.25rem, 1.5rem + 3vw, 4rem)`.
- Body 16–18px; never under 16px for body on mobile; 12px is the floor for captions and meta.
- Line height: body 1.5–1.7 (serif body toward the upper end); headings 1.05–1.25, tighter as size grows.
- Line length: 45–75 characters (`max-width: 65ch` on prose); 35–60 on mobile.
- Weights: 400 body, 500 labels and UI, 600–700 headings. Load only the weights used (max 3 per family; one variable font file is fine).
- Tracking: display sizes -0.01 to -0.03em; body 0, never tightened. All-caps only for short labels when the brand uses it, at +0.04 to +0.08em.
- Hierarchy through size, weight, space and contrast, not color alone. One `h1` per page; headings in order, no skipped levels.
- Treat headline type as part of the design (scale, weight contrast, measure), not a neutral box for words.
- `text-wrap: balance` on headings and short titles; `text-wrap: pretty` on short paragraphs, captions and list items; neither on long prose or code.
- `font-variant-numeric: tabular-nums` on prices, tables, counters, timers.
- Long URLs and IDs: `overflow-wrap: anywhere` on that element; never `word-break: break-all` on prose. Prefer wrapping to truncation; if truncating, use an ellipsis and expose the full text.
- Font loading: self-host WOFF2, subset to needed ranges (e.g. latin + latin-ext), `font-display: swap` (or `optional` where layout stability matters most), preload only the 1–2 files used above the fold (`rel="preload" as="font" type="font/woff2" crossorigin`), and tune the fallback with `size-adjust` / `ascent-override` to limit shift.
- Optional: `-webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale` on `html` if the project does not already set it.

## 4. Color & contrast

- Neutrals carry about 90% of the surface. One accent, reserved for the primary action, links, focus and the single highlight per view.
- Tint neutrals slightly toward the brand hue instead of flat grey, but do not let the whole UI collapse into one hue family.
- State colors (success, warning, danger, info) stay separate from the accent and always pair with an icon or text; never convey meaning by color alone.
- Contrast (WCAG 2.2 AA), measured for every pair in both themes:
  - 4.5:1 for normal text, including muted text, placeholders, footer text and error/success messages;
  - 3:1 for large text (24px+, or 18.66px+ bold);
  - 3:1 for input borders, meaningful icons, focus indicators and other UI boundaries against adjacent colors.
- Text on images: add a scrim or overlay and check contrast against the actual image region.
- Links in running text are distinguishable without color (underline or equivalent).
- Gradients only when they belong to the brand; no decorative washes.
- Dark mode is not an inversion:
  - derive dark surfaces from the brand hue rather than grabbing a stock near-black;
  - show elevation by lightening surfaces (shadows barely read on dark);
  - desaturate or lighten the accent until it passes contrast;
  - off-white body text, visible borders and dividers, every state (hover, focus, selected, disabled) checked again;
  - give images, logos and illustrations dark variants or outlines where they disappear.

## 5. Layout & spacing

- Mobile-first: base styles for about 375px, then `min-width` queries. Check 320 for sanity. No horizontal scroll at any width.
- Viewport meta `width=device-width, initial-scale=1`; never disable zoom.
- Containers: 1120–1280px max width for layout, 65ch for prose. Side gutters 16–24px on mobile, 32–64px on desktop (use `clamp()`).
- Grid: 4 columns mobile, 8 tablet, 12 desktop, or CSS grid with `repeat(auto-fit, minmax(…))`. Align to it; break it on purpose only for the page's one memorable element.
- Vertical rhythm: every margin and gap comes from the spacing scale. Section padding about `clamp(48px, 8vw, 128px)`. Proximity: heading to body 8–16px, block to block 24–32px, group to group 48–64px; more space between groups than inside them.
- Hierarchy: each view has one focal point and one primary CTA. Asymmetric splits (5/7, 4/8) and left-aligned text usually read as more deliberate than centering everything; center only short, isolated content.
- Use `min-height: 100svh`, not `100vh`, on mobile: `svh` stays put when the address bar hides, while `dvh` resizes during scroll and makes the page jump. Use `dvh` only for an app shell that must fill the screen exactly. Do not force full-height sections for short content.
- Sticky or fixed headers: reserve their space and set `scroll-padding-top` so anchors and focused elements are never hidden. Avoid nested scroll areas.
- Stable dimensions: buttons, toolbars, tiles, counters and grids must not resize when labels change, on hover, or while loading. Long labels wrap cleanly on mobile and desktop.
- Space with `gap` in flex/grid instead of stacked margins. Keep section spacing in one place (the section wrapper); competing selectors (`.section` padding vs a component's own padding) silently cancel each other.
- Use container queries for components that appear at several widths (card in sidebar vs main column).
- On mobile, core content comes first and secondary content collapses; keep at least 8px between tap targets.

## 6. Components

- **Buttons**
  - Variants: primary (accent fill), secondary (outline or tonal), ghost/link, destructive (danger color, placed apart from the primary). One primary per view.
  - Size: 44×44px minimum hit area (24×24 is the absolute floor for dense inline controls); padding about 10–12px × 16–24px; label 14–16px at 500–600.
  - Hover: one step darker or lighter, 120–150ms; only inside `@media (hover: hover)`.
  - Focus: `:focus-visible` ring, 2px solid, 2px offset, 3:1 contrast, identical across all components; never removed.
  - Active: `scale(0.97)` or one step darker; no layout shift.
  - Disabled: real `disabled` attribute, opacity 0.4–0.5, `cursor: not-allowed`, no hover effect.
  - Loading: keeps its width, spinner beside or replacing the label, `aria-busy="true"`, disabled only while the request is in flight.
  - Labels: a verb saying what happens ("Save changes", "Book a call"), sentence case, same word through the flow ("Publish" then "Published"). Use `<button>` / `<a>`, never clickable `<div>`s; `cursor: pointer` on clickable elements.
- **Forms**
  - Visible label for every field (a placeholder is not a label); helper text under complex fields; required or optional marked consistently; related fields grouped with `fieldset`/`legend`.
  - Inputs at least 44px tall with 16px text (prevents iOS zoom), border at 3:1, clear focus ring.
  - Correct `type`, `inputmode` and `autocomplete`; never block paste.
  - Validate on blur, not per keystroke; once a field has an error, re-check on input and clear it as soon as it is valid.
  - Error text sits under the field, linked with `aria-describedby` and `aria-invalid`, stating the cause and the fix, without apology. A failed submit keeps every value; with several errors, focus a summary at the top that links to each field.
  - Submit stays enabled until clicked, then shows loading, then success or error.
- **Cards**: only for discrete, comparable items; never nested. Vary size or span to show importance instead of a uniform grid. Separate with a border or a shadow, not both heavily. Nested radii are concentric: outer radius = inner radius + padding. A clickable card has one stretched link and gets hover feedback; a static card gets none.
- **Navigation**: same placement on every page; current page marked with `aria-current="page"` plus a non-color cue. 5–7 top-level items, the rest in a menu. Mobile menu button 44px with `aria-expanded`; Escape closes it, focus stays inside while open and returns to the button on close. A skip link is the first focusable element. Breadcrumbs when pages sit 3+ levels deep.
- **Hero**: open with the most characteristic thing in the subject's world (the product, a real photo, a live demo, a sharp headline) chosen on purpose. Headline states what it is in plain words, one supporting line, one primary CTA plus at most one secondary. The offer must be clear in the first viewport at 375×812 and 1440×900.
- **Footer**: quiet and useful: secondary navigation, contact, legal, social. Same tokens; lower emphasis is fine, but text still meets 4.5:1.
- **Content states** for every data-driven or async area:
  - Loading: skeleton shaped like the final content for waits over about 300ms; no spinner flash for instant work.
  - Empty: say what is missing and offer the next action.
  - Error: say what failed and how to recover (retry, edit, contact); stays visible until resolved.
  - Partial: show what loaded and mark what did not.
  - Success: brief confirmation; toasts last 3–5s, use `aria-live="polite"` and never steal focus.
  - Permission: explain the access boundary and a safe way forward.
- **Icons**: one SVG set (the project's, else Lucide, Heroicons, Phosphor or Tabler); one style (outline or filled) per hierarchy level; one stroke width (1.5 or 2px); sizes as tokens (16/20/24px); `currentColor` so they theme. Decorative icons next to text get `aria-hidden="true"`; icon-only buttons get `aria-label`; meaningful icons meet 3:1. No emoji as icons. Optically center asymmetric glyphs (play, arrows) by fixing the SVG or nudging 1px.
- **Overlays**: modals move focus in, keep Tab inside, close on Escape and return focus to the trigger. Check scrim legibility against the real background; use blur only to signal a dismissible background.

## 7. Motion & polish

- Animate only to explain a change: open, expand, confirm, navigate, respond to input. At most 1–2 animated elements per view and one orchestrated load or reveal moment per page.
- Animate `transform` and `opacity` only (`filter` sparingly); never `width`, `height`, `top`, `left` or `margin`.
- Durations: 100–150ms hover, press and toggles; 200–300ms dropdowns, tooltips, accordions, toasts; 300–450ms modals and page-level moves; rarely above 500ms. Exit runs about 60–70% of enter (typically 150ms).
- Easing: ease-out to enter, ease-in to leave, ease-in-out for on-screen moves, linear only for progress bars and spinners. Use springs only if the project already ships a motion library.
- Entrances: opacity 0→1 plus `translateY` 4–12px (optional 2–4px blur). Stagger items 30–50ms and keep the whole sequence under about 400ms.
- CSS transitions for interactive state (they retarget mid-motion); keyframes only for one-shot sequences and loaders. Never block input during animation; rapid toggles must land on the correct final state without relying on animation-end events.
- Never `transition: all`; list the properties. `will-change` only on `transform`/`opacity`/`filter` to fix first-frame stutter; never `will-change: all`.
- Press feedback within 100ms: `scale(0.96–0.98)` on tactile buttons. Icon swaps cross-fade (opacity + slight scale + blur) instead of snapping.
- Reduced motion: under `prefers-reduced-motion: reduce`, drop translation, scaling, parallax and autoplay; keep at most short opacity fades. Carousels and moving content get pause controls and stop on focus.
- Small details that compound:
  - concentric radii on nested rounded surfaces;
  - borders for separation and focus, layered soft shadows for floating layers (menus, popovers, modals);
  - neutral inset outline on images so edges do not bleed into the surface: `outline: 1px solid rgb(0 0 0 / .1); outline-offset: -1px` (white at .1 in dark), never brand-tinted;
  - expand small hit areas with a pseudo-element, without overlapping neighbors;
  - tabular figures, balanced headings, one focus ring style everywhere;
  - hover styles gated by `@media (hover: hover)` so touch devices do not get stuck hover states.

## 8. Images & media

- Use real subject imagery (product, place, people, work) over atmospheric stock filler. Every image carries content.
- Fixed ratio set: 16/9, 3/2, 4/3, 1/1, 4/5. Apply `aspect-ratio` + `object-fit: cover` with a deliberate `object-position`.
- Always set `width` and `height` attributes (or `aspect-ratio`) so space is reserved before load.
- Serve AVIF/WebP via `<picture>` with a JPEG/PNG fallback; `srcset` + `sizes` with 3–4 widths (e.g. 480, 768, 1200, 1920). Aim for hero ≤200 KB and content images ≤100 KB.
- Below the fold: `loading="lazy" decoding="async"`. The LCP image is never lazy; give it `fetchpriority="high"`, and preload it if it is a CSS background.
- SVG for logos, icons and illustrations; inline only small ones.
- Alt text describes the purpose of meaningful images; decorative images get `alt=""`.
- Video: `poster` always; autoplay only `muted playsinline`, never under reduced motion, with a pause control; `preload="none"` or `metadata` below the fold. Heavy embeds (maps, video players) load on click behind a facade with reserved dimensions.

## 9. Performance budget for visuals

- Targets on mobile at the 75th percentile: LCP ≤ 2.5s, CLS ≤ 0.1, INP ≤ 200ms. The redesign must not regress them; measure key pages before and after (Lighthouse or the browser performance panel).
- LCP: the hero headline or image renders from HTML/CSS without waiting for JS. Do not start the LCP element at `opacity: 0` for an entrance animation.
- CLS: reserve space for images, embeds, ads and async content; cookie banners overlay rather than push content; skeletons match final dimensions; fonts use tuned fallbacks; never animate layout properties.
- Fonts: at most 2 families and 4 font files on first load, WOFF2, subsetted.
- CSS: critical above-the-fold styles load first; remove unused CSS; do not introduce a runtime CSS-in-JS layer during a redesign.
- JS: no animation or carousel library for what CSS can do; third-party scripts `async`/`defer`; use `IntersectionObserver` instead of scroll listeners.
- Expensive effects sparingly: large `backdrop-filter` blurs, huge blurred shadows, `background-attachment: fixed`, many simultaneous animations. Check on a throttled CPU.

## 10. Final self-check (run on every page)

1. Brand intact (logo, colors, voice) unless a new theme was requested; the page follows the written plan.
2. None of the AI-default tells from section 1 remain.
3. Every color, size, space, radius, shadow and duration comes from a token; no stray hex or px.
4. One `h1`, headings in order, one focal point, one primary CTA.
5. Body text 16px+, line length ≤75 characters, body line height ≥1.5.
6. Text contrast ≥4.5:1 (large ≥3:1); borders, icons and focus rings ≥3:1; checked in light and dark.
7. Keyboard: all controls reachable in visual order, visible focus everywhere, skip link works, Escape closes overlays, sticky UI never hides focus.
8. Touch targets ≥44×44px with ≥8px spacing; nothing depends on hover alone.
9. Clean at 375, 768, 1024 and 1440: no horizontal scroll, clipped or overlapping text, or jumps on hover/loading.
10. Interactive elements have hover, focus-visible, active, disabled and loading states; forms have labels, inline errors and keep values.
11. Loading, empty and error states (plus partial/success where relevant) exist and look designed.
12. Icons come from one SVG set and are labeled when standalone; images have alt text, dimensions, modern formats, lazy loading below the fold.
13. Motion uses transform/opacity only, no `transition: all`, honors reduced motion, at most one orchestrated moment.
14. LCP element is neither lazy nor hidden; CLS ≤0.1; no new heavy dependency.
15. Screenshots reviewed at mobile and desktop; if the page feels busy, one decorative element removed.

## Sources

Guidance paraphrased and merged from these skills; no text copied.

- `frontend-design` (Anthropic, claude-plugins-official) — Apache-2.0.
- `frontend-design-direction` (ecc by Affaan Mustafa; community contribution by linus707, with state-checklist ideas credited to UIZZE) — MIT.
- `design-system` (ecc by Affaan Mustafa) — MIT.
- `make-interfaces-feel-better` (ecc by Affaan Mustafa; community contribution by linus707) — MIT.
- `frontend-patterns`, animation and accessibility sections only (ecc by Affaan Mustafa) — MIT.
- `ui-ux-pro-max`, including its quick-reference and pro-rules files (Next Level Builder) — MIT.
- `ui-styling` (ui-ux-pro-max bundle, Next Level Builder / claudekit) — MIT per its frontmatter; its folder also ships an Apache-2.0 LICENSE.txt.
