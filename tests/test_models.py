from forseti_preview.models import Citation, QuoteCheck, VerifiedAuthority, VerifyStatus as S


def _auth(statuses, resolved=True):
    cite = Citation(raw_cite="1 Demo 1", opinion_id=1 if resolved else None)
    return VerifiedAuthority(cite, [QuoteCheck(f"q{i}", s) for i, s in enumerate(statuses)])


def test_unresolved_citation_fails():
    assert _auth([S.VERIFIED], resolved=False).status == S.FAILED


def test_all_verified_is_citable():
    a = _auth([S.VERIFIED, S.VERIFIED])
    assert a.status == S.VERIFIED and a.citable


def test_fuzzy_is_never_citable():
    a = _auth([S.VERIFIED, S.FUZZY])
    assert a.status == S.PARTIAL and not a.citable
    assert _auth([S.FUZZY]).status == S.FAILED
