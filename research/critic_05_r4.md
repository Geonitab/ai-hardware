# Critic report, Chapter 5 (TPUs and custom asics), round 4 (final verification)

Date: 2026-12-04. File reviewed: `docs/05_tpus_and_custom_asics.md` at HEAD 9260120 (working tree clean; the chapter was not edited). Read: `critic_05_r3.md`, `critic_05_r3_response.md`, `factcheck_05_r3.md`, `editor_05.md`, the chapter in full, the figure (`.mmd` and PNG), `appendix_a_05.md`, the ledger and alias notes. `docs/29_references.md` was not touched (it holds no entry 553 to 560; `integrate_refs.py --check` reports 183 new entries, 0 problems; the 182 added by the earlier accidental run are no longer in the file, so R4-7 is resolved). `bookengine` is not installed here; `bookengine test`, `fetch_eu_law`, `audit_references` were not run.

Inputs re-read this round: the AWS price files (version 20261203190139) for us-east-2, eu-north-1, eu-west-1 and eu-central-1 (inf2.48xlarge, p4d.24xlarge, g5.48xlarge, p5.48xlarge, trn types); the Google Cloud TPU pricing page (v5e, v5p, Trillium, Ironwood rows); the AWS Capacity Blocks page; the AWS DL2q announcement (source 560). The Appendix A script was run on the chapter's YAML (identical to the saved YAML) and its output agrees with Table 5.7.

## (a) Round 3 objections and fact-check items

| Item | Status | Note |
|---|---|---|
| r3 obj 1 (Proposition 7 baseline) | Resolved in the body and Table 5.9 verdict; two wording slips remain (objection 2 below) | Baseline set and rule stated; excesses recomputed (below) |
| r3 obj 2 (purchase-model factor) | Resolved | 1.0 to 2.4 stated in the arithmetic paragraph, Proposition 3 and the Summary; restricted to the two parts with a large discount |
| r3 obj 3 (Qualcomm, Anthropic) | Qualcomm resolved except naming (minor 2); Anthropic only partly (objection 1 below) | |
| Minor 1 to 9 | Resolved | "about six times (6.4)", "Not shown, and not testable", "Comparisons are made only within a block", Proposition 2 falsifier reworded, 20% stated as arbitrary with its reason, T5 "risk not measured here", per-die sentence present |
| R1 (192 GB) | Resolved | Line 186 names 192 GB as the Blackwell column and 288 GB as Blackwell Ultra; 342 against 320 recomputed |
| R2 (Trainium3 GiB) | Resolved | 154.6 GB and 273 in both Trainium3 rows, YAML and Appendix; unit conflict stated; Table 5.3 shows "144 GB as AWS prints it (Neuron: 144 GiB)" |
| R3 (2,307 on the docs page only) | Resolved | Line 54 |
| R4 (v5p FP8 459) | Resolved | Table 5.1 v5p row |
| R5 (Huawei) | Resolved | 950DT capacity and bandwidth only for the DT; 950PR capacity "not stated"; the 950DT *expected* label states that its basis is the book's reading of two keynotes |
| R6 (140 kW) | Resolved | Only 160 kW remains |
| R7 (313) | Resolved | Line 67 |
| R8 (die wording) | Resolved | "two compute dies per chip ... against one logical core (MegaCore)" |
| R9 (provisional notes) | Resolved in `bibliography_05.md`; two stale notes remain (minor 6) | |

## (b) Recomputation

All of these agree with the chapter unless stated.

