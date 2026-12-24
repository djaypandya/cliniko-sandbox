# Cliniko sandbox seed audit, demand builds videos 2 to 21

Date: Thu 24 Dec 2026. No live data.
Inputs: cliniko-demand-builds-2026-12-24.md, cliniko-endpoint-map-2026-12-24.md.
Locked seed audited: 1 fake physio clinic, 2 sites, 4 practitioners, 60 fake patients, 90 days past, 30 days future, cancellations, no-shows, unpaid invoices, gaps.

## Verdict

Locked seed is close, not enough as written. It names the diary shape but not the record counts, cohorts, or non-diary records each build needs. With the minimal additions below, 16 of 20 builds work cleanly in sandbox, 4 work only with a stated workaround, none need a bigger clinic.

Workaround builds:
- Video 7 and 18, unpaid and payer split: invoice create is not in API. Seed invoices in Cliniko UI billing flow, or ship a fixture file of expected totals and teach read only ageing on whatever invoices the trial creates. Payer split is heuristic only, see below.
- Video 10, notes backlog: draft flag is filterable, but list response includes content field. Count through attendee treatment_note_status, or broker strips content server side. Never let content reach Claude or Codex.
- Video 11, intake forms: completed_at is filterable, but list response includes content answers. Same broker strip rule, or count by completed_at null with per_page 1 and total_entries only.

Hard limits to state on camera, not hide:
- No invoice create or update in API docs checked 24 Dec 2026. Invoices are read only.
- No clean payer type field found on invoice. invoice_to is free text, patient has invoice_default_to, patient_case has contact and referral_type. Split patient vs third party by matching invoice_to against patient name, label it a guess, verify in sandbox before scripting video 18. If match is unreliable, video 18 becomes oldest invoice chase list with payer column filled by hand in sheet.
- Server timestamps cannot be backdated through API. created_at and updated_at are set by Cliniko. So note age bands, form age, appointment booking lead time, and rebooking speed cannot be seeded as true history on day 1. Use appointment starts_at for diary history, issue_date for invoice ageing if UI allows, due date for recalls. For notes and forms, age band by linked appointment date, not note created_at. Say so in video.
- Past appointments: starts_at in past, cancelled_at and did_not_arrive flags must be tested in trial account. If API rejects past create or cancel timestamps, seed past diary in UI or reduce to fixture counts. Test before promising one click seed in video 1.
- Referral quality and drop-off with 60 patients gives demo sized groups, 8 to 15 per source or cohort. Fine to teach method, too small to claim statistical proof. Say counts, not percentages with false precision, or show both with n.

## Matrix, videos 2 to 21

Seed method key: API = create through Cliniko API in sandbox. UI = manual in Cliniko trial interface. Fixture = repo file with expected values, used when API cannot create record. Verify = operation exists in docs map, exact create fields to confirm in trial before recording.

