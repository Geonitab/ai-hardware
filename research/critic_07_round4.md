# Critic, Chapter 7, round 4

Chapter: `docs/07_cpus_npus_and_the_edge.md` (prose 6,395 words by the round-3 method, which I re-ran: excludes tables, code, citations and Sources; confirmed). Date: 2026-12-04. Checked against `research/QUALITY_RUBRIC.md` (30 items), WRITING_PLAN 0.1, 1, 1.1 and brief 2.1 (Chapter 7), `docs/CHAPTER_AUTHORING_GUIDE.md`. Read first: `critic_07_round3.md`, `factcheck_07_round3.md`, `revision_07_round3.md`; each round-3 objection was re-tested against the text, not the log. Also read: the ledger rows 7R-11, 7R-14, 7R-20, 7R-23, 7R-30, `open_issues_07.md` (round 3), Figure 7.1 source and PNG (viewed). I did not re-open live sources, so the restored source 787 (Android documentation) and the Guégain and Coignion life-cycle figures rest on the ledger and the round-3 critic's check; the round-4 fact-check should re-open them. `bookengine` is not installed here; I did not run the suite.

## A. Status of the 7 substantive round-3 objections

| R3 | Status | Test against the text |
|---|---|---|
| 1 Article 2(2) | Resolved | Paragraph, Table 7.2 and ledger 7R-20 now give "only Article 6(1), Article 60a and Articles 102 to 112 ... Articles 57, 58 and 59 only in so far as ..." (matches the consolidated text quoted in 7R-20). Article 6(1a) to (1c), Article 8 as amended by 2026/1744 Article 3(1) and Mobileye removal done. One unlabelled future clause remains (objection 4 below). |
| 2 Answer lacks energy limb | Resolved | Answer in brief carries no wall-power figure, the roughly 3 times batched-server result and the 0.087 to 0.32 J framework dependence; matches the Summary. |
| 3 Summary T2 | Resolved | Chung alone for time to first token; Meng for PCIe-limited offload; host CPU stated as a hypothesis in Proposition 1, host-CPU section and Summary. |
| 4 Summary T1 "partial" | Resolved | Now "open", with the reason (no cost or energy per token for any CPU row). |
| 5 counter-position | Resolved | "Google's routing" and Mode 0 rest on 787; Phi Silica removed from that claim; energy leg stated at its best, said to be unevidenced, answered with Guégain and Coignion (3 times energy; 5 to 7 times CO2e under their allocation; 84 to 90 per cent embodied carbon) and conceded against a batched server; "sunk" recast as the book's allocation choice. |
| 6 Figure 7.1 | Mostly | Residency no longer sends a load to the device; duty-bound loads that fail fit have a path (node N). R3 in the YAML matches. The caption still contradicts the figure (objection 3 below). |
| 7 "slowest GPU rows" | Resolved | "Among the GPU rows read"; 27 and 42 per cent stated as Intel's CPU row against Intel's B70 row. |

Round-3 cosmetic items 9 to 16 are resolved (Article 6(1a); MLPerf date and master-branch note; Orin, Hailo and Grace years "not established"; Article 8 added; "Reading the table" cut; reader action in the Summary; employee-representative sentence; GB10 "desktop system and a server"). Item 8 (OEM E1) was "resolved" by a change that is wrong under the plan (objection 1).

Dropped sources 708, 710, 746, 783, 792: none appears in the body or the Sources list (I diffed the 71 cited numbers against the 71 Sources entries: equal). No sentence left standing has lost its support: no GH200 offload, AMX, ASIL, Ehsani or IDC claim remains. The brief's "matrix extensions, AMX" topic is now absent (cosmetic 8). Citation labels, `source-N` anchors and Table/Figure numbering (7.1 to 7.4, Figure 7.1) are in order. No em-dashes.

## B. Objections

### Substantive

