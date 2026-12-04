# Critic report, Chapter 4 (GPUs), round 3

Date: 2026-12-04. File reviewed: `docs/04_gpus.md` (round 3 revision), read in full, with `research/QUALITY_RUBRIC.md` (stop rule in section 6), the Chapter 4 brief (`WRITING_PLAN.md` 2.1), `critic_04_r2.md`, `critic_04_r2_response.md`, `open_issues_04.md`, `claims_04.md` (rows cited below), `EXAMPLE_ORGANISATIONS.md` and the figure `docs/images/diagram_04_gpu_generations_and_constraint.png` with its `.mmd`. The chapter was not edited. `bookengine` is not installed; accepted as documented limitations, as instructed: AMD pages unreachable, MLPerf tables unreadable, engine not installed (so `bookengine test`, `audit_references`, `format_citations`, `renumber_sources` not run).

Length, prose only (tables, code, citations, comment and `## Sources` removed; headings kept): 6,797 words by my count (6,620 without headings), against a ceiling of 7,000. Within the ceiling. No em-dashes.

Arithmetic re-run from the stated inputs and all reproduce: every cell of Table 6 (ridge FP16 and FP8, batch, bound, spare HBM, including 5.7 and 6.6 times, 911 and 795, 208 and 182, and the 417 sensitivity); 52 per cent (412 to 625); 54 per cent (591 to 911); 2.5 and 1.7 times; 1.9 and 1.5 times; 3.5, 2.4 and 2.3 times; 1,823 and 1,875; 47, 73, 42, 38 to 43 and 52 per cent; 37 and 1.25 TFLOPS per GPU; 52 and 4 per cent for AMD FP64; 1.79, 1.67 and 2.5 kW; 440 kW; 11,912 modules; 72 times 288 GB, 72 times 432 GB and the Rubin rack bandwidths; 12 NVIDIA and 3 AMD systems in Table 8. Table 6 equals the output of the artefact. Figure 4.1 agrees with Table 6 and section 2 (no L4 node; Rubin and MI455X marked vendor statements).

Severity: S = substantive (blocks closing), m = minor. Rubric item numbers refer to `QUALITY_RUBRIC.md`.

## A. Status of the r2 objections

| r2 | Verdict | Note |
|---|---|---|
| 1 | Resolved | Table 6 carries both precisions; the Rubin 4.4 outlier and the 417 sensitivity are stated; the T0 verdict (memory-limited batch widened at FP8, narrowed at FP16 at Rubin, constraint moving not shown) is the same in proposition 2, section 2, Conclusion 2 and the Summary. |
| 2 | Resolved | "Lead" is defined in the research-question box; GPUs against other architectures are assigned to Chapter 5 in the opening, box and Scope. |
| 3 | Resolved | Proposition 5 and section 6 now say the same: two findings, no decomposition. |
| 4 | Resolved | Rack claim reduced to dated statements and "not measured". Wording residue at m4. |
| 5 | Resolved | InferenceX is named the nearest current test and three reasons are given why it does not decompose the lead. |
| 6 | Resolved | Assumptions are carried into the Answer in brief, proposition 1, the Summary and section 4, with the direction of each omission. Wording residue at m5. |
| 7 | Resolved for Tables 1, 2 and 4; residue in Table 3 (m3) | |
| 8 | Resolved to the documented limitation | The MI455X FP64 is not used in any argument; the MI455X, MI325X, MI300A and power figures are marked *not re-verified*; MI300X and MI355X rows now rest on ROCm documentation. Accepted. |
| 9 | Resolved | Figure redrawn from Table 6; the L4 node is gone. Label residue at m8. |
| 10 | Resolved in the three named places | The projection is "*expected* on NVIDIA's statement, a projection and not a result"; the MI430X and Rubin HPC rows are labelled; Conclusion 6 splits the attribution. A new labelled-future problem is objection 3. |
| 11 | Resolved | The paper's equation (3) assumes recomputation (ledger 04d-40); the row is labelled HFU and is not pooled; PaLM (57.8 against 46.2) is the cross-check. |
| m1 to m12 | Resolved except m11 (engine steps, documented limitation) | m6 verified: Conclusion 3 now says the DGX guide covers GB200 and GB300 together. |

## B. Objections

