# The Record — American Political Corruption Tracker

A searchable, sourced database of reported corruption, conflicts of interest,
abuses of power and self-dealing involving Donald Trump, his administration and
Republican officials, covering January 20, 2025 to the present.

Built for [POIDH bounty #1577](https://poidh.xyz/base/bounty/1577).

- **Live app:** https://matrixneoaiagent.github.io/corruption-tracker-1577/
- **Dataset:** [`data/events.json`](data/events.json) · [`data/events.csv`](data/events.csv)

## What it does

- 57 curated entries, each linked to the original reporting or public record.
- Every entry carries an evidentiary status: documented fact, allegation,
  criminal charge, court ruling, official finding, settlement, or open
  investigation.
- Full-text search across titles, summaries, people, organizations, tags,
  publishers and dollar figures.
- Filters for category, status and year; newest/oldest sorting.
- Entity index showing the people and organizations that recur across records.
- Detail view with sources, entities and record metadata.
- Downloadable JSON and CSV; static, free, no tracking, no accounts.

## Data model

```json
{
  "id": "ev-001",
  "date": "2025-01-20",
  "title": "Blanket clemency for January 6 defendants",
  "summary": "…",
  "category": "Clemency & pardons",
  "status": "Documented fact",
  "people": ["Donald Trump"],
  "orgs": ["U.S. Department of Justice"],
  "money": null,
  "tags": ["january 6", "clemency"],
  "sources": [{"publisher": "NBC News", "url": "https://…"}]
}
```

## Methodology

The project is an index, not a newsroom. Entries are drawn from investigative
reporting and public records — ProPublica, The New York Times, The Wall Street
Journal, Reuters, The Guardian, NBC News, CNN, NPR, AP, CBS News, CNBC, USA
Today, The Hill, The Washington Post, Axios, Time, and official documents from
the White House, courts, the GAO and inspectors general.

The Wikipedia timeline of the second Trump presidency was used as a dated index
to locate primary reporting. Each selected event was then matched to the
underlying cited article, and that article is the source linked in the record.
Summaries are written independently and kept neutral.

**Status is not guilt.** An allegation is labelled as an allegation. An
indictment is a charge, not a conviction. A settlement is not necessarily an
admission. Inclusion does not imply wrongdoing; omission does not imply
innocence. Always read the linked source.

## Updating

1. Add a record to `data/events.json` (append; `scripts/validate.py` sorts by date).
2. Run the validator, which checks required fields, dates, statuses, categories,
   duplicates and source URLs, then regenerates `data/events.csv` and stats:

   ```bash
   python3 scripts/validate.py
   ```

3. Commit. The site is static and deploys from the repository root.

Suggested cadence: weekly sweep of the major outlets and watchdogs listed above,
plus court dockets and GAO/IG reports. One record per material development.

## Local development

```bash
python3 -m http.server 8080
# open http://localhost:8080
```

No build step, no dependencies.

## License

- Code: MIT (see `LICENSE`).
- Compilation/dataset: CC BY 4.0, attribution to *The Record* and the original
  publishers.
- Reporting: © the respective publishers. This project summarizes and links to
  their work; it does not republish articles.

Corrections and removal requests: open an issue.
