# Cliniko sandbox seed plan

This plan follows the demand list and seed audit dated 24 December 2026. It covers videos 2 to 21 for one invented physio clinic. All amounts are examples in Australian dollars.

Run `python3 seed/dry_run.py --as-of 2026-12-24`. The offline check builds counts in memory and reads the [fake fixtures](fixtures/README.md). It stops on a quota mismatch. It has no write mode, network calls or key input. It checks counts and cohort relationships. Appointment times, utilisation targets, online settings and trial behaviour still need checking in a disposable sandbox.

Use clinic calendar days. Day 0 is the chosen date. History covers days -90 through -1. Future bookings cover days 1 through 30. Count today's 18 separately. Keep the chosen day fixed throughout a recording.

## Diary and capacity

| Videos | Expected example |
| --- | --- |
| 2 | 720 past individual slots. Include 600 attended, 48 late cancellations 2 to 20 hours before start, 36 early cancellations 2 to 7 days ahead and 36 no-shows. Late means under 24 hours. Spread losses across weekdays with more at P1. Estimate lost value from the type price for late cancellations and no-shows. |
| 3, 5 | 240 future individual bookings. Tomorrow has 18 bookings and six gaps. South has three 45 minute initial gaps and North has three 30 minute follow ups. North's next initial is day 2. Fill P1 for days 1 to 5. Check seven days at a time. |
| 8 | Today has 18 booked, four gaps and five recalls due. Yesterday had two cancelled slots. Open invoices total A$2,670. |
| 9 | P1 and P2 are based at North Site, P3 and P4 at South Site. Set eight availability patterns, one per practitioner and site. Rotate sites without overlap. P1 has 180 attendances, P2 has 148, P3 has 172 and part time P4 has 100. |
| 14 | Schedule eight past classes and eight in the next fortnight. Each lasts an hour. Capacity is eight. Past classes have 43 attendee records. Two future classes have eight each, three have four and three have three. That gives 37 of 64 seats filled and 80 attendee rows overall. Match six waiting entries by hand. |
| 15 | Add 44 unavailable blocks. Use 40 lunches, two meetings, one room block and one P4 leave block on days 11 to 13. Book three visits per leave day first. Check whether overlap warns or fails. If refused, preview the nine conflicts locally. A person decides moves. |

Turn on online availability for both sites and all four practitioners. Allow short notice. Show initial 45 minutes, follow up 30, review 20 and class 60. Hide telehealth 30. Keep reminders and public access off. Use P2 for North gaps. Check that smaller gaps cannot take an initial.

For utilisation divide attended individual minutes by available individual minutes after blocks and class time. Aim for P1 at 92% with cheaper follow ups and P2 at 74% with more initials and reviews. P3 sits between them. Divide paid invoice amounts by the same available hours for revenue per hour. Use only paid rows, A$360, A$840, A$500 and A$400 for P1 through P4. This limited billing sample illustrates the calculation.

## Patients and follow up

* Videos 4, 12 and 13 use 60 record indices. In the last 30 completed days, 24 attended without another booking and 20 attended with one. Another 16 were inactive. Exclude four discharged records from the first group, leaving 20 for review. Keep flags in the fixture. Count 14 patients with one visit, 12 with two, 10 with three or four and 24 with five or more. Start new courses with an initial. Ignore cancellations and no-shows. Use opaque local keys for grouping.
* Assign 14 GP, 14 Google, 12 word of mouth, 10 third party and 10 other. Google shows early drop-off and GP shows repeat visits. Show sample sizes. These examples cannot establish referral quality.
* Video 16 has 57 invented people. For three duplicate pairs reuse the person label and synthetic birth date with different contact placeholders. For two near misses reuse only the name. Keep separate histories and leave merging to a human.
* Video 6 uses 36 recalls across review, reactivation and post op check. Rotate owners in the sheet. Twelve are overdue, 12 fall on days 0 to 13 including five today, six are later and six done.
* Video 20 uses the weekly definitions in scoreboard.json. Whole period checks are 600 arrivals out of 636 expected, 20 rebooked out of 40 eligible, 12 marked replacements out of 84 cancellations and six completed recalls out of 36. Replacement flags are a proxy. A single appointment snapshot cannot prove a refill.

