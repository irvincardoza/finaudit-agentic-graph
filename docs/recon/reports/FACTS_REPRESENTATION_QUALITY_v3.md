# Structured-facts representation quality (offline, label-free)

Method `structured_facts_v2` · lexicon sha256 `1ddc65d0d0ef1ced…` · extra inference calls for the method: **0** (deterministic regex/arithmetic only; extraction is CPU time, not model tokens).

Three things are kept apart: **representation quality** (this file: does the representation faithfully carry the visible evidence?), **answer quality** (model accuracy: only after an approved run) and **additional compute** (prompt tokens below; no extra calls). A good score here says nothing about whether the answers improve.

| example | task | sentences | numeric tokens in source | recovered | missed | spans verify | lossless text | label ids present | chars baseline prompt | chars facts prompt | est. prompt tokens baseline / facts / control | unstated flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bbsi_aaer3977_t1 | task1 | 4 | 11 | 11 | - | yes | yes | NONE | 2,089 | 6,400 | 522 / 1600 / 680 | 1 |
| bbsi_aaer3977_t3 | task3 | 3 | 4 | 4 | - | yes | yes | NONE | 2,936 | 4,976 | 734 / 1244 / 839 | 1 |
| cmp_aaer4340_t3 | task3 | 7 | 4 | 4 | - | yes | yes | NONE | 2,717 | 5,207 | 679 / 1301 / 837 | 1 |
| elan_aaer4537_t3 | task3 | 8 | 0 | 0 | - | yes | yes | NONE | 3,407 | 6,717 | 851 / 1679 / 1025 | 1 |
| hcsg_aaer4244_t3 | task3 | 7 | 0 | 0 | - | yes | yes | NONE | 3,505 | 6,467 | 876 / 1616 / 1038 | 1 |
| khc_aaer4248_t3 | task3 | 6 | 2 | 2 | - | yes | yes | NONE | 3,453 | 6,113 | 863 / 1528 / 1010 | 0 |
| mat_aaer4355_t1 | task1 | 2 | 5 | 5 | - | yes | yes | NONE | 1,665 | 4,164 | 416 / 1041 / 501 | 1 |
| mat_aaer4355_t2 | task2 | 9 | 3 | 3 | - | yes | yes | NONE | 1,974 | 3,542 | 493 / 885 / 679 | 0 |
| mat_aaer4355_t3 | task3 | 2 | 5 | 5 | - | yes | yes | NONE | 2,527 | 4,175 | 631 / 1043 / 727 | 1 |
| rol_aaer4294_t2 | task2 | 5 | 11 | 11 | - | yes | yes | NONE | 1,136 | 3,805 | 284 / 951 / 415 | 0 |
| rol_aaer4294_t3 | task3 | 5 | 0 | 0 | - | yes | yes | NONE | 3,136 | 6,074 | 784 / 1518 / 919 | 1 |
| sncr_aaer4302_t1 | task1 | 6 | 10 | 10 | - | yes | yes | NONE | 1,700 | 5,276 | 425 / 1319 / 576 | 1 |
| sncr_aaer4302_t2 | task2 | 6 | 10 | 10 | - | yes | yes | NONE | 1,164 | 3,837 | 291 / 959 / 435 | 0 |
| sncr_aaer4302_t3 | task3 | 4 | 4 | 4 | - | yes | yes | NONE | 3,223 | 5,739 | 805 / 1434 / 927 | 1 |
| ups_aaer4542_t3 | task3 | 12 | 5 | 5 | - | yes | yes | NONE | 4,045 | 7,337 | 1011 / 1834 / 1240 | 1 |

All representation checks pass for every example: **True**.

Heuristic prompt tokens summed over 15 examples (chars/4, not a tokenizer): baseline 9,665; structured facts 19,952 (x2.06); format control 11,848 (x1.23).

Limits (honest): the cue lexicons are generic and crude, written after the draft examples were seen; sentence splitting is regex-based; the `unstated` flags are absence checks, not understanding; the representation can still contain the information needed to see through a misleading passage only if the passage itself does. Numbers are matched per sentence, so a figure split across a table row can be missed (recall is reported, not assumed).