- **Europe premiums** (us-east-2 against the three EU files; prices USD per hour): inf2.48xlarge 12.98127, 14.27939, 16.22658, 19.4719, so +10.0%, +25.0%, +50.0%. p4d.24xlarge 21.95764, 23.71569 (Stockholm), 23.71569 (Ireland), 27.43298: +8.0%, +8.0%, +24.9%. g5.48xlarge 16.288, 17.27564, 18.18233, 20.3681: +6.1%, +11.6%, +25.0%. p5.48xlarge 55.04, 58.8928 (Stockholm), not listed (Ireland), 68.80: +7.0%, +25.0%. Hansa figures (19.47 against 12.98; 68.80 against 55.04; 50% and 25%) hold.
- **Excess of Inf2 over the baseline** (points): Stockholm 2.0 (p4d), 3.9 (g5), 3.0 (p5); Ireland 17.0 (p4d), 13.4 (g5); Frankfurt 25.1, 24.9, 25.0. The chapter's "2 to 4", "13 to 17" and "25" hold; so does "more than 10 points in two of three regions". The widest spread among GPU families in one region is 3.6 points (Ireland, p4d against g5), which the chapter rounds to 4.
- **Trainium in the price files:** no trn or inf type in eu-north-1, eu-west-1, eu-central-1 beyond inf2 (no trn type at all). trn2.48xlarge has no priced standard row in us-east-2; trn3.48xlarge 171.928; trn3.3xlarge 10.7455.
- **Google:** Ironwood us-central1 12.00 and 5.40 (3-year), europe-west2 London 13.20 and 5.94 (+10%); Trillium us-east1 2.70, europe-west4 Amsterdam 2.97 (+10%); v5e us-central1 1.20, europe-west1 Belgium 1.32132 (+10.1%), europe-west4 Netherlands 1.56 (+30%); v5p us-east5 and us-east1 4.20, no European row. All hold.
- **GB/s per list dollar-hour:** 682.5, 658.3, 606.7, 615.0, 1,366.7, 486.9, 561.7, 456.0, 561.1, 563.1, 1,297.5, 1,096.2 (table rounds correctly); spread 12.5%.
- **Purchase-model factors:** Ironwood 1,366.7 / 615.0 = 2.22; Trainium3 1,096.2 / 456.0 = 2.40; H100 Capacity Block 561.1 / 486.9 = 1.15 (fee 5.970 / 6.88, 13.2% lower); B200 563.1 / 561.7 = 1.00 (14.208 / 14.2416, 0.2% lower); H100 to B200 on demand 1.154. The range 1.0 to 2.4 and "no more than the 15%" hold. The Capacity Block page confirms 47.757 (5.970), 113.666 (14.208), 35.7608 (2.235), 286.08 (4.47), and "scheduled to be updated next in January, 2027".
- **Trainium3 capacity:** 144 GiB = 154.62 GB; (154.62 - 8) / 0.536871 = 273.1, so 273 (253 on 144 GB decimal, not used). Trainium2 96 GiB = 103.08 GB, 177. Other counts: 17, 175, 49 (47 on 31.25 GiB), 369, 134, 320 (342 on 192 GB).
- **FLOP per byte:** 1,000 / (7,380 / 2,307) = 312.6 (313); half reading 156.3 (156); H100 295.2 (295). Table 5.2 rows (all six, both readings, per-die bandwidth 1.33) recomputed and hold.
- **Broadcom and NVIDIA:** 16.7 - 16.7/3.21 = 11.50; 107.6 - 107.6/2.10 = 56.36; ratio 4.9; 0.204; 107.6 / 16.7 = 6.44.
- **Qualcomm DL2q (source 560):** the AWS page, posted 15 November 2023, announces "general availability" of DL2q instances "powered by Qualcomm AI 100 Standard accelerators", "the first to feature Qualcomm's AI technology in the public cloud", eight accelerators and 128 GiB total, one size (dl2q.24xlarge) in US West (Oregon) and Europe (Frankfurt). The date, regions and "general availability" hold. The page does not say "Cloud AI 100" or "card-class" (minor 2). The type dl2q.24xlarge is still present in the eu-central-1 price file.

## (c) Agreement of the Answer in brief, Summary, Table 5.9 and the figure