**1. [S] The InferenceX Rubin sentence in "Software on unchanged hardware" contradicts its own numbers and its ledger row. Rubric 8, 9, 23, 25; argument step.**
Location: section 6, "Software on unchanged hardware", last sentence ("InferenceX found Rubin NVL72 at 276 against 172 tokens per second per user for GB300 NVL72 on one engine ... the excess over the hardware ratios is undecomposed"); Table 4 Vera Rubin row ("No independent confirmation of delivery").
Problem: (a) 276 over 172 is 1.6 times. The chapter's own hardware ratios for the same step are 2.4 (bandwidth, 19.2 against 8 TB/s; 2.75 at 22), 3.5 (FP8) and 2.3 (dense FP4). The result is below every ratio, so there is no "excess" to decompose; the sentence says the opposite of the arithmetic. (b) The paragraph is headed "Software on unchanged hardware", and this comparison is two different generations. (c) Ledger 04c-26 says the Rubin run used pre-release software, that NVIDIA staff helped bring up the Rubin software and verify results, that the 172 is GB300 on Dynamo with TensorRT-LLM and that GB300 on SGLang reached similar interactivity; "on one engine" is not in the row, and the chapter's section 3 limits for InferenceX ("vendor staff contributing recipes") understate it. The result is then E1 by the chapter's definition only with a vendor co-verification caveat that the chapter does not carry. (d) The existence of an InferenceX Rubin run sits uneasily with Table 4's "no independent confirmation of delivery": a pre-release run is not delivery, but the chapter should say so.
Fix: delete the sentence, or move it to the "What was measured" list and rewrite: "InferenceX (14 September 2026, pre-release Rubin software, NVIDIA staff helped bring up and verify the Rubin run) found a maximum interactivity of 276 against 172 tokens per second per user for GB300 NVL72 on Dynamo with TensorRT-LLM, a ratio of 1.6 against specification ratios of 2.4 to 3.5; GB300 on SGLang reached similar interactivity, so the engine is as large a factor as the generation; it is not delivery evidence." Grade the row E1 with the limitation, or E4 if the co-verification disqualifies it.

**2. [S] "Announced in 2024" has no source and no ledger row. Rubric 8, 11, 12.**
Location: proposition 3 ("announced in 2024 and, by NVIDIA's account, online at a cloud provider on 15 April 2025"); `research/trace_04.md` row 3.
Problem: nothing in the chapter or in `claims_04.md` records the date or source of the GB200 NVL72 announcement. The Table 1 row dates the rack from 2025 and cites only the April 2025 blog. The claim is true as far as the critic knows (it was shown in 2024) but the rubric forbids a claim made on memory, and the proposition uses the date to say the unit "moved" between 2024 and 2025.
Fix: add a dated NVIDIA source for the announcement (verify and add a ledger row), or delete "announced in 2024 and".

**3. [S] The author's projection about the limiting layer sits in Conclusion 2, not in Chapter 31, and presupposes what the chapter says it did not show. Rubric 17, 16, 21.**
Location: "What this means", Conclusion 2, last sentence ("The author's projection, *speculation* and not a finding of this chapter, is that the limiting layer in leading deployments moves from the GPU to the facility; Chapters 16 and 17 test it").
Problem: rubric 17 confines the author's own projections to Chapter 31 and r2 objection 9 offered "remove it or move it to Chapter 31". The revision kept it and labelled it, which meets rubric 16 and fails rubric 17. It also asserts that the limiting layer is now the GPU, while the same Conclusion says the chapter does not show the constraint at the GPU moving, and the Summary says T3 is not tested. The sentence carries a T0 claim the chapter disclaims.
Fix: delete the sentence from Conclusion 2 and from any trace row, and leave the pointer to Chapters 16 and 17 in the opening, where T3 is already placed; the projection belongs in Chapter 31 under the author's name.

## C. Minor

**m1. Table 3 and the section 2 introduction.** The introduction says "Tables 1 to 3 hold products for which a dated vendor availability statement or an independent record ... was found (the Status column says which)". Table 3 has no Status column, and the Gaudi 2 row ("introduced in 2022", source an Intel 2025 white paper and a 2024 slide deck) is not a dated availability statement. Add a Status column or move Gaudi 2 out and say so. (Rubric 25.)

**m2. Table 1 B200 status.** "Vendor statement, dated (26 February 2025)" rests on Blackwell revenue, not on availability of the B200 SKU; the chapter's own SKU paragraph says the three NVIDIA pages describe three SKUs. Say "Blackwell sales reported; B200 SKU availability not stated".

