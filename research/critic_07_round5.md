# Critic, Chapter 7, round 5

Chapter: `docs/07_cpus_npus_and_the_edge.md`. Date: 2026-12-04. Checked against `research/QUALITY_RUBRIC.md` (30 items), WRITING_PLAN 0.1, 1, 1.1 and brief 2.1 (Chapter 7), `docs/CHAPTER_AUTHORING_GUIDE.md`. Read first: `critic_07_round4.md`, `factcheck_07_round4.md`, `revision_07_round4.md`, `editor_07.md`; each round-4 objection was re-tested against the text, not the log. I did not re-open live sources (the round-4 fact-check did, and the revision changed no figure after it except the items it lists). `bookengine` was not run; I diffed the 72 cited source numbers against the 72 Sources entries by script (equal; no uncited source, no missing entry) and found no em-dash.

## A. Status of the round-4 objections

| R4 | Status | Test against the text |
|---|---|---|
| 1 Grade rule | Mostly resolved; one residue (S1 below) | The "Grade rule" paragraph now uses the plan's definitions (E1 independent measurement under a published method; E2 standard or peer-reviewed paper; E4 vendor-reported, including a vendor's benchmark of its own product). "E1, on Intel's software" is gone; Supermicro, Dell, Cisco, B300 x1 and x8, MI355X, Intel CPU and B70 are E4; the H200 "rdi" row is E1 with its limits (unaudited, class rdi, one GPU of four, not obtainable); GB10, RTX PRO, Atlas and Thor rows E4 in W5; papers E2 if peer-reviewed, E1 for preprints of independent measurements, Meng not graded; Table 7.3 lead-in points to the rule; Answer, Proposition 2, Table 7.1 caption and Summary agree (E4 Intel, E1 H200, headline ratio E5 comparing E4 with E1 and E4 rows). The rule is stated once and applied to every row in Table 7.1 and W5. Residue: the H200 row's independence (S1). |
| 2 Batch-1 bound | Resolved | Answer, Proposition 3, the TOPS section and the Summary state 0.6 to 1.2 per cent "on a 45 TOPS NPU with 135 GB/s" and give about 0.05 per cent for the Thor T5000 at 4 bits. Recomputed: 2,070e12 / 273e9 = 7,582 operations per byte; 4 / 7,582 = 0.0528 per cent (0.105 per cent on 1,035 dense). The text says "about 7,580", "about 0.05", "0.1 per cent of the dense": correct. |
| 3 Figure 7.1 caption | Resolved | Caption read against `diagram_07_edge_or_datacentre.mmd`: B/Q fail leads to N; N yes to E (edge or on-site), no to C (near-data or cascade); pass both leads to D (duty: E), then F (budget missed: E), then G (pool: C; cannot: H edge or small server). Each sentence of the caption follows a path; "only" is gone. |
| 4 2 August 2028 label | Resolved | "*expected* to apply by 2 August 2028 ... a decided text"; every future date in the legal section now carries a label (checked: Article 113(c) dates, Machinery 14 January 2027, delegated acts, CRA 11 December 2027, R-Car 2H 2027, MDR high-risk date, five-year support clause). |
| N1 to N3 | Resolved | "a fifth to two fifths of the bound" (0.252 / 1.20 = 21 per cent; 0.252 / 0.60 = 42 per cent); "84 to 87 ... 88 to 90"; "page metadata updated 9 July 2026". |
| Cosmetic 5 to 10 | Resolved or recorded | Dangling sentence removed; Answer states FP8 and FP4 against INT8; AMX sentence added (source 709, "whether the rows used them was not read"); Cai et al. updated to PACMMAL 10(3), Article 67, December 2026, grade E2; process record in `open_issues_07.md` says Chapter 2 must adopt the plan's definitions. |

## B. Source 685

