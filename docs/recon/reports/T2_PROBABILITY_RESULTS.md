# Task 2 probability condition (D): result (REAL MODEL / UNREVIEWED DEVELOPMENT DATA / PROVISIONAL)

Approved plan `1adf7cb86b7383b3`. Same model, decoding and 12 `dev50` Task 2 items as A/B'/C' (7 positive, 5 matched controls; labels UNREVIEWED). Prompt = Template 2 plus one output key,
`probability_misleading` in [0, 1]. 12 live calls (a 1-call smoke test first), 12/12 valid outputs, 1,531 completion tokens, reported cost about $0.0008. Provenance audit passed
(`PROVENANCE_AUDIT_t2_probability.md`). Tables: `EVAL_REPORT_t2_probability.md`, `THRESHOLD_EVAL_t2_probability.md`.

**Result: the model returned probability 0.10 for all 12 passages.** Every yes/no answer was "not misleading". With no variation in the scores, ROC-AUC is exactly 0.50
and no decision threshold can separate the classes: fitted per held-out issuer, every threshold came out at 0.10 and the decisions did not change
(TPR 0.00, TNR 1.00, balanced accuracy 0.50, the same as baseline A).

Reading: for this model the extra probability output carries no ranking information on these items, so "choose a better threshold" cannot help here. This does not show that
probabilities are useless in general (one model, 12 items, one seed). It means the next test needs a model or condition whose scores vary, and a larger matched set,
before the threshold method can be judged. Not claimed: any improvement or ranking.