| Video | Required fake records, fields, date spread, counts | Endpoint read/write | Seed method | Gap in locked seed | Verdict |
|---|---|---|---|---|---|
| 2. 7am cancellation cost | Past 90d individual appointments: 600 attended, 48 late cancel, 36 early cancel, 36 did not arrive. Fields starts_at, ends_at, cancelled_at, cancellation reason if available, did_not_arrive, practitioner, business, appointment_type, patient link. Late cancel defined cancel under 24h before start, seed cancelled_at 2 to 20h before starts_at for late group, 2 to 7d before for early group. Price per type to value lost slot. Spread across 4 practitioners and weekdays, one practitioner worse rate. | Individual appointments read, filters cancelled_at, did_not_arrive | API create, cancel operation for cancelled group, verify past dates and cancelled_at control. Fixture fallback for counts. | Locked seed says cancellations and no-shows, no counts, no late vs early split, no price link. | Works if past cancel seeding verified. Dollar value uses appointment type price, label estimate. |
| 3. Fill tomorrow gaps | Future diary next 7d with named gaps: tomorrow 6 gaps across 2 sites, 3 high value initial slots, 3 follow up. Daily availability per practitioner site, unavailable lunch blocks, booked appointments around gaps. Fields starts_at, practitioner, business, appointment_type, show_in_online_bookings true for types used. | Available times read, individual appointments read, daily availabilities read | UI or API for availability, verify write. API appointments and unavailable blocks. Settings online booking on. | Gaps named, no tomorrow specific pattern, no availability roster. | Works. Available times range limit about 7d, fits build. |
| 4. Patient never rebooked | 60 patients split: 24 attended last 30d with no future booking, 20 attended last 30d with future booking, 16 not attended last 30d. Fields patient link, starts_at past and future, practitioner, appointment_type. Exclude discharged style cohort: 4 of 24 marked recall or notes flag in fixture so build teaches filter, not chase everyone. | Individual appointments read, patients read count only | API appointments. Discharge flag fixture, no clean field assumed. | No rebook cohort split. 60 patients alone does not guarantee both groups exist. | Works with cohort quotas. Output count by practitioner, names stay in Cliniko. |
| 5. New patient rang mid-treatment | Next initial slot differs by site: Site A next initial in 2d, Site B tomorrow, one practitioner fully booked 5d. Initial type 45 min, show_in_online_bookings true, practitioners shown, minimum advance time setting low enough. | Available times next_available_time read | Availability UI/API verify, appointments API, settings UI. | No next slot contrast, online booking settings not in locked seed. | Works. Teach settings gate available times. |
| 6. Recalls nobody owns | 36 recalls: 12 overdue 1 to 30d, 12 due next 14d, 12 due later or done. 3 recall types, review, reactivation, post op check. Fields patient link, recall_type, due date field verify name, recalled flag or date verify, practitioner if available. | Recalls read, recall types read, create shown | API create recalls and types, verify due date can be past. | Recalls mentioned in endpoint map seed, not counted or dated. | Works if past due date accepted. Else UI seed overdue group. |
| 7. Unpaid drawer Monday list | 40 invoices: 18 open, 16 paid, 4 closed, 2 open credit. Open ageing by issue_date: 6 at 1 to 7d, 5 at 8 to 14d, 4 at 15 to 30d, 3 over 30d. Fields status, issue_date, net_amount, business, practitioner, patient link stripped in output, invoice_to. Totals differ by site. | Invoices read only | UI billing flow or fixture. No API create. | Unpaid invoices named, no status mix, ageing bands, or seed method. Biggest gap. | Conditional. Teach read only. Do not promise API seed. |
| 8. Owner morning 3 lines | One seed day with all signals: today 18 booked, 4 gaps, yesterday 2 cancels, recalls due 5, open invoice total from video 7. Reuses videos 3, 6, 7 records, no extra cohort. | Appointments, available times, recalls, invoices read | Same as source builds | No single day where all signals fire together. | Works once 3, 6, 7 seeded. Relative date seed so today is always seed day plus offset, script must roll dates or reseed. |
| 9. Full calendar is not progress | Contrast practitioners: P1 92% utilised, low price follow ups, revenue per available hour low. P2 74% utilised, initials and reviews, revenue per hour high. P3 mid, P4 part time. Need daily availability hours 90d pattern, unavailable blocks, attended appointments by type, paid invoice totals by practitioner. Fields duration, type price, invoice net_amount, practitioner, business, issue_date. | Appointments, daily availabilities, unavailable blocks, invoices read | Appointments API, availability UI/API verify, invoices UI/fixture | No practitioner contrast, no available hours denominator, no revenue link. | Conditional on invoices. Revenue per available hour is derived, not a Cliniko field. Label method, paid invoices only, exclude open. |
| 10. Notes backlog without reading notes | 28 draft notes, 40 final notes, spread 4 practitioners, one practitioner 12 drafts. Fields draft boolean, finalized_at, practitioner, patient link, created_at, content nonsense fake or empty. Age band by linked appointment starts_at: 10 under 2d, 10 at 3 to 7d, 8 over 7d. Template 1. | Treatment notes read filter draft, practitioner_id. Attendees read filter treatment_note_status 10 draft, 90 final | API create treatment note shown, draft field in create body. Content empty or nonsense. | Few fake draft notes only in endpoint map, no count, practitioner spread, or content strip rule. | Conditional. Draft count possible, content returned in list, so broker strip or attendee status count. Age by appointment date, created_at cannot backdate. |
| 11. Intake forms missing tomorrow | Tomorrow 18 appointments, 7 with incomplete intake form, 11 complete or not required. 1 form template, 18 patient forms linked attendee or booking, completed_at set for 6, null for 7 incomplete, 5 no form required. Fields completed_at, expires_at, patient, attendee, booking, business, content empty fake. | Patient forms read filter completed_at, appointments read | Verify create operation. Likely UI send form flow or API create, test. Fixture fallback. | Forms only as risk fixture, no tomorrow link or completion split. | Conditional. Content answers returned, count only through broker or total_entries. If create not possible, UI seed 13 forms. |
| 12. Drop-off visit 1 to 4 | Patient visit cohorts by attended count in 90d: 14 with 1 visit only, 12 with 2, 10 with 3 to 4, 24 with 5 plus or future booked. First visit dates spread 90d, initial type first for new cohort. Fields patient link, starts_at, appointment_type, attended vs cancel or DNA excluded. | Appointments read grouped by patient id hashed | API appointments with cohort quotas | Repeat and lapsed named, no visit count distribution. 60 patients can support, but random seed will not. | Works with quotas. Small n, show counts. |
| 13. Referrer sends patients who stay | 5 referral sources or types: GP 14 patients, Google 14, word of mouth 12, insurer or third party 10, other 10. Quality contrast: GP fewer new but more visits per patient, Google more new, more 1 visit drop-off. Fields patient referral source link, referral_source, referral_source_type, attended appointments per patient, future booking flag. | Patients read, referral sources read, referral source types read, appointments read | Verify referral source create and patient link field. UI fallback for source assignment. | Referral spread named, no source quotas or stay contrast. Link field not verified. | Conditional verify. Method works, group sizes demo only. Do not rank referrers on 10 patients as proof. |
| 14. Class half empty | 8 group appointments next 14d, max_attendees 8 each, attendees 3 to 8, two classes full, three half, three low. Past 8 classes with attendee cancelled or DNA flags if available. Fields group starts_at, ends_at, max_attendees, patient_ids, attendees link, practitioner, business, appointment_type class 60 min. Manual waitlist sheet fixture 6 fake names, no API claim. | Group appointments read, attendees read, create group shown in docs search, verify attendee add | API group create verify, UI fallback. Waitlist fixture only. | Class with attendees singular in endpoint map, no fill spread or capacity. | Works if group create verified. Fill rate = attendees divided by max_attendees. Waitlist match manual demo only. |
| 15. Leave cover without chaos | 1 practitioner leave block 3d next 30d, 9 future appointments affected if block added after booking, plus lunch blocks daily, 1 room block. Fields unavailable block starts_at, ends_at, type, practitioner, business, notes generic. Affected appointments list count only. | Unavailable blocks write and archive, appointments read | API unavailable blocks write shown. Seed appointments first, then block, check conflict behaviour. | One leave block named, no affected appointments or rebook task count. | Works. Test whether Cliniko blocks overlap or warns. Teach human rebook, no auto move claim. |
| 16. Duplicate patient split history | 3 duplicate pairs inside 60: same or similar name, same date of birth, different phone or email, appointments split across both records. Plus 2 near misses same name different DOB. Fields first_name, last_name, date_of_birth, email, phone, created_at. | Patients read search, archive shown, merge stays human UI | API patients create | No duplicates in locked seed. | Works. Effective unique people 57, state it. Never auto merge. |
| 17. Price mismatch | 5 appointment types, 6 billable items, 4 products, links appointment_type_billable_items. Seed 3 mismatches: website fixture price differs, billable item price differs from type expectation, product class pack price stale. Fields type duration, billable item price, product price, concession price 1, tax 1. Website price fixture file, no website endpoint. | Appointment types, billable items, products, appointment type billable items read, verify writes | UI or API verify for catalogue create. Fixture for website prices. | Products and billable items named, no mismatch design. | Works as checker. Mismatch is seeded on purpose, label it. |
| 18. Third-party payer owes | Subset of video 7 open invoices: 7 third party style invoice_to values, fake insurer, employer, case manager names, oldest 45d, total larger than patient open total. 11 patient open. Patient invoice_default_to set for 7 patients, patient_case contact for 3. Fields invoice_to, status, issue_date, net_amount, patient link, patient_case link if present. | Invoices read, patients read, patient cases read | UI invoices, UI or API patient cases verify | No payer split in locked seed, field reliability unknown. | Conditional, weakest build. Payer split heuristic from invoice_to text. Verify in sandbox, else hand tag in sheet and teach limit. |
| 19. Cancel alert without webhooks | 5 future appointments designated poll test set, cancel 1 during demo, update 1, leave 3 unchanged. Fields updated_at, cancelled_at, starts_at, practitioner, business. Poll script stores last updated_at, dedupes by id plus updated_at. | Appointments read filter updated_at, cancel write sandbox | API cancel during demo | No poll test set or dedupe state. | Works. Honest delay, 15 min poll, rate limit 200 per minute per user. |
| 20. Front desk scoreboard | Reuses 90d attended, cancel, DNA, rebook cohort, gap fill proxy, recalls done. Fields starts_at, did_not_arrive, cancelled_at, future booking flag, recall recalled flag, practitioner, business, week bucket. Gap fill needs cancelled slot later filled flag fixture, API cannot prove fill from one record. | Appointments, recalls read | API records plus fixture for gap fill and recall done if flag absent | No scoreboard definitions or weekly buckets. | Works with definitions stated. Arrival rate and rebooking rate derived. Gap fill proxy only, label it. |
| 21. Broker dashboard capstone | Reuses all above. Broker allowlist read endpoints only: businesses, practitioners, available times, appointments counts, recalls counts, attendee note status counts, invoices totals. Writes blocked. Field strip list names, contact, notes, content, Medicare, DVA, telehealth url, invoice patient link. | Broker over read endpoints, no direct key in chat | Repo code plus seed above | Locked seed enough only after additions. No allowlist or strip list in seed spec. | Works as capstone if videos 7, 10, 11 workarounds accepted. Dashboard shows counts and totals only. |