`research/bibliography_06.md` line 64: "[Source [685]:] MLCommons (2026). *MLCommons Sets Participation Record with New MLPerf Inference v6.1 Benchmark Results.* MLCommons, 16 September 2026", address `https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/`. That is the MLCommons v6.1 results post. The chapter cites it once, for the publication date "16 September 2026" (Answer in brief and the Machinery-free MLPerf paragraph), and lists it as Sources entry 1 with the same title, date and number; the label `([685, MLCommons, 2026](29_references.md#source-685))` and the anchor are well-formed. It is absent from `bibliography_07.md`, correctly, since Chapter 6 owns it and integration resolves it (a second entry would duplicate an address). The use is consistent: a date from the post, the file itself cited as 713. COSMETIC only: Chapter 6's Sources list describes the same entry as "MLPerf Inference v6.1 results" (line 346), not the entry's own title; that is Chapter 6's wording, to be aligned by the integrators.

## C. Recomputation (done by me)

| Statement | Inputs | Result | Agrees |
|---|---|---|---|
| 211 ceiling | 12 x 8,800 x 8 = 844.8 GB/s per socket; x 2 = 1,689.6; / 8 GB | 211.2 tokens/s | yes |
| Intel multiples | 1,139.51 / 211.2; 1,916.74 / 211.2 | 5.395; 9.075 | yes (5.4, 9.1) |
| Headline shares | 1,139.51 / 7,376.60; 1,916.74 / 7,796.59; 1,139.51 / 20,420; 1,916.74 / 21,266 | 15.45; 24.58; 5.58; 9.01 per cent | yes |
| Streams | 1,139.51 / 10 | 113.95 | yes |
| 45 TOPS bound | 45e12 / 135e9 = 333; 4 / 333; 2 / 333 | 1.20; 0.60 per cent | yes |
| Measured operations | 14.19 x 2 x 4e9 / 45e12 | 0.2523 per cent; 21 and 42 per cent of the bounds | yes |
| Thor bound | 2,070e12 / 273e9; 4 / that; on 1,035 dense | 7,582; 0.0528 per cent; 0.105 per cent | yes (0.05, 0.1) |
| Thor query | 13.5 / 273; 1,466 / 49.45 | 49.5 ms; 29.6 passes | yes |
| Thor T5000 decode ceiling | 273 / 4 | 68.25 tokens/s | yes |
| Grace, Vera | 512 / 16,000; 1,200 / 512 | 1/31; 2.34 | yes |
| Worked example | 2.25 GB, 60 tokens/s, 23.65 and 13.6 per cent; 4.0 GB, 33.75, 42.0 and 24.2 per cent | as stated | yes |
| Table 7.4, YAML | 428 Mbit at 0.1, 1, 10 Gbit; 4.9 ms and 0.49 ms; 3.0 <= 8.0; 0.0672 s; 0.433 s | as stated; ratios 873, 87, 8.7 shown "about 870, 87, 9" | yes |
| Supermicro vs Intel | 1,101.19 / 1,139.51; 1,833.97 / 1,916.74 | 96.6; 95.7 per cent ("within about 4 per cent") | yes |

No arithmetic objection stands.

## D. Objections

### Substantive

