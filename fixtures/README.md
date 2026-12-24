# Fake fixture guide

Run `python3 seed/dry_run.py --as-of 2026-12-24` from the project root with Python 3.9 or newer. Omit the date to use the computer's local day. The program reads four core files and a separate invoice example. It writes nothing. Expected counts are in the checks and in [the seed plan](../seed-spec.md).

| File | How to read it |
| --- | --- |
| cohorts.csv | One row per record. Index is the join key. Shared person numbers mark intentional duplicates. Each near_pair shares a fake name but has different birthdays. A 1 means yes for recent attendance, future booking or exclusion. Visits count attended individual visits only. |
| prices.csv | Whole Australian dollars. Blank means the field does not apply. The first five rows link each type to its billable item. The initial website price, review item and class pack product differ on purpose. |
| waitlist.csv | Six manual matches by patient index and future class number. Leave them outside the attendee counts. |
| scoreboard.json | Weekly definitions and replacement flags. Number the 48 late cancellations first, then the 36 early ones. These flags only illustrate how to count refilled slots. |
| invoices.csv | Forty fake rows. Subtract age_days from the chosen day to get issue date. net_aud is the whole example amount. Assume no partial balances. Only open rows enter ageing. Case numbers link three example contacts. |

## Invoice checks

| Age in days | Open invoices | AUD |
| --- | ---: | ---: |
| 1 to 7 | 6 | 540 |
| 8 to 14 | 5 | 450 |
| 15 to 30 | 4 | 960 |
| Over 30 | 3 | 720 |
| Total | 18 | 2,670 |

North has A$1,500 and South has A$1,170. Matching the fake label Public Test plus the record index gives 11 patient invoices worth A$990. The other seven total A$1,680. The oldest is 45 days old. This is a guess based on text. Check manually before using a payer label.

Keep these files synthetic. Never paste in an export, real contact details, credentials, note text or answers. Use the same date for repeat runs.
