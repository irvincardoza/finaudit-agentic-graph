# Related work and positioning (verified 2026-11-28; only papers that were opened are listed as citable)
## 0. Scope and method
I did not modify anything. I extracted the AuditFraudBench (AFB) PDF to scratch with the repo venv (pypdf, 17 pages), then opened every paper listed below with WebFetch on its arXiv, ACL Anthology, RePEc or publisher page. Three papers came up in search but I could not open them, so they are listed separately in section 4 and should not be cited until someone checks them. Today is 2026-11-28, so the 2026 arXiv items are recent preprints.

## 1. AuditFraudBench (Liu, He, Ou, Zhu, Guo, Peng, Ananiadou; arXiv:2606.08345v1, cs.CE, 6 Jun 2026)

**Tasks (Sec 2.1, Fig. 1)**
- **Task 1, Profit Source Attribution.** Input is F_orig, F_rest and the management attribution A_m. Output is attribution_correct (bool) plus an explanation of the true driver.
- **Task 2, Misleading Narrative Detection.** Input is the passage D only. Output is is_misleading (bool) plus an explanation. The gold explanation is grounded in restatement or AAER evidence the model never sees.
- **Task 3, Fraud Pattern Classification.** Input is the misconduct description M taken from AAERs. Output is one of 5 classes: Revenue Timing, Accounting Estimate, Earnings Smoothing, Expense Deferral, Narrative Distortion.

**Data (Sec 2.2 and Table 1)**
- Pipeline: crawl the AAER index, then keyword rules plus DeepSeek case classification and field extraction, then LLM "structured enhancement", then hard filters and confidence ranking.
- Cases are mapped to EDGAR 10-K and 10-K/A, and XBRL companyfacts give the numeric deltas. Pre-2009 cases have no XBRL numbers.
- When no restatement is found, Task 2 is filled with a "structured placeholder".
- QC is "automated rule-based quality inspection + manual spot checking". No annotator count, IAA, temporal split or contamination analysis is reported.
- Counts: 84 companies and 84 AAER cases; 143 10-K, 136 10-Q and 16 20-F filings. Task 1 n=34, Task 2 n=294, Task 3 n=295 (RT 110, AE 107, ED 37, ND 23, ES 18).
- The paper states explicitly that all Task 1 instances are attribution errors and all Task 2 narratives are misleading (p.6), so both tasks are single-class.

**Models (Sec 3.1)**
- Models: GPT-5.5, GPT-4.1, DeepSeek-V4-Pro and V4-Flash, and Qwen 8B/32B with and without reasoning.
- The naming is inconsistent: the text says "Qwen3.5" but the tables say Qwen3-8b/32b.
- Temperature 0; open models run on 2x L40S.

**Metrics (Sec 3.2)**
- Accuracy, Precision, Recall and "Macro-F1", plus ROUGE-1/L in two forms: conditional (only on correctly labelled items) and gated (zero when the label is wrong).
- Table 2 mixes F1 conventions. Task 2 rows match macro-over-union for DeepSeek and GPT and binary F1 for the Qwen models, and Task 1 shows the same split. This matches the repo's docs/recon/TABLE2_CONSISTENCY.md, and Opitz & Burst (below) is the citation for why the convention must be stated.

**Prompts (App. D)** are three short zero-shot JSON templates.
- Task 2: "financial disclosure analyst … is_misleading".
- Task 3 includes the class definitions verbatim. The authors' own error analysis (App. C.3.3) shows the phrase "fictitious sales" in the Revenue Timing definition causes misclassification.
- Task 3 gold explanations are mostly lists of violated legal provisions, so ROUGE is structurally mismatched with model rationales. The authors concede this.

**Results**
- Task 1 accuracy is 0.971–1.000 for every model.
- Task 2 accuracy is 0.041–0.245. On an all-positive set this is just each model's positive-prediction rate.
- Task 3 best: GPT-5.5 at 0.522 accuracy and 0.484 F1.

**Page budget and structure (17 pages)**
- **Main content, pp.1–9 (about 8.3 pages):** Abstract and Intro (pp.1–2, contributions on p.2), Sec 2 Benchmark (pp.2–6, including Fig. 1 and Table 1), Sec 3 Evaluation setup (p.7), Sec 4 Results (pp.7–8, Table 2), Sec 5 Conclusion (pp.8–9).
- **After the conclusion:** Limitations and Ethics (p.9), References (pp.9–10).
- **Appendix, pp.10–17 (about 7 pages):**
  - A: Related Work, including the Table 3 comparison matrix. The related work sits only in the appendix; the main text has one paragraph and a pointer.
  - B: Social Impact.
  - C: Error analysis, about 5 pages: Fig. 2 Task-3 confusion matrices plus case studies for DeepSeek and GPT-5.5.
  - D: Prompt templates.
