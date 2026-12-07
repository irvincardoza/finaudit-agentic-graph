"""Build a candidate inventory (<=30 unique issuer/events) from the third-party HF AAER file. DISCOVERY ONLY.

Nothing is imported as gold: the third-party description/summary/mis_* flags are kept verbatim in separate columns and every candidate is
`unverified` until checked against the SEC original. Scoring is a deterministic prioritisation heuristic, not a quality claim.
    PYTHONPATH=src uv run --no-sync python curation/archive/hf_inventory.py
"""
import csv, json, re, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data/external/hf_WaguyMZ_Financial_statements_fraud_dataset/b4c976c8/df_aaer_with_misstatements_since_2009.csv"
REV = "b4c976c8662bc7f24568d71f30a41eeccb677f85"
SRC_NAME = f"WaguyMZ/Financial_statements_fraud_dataset@{REV[:8]}:AAER_PREPROCESSED/df_aaer_with_misstatements_since_2009.csv"
PILOT_CIKS = {"1131554", "1227654", "63276"}
CORP = re.compile(r"\b(inc|corp|corporation|co|company|ltd|limited|holdings|group|plc|n\.v|bancorp|technologies|systems|international|industries|energy)\b", re.I)
UNDER = {"mis_Capitalized Costs as Assets": "capitalized costs", "mis_Reserve Account": "reserves", "mis_Allowance for Bad Debt": "bad-debt allowance",
         "mis_Inventory": "inventory", "mis_Cost of Goods Sold (COGS)": "COGS", "mis_Liabilities": "liabilities", "mis_Payables": "payables",
         "mis_Assets Valuation": "asset valuation"}
csv.field_size_limit(10**9)
rows = list(csv.DictReader(open(SRC, newline="", encoding="utf-8")))
rel = collections.defaultdict(list)
for r in rows:
    rel[(r["aaer_no"], r["cik"])].append(r)

def qkey(q):  # '2018q3' -> 2018*4+2
    m = re.match(r"(\d{4})q(\d)", q or "")
    return int(m.group(1)) * 4 + int(m.group(2)) - 1 if m else None

# release-level records
recs = []
for (aaer, cik), rs in rel.items():
    roles = collections.Counter(x["role"] for x in rs)
    qs = sorted({x["fiscal_quarter"] for x in rs if qkey(x["fiscal_quarter"]) is not None}, key=qkey)
    recs.append({"aaer": aaer, "cik": cik, "company": rs[0]["company"], "roles": dict(roles), "date": rs[0]["aeer_date"], "url": rs[0]["url"], "quarters": qs,
                 "descs": [x["fraud_scheme_description"] for x in rs], "summary": rs[0]["summary"],
                 "mis": sorted({UNDER[k] for k in UNDER if any(x[k] == "1" for x in rs)}), "mis_all": sorted({k[4:] for k in rows[0] if k.startswith("mis_") and any(x[k] == "1" for x in rs)})})
aaer_ncik = collections.Counter(r["aaer"] for r in recs)
# event = same CIK with overlapping/adjacent quarter ranges (<=1 quarter gap)
by_cik = collections.defaultdict(list)
for r in recs:
    by_cik[r["cik"]].append(r)
events = []
for cik, rs in by_cik.items():
    rs.sort(key=lambda r: qkey(r["quarters"][0]) if r["quarters"] else 0)
    cur = []
    hi = None
    for r in rs:
        lo_r, hi_r = (qkey(r["quarters"][0]), qkey(r["quarters"][-1])) if r["quarters"] else (None, None)
        if cur and lo_r is not None and hi is not None and lo_r <= hi + 1:
            cur.append(r); hi = max(hi, hi_r)
        else:
            if cur: events.append(cur)
            cur, hi = [r], hi_r
    if cur: events.append(cur)

