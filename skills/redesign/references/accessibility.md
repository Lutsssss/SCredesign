# Accessibility rules

Target: **WCAG 2.2 level AA** on every rebuilt page, zero automated violations, full keyboard use.
Automated tools catch only part of the problems, so the keyboard walk-through in "Testing" is mandatory.

## Redesign ground rules

- Audit the original page first (axe + keyboard) and note its issues. The new page fixes them and adds none.
- Keep good existing alt text, labels and accessible names; rewrite only the bad ones.
- Native HTML first: a styled `<button>` always beats `<div role="button">`.
- If a visual choice fails contrast, focus or target-size rules, change the design, not the rule.

## Document and language

- `<html lang="fr">` (or the page's language, e.g. `en-GB`). Inline passages in another language: `<span lang="en">`.
- Unique, descriptive `<title>` per page ("Pricing | Brand").
- Viewport: `width=device-width, initial-scale=1`. Never `user-scalable=no` or `maximum-scale=1`.

## Semantic structure and landmarks

- One `<header>`, one `<main id="main">`, one `<footer>`; `<nav>` per navigation block; `<aside>` for side content.
- Several `<nav>` on a page: give each a distinct `aria-label` ("Main", "Footer"). Don't add redundant roles (`<nav role="navigation">`).
- Links (`<a href>`) go somewhere; buttons (`<button type="button">`) do something. No click handlers on `<div>`/`<span>`.
- Lists in `<ul>`/`<ol>`; data in `<table>` with `<caption>` and `<th scope>`; no layout tables.
- Current page in the nav: `aria-current="page"`.

## Headings

- Exactly one `<h1>`, stating what the page is about.
- Go down one level at a time (h1 → h2 → h3); jumping back up is fine.
- Pick the level from the structure and the size from CSS. Never choose `<h4>` for looks; never fake a heading with bold text.
- Every major section starts with a heading (screen-reader users navigate by headings).

## Keyboard and focus

- Every interactive element is reachable with Tab, activates with Enter/Space, and Tab order follows visual order.
- No positive `tabindex`. `tabindex="0"` only on custom widgets, `tabindex="-1"` only on programmatic focus targets.
- Never remove the outline without a replacement. Focus ring spec:
  ```css
  :focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
  ```
  `--focus-ring` must reach 3:1 against every background it lands on. On mixed backgrounds add a second ring: `box-shadow: 0 0 0 4px #fff`.
- Sticky headers, cookie bars and chat widgets must not cover the focused element: set `scroll-padding-top` to the sticky header height.
- Skip link, first focusable element on the page:
  ```html
  <a class="skip-link" href="#main">Skip to main content</a>
  ```
  ```css
  .skip-link { position: absolute; left: 1rem; top: -999px; z-index: 1000; }
  .skip-link:focus { top: 1rem; }
  ```
- Modals: prefer native `<dialog>` opened with `showModal()` (focus contained, page behind is inert, Esc closes). A custom modal needs `role="dialog" aria-modal="true" aria-labelledby="…"`, a Tab/Shift+Tab trap, `inert` on the rest of the page, Esc and a visible close button.
- On open, move focus into the overlay (first field or its heading). On close, return focus to the trigger. Same for menus, drawers and dropdowns.
- Toggles (accordion, burger menu): `<button aria-expanded="false" aria-controls="panel-id">`, update `aria-expanded` on each toggle. `<details>/<summary>` needs no ARIA.
- Hover content (tooltips, mega-menus) also opens on focus, stays while the pointer is over it, and closes on Esc.

## Contrast and color

- Body text ≥ **4.5:1**. Large text (≥ 24px, or ≥ 18.66px bold) ≥ **3:1**.
- UI parts and meaningful graphics (field borders, icons, focus ring, chart lines) ≥ **3:1** against neighbours.
- Text over photos or gradients: measure the worst spot; add a scrim/overlay if needed. Placeholder text counts too.
- Never convey meaning by color alone: errors get text + icon, links inside paragraphs are underlined.
- Check every theme the site ships (light and dark) and hover/focus/disabled states.

## Target size and pointer

- Every clickable target ≥ **24×24 CSS px**, or spaced so a 24px circle centred on it overlaps no other target.
- Aim for **44×44 px** on primary actions and mobile navigation (extend the hit area with padding).
- Anything done by dragging (sliders, reorder, swipe carousels) also works with simple clicks.

## Forms

- Every field has a visible `<label for="id">`. A placeholder is a hint, never the label.
- Radio and checkbox groups sit in `<fieldset>` with a `<legend>`.
- Required: native `required` plus a visible marker explained once; hide the asterisk itself with `aria-hidden="true"`.
- Right `type` (`email`, `tel`, `url`) and `autocomplete` tokens: `name`, `given-name`, `family-name`, `email`, `tel`, `street-address`, `postal-code`, `country-name`, `organization`, `current-password`, `new-password`, `one-time-code`.
- Error: text next to the field, linked with `aria-describedby`, field set to `aria-invalid="true"`. Say how to fix it ("Use the format DD/MM/YYYY"), not just "Invalid".
- Failed submit: focus the first invalid field, or an error summary at the top whose items link to the fields.
- Async results (sent, saved, added to cart): announce in `<div role="status">`. `role="alert"` only for urgent errors.
- Don't ask for the same information twice in one flow. Allow paste and password managers on login fields; no puzzle as the only way to sign in.
- No time limit without a way to extend it.

## Images and media

- Informative image: `alt` gives its content or purpose in context, about 125 characters max, no "image of" / "photo of".
- Decorative image: `alt=""` (or a CSS background). Never leave the `alt` attribute out.
- Image inside a link, icon-only button: the name describes the action or destination ("Download the brochure (PDF)"), not the picture.
- Inline SVG next to visible text: `aria-hidden="true" focusable="false"`. Meaningful standalone SVG: `role="img"` plus `aria-label` or `<title>`.
- Charts and infographics: short alt plus the data or a summary as text or a table nearby.
- No text baked into images (logos excepted).
- Video: captions for speech, transcript for audio-only, no autoplay with sound. Anything moving for more than 5 s gets a pause control.

## Motion

- Write animation inside `@media (prefers-reduced-motion: no-preference) { … }`, or kill it as a safety net:
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
      transition-duration: .01ms !important; scroll-behavior: auto !important; }
  }
  ```
- In JS, check `matchMedia('(prefers-reduced-motion: reduce)').matches` before starting scroll or entrance animations.
- Reduced motion turns off parallax, scroll-jacking, auto-advancing carousels, large slide/zoom transitions. Short fades are fine.
- Nothing flashes more than 3 times per second.

## ARIA (only when native HTML can't do it)

- Preference order: native element → native element + ARIA state → custom role with full keyboard support.
- Never: `aria-label` on a role-less `<div>`/`<span>`; `aria-hidden="true"` on a focusable element or its container; `role="button"` without `tabindex="0"` and Enter/Space handling.
- `aria-label` when there is no visible text; `aria-labelledby` to reuse visible text; `aria-describedby` for extra hints.
- The accessible name must contain the visible label: a button showing "Buy" can't be named "Purchase item".
- Tabs, combobox, menu: follow the WAI-ARIA Authoring Practices keyboard pattern exactly, or use `<select>`, `<details>`, `<dialog>`.

## Layout resilience

- Reflows at 320 CSS px wide (= 1280px at 400% zoom) with no horizontal scroll, except tables and maps.
- Text zoom to 200% loses nothing: font sizes in `rem`, no fixed heights on text boxes.
- Survives text-spacing overrides (line-height 1.5, letter-spacing .12em, word-spacing .16em) without clipping.
- Navigation and help/contact links sit in the same place and order on every page.

## Testing (run on each rebuilt page)

1. axe, zero violations: `npx @axe-core/cli http://localhost:3000/page --tags wcag2a,wcag2aa,wcag21a,wcag21aa,wcag22aa --exit`
2. Lighthouse, accessibility 100: `npx lighthouse http://localhost:3000/page --only-categories=accessibility --output=json --output-path=./a11y.json --chrome-flags="--headless"`. A browser tool's Lighthouse audit, or `axe.run()` injected into the page, is equivalent.
3. Keyboard walk-through from page load: skip link first and working; every control reached in visual order; ring always visible and never covered; Enter/Space activate; Esc closes overlays and focus returns to the trigger; no trap; nothing hidden receives focus.
4. Accessibility tree (browser accessibility panel or a page snapshot): every link, button, field and image has a sensible role and name.
5. Reflow: 320px-wide viewport and 200% text zoom; no horizontal scroll, no clipped text.
6. Reduced motion: emulate it (DevTools Rendering panel, or Playwright `page.emulateMedia({ reducedMotion: 'reduce' })`) and confirm motion stops.
7. Manual contrast spot-check on text over images, hover/focus states and dark mode (tools often miss these).

## Per-page checklist

1. `lang` set, unique `<title>`, zoom not blocked.
2. Landmarks (header, nav, single main, footer) and a working skip link.
3. One `h1`, heading levels never skipped.
4. Everything works by keyboard, in visual order, with no trap.
5. `:focus-visible` ring at 3:1, never hidden behind sticky UI.
6. Text ≥ 4.5:1 (large ≥ 3:1), UI and graphics ≥ 3:1, nothing by color alone.
7. Targets ≥ 24×24 px, 44×44 on primary and mobile actions.
8. Forms: labels, `autocomplete`, linked errors, focus sent to the first error.
9. Images: meaningful alt or `alt=""`, named icon buttons, captioned video.
10. Reduced motion respected; axe 0 violations; Lighthouse accessibility 100.

## Sources

Adapted and rewritten from the `accessibility` and `frontend-a11y` skills of ECC (everything-claude-code), Copyright (c) 2026 Affaan Mustafa, MIT License. Success-criteria thresholds follow the public W3C WCAG 2.2 recommendation.