- Overall: 2 figures and 3 tables, with only one results table in the main text.

## 2. Venue rules (ARR CFP, https://aclrollingreview.org/cfp, opened)
- **Long papers:** up to 8 pages of content, then unlimited space after the conclusion for the required "Limitations" section and an optional Ethics section, plus unlimited references.
- **Limitations:** placed before the references and not counted toward the limit. It must not add new results. Papers without it are desk-rejected.
- **Appendices:** go after the references and do not count. Reviewers are not required to read them. Content needed to judge novelty or correctness must be in the main paper, and moving key material to the appendix to dodge the limit can be desk-rejected.
- **Checklist:** the Responsible NLP checklist is mandatory.
- **Camera-ready:** the ACL 2026 SRW and EACL 2026 calls (search results) say accepted papers get one extra page, for 9 in total.
- **What this means for your plan:** the "8–15 pages before appendix" idea does not fit ACL. The hard cap is 8 content pages at submission. AFB putting related work only in the appendix is a reviewer risk you should not copy.

**How comparable papers allocate pages (from opened pages)**
| Paper | Venue | Length |
|---|---|---|
| FinRule-Bench | arXiv | "8 pages + Ethics + References + Appendix" |
| Efe et al. 2611.01123 | arXiv | "8 pages, 2 figures, 2 tables" |
| RFC-Bench | ACL 2026 long | pp.10737–10776, 40 pages in total |
| FinDVer | EMNLP 2024 | 14 pages in total |
| DocFinQA | ACL 2024 short | 14 pages in total |
| Amin & Aßenmacher | FinNLP 2025 | 19 pages, of which 8 main content (body text ends near p.155) and a long appendix of yearly tables |
| Automating FS Audits | arXiv | 14 pages |
| NumTrace | arXiv | 22 pages |
| Calamai et al. survey | arXiv | 42 pages, including 11 of appendix |
| EvasionBench v2 | arXiv | 10 main sections, but the appendix is only 2 tables (hyperparameters, full results); prompts and guidelines are not given |

**Suggested 8-page split:**
- Intro: about 1 page.
- Related work in the main text: 0.6–0.75 page.
- Measurement audit of AFB: about 1–1.25 pages.
- Benchmark construction, human verification and κ: about 1.5 pages.
- Method: about 1–1.25 pages.
- Main results: about 2 pages.
- Analysis and ablations: about 0.75 page.
- Conclusion: about 0.25 page.
- Appendix: prompts, annotation guideline, IAA detail, full per-model tables and costs, contamination probe, case studies, datasheet.

## 3. Related work, verified (all opened)
Must-cite levels: **MUST**, **SHOULD**, **OPT** (optional).

### A. LLM and NLP fraud or misstatement detection
1. **Amin & Aßenmacher, "Do Companies Reveal Their Own Fraud? A Novel Data Set for Fraud Detection Based on 10-K Reports."** FinNLP@EMNLP 2025, pp.148–166. https://aclanthology.org/2025.finnlp-2.10/
   - What it is: AAER-labelled firm-year MD&A dataset, 94,922 firm-years (68,894 MD&As after filtering), temporal split, test set 2,344 negatives and 64 positives.
   - Models: TF-IDF/LDA/SBERT/ModernBERT. F1-macro is about 0.49–0.55 and AUC about 0.6. No LLMs.
   - Note: they claim to be the "first publicly available" 10-K-plus-fraud-label dataset, so do not claim this yourself.
   - How we differ: passage and mechanism level, control-matched, human κ, LLMs.
   - **MUST.**
2. **Sugiura et al., "EDINET-Bench."** ICLR 2026. https://arxiv.org/abs/2506.08762
   - What it is: Japanese fraud detection with 534 fraud and 555 non-fraud cases.
   - Labels: Claude 3.7 Sonnet reads the correction reasons in amended reports. Manual check covered only the positives (under 5% unrelated); negatives are random non-flagged firms.
   - Metrics: ROC-AUC and MCC. Finding: LLMs do only slightly better than logistic regression.
   - How we differ: SEC/US-GAAP, verified negatives, mechanism and span labels.
   - **MUST.**
