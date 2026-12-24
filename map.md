# Cliniko sandbox videos, wayfinder map

## Destination
21 videos across first 12 weeks. Video 1: set up Cliniko sandbox with fake past and future data, no real person. Videos 2 to 21: twenty builds in sandbox. Each shows key endpoints, read or write, privacy safe vs unsafe fields, what to consider before plugging data into Claude or Codex. End: owners empowered to build mini apps for clinic problems, clear path to hire Djay for technical consulting.

## Notes
Public repo djaypandya/cliniko-sandbox. Fake data only. Never paste live Cliniko key into Claude or Codex. No patient data, treatment notes, exports. Polling, no webhooks claimed. Verify endpoint capability in Cliniko docs before scripting.

## Decisions so far
- Destination and public repo: locked Thu 24 Dec 2026.
- Demand 20 locked Thu 24 Dec 2026, see docs/demand-builds.md. Seed audit: 16 clean, 4 workaround, quotas added, see docs/seed-audit.md.
- Sandbox seed: 1 fake physio clinic, 2 sites, 4 practitioners, 60 fake patients, 90 days past, 30 days future, cancellations, no-shows, unpaid invoices, gaps. Locked Thu 24 Dec 2026.

## Tickets
1. Sandbox seed design: fake clinic, practitioners, patients, past and future appointments, invoices, cancellations, no-shows.
2. Endpoint map: read, write, archive, privacy class per endpoint.
3. Twenty builds list: one clinic job each, ordered easy to hard.
4. Video format: hook, pain, build, privacy line, owner homework, consult offer.
5. Safety rules: key handling, broker, allowlist, logs, consent, Australian privacy basics.
6. Seed script: idempotent, dry run, cleanup, fake data generator.
7. First three scripts: sandbox setup, today board, gaps and waitlist.
8. Publishing plan: 21 videos, 12 weeks, titles, thumbnails, description links.
9. Lead capture: checklist, repo stars, comments, safety call booking.
10. Proof metrics: comments with real job, downloads, calls, paid pilot.

## Not yet specified
Exact twenty builds until endpoint map verified. Guest owners, live builds, course upsell.

## Out of scope
Live clinic data demos, patient note summarising, scraping, sending SMS or email from API unless docs prove it, payment taking.
