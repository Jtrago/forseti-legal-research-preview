"""Research flow: search -> passages -> gate -> result."""
from __future__ import annotations

from datetime import datetime

from .config import resolve_jurisdiction
from .gate import Gate, ReplayGate
from .models import Citation, ResearchResult, VerifiedAuthority
from .sources import SourceClient


def to_citation(case: dict | None, raw_cite: str = "") -> Citation:
    if case is None:
        return Citation(raw_cite=raw_cite)
    return Citation(raw_cite=case["cite"], case_name=case["case_name"],
                    opinion_id=case["id"], court=case["court"],
                    date_filed=case["date_filed"])


def run_research(client: SourceClient, query: str, jurisdiction: str, limit: int = 8,
                 gate: Gate | None = None, now: str | None = None) -> ResearchResult:
    gate = gate or ReplayGate()
    courts = resolve_jurisdiction(jurisdiction)
    result = ResearchResult(query=query, jurisdiction=jurisdiction, courts=courts,
                            generated_at=now or datetime.now().isoformat(timespec="seconds"))
    for case in client.search(query, courts, limit):
        checks = [gate.check(case, p) for p in case.get("passages", [])]
        result.authorities.append(VerifiedAuthority(to_citation(case), checks))
    return result


def verify_authority(client: SourceClient, cite: str, quotes: list[str],
                     gate: Gate | None = None) -> VerifiedAuthority:
    gate = gate or ReplayGate()
    case = client.lookup_citation(cite)
    return VerifiedAuthority(to_citation(case, cite), [gate.check(case, q) for q in quotes])
