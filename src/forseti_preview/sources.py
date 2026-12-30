"""Case-law source interface.

The full version implements SourceClient against a live public case-law API.
The preview ships SampleClient, which reads bundled fictional data.
"""
from __future__ import annotations

import json
from importlib import resources
from typing import Protocol


class SourceClient(Protocol):
    def search(self, query: str, courts: list[str], limit: int) -> list[dict]: ...

    def lookup_citation(self, cite: str) -> dict | None: ...


def _load_sample() -> list[dict]:
    text = resources.files("forseti_preview").joinpath("data/sample_cases.json").read_text("utf-8")
    return json.loads(text)["cases"]


class SampleClient:
    """Offline client over fictional sample cases (keyword overlap search)."""

    def __init__(self, cases: list[dict] | None = None):
        self.cases = cases if cases is not None else _load_sample()

    def search(self, query: str, courts: list[str], limit: int = 8) -> list[dict]:
        terms = {t for t in query.lower().split() if len(t) > 3}
        hits = []
        for case in self.cases:
            if case["court"] not in courts:
                continue
            words = set(" ".join(case["topics"]).lower().split())
            score = len(terms & words)
            if score:
                hits.append((score, case))
        hits.sort(key=lambda h: (-h[0], h[1]["case_name"]))
        return [c for _, c in hits[:limit]]

    def lookup_citation(self, cite: str) -> dict | None:
        for case in self.cases:
            if case["cite"].lower() == cite.strip().lower():
                return case
        return None
