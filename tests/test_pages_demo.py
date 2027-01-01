"""The GitHub Pages demo must use the same sample data as the package."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_pages_sample_data_matches_package():
    pkg = json.loads((ROOT / "src/forseti_preview/data/sample_cases.json").read_text("utf-8"))
    site = json.loads((ROOT / "docs/sample_cases.json").read_text("utf-8"))
    assert site == pkg


def test_pages_demo_keeps_fictional_notice():
    html = (ROOT / "docs/index.html").read_text("utf-8")
    assert "Fictional data" in html and "not legal advice" in html
