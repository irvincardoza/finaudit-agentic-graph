import json

import httpx
import pytest

from finaudit.recon.sec.client import (AccessDenied, MissingUserAgent, RateLimiter, SECClient, SECError, columnar_to_rows,
                                 filing_document_url, normalize_accession, parse_retry_after, validate_user_agent)
from finaudit.recon.sec.xbrl import Fact, candidate_pairs, compare_facts, extract_facts

UA = "AFB Recon Tests tester@research-lab.test"


def make_client(tmp_path, handler, **kw):
    sleeps = []
    c = SECClient(tmp_path / "cache", user_agent=UA, limiter=RateLimiter(10, clock=lambda: 0.0, sleep=lambda s: None),
                  transport=httpx.MockTransport(handler), sleep=sleeps.append, **kw)
    return c, sleeps


def test_user_agent_validation():
    assert validate_user_agent(UA) == UA
    for bad in (None, "", "python-requests/2.0", "OnlyOneToken", "My App me@example.com", "Name <you@x.org>"):
        with pytest.raises(MissingUserAgent):
            validate_user_agent(bad)


def test_ua_from_environment(monkeypatch, tmp_path):
    monkeypatch.delenv("SEC_USER_AGENT", raising=False)
    with pytest.raises(MissingUserAgent):
        SECClient(tmp_path)
    monkeypatch.setenv("SEC_USER_AGENT", UA)
    assert SECClient(tmp_path).user_agent == UA


def test_rate_limiter_default_one_rps_with_fake_clock():
    t = [0.0]
    slept = []
    rl = RateLimiter(1.0, clock=lambda: t[0], sleep=lambda s: (slept.append(s), t.__setitem__(0, t[0] + s)))
    rl.wait(); rl.wait(); rl.wait()
    assert slept == [1.0, 1.0]
    with pytest.raises(ValueError):
        RateLimiter(11)  # above SEC's stated maximum of 10 req/s


def test_declared_user_agent_sent_and_cached(tmp_path):
    seen = []

    def h(req):
        seen.append(req.headers["user-agent"])
        return httpx.Response(200, content=b"hello", headers={"content-type": "text/plain"})

    c, _ = make_client(tmp_path, h)
    r1 = c.get("https://www.sec.gov/Archives/edgar/data/1/x.htm")
    r2 = c.get("https://www.sec.gov/Archives/edgar/data/1/x.htm")
    assert len(seen) == 1 and seen[0] == UA and not r1.from_cache and r2.from_cache
    assert r1.sha256 == r2.sha256 and r1.retrieved_at == r2.retrieved_at and len(r1.sha256) == 64


def test_refuses_other_hosts_and_plain_http(tmp_path):
    c, _ = make_client(tmp_path, lambda r: httpx.Response(200))
    for u in ("https://example.com/x", "http://www.sec.gov/x", "https://evil.sec.gov.example.com/x"):
        with pytest.raises(SECError):
            c.get(u)


def test_retry_after_and_exponential_backoff_are_bounded_and_logged(tmp_path):
    codes = iter([429, 503, 503, 200])

    def h(req):
        code = next(codes)
        return httpx.Response(code, headers={"retry-after": "7"} if code == 429 else {}, content=b"ok")

    c, sleeps = make_client(tmp_path, h)
    assert c.get("https://data.sec.gov/submissions/CIK0000000001.json").status == 200
    assert sleeps == [7.0, 4.0, 8.0]                 # Retry-After honoured; then 2*2^1, 2*2^2
    assert [e["reason"] for e in c.events] == ["429", "503", "503"]


def test_gives_up_after_bounded_retries(tmp_path):
    calls = []
    c, _ = make_client(tmp_path, lambda r: (calls.append(1), httpx.Response(500))[1], max_retries=2)
    with pytest.raises(SECError):
        c.get("https://data.sec.gov/x.json")
    assert len(calls) == 3


def test_stops_on_repeated_denials_and_leaves_lock(tmp_path):
    calls = []
    c, _ = make_client(tmp_path, lambda r: (calls.append(1), httpx.Response(403, text="Access Denied"))[1], max_denials=2)
    with pytest.raises(AccessDenied):
        c.get("https://www.sec.gov/a")
    assert len(calls) == 2 and c.lock_path.exists()
    with pytest.raises(AccessDenied):
        c.get("https://www.sec.gov/b")               # lock: no further requests at all
    assert len(calls) == 2


