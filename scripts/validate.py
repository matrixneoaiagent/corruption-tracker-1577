#!/usr/bin/env python3
"""Validate the corruption-tracker dataset and rebuild CSV + stats.

Usage: python3 scripts/validate.py
Exit code 1 if any check fails.
"""
from __future__ import annotations
import csv, json, re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "events.json"
CSV = ROOT / "data" / "events.csv"

STATUSES = {
    "Documented fact", "Allegation", "Criminal charge", "Court ruling",
    "Official finding", "Settlement", "Under investigation",
}
REQUIRED = {"id", "date", "title", "summary", "category", "status", "people", "orgs", "sources"}


def fail(msg: str) -> None:
    print("FAIL:", msg)
    global errors
    errors += 1


def main() -> int:
    global errors
    errors = 0
    payload = json.loads(DATA.read_text())
    events = payload["events"]

    ids, titles = set(), set()
    for e in events:
        missing = REQUIRED - set(e)
        if missing:
            fail(f"{e.get('id')}: missing fields {sorted(missing)}")
            continue
        if e["id"] in ids:
            fail(f"duplicate id {e['id']}")
        ids.add(e["id"])
        if e["title"].lower() in titles:
            fail(f"duplicate title: {e['title']}")
        titles.add(e["title"].lower())
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", e["date"]):
            fail(f"{e['id']}: bad date {e['date']}")
            continue
        try:
            d = date.fromisoformat(e["date"])
        except ValueError:
            fail(f"{e['id']}: invalid date {e['date']}")
            continue
        if not (date(2025, 1, 20) <= d <= date(2026, 12, 31)):
            fail(f"{e['id']}: date outside coverage {e['date']}")
        if e["status"] not in STATUSES:
            fail(f"{e['id']}: unknown status {e['status']}")
        if len(e["summary"]) < 60:
            fail(f"{e['id']}: summary too short")
        if not e["sources"]:
            fail(f"{e['id']}: no sources")
        for s in e["sources"]:
            if not re.match(r"https?://", s.get("url", "")):
                fail(f"{e['id']}: bad source URL {s.get('url')}")

    ordered = sorted(events, key=lambda x: x["date"])
    months = sorted({e["date"][:7] for e in events})
    print(f"entries={len(events)} sources={len({s['url'] for e in events for s in e['sources']})} "
          f"months={len(months)} span={months[0]}..{months[-1]}")
    print("statuses:", {s: sum(1 for e in events if e["status"] == s) for s in sorted(STATUSES)})

    with CSV.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "date", "title", "summary", "category", "status", "people",
                    "organizations", "money", "tags", "sources"])
        for e in ordered:
            w.writerow([e["id"], e["date"], e["title"], e["summary"], e["category"],
                        e["status"], "; ".join(e["people"]), "; ".join(e["orgs"]),
                        e.get("money") or "", "; ".join(e.get("tags") or []),
                        " | ".join(s["url"] for s in e["sources"])])
    print("wrote", CSV)
    if errors:
        print(f"{errors} error(s)")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
