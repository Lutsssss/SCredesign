---
name: redesign
description: Redesign an entire existing website in one pass — design system, layout, every page, accessibility, SEO, conversion, plus a security and French/EU legal check — optionally in a named theme (minimal, luxe, brutal, glass, editorial, or any style you describe), or from a MotionSites reference design (`/redesign motionsite <context>`). Use when the user runs /redesign or explicitly asks to redesign, restyle or overhaul a whole site. Also use when the user sends TikTok links about web design or security to learn new rules from (see regles/regles-sites-web.md, "Ajouter de nouveaux TikToks"). Not for a single small UI tweak.
argument-hint: "[minimal|luxe|brutal|glass|editorial|motionsite <context>|<any style>] [page or route] [--no-unslop]"
---

# /redesign

Arguments: `$ARGUMENTS`

Rebuild the look and quality of the whole site the user is working in, safely, on its own branch, then prove it with screenshots and a checklist.

## 0. Parse the arguments

- `--no-unslop` anywhere turns off the unslop pass (step 8). Remove it before reading the rest.
- First word `motionsite` or `motionsites` → **MotionSites mode** (section below). The words after it are the context: what the business is, who it is for, the mood. If they name a page or route, that is the scope.
- First word = **theme**. If `themes/<word>.md` exists in this skill folder, use it.
- No theme → **polish mode**: keep the site's brand (colors, logo, fonts, tone) and raise everything else to the rules.
- Unknown word or quoted phrase (e.g. `/redesign cyberpunk`, `/redesign "warm bakery"`) → **custom theme**: write one in your head following `themes/_template.md` (tokens with AA contrast, Google Fonts pairing, components, motion), show the token block to the user in a few lines, then continue.
- Any remaining words = **scope** (a page, route or folder). Default scope: the whole site.
- List the available themes if the user asks or the theme name looks like a typo.

## MotionSites mode

The look comes from one MotionSites reference design instead of a theme file. Everything else in this skill still runs: branch, audit, every page, security, legal, SEO, unslop, verify, report.

