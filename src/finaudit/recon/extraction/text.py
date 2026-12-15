"""HTML/PDF -> versioned extracted text, with page/section maps and extraction-failure flags.

Extracted-text offsets are offsets into ``ExtractedText.text`` (a Unicode string identified by
``text_sha256``). They are NOT raw-byte offsets of the original HTML/PDF file.
"""
from __future__ import annotations

import io
import re
from dataclasses import dataclass, field
from importlib import metadata
from typing import Any

from bs4 import BeautifulSoup, NavigableString, Tag

from ..schemas import ExtractionStatus
from ..util import sha256_text

PARSER_VERSION = "afbrecon-extract/2"
MIN_CHARS_OK = 200  # below this the document is flagged as (nearly) empty
MIN_CHARS_PER_PAGE_PDF = 40  # below this average a PDF is flagged scanned_suspected

_BLOCK_TAGS = {
    "p", "div", "br", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article",
    "blockquote", "pre", "hr", "center", "body", "html",
}
_SECTION_RE = re.compile(r"^\s*((?:PART\s+[IVX]+\b)|(?:ITEM\s+\d+[A-C]?\b\.?))(.{0,120})$", re.IGNORECASE)


@dataclass
class ExtractedText:
    text: str
    status: ExtractionStatus
    flags: list[str] = field(default_factory=list)
    parser_name: str = "bs4-html.parser"
    parser_version: str = PARSER_VERSION
    page_offsets: list[int] | None = None
    sections: list[dict[str, Any]] = field(default_factory=list)
    normalization: dict[str, Any] = field(default_factory=dict)

    @property
    def text_sha256(self) -> str:
        return sha256_text(self.text)

    @property
    def num_pages(self) -> int | None:
        return len(self.page_offsets) if self.page_offsets is not None else None


def _find_sections(text: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    pos = 0
    for line in text.split("\n"):
        m = _SECTION_RE.match(line)
        if m:
            out.append({"label": line.strip()[:140], "char_start": pos})
        pos += len(line) + 1
    for i, s in enumerate(out):
        s["char_end"] = out[i + 1]["char_start"] if i + 1 < len(out) else len(text)
    return out


def _clean_cell(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()


def _render_table(table: Tag) -> str:
    rows = []
    for tr in table.find_all("tr"):
        cells = [_clean_cell(c.get_text(" ")) for c in tr.find_all(["td", "th"])]
        cells = [c for c in cells if c]
        if cells:
            rows.append(" | ".join(cells))
    return "\n".join(rows)


def extract_html(raw: bytes, encoding_hint: str | None = None) -> ExtractedText:
    """Tables become one line per row with ' | ' between non-empty cells (structure preserved
    as far as practical; spans/nesting are flattened)."""
    flags: list[str] = []
    try:
        soup = BeautifulSoup(raw, "html.parser", from_encoding=encoding_hint)
    except Exception as exc:  # pragma: no cover - bs4 is very tolerant
        return ExtractedText("", ExtractionStatus.failed, [f"parse_error:{type(exc).__name__}"])
    for t in soup(["script", "style", "head", "noscript"]):
        t.decompose()
    for table in soup.find_all("table"):
        if table.find("table"):  # nested layout table: leave inner ones to be rendered separately
            continue
        if table.find("tr") is None:  # SEC plain-text (.txt) filings: <TABLE> holds preformatted lines, not rows
            table.replace_with(NavigableString("\n" + table.get_text() + "\n"))
            continue
        table.replace_with(NavigableString("\n" + _render_table(table) + "\n"))

    chunks: list[str] = []

    def walk(root: Any) -> None:
        # Iterative depth-first walk (same output as the recursive one): EDGAR .txt filings never close their SGML
        # <S>/<C> tags, so html.parser can nest a document deeper than Python's recursion limit.
        close = object()

        def kids(tag: Any, block: bool):
            yield from tag.children
            if block:
                yield close

        stack = [kids(root, False)]
        while stack:
            child = next(stack[-1], None)
            if child is None:
                stack.pop()
            elif child is close:
                chunks.append("\n")
            elif isinstance(child, NavigableString):
                chunks.append(str(child))
            elif isinstance(child, Tag):
                is_block = child.name in _BLOCK_TAGS
                if is_block:
                    chunks.append("\n")
                stack.append(kids(child, is_block))

    walk(soup)
    text = "".join(chunks).replace("\xa0", " ")
    lines = [re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in text.split("\n")]
    out_lines: list[str] = []
    for ln in lines:
        if ln or (out_lines and out_lines[-1]):
            out_lines.append(ln)
    text = "\n".join(out_lines).strip()
    status = ExtractionStatus.ok
    if len(text) == 0:
        status, flags = ExtractionStatus.empty, flags + ["no_extractable_text"]
    elif len(text) < MIN_CHARS_OK:
        flags.append("very_short_text")
    return ExtractedText(
        text, status, flags, sections=_find_sections(text),
        normalization={"whitespace": "collapsed within lines; blank lines collapsed", "nbsp": "to space",
                       "tables": "row per line, ' | ' between non-empty cells"},
    )


def extract_pdf(raw: bytes) -> ExtractedText:
    """Text-layer extraction only (pypdf). No OCR: scanned PDFs are flagged, not guessed at."""
    from pypdf import PdfReader

    name, ver = "pypdf", metadata.version("pypdf")
    try:
        reader = PdfReader(io.BytesIO(raw))
        pages = []
        for p in reader.pages:
            pages.append((p.extract_text() or "").replace("\x00", ""))
    except Exception as exc:
        return ExtractedText("", ExtractionStatus.failed, [f"pdf_error:{type(exc).__name__}"],
                             parser_name=name, parser_version=f"{PARSER_VERSION}+{name}{ver}")
    offsets, parts, pos = [], [], 0
    for pg in pages:
        pg = re.sub(r"[ \t]+\n", "\n", pg)
        offsets.append(pos)
        parts.append(pg)
        pos += len(pg) + 1  # +1 for the page separator "\n"
    text = "\n".join(parts)
    n_pages = max(len(pages), 1)
    flags: list[str] = []
    if len(text.strip()) == 0:
        status, flags = ExtractionStatus.scanned_suspected, ["no_text_layer"]
    elif len(text.strip()) / n_pages < MIN_CHARS_PER_PAGE_PDF:
        status, flags = ExtractionStatus.scanned_suspected, ["low_text_density"]
    else:
        status = ExtractionStatus.ok
    return ExtractedText(
        text, status, flags, parser_name=name, parser_version=f"{PARSER_VERSION}+{name}{ver}",
        page_offsets=offsets, sections=_find_sections(text),
        normalization={"pages": "joined with a single '\\n'; page_offsets give each page's start offset",
                       "ocr": "not performed"},
    )


def extract_bytes(raw: bytes, media_type: str | None, filename: str | None = None) -> ExtractedText:
    mt = (media_type or "").lower()
    fn = (filename or "").lower()
    if raw[:5] == b"%PDF-" or "pdf" in mt or fn.endswith(".pdf"):
        return extract_pdf(raw)
    return extract_html(raw)  # .htm/.html/.txt (plain text passes through as text nodes)


def page_of_offset(page_offsets: list[int] | None, offset: int) -> int | None:
    """1-based page containing a char offset of the extracted text."""
    if not page_offsets:
        return None
    page = 1
    for i, start in enumerate(page_offsets, 1):
        if offset >= start:
            page = i
    return page