def score(ev):
    s, why = 0, []
    text = " ".join(" ".join(r["descs"]) + " " + r["summary"] for r in ev)
    resp = [r for r in ev if set(r["roles"]) & {"respondent", "defendant"}]
    if not resp or not CORP.search(ev[0]["company"]): return -9, ["not a clear issuer respondent"]
    if re.search(r"restat", text, re.I): s += 3; why.append("source text mentions restatement (Task 1 potential)")
    under = sorted({m for r in ev for m in r["mis"]})
    if under: s += 2; why.append("mechanism flags beyond revenue: " + ", ".join(under))
    y0 = min(int(q[:4]) for r in ev for q in r["quarters"]) if any(r["quarters"] for r in ev) else 0
    if y0 >= 2011: s += 1; why.append("affected periods in XBRL era (>=2011)")
    if any("/files/litigation/admin/" in r["url"] for r in ev): s += 1; why.append("order PDF URL")
    if len(ev) <= 2: s += 1
    if any(aaer_ncik[r["aaer"]] > 1 for r in ev): s -= 1; why.append("AAER names several companies")
    if ev[0]["cik"] in PILOT_CIKS: s -= 9; why.append("already in pilot")
    return s, why

scored = sorted(((score(e), e) for e in events), key=lambda x: (-x[0][0], x[1][0]["date"]), reverse=False)
scored = sorted(scored, key=lambda x: (-x[0][0], -int(x[1][0]["date"].replace("-", ""))))
inv = []
for (s, why), ev in scored[:30]:
    qs = sorted({q for r in ev for q in r["quarters"]}, key=qkey)
    restat = bool(re.search(r"restat", " ".join(" ".join(r["descs"]) + r["summary"] for r in ev), re.I))
    first = ev[0]
    inv.append({
        "candidate_id": f"cand_{first['aaer'].lower().replace('-', '')}_{first['cik']}", "rank_score": s, "issuer_name": first["company"], "CIK": f"{int(first['cik']):010d}",
        "AAER_ID": "; ".join(sorted({r['aaer'] for r in ev})), "aaer_dates": "; ".join(sorted({r['date'] for r in ev})),
        "affected_periods": f"{qs[0]}..{qs[-1]} ({len(qs)} quarters in source)" if qs else "not given",
        "SEC_URL": "; ".join(sorted({r["url"] for r in ev})),
        "available_description": " ".join(first["descs"][0].split())[:420] + (" [source: third-party generated/derived text, not verified]"),
        "discovery_source": SRC_NAME, "discovery_revision": REV,
        "source_flags_unmapped": "; ".join(sorted({m for r in ev for m in r["mis_all"]})) or "none",
        "potential_tasks": "task3 (needs source excerpt); " + ("task1 (restatement mentioned in source text: must find original and corrected figures); " if restat else "task1 unknown (no restatement signal); ") + "task2 (needs a specific filing passage and documented omission)",
        "missing_evidence": "SEC order text not yet read; issuer-CIK match not verified; original filing accession/passage not identified; " + ("corrected/restated figures not identified; " if restat else "no restatement evidence identified; ") + "management explanation not identified",
        "verification_status": "unverified", "why_ranked": "; ".join(why), "n_releases_merged": len(ev)})
(ROOT / "curation/candidates").mkdir(exist_ok=True)
(ROOT / "curation/candidates/candidate_inventory.json").write_text(json.dumps(inv, indent=2, ensure_ascii=False))
with open(ROOT / "curation/candidates/candidate_inventory.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(inv[0])); w.writeheader(); w.writerows(inv)
print(f"{len(rows)} rows -> {len(rel)} (AAER,CIK) releases -> {len(events)} events; wrote {len(inv)} candidates")
for i, c in enumerate(inv, 1):
    print(f"{i:2d} s={c['rank_score']:2d} {c['issuer_name'][:34]:34} CIK {c['CIK']} {c['AAER_ID'][:22]:22} {c['affected_periods'][:34]:34} flags={c['source_flags_unmapped'][:40]}")