3. **Bai et al., "AuditAgent: Expert-Guided Multi-Agent Reasoning for Cross-Document Fraudulent Evidence Discovery."** ICAIF 2025. https://arxiv.org/abs/2510.00156
   - What it is: FinFraud-Real, 1,570 CSRC (China) cases. LLM-extracted fields; three experts double-blind checked 10%. No IAA statistic.
   - Metric: issue- and evidence-level recall.
   - How we differ: US/SEC, κ, a non-agentic verifier, controls.
   - **MUST.**
4. **Waffo Dzuyo et al., "Benchmarking Generalization in Financial Statement Fraud Detection: robust evaluation and novel tasks."** FinLLM@IJCAI 2026. https://arxiv.org/abs/2607.19259
   - Data and labels: AAER labels via SEC-API, with Qwen3-32B extraction and human verification. 511 fraud vs 9,648 non-fraud firm-quarters.
   - Results: random 5-fold CV gives AUC about 0.96, but a company-isolated split drops this to 0.74 (Fino1-8B). Zero-shot LLMs reach AUC about 0.47–0.52. No temporal split.
   - Use: strong external evidence that split design inflates fraud scores.
   - **MUST.**
5. **Liu & Chen, "VERA-8B: Evidence-Grounded Audit Risk Reasoning from SEC Filings."** arXiv, Aug 2026. https://arxiv.org/abs/2608.28402
   - What it is: Llama-3.1-8B trained with SFT and GRPO, abstention, 1,960 filings split by issuer.
   - Design: AAERs are used only as an ex-post link. AAER narratives, remediation text and post-enforcement info are excluded; there is a contamination window for controls.
   - It cites AFB only as related work and reports no AFB numbers.
   - How we differ: we do a measurement audit plus a human-κ passage and mechanism benchmark, not a trained risk scorer. Their leakage controls are a close precedent for ours.
   - Note: a search snippet claimed it reports 95% F1 on AFB. The full HTML does not support this; do not repeat it.
   - **MUST.**
6. **Efe, Sapra & Ahmed, "Do Earnings Calls Help Predict Financial Restatements? Evaluating Text Beyond Public Firm Information."** arXiv, 31 Oct 2026. https://arxiv.org/abs/2611.01123
   - What it is: 109 pre-restatement calls vs 218 matched controls.
   - Findings: text adds no ranking gain over a public-information baseline. The LLM's advantage is undermined because it identifies the exact ticker in 66% of masked transcripts.
   - This is the closest methodological ally: matched controls, a strong non-LLM baseline and a contamination probe.
   - **MUST.**
7. **Zavitsanos et al., "Financial misstatement detection: a realistic evaluation."** ICAIF 2021. https://arxiv.org/abs/2305.17457
   - Argues that evaluation should focus on the rare class, split by time, and account for detection delay, and shows that evaluation design changes results.
   - **MUST** (precedent for the critique).
8. **Bhattacharya & Mićković, "Accounting fraud detection using contextual language learning."** IJAIS 53 (2024), doi:10.1016/j.accinf.2024.100682. https://ideas.repec.org/a/eee/ijoais/v53y2024ics1467089524000150.html
   - BERT fine-tuned on 10-K MD&A for firm-year fraud.
   - **SHOULD.**
9. **Larcker & Zakolyukina, "Detecting Deceptive Discussions in Conference Calls."** Journal of Accounting Research 50(2):495–540, 2012. https://econpapers.repec.org/RePEc:bla:joares:v:50:y:2012:i:2:p:495-540
   - Restatement-labelled deception in earnings-call Q&A. The classic precedent for using restatements as labels.
   - **SHOULD.**
10. **Wang et al., "Automating Financial Statement Audits with LLMs."** arXiv 2506.17282 (2025). https://arxiv.org/abs/2506.17282
    - Real tables plus synthetic transactions. LLMs find errors but explain them poorly. Cited by AFB.
    - **OPT/SHOULD.**
11. **Kadir et al., "AuditCopilot."** arXiv 2512.02726 (2025). https://arxiv.org/abs/2512.02726
    - Ledger and journal-entry fraud flagging.
    - **OPT.**

### B. SEC filing, audit and numerical-reasoning benchmarks
12. **FinDVer (Zhao et al.).** EMNLP 2024, pp.14739–14752. https://aclanthology.org/2024.emnlp-main.818/
    - 4,000 expert-annotated claim verifications over long hybrid documents; GPT-4o is far below experts.
    - How we differ: it covers factual entailment only, not misleadingness or fraud mechanism.
    - **MUST.**
