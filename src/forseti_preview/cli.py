"""forseti-preview CLI. Exit codes: 0 ok/verified, 1 error, 2 gate not passed."""
from __future__ import annotations

import argparse
import sys

from . import __version__
from .config import JURISDICTIONS
from .models import VerifyStatus
from .report import save_report, to_terminal
from .research import run_research, verify_authority
from .sources import SampleClient

DISCLAIMER = ("Forseti is a research tool, not a lawyer. Nothing it outputs is legal "
              "advice. Preview edition: runs on fictional sample data only.")


def _research(args) -> int:
    result = run_research(SampleClient(), args.query, args.jur, limit=args.limit)
    print(to_terminal(result))
    if args.save:
        print(f"Report saved: {save_report(result, args.out)}")
    return 0


def _verify(args) -> int:
    auth = verify_authority(SampleClient(), args.cite, args.quote or [])
    c = auth.citation
    print(f"Citation: {args.cite}")
    print(f"Resolved: {c.case_name or 'NO'}")
    for q in auth.quote_checks:
        print(f"  [{q.status.value}] \"{q.quote[:160]}\"")
    print(f"AUTHORITY STATUS: {auth.status.value}")
    return 0 if auth.status == VerifyStatus.VERIFIED else 2


def _courts(_args) -> int:
    for name, ids in JURISDICTIONS.items():
        print(f"{name:13s} -> {', '.join(ids)}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="forseti-preview", description=DISCLAIMER)
    p.add_argument("--version", action="version", version=f"forseti-preview {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("research", help="jurisdiction-filtered case research")
    r.add_argument("query")
    r.add_argument("--jur", default="demo-all", help="jurisdiction key (see: courts)")
    r.add_argument("--limit", type=int, default=8)
    r.add_argument("--save", action="store_true", help="also write a Markdown report")
    r.add_argument("--out", default="forseti_reports")
    r.set_defaults(func=_research)
    v = sub.add_parser("verify", help="standalone citation/quote gate")
    v.add_argument("--cite", required=True)
    v.add_argument("--quote", action="append", help="repeatable")
    v.set_defaults(func=_verify)
    c = sub.add_parser("courts", help="list the jurisdiction map")
    c.set_defaults(func=_courts)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except KeyError as e:
        print(f"error: {e.args[0]}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
