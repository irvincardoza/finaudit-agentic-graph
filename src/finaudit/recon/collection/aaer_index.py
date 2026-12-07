"""Parse the official SEC AAER index (https://www.sec.gov/enforcement-litigation/accounting-auditing-enforcement-releases).

Rows: date, respondent link (usually the order PDF), 'Release No.' line containing the AAER number,
optional 'See Also' links. Fetched through the shared SECClient (declared UA, rate limit, cache).
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from typing import Any
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from ..sec.client import SECClient

INDEX_URL = "https://www.sec.gov/enforcement-litigation/accounting-auditing-enforcement-releases"
_AAER_RE = re.compile(r"AAER-(\d+)")
_CORP_RE = re.compile(r"\b(inc|corp|corporation|co|company|ltd|limited|holdings|group|plc|llc|n\.v\.|s\.a\.|bancorp|technologies)\b\.?", re.I)


@dataclass
class AAERRow:
    date: str  # ISO date
    respondent: str
    url: str | None
    release_numbers: str
    aaer_number: str | None
    see_also: list[dict[str, str]] = field(default_factory=list)

    @property
    def looks_like_entity(self) -> bool:
        return bool(_CORP_RE.search(self.respondent)) and "CPA" not in self.respondent

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def parse_index(html: bytes, base: str = INDEX_URL) -> list[AAERRow]:
    soup = BeautifulSoup(html, "html.parser")
    rows: list[AAERRow] = []
    for tr in soup.select("tr.pr-list-page-row"):
        t = tr.find("time")
        resp = tr.select_one(".release-view__respondents")
        link = resp.find("a") if resp else None
        rel = tr.select_one(".view-table_subfield_release_number .view-table_subfield_value")
        rel_txt = rel.get_text(" ", strip=True) if rel else ""
        m = _AAER_RE.search(rel_txt)
        see = []
        for a in tr.select(".view-table_subfield_see_also a"):
            see.append({"label": a.get_text(" ", strip=True), "url": urljoin(base, a.get("href", ""))})
        rows.append(AAERRow(
            date=(t.get("datetime", "")[:10] if t else ""),
            respondent=(resp.get_text(" ", strip=True) if resp else ""),
            url=urljoin(base, link["href"]) if link and link.get("href") else None,
            release_numbers=rel_txt, aaer_number=f"AAER-{m.group(1)}" if m else None, see_also=see,
        ))
    return rows


def fetch_index_page(client: SECClient, year: int | None = None, page: int = 0) -> list[AAERRow]:
    q = f"?page={page}" + (f"&year={year}&month=All" if year else "")
    return parse_index(client.get(INDEX_URL + q).body)