13. **FinanceBench (Islam et al.).** arXiv 2311.11944 (2023). https://arxiv.org/abs/2311.11944
    - About 10k open-book QA items over 361 filings.
    - **SHOULD.**
14. **DocFinQA (Reddy et al.).** ACL 2024 short, pp.445–458. https://aclanthology.org/2024.acl-short.42/
    - Full-filing context of about 123k words.
    - **SHOULD** (relevant to the document-grounded track).
15. **FinQA (Chen et al.).** EMNLP 2021, pp.3697–3711. https://aclanthology.org/2021.emnlp-main.300/
    - **SHOULD.**
16. **TAT-QA (Zhu et al.).** ACL 2021, pp.3277–3287. https://aclanthology.org/2021.acl-long.254/
    - **SHOULD.**
17. **FinAuditing (Wang et al.).** SIGIR 2026 Resource Track. https://arxiv.org/abs/2510.08886
    - XBRL semantic, relational and numeric consistency. Cited by AFB.
    - **SHOULD.**
18. **FinRule-Bench (Malarkkan et al.).** arXiv 2603.11339 (2026). https://arxiv.org/abs/2603.11339
    - Rule verification and diagnosis over real 10-K tables.
    - **SHOULD.**
19. **FinMaster (Jiang et al.).** arXiv 2505.13533. https://arxiv.org/abs/2505.13533
    - **OPT.**
20. **FilingLoop (Zhang et al.).** arXiv 2610.37905 (Oct 2026). https://arxiv.org/abs/2610.37905
    - 380 SEC review tasks across 96 companies, framed as omission detection against requirements.
    - **SHOULD** (the omission framing matches our Task 2 analysis).
21. **NumTrace (Zhu et al.).** arXiv 2610.34887 (Oct 2026). https://arxiv.org/abs/2610.34887
    - Scores each number by value, binding and support; "right number, wrong account" causes 67.5–81.8% of failures.
    - **OPT** (supports provenance and quote-grounding metrics).
22. **FinRCA-Bench (Ghawate).** arXiv 2608.18534 (2026). https://arxiv.org/abs/2608.18534
    - Synthetic; shows retrieval determines measured performance and that "a correct label is a weak sign of an auditable diagnosis".
    - **OPT.**
23. **FinBen (Xie et al.).** arXiv 2402.12659; AFB cites it as NeurIPS 2024. https://arxiv.org/abs/2402.12659
    - **OPT.**

### C. Financial misinformation, misleading disclosure, greenwashing, evasion
24. **RFC-Bench (Jiang, Liu, … Ananiadou).** ACL 2026 long, pp.10737–10776. https://aclanthology.org/2026.acl-long.492/
    - Same group as AFB. Reference-free vs comparative detection; models are unstable without references.
    - Directly parallels our argument that passage-only Task 2 is underdetermined.
    - **MUST.**
25. **EvasionBench (Ma, Lin, Yang).** arXiv 2601.09142v2 (2026). https://arxiv.org/abs/2601.09142v2
    - Multi-model consensus labels plus a 1K human gold set. κ = 0.835, but only on a 100-item second-annotator subset.
    - Use: precedent for the annotation pipeline. Our κ should cover a larger, stratified subset.
    - **MUST.**
26. **Fin-Fact (Rangapur et al.).** arXiv 2309.08793; AFB cites it as WWW'25 Companion. https://arxiv.org/abs/2309.08793
    - **OPT.**
27. **MFMD-Scen (Liu et al.).** arXiv 2601.05403. https://arxiv.org/abs/2601.05403
    - **OPT.**
28. **FinTruthQA (Zhou et al.).** arXiv 2406.12009v5; the search showed an AAAI Summer Symposium 2026 version. https://arxiv.org/abs/2406.12009
    - Disclosure-quality annotation of 6,000 Chinese investor Q&A items.
    - **OPT.**
29. **Stammbach et al., "Environmental Claim Detection."** ACL 2023 short, pp.1051–1066. https://aclanthology.org/2023.acl-short.91/
    - **OPT.**
30. **Calamai et al., "Detecting Greenwashing: A NLP Literature Survey."** arXiv 2502.07541. https://arxiv.org/abs/2502.07541
    - States that no dataset of verified greenwashing exists and recommends regulatory records and decomposed pipelines, which supports enforcement-grounded design.
    - **SHOULD** (one sentence).

