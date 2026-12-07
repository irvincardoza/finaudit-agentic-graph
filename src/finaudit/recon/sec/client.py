"""Polite SEC EDGAR client.

Follows the SEC's published guidance (checked 2026-11-15, see docs/recon/benchmark/PROTOCOL.md §SEC access):
* declared User-Agent with a contact (``SEC_USER_AGENT``), never a spoofed browser UA;
* SEC's stated maximum is 10 requests/second; we default to 1 rps through one shared limiter;
* only www.sec.gov / data.sec.gov over HTTPS;
* cache everything fetched, bounded retries with exponential backoff, honour ``Retry-After``;
* stop (and leave a lock file) after repeated access denials. No bypass attempts.
"""
from __future__ import annotations

import email.utils
import json
import os
import re
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urlparse

import httpx

from ..schemas import normalize_cik
from ..util import atomic_write_bytes, atomic_write_text, sha256_bytes, sha256_text, utc_now_iso

ALLOWED_HOSTS = {"www.sec.gov", "data.sec.gov", "efts.sec.gov"}  # efts = EDGAR full-text search (same fair-access rules)
SEC_MAX_RPS = 10.0  # SEC-stated ceiling; we refuse to be configured above it
DEFAULT_RPS = 1.0


class SECError(Exception):
    pass


class MissingUserAgent(SECError):
    pass


class AccessDenied(SECError):
    pass


class SECNotFound(SECError):
    pass


class SECRequestFailed(SECError):
    pass


_PLACEHOLDER_UA = re.compile(r"example\.(com|org)|your[_ -]?(name|email|company)|changeme|<[^>]+>|@domain\.", re.I)


def validate_user_agent(ua: str | None) -> str:
    """Require a descriptive agent that includes a contact e-mail (SEC guidance)."""
    ua = (ua or "").strip()
    if not ua:
        raise MissingUserAgent("SEC_USER_AGENT is not set. Set it to '<project/company name> <contact email>'.")
    if not re.search(r"[^\s@]+@[^\s@]+\.[^\s@]+", ua) or len(ua.split()) < 2:
        raise MissingUserAgent("SEC_USER_AGENT must name the application AND include a contact e-mail.")
    if _PLACEHOLDER_UA.search(ua):
        raise MissingUserAgent("SEC_USER_AGENT looks like a placeholder; provide real contact details.")
    return ua


class RateLimiter:
    """Thread-safe minimum-interval limiter shared by every client in the process."""

    def __init__(self, rps: float = DEFAULT_RPS, clock: Callable[[], float] = time.monotonic,
                 sleep: Callable[[float], None] = time.sleep) -> None:
        if rps <= 0 or rps > SEC_MAX_RPS:
            raise ValueError(f"rps must be in (0, {SEC_MAX_RPS}]")
        self.min_interval = 1.0 / rps
        self._clock, self._sleep = clock, sleep
        self._lock = threading.Lock()
        self._next_ok = 0.0

    def wait(self) -> None:
        with self._lock:
            now = self._clock()
            delay = self._next_ok - now
            if delay > 0:
                self._sleep(delay)
                now = self._clock()
            self._next_ok = now + self.min_interval


_SHARED_LIMITER: RateLimiter | None = None


def shared_limiter(rps: float = DEFAULT_RPS) -> RateLimiter:
    global _SHARED_LIMITER
    if _SHARED_LIMITER is None or abs(_SHARED_LIMITER.min_interval - 1.0 / rps) > 1e-9:
        _SHARED_LIMITER = RateLimiter(rps)
    return _SHARED_LIMITER


@dataclass
class FetchResult:
    url: str
    status: int
    body: bytes
    retrieved_at: str
    sha256: str
    from_cache: bool
    content_type: str | None = None
    headers: dict[str, str] = field(default_factory=dict)