## Billing and sensitive records

* Videos 7 and 18 use the invoice fixture or manual trial billing. Treat invoices as read only. Count 18 open, 16 paid, four closed and two open credits. See the fixture guide for issue date bands. Set seven fake invoice defaults and three case contacts if supported. Compare invoice_to with the fake display name locally. If unreliable, show oldest first and tag payer by hand. No payment allocation or automatic chasing.
* Video 10 uses one template and 68 empty notes. Of 28 drafts, P1 has 12, P2 and P3 have six each and P4 has four. The other 40 are final. Linked visit ages for drafts are ten under two days, ten at three to seven days and eight older. Prefer attendee status 10 for draft and 90 for final after verification.
* Video 11 uses one template and 13 forms for tomorrow. Six are complete, seven have no completion time and five other bookings need no form. Use the final audit count. Count missing completions via filtered total_entries only inside a trusted broker. Never return the sample row. Keep a fixture if trial setup requires sending.
* Video 17 uses six billable items, four products, one concession and one tax. Compare expected prices with the three deliberate differences listed in the fixture guide. Website prices are local examples.
* Video 19 reserves the last five future bookings. In a separate trial demonstration cancel one, change one and leave three alone. Poll every 15 minutes with an inclusive updated_at checkpoint. Deduplicate by ID and updated_at. Advance only after all pages succeed. Expect polling delay. Use no webhooks, waitlist API, SMS or email. Six optional memos stay unsent.

## Privacy and trial checks

Use fake data only. Never supply a live key to chat, code, fixtures, logs or recordings. Disable all outgoing communications before setup. Keep any later trial credentials outside this project and outside AI tools.

For video 21 allow the broker only business and practitioner lookups, available times, appointment and recall counts, attendee note status counts and invoice totals. Deny writes and all other routes by default. Return counts and amounts by safe group only. Strip names, IDs, patient links, contact details, dates of birth, Medicare, DVA, telehealth URLs, invoice text, note content and form answers before logging or model access. Direct lists can include content. If the broker cannot isolate it, use the fixture.

Check these audit assumptions in the trial before recording. Test past appointments, cancellation timing and no-show flags first. Then test past due recalls, class attendees, note status, form completion, manual invoice dates, referral links, catalogue links, availability and polling. Fall back to manual trial setup or fixture counts when unsupported. Server creation and update times cannot be backdated. Use linked visit dates for notes and forms, issue dates for billing and due dates for recalls. Avoid claims about booking speed or one click setup.

## Repeat runs and cleanup

1. For any future writer, confirm the disposable trial identity. Record baseline counts and settings. Pin the seed version and date. Keep a private manifest keyed by trial, version, record type and stable fixture index. Store the date, remote ID, ownership and expected fields. Stop on a changed date until cleanup.
2. Reconcile each key before creating anything. Skip matching records. Stop on drift, ambiguous matches or missing ownership evidence. Save pending keys before requests and confirmed IDs after success. On timeout reconcile against the trial before retrying. Never match by name alone.
3. Set up sites, staff, catalogue and rosters first. Add patients and cases, then bookings, attendees, recalls, notes and forms. Add leave last. Track manual billing separately. Page through all results, stay below the audit limit of 200 requests per user per minute and respect retry delays. Compare counts with the plan. A second identical run should create zero records.
4. For cleanup stop polling and preview only owned IDs against the manifest. Preserve existing and changed records for review. Resolve manual billing in the trial UI first. Remove owned blocks, forms, notes, recalls, attendees, bookings and cases before patients. Archive owned templates, catalogue, schedules, staff and sites where supported. Restore baseline settings. If records cannot be removed, list them and retire the disposable trial with its owner. Verify baseline counts and settings before clearing local tracking state.