**1. Items 9, 25, 23. SUBSTANTIVE. The round-3 grade rule departs from WRITING_PLAN 0.1 and 1.1(4) and is applied unevenly.**
Location: Table 7.1 Grade column; "Grade rule" paragraph; W5 paragraph (GB10, RTX PRO, Atlas rows); Table 7.3 lead-in ("A preprint measurement ... is E2 until peer reviewed"); ledger 7R-23.
Problem, with the plan's definitions: E1 is "a measurement by a party independent of the vendor under a published method (for example an audited MLPerf result, or a measurement by a customer or university with the method stated)"; E2 is "a standard, a regulator's text, a peer-reviewed paper"; E4 is "a vendor-reported ... result, including a benchmark run by the vendor" (0.1); 1.1(4) says vendor-reported results are E4 and never carry a conclusion alone.
(a) **H200 "rdi" row graded E2 is wrong.** The row is not a standard, a regulator's text or a peer-reviewed paper, so E2 does not describe it. By the plan's definitions it is an independent party's measurement under a published method, which is E1; that it is unaudited (only Available rows are auditable), not obtainable and one GPU of a four-GPU node belongs in the limitation, not in a grade outside the scheme. The sentence "is E2, since it is published but not a system a buyer can obtain" gives E2 a meaning the plan does not.
(b) **OEM CPU rows graded "E1, on Intel's software" are wrong.** Supermicro, Dell and Cisco are the sellers of the systems they submit; a benchmark a vendor runs on its own product is E4 (1.1(4)), and the chapter itself says these rows show "reproducibility and not independence" from Intel's software. "E1, on Intel's software" is a hybrid grade that is not in the E1 to E5 scheme (Chapter 2 is the home of the grades). The rule's own words, "independent of the silicon vendor", narrow the plan's "independent of the vendor".
(c) **The conditional is applied to CPU rows only.** The B300 rows run NVIDIA's stack, the MI355X row AMD's, the GB10 and Thor rows NVIDIA's; they carry the same dependence on the silicon vendor's software and are graded plain E1. The Atlas rows (DGX Spark, Strix Halo) were run on Atlas_Inference's own software with speculative decoding, so the submitter is the vendor of the software measured; E1 "independent of the silicon vendors" does not follow. The ledger (7R-30) says only that Atlas is a submitter whose company type is not in the file.
(d) **Preprints.** Line 123 grades an independent measurement preprint E2 "until peer reviewed", while an unaudited independent MLPerf row is E1 and an individual's unaudited row is E2. Under the plan a university measurement with the method stated is E1 and a peer-reviewed paper E2, so the chapter ranks Cheng and Lai, Guégain and Coignion and Li below unaudited OEM rows. The three rules cannot all stand.
(e) **Consistency across places.** The H200 grade (E2) and the OEM qualifier appear only in Table 7.1 and the rule paragraph. The Answer, Proposition 2 and the Summary give E4 for Intel's row and no grade for the comparator, so the headline ratio (E4 row against an H200 row) is not shown to mix grades at the place a reader meets it; the ratio itself is E5 and says so only in the table caption.
Grades the rows should carry on the plan's definitions:

| Row | Should be | Reason |
|---|---|---|
| Intel 2 x Xeon 6980P; Intel 4 x Arc Pro B70 | E4 | Silicon vendor's own submission (as now). |
| Supermicro, Dell, Cisco CPU-only | E4 | System seller's own submission, on the silicon vendor's software; say that three vendors produce the rows (reproducibility), which does not change the grade. |
| One H200, individual, "rdi" | E1 | Independent party, published method; limitation: not an Available class, unaudited, not obtainable, one GPU of four. |
| One B300 and eight B300 (VibeHPC), eight MI355X (MiTAC) | E4 strictly, since the submitter sells or integrates the system; E1 only if the ledger shows the submitter is not the seller of that system (not established in 7R-11) | The chapter has not shown independence; "available" is not independence. |
| Dell GB10, HPE RTX PRO rows | E4 on the same test (Dell and HPE sell the systems) | As above. |
| Atlas DGX Spark, Strix Halo (agentic) | E4 | Submitter is the vendor of the software measured. |
| Thor developer kit (NVIDIA) | E4 | As now. |

The alternative that keeps the chapter's own reading is coherent only if applied everywhere: E1 for every published row from a party other than the silicon vendor, the software dependence stated as a limitation for all rows (Intel, NVIDIA, AMD stacks alike), no "on Intel's software" in the grade cell, and the H200 row E1. I recommend the first (plan) reading. Either way the sentence "nothing in the file shows which rows were audited" means no row of Table 7.1 meets the plan's E1 example (an audited result); say so, because under the strict reading the table then holds one E1 row (the H200) and the headline compares an E4 row with E4 and E1 rows. Also change line 123 so that a preprint with a stated method and no vendor author is E1 and a peer-reviewed paper E2, or state the stricter book rule in Chapter 2 terms and apply it to the MLPerf rows too. Propagate to Answer, Proposition 2, W5, Table 7.1, Table 7.3 lead-in, Summary and ledger 7R-23.