def test_undeclared_tool_error_is_not_retried(tmp_path):
    calls = []
    c, _ = make_client(tmp_path, lambda r: (calls.append(1), httpx.Response(403, text="Undeclared Automated Tool"))[1])
    with pytest.raises(AccessDenied):
        c.get("https://www.sec.gov/a")
    assert len(calls) == 1


def test_submissions_merges_historical_files(tmp_path):
    main = {"name": "Synthetic Co", "filings": {"recent": {"accessionNumber": ["0000000001-24-000001"], "filingDate": ["2024-02-01"],
            "reportDate": ["2023-12-31"], "form": ["10-K"], "primaryDocument": ["a.htm"], "isXBRL": [1], "primaryDocDescription": ["10-K"]},
            "files": [{"name": "CIK0000000001-submissions-001.json", "filingFrom": "1999-01-01", "filingTo": "2010-01-01"}]}}
    old = {"accessionNumber": ["0000000001-05-000009"], "filingDate": ["2005-03-01"], "reportDate": ["2004-12-31"], "form": ["10-K/A"],
           "primaryDocument": ["old.htm"], "isXBRL": [0], "primaryDocDescription": ["amend"]}
    urls = []

    def h(req):
        urls.append(str(req.url))
        return httpx.Response(200, json=old if "submissions-001" in str(req.url) else main)

    c, _ = make_client(tmp_path, h)
    sub = c.get_submissions("CIK1")
    assert [r["form"] for r in sub["filings"]] == ["10-K", "10-K/A"]
    assert urls[0].endswith("/submissions/CIK0000000001.json") and urls[1].endswith("CIK0000000001-submissions-001.json")


def test_accession_and_url_helpers():
    assert normalize_accession("000032019323000106") == "0000320193-23-000106"
    with pytest.raises(ValueError):
        normalize_accession("123")
    assert filing_document_url("0000320193", "0000320193-23-000106", "a.htm") == \
        "https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/a.htm"
    assert columnar_to_rows({}) == [] and parse_retry_after("12") == 12.0 and parse_retry_after("garbage") is None


# ---- XBRL comparability ----------------------------------------------------------------------
def F(**kw):
    d = dict(taxonomy="us-gaap", concept="Revenues", unit="USD", start="2023-01-01", end="2023-12-31", val=100, accn="A1",
             form="10-K", filed="2024-02-01")
    d.update(kw)
    return Fact(**d)


def test_comparable_candidate_still_needs_human_review():
    r = compare_facts(F(), F(val=90, accn="A2", form="10-K/A", filed="2024-09-01"))
    assert r["status"] == "comparable_candidate" and r["value_changed"] is True and r["requires_human_review"] is True
    assert any("NOT by itself a restatement" in n for n in r["notes"])
    assert any("NOT assumed to be the corrected" in n for n in r["notes"])


@pytest.mark.parametrize("override,frag", [
    ({"unit": "EUR"}, "unit differs"), ({"concept": "SalesRevenueNet"}, "concept differs"), ({"taxonomy": "ifrs-full"}, "taxonomy differs"),
    ({"end": "2024-12-31"}, "reporting period differs"), ({"start": "2023-04-01"}, "reporting period differs"),
    ({"accn": "A1", "filed": "2024-09-01"}, "same accession"), ({"filed": "2023-01-01"}, "not filed after"), ({"filed": None}, "filing date missing"),
])
def test_unresolved_comparisons_are_marked_not_guessed(override, frag):
    kw = dict(val=90, accn="A2", filed="2024-09-01")
    kw.update(override)
    r = compare_facts(F(), F(**kw))
    assert r["status"] == "unresolved" and r["value_changed"] is None and any(frag in x for x in r["reasons"])


def test_extract_and_pair_facts_from_companyfacts():
    cf = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": [
        {"start": "2023-01-01", "end": "2023-12-31", "val": 100, "accn": "A1", "form": "10-K", "filed": "2024-02-01"},
        {"start": "2023-01-01", "end": "2023-12-31", "val": 90, "accn": "A2", "form": "10-K/A", "filed": "2024-09-01"},
        {"start": "2022-01-01", "end": "2022-12-31", "val": 80, "accn": "A1", "form": "10-K", "filed": "2024-02-01"}]}}}}}
    facts = extract_facts(cf, "us-gaap", "Revenues")
    assert len(facts) == 3 and extract_facts(cf, "us-gaap", "Missing") == []
    pairs = candidate_pairs(facts)
    assert len(pairs) == 1 and pairs[0]["status"] == "comparable_candidate"