## Minimal additions to locked seed

Keep 2 sites, 4 practitioners, 60 patients, 90d past, 30d future. Add quotas and record types, do not grow clinic.

1. Diary quotas: 720 past individual appointments, 600 attended, 48 late cancel, 36 early cancel, 36 DNA. 240 future individual appointments next 30d, tomorrow fixed pattern 18 booked and 6 gaps. Relative dates from seed day.
2. Patient cohorts inside 60: rebook split 24 no future, 20 future booked, 16 inactive recent. Visit count split 14 one visit, 12 two visits, 10 three to four, 24 five plus or future. Referral split GP 14, Google 14, word of mouth 12, third party 10, other 10. Duplicate pairs 3, near misses 2. Cohorts overlap by design, seed script assigns each patient a cohort tag in fixture file, not in Cliniko notes.
3. Practitioner contrast: P1 full low revenue per hour, P2 less full high revenue per hour, P3 mid, P4 part time. Daily availability roster per site, lunch blocks, 1 leave block, 1 room block.
4. Appointment types 5: initial 45, follow up 30, review 20, telehealth 30, class 60. Prices set, one type hidden from online bookings, initial shown. Online booking settings on for both sites and all practitioners except hidden type.
5. Recalls 36, 3 types, overdue, due soon, later or done split 12 each.
6. Invoices 40 by UI or fixture: open 18 with ageing bands, paid 16, closed 4, open credit 2. Third party style invoice_to on 7 open. Patient cases 3 linked if UI allows.
7. Notes 68: draft 28, final 40, nonsense or empty content, practitioner spread, age by appointment date.
8. Forms: 1 template, 13 forms for tomorrow cohort, 6 complete, 7 incomplete, 5 tomorrow appointments no form required.
9. Groups: 16 class appointments, 8 past, 8 future, max_attendees 8, fill spread full, half, low. Waitlist sheet fixture 6 fake entries.
10. Catalogue: billable items 6, products 4, concession 1, tax 1, 3 seeded price mismatches, website price fixture.
11. Poll test set: 5 future appointments flagged in fixture, 1 to cancel live in video 19.
12. Fixture file in repo: cohort tags, expected counts per video, website prices, waitlist sheet, gap fill proxy, discharge exclusions. No patient names in public fixture beyond fake seed names already in sandbox, use patient index numbers.

