# SEO rules

A redesign's first SEO job is to **lose nothing**: every URL, ranking page and signal that exists today survives.
Its second job is to make each page clearly answer one search intent. Fix technical blockers before polishing content.

## Never break (do this before touching any page)

- Build an inventory of the current site: every URL (routes in the code, `sitemap.xml`, internal links), with its status code, `<title>`, meta description, H1, canonical, robots directives and structured data. Keep it as the baseline.
- Keep every existing URL exactly as it is: slug, case, trailing-slash style, extensions like `.html`.
- A URL must change or two pages merge: **301** from old to new, single hop, to the closest equivalent page (never bulk-redirect to the homepage). Point internal links straight at the new URL. Redirects stay forever.
- Never delete an indexed page with traffic or backlinks unless it 301s to an equivalent. Gone with no equivalent: return 410.
- Never drop indexed content: body text, FAQs, reviews, specs and tables hold the rankings. Restyle and reorder them; don't remove them or load them only after a click via JS.
- Don't switch domain, protocol or www/non-www as part of the redesign.
- Staging is `noindex` (`X-Robots-Tag: noindex` header or password); production must not inherit it. Re-check robots.txt and meta robots at launch.
- After launch: re-crawl and diff against the baseline (no 404, no redirect chain, no lost title/H1/schema), then resubmit the sitemap.

## Technical, per page

- `<title>`: unique, about 50–60 characters, primary keyword near the start. Pattern: `Primary topic – modifier | Brand`.
- `<meta name="description">`: unique, about 120–160 characters, honest summary with the main keyword and a reason to click.
- `<link rel="canonical" href="https://example.com/exact-url/">`: absolute, self-referencing on the indexable version; filter/parameter/duplicate variants point to the main URL. No chains, no loops.
- Robots: index,follow by default (omit the tag). `noindex` only for utility pages (internal search results, cart, thank-you, account).
- New URLs are clean: lowercase, hyphens, short, with the keyword, no IDs or session parameters (`/roof-repair-lyon/`, not `/page.php?id=42`). Existing URLs keep their form.
- Multilingual: one URL per language, each page lists every version including itself, plus `x-default`; links must be reciprocal, codes ISO 639-1 with optional region (`en-GB`):
  ```html
  <link rel="alternate" hreflang="fr" href="https://example.com/fr/">
  <link rel="alternate" hreflang="en" href="https://example.com/en/">
  <link rel="alternate" hreflang="x-default" href="https://example.com/">
  ```
- Social cards on every page (image 1200×630, absolute URL):
  ```html
  <meta property="og:title" content="…">  <meta property="og:description" content="…">
  <meta property="og:image" content="https://example.com/og/page.jpg">
  <meta property="og:url" content="https://example.com/page/">  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  ```
- Icons: `/favicon.ico` (32px) at the root, `<link rel="icon" href="/icon.svg" type="image/svg+xml">`, `<link rel="apple-touch-icon" href="/apple-touch-icon.png">` (180×180), and `manifest.webmanifest` with `name`, `short_name`, `theme_color` and 192/512px icons.
- Main content and links are in the server-rendered HTML; navigation uses real `<a href>`, never JS-only click handlers.

## Site-wide files

- `robots.txt` at the root: allow all public pages, block only low-value areas (admin, cart, internal search), never block CSS/JS needed to render, end with `Sitemap: https://example.com/sitemap.xml`.
- `sitemap.xml`: only canonical, indexable, 200-status URLs with a truthful `<lastmod>`; regenerated at build. Over 50,000 URLs: split with a sitemap index.
- One URL form: https, one host, one trailing-slash rule; every other variant 301s to it.
- Custom 404 page that really returns status 404 and links to the main sections.
- Important pages reachable within 3 clicks of the homepage.

## On-page

- One `<h1>` per page with the primary keyword, close to the `<title>` wording. H2/H3 follow the real content outline (no skipped levels, no headings for styling) and use secondary keywords and the questions people search.
- **R2 – one page = one precise search intent.** Decide it before writing: informational, comparison, transactional or local. One primary keyword per URL; two pages chasing the same intent get merged (301 the weaker) or clearly differentiated.
- **R2 – keyword in H1 and `<title>`**, plus a number, date or location when it sharpens the intent: "Roof repair in Lyon – quote within 48 h", "12 best trail shoes for 2027".
- Answer the intent early on the page; cover it fully rather than chasing a word count. Merge or expand thin near-duplicate pages.
- **R4 – long pages** (roughly 1,500+ words or 5+ sections) open with a table of contents linking to H2 anchors whose text carries keywords:
  ```html
  <nav aria-label="Table of contents"><ol><li><a href="#roof-repair-price">Roof repair price</a></li></ol></nav>
  <h2 id="roof-repair-price">Roof repair price</h2>
  ```