### D. Benchmark measurement and validity
31. **Bean et al., "Measuring what Matters: Construct Validity in LLM Benchmarks."** NeurIPS 2025 D&B. https://arxiv.org/abs/2511.04703
    - Review of 445 benchmarks, with eight recommendations and a checklist.
    - **MUST:** frame the AFB audit as a construct-validity failure.
32. **Opitz & Burst, "Macro F1 and Macro F1."** arXiv 1911.03347. https://arxiv.org/abs/1911.03347
    - Two macro-F1 formulas diverge and can reorder classifiers.
    - **MUST:** cite when exposing AFB's mixed F1 conventions.
33. **Card et al., "With Little Power Comes Great Responsibility."** EMNLP 2020, pp.9263–9274. https://aclanthology.org/2020.emnlp-main.745/
    - **MUST:** n=34 and dev50 are underpowered; justifies clustered bootstrap and CIs.
34. **Gururangan et al., "Annotation Artifacts in NLI Data."** NAACL 2018, pp.107–112. https://aclanthology.org/N18-2017/
    - **SHOULD.**
35. **Poliak et al., "Hypothesis Only Baselines in NLI."** *SEM 2018, pp.180–191. https://aclanthology.org/S18-2023/
    - **SHOULD.**
36. **Schuster et al., "Towards Debiasing Fact Verification Models."** EMNLP-IJCNLP 2019, pp.3419–3425. https://aclanthology.org/D19-1341/
    - **SHOULD:** partial-input baselines are the template for our "numbers unchanged" and constant-label shortcuts.

### E. Verifier and neuro-symbolic pipelines
37. **Logic-LM (Pan et al.).** Findings EMNLP 2023, pp.3806–3824. https://aclanthology.org/2023.findings-emnlp.248/
    - **MUST** if the method is called neuro-symbolic.
38. **PAL (Gao et al.).** arXiv 2211.10435; published at ICML 2023 (I did not open the proceedings entry). https://arxiv.org/abs/2211.10435
    - **SHOULD.**
39. **Program of Thoughts (Chen et al.).** TMLR 2023. https://arxiv.org/abs/2211.12588
    - Includes financial QA.
    - **SHOULD.**
40. **Chain-of-Verification (Dhuliawala et al.).** Findings ACL 2024, pp.3563–3578. https://aclanthology.org/2024.findings-acl.212/
    - **MUST:** contrast LLM self-verification with our deterministic checks.
41. **Huang et al., "LLMs Cannot Self-Correct Reasoning Yet."** ICLR 2024. https://arxiv.org/abs/2310.01798
    - **MUST:** motivates external, non-LLM verification and the anti-hypothesis-laundering rules.
42. **FActScore (Min et al.).** EMNLP 2023, pp.12076–12100. https://aclanthology.org/2023.emnlp-main.741/
    - **SHOULD:** atomic-claim support as a replacement for ROUGE on explanations.

### F. Contamination and look-ahead in finance
43. **Golchin & Surdeanu, "Time Travel in LLMs."** ICLR 2024 spotlight. https://arxiv.org/abs/2308.08493
    - **MUST:** guided-completion contamination probe.
44. **Lopez-Lira, Tang & Zhu, "The Memorization Problem: Can We Trust LLMs' Economic Forecasts?"** arXiv 2504.14765. https://arxiv.org/abs/2504.14765
    - Masking entities and dates does not stop recall.
    - **MUST.**
45. **Gao, Jiang & Yan, "Detecting Lookahead Bias in LLM Forecasts."** arXiv 2512.23847. https://arxiv.org/abs/2512.23847
    - The Lookahead Propensity entity-date recall test is a ready template for our "identify issuer/AAER from passage" probe plus a pre- vs post-cutoff analysis.
    - **SHOULD/MUST.**

## 4. Found by search but not opened (do not cite until verified)
- FraudDebate-Agent (MDPI Mathematics, doi:10.3390/math14152695): 403 error.
- Kirkos et al. (SSRN 4842962): snippet only.
- ACM doi:10.1145/3796514 (MD&A change-trajectory fraud detection): 403 error.

I also saw Look-Ahead-Bench (2601.13770), MemGuard-Alpha (2603.26797), OmiGraph (2512.01728), "What's Left Unsaid?" (2601.05563), EmeraldMind (2512.11506) and "Evasive Answers … FOMC" (NeurIPS 2025 workshop) only as snippets.

