# Security rules

A redesign changes the front end. It must never weaken security, and it is a good moment to check the basics.
**Fix** what is front-end and cheap. **Report** the rest as TODOs with a priority; do not build back-end security systems unless the user asks.

## Never break during a redesign (fix immediately if you broke it)

- Auth flows, session handling, CSRF tokens and hidden form fields keep working exactly as before.
- Server-side validation stays; client-side validation is only a convenience on top.
- No secrets, API keys or private endpoints end up in front-end code or public assets.
- Content Security Policy still passes: no new inline scripts/styles if the site uses a strict CSP; no new third-party origins without listing them in the report.
- External links opened in a new tab use `rel="noopener noreferrer"`.
- No new third-party scripts, trackers or CDNs. Prefer self-hosted fonts and assets (also a privacy win, see legal-fr.md).

## Check and report (owner's rules)

| ID | Rule | Typical fix |
|---|---|---|
| S1 | Account locks after 5 failed passwords in a row | Rate limit + lockout on the login endpoint |
| S2 | Login from an unknown country or device is blocked or alerts the owner | Device/geo check on login, alert channel |
| S3 | A fake admin page (honeypot) with fake data raises an alert when visited | Decoy route that only logs and alerts |
| S4 | Real-time alert on the owner's phone with a one-tap "Block" action | Push/SMS/chat webhook |
| S5 | No answer within 5 minutes → site freezes itself: read-only, customer export blocked, all sessions signed out | Maintenance/read-only flag + session revocation |
| S6 | Any automation (script, AI agent) may close, freeze or block — **never delete** | Least-privilege keys, no delete permission |
| S7 | Admin sign-in with passkeys (fingerprint/face), action log, revocable device list | WebAuthn, audit log table |
| S8 | Storage buckets are private | Bucket policy; signed URLs for downloads |
| S9 | "Delete" really deletes the file from storage | Delete object, not just the DB row |
| S10 | Errors are tracked and uptime is checked every minute | Self-hostable: Bugsink (errors), Uptime Kuma (uptime) |

Recovery after an incident (put in the report if S5 exists): sign back in with a passkey, change the password, read what the intruder tried, remove unknown devices.

## Sources

S1–S10 and the recovery steps: the skill owner's rules, learned from French web-security creators. Tool names are suggestions, not endorsements.
