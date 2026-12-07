# Legal rules — France / EU

Apply when the site targets France or the EU (French language, `.fr` domain, EU address, prices in €).
This is a checklist, not legal advice: report gaps, fix only what is front-end and certain.

## Fix during the redesign

- **L-footer** Footer links to: Mentions légales (publisher identity, host — mandatory in France), Politique de confidentialité, CGV/CGU if anything is sold or an account exists. Keep the existing pages; add links if missing. If a page does not exist, do not write legal text and do not add a dead link: report it as a High TODO.
- **L-cookies** If a consent banner exists, "Tout refuser" is as visible and as easy as "Tout accepter" (one click, same level). No pre-ticked boxes. Do not add a banner the site does not need.
- **L-fonts** Self-host web fonts instead of loading them from Google's servers (a Munich court awarded GDPR damages over remote Google Fonts loading in January 2022).
- **L6** Prefer cookieless analytics (e.g. Umami): no consent banner needed for them.

## Check and report (owner's rules)

| ID | Rule | Risk |
|---|---|---|
| L1 | The privacy policy lists the data collected, the use of AI, and every third party that receives data | GDPR transparency |
| L2 | No fake testimonials, reviews, client logos or numbers | DGCCRF: misleading commercial practice |
| L3 | Cancelling a subscription takes 3 clicks max and is never harder than signing up | French law "résiliation en trois clics" |
| L4 | A reminder is sent before a free trial turns paid | Consumer law |
| L5 | An AI chatbot has a planned response to a user in distress (hand-off to human help) | Liability |
| L7 | Files users ask to delete are really deleted | GDPR right to erasure (see security.md S9) |
| L8 | No public storage bucket holding personal data | CNIL data-breach exposure (see security.md S8) |

## Sources

L1–L8: the skill owner's rules, learned from French creators covering "vibe-coded" apps (RGPD, CNIL, DGCCRF). L-footer, L-cookies, L-fonts: standard French/EU compliance practice (LCEN, CNIL guidance).
