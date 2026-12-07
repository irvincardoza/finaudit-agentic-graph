"""Proposed method ("AuditProc"): bounded, evidence-constrained audit procedures over the SAME model-visible inputs
as the paper baseline.

Conditions (selected with ``[method].name`` in an experiment config; all use the task's original inputs only):

* ``baseline``   C0, Appendix D prompt, 1 call (the paper).
* ``facts``      C1, Appendix D prompt + deterministic computed-facts block (Task 1 only; Tasks 2/3 = baseline), 1 call.
* ``procedure``  C3, task-specific audit procedure: an analysis step (structured JSON), a decision step that returns
                 the paper's exact output schema, deterministic verification of the explanation (numbers, periods,
                 label consistency) and at most one revision call when verification finds a concrete defect.
                 Optional self-consistency voting on the decision step (``votes`` > 1).

No retrieval, no extra evidence, no hidden enforcement/restatement text: AGENTS.md rule 3 holds for every condition.
Evidence-augmented conditions would be separate and are not implemented here.
"""
