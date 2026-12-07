"""ROUGE-1 / ROUGE-L with conditional and gated aggregation (paper §3.2).

The paper does not state the library, tokenization, stemming, or whether F/P/R is reported.
Defaults here: Google ``rouge-score`` 0.1.2 (lower-casing, non-alphanumerics -> spaces, ASCII
[a-z0-9] tokens only; optional Porter stemming), F-measure primary, P and R also returned,
sentence-level scores averaged over examples (macro over examples).

conditional : mean over examples whose predicted label == gold label (valid output).
gated       : same numerator, but denominator = ALL scorable examples (wrong/invalid labels
              score 0).  Therefore  gated == conditional * (n_conditional / n_scorable).
Examples without a gold explanation cannot be scored: they are excluded from BOTH aggregates
and counted in ``n_no_gold_explanation`` (never silently).
"""
from __future__ import annotations

from importlib import metadata
from typing import Any, Sequence

from rouge_score import rouge_scorer

ROUGE_TYPES = ("rouge1", "rougeL")
MEASURES = ("precision", "recall", "fmeasure")


def rouge_library_info(use_stemmer: bool) -> dict[str, Any]:
    return {
        "library": "rouge-score",
        "version": metadata.version("rouge-score"),
        "tokenizer": "rouge_score default: lowercase, re.sub(r'[^a-z0-9]+',' '), whitespace split",
        "stemmer": "nltk PorterStemmer (tokens > 3 chars)" if use_stemmer else "none",
        "use_stemmer": use_stemmer,
        "averaging": "mean over examples of sentence-level scores",
        "primary_measure": "fmeasure",
    }


def score_pair(pred: str, ref: str, use_stemmer: bool = False) -> dict[str, dict[str, float]]:
    scorer = rouge_scorer.RougeScorer(list(ROUGE_TYPES), use_stemmer=use_stemmer)
    raw = scorer.score(ref, pred)  # (target, prediction)
    return {
        rt: {"precision": raw[rt].precision, "recall": raw[rt].recall, "fmeasure": raw[rt].fmeasure}
        for rt in ROUGE_TYPES
    }


def explanation_metrics(
    gold_labels: Sequence[Any],
    pred_labels: Sequence[Any | None],
    gold_expl: Sequence[str | None],
    pred_expl: Sequence[str | None],
    use_stemmer: bool = False,
) -> dict[str, Any]:
    n = len(gold_labels)
    if not (n == len(pred_labels) == len(gold_expl) == len(pred_expl)):
        raise ValueError("all input sequences must have equal length")
    scorer = rouge_scorer.RougeScorer(list(ROUGE_TYPES), use_stemmer=use_stemmer)

    n_no_gold = 0
    n_scorable = 0
    cond_scores: list[dict[str, Any]] = []
    for g, p, ge, pe in zip(gold_labels, pred_labels, gold_expl, pred_expl):
        if ge is None or not ge.strip():
            n_no_gold += 1
            continue
        n_scorable += 1
        if p is not None and p == g:
            raw = scorer.score(ge, pe or "")
            cond_scores.append({rt: raw[rt] for rt in ROUGE_TYPES})

    n_cond = len(cond_scores)
    result: dict[str, Any] = {
        "n_total": n,
        "n_scorable": n_scorable,
        "n_no_gold_explanation": n_no_gold,
        "n_conditional": n_cond,
        "library": rouge_library_info(use_stemmer),
        "scores": {},
    }
    for rt in ROUGE_TYPES:
        result["scores"][rt] = {}
        for m in MEASURES:
            total = sum(getattr(s[rt], m) for s in cond_scores)
            cond = total / n_cond if n_cond else None  # None = undefined, not 0
            gated = total / n_scorable if n_scorable else None
            result["scores"][rt][m] = {"conditional": cond, "gated": gated}
    return result