1. Needs the `motionsites-web-builder` skill (`motionsites-web-builder:motionsites-web-builder`). Not available: say so and ask whether to install it (`claude plugin marketplace add Motionsites-AI/claude-skill`, then `claude plugin install motionsites-web-builder@motionsites`: a download) or to go on as a custom theme built from the context.
2. In step 3, read its `SKILL.md`, `examples/INDEX.md` and `references/craft.md`. Follow its steps 1 to 3 only, with the context and what step 2 found on the site: settle the brief, pick ONE reference design (from the full library if the MotionSites MCP is connected), make it the site's own. Tell the user which design and why, with its source link, in the step 3 plan.
3. The chosen design is the theme. Turn its palette, type pairing, radii, surfaces, motion and signature idea into a token block in the `themes/_template.md` format, show it in a few lines, then build it in step 4. The home page gets the design's hero and signature; the other pages reuse its tokens and components, one clear idea per section.
4. Content stays the site's own: its logo, real copy and real facts. Never reuse the example's brand names or text. Media, in order: the site's own, then a generated one (ask first), then the MotionSites media shelf (exact URLs from `media/MEDIA.md`, copied into the project rather than hotlinked: a download, so ask). Nothing fits: a type- and motion-led hero, no fake image boxes.
5. Its own output (a single `index.html`) and its screenshot loop do not apply: work in the project, on the branch, and check in step 9 with the D31 review grid of `regles/regles-sites-web.md`.
6. Unslop treats the reference like a chosen theme (its style bans give way to the design's look). Branch name: `redesign/motionsite-<YYYY-MM-DD>`.
7. Its credit line goes once in the step 10 report, never in the site's code or files.

## 1. Safety first (do not skip)

1. The project must be a git repository. If not, ask before running `git init`.
2. If the working tree has uncommitted changes, stop and ask the user to commit or stash.
3. Create and switch to `redesign/<theme-or-polish>-<YYYY-MM-DD>`.
4. Commit each step that changes files (design system + components, pages, rules pass) with a clear message, so any step can be reverted. A one-file site may need only 2–3 commits.

**Never**: delete pages or routes, change URLs or slugs (if unavoidable, add 301 redirects and say so), remove working features, forms, analytics or consent tools, invent content (testimonials, numbers, logos, photos, legal text), or add runtime dependencies without a clear need stated in the report. Prefer CSS over JavaScript for visuals.

**Allowed, but list each one in the report**: removing dead links (`href="#"`), duplicate or unneeded form fields the back end does not require, and nav items on a landing page (conversion.md C2/C4).

**Ask the user first** before anything that downloads (npm packages, `npx` tools, font files, binaries). If they decline or nobody answers, use what is already installed, fall back (system font stack matching the theme's mood, manual checks), and list the skipped step as a TODO.

## Precedence and edge cases

When two files disagree, the higher one wins:
1. The user's explicit request.
2. Accessibility (`references/accessibility.md`) and "never invent content".
3. `references/conversion.md` on pages meant to make visitors act.
4. The theme file for look and feel (colors, type, shapes). Its token names are the ones to use; map other references onto them (`on-accent` = `--accent-contrast`, focus ring = the theme's focus spec, else `--accent`).
5. `references/design-principles.md` for structure and **motion limits**: at most one orchestrated entrance per page, no fade-up on every section, no JavaScript just to animate. Trim a theme's motion list to fit.

Other cases:
- **One focus ring** style site-wide; inputs may also change border color on focus.
- **Nav CTA**: the nav may repeat the page's primary action in a compact style; it is the same action, not a second primary. Landing pages keep 0–3 nav links (C4); other sites follow the theme.
- **Dark mode**: apply the theme's dark tokens through `@media (prefers-color-scheme: dark)` unless the site already has a toggle. Never add a toggle unasked.
- **Theme content that does not fit** (e.g. "product screenshot hero" for a plumber): keep the theme's look, use the content the site really has, never fake it.
- **Unslop vs theme**: unslop's style bans (glass, bento grids, italics, uppercase tracked labels, its own palette and font picks) give way to a chosen theme, so a glass theme keeps its glass. In polish mode they apply in full. Unslop never undoes the SEO work from step 6 (keyword H1, titles, alt text).
- **regles-sites-web** (`regles/regles-sites-web.md`, the site rules bundled in this skill): its S, L, R and T rules add to the references and always apply. Its D rules on conversion (button wording, forms, menus, pricing) rank with `references/conversion.md`; its other D rules rank with design-principles.md, so a chosen theme wins on look. Its W and B rules are not about the site: skip them. Write its IDs with an `rsw-` prefix (rsw-D12) so they don't clash with the references' S and L numbers.
- **Site language**: write every new UI string (skip link, labels, errors, CTAs) in the site's language.
- **Missing pieces** (legal pages, live domain, phone number, broken images, a form that posts nowhere): never fake them and never add dead links. Look for the domain in config, `package.json`, `CNAME` or README; if absent, leave absolute-URL tags (canonical, `og:url`) out. Report each as a TODO, marked **High** when it is broken or legally required.

## 2. Discover

- Stack: framework, router, styling system (Tailwind, CSS modules, plain CSS, UI kit), build/test commands.
- Inventory: every page/route, shared layouts, components, current tokens or variables, brand assets (note broken ones), fonts, language and target country, live domain if known.
- If a browser tool is available, start the dev server (or open the HTML file for a static site) and screenshot the key pages **before** changes at 1440×900 and 390×844. No browser: skip screenshots, verify by reading code and computing contrast, and say so in the report.

## 3. Audit and plan

Read `references/design-principles.md`, `regles/regles-sites-web.md` and, if a theme is set, the theme file. Skim the other references; read the parts you need.
Score the current site 0–10 per category (design, accessibility, SEO, conversion, security, legal) and list the 5–10 biggest problems.
Tell the user the plan in at most 10 lines (theme, scope, page order, anything risky, anything to download), then proceed without waiting unless something is destructive, ambiguous or needs a download.

## 4. Design system first

Implement tokens in the project's own styling system (CSS custom properties, Tailwind `theme.extend`, or the UI kit's theme): colors with roles, type scale, spacing, radius, shadows, motion, dark mode if the theme or site has it. One source of truth; remove hard-coded duplicates as you touch them. Theme files show Google Fonts links for convenience: in the real site, self-host the same families (WOFF2 files or `@fontsource/*` if npm is used, after asking: it is a download), as `references/design-principles.md` and `references/legal-fr.md` require. No download allowed: use a system font stack with the same mood and add a TODO.

## 5. Shared components

Layout shell, header/nav, footer, buttons (all states), form controls, cards, badges, modals, loading/empty/error states. Apply `references/accessibility.md` here: it then propagates to every page.

## 6. Pages

Large sites: shared templates first, then home → main landing/service pages → pricing → contact → the rest. For each page apply, in order:
1. `references/design-principles.md` (and the theme)
2. `references/conversion.md` on any page meant to make visitors act
3. `references/accessibility.md`
4. `references/seo.md` (keep every existing URL)
5. `regles/regles-sites-web.md`: its D, R and T rules not already covered above

## 7. Security and legal pass

- `references/security.md`: fix front-end items, report the rest (S1–S10) as TODOs with priority.
- `references/legal-fr.md` only when the site targets France or the EU: fix footer links, consent-banner balance and font hosting; report the rest.
- The S and L rules of `regles/regles-sites-web.md`, the same way: fix what the front end can, report the rest.

## 8. Unslop pass (default) and optional extra

1. **Unslop**, unless `--no-unslop` was given. If a skill named `unslop` (or `unslop:unslop`) is available, read its SKILL.md and run it on the redesigned site: home page first, then each shared template.
   - Audit with its `references/signs.md` and list every AI-look sign still there after steps 4–7.
   - Fix each sign with its passes, in its order. Run it in its **polish mode**: keep the tokens from step 4, no new direction, palette or fonts.
   - Do not stop to ask for a direction: the plan from step 3 already covers it. Still ask before generating images or running its scripts, and skip its story video unless the user asks for it.
   - Commit it as its own step (`unslop pass`).
   - Not installed: skip it and say so in one line of the report.
2. **Impeccable**, optional. If a skill named `impeccable` (or `impeccable:impeccable`) is available and runs without downloading anything, run its critique on the home page only as a second opinion and apply what fits the chosen theme. Otherwise skip it silently. Never require it.

## 9. Verify

- Build, lint, type-check and tests pass (use the project's own commands).
- Screenshots **after** at the same sizes; compare with the before set. No console errors, no layout shift, no horizontal scroll on mobile. No browser: re-read the final HTML/CSS at 375 and 1440 widths in your head and say the check was not visual.
- Run an accessibility check (axe or Lighthouse) if already installed or the user allowed the download; fix contrast and labeling issues it finds. Otherwise compute the key contrast ratios yourself.
- Keyboard walk-through of the home page and one form.

## 10. Report

End with:
1. What changed, in one short paragraph, and the branch name.
2. Before/after screenshots (or their paths).
3. A rules table: ID · rule · status (✅ done · 🔧 fixed now · 📝 TODO). One row per C, S, L and `rsw-` rule that applies, plus each failed item from the per-page checklists. Group the rules that do not apply in a single line (e.g. "S1–S9: no login or storage, not applicable").
4. Every copy change (old → new).
5. Unslop: each sign found and how it was fixed, one line each, or why the pass was skipped.
6. TODOs that need the owner: content, photos, back-end security, legal pages.
7. How to undo: `git switch -` back, or delete the branch.
