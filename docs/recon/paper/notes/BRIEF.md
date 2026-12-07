# Brief: state of the afbrecon project on 2026-11-28 (for design agents)

Repo: <local path> (read docs via `git -C <repo> show main:<path>`, because the working tree is being restructured right now).
Full machine-readable findings: <local path> (keys: ba, hist, inv, res, research). Text extracts: res.txt, research.txt, inv.txt in the same folder.

## Goal and constraints
- ACL 2027 long paper via ARR. Hard limit: 8 content pages. Limitations section is mandatory. Appendix is unlimited, but reviewers need not read it. Internal deadline: paper written by 2026-12-15. ARR deadline: 2027-01-04.
- The professor wants a paper that clearly surpasses AuditFraudBench (AFB, arXiv 2606.08345) with our own dataset, method and evaluation. **Slight changes to Tasks 1-3, or one added task about fraud patterns, are now ALLOWED.**
- The user does all code work this weekend (Nov 28-29); then runs are final. Human labels: a few hundred items in total. One BA (BA-1, finance BCom) is reviewing more batches; Daksh can do one blind second pass. Irvin labelled 32 T1 + 30 T2 (single reviewer, LLM draft visible).
- Models: cheap and fast only. Recommended budget panel: gpt-6.2-sol ($2/$10, 2.6 s/call), claude-haiku-5.5 ($0.1/$0.5), deepseek-v4-flash (reasoning off, an AFB model), gpt-oss-120b, nemotron-3-super-120b, qwen3-32b (reasoning off, an AFB model). Optional AFB anchor: gpt-4.1 on the baseline only. Open-only alternative: gpt-oss-120b, deepseek-v4-flash, nemotron, qwen3-32b, llama-4-scout, qwen3.5-9b (reasoning off). Ceiling cost is about $36-51 for 300 examples x 4 conditions x 3 calls. NO Opus/Fable, NO slow reasoning small models (qwen3.5-9b-r took 55 s/call).
- AGENTS.md rules: never fabricate labels or results; no LLM-made gold labels; no paid calls without plan plus explicit user approval; never silently pick the metric convention that gives the highest score.

## What the evidence says (honest)
- SOLID: the AFB measurement audit. T1 and T2 are 100% positive, so a constant answer scores 1.000; T2 "accuracy" is the positive-prediction rate; Table 2 mixes macro and binary F1; T3 gold explanations are lists of statutes, so ROUGE is mismatched.
- SOLID: the paper prompt is miscalibrated in opposite directions. On T1 the baseline says "doesn't hold up" about 92% of the time; on T2 it almost never flags (TPR 0.05). AFB's single-class design hides both.
- SOLID (illustrative, unreviewed dev50): the one-sided multi-step `procedure` raises T2 TPR by 0.86 and lowers TNR by 0.73, so balanced accuracy is flat. This is a threshold shift, not detection.
- SOLID: strict JSON parsing rewrites rankings. Fenced JSON makes 4+ open models 100% "invalid", which measures formatting, not judgment.
- On human-reviewed irvin_t1 (22): `rules` (1-call guideline prompt) beats the AFB baseline (+0.235 balanced accuracy, p=0.004, example-level). BUT a non-LLM shortcut, "numbers unchanged -> holds up", scores 0.833 (0.882 on irvin_t1_v2); only 4 of 17 holds-up cases have changed numbers.
- TNS-AuditGraph (3-tier provenance graph + verifier + revision) TIES `rules` everywhere under example-clustered tests (T2 -0.015, T3 +0.044, irvin_t1 -0.040). The old "significant" claims were pooled McNemar over (model, example) pairs, which is anti-conservative; they are withdrawn. 0% laundering and 100% citation precision hold by design. About 40% of graph_extract calls hit max_tokens, and 16.9% of graph predictions silently fell back. The E-C3 "capability threshold" was cherry-picked.
- Doc track (E-DOC: section-routed 10-K context + deterministic ICFR/auditor/Beneish checks) is built but 0 runs. The deterministic flags alone do not separate the classes.
- BA marked all 12 dev50 T2 passages as `input_evidence_sufficient=no`. Passage-only T2 is largely underdetermined (RFC-Bench, ACL 2026, from the AFB group, makes the same point for reference-free misinformation).
- Re-scoring dev50 T3 with the BA labels (n=32, lenient): baseline 0.670, rules 0.776, graph_hierarchy 0.778, audit_graph 0.770.

## Human-reviewed data available now
- dev50: 46 usable after the BA review (T1 4, T2 10, T3 32), imported 2026-11-28.
- irvin_t1_v2: 32 T1 (15/17); irvin_t2: 30 T2 (15 misleading / 15 matched-peer controls; the controls are different issuers, so issuer identity is a cue).
- Pending with the BA: 68 issuer-disjoint T3 test cases (batch_02, plus an 18-item blind subset), and sourcing about 100-130 new items (ED/ES T3, T2 pairs, T1).
- No inter-annotator kappa yet. Task 3 inputs have extraction defects (25-35% end mid-sentence, about 10% carry web residue), which must be fixed before freezing.

## Related work to position against (verified)
Amin & Assenmacher FinNLP 2025; EDINET-Bench ICLR 2026; AuditAgent/FinFraud-Real ICAIF 2025; Waffo Dzuyo et al. FinLLM@IJCAI 2026 (a company-isolated split drops AUC from 0.96 to 0.74); VERA-8B (2608.28402, excludes AAER/post-enforcement text); Efe et al. 2611.01123 (matched controls; the LLM recovers the ticker in 66% of masked transcripts); RFC-Bench ACL 2026; FinDVer EMNLP 2024; EvasionBench; Bean et al. NeurIPS 2025 (construct validity); Opitz & Burst (macro-F1); Card et al. EMNLP 2020 (power); partial-input baselines (Gururangan, Poliak, Schuster); CoVe; Huang et al. ICLR 2024 (LLMs cannot self-correct); Logic-LM; Golchin & Surdeanu; Lopez-Lira et al.; Gao et al. lookahead propensity.

## Pivot history (do not re-propose what failed)
Synthetic IntelliAudit -> PreState (account-level localization; no LLM beat the label prior; human labels never done) -> AFB reconstruction -> facts (no effect) -> procedure (threshold shift) -> concepts (no gain) -> TNS-AuditGraph (ties rules) -> doc track (not run). Lesson from the history: human labelling hours, not code, were the critical path. Prestate-bench has reusable pieces: risk-controlled abstention calibration (Learn-then-Test/CRC), memorization probe, de-identification, company-clustered bootstrap, XBRL original-vs-restated diff.
