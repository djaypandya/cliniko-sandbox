"""Check the fake plan in memory. No credentials, network or writes."""
import argparse
import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "fixtures"


def rows(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def check(label, actual, expected):
    if actual != expected:
        raise SystemExit(f"Quota failed: {label}")
    print(f"{label}: {actual}")


def diary():
    patients = rows("cohorts")
    check("Patients", len(patients), 60)
    people = Counter(p["person"] for p in patients)
    check("Unique people / duplicate pairs", (len(people), list(people.values()).count(2)), (57, 3))
    near = Counter(p["near_pair"] for p in patients if p["near_pair"])
    check("Near miss pairs", sorted(near.values()), [2, 2])
    sources = Counter(p["referral"] for p in patients)
    check("Referral sources", dict(sources),
          {"GP": 14, "Google": 14, "Word of mouth": 12, "Third party": 10, "Other": 10})

    # Assign each round of visits to different patients before repeating.
    visits = {int(p["index"]): int(p["visits"]) for p in patients}
    inactive = [i for i in visits if i <= 16 for _ in range(visits[i])]
    active = [i for n in range(max(visits.values())) for i in visits if i > 16 and visits[i] > n]
    dates = [-90 + n * 59 // (len(inactive) - 1) for n in range(len(inactive))]
    dates += [-90 + n * 80 // (len(active) - 29) for n in range(len(active) - 28)]
    dates += [-9] * 8 + [-5] * 10 + [-1] * 10
    drafts = [1, 2, 3, 4] * 4 + [1, 1, 2, 1, 3, 1] * 2
    targets = {1: 180, 2: 148, 3: 172, 4: 100}
    remaining = {p: n - drafts.count(p) for p, n in targets.items()}
    assignments = sorted((turn / n, p) for p, n in remaining.items() for turn in range(n))
    staff = [p for _, p in assignments] + drafts
    # Give each short course one recent visit, keeping the first visits earlier.
    for i in range(17, 37):
        last = len(active) - 1 - active[::-1].index(i)
        dates[len(inactive) + last] = -30 + i - 17
    past = list(zip(dates, inactive + active, staff))
    check("Attended by practitioner", dict(Counter(p for _, _, p in past)),
          {1: 180, 2: 148, 3: 172, 4: 100})
    cancelled = [(1 + i % 89, 2 + i % 19 if i < 48 else 24 * (2 + i % 6))
                 for i in range(84)]
    cancelled[1] = (1, 6)
    dna = [1 + i * 2 for i in range(36)]
    late = sum(hours < 24 for _, hours in cancelled)
    check("Past 90 days / attended / late / early / DNA",
          (len(past) + len(cancelled) + len(dna), len(past), late, len(cancelled)-late, len(dna)),
          (720, 600, 48, 36, 36))
    check("Yesterday cancelled slots", sum(day == 1 for day, _ in cancelled), 2)

    print("Next initial in days: North 2, South 1. P1 fully booked for 5 days.")
    print("Target utilisation: P1 92%, P2 74%.")
    today = list(range(41, 59))
    future = []
    for day in range(1, 31):
        count = 18 if day == 1 else 3 if 11 <= day <= 13 else 9 if day <= 6 else 8
        for slot in range(count):
            future.append((day, 41 + len(future) % 20, 4 if 11 <= day <= 13 else slot % 4 + 1))
    tomorrow = [row for row in future if row[0] == 1]
    check("Today booked / gaps", (len(today), len(["North", "South"] * 2)), (18, 4))
    check("Future 30 days / tomorrow booked", (len(future), len(tomorrow)), (240, 18))
    gaps = [("South", "Initial")] * 3 + [("North", "Follow up")] * 3
    check("Tomorrow gaps", dict(Counter(gaps)), {("South", "Initial"): 3, ("North", "Follow up"): 3})
    check("Leave affected bookings", sum(11 <= d <= 13 and p == 4 for d, _, p in future), 9)
    poll = dict(zip(future[-5:], ["cancel", "update", "same", "same", "same"]))
    check("Poll set", dict(Counter(poll.values())), {"cancel": 1, "update": 1, "same": 3})

    recent = {i for d, i, _ in past if -30 <= d < 0}
    booked = {i for _, i, _ in future}
    excluded = {int(p["index"]) for p in patients if int(p["exclude"])}
    for p in patients:
        i = int(p["index"])
        if (int(p["recent"]), int(p["future"])) != (i in recent, i in booked):
            raise SystemExit("Cohort tags disagree with diary")
    check("No future / rebooked / inactive / excluded / review",
          (len(recent-booked), len(recent & booked), len(visits.keys()-recent),
           len(excluded), len(recent-booked-excluded)), (24, 20, 16, 4, 20))
    counts = Counter(i for _, i, _ in past)
    check("Visits 1 / 2 / 3 to 4 / 5 plus", dict(Counter(
        "3 to 4" if n in (3, 4) else "5 plus" if n >= 5 else str(n) for n in counts.values())),
        {"1": 14, "2": 12, "3 to 4": 10, "5 plus": 24})
    notes = past[-68:]
    check("Notes / draft / final", (len(notes), len(drafts), len(notes[:-28])), (68, 28, 40))
    check("Drafts by practitioner", dict(Counter(drafts)), {1: 12, 2: 6, 3: 6, 4: 4})
    check("Draft ages under 2 / 3 to 7 / over 7 days",
          dict(Counter("under 2" if -d < 2 else "3 to 7" if 3 <= -d <= 7 else "over 7"
                       for d, _, _ in notes[-28:])), {"under 2": 10, "3 to 7": 10, "over 7": 8})
    forms = list(zip(tomorrow, ["complete"] * 6 + ["incomplete"] * 7))
    check("Forms / complete / incomplete / exempt",
          (len(forms), sum(s == "complete" for _, s in forms),
           sum(s == "incomplete" for _, s in forms), len(tomorrow)-len(forms)), (13, 6, 7, 5))


def billing():
    invoices = rows("invoices")
    check("Invoices", len(invoices), 40)
    check("Status", dict(Counter(r["status"] for r in invoices)),
          {"open": 18, "paid": 16, "closed": 4, "open credit": 2})
    bands, payers, sites, paid = Counter(), Counter(), Counter(), Counter()
    third_count = 0
    third = set()
    cases = set()
    oldest = 0
    for r in invoices:
        amount = int(r["net_aud"])
        if r["status"] == "paid":
            paid[int(r["practitioner"])] += amount
        if r["status"] != "open":
            continue
        age = int(r["age_days"])
        band = next(label for limit, label in [(7, "1-7"), (14, "8-14"), (30, "15-30"),
                                               (90, "31+")] if age <= limit)
        bands[band] += 1
        sites[r["site"]] += amount
        patient = r["invoice_to"] == "Public Test " + r["patient"]
        payers["patient" if patient else "third party"] += amount
        if not patient:
            third_count += 1
            third.add(r["patient"])
            oldest = max(oldest, age)
            if r["case"]:
                cases.add(r["case"])
    check("Open age in days", dict(bands), {"1-7": 6, "8-14": 5, "15-30": 4, "31+": 3})
    check("Third party defaults", len(third), 7)
    check("Estimated patient / third party / oldest days / cases",
          (sum(bands.values())-third_count, third_count, oldest, len(cases)), (11, 7, 45, 3))
    check("Estimated open AUD", dict(payers), {"patient": 990, "third party": 1680})
    check("Open AUD by site", dict(sites), {"North": 1500, "South": 1170})
    check("Open AUD total", sum(sites.values()), 2670)
    check("Paid AUD by practitioner", dict(paid), {1: 360, 2: 840, 3: 500, 4: 400})


def other_records():
    roster = [(p, site) for p in range(1, 5) for site in ("North", "South")]
    check("Sites / practitioners / patterns", (len({s for _, s in roster}),
          len({p for p, _ in roster}), len(roster)), (2, 4, 8))
    blocks = ["lunch"] * 40 + ["leave", "room", "meeting", "meeting"]
    check("Unavailable blocks", len(blocks), 44)
    check("Block mix", dict(Counter(blocks)), {"lunch": 40, "leave": 1, "room": 1, "meeting": 2})
    recalls = list(range(-12, 0)) + [0]*5 + list(range(1, 8)) + list(range(15, 21)) + [None]*6
    check("Recalls / overdue / due within 14 days / later or done / today",
          (len(recalls), sum(d < 0 for d in recalls if d is not None),
           sum(0 <= d < 14 for d in recalls if d is not None),
           sum(d is None or d >= 14 for d in recalls), recalls.count(0)), (36, 12, 12, 12, 5))
    past = [5, 5, 6, 6, 5, 5, 6, 5]
    upcoming = [8, 8, 4, 4, 4, 3, 3, 3]
    check("Classes / past / future / capacity / attendee records",
          (len(past+upcoming), len(past), len(upcoming), max(past+upcoming), sum(past+upcoming)),
          (16, 8, 8, 8, 80))
    check("Future class fill", dict(Counter(upcoming)), {8: 2, 4: 3, 3: 3})
    check("Manual waitlist", len(rows("waitlist")), 6)
    prices = rows("prices")
    mismatches = sum(bool(r[k]) and r[k] != r["expected"] for r in prices
                     for k in ("website", "billable", "product"))
    check("Types / billable items / products / price mismatches",
          tuple(sum(bool(r[k]) for r in prices) for k in ("minutes", "billable", "product"))
          + (mismatches,), (5, 6, 4, 3))
    scoreboard = json.loads((ROOT / "scoreboard.json").read_text(encoding="utf-8"))
    check("Gap fill proxy out of 84", len(set(scoreboard["replaced_cancellation_numbers"])), 12)
    print("Planned: 3 recall types, 1 note template, 1 form template, 1 concession, 1 tax")
    print("Optional unsent memos: 6. Core fixture files: 4 plus invoice fixture.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    day = parser.parse_args().as_of
    print(f"Offline fake plan for {day}. Dates use relative days.")
    print("Past starts", date.fromordinal(day.toordinal() - 90),
          "and future ends", date.fromordinal(day.toordinal() + 30))
    diary()
    other_records()
    billing()
    print("Quota checks passed. No writes or messages.")
