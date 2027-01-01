# Forseti — Citation-Checked Legal Research CLI (Preview Edition)

> **Preview edition — core logic not included; sample data is fictional.**
> This repository shows the interface, data model, report format and overall
> design of Forseti. The live case-law client and the citation/quote
> verification engine are kept in a private repository. Every case, citation
> and quote in this repo is invented for demonstration.

**Live demo:** [jtrago.github.io/forseti-legal-research-preview](https://jtrago.github.io/forseti-legal-research-preview/) runs the search, verification replay and status rules in your browser on the same fictional sample data.

![Terminal capture of forseti-preview on fictional sample data: a research query returns a VERIFIED sample case, verify confirms a recorded quote, and verify rejects a quote that is not in the sample with exit code 2](docs/images/research-and-verify.png)

Forseti is a command-line research assistant for people preparing their own
court filings without a lawyer. Its central rule is simple: **only material that
has been checked against the source opinion text is marked citable.** Anything
that cannot be confirmed is flagged for a human to review, never silently
passed through.

It is a research aid, not a lawyer, and nothing it prints is legal advice.

> **Verification disclaimer.** Every result in this preview, including `verify`,
> is a replay of **fictional sample data**. A `VERIFIED` status here does not
> confirm that a real case or quote exists. Nothing this tool prints is legal
> advice, and **a human must review every citation and quote** against the
> original source before relying on it.

## Why it exists

AI-assisted legal writing has a well-known failure mode: confident citations to
cases or quotes that do not exist. Forseti treats verification as a hard gate
rather than a best effort:

| Status | Meaning | Citable? |
|---|---|---|
| `VERIFIED` | Citation resolved and every quoted passage was found in the opinion text. If no quotes were given, this only means the citation resolved | Yes |
| `FUZZY` | A close but not exact match was found | No — check by hand |
| `NOT_FOUND` | The quoted passage was not found | No |
| `PARTIAL` | Citation resolved, but only some quotes verified | No |
| `FAILED` | Citation could not be resolved | No |

## How the full version works

```
question + jurisdiction
   -> case-law search (public court-opinion API, jurisdiction and date filters)
   -> fetch opinion text for each hit
   -> extract verbatim passages relevant to the question
   -> verification gate: every passage and citation re-checked against source
   -> terminal summary + Markdown report
```

The full version uses the free [CourtListener](https://www.courtlistener.com/)
API from the Free Law Project. See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
for the module layout.

## What this preview includes

- The CLI (`research`, `verify`, `courts`) with the same main commands and exit codes
  (the preview adds optional `--save`/`--out` report saving and leaves out the full
  version's `--after` date filter)
- The data model and status roll-up rules (`models.py`)
- Terminal and Markdown report rendering (`report.py`)
- A `SourceClient` interface plus an offline client backed by fictional sample data
- A replay gate that returns pre-recorded statuses so the full flow can be demonstrated
- Offline tests

## What it leaves out

- The live case-law API client (search, citation lookup, opinion retrieval, rate limiting)
- The real verification engine (text normalization, matching and scoring rules)
- Passage extraction logic
- The roadmap work (drafting support and a deterministic procedure/deadline engine)

## Quick start

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e .
forseti-preview courts
forseti-preview research "duty to mitigate damages" --jur demo-state
forseti-preview verify --cite "12 Demo App. 345" --quote "a party must take reasonable steps to limit its losses"
```

Exit codes: `0` success / verified, `1` error, `2` the verification gate did
not pass (useful in scripts).

Example output (fictional data):

```
FORSETI RESEARCH (preview) — 2026-01-15T12:00:00
Query: duty to mitigate damages
Jurisdiction: demo-state (demo-supreme, demo-appeals)
Rule: only VERIFIED material is citable. FUZZY = check by hand.
Not legal advice. Verify everything before filing.
========================================================================

1. Avery v. Northwind Supply Co. | 12 Demo App. 345  [VERIFIED]
   demo-appeals  2019-04-02
   [VERIFIED] "a party must take reasonable steps to limit its losses"
```

## Tests

```bash
pip install -e ".[dev]"
python -m pytest -q
```

All tests run offline with no API key.

## Notes

- Case law in the full version comes from CourtListener (Free Law Project).
  Anyone running the full version needs their own free API token and should
  follow CourtListener's terms of use and rate limits.
- Forseti is not affiliated with or endorsed by the Free Law Project.
- Not legal advice. Always confirm every authority yourself before relying on it.

## License

MIT — see [LICENSE](LICENSE).