**m3. E2 for MLCommons round announcements (section 3).** "The organiser's statements of scope (E2, not a measurement)" does not fit the E2 definition (a standard, a regulator's text, a peer-reviewed paper). The rules documents are E2; a results announcement is the organiser's report. Grade the announcements E4 or "organiser's statement, ungraded".

**m4. "In service" against "shipments".** Proposition 5, "What the evidence allows", the Answer in brief and the Summary say a 72-GPU domain was "in service" more than a year before AMD's. For NVIDIA the basis is "online for customers" (blog, 15 April 2025); for AMD it is "started shipping in volume" in Q3 2026. Different statuses are being subtracted. Say "NVIDIA reported a rack online ... AMD reported volume shipment" in all four places; the gap (about 15 months) survives.

**m5. Section 4, "results derived upper bounds".** The batch-1 bound is an upper bound; the batch at the ridge is not, and the next paragraph says the net direction of the omissions is none. Restrict "upper bound" to the tokens-per-second column.

**m6. Proposition 1, FP64.** "Poor ... at double precision" in "the latest AI-oriented parts" generalises from the B300 (1.25 TFLOPS) and the MI355X matrix fall. The MI355X's 78.6 exceeds the H100's 67 and the B200's 37. Say "fell in the B300 and, in matrix FP64, the MI355X", as section 2 does.

**m7. Dependencies on unwritten chapters.** The chapter says "Grades follow Chapter 2: E1 is ..." and "Chapter 2 defines the roofline and the ridge point"; `docs/02_foundations.md` is 38 words. It says "The long version, with the model size varied, is in Appendix A"; `docs/28_appendix_a_code_examples.md` holds no Chapter 4 content. Record both in `open_issues_04.md` for the integrators (either the pointers are made good or the sentence is cut), and in the meantime keep the E1 definition in section 3 self-contained, as it already is.

**m8. Figure labels.** The B200 label ("L1 FP8 compute, L2 bandwidth, L3 NVL72 rack") is 8 words against the limit of 7. Rubin carries no L3 tag although section 5 gives scale-up bandwidth rising from 1,800 GB/s to 3 TB/s on the Rubin page; the caption says the figure shows which figures changed, so tag it or say why not.

**m9. Table 4 column shift.** The MI430X and Intel GPU D-series rows put the status text under "Key figures" and the figures under "Label". Realign.

**m10. Typography.** Section 7 ends a paragraph with two full stops ("public capacity alone..").

**m11. Open items outside the text (documented).** Engine steps (`docs/29_references.md` integration, `renumber_sources`, `format_citations`, `update_reference_backlinks`, `bookengine test`, `audit_references`) are not run; sources 452, 453, 459, 465, 470, 478, 479, 481, 482, 483, 485, 487 are uncited in the chapter (checked: zero occurrences) and must be dropped at renumbering. The 16 systems at ranks 51 to 100 (Table 8 introduction) rest on the fact-check's parse and were not re-read (open issue addendum item 6); say "about 16" or keep the open-issue note.

## D. Checks that passed

Seven propositions, each with a named section. Length under the ceiling. No unlabelled future statement found: every forward-looking sentence (MI455X ramp, MI430X, Rubin HPC, Intel D-series, LUMI-AI, Alice Recoque, Gigafactories, NVIDIA's ten-times projection, the author's projection) carries *expected*, *speculation* or *observable* with its owner or basis. No grade above its ledger row found (LUMI E1 matches 04c-37, and the ledger and chapter both state the unknown FLOP basis; Megatron E4 and HFU match 04d-40). Sparse and dense are kept apart; the Rubin 50 PFLOPS enters no ratio; both Rubin bandwidths and both MI455X bandwidth readings are shown. Counter-position stated at its strongest (co-design) with the HIP, ROCm and Autorité evidence, and answered. Legal statements are attributed to the instrument and carry the disclaimer that no licence position is established. Nordvik and Hansa agree with `EXAMPLE_ORGANISATIONS.md`. Usage-mode table claims no quantity. No anthropomorphism found beyond idiom. Series titles are written as the registry spells them. The Summary adds no new claim and matches the Answer in brief (T0, T1, T2, T3, T5 each placed).

## Verdict

Not closable. 3 substantive objections remain (1 to 3) and 11 minor (m1 to m11). All 11 substantive objections of round 2 are resolved or, for AMD pages (r2 8), resolved to the accepted documented limitation. The three that remain were introduced or left by the round 3 text and are local: one sentence in section 6 that contradicts its own arithmetic (1), one uncited date in proposition 3 (2) and one author projection that belongs to Chapter 31 (3). Each is a one-sentence edit plus, for 2, one source check. If all three are fixed and the fact-check finds no mismatch, the next critic pass can report "closable" (the stop rule's round count of three is met by this round).