- **R5 – internal links sit on real keywords** describing the target ("roof repair in Lyon"), never "click here", "read more" or "learn more". Link from strong pages (home, popular articles) to pages that should rank; each new page gets 2–3 contextual links in and links out to related pages. Breadcrumbs on interior pages.
- **R3 – every meaningful image has alt text** that first describes the image, then includes a relevant keyword only where it reads naturally: `alt="Roofer replacing slate tiles on a house in Lyon"`. Never a list of keywords. Decorative images: `alt=""`. Descriptive file names (`slate-roof-repair-lyon.webp`).
- **Comparison pages** ("X vs Y", "alternative to X"): factual, verifiable, dated claims only; same criteria for both sides; cite where competitor data comes from; no disparagement; update when facts change.
- **Local businesses**: one location page per city or neighbourhood actually served, each with unique content (local jobs, reviews, map, service area, local photos). Never doorway pages that only swap the place name.

## Off-site setup (R1)

- Register the site in **Google Search Console** and **Bing Webmaster Tools** (domain property, DNS verification) and submit `sitemap.xml` in both.
- Create or claim a **Google Business Profile** linking to the site; keep name, address and phone identical on the profile, the site footer and the `LocalBusiness` schema.
- The agent prepares sitemap, verification meta tags and the NAP block; the owner creates and verifies the accounts. List this as a TODO in the report.

## Structured data (R6)

- JSON-LD in `<script type="application/ld+json">`, describing only what is visible on the page.
- Type by page: home → `Organization` or `LocalBusiness` (address, phone, opening hours, geo); product → `Product` + `Offer`, with `AggregateRating`/`Review` only from real reviews shown on the page; article → `Article`/`BlogPosting`; event → `Event` (startDate, location, offers); interior pages → `BreadcrumbList`; genuine Q&A → `FAQPage`.
- Ratings a business publishes about itself (on `LocalBusiness`/`Organization`) are treated as self-serving and get no stars; don't fake them.
- Keep every valid structured-data block the old site had. Validate with Google's Rich Results Test and validator.schema.org: zero errors.
  ```html
  <script type="application/ld+json">
  { "@context": "https://schema.org", "@type": "LocalBusiness",
    "name": "Brand Roofing", "url": "https://example.com/", "telephone": "+33 4 00 00 00 00",
    "address": { "@type": "PostalAddress", "streetAddress": "1 rue Exemple",
      "postalCode": "69001", "addressLocality": "Lyon", "addressCountry": "FR" },
    "openingHours": "Mo-Fr 08:00-18:00" }
  </script>
  ```

## Core Web Vitals (redesigns usually make them worse)

- Targets at the 75th percentile on mobile: **LCP < 2.5 s, INP < 200 ms, CLS < 0.1**.
- LCP: the hero is a real `<img>` (not a CSS background) with `fetchpriority="high"`, no `loading="lazy"`, `srcset`/`sizes`, AVIF or WebP; preload it if it is discovered late. Lazy-load only below-the-fold images.
- Fonts: self-host, `font-display: swap`, preload only the 1–2 files used above the fold, subset them, use a metric-matched fallback (`size-adjust`) so the swap doesn't shift text.
- CLS: `width`/`height` or `aspect-ratio` on every img, video and iframe; reserve space for embeds and the cookie banner; never insert content above what is already shown; animate only `transform` and `opacity`.
- INP: keep main-thread tasks under 50 ms; `defer` scripts; load third parties (chat, analytics, tag managers) after interaction or idle; don't hydrate static sections; give instant visual feedback on click.
- Measure old vs new with `npx lighthouse URL --only-categories=performance,seo --chrome-flags="--headless"` (mobile by default). The new page must not score below the old one.

## Per-page checklist

1. URL identical to the old one, or a single-hop 301 from it; internal links updated.
2. Unique `<title>` (~50–60 chars) and description (~120–160) with the keyword, plus number/date/location when relevant.
3. Absolute self-referencing canonical; indexable unless deliberately `noindex`; listed in the sitemap.
4. One H1 with the primary keyword, logical H2/H3 outline, one precise intent.
5. All indexed content from the old page kept (text, FAQ, reviews, specs).
6. Images: descriptive alt with a natural keyword, `alt=""` on decoration, dimensions set, modern format.
7. Internal links on keyword anchors (no "click here"), breadcrumbs on interior pages, table of contents on long pages.
8. Valid JSON-LD matching visible content; previous schema preserved.
9. Open Graph/Twitter tags with a 1200×630 image; hreflang if multilingual.
10. LCP image prioritised, no layout shift, Lighthouse performance ≥ old baseline, SEO 100.

## Sources

Adapted and rewritten from the `seo` skill of ECC (everything-claude-code), Copyright (c) 2026 Affaan Mustafa, MIT License.
R1–R6, comparison pages and location pages: the skill owner's rules.