**2. Items 25, 26, 21. SUBSTANTIVE. The batch-1 bound "0.6 to 1.2 per cent of a TOPS peak" is stated as general in the Answer, Proposition 3 and the Summary, but it is derived for one part.**
Location: Answer in brief ("At batch 1 LLM decode can use at most 0.6 to 1.2 per cent of a TOPS peak"); Proposition 3; Summary paragraph 3 ("at most 0.6 to 1.2 per cent of the rated peak usable at batch 1").
Problem: the bound is 4 (or 2) divided by operations per byte, and the body derives it for a 45 TOPS NPU on 135 GB/s (333 operations per byte), with "On these parts" in the body. It scales with the ratio of peak to bandwidth. Recomputed for the chapter's own Jetson AGX Thor T5000 row (2,070 sparse FP4 teraflops, 273 GB/s: about 7,580 operations per byte) the 4-bit bound is about 0.05 per cent, and about 0.1 per cent on the dense 1,035. The Answer, Proposition and Summary therefore state a figure that holds for one laptop-class part as if it held for a peak in general, in the three places where the reader takes the verdict.
Resolve: "on a 45 TOPS NPU with 135 GB/s, at most 0.6 to 1.2 per cent, and less where the peak per byte is higher (about 0.05 per cent for the Thor T5000 at 4 bits)", in the Answer, Proposition 3 and the Summary.

**3. Items 30, 2. SUBSTANTIVE (small). The Figure 7.1 caption states a rule the figure does not follow.**
Location: caption: "Only offline operation or a rule that data stay on site sends a load to the device".
Problem: in the figure a load with no offline or on-site duty still reaches "Edge or on-site, fleet duty" when it is outside the latency budget (node F, No) and reaches "Edge or small server" when no server can pool it (node G, No). The caption's last sentence ("Then latency, then whether a server can pool the load") half-corrects this, but "Only" is false as written, and the YAML's `decided_by` and the Nordvik sentence list latency and pooling as deciding factors. The terminal "Edge or on-site" also merges a device with an on-site server, which carry different fleet duties.
Resolve: "A duty sends a load to the device or an on-site server; so does a missed latency budget; a load that meets the budget and cannot be pooled goes to the edge or a small server", or relabel nodes so that the caption and paths agree.

**4. Item 16. SUBSTANTIVE (one clause). An unlabelled statement about the future.**
Location: Machinery paragraph, "Delegated acts adding AI requirements to Annex III are to apply by 2 August 2028 (Article 8 as amended by Regulation (EU) 2026/1744, Article 3(1))".
Problem: a future date without *expected*, *observable* or *speculation*; the table row labels it *expected*, the prose does not. Every other future statement in the legal section is labelled.
Resolve: add "(*expected*, a decided text)".

### Cosmetic

**5. Item 29. COSMETIC. Dangling sentence.** Line 109 ends "Table 7.2 gives provisions and dates;" and the paragraph breaks. Finish or delete.

**6. Item 28. COSMETIC. Length.** 6,395 words of prose: inside the plan's 4,500 to 7,000, above the Guide's 5,500. The Answer in brief is about 210 words and carries two parentheticals; a reader would manage with a shorter one.

**7. Items 9, 25. COSMETIC. Answer in brief precision.** "an 8-billion-parameter model, INT8" is Intel's precision; the comparators are fp8 and fp4 (Table 7.1). Add "against fp8 and fp4 rows under the same accuracy gate".

**8. Item 27 (brief). COSMETIC. Matrix extensions.** The brief names "matrix extensions, AMX and similar"; the AMX source was dropped and the chapter does not say why an INT8 CPU node reaches 1,139.51 tokens/s or that the mechanism was not read. Add one clause to Scope or the grade rule ("the instruction-level mechanism was not read").

**9. Item 11. COSMETIC. Cai et al. status.** The fact-check found the paper now published in Proc. ACM Meas. Anal. Comput. Syst. 10(3) (December 2026); the chapter and bibliography say "accepted at SIGMETRICS 2027 per arXiv comments". As of 4 December verify and update, or leave as recorded in `open_issues_07.md`; the E2 grade is unaffected.

