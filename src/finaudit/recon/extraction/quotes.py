"""Quote verification against versioned extracted text.

Exact match first; otherwise a normalized match (NFKC, curly quotes/dashes -> ASCII, whitespace
collapsed) whose hit is mapped BACK to offsets in the original extracted text, so stored offsets
always index the extracted text version (never the normalized copy and never raw file bytes).
"""
from __future__ import annotations

import re
import unicodedata

from ..schemas import QuoteStatus, is_placeholder_text

_TRANS = {
    ord("‘"): "'", ord("’"): "'", ord("“"): '"', ord("”"): '"',
    ord("–"): "-", ord("—"): "-", ord("−"): "-", ord(" "): " ",
}


def _normalize_with_map(text: str) -> tuple[str, list[int]]:
    """Return (normalized, idx) where idx[i] is the original index of normalized char i."""
    out: list[str] = []
    idx: list[int] = []
    prev_space = True
    for i, ch in enumerate(text):
        for c in unicodedata.normalize("NFKC", ch).translate(_TRANS):
            if c.isspace():
                if not prev_space:
                    out.append(" ")
                    idx.append(i)
                prev_space = True
            else:
                out.append(c)
                idx.append(i)
                prev_space = False
    while out and out[-1] == " ":
        out.pop()
        idx.pop()
    return "".join(out), idx


def normalize_quote(q: str) -> str:
    return _normalize_with_map(q)[0]


def verify_quote(text: str, quote: str) -> tuple[QuoteStatus, int | None, int | None]:
    """(status, char_start, char_end) with offsets into ``text``."""
    if is_placeholder_text(quote):
        return QuoteStatus.placeholder, None, None
    pos = text.find(quote)
    if pos != -1:
        return QuoteStatus.verified_exact, pos, pos + len(quote)
    ntext, idx = _normalize_with_map(text)
    nq = normalize_quote(quote)
    if not nq:
        return QuoteStatus.placeholder, None, None
    npos = ntext.find(nq)
    if npos == -1:
        return QuoteStatus.not_found, None, None
    start = idx[npos]
    end = idx[npos + len(nq) - 1] + 1
    return QuoteStatus.verified_normalized, start, end


# Extraction artifacts a copied quote never contains: a running page header and/or a bare page number between words.
_PAGE_ARTIFACT = r"(?:\d{1,3}\s+)?Table\s+of\s+Contents|\d{1,3}|•\s*\|?"
_MIN_TOLERANT_TOKENS = 12


def verify_quote_tolerant(text: str, quote: str) -> tuple[QuoteStatus, int | None, int | None, str]:
    """``verify_quote`` first; if that finds nothing, a token-sequence match on the normalized text that also accepts
    (a) spacing differences around punctuation and symbols (HTML inline elements: 'Galliprant ® .' vs 'Galliprant®.')
    (b) page-break artifacts between two words ('may 43 Table of Contents have') and (c) list bullets rendered from
    table cells ('running; and • | Footwear').
    Every token of the quote must appear, in order; nothing in the quote is skipped. Returns (status, start, end, method)
    where method is 'exact' | 'normalized' | 'tolerant' | 'none'. Tolerant hits are reported as verified_normalized;
    callers should record the method. Quotes shorter than 12 tokens never use the tolerant path."""
    st, a, b = verify_quote(text, quote)
    if st != QuoteStatus.not_found:
        return st, a, b, {QuoteStatus.verified_exact: "exact", QuoteStatus.verified_normalized: "normalized"}.get(st, "none")
    ntext, idx = _normalize_with_map(text)
    toks = re.findall(r"\w+|[^\w\s]", normalize_quote(quote))
    if len(toks) < _MIN_TOLERANT_TOKENS:
        return QuoteStatus.not_found, None, None, "none"
    pat = [re.escape(toks[0])]
    for prev, tok in zip(toks, toks[1:]):
        if prev[-1].isalnum() and tok[0].isalnum():
            pat.append(rf"(?:\s+(?:{_PAGE_ARTIFACT})\s+|\s+)" + re.escape(tok))
        else:
            pat.append(r"\s*" + re.escape(tok))
    m = re.search("".join(pat), ntext)
    if not m:
        return QuoteStatus.not_found, None, None, "none"
    return QuoteStatus.verified_normalized, idx[m.start()], idx[m.end() - 1] + 1, "tolerant"
