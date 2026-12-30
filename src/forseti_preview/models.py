"""Core data shapes and status roll-up rules."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class VerifyStatus(str, Enum):
    VERIFIED = "VERIFIED"
    FUZZY = "FUZZY"          # close match: human check required, never citable
    NOT_FOUND = "NOT_FOUND"
    PARTIAL = "PARTIAL"
    FAILED = "FAILED"


@dataclass
class Citation:
    raw_cite: str = ""
    case_name: str = ""
    opinion_id: int | None = None
    court: str = ""
    date_filed: str = ""


@dataclass
class QuoteCheck:
    quote: str
    status: VerifyStatus


@dataclass
class VerifiedAuthority:
    citation: Citation
    quote_checks: list[QuoteCheck] = field(default_factory=list)

    @property
    def resolved(self) -> bool:
        return self.citation.opinion_id is not None

    @property
    def status(self) -> VerifyStatus:
        """Only VERIFIED is citable: resolved and every quote verified."""
        if not self.resolved:
            return VerifyStatus.FAILED
        if not self.quote_checks:
            return VerifyStatus.VERIFIED
        ok = sum(q.status == VerifyStatus.VERIFIED for q in self.quote_checks)
        if ok == len(self.quote_checks):
            return VerifyStatus.VERIFIED
        return VerifyStatus.PARTIAL if ok else VerifyStatus.FAILED

    @property
    def citable(self) -> bool:
        return self.status == VerifyStatus.VERIFIED


@dataclass
class ResearchResult:
    query: str
    jurisdiction: str
    courts: list[str]
    generated_at: str
    authorities: list[VerifiedAuthority] = field(default_factory=list)