def parse_retry_after(value: str | None, now: float | None = None) -> float | None:
    if not value:
        return None
    value = value.strip()
    if value.isdigit():
        return float(value)
    try:
        dt = email.utils.parsedate_to_datetime(value)
        return max(0.0, dt.timestamp() - (now if now is not None else time.time()))
    except (TypeError, ValueError):
        return None


def normalize_accession(acc: str) -> str:
    digits = re.sub(r"\D", "", acc)
    if len(digits) != 18:
        raise ValueError(f"malformed accession number: {acc!r}")
    return f"{digits[:10]}-{digits[10:12]}-{digits[12:]}"


def filing_document_url(cik: str | int, accession: str, document: str) -> str:
    acc = normalize_accession(accession)
    cik_int = int(normalize_cik(cik))  # type: ignore[arg-type]
    return f"https://www.sec.gov/Archives/edgar/data/{cik_int}/{acc.replace('-', '')}/{document}"


class SECClient:
    def __init__(
        self,
        cache_dir: Path | str,
        user_agent: str | None = None,
        limiter: RateLimiter | None = None,
        max_retries: int = 4,
        backoff_base: float = 2.0,
        max_backoff: float = 120.0,
        max_denials: int = 2,
        transport: httpx.BaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
        timeout: float = 30.0,
    ) -> None:
        self.user_agent = validate_user_agent(user_agent if user_agent is not None else os.environ.get("SEC_USER_AGENT"))
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.limiter = limiter or shared_limiter()
        self.max_retries, self.backoff_base, self.max_backoff = max_retries, backoff_base, max_backoff
        self.max_denials = max_denials
        self._sleep = sleep
        self.events: list[dict[str, Any]] = []  # retry / denial log
        self._denials = 0
        self._http = httpx.Client(
            headers={"User-Agent": self.user_agent, "Accept-Encoding": "gzip, deflate"},
            transport=transport, timeout=timeout, follow_redirects=False,
        )

    # -- housekeeping -------------------------------------------------------------------------
    @property
    def lock_path(self) -> Path:
        return self.cache_dir / "ACCESS_DENIED.lock"

    def close(self) -> None:
        self._http.close()

    def _cache_paths(self, url: str) -> tuple[Path, Path]:
        h = sha256_text(url)
        return self.cache_dir / f"{h}.body", self.cache_dir / f"{h}.meta.json"

    def _log(self, **ev: Any) -> None:
        ev["at"] = utc_now_iso()
        self.events.append(ev)

    # -- core GET -----------------------------------------------------------------------------
    def get(self, url: str, use_cache: bool = True) -> FetchResult:
        u = urlparse(url)
        if u.scheme != "https" or u.hostname not in ALLOWED_HOSTS:
            raise SECError(f"refusing non-SEC or non-HTTPS URL: {url}")
        body_p, meta_p = self._cache_paths(url)
        if use_cache and body_p.is_file() and meta_p.is_file():
            meta = json.loads(meta_p.read_text(encoding="utf-8"))
            body = body_p.read_bytes()
            if sha256_bytes(body) == meta["sha256"]:
                return FetchResult(url, meta["status"], body, meta["retrieved_at"], meta["sha256"], True,
                                   meta.get("content_type"), meta.get("headers", {}))
        if self.lock_path.exists():
            raise AccessDenied(f"{self.lock_path} exists: earlier repeated access denials. Resolve with "
                               "webmaster@sec.gov per SEC guidance, then delete the lock file.")
        last_exc: Exception | None = None
        for attempt in range(self.max_retries + 1):
            self.limiter.wait()
            try:
                resp = self._http.get(url)
            except httpx.TransportError as exc:
                last_exc = exc
                self._backoff(url, attempt, f"transport:{type(exc).__name__}", None)
                continue
            code = resp.status_code
            if code == 200:
                self._denials = 0
                body = resp.content
                digest = sha256_bytes(body)
                retrieved = utc_now_iso()
                hdrs = {k: v for k, v in resp.headers.items() if k.lower() in ("content-type", "etag", "last-modified")}
                atomic_write_bytes(body_p, body)
                atomic_write_text(meta_p, json.dumps({
                    "url": url, "status": 200, "retrieved_at": retrieved, "sha256": digest,
                    "content_type": hdrs.get("content-type"), "headers": hdrs,
                    "user_agent_declared": True,  # the UA string itself is deliberately not stored
                }, indent=2))
                return FetchResult(url, 200, body, retrieved, digest, False, hdrs.get("content-type"), hdrs)
            if code == 404:
                raise SECNotFound(url)
            if code == 403:
                text = resp.text[:2000]
                if "Undeclared Automated Tool" in text:
                    raise AccessDenied("SEC reported 'Undeclared Automated Tool': fix SEC_USER_AGENT; not retrying.")
                self._denials += 1
                self._log(url=url, attempt=attempt, status=403, denial_count=self._denials)
                if self._denials >= self.max_denials:
                    atomic_write_text(self.lock_path, f"{utc_now_iso()} repeated 403 at {url}\n")
                    raise AccessDenied(f"{self._denials} consecutive access denials; stopping (lock file written).")
                self._backoff(url, attempt, "403", None)
                continue
            if code == 429 or 500 <= code < 600:
                self._backoff(url, attempt, str(code), parse_retry_after(resp.headers.get("retry-after")))
                continue
            raise SECRequestFailed(f"unexpected HTTP {code} for {url}")
        raise SECRequestFailed(f"gave up after {self.max_retries + 1} attempts for {url}: {last_exc!r}")

    def _backoff(self, url: str, attempt: int, reason: str, retry_after: float | None) -> None:
        if attempt >= self.max_retries:
            return  # loop ends next iteration -> SECRequestFailed
        delay = min(self.max_backoff, retry_after if retry_after is not None else self.backoff_base * (2 ** attempt))
        self._log(url=url, attempt=attempt, reason=reason, retry_after=retry_after, sleep_s=delay)
        self._sleep(delay)

    # -- EDGAR helpers ------------------------------------------------------------------------
    def get_json(self, url: str) -> dict:
        return json.loads(self.get(url).body)

    def get_submissions(self, cik: str | int) -> dict[str, Any]:
        """Main submissions file plus every historical ``files`` entry, merged into row dicts."""
        c = normalize_cik(cik)
        main_url = f"https://data.sec.gov/submissions/CIK{c}.json"
        main = self.get_json(main_url)
        urls = [main_url]
        rows = columnar_to_rows(main.get("filings", {}).get("recent", {}))
        for f in main.get("filings", {}).get("files", []) or []:
            u = f"https://data.sec.gov/submissions/{f['name']}"
            urls.append(u)
            rows.extend(columnar_to_rows(self.get_json(u)))
        return {"cik": c, "name": main.get("name"), "filings": rows, "source_urls": urls}

    def get_companyfacts(self, cik: str | int) -> dict[str, Any]:
        return self.get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{normalize_cik(cik)}.json")

    def fetch_filing_document(self, cik: str | int, accession: str, document: str) -> FetchResult:
        return self.get(filing_document_url(cik, accession, document))


def columnar_to_rows(cols: dict[str, list]) -> list[dict[str, Any]]:
    """EDGAR submissions store filings column-wise ({'accessionNumber': [...], 'form': [...]})."""
    if not cols:
        return []
    keys = list(cols.keys())
    n = len(cols[keys[0]])
    rows = []
    for i in range(n):
        r = {k: cols[k][i] for k in keys if i < len(cols[k])}
        rows.append({
            "accession_number": r.get("accessionNumber"), "filing_date": r.get("filingDate"),
            "report_date": r.get("reportDate"), "form": r.get("form"),
            "primary_document": r.get("primaryDocument"), "is_xbrl": r.get("isXBRL"),
            "primary_doc_description": r.get("primaryDocDescription"),
        })
    return rows
