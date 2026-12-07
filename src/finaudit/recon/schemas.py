"""Typed schemas for the reconstruction dataset.

Design rules (see docs/recon/benchmark/PROTOCOL.md):
* model-visible inputs, proposed/gold labels, explanations, supporting evidence,
  review notes and provenance live in SEPARATE fields/records;
* every generated annotation starts ``unreviewed``;
* review decisions are only created by importing a reviewer-filled file.
"""
from __future__ import annotations

import enum
import re
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

SCHEMA_VERSION = "0.1.0"

TASK_IDS = ("task1", "task2", "task3", "task4")


class _Base(BaseModel):
    model_config = ConfigDict(extra="forbid")


class FraudCategory(str, enum.Enum):
    """Exactly the five Task 3 labels of the paper (Eq. 3 / Appendix D). No sixth label."""

    REVENUE_TIMING = "REVENUE_TIMING"
    ACCOUNTING_ESTIMATE = "ACCOUNTING_ESTIMATE"
    EARNINGS_SMOOTHING = "EARNINGS_SMOOTHING"
    EXPENSE_DEFERRAL = "EXPENSE_DEFERRAL"
    NARRATIVE_DISTORTION = "NARRATIVE_DISTORTION"


class ReviewStatus(str, enum.Enum):
    unreviewed = "unreviewed"
    accepted = "accepted"
    rejected = "rejected"
    needs_revision = "needs_revision"
    escalated = "escalated"  # reviewer could not decide; needs domain adjudication (never usable as gold)


class DataOrigin(str, enum.Enum):
    research = "research"
    synthetic_fixture = "synthetic_fixture"


class SourceKind(str, enum.Enum):
    f10k = "10-K"
    f10ka = "10-K/A"
    f10q = "10-Q"
    f10qa = "10-Q/A"
    f20f = "20-F"
    f8k = "8-K"
    aaer = "AAER"
    other = "other"


class QuoteStatus(str, enum.Enum):
    unchecked = "unchecked"
    verified_exact = "verified_exact"
    verified_normalized = "verified_normalized"
    not_found = "not_found"
    placeholder = "placeholder"


class EvidenceRole(str, enum.Enum):
    input_source = "input_source"  # where a model-visible input was taken from
    label_support = "label_support"  # supports the (proposed) label; NOT model-visible
    explanation_support = "explanation_support"  # supports the gold explanation; NOT model-visible


class ExampleEvidenceRole(str, enum.Enum):
    """Role of an evidence record WITHIN ONE EXAMPLE (the same passage can be model input for one example and hidden evidence for another)."""

    model_input = "model_input"  # the model sees this text (or the figures taken from it)
    label_support = "label_support"  # supports the proposed label; hidden from the model
    explanation_support = "explanation_support"  # supports the gold explanation; hidden
    context_only = "context_only"  # kept for the reviewer; hidden from the model


class ExampleVisibility(str, enum.Enum):
    visible = "visible"  # the quote text is inside the model-visible input
    partial = "partial"  # Task 1 only: figures shown to the model come from this quote, which also holds text the model does not see
    hidden = "hidden"  # never shown to the model


class ExtractionStatus(str, enum.Enum):
    not_attempted = "not_attempted"
    ok = "ok"
    failed = "failed"
    scanned_suspected = "scanned_suspected"
    empty = "empty"


def normalize_cik(value: str | int | None) -> str | None:
    """Return the 10-digit zero-padded CIK, or None. Raises ValueError for malformed input."""
    if value is None:
        return None
    s = str(value).strip().upper()
    if s.startswith("CIK"):
        s = s[3:]
    s = s.strip()
    if not s.isdigit() or not (1 <= len(s) <= 10):
        raise ValueError(f"malformed CIK: {value!r}")
    return s.zfill(10)


class Case(_Base):
    case_id: str
    issuer_name: str
    cik: str | None = None
    event_group_id: str | None = None  # related events (e.g. one AAER covering several filings)
    aaer_number: str | None = None
    fiscal_periods: list[str] = Field(default_factory=list)
    summary: str = ""
    data_origin: DataOrigin = DataOrigin.research
    provenance: dict[str, Any] = Field(default_factory=dict)
    extra: dict[str, Any] = Field(default_factory=dict)

    @field_validator("cik", mode="before")
    @classmethod
    def _cik(cls, v: Any) -> str | None:
        return normalize_cik(v)


class Source(_Base):
    source_id: str
    case_id: str
    kind: SourceKind = SourceKind.other
    url: str | None = None
    accession_number: str | None = None
    document_date: str | None = None
    retrieved_at: str | None = None
    retrieval_method: Literal["sec_client", "manual_import", "packet", "synthetic_fixture"] = "packet"
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    byte_length: int | None = None
    media_type: str | None = None
    raw_path: str | None = None  # relative to the dataset directory; original bytes, never edited
    parser_name: str | None = None
    parser_version: str | None = None
    extraction_status: ExtractionStatus = ExtractionStatus.not_attempted
    extraction_flags: list[str] = Field(default_factory=list)
    text_path: str | None = None  # extracted text (versioned by text_sha256); NOT raw bytes
    text_sha256: str | None = None
    num_pages: int | None = None
    page_offsets: list[int] | None = None  # char offset in extracted text where each page starts
    sections: list[dict[str, Any]] = Field(default_factory=list)
    normalization: dict[str, Any] = Field(default_factory=dict)
    data_origin: DataOrigin = DataOrigin.research
    extra: dict[str, Any] = Field(default_factory=dict)