The Answer in brief, Table 5.9 verdicts and the figure agree on: the two thresholds of "taking work"; "not shown, not testable"; the MLPerf finding (one TPU entry in v5.0, none after, none for Trainium, Maia, MTIA); the 1.0 to 2.4 range (Summary and Table 5.9); the 6.4 and 4.9 and 0.204 figures; Trainium2 and Trainium3 Capacity Blocks not listed in Europe. The figure (ten boxes, labels within 7 words and 45 characters, in-house route reaches the programme box) matches its comment and caption and contradicts nothing in the text. Disagreements: objection 2 below (Table 5.9 row 7 headline and the Summary).

## (d) Length

6,898 words of prose by `/tmp/claude-0/s/272328556979/scratchpad/wc5.py` (tables, code, HTML comments, citations, images and `## Sources` excluded; headings kept), which equals the editor's count. At most 7,000: met, margin 102. Engine count not run. Em-dashes and en-dashes in the file: 0. All 94 distinct cited numbers exist in the bibliographies, label and anchor agree, and every cited number appears in the Sources list.

## (e) Unlabelled future statements and grade slips

No grade slip found (E1 for InferenceX throughput matches Chapter 4's definition; E5 on derived rows; E2 for Horowitz and Hennessy and Patterson). Two unlabelled forward statements, minor 3 below.

## Substantive objections

**1. The *expected* label for Anthropic's capacity does not meet the rule the chapter states, while the same rule denies Qualcomm.**
Location: "Labels for the forward statements" paragraph (Anthropic: "basis TPU and Trainium capacity of the same kind already in service, Project Rainier among it"); the rule at the head of "Announced, not available" ("a delivered predecessor of the same class and scale"); Table 5.5 Qualcomm row.
Severity: substantive, small (wording or label). Rubric 8, 16; the same fault as r3 objection 3.
Problem: the rule requires a predecessor "of the same class and scale". Qualcomm is held to scale (a card-class instance is not a predecessor of a rack-scale product). Anthropic's basis is "of the same kind", and the chapter itself says Rainier ("nearly half a million Trainium2 chips") comes "without a power figure" and that "deployment at that scale is not" shown. Gigawatt-scale from 2027 therefore has no predecessor of the same scale on the chapter's own record.
Fix: either state the gap in the basis ("same kind, scale not shown: Rainier has a chip count and no power figure; the multi-gigawatt part from 2027 rests on the announced agreements alone") and say that the rule's "or contracted" arm carries the label, or relabel the 2027 multi-gigawatt part *speculation* and keep *expected* for "well over a gigawatt in 2026". State in the rule which arm (contracted, or predecessor and milestone) suffices.

**2. Proposition 7's headline and the Summary misstate the chapter's own numbers.**
Location: Table 5.9 row 7, first cell ("AWS's Inf2 carries a larger regional premium than same-era GPU instances in two of three regions"); Summary, last paragraph ("for AWS's Inf2 exceed it in two of three regions", where "it" is "the GPU range").
Severity: substantive, small (wording). Rubric 4, 23.
Problem: Inf2 is above every GPU premium in all three regions (by 2 to 4 points in Stockholm, per the verdict cell and the Europe section), so "larger ... in two of three" is false; the true statement is "by more than 10 points in two of three". In the Summary, "it" is the GPU range of 6% to 25% stated in the Answer in brief; Inf2's 10% and 25% in Stockholm and Ireland lie inside that pooled range, and only Frankfurt (50%) is above it. The comparison is valid only region by region, as the Answer in brief says correctly.
Fix: row 7: "AWS's Inf2 carries a regional premium more than 10 points above same-era GPU instances in two of three regions (Ireland, Frankfurt)". Summary: "and for AWS's Inf2 more than 10 points above the GPU premiums in the same region in two of three regions".

## Minor objections (do not block)

1. **"Trainium has no European price" (Europe section).** The Capacity Blocks page lists trn1.32xlarge in Europe (Stockholm) at USD 9.532 per instance (0.596 per chip). The chapter lists Trainium1 in Stockholm without a price. Write "Trainium2 and Trainium3 have no European price; Trainium1 has a Capacity Block price in Stockholm (USD 9.532 for 16 chips), outside Table 5.7".
2. **Qualcomm naming (Table 5.5).** Source 560 says "Qualcomm AI 100 Standard accelerators", eight per instance; "Cloud AI 100" and "card-class" are not on the page. Write "Qualcomm AI 100 Standard accelerators (AWS's wording), eight per dl2q.24xlarge, offered from 15 November 2023 in Oregon and Frankfurt". The rule's "same class and scale" still gives *speculation*.
3. **Two unlabelled forward statements.** Financing section: the XPV platform's "more than 20 gigawatts ... through 2028" and the tranche "for more than 1 GW" (called an enablement target, not labelled); the USD 730 billion aggregate of four companies' 2026 capex guidance (the labels paragraph names only Alphabet's guidance). Add to the labels paragraph: the 20 GW target *speculation* (target, no signed demand, no power figure) and the capex aggregate *expected* (guidance, sum of midpoints).
4. **Proposition 7 thresholds.** "The widest spread of 4 points" is 3.6 (Ireland, p4d 8.0 against g5 11.6); say "about 4 (3.6)". The two tests (10 points; more than twice the spread) read as one; state only the first (editor flag 5).
5. **Answer in brief antecedent.** "its second source, a merchant GPU" has no clear antecedent (editor flag 2). Write "the second source for these parts, a merchant GPU, is also US-designed".
6. **Stale notes in the research files.** `open_issues_05.md` R2-1 still calls 557 to 559 provisional and says 553 to 555, 557 to 560 are no longer cited; `claims_05.md` line 240 repeats "provisional"; `open_issues_05.md` R4-6 gives 6,887 words (now 6,898); R4-7 is resolved and should say so; R4-1 repeats "Cloud AI 100" (see minor 2).
7. **Purchase factor of 2.4 compares different packages.** Trainium3 on demand is a 16-chip instance (trn3.48xlarge) and the Capacity Block a 64-chip UltraServer; the price is per chip in both, but host, fabric and scale differ. One clause would say so ("per-chip fees of a 16-chip instance and a 64-chip UltraServer").

## Verdict

**Not closable as it stands, by two sentence-level corrections.** Every r3 objection and fact-check item is resolved in substance; all recomputed numbers (premiums, excesses, factors, 273 sequences, 313, 6.4 and 4.9, the Google and AWS prices, the DL2q claim) agree with the chapter; length is 6,898 words; no grade slip; no new unlabelled future statement of weight. The two remaining defects are in text written in the r3 revision (the label basis for Anthropic, and the wording of Proposition 7's headline and the Summary). Neither needs a new source or arithmetic; each is a rewrite of one or two sentences, and no length is added if minor 4 and 7 are made at the same time.

Count of substantive objections: **2**. Minor: 7.

## Factual mismatches found, with corrected wording

1. Table 5.9 row 7: "larger regional premium ... in two of three regions" should read "more than 10 points above same-era GPU instances in two of three regions (Ireland, Frankfurt)"; Inf2 is above them in all three regions.
2. Summary: "for AWS's Inf2 exceed it in two of three regions" should read "for AWS's Inf2 exceed the GPU premiums in the same region by more than 10 points in two of three regions".
3. Europe section: "Trainium has no European price" should read "Trainium2 and Trainium3 have no European price; Trainium1 has a Capacity Block price in Stockholm of USD 9.532 per 16-chip instance".
4. Table 5.5 Qualcomm: "Qualcomm's card-class Cloud AI 100" should read "Qualcomm AI 100 Standard accelerators (eight per dl2q.24xlarge)"; date and regions are correct.
5. Labels paragraph: Anthropic's basis "of the same kind" does not meet "same class and scale"; state that scale is not shown.
6. Proposition 7 falsifier: "widest spread of 4 points" should read "about 4 points (3.6)".
7. Financing section: the 20 GW through 2028 and the USD 730 billion capex aggregate need a label (suggested: *speculation* and *expected*).