## Final seed counts

| Record | Count | Notes |
|---|---:|---|
| Businesses, sites | 2 | North Site, South Site, fake names |
| Practitioners | 4 | 2 per site base, mixed days, contrast utilisation and price mix |
| Patients | 60 records, 57 unique fake people | 3 duplicate pairs inside 60, referral and cohort quotas above |
| Appointment types | 5 | Initial, follow up, review, telehealth, class |
| Daily availability patterns | 8 | Practitioner by site roster, verify seed method |
| Unavailable blocks | 44 | Lunch blocks 40, leave 1 block 3d, room 1, meeting 2 |
| Past individual appointments, 90d | 720 | 600 attended, 48 late cancel, 36 early cancel, 36 DNA |
| Future individual appointments, 30d | 240 | Tomorrow 18 booked, 6 gaps, poll test 5 inside count |
| Group appointments | 16 | 8 past, 8 future, max 8 attendees |
| Group attendee records | about 80 | Fill spread, exact count from seed script output |
| Recalls | 36 | 12 overdue, 12 due next 14d, 12 later or done |
| Recall types | 3 | Review, reactivation, post op check |
| Referral sources or types | 5 groups | GP, Google, word of mouth, third party, other |
| Invoices | 40 | Open 18, paid 16, closed 4, open credit 2, UI or fixture seed |
| Patient cases | 3 | Third party payer link test |
| Treatment notes | 68 | Draft 28, final 40, empty or nonsense content |
| Patient forms | 13 | 6 complete, 7 incomplete, tomorrow cohort |
| Form templates, note templates | 1 each | Generic fake template |
| Billable items | 6 | Consult items and class pack |
| Products | 4 | Tape, brace, class pack, heat pack |
| Communications memos | 6 | Optional, memo only, not sent, label clearly |
| Fixture files | 4 | Cohort and expected counts, website prices, waitlist sheet, scoreboard definitions |

