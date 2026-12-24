# Cliniko sandbox videos, demand side builds

Checked Thu 24 Dec 2026. Video 1 sandbox setup. Videos 2 to 21 below.
Seed: 2 sites, 4 practitioners, 60 fake patients, 90 days past, 30 days future.
Rules: fake data only. No live key in Claude or Codex. No webhooks, waitlist API, payments, invoice create, SMS or email send claimed. Polling only. Counts before names.

## Verdict

Supply list taught endpoints. Demand list starts with money leaking this week: empty slots, patients who never rebook, recalls nobody owns, unpaid drawer, owner doing everything.
Order videos by pain owners already pay to fix, shown by AI receptionist prices A$129 to A$549/month, receptionist job KPIs, and vendor claims. Vendor numbers are sales claims, not proof.

## Evidence strength

Strong: cancellations/no-shows, rebooking/drop-off, missed calls/new patient conversion, recalls, unpaid invoices, documentation load, thin Cliniko reporting.
Medium: hiring/capacity, intake forms, referral attribution, class fill, duplicate records.
Weak: Facebook owner groups. Thu 24 Dec 2026 scan found main groups private, public groups vendor spam, zero Sydney owner pain posts. Instagram gave one strong owner reflection, Suhaanan @thessmethod, physio and director two jobs, doing everything myself, full calendar is not progress. Sydney hiring/multi-site triggers are signals, not pain quotes.
Reddit direct thread was not opened; Medium summary quoted r/physicaltherapy late cancel 12 to 14%, waitlist Google Sheet too slow. Treat as second-hand.

## Ranked pains

| Rank | Pain in owner words | Frequency / impact evidence | Money/time |
|---|---|---|---|
|1|Cancel at 7am, slot stays empty|Spryng 24 Nov 2026: 3 missed/week at $110 = about $15k/year. Meddle: cancels 4-8%, no-shows 6-10% Australian figures. Reddit via Medium: 12-14% late cancel/no-show, waitlist sheet too slow.|High money|
|2|Patient meant to rebook, never did|Coastworks: weak rebooking part of $3k-$8k/month leak claim, vendor estimate. EP Growth Ep133 rebooking, Ep132 drop-off. Job ad KPI retention/rebooking.|High money|
|3|New patient rings mid-treatment, books elsewhere|AI receptionist vendors A$129-$549/mo, Aeva claim 5-6 extra bookings/month for 2-3 practitioner clinics. Sales claim.|High money|
|4|Owner is physio, director, receptionist|Suhaanan post. Solo clinic admin after last appointment at kitchen table, Coastworks.|High time|
|5|Recalls and follow-ups have no owner|Receptionist ads: recalls, rebooking, waitlist, cancellations core duties. Cliniko recalls manual list.|Medium money/time|
|6|Unpaid drawer ages quietly|Rapid Intelligence: chasing unpaid admin no owner, third-party payer invisible. Xero avg wait 24.1 days Mar 2026 quarter cited.|High cash|
|7|Notes after hours, burnout|Zanda 2026, 682 practitioners, 47.1% moderate+ burnout risk, documentation 21h+/week near 4x high/severe risk vs 2h or less. Mostly psych, 67.5% solo, directional.|High time/retention|
|8|Reports thin, Excel by hand|Pabau/Carepatron review synthesis: reporting thin, revenue/practitioner/marketing basic, export to Excel.|Medium time|
|9|Front desk conversion not measured|PhysioNXT ad KPIs: retention, rebooking, new client conversion, waitlist/cancellations.|Medium money|
|10|Hiring because diary full, or not full enough|Instagram Sydney hiring trigger Multifidus Health, multi-site Sydney Physio Group, Function PCP. Weak direct pain.|Medium money|

## Revised 20 builds, videos 2 to 21

