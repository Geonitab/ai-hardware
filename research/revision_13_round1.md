# Revision log, Chapter 13 (Training hardware), round 1

Date: 2026-12-04. Reports resolved: `critic_13_round1.md` (27 objections, 19 substantive), `itarch_13_round1.md` (25 findings), `factcheck_13_round1.md` (5 mismatches, 7 unverifiable, notes). Outcome: F = fixed, S = softened, R = removed, D = disputed in part (reason given), P = pointer only.

Length: prose about 7,000 words including citation text (6,770 without), from 7,283 (6,994) before, after adding the new material; counted outside tables, code, headings and Sources. Checks in a throwaway copy: `format_citations --check` 0 problems, `audit_references` no chapter-13 problem, `check_doc_numbering` passes, `fetch_eu_law check` ok, `bookengine test -q` 262 passed, 3 failed (the clarity and LaTeX failures of other chapters' stubs; none concerns Chapter 13), YAML parses, the chapter Python block runs (29 lines).

## Critic objections

| # | Resolution |
|---|---|
| 1 "largest European machine", "weeks" | F. Both removed. The Answer and Summary say "about 12 days of all of JUPITER Booster under assumptions no allocation grants"; the body names the system as the highest-ranked European system on the November 2026 TOP500 (No. 5) and states one job, MFU 0.4 (not evidenced for GH200 at scale), no failures, dense BF16 peak. No Eni/Alps comparison row added, since "largest" is no longer used. |
| 2 AMD v6.0 selection effect | F. v6.0 gap (5.6% to 8.7%) and v6.1 rows (MI355X 72.94 to 78.34 inside B300 69.68 to 78.25; GB300 52.40 to 63.68 and Rubin 36.24 to 38.22 still faster; 128x MI355X 14.07 min) verified from the dashboard records and logged. Absence of AMD in 405B and DeepSeek-V3 stated as not evidence of a gap. T1 stays open with reasons. |
| 3 T0 | F. Opening says "may limit"; proposition 2 now "sources do not say which layer accounts for the rest"; verdict "open" with the one narrow supported observation and the evidence that would change it, in the opening, Answer and Summary, which match. |
| 4 Energy example | F, D in part. Two pairs only (ratings against ratings 1.62; measured against nominal 1.29), direction of bias stated, GB200 side shown at 125 kW provisioned, 120 nominal, 90 limited (1392 added), 1.69 and 0.93 removed from chapter and Summary, anchor labelled E1 for its own run and E5 as applied. Disputed: "both at node maximum" cannot be done, because the ledger has no GB200 node-level rating; the chapter says so. |
| 5 Counter-position | F. Restated per served token with the Google, Meta, NVIDIA and Amazon, Chinchilla evidence; dependence on definition, unit and year; Epoch evidence kept as E5 for one lab and year; scope: holds for organisations that do not release models, mixed for developers, "not measured for recent frontier models". Conclusion 6 rewritten, no inverted burden. Disputed: the "strongest recent evidence in the ledger" is the Epoch OpenAI 2024 estimate and the 2026 final-run shares; the Epoch 2025 and IEA splits could not be opened (open issue 1). |
| 6 T3 and Summary datasheet clause | F. Datasheet date removed; T3 "no evidence either way", falsifier applied, one observation (Berzelius A100 installed 2021 still in service, 1385). |
| 7 Proposition 8 | F. BLOOM on Jean Zay (about 6.1e23 upper side, 4.9e23 at MFU 0.4; 1,082,990 GPU-hours) and GPT-SW3 on Berzelius (no FLOP); "mid-size" defined as 10^22 to 10^24; "only by exception" removed; what is not known said; "no allocation reaches 10^25" restricted to MareNostrum 5 ACC's largest stated allocation in BF16 (FP8 peak 1.3e25 also given). |
| 8 Legal item 5 | F. Rewritten: 10^23 is not a duty threshold; Article 53 duties attach to providers; 10^25 presumption, 52(1), 52(2), 53(2) (verified with fetch_eu_law); Union law as of 4 December 2026; Chapter 22 owns duties. Guidelines paragraphs 127 to 130 and footnote 14 read live: dense, total parameters, no sparse treatment; both readings shown (3.29e24, 5.96e25) in text, guide step 2, appendix script. |
| 9 Repetition and length | F. Chapter 22 material cut to one sentence each (Model Documentation Form, Article 78 route, status paragraph, Executive Order shortened), eight-step guide to five, per-family formulas and ZeRO detail trimmed, Epoch facility table pointed to Chapter 16, training ledger numbers moved to a pre-view in Appendix A.13.3 with a pointer to Chapter 15. |
| 10 Future labels | F. Gigafactory timetable *expected* (programme statement, not decided); MFF funding *speculation*; 4 to 16 GW *speculation* with Epoch and EPRI named and basis stated; "inference is likely to dominate" replaced by present-tense finding. |
| 11 E1 and independence | F. Stated once (opening scope paragraph and MLPerf section): E1 means audited under a published method, run by the submitter; neither MLPerf nor TOP500 meets T1's independence. Disputed: the lead asked for "TOP500 is operator-submitted and validated"; "validated" is not documented in the sources read, so the chapter says operator-submitted only (open issue 8). |
| 12 "only audited comparison" | F. "The audited comparison this chapter found"; search scope (MLPerf Training only) stated. |
| 13 38% to 57% | F. 38% to 56% MFU; HFU separate; throughput share and derived values marked in the table. |
| 14 Checkpoint | F. Proposition 3 and item 3 restated at about 30 seconds (E5, assumptions), host-memory writes, ask for first-stage write time and drain rate; Young/Daly source status stated; exact model added. |
| 15 Grid | F. 16,384 GPUs at 1.275 kW is 20.9 MW (E5); no source measures a load profile; Epoch table limited to IT power excluding cooling. |
| 16 Software confound | F. Said at first use; silicon-only ratio 1.54 if the same software factor applied (range about 1.5 to 2.2, E5). Disputed: the critic's lower end of 1.7 is not reproduced by the arithmetic. |
| 17 Epoch count | F. Filter in Appendix A.13.6 and ledger; counts 25, 26, 28 and 4 at 10^26. |
| 18 Figure | F in text, figure unchanged. Counter-note on DeepSeek-V3 and a softened sentence; caption says Expert is drawn at its preferred place. Redraw requested (Expert on both fabrics, add edge `O --> E`). |
| 19 Terms | F. Run and benchmark result defined; "peak power rating", "rated peak power", "power capacity", "compute" replace the ambiguous "capacity"; "trained token" is the W1 reading, owned by Chapter 15. |
| 20 First person and residue | F. All removed, replaced by source-state statements. |
| 21 Appendix pointers | F. Chapter points to A.13.1 to A.13.6; the sections are in `research/appendix_a_13.md` for the integrators (the real appendix has none yet). |
| 22 Datasheet host | S. 1388 labelled a reseller's copy; no NVIDIA-hosted H100 datasheet was verified (conclusions use 989 from the Commission). |
| 23 Usage modes | F. "No direct demand; provider's training priced into usage"; 59 H100-hours of compute planned as 64. |
| 24 Headings | F. Proposition tags removed from headings; antecedents named. |
| 25 Series cross-reference | F. *AI Export Control* Chapter 4 for compute elsewhere; Chapter 8 named only as the volume's question on remote access. |
| 26 AMD and TPU rows | D. No AMD or TPU datasheet is in the ledger, so no row can be added; the chapter says it omits them and why. |
| 27 Counter-position and Gigafactories in Answer and Summary | F. Added to both. |

## IT-architect findings

1 F (bubble 19.0% and 5.5%, appendix function fixed). 2 F (expert note). 3 F (ZeRO stages, units, ZeRO-1 for DeepSeek-V3). 4 F (Ulysses design labelled). 5 F (56%, HFU separate). 6 F (both readings; guidelines read). 7 F (x 3,600). 8 F (4.13 x 10^5). 9 F (Llama 3 percentages of 989, 34.6% run average). 10 F (no headroom). 11 F (BF16 qualifier, FP8 figure). 12 F (months to years; Arrhenius 191 days). 13 F (exact model, table). 14 F (E5 labels). 15 F (ceilings, 125 kW, 90 kW). 16 F (PUE basis, 20 to 24 GWh). 17 F in the appendix (boundary beside each joule figure, AC basis), S in the chapter. 18 F (summary range). 19 F (IT power excluding cooling; boundary not stated for 100 MW and 4 to 16 GW). 20 F ("assumed DGX H100-class"). 21 F (v5.1 row in A.13.3). 22 F (record header). 23 F (59 and 64, denominator, allocation wording: `local_or_fast_lane`; the YAML comment 0.08). 24 F (datasheet clause removed). 25 F (0.55%).

## Fact-check

Mismatches: 1 F (56%). 2 F (5.6 cited to 1337). 3 F (Regulation 2026/150 wording read via `fetch_eu_law get 32026R0150 --article 3`). 4 F (Berzelius ranks 277, 316, 362). 5 F (cited to 1376 and dated). Unverifiable: submitter claim labelled the book's reading; HPL FP64 labelled the book's statement and "voluntary" replaced; absence claims kept as "none was found"; the Epoch many-workloads sentence removed; export-control wording replaced (Chapter 4, no assertion of law). Notes: 12-month page limit stated; 343 and 328 basis stated; Epoch all-models 28 stated; Llama 3 header "BF16 MFU"; Daedalus mentioned; Playground terms dropped; gigafactory deadlines kept as stated by the call page.

## New sources and corrections to the record

Added 1392 (NVIDIA MaxLPS blog, 24 August 2026) and 1393 (KAW, 11 June 2024); removed the uncited duplicates 1341, 1345, 1347, 1354; labels normalised in `bibliography_13.md`; 1352 and 1355 no longer cited. Ledger: dated correction section appended to `claims_13.md`; `glossary_13.md`, `tools_13.md`, `appendix_a_13.md`, `open_issues_13.md` updated.
