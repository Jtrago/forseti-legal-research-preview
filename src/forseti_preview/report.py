"""Render research results for the terminal and as Markdown."""
from __future__ import annotations

import re
from pathlib import Path

from .models import ResearchResult, VerifyStatus

_MARK = {VerifyStatus.VERIFIED: "[VERIFIED]", VerifyStatus.FUZZY: "[FUZZY - manual check]",
         VerifyStatus.NOT_FOUND: "[NOT FOUND]"}


def _header(r: ResearchResult) -> str:
    return (f"FORSETI RESEARCH (preview) — {r.generated_at}\n"
            f"Query: {r.query}\nJurisdiction: {r.jurisdiction} ({', '.join(r.courts)})\n"
            "Rule: only VERIFIED material is citable. FUZZY = check by hand.\n"
            "Not legal advice. Verify everything before filing.\n")


def to_terminal(r: ResearchResult) -> str:
    out = [_header(r), "=" * 72]
    if not r.authorities:
        out.append("\nNo matching authorities.")
    for i, a in enumerate(r.authorities, 1):
        c = a.citation
        out.append(f"\n{i}. {c.case_name or '(unnamed)'} | {c.raw_cite}  [{a.status.value}]")
        out.append(f"   {c.court}  {c.date_filed}")
        for q in a.quote_checks:
            out.append(f"   {_MARK.get(q.status, q.status.value)} \"{q.quote[:200]}\"")
    return "\n".join(out) + "\n"


def to_markdown(r: ResearchResult) -> str:
    lines = ["# Forseti Research Report (preview)", "", _header(r).replace("\n", "  \n"), "---"]
    for i, a in enumerate(r.authorities, 1):
        c = a.citation
        lines += [f"\n## {i}. {c.case_name or '(unnamed)'} — *{c.raw_cite}*",
                  f"**Status:** {a.status.value} | **Court:** {c.court} | **Filed:** {c.date_filed}"]
        for q in a.quote_checks:
            lines.append(f"\n> {q.quote}\n>\n> — {_MARK.get(q.status, q.status.value)}")
    return "\n".join(lines) + "\n"


def save_report(r: ResearchResult, out_dir: str | Path = "forseti_reports") -> Path:
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", r.query.lower()).strip("-")[:60] or "report"
    path = d / f"{slug}-{r.generated_at[:10]}.md"
    path.write_text(to_markdown(r), encoding="utf-8")
    return path
