"""Shared helpers for the irvin_* dataset builders (scripts/recon/data/make_irvin_t1_dataset.py, scripts/recon/data/make_irvin_t2_dataset.py)."""
from __future__ import annotations

import re
from urllib.parse import urlsplit, urlunsplit

from finaudit.recon.extraction.quotes import verify_quote_tolerant
from finaudit.recon.schemas import QuoteStatus, SourceKind

BULLET = " | | • | "
_ACCN_RE = re.compile(r"/Archives/edgar/data/(\d+)/(\d{18})/")
_FILED_RE = re.compile(r"filed (\d{4}-\d{2}-\d{2})")


def slug(case_id: str) -> str:
    return case_id.lower().replace("-", "")


def kind_of(desc: str, default: SourceKind) -> SourceKind:
    for tag, k in (("10-K/A", SourceKind.f10ka), ("10-Q/A", SourceKind.f10qa), ("10-Q", SourceKind.f10q), ("10-K", SourceKind.f10k)):
        if tag in desc:
            return k
    return default


def norm_sec_url(url: str) -> str:
    """Same document, canonical host: SECClient only talks to www.sec.gov / data.sec.gov."""
    u = urlsplit(url.strip())
    host = "www.sec.gov" if u.hostname in ("sec.gov", "www.sec.gov") else u.hostname
    path = u.path
    if path.startswith("/litigation/litreleases/lr-"):  # SEC moved litigation releases (old path answers 301)
        path = "/enforcement-litigation/litigation-releases/" + path.rsplit("/", 1)[-1]
    return urlunsplit(("https", host, path, u.query, ""))


def filing_meta(url: str, desc: str | None) -> tuple[str | None, str | None, str | None]:
    """(accession 0000000000-00-000000, CIK, filed YYYY-MM-DD) read from an EDGAR archive URL and the case's
    'filed YYYY-MM-DD' description. Values are None when they cannot be read; nothing is guessed."""
    m = _ACCN_RE.search(url or "")
    accn = cik = None
    if m:
        cik, raw = m.group(1), m.group(2)
        accn = f"{raw[:10]}-{raw[10:12]}-{raw[12:]}"
    f = _FILED_RE.search(desc or "")
    return accn, cik, (f.group(1) if f else None)


def clean_input(q: str) -> str:
    """Model-visible text: drop table-cell markup copied from the browser."""
    return q.replace(BULLET, " • ")


_SENT = re.compile(r"(?<=[.!?;:])\s+(?=[A-Z(\"'“])")


def verify_passage(text: str, quote: str) -> list[tuple[str, QuoteStatus, int | None, int | None, str]]:
    """Verify a copied passage against extracted text: whole first (tolerant matcher), else sentence by sentence
    (a passage that joins sentences which sit apart in the filing, e.g. around a table, without marking the gap).
    Returns one (piece, status, start, end, method) per piece; method gains a ':sentence_split' suffix when split."""
    out = []
    for part in quote_parts(quote):
        st, a, b, how = verify_quote_tolerant(text, part)
        if st != QuoteStatus.not_found:
            out.append((part, st, a, b, how))
            continue
        for sent in [s.strip() for s in _SENT.split(part) if len(s.strip()) > 15]:
            st, a, b, how = verify_quote_tolerant(text, sent)
            out.append((sent, st, a, b, how + ":sentence_split"))
    return out


def quote_parts(q: str, manual: list[str] | None = None) -> list[str]:
    """Split a quote that joins non-contiguous text ('…', '[…]', table bullets) into pieces verified one by one."""
    if manual and q.startswith(manual[0][:40]):
        return manual
    parts: list[str] = []
    for a in q.split("…"):
        parts += [b.strip(" |[]") for b in a.split(BULLET)]
    return [p.strip() for p in parts if len(p.strip()) > 15]
