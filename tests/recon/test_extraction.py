import io

from pypdf import PdfWriter

from finaudit.recon.extraction.quotes import verify_quote
from finaudit.recon.extraction.text import extract_html, extract_pdf, page_of_offset
from finaudit.recon.schemas import ExtractionStatus, QuoteStatus

HTML = b"""<html><head><style>x{}</style><script>var a=1;</script></head><body>
<p>PART II</p><p>ITEM 7. Management\xe2\x80\x99s Discussion</p>
<p>Revenue&nbsp;increased   to $1,250 million.</p>
<table><tr><td>Revenue</td><td></td><td>$1,250</td><td>$1,010</td></tr><tr><td>Net income</td><td>180</td><td>60</td></tr></table>
<p>ITEM 8. Financial Statements</p><p>""" + b"filler text " * 30 + b"</p></body></html>"


def test_html_extraction_tables_sections_and_scripts():
    e = extract_html(HTML)
    assert e.status == ExtractionStatus.ok
    assert "var a=1" not in e.text and "x{}" not in e.text
    assert "Revenue | $1,250 | $1,010" in e.text and "Net income | 180 | 60" in e.text
    assert "Revenue increased to $1,250 million." in e.text
    labels = [s["label"] for s in e.sections]
    assert any(l.startswith("PART II") for l in labels) and any(l.startswith("ITEM 7") for l in labels)
    assert e.sections[0]["char_start"] <= e.sections[1]["char_start"]
    assert e.parser_version and len(e.text_sha256) == 64


def test_sec_plain_text_table_is_kept():
    # Pre-2001 EDGAR .txt filings wrap preformatted tables in SGML <TABLE>/<S>/<C> tags with no <tr> rows.
    raw = (b"<DOCUMENT>\n<TEXT>\nRESULTS OF OPERATIONS\n<TABLE>\n<CAPTION>\n                 1999        1998\n"
           b"<S>              <C>         <C>\nRevenues        $1,624,038  $1,172,731\nOperating       1,246,942     865,373\n"
           b"</TABLE>\nRevenues increased due to acquisitions.\n</TEXT>\n</DOCUMENT>\n")
    e = extract_html(raw)
    assert "Revenues $1,624,038 $1,172,731" in e.text and "Operating 1,246,942 865,373" in e.text
    assert "Revenues increased due to acquisitions." in e.text


def test_deeply_nested_markup_does_not_overflow():
    # Unclosed SGML <C> tags nest one level per cell; a long .txt filing goes past Python's recursion limit.
    raw = b"<TABLE>" + b"<C>1,234 " * 5000 + b"</TABLE><p>Total.</p>"
    e = extract_html(raw)
    assert e.text.count("1,234") == 5000 and "Total." in e.text


def test_empty_html_is_flagged():
    e = extract_html(b"<html><body><script>1</script></body></html>")
    assert e.status == ExtractionStatus.empty and "no_extractable_text" in e.flags


def _text_pdf(text: str) -> bytes:
    stream = f"BT /F1 12 Tf 72 720 Td ({text}) Tj ET".encode()
    objs = [b"<</Type/Catalog/Pages 2 0 R>>", b"<</Type/Pages/Kids[3 0 R]/Count 1>>",
            b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Contents 4 0 R/Resources<</Font<</F1 5 0 R>>>>>>",
            b"<</Length %d>>stream\n" % len(stream) + stream + b"\nendstream",
            b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>"]
    out, offs = b"%PDF-1.4\n", []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += f"{i} 0 obj\n".encode() + o + b"\nendobj\n"
    x = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    out += b"".join(b"%010d 00000 n \n" % o for o in offs)
    return out + b"trailer<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF" % (len(objs) + 1, x)


def test_pdf_with_text_layer():
    long = "Synthetic PDF disclosure text " * 10
    e = extract_pdf(_text_pdf(long.strip()))
    assert e.status == ExtractionStatus.ok and "Synthetic PDF disclosure text" in e.text
    assert e.num_pages == 1 and e.page_offsets == [0] and e.parser_name == "pypdf"
    assert page_of_offset(e.page_offsets, 10) == 1


def test_scanned_or_blank_pdf_is_flagged_not_guessed():
    buf = io.BytesIO()
    w = PdfWriter()
    w.add_blank_page(612, 792)
    w.write(buf)
    e = extract_pdf(buf.getvalue())
    assert e.status == ExtractionStatus.scanned_suspected and "no_text_layer" in e.flags


def test_corrupt_pdf_is_a_failure_not_an_exception():
    e = extract_pdf(b"%PDF-1.4 this is not a pdf")
    assert e.status in (ExtractionStatus.failed, ExtractionStatus.scanned_suspected)


def test_page_offsets_index_extracted_text_not_bytes():
    e = extract_pdf(_text_pdf("A" * 100))
    assert e.page_offsets[0] == 0
    assert page_of_offset([0, 50, 120], 49) == 1 and page_of_offset([0, 50, 120], 50) == 2 and page_of_offset([0, 50, 120], 500) == 3


# ---- quote verification ---------------------------------------------------------------------
TEXT = "Intro.\nManagement’s   view: revenue grew\n25% on demand.\nEnd."


def test_exact_quote_offsets():
    s, a, b = verify_quote(TEXT, "Intro.")
    assert s == QuoteStatus.verified_exact and TEXT[a:b] == "Intro."


def test_normalized_quote_maps_back_to_extracted_text_offsets():
    s, a, b = verify_quote(TEXT, "Management's view: revenue grew 25% on demand.")
    assert s == QuoteStatus.verified_normalized
    assert TEXT[a:b] == "Management’s   view: revenue grew\n25% on demand."


def test_not_found_and_placeholder_quotes():
    assert verify_quote(TEXT, "revenue fell 40%")[0] == QuoteStatus.not_found
    assert verify_quote(TEXT, "N/A")[0] == QuoteStatus.placeholder
    assert verify_quote(TEXT, "   ")[0] == QuoteStatus.placeholder


def test_verify_quote_tolerant_handles_extraction_artifacts_only():
    from finaudit.recon.extraction.quotes import verify_quote_tolerant
    from finaudit.recon.schemas import QuoteStatus
    text = ("Revenue grew on in-line products including Simparica ® , Revolution ® and Proheart 6 ® . Some of which may 43 "
            "Table of Contents have implications for amounts previously estimated or paid; and\n\n• | Footwear unit sales grew.")
    q1 = "Revenue grew on in-line products including Simparica®, Revolution® and Proheart 6®."
    st, a, b, how = verify_quote_tolerant(text, q1)
    assert st == QuoteStatus.verified_normalized and how == "tolerant" and text[a:b].startswith("Revenue") and text[a:b].endswith(".")
    st, _, _, how = verify_quote_tolerant(text, "Some of which may have implications for amounts previously estimated or paid; and Footwear unit sales grew.")
    assert st == QuoteStatus.verified_normalized and how == "tolerant"
    # a word that is NOT in the text is never skipped
    st, *_ = verify_quote_tolerant(text, "Some of which may not have implications for amounts previously estimated or paid; and Footwear")
    assert st == QuoteStatus.not_found
    # short quotes never use the tolerant path
    assert verify_quote_tolerant(text, "Simparica®, Revolution®")[0] == QuoteStatus.not_found
    # exact still reported as exact
    assert verify_quote_tolerant(text, "Footwear unit sales grew.")[3] == "exact"