| Video | Demand title | Simple build in sandbox | Endpoint second | Privacy | Proof metric |
|---|---|---|---|---|---|
|2|Your 7am cancellation cost you how much?|Last 90 days late cancels + no-shows, dollars by practitioner/day|Individual appointments read|Safe aggregate|Owner comments own % or dollars|
|3|Fill tomorrow before you open|Tomorrow gaps ranked by value, next available by site|Available times, appointments|Safe aggregate|Downloads gap sheet|
|4|The patient who never rebooked|Attended last 30d, no future booking, count by practitioner|Appointments, patients count only|Personal endpoint, aggregate out|Comments rebooking rate|
|5|New patient rang, you were treating|Next initial slot answer card for front desk/AI receptionist test|Available times next|Safe aggregate|Owners test next slot time|
|6|Recalls nobody owns|Due/overdue recalls next 14d by type, owner assigned in sheet|Recalls read|Aggregate, names stay Cliniko|Recall list completed in trial|
|7|Unpaid drawer, Monday list|Open invoices 7/14/30d totals, split patient vs third-party if field allows|Invoices read|Financial aggregate|Dollars found in sandbox/comments|
|8|Owner morning 3 lines|Today: booked, gaps, cancels yesterday, recalls due, unpaid total|Appointments, recalls, invoices|Safe + financial aggregate|Owners ask for template|
|9|Full calendar is not progress|Utilisation vs revenue per available hour by practitioner/site|Appointments, availability, invoices|Financial aggregate|Comment full but broke moment|
|10|Notes backlog without reading notes|Draft note count/age band by practitioner, content never opened|Treatment notes status, verify|Sensitive endpoint, count out|Practitioners share backlog count|
|11|Intake forms missing tomorrow|Tomorrow appointments with incomplete form count|Patient forms status, appointments, verify|Sensitive endpoint, count out|Front desk time saved estimate|
|12|Drop-off after visit 1 to 4|New patients by visit count, no future booking|Appointments grouped patient id hashed|Personal, aggregate out|Retention % comments|
|13|Which referrer sends patients who stay?|Referral source x attended visits, not just new count|Patients referral, appointments|Aggregate|Marketing spend decision|
|14|Class half empty, waitlist in a sheet|Group class fill rate, empty seats next 14d, manual waitlist match demo, no API claim|Group appointments, attendees|Aggregate|Class fill %|
|15|Leave cover without diary chaos|Leave block, affected appointments count, rebook task list|Unavailable blocks write sandbox, appointments|Safe aggregate + personal task in Cliniko|Leave plan downloads|
|16|Duplicate patient, split history|Similar fake names/DOB flag, merge decision stays human in Cliniko|Patients search read|Personal, fake only|Duplicates found count|
|17|Price on website, diary, invoice mismatch|Appointment type price vs billable item/product check|Appointment types, billable items, products|Financial aggregate|Mismatches found|
|18|Third-party payer owes, patient gets chased|Ageing split payer type, chase list owner, no patient blame|Invoices read, fields verify|Financial aggregate|Oldest invoice age comments|
|19|Cancel alert without webhooks|Poll updated_at every 15 min sandbox, dedupe, alert owner, honest delay|Appointments polling|Aggregate alert|Owners ask broker version|
|20|Front desk scoreboard staff can win|Arrival rate, rebooking rate, gap fill, recall done, one page|Appointments, recalls|Safe aggregate|Scoreboard downloads|
|21|Broker dashboard, key never in chat|Capstone: gaps, rebook, recalls, notes count, unpaid, writes blocked, allowlist|Broker over read endpoints|Safe + financial aggregate|Safety call bookings, paid pilot|

## What changed from supply list

Cut setup checker, appointment mix, price checker as standalone early videos. Merged into pain titles. Added rebook, lapsed, drop-off, referrer quality, payer split, front desk scoreboard. Kept broker capstone as consult offer.

## Sources, checked 24 Dec 2026

- Spryng no-shows allied health, reviewed 24 Nov 2026: https://spryng.com.au/guides/how-to-reduce-no-shows-allied-health.html
- Coastworks solo allied admin: https://coastworksai.com.au/lab/ai-for-allied-health-clinics-sunshine-coast
- Meddle cancellation benchmarks: https://www.meddle.com.au/blog/cancellation-rate-benchmarks
- Medium Reddit summary, 11 Dec 2026, second-hand: https://medium.com/@srkdan.writes/when-a-client-cancels-at-7am-who-fills-the-slot-b5bfcdcea9aa
- Pabau Cliniko review synthesis: https://pabau.com/blog/cliniko-review/
- Carepatron Cliniko review: https://www.carepatron.com/comparison/cliniko-review
- Cliniko waitlist export help, 14 Sep 2026: https://help.cliniko.com/en/articles/4358101-export-wait-list-entries
- Cliniko reporting: https://www.cliniko.com/features/reporting/
- KookaDesk AI receptionist physio, vendor: https://www.kookadesk.com/ai-receptionist-physio-australia.html
- Aeva AI receptionist, vendor claims: https://dev.aevaai.com/au
- Agent Ivory, vendor: https://agentivory.com/
- Physio receptionist job duties/KPIs: https://www.adzuna.com.au/details/5573435406
- Traralgon physio receptionist job: https://au.jora.com/job/Receptionist-ce2718429a8a1ce6af6e79ebc99e4e50?abstract_type=extended_llm&disallow=true&fsv=false&sol_key=a0fbec4ac205e7fed2dc847416fb20ee&sp=serp_no_results&sponsored=false&sr=5&tk=8c177e42ce1640ecbcad2545d3c88470-mRd1E4dYa8VXUjT7IUtg&trigger_source=serp
- EP Growth podcast rebooking/drop-off: https://creators.spotify.com/pod/profile/hunterrehab/episodes/Ep--88---Dan-Parsons-e2n8454
- Culture of One, Business of Allied Health Ep26, 11 Sep 2026: https://www.cultureofone.com.au/insights/good-physio-private-practice-interview
- Rapid Intelligence unpaid invoices: https://www.rapidintelligence.com.au/blog-unpaid-invoices-allied-health
- Zanda burnout 2026: https://zandahealth.com/reports/state-of-burnout-in-allied-health/
- AI scribe allied health study: https://www.mskscienceandpractice.com/article/S2468-7812(25)00081-5/fulltext
- Suhaanan Instagram: https://www.instagram.com/p/DhSGcFPmHa0/
- Sydney scans local: ~/workspace/proactivity/sydney-clinic-owners-facebook-scan-2026-12-24.md and instagram scan same date. Facebook private groups weak evidence.
- Endpoint limits local: ~/workspace/proactivity/cliniko-endpoint-map-2026-12-24.md

## Open checks before recording

Invoice payer field, treatment note draft status without content, patient form status without answers, group attendee counts, referral fields. Verify in sandbox, replace build if field forces sensitive content into AI.