**10. Items 12, 15. COSMETIC. Process record.** Revision 3 states that the fact-check's M2 asked E2 or "not graded"; the fact-check is not the plan. Record that the grade rule is a Chapter 2 decision and that Chapter 2 (a stub) must adopt the plan's E1 and E4 definitions, not the round-3 wording; update 7R-23 and open_issues when objection 1 is fixed.

## C. Recomputation (done by me)

| Statement | Inputs | Result | Agrees |
|---|---|---|---|
| Ceilings per node | 12 x 8,800 x 8 x 2 / 8 GB; 12 x 6,400 x 8 x 2 / 8 GB | 211.2; 153.6 tokens/s | yes |
| Intel multiples | 1,139.51 and 1,916.74 over 211.2 and 153.6 | 5.40, 9.08; 7.42, 12.48 | yes |
| Table 7.1 Server percentages | 1,139.51 over each Server value | 103.5; 220.8; 110.6; 27.3; 15.45; 5.58; 0.73; 0.75 | yes |
| Table 7.1 Offline percentages | 1,916.74 over each Offline value | 104.5; 156.1; 92.7; 41.5; 24.6; 9.01; 1.18; 1.20 | yes (104.5 shown 105) |
| Answer: "about 15", "5.6", "about 25 and 9" | above | 15.45; 5.58; 24.6; 9.0 | yes |
| Streams | 1,139.51 / 10 | 113.95 | yes |
| Operations per byte; bound | 45e12 / 135e9; 4 / 333; 2 / 333 | 333; 1.20; 0.60 per cent | yes |
| Measured operations | 14.19 x 2 x 4e9 / 45e12 | 0.252 per cent | yes |
| Worked example | 2.25 GB, 60 tokens/s, 23.7 and 13.6 per cent; 4.0 GB, 33.75, 42.0 and 24.2 per cent | as stated | yes |
| T5000 ceiling | 273 / 4 | 68.25 | yes |
| Thor query | 27e9 x 0.5 = 13.5 GB; 13.5 / 273; 1,466 / 49.5 | 49.5 ms; 29.6 passes | yes |
| Thor bound (not in chapter) | 2,070e12 / 273e9; 4 / 7,582 | 7,582 operations per byte; 0.053 per cent (0.105 on 1,035 dense) | supports objection 2 |
| Grace, Vera, HBM | 1.2 / 0.512; 0.512 / 16 | 2.34; 1/31 | yes |
| Fibre | 299,792.458 / 1.4682; round trips; 7 ms | 204.19 km/ms; 0.98, 4.90, 9.79 ms; 714.7 km | yes |
| Table 7.4 and YAML | 428 Mbit; ratios; 3.0 <= 8.0; 0.0672 s; 0.433 s | as stated (ratios 873, 87, 8.7 shown "about 870, 87, 9") | yes |
| Laptop ratios (Mode 2) | 14.19 / 8.17; 1,251 / 315 | 1.74; 3.97 | yes |
| Intel NPU rise | 50 / 11 | 4.5 | yes (not stated) |

No arithmetic objection stands. The only number that does not carry its scope is the bound of objection 2.

## Counts

Total 10: 4 SUBSTANTIVE (objections 1 to 4) and 6 COSMETIC (5 to 10). Round-3 status: 7 of 7 substantive objections resolved or mostly resolved (6 resolved, Figure 7.1 mostly); cosmetic 9 to 16 resolved; cosmetic 8 replaced by objection 1.

Top three: 1 (the grade rule: H200 E2 and OEM "E1 on Intel's software" are outside the plan's definitions and applied only to CPU rows), 2 (the 0.6 to 1.2 per cent bound generalised from one part), 3 (the figure caption contradicts the figure).

## Verdict

**CANNOT CLOSE.** Four substantive objections remain. Objection 1 is a rubric item 25 failure (a grade stated that the plan's own definitions do not give, and a conditional applied to some rows and not others) and touches the Answer, propositions, tables, W5 and Summary; it needs a decision on one rule, then propagation. Objections 2 and 4 are one-clause fixes and objection 3 a caption fix. No new research is needed; the arithmetic, the law, the Article 2(2) text, the citations, the dropped sources and the structure pass. With these four changed, and the fact-check re-opening 787 and the changed grade cells, round 5 should close the chapter (rounds so far: four of a maximum of six).