class Evidence(_Base):
    evidence_id: str
    case_id: str
    source_id: str
    role: EvidenceRole
    quote: str
    page: int | None = None  # 1-based page of the PDF/extracted text, when known
    section: str | None = None
    char_start: int | None = None  # offsets into the extracted text version named below
    char_end: int | None = None
    text_sha256: str | None = None  # version of extracted text the offsets refer to
    quote_status: QuoteStatus = QuoteStatus.unchecked
    note: str = ""
    extra: dict[str, Any] = Field(default_factory=dict)


# ---- model-visible input schemas (extra forbidden => no hidden evidence can leak in) ----------
class Task1Input(_Base):
    reported_financials: dict[str, Any] | list[Any]
    restated_financials: dict[str, Any] | list[Any]
    management_attribution: str = Field(min_length=1)


class Task2Input(_Base):
    passage: str = Field(min_length=1)


class Task3Input(_Base):
    misconduct_description: str = Field(min_length=1)


INPUT_MODELS: dict[str, type[_Base]] = {"task1": Task1Input, "task2": Task2Input, "task3": Task3Input,
                                         "task4": Task3Input}  # Task 4 reads the same misconduct description


class TaskExample(_Base):
    example_id: str
    case_id: str
    task: Literal["task1", "task2", "task3", "task4"]
    data_origin: DataOrigin = DataOrigin.research
    # (1) model-visible input
    inputs: dict[str, Any]
    # (2) proposed annotations (generated; always start unreviewed)
    proposed_label: bool | str | list[str] | None = None  # list[str] only for Task 4 (ACCOUNT:direction pairs)
    proposed_explanation: str | None = None
    # (3) gold annotations: only set through an accepted/revised human review
    gold_label: bool | str | list[str] | None = None
    gold_explanation: str | None = None
    # (4) supporting evidence (ids only; the evidence records hold the quotes)
    evidence_ids: list[str] = Field(default_factory=list)
    review_status: ReviewStatus = ReviewStatus.unreviewed
    packet_review_status: str | None = None  # raw status string from the source packet, preserved
    # "deterministic": proposed by code from SEC source tables (Task 4); still needs a human review to become gold
    annotation_origin: Literal["human", "llm_proposed", "packet", "synthetic_fixture", "deterministic", "unknown"] = "unknown"
    exclusion_reason: str | None = None
    provenance: dict[str, Any] = Field(default_factory=dict)
    extra: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _check(self) -> "TaskExample":
        INPUT_MODELS[self.task].model_validate(self.inputs)
        for name in ("proposed_label", "gold_label"):
            v = getattr(self, name)
            if v is None:
                continue
            if self.task in ("task1", "task2"):
                if not isinstance(v, bool):
                    raise ValueError(f"{name} for {self.task} must be a boolean, got {v!r}")
            elif self.task == "task4":
                from .task4.accounts import parse_t4_label
                if not isinstance(v, list) or parse_t4_label(v) != v:
                    raise ValueError(f"{name} for task4 must be a sorted list of ACCOUNT:direction labels, got {v!r}")
            else:
                if v not in {c.value for c in FraudCategory}:
                    raise ValueError(f"{name} for task3 must be one of the five categories, got {v!r}")
        return self


class EvidenceLink(_Base):
    """Explicit per-EXAMPLE evidence association: the allowlist used to render prompts. No link => visibility unknown => fail closed."""

    link_id: str
    example_id: str
    evidence_id: str
    example_role: ExampleEvidenceRole
    visibility: ExampleVisibility
    field: str | None = None  # model-visible input field this evidence feeds (model_input links only)
    position: int = 0  # order of the segment inside that field
    derived_by: str = "explicit"  # 'explicit' | 'derive_links:<version>' (deterministic migration, re-verified by the guard)
    note: str = ""

    @model_validator(mode="after")
    def _consistent(self) -> "EvidenceLink":
        shown = self.visibility in (ExampleVisibility.visible, ExampleVisibility.partial)
        if shown != (self.example_role == ExampleEvidenceRole.model_input):
            raise ValueError("model_input <=> visible/partial; every other role must be hidden")
        if shown and not self.field:
            raise ValueError("a model_input link must name the input field it feeds")
        return self


class Review(_Base):
    """A human reviewer decision. Never created by the pipeline itself."""

    review_id: str
    example_id: str
    reviewer: str = Field(min_length=1)
    reviewed_at: str = Field(min_length=10)  # ISO date/time supplied by the reviewer's file
    decision: Literal["accept", "reject", "revise", "escalate"]
    label_override: bool | str | list[str] | None = None
    explanation_override: str | None = None
    notes: str = ""
    imported_at: str | None = None
    # --- v1 annotation metadata (NOT model output classes) ---
    annotation_supported: Literal["yes", "no", "unclear"] | None = None
    task_fit: Literal["core", "boundary", "out_of_scope", "unclear"] | None = None
    input_evidence_sufficient: Literal["yes", "no", "unclear"] | None = None
    supporting_evidence_ids: list[str] = Field(default_factory=list)
    reviewer_background: str | None = None
    reviewer_comment: str = ""


class SplitManifest(_Base):
    split_id: str
    created_at: str
    seed: int
    group_rule: str
    assignments: dict[str, str]  # example_id -> split name
    status: Literal["grouped_split", "development_pilot_not_heldout"]
    notes: str = ""


_PLACEHOLDER_RE = re.compile(
    r"^\s*$|^\s*(n/?a|none|null|tbd|todo|placeholder|lorem ipsum.*|\[?\s*(placeholder|insert|redacted|missing)[^\]]*\]?)\s*\.?\s*$",
    re.IGNORECASE,
)


def is_placeholder_text(text: str | None) -> bool:
    """True for empty / obviously placeholder strings (paper §2.2.2: 'structured placeholder')."""
    return text is None or bool(_PLACEHOLDER_RE.match(text))