**S1. Items 25, 23. SUBSTANTIVE (one clause). The H200 row is graded E1 as an "independent individual's measurement", but independence of the submitter is not established anywhere, and the chapter applies the opposite test to the Atlas rows.**
Location: Table 7.1 H200 row (E1); Grade rule paragraph ("an independent individual's measurement under the benchmark's published rules"); Answer in brief, Proposition 2 and Summary ("an individual's unaudited measurement (E1)").
Problem: E1 in the plan is "a measurement by a party independent of the vendor". The ledger (7R-11) records only "submitted by an individual (Naeem Khoshnevis)", availability rdi, fp8 static per-tensor post-training quantisation with ModelOpt (NVIDIA's own tool), one GPU of a four-GPU node. No affiliation was read, and the fact-check (B4) found even the meaning of "rdi" for a closed row unconfirmed. For the Atlas rows the chapter writes "E4 as independence is not shown"; for the B300 and MI355X rows E4 because "the ledger shows no submitter to be otherwise". The same test applied to the H200 row gives "independence not shown", not E1. Every headline ratio (15 and 25 per cent) rests on this row, and Proposition 2 and the Summary state E1 without the proviso. This is a grade stated higher than the ledger supports.
Resolve (one clause in each of four places): either grade the H200 row E4 on the chapter's own test, or keep E1 and add "provisional: the submitter's affiliation with NVIDIA was not established" to the Table 7.1 caption and the Grade rule, and in Answer, Proposition 2 and Summary write "an individual's unaudited measurement (E1, independence not established)". Then the headline ratio is stated as E5 over rows that are E4 and E4 or provisional E1, and no sentence claims independence that no source shows. Record the choice in ledger 7R-23 and `open_issues_07.md`.

### Cosmetic

**C1. Item 29 and 4. COSMETIC. Answer in brief.** Says "Intel's row and the B300 row are vendor submissions (E4)". For the B300 row (VibeHPC) the chapter's own rule says only that no ledger entry shows it otherwise. Write "graded E4 on the grade rule below".

**C2. Item 30. COSMETIC. Figure 7.1 node N.** A load that fails memory fit or quality and has a duty ends at "Edge or on-site, fleet duty"; for a load that does not fit a device, "on-site" can only mean an on-site server, which the label merges with the device. One word in the node ("Edge or on-site server") would remove the reading; caption wording already says "edge or on-site".

**C3. Item 24. COSMETIC. "the NPU needed 0.32 J".** Mild; "used" or "took" avoids a needs-language reading.

**C4. Item 28. COSMETIC. Length.** About 6,400 words of prose (inside the plan's 4,500 to 7,000, above the Guide's 5,500); the Answer in brief is about 230 words. No cut is required by the plan.

**C5. Item 29. COSMETIC. Editor's residue.** Rhetorical-sounding questions in the deployer paragraph (editor item 1) and bare source numbers in Table 7.3 against two full labels (editor item 2) are left; neither changes a claim.

**C6. Item 11. COSMETIC. Source 685 label.** See B: Chapter 6's list wording differs from the entry's own title; for the integrators.

## E. What passes

Research question and answer in brief (items 1, 5); seven propositions each supported (2); counter-position at its best with energy leg conceded against a batched server (3); limits carried into the tables (4); evidence grades named and applied by one rule except S1 (9, 25); dates and as-of (11); sources: 72 entries equal 72 citations, 685 consistent, no invented source (12, 13); no earlier-volume stand-in for outside facts and no later-volume reference (14); future statements labelled (16); book's own conclusions confined to labelled readings and the Summary (17); legal statements attributed to instrument and article, Article 2(2) text matches the consolidated text quoted in the fact-check, framed as reading and not advice (18); no defensive-security issue (19); red-thread concepts and T-tests named in the opening and judged in the Summary (20, 21); terms consistent (23); arithmetic reproducible (26); structure per the Guide, Europe-first, Nordvik and Hansa consistent and marked illustrative (27); diagram within readability limits (30).

## Counts

Total 7: 1 SUBSTANTIVE (S1) and 6 COSMETIC (C1 to C6). Round-4 substantive objections: 4 of 4 resolved or reduced to S1 (objection 1 residue). Round-4 cosmetic 5 to 10: resolved.

## Verdict

**CANNOT CLOSE.** One substantive objection remains (S1, rubric 25: an E1 grade for a row whose independence the ledger does not show, while the Atlas rows are graded E4 for exactly that reason; the headline ratio rests on it). It is a one-clause correction in four places and a ledger entry, needs no new research and no new number, and cannot change any other finding, so round 6 (the last permitted) should close the chapter once it is applied and the fact-check confirms the changed cells. Everything else asked for passes: the round-4 grade rule, the per-part batch-1 bound (0.6 to 1.2 per cent for the 45 TOPS part, 0.05 per cent for Thor), the Figure 7.1 caption and the *expected* label are resolved in the text; 211, 5.4 and 9.1, 0.0528 per cent, 21 and 42 per cent and the other derived numbers recompute; source 685 is the MLCommons v6.1 results post and is used consistently.
