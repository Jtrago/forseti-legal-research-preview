"""Verification gate interface.

Preview edition: the real engine (text normalization, exact and near-match
scoring against the full opinion text) is not included. ReplayGate returns the
status recorded for each passage in the sample data so the end-to-end flow can
be demonstrated offline.
"""
from __future__ import annotations

from typing import Protocol

from .models import QuoteCheck, VerifyStatus


class Gate(Protocol):
    def check(self, case: dict | None, quote: str) -> QuoteCheck: ...


class ReplayGate:
    def check(self, case: dict | None, quote: str) -> QuoteCheck:
        if case is None:
            return QuoteCheck(quote, VerifyStatus.NOT_FOUND)
        recorded = case.get("recorded_checks", {})
        status = recorded.get(quote.strip(), VerifyStatus.NOT_FOUND.value)
        return QuoteCheck(quote, VerifyStatus(status))
