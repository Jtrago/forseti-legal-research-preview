import pytest

from forseti_preview.models import VerifyStatus as S
from forseti_preview.report import save_report, to_markdown, to_terminal
from forseti_preview.research import run_research, verify_authority
from forseti_preview.sources import SampleClient


def test_research_filters_by_jurisdiction():
    r = run_research(SampleClient(), "duty to mitigate damages", "demo-state", now="2026-01-15T12:00:00")
    names = [a.citation.case_name for a in r.authorities]
    assert names == ["Avery v. Northwind Supply Co."]
    assert r.authorities[0].status == S.VERIFIED


def test_reports_render_status_and_disclaimer(tmp_path):
    r = run_research(SampleClient(), "damages habitability", "demo-all", now="2026-01-15T12:00:00")
    term, md = to_terminal(r), to_markdown(r)
    assert "[FUZZY - manual check]" in term and "Not legal advice" in md
    path = save_report(r, tmp_path)
    assert path.name == "damages-habitability-2026-01-15.md" and path.read_text().startswith("# Forseti")


def test_verify_unknown_citation_fails():
    a = verify_authority(SampleClient(), "999 Nowhere 1", ["anything"])
    assert a.status == S.FAILED


def test_unknown_jurisdiction_lists_options():
    with pytest.raises(KeyError) as e:
        run_research(SampleClient(), "x", "atlantis")
    assert "demo-state" in str(e.value)
