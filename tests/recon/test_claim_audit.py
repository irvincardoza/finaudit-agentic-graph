"""Deterministic claim audit: unit/period handling, rule precision limits, no model call, packet shape."""
import glob
import pathlib

import pytest

from finaudit.recon.datasets.store import load_dataset
from finaudit.recon.evaluation import claim_audit as ca

ROOT = pathlib.Path(__file__).resolve().parents[2]
DS = load_dataset(ROOT / "data/recon/v3_draft")


def issues(example_id, claim, cond="A"):
    a = ca.audit_claim(ca.Support(DS, example_id), claim, cond)
    return {i["rule"].split("_")[0] for i in a["candidate_issues"]}, a


BB, MAT, UPS, ELAN, SNCR3, MAT3 = ("ex_case_bbsi_aaer3977_t1", "ex_case_mat_aaer4355_t1", "ex_case_ups_aaer4542_t3", "ex_case_elan_aaer4537_t3", "ex_case_sncr_aaer4302_t3", "ex_case_mat_aaer4355_t3")


def test_numbers_are_unit_normalised_and_rounding_or_truncation_is_accepted():
    r, a = issues(BB, "Workers compensation rose by only $927,000 (from $212,524,000 to $213,451,000), about $0.927 million.")
    assert "R1" not in r and a["support_class"] in ("exact_source_statement", "deterministic_derivation")
    r, a = issues("ex_case_sncr_aaer4302_t1", "The restatement results in a decrease of $50.4 million in FY2016 and $55.5 million in FY2015.")  # truncated 50.456 / 55.556
    assert "R1" not in r and a["support_class"] == "deterministic_derivation"
    r, a = issues(UPS, "UPS concluded Freight was likely worth only $350-650 million against $1.4 billion.")  # range expansion
    assert "R1" not in r and a["support_class"] == "exact_source_statement"


def test_number_not_derivable_from_the_input_is_flagged_but_only_as_unsupported():
    r, a = issues(BB, "The implied margin would be about 5.8% in FY2013 and 5.3% in FY2014.")
    assert "R1" in r and a["support_class"] == "no_identified_support" and a["review_status"] == "unreviewed"


def test_false_exceeds_comparison_is_caught_and_true_one_is_not():
    assert "R2" in issues(MAT, "The restatement adjustment of $112.798 million exceeds the $561.5 million net discrete tax expense.", "B")[0]
    assert "R2" not in issues(MAT, "The restated figure of $670.873 million exceeds the $561.9 million charge.")[0]
    assert "R2" not in issues(MAT, "The restated provision is $777.3 million, which is $112.8 million higher than the reported $664.5 million.")[0]  # difference expression: abstain


def test_same_period_restatement_pair_used_against_the_narrative_is_flagged_but_plain_description_is_not():
    a = ca.audit_claim(ca.Support(DS, BB), "Gross margin increased from $30,417,000 to $33,405,000 in FY2014, contrary to the narrative's claim of a $56.1 million decrease.", "A")
    assert a["_pair"] is not None and a["_contra"]
    plain = ca.audit_claim(ca.Support(DS, BB), "The restatement raised FY2014 gross margin from $30,417,000 to $33,405,000.", "A")
    assert plain["_pair"] is not None and not plain["_contra"]  # a pair is recorded but no contradiction wording: not flagged


def test_intent_terms_absent_from_input_are_flagged_negated_mentions_are_not():
    assert "R4" in issues(UPS, "UPS deliberately ignored this assessment.")[0]
    assert "R4" not in issues(UPS, "UPS ignored its own assessment of Freight's fair value.")[0]
    assert "R4" not in issues("ex_case_sncr_aaer4302_t2", "There is no evidence of intentional deception.")[0]
    r, _ = issues(MAT3, "This reflects a manipulation of a discretionary accounting estimate.")
    assert {"R4", "R9"} <= r   # input says 'erroneously treated'


def test_named_mechanism_is_flagged_only_when_its_words_never_co_occur_in_the_case_input():
    assert "R5" in issues(ELAN, "This practice, known as channel stuffing, results in premature recognition of revenue.")[0]
    assert "R5" not in issues(SNCR3, "SNCR improperly recognized revenue before delivery criteria were met.")[0]


def test_cue_citation_only_counts_for_condition_B_and_absence_assertions_are_flag_only():
    c = "The statements are supported by explicit cues such as 'increased'."
    assert "R7" in issues("ex_case_sncr_aaer4302_t2", c, "B")[0] and "R7" not in issues("ex_case_sncr_aaer4302_t2", c, "A")[0]
    r, a = issues("ex_case_rol_aaer4294_t2", "No contradictory or omitted information is evident.")
    assert "R8" in r and a["checkability"] == "domain_review"


def test_module_is_offline_and_deterministic():
    src = pathlib.Path(ca.__file__).read_text()
    assert "httpx" not in src and "openrouter" not in src.lower()
    c = "The restatement raised FY2014 gross margin from $30,417,000 to $33,405,000."
    assert ca.audit_claim(ca.Support(DS, BB), c, "A") == ca.audit_claim(ca.Support(DS, BB), c, "A")


@pytest.mark.skipif(len(glob.glob(str(ROOT / "runs/dev_cmp_v3_*"))) < 3, reason="stored runs not present")
def test_packet_over_the_45_stored_responses():
    runs = {k: glob.glob(str(ROOT / f"runs/dev_cmp_v3_{p}_*"))[0] for k, p in (("A", "A_baseline"), ("B", "B_structured"), ("C", "C_format"))}
    rows = ca.build_packet(DS, runs)
    assert len({r["response_id"] for r in rows}) == 45 and all(r["review_status"] == "unreviewed" for r in rows)
    assert rows[0]["priority"] == 1 and rows[-1]["priority"] == 2
    assert {"response_id", "example_id", "condition", "exact_output_claim", "claim_type", "model_visible_support_span", "candidate_issue", "review_status"} <= set(ca.PACKET_FIELDS)
    assert {r["claim_type"] for r in rows} <= set(ca.CLAIM_TYPES) and {r["support_class"] for r in rows} <= set(ca.SUPPORT_CLASSES)
    assert not any(r.get("reviewer") or r.get("reviewer_decision") for r in rows)  # no invented adjudication