Total API seeded records about 1,150 plus attendee records. At 200 requests per minute per user, seed script needs pacing, pagination checks, dry run, and idempotent rerun guard. One click claim only after trial test proves past appointments, cancels, recalls past due, group attendees, forms, and catalogue creates.

## Impossible or do not claim

- Invoice create, update, payment allocation through API: not found. UI or fixture only.
- Payer type as clean field: not found. invoice_to text match is heuristic.
- Note or form count with zero content exposure through direct list call: list returns content. Broker strip or total_entries count only.
- Backdated created_at, updated_at, note age, form age, booking lead time: server set. Use starts_at, issue_date, due date, linked appointment date.
- Waitlist API, webhooks, SMS send, email send: not found. Manual sheet, polling, memo only.
- Referral quality proof from 60 patients: demo method only, small groups.
- Revenue per hour as Cliniko field: derived from paid invoices and available hours, method must be shown.
- Gap fill proof from appointments alone: proxy or fixture, cancelled slot filled needs slot level tracking over time.
- Auto merge duplicates, auto rebook leave patients, auto chase payer: human decision in Cliniko, build flags only.

## Pre-recording sandbox tests, in order

1. Create past appointment, cancel it, check cancelled_at control and did_not_arrive flag.
2. Create recall with past due date, check recalled flag field name.
3. Create group appointment with max_attendees and patient_ids, read attendees count.
4. Create draft treatment note empty content, filter draft true, check content in response, test attendee treatment_note_status count.
5. Create or send patient form, complete one, filter completed_at, check content in response.
6. Create invoice in UI from appointment, set issue_date past, invoice_to third party text, read back fields.
7. Assign referral source to patient, read back link field.
8. Set daily availability and online booking settings, check available times tomorrow gaps and next initial.
9. Poll updated_at after live cancel, check dedupe and delay.
10. Rerun seed script dry run, confirm no duplicates, counts match fixture expected counts.

## Sources

- Demand builds: ~/workspace/proactivity/cliniko-demand-builds-2026-12-24.md
- Endpoint map: ~/workspace/proactivity/cliniko-endpoint-map-2026-12-24.md
- Cliniko treatment note, draft boolean, draft filter, content in list: https://docs.api.cliniko.com/openapi/treatment-note
- Cliniko patient form, completed_at, content in list: https://docs.api.cliniko.com/openapi/patient-form
- Cliniko invoice, invoice_to, status, issue_date, no create in map: https://docs.api.cliniko.com/openapi/invoice
- Cliniko group appointment, max_attendees, patient_ids, attendees link: https://docs.api.cliniko.com/openapi/group-appointment
- Cliniko attendee, treatment_note_status draft 10 final 90: https://docs.api.cliniko.com/openapi/attendee
- Cliniko patient, invoice_default_to, consent fields: https://docs.api.cliniko.com/openapi/patient
- Cliniko patient case, contact, referral_type, invoices link: https://docs.api.cliniko.com/openapi/patient-case
