"""Task 4: misstatement localization (docs/recon/benchmark/PROTOCOL.md, task change 8).

Input: the Task 3 misconduct description. Output: the set of ``ACCOUNT:direction`` pairs whose originally reported
amounts were misstated. Gold candidates come deterministically from the issuer's own restatement tables
(``restatement.py``); a human prunes accounts unrelated to the enforcement finding through ``afb review-import``.
"""
from .accounts import DIRECTIONS, T4_ACCOUNTS, T4_LABELS, account_of_row, parse_t4_label, t4_vocab_hash

__all__ = ["DIRECTIONS", "T4_ACCOUNTS", "T4_LABELS", "account_of_row", "parse_t4_label", "t4_vocab_hash"]