## 5. Positioning (what survives)
- **Do not claim:** "first public AAER text dataset" (Amin), "first to use split or leakage controls" (Waffo Dzuyo, VERA-8B), or "first to show memorization inflates finance LLM results" (Lopez-Lira, Gao, Efe).
- **Defensible claims:**
  1. A formal measurement audit of AFB. Tasks 1 and 2 are single-class by the authors' own statement; mixed F1 conventions, framed with Opitz & Burst and Bean et al.; ROUGE mismatch with legal-citation gold; Task 2 input underdetermination, which RFC-Bench itself demonstrates.
  2. The first SEC/US-GAAP passage- and mechanism-level benchmark with control-matched negatives, human labels with reported κ, and temporal and contamination analysis.
  3. A verifier pipeline that uses deterministic, external checks, positioned against CoVe and Huang et al., with Logic-LM and PAL as lineage. It is evaluated with threshold-free metrics, CIs that account for statistical power (Card et al.), and partial-input shortcut baselines (Gururangan, Poliak, Schuster).
- **Closest competitors a reviewer will raise:** VERA-8B, Waffo Dzuyo et al., Efe et al., and EDINET-Bench. Each needs one explicit sentence of contrast in the main-text related work.
KEY:
 - AuditFraudBench (arXiv:2606.08345v1): 17 pages. About 8.3 pages of main content, then Limitations and Ethics, references, and a 7-page appendix. Related work appears only in Appendix A, error analysis and case studies take about 5 appendix pages, and the prompts are in Appendix D. There is one results table in the main text.
 - AFB facts verified from the PDF: n = 34 / 294 / 295; the authors state all Task 1 items are attribution errors and all Task 2 items are misleading (p.6); labels come from DeepSeek extraction with manual spot checks and no IAA; Task 2 input is the passage only, filled with placeholders when no restatement exists; Table 2 mixes macro and binary F1 conventions; Task 3 gold explanations are lists of legal citations, so ROUGE is mismatched; the text says Qwen3.5 but the tables say Qwen3.
 - ARR rules (opened): 8 content pages for long papers, plus a required Limitations section (not counted, missing means desk reject), an optional Ethics section, and unlimited references and appendix. Reviewers need not read the appendix, and key content moved there can be desk-rejected. The '8-15 pages before appendix' plan does not fit ACL.
 - Must-cite fraud and misstatement papers: Amin & Assenmacher FinNLP 2025; EDINET-Bench ICLR 2026; AuditAgent/FinFraud-Real ICAIF 2025; Waffo Dzuyo et al. FinLLM@IJCAI 2026 (2607.19259; company-isolated split drops AUC from 0.96 to 0.74, zero-shot LLMs about 0.5); VERA-8B (2608.28402; excludes AAER and post-enforcement text, cites AFB only as related work, reports no AFB numbers); Efe et al. 2611.01123 (matched controls, LLM identifies the ticker in 66% of masked transcripts); Zavitsanos et al. ICAIF 2021.
 - Must-cite measurement and verification papers: Bean et al. NeurIPS 2025 (construct validity); Opitz & Burst (macro-F1 ambiguity, directly relevant to AFB Table 2); Card et al. EMNLP 2020 (statistical power); RFC-Bench ACL 2026 (same group as AFB; reference-free detection is unstable); FinDVer EMNLP 2024; EvasionBench (kappa 0.835 on only a 100-item subset); Logic-LM; Chain-of-Verification; Huang et al. ICLR 2024; Golchin & Surdeanu ICLR 2024; Lopez-Lira et al. memorization; Gao et al. Lookahead Propensity test.
 - Should-cite: FinanceBench, DocFinQA, FinQA, TAT-QA, FinAuditing (SIGIR 2026), FinRule-Bench, FilingLoop (omission-based disclosure review), Larcker & Zakolyukina JAR 2012, Bhattacharya & Mickovic IJAIS 2024, PAL, Program of Thoughts, FActScore, Gururangan, Poliak, Schuster (partial-input baselines), and Calamai's greenwashing survey.
 - Not opened, do not cite until verified: FraudDebate-Agent (MDPI), Kirkos et al. (SSRN), ACM 10.1145/3796514, Look-Ahead-Bench, MemGuard-Alpha, OmiGraph, 'What's Left Unsaid?', EmeraldMind, and the FOMC evasion workshop paper.
 - Do not claim: first public AAER text dataset, first split or leakage control, or first memorization finding. Defensible novelty: (1) a formal measurement audit of AFB; (2) an SEC/US-GAAP passage- and mechanism-level, control-matched, human-kappa benchmark with temporal and contamination analysis; (3) a deterministic external verifier, contrasted with LLM self-verification, evaluated with threshold-free metrics, power-aware CIs and shortcut baselines.
