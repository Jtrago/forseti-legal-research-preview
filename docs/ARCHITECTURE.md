# Architecture (preview)

> Preview edition — core logic not included; sample data is fictional.

## Modules

| Module | Full version | This preview |
|---|---|---|
| `cli.py` | Argument parsing, exit codes, report saving | Same commands and exit codes; adds optional report saving (`--save`, `--out`), no `--after` date filter |
| `config.py` | Jurisdiction map of real court IDs, token lookup | Fictional jurisdiction map, no token |
| `models.py` | Citation, QuoteCheck, VerifiedAuthority, ResearchResult | Same shapes and status roll-up |
| `sources.py` | Live case-law client with retries and rate limiting | `SourceClient` protocol + `SampleClient` over bundled fictional JSON |
| `gate.py` | Verification engine (normalization, exact and near-match scoring) | `ReplayGate` that returns statuses recorded in the sample data |
| `research.py` | Search -> fetch -> passage extraction -> gate | Search -> recorded passages -> gate |
| `report.py` | Terminal + Markdown rendering | Same |

## Design principles

1. **Deterministic first.** The research path uses no language model. Any future
   drafting layer may only consume material that has already passed the gate.
2. **Fail closed.** Anything short of an exact, confirmed match is not citable.
3. **Scriptable.** A non-zero exit code means the gate did not pass.
4. **Offline-testable.** The source client is an interface, so tests use fakes.
