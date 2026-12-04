# Critic report, Chapter 6, round 3 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md` (as at commit 968a3b1, "Revise Chapter 6 (round 2 revision)"; the chapter was not edited). Checked against `research/QUALITY_RUBRIC.md` (items 1 to 30), `research/WRITING_PLAN.md` sections 0.1, 1, 1.1 and the Chapter 6 brief, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `research/claims_06.md`, `research/open_issues_06.md`, `research/critic_06_round1.md`, `research/critic_06_round2.md` and `research/revision_06_round2.md`. Source re-verification is for the fact-check agent; where a point depends on a source I have not opened, I say so.

Totals: 12 SUBSTANTIVE, 11 COSMETIC (23 objections).

## Part A. Round-2 objections checked against the text

I did not accept the revision log. Of the 36 round-2 objections, 30 are resolved in the text as it stands, 4 are resolved with a residue that is re-raised below, and 2 are cosmetic items whose residue is cosmetic.

| Round 2 | Status in the text | Residue |
|---|---|---|
| 1 (decode-isolating metric) | Resolved in the way possible: output speed for all 14 providers is in Table 6.3 and the chapter says the decode-only metric is not on the page. | The definition of the headline speed is contradicted between two paragraphs, and the two columns are one measurement (objection 3). |
| 2 (SambaNova as SRAM comparator) | Resolved in wording ("one SRAM-resident comparator"). | "HBM" is attributed to the model the snapshot serves without a source, and "GPU-based" is used for providers whose hardware the page does not state (objections 1 and 2). |
| 3 (T0 verdict) | Resolved. T0 is open; the bandwidth ceiling "moved by specification". | None. |
| 4 (binding constraint) | Resolved; defined as in the canon, speed sense tested. | None. |
| 5 (GPU baseline) | Resolved in part: H200 and MI355X rows added. | Direction of the inference from ceilings, undated "2025-generation" (objections 4 and 5). |
| 6 (LPX count) | Resolved: upper bounds, "up to", YAML comment. | None. |
| 7 (hybrids) | Resolved in the Summary and Proposition 4. | The basis for the *expected* hierarchy lists parts not shown to be tiered (objection 9). |
| 8 (labels) | Resolved: end state is *expected* with basis. | See objection 9. |
| 9 (Nordvik hosting) | Resolved in part. | New error: Norway placed "within the Union" (objection 10). |
| 10 (CS-4) | Resolved: Q3 release read, "not confirmed". | None. |
| 11 (gpt-oss-120b) | Resolved: model card, 116.8B and 5.1B, 4.25 bits, tables declared not to describe it. | None. |
| 12 (age of 450) | Resolved: dated August 2024 where quoted. | "28 months" should be 27 (cosmetic 13). |
| 13 to 15 | Resolved (FPGA heading, scope sentence; grading rule deleted; filings E4). | None. |
| 16 (cost of all 14) | Resolved: all costs in Table 6.3; the three fastest are the three most expensive (0.76, 0.58, 0.49, next 0.39). | None. |
| 17 (YAML LPX) | Resolved: 38.4 PB/s, 548,571, margin 27,429 recomputed. | None. |
| 18 ("strongest") | Resolved: remaining "strongest" is the book's own construction. | None. |
| 19 (price in question) | Resolved: "where a price was found". | The question has a third clause that the Answer in brief does not answer (objection 6). |
| 20 (class) | Resolved: "family"; "class" only in "workload class" and "70B-class". | None. |
| 21 (capacity) | Resolved in part. | Bare "capacity" for service or power remains (cosmetic 14). |
| 22 (bound on 3,431) | Resolved: third reading added. | None. |
| 23 (38.1 Mb/mm2) | Resolved by hedge: one figure, papers not opened. | None. |
| 24 (Summary weighting) | Resolved. | None. |
| 25 to 35 | Resolved. | 28 resolved except the new Hansa figure (objection 11); 29 repetition remains (cosmetic 22). |
| 36 (length) | Not resolved. 6,440 words by my count against the guide's stricter 5,500. | Cosmetic 15. |

## Arithmetic recomputed (all derived numbers)

Reproduced, with no difference beyond rounding: 3,350 / 70 = 47.86; 6,700 / 140 = 47.86; 13,400 / 140 = 95.7; 26,800 / 140 = 191.4; 38,400 / 140 = 274.3; 64,000 / 140 = 457.1; 84 PB/s / 140 GB = 600,000; 21 PB/s / 140 GB = 150,000; 28.8 / 810 = 35.6 and 32 / 810 = 39.5; 38.4 PB/s / 31 GB = 1,238,710, and / 3,431 = 361 ("over 300 times" holds); 450 / 191.4 = 2.35, 450 / 95.7 = 4.70, 450 / 274.3 = 1.64, 450 / 457.1 = 0.98; 600,000 / 450 = 1,333 and 150,000 / 450 = 333 ("330 to 1,300"); H200 / H100 = 1.43, MI355X / H100 = 2.39 ("1.4 and 2.4"); 114 / 39.5 = 2.9 and 132 / 35.6 = 3.7 ("2.9 to 3.7"); 16 x 520 MiB = 8.7 GB and 16 x 64 GiB = 1,100 GB; Table 6.2 counts (WSE-3 2, 4; LP30 140, 280; Groq 304, 607 with 220 MiB = 230.7 MB; GC200 78, 156; SN40L 2, 3 with 64 GiB = 68.7 GB; Blackhole 3, 5; Corsair 1, 1; H100 1, 2); 810 / 44 = 18.4 so 19; 288 / 44 = 6.5; gpt-oss-120b 116.8 x 4.25 / 8 = 62.05 GB, 2 wafers, 125 LP30; 4 x 27 = 108 kW and 2 x 55 = 110 kW; 750 MW / 27 kW = 27,778; 25 / 5 / 2.6 = 1.92 s; 16 x 19.2 = 307 and 16 x 2.4 = 38.4; Table 6.3 ratios (1,399 / 374 = 3.74; / 290 = 4.82; / 37 = 37.8; 3.3 / 0.9 = 3.67; 0.76 / 0.0727 = 10.5; 374 / 290 = 1.29; 374 / 229 = 1.63; 4.2 / 3.3 = 1.27; 5.3 / 3.3 = 1.61; 618 / 241 = 2.56); FPGA ratios (300 / 76.8 = 3.9; 485 / 404 = 1.2; 3,350 / 820 = 4.09; 820 / 190 = 4.32 and 3,350 / 700 = 4.79 GB/s per watt); YAML (units, ceilings 47.9, 114.3, 600,000, 548,571, 35.1 and margins 2.4, 5.7, 30,000, 27,429, 1.8 all follow from "units = ceil(70 / memory), ceiling = units x bandwidth / 70"); Nordvik margins (2.4, 1.8, 5.7).

Not reproduced or imprecise: Hansa "two to four wafers at about 100 kW" (2 x 27 = 54, 4 x 27 = 108; objection 11); "28 months" (27 August 2024 to 4 December 2026 is 27 months and 8 days; cosmetic 13).

New derived observation (my arithmetic, speed x time per task): the 14 rows of Table 6.3 each give 73 to 75.5 thousand tokens per task (Cerebras 75.5 from the rounded 0.9 min, Groq and SambaNova 74.1, Azure 73.1, DeepInfra 73.0). Time per task is therefore the same measurement as output speed, divided into a near-constant number of tokens (objection 3).

## Substantive objections

**1. Rubric 8, 23, 25. SUBSTANTIVE.** (A hardware vendor's first objection.)
Location: Answer in brief ("1.3 to 1.6 times faster than two GPU-based providers"); Proposition 3, second reading ("GPU-based providers"); Summary ("two GPU-based providers").
Problem: The chapter states that "the page does not say which hardware a provider uses, so the attribution to Cerebras, Groq and SambaNova hardware is the vendors' (E4)". It then names Azure and Baseten as "GPU-based" with no source for their hardware, and builds the reading (that an SRAM design is only 1.3 to 1.6 times faster) on it. The two are also chosen as the nearest of 11 providers: Groq is 2.6 times Nebius, 4 times Parasail and 10 times DeepInfra, so "two GPU-based providers" understates the range and is selected. The attribution is asymmetric: hardware undocumented for Groq is flagged, hardware undocumented for Azure and Baseten is asserted.
Resolution: replace "GPU-based" by "other providers whose hardware the page does not state" and give the range against all 11 (1.3 to 10 times in output speed); or cite a source for the hardware of each provider named.

**2. Rubric 3, 8, 23. SUBSTANTIVE.**
Location: Proposition 3, second reading ("SambaNova's weights sit in HBM (Proposition 1), so its closeness to GPU-based providers is the expected result for a tiered design"); Answer in brief ("SambaNova keeps its weights in HBM"); Summary.
Problem: Proposition 1 supports HBM residency for Llama 3.1 405B on 16 SN40L sockets (810 GB against 8.7 GB of SRAM). The snapshot serves gpt-oss-120b (about 62 GB at 4.25 bits) on whatever hardware SambaNova Cloud uses in December 2026, which the sources do not state (the SN50 is announced; the SN40L is not shown to be the serving chip). A 62 GB model on 520 MiB-per-socket parts is HBM-resident if on SN40L, but that is an inference, and it is the same kind of undocumented serving fact the chapter refuses to assume for Groq. The conclusion "no SRAM comparator" and "one SRAM-resident comparator" rest on it.
Resolution: state that SambaNova's 405B weights sit in HBM on the SN40L and that the hardware serving this model in the snapshot is not documented; keep "tiered design" as a reading, not a finding, and say the snapshot's SRAM comparator count is one or none depending on what the vendors serve it on.

**3. Rubric 23, 25, 26. SUBSTANTIVE.**
Location: Proposition 3, paragraphs under "Provider-level benchmarks (E1)"; Table 6.3 reading; Answer in brief and Summary ("finishing a task 3.7 to 38 times faster").
Problem: Two paragraphs disagree on what the headline number is. The first defines output speed as tokens received per second over a request's full duration (from the methodology page, 681); the second says the Table 6.3 speed "is the headline value in the data embedded in the page, which the page does not define". The reader cannot tell whether the column is the defined metric. In addition, the table's two metrics are one measurement: speed x time per task is 73 to 75.5 thousand tokens for every one of the 14 providers, so time per task is output speed divided into an almost constant token count. The chapter presents "time per task is shorter by the same ratios" as a second reading and repeats "3.7 to 38 times faster" for the task in the Answer in brief, Summary and counter-position, as if it added to the speed result. It also means the chapter's caution that time per task mixes decode with queueing and reasoning length is not what the data show (reasoning tokens are in both, and are about equal across providers).
Resolution: state the inference once (book's arithmetic, E5): tokens per task are about 73 to 75 thousand for all 14, so the headline speed is consistent with an end-to-end rate and time per task adds no independent evidence; say that the E1 grade is for the provider-level measurement, give the definition source for the headline value or say it is inferred, and quote the ratio once.

**4. Rubric 2, 3, 26. SUBSTANTIVE.** (A GPU vendor's objection.)
Location: Proposition 1, first reading ("against a 2025-generation GPU it is none to 1.6 times"); Answer in brief ("level with an eight-GPU ceiling"); Summary.
Problem: A ceiling is an upper bound on the GPU's speed. The ratio of the reported 450 to a ceiling is therefore a lower bound on the advantage against a real GPU, not the advantage: if the GPU runs at half its ceiling, the ratio is double. "None to 1.6 times" reads the ceiling as a GPU speed, which the parenthesis ("a ceiling is no measured GPU speed") then denies, and the chapter read no measured GPU speed for Llama 3.1 70B at batch 1 (the phrase "only if speculative decoding does not lift the GPU figure" names the one case in which the ceiling can be exceeded, but not the usual case in which it is not reached). The step does not follow either way, and the Summary carries it.
Resolution: "the reported 450 is at least 1.6 times the H200 ceiling and about level with the MI355X ceiling; real GPU speeds sit below their ceilings, so the advantage is at least that, unless speculative decoding is used on the GPU; no measured GPU speed was read". Or read one measured GPU speed for the same model and add it.

**5. Rubric 8, 11, 25. SUBSTANTIVE.**
Location: Proposition 1 ("against the H100 (a 2022 design)"; "against a 2025-generation GPU"); Answer in brief; Summary ("an eight-GPU ceiling of a 2025-generation part").
Problem: Neither date has a cited source. `open_issues_06.md` item 27 records that the availability dates of the MI355X and H200 were "not established; they are used as specifications", yet the headline comparison in the Answer in brief and Summary rests on "2025-generation". The MI355X page (651) is undated (n.d.). Announced is not available (WRITING_PLAN 1.1, rule 2).
Resolution: delete "2025-generation" and "2022 design" or give a dated source; write "a current specification (AMD, n.d., availability not established)".

**6. Rubric 1, 21. SUBSTANTIVE.**
Location: Research question (third clause: "does it support the view that SRAM-centric designs are the end state for decode?"); Answer in brief; Summary paragraph 3.
Problem: The Answer in brief says "Partly, and one half stays open" and ends with the T1 and T0 verdicts, but never answers the end-state clause. The answer is in the Summary only ("That the end state is a hierarchy is *expected*"), which the Answer in brief does not contain. The rubric (item 1) requires the Answer in brief to match the Summary. The Summary also adds "near parity per watt" for FPGAs that the Answer in brief lacks.
Resolution: add one sentence to the Answer in brief: the evidence does not support SRAM-only as the end state; a hierarchy is *expected* on the pairing of SRAM with larger tiers in newer products. Make the two texts agree on the FPGA clause.

**7. Rubric 2, 5, 21. SUBSTANTIVE.**
Location: Proposition 1 and Summary ("For T1 the support is by argument ... fit depends on batch, latency target and memory capacity"); Propositions and scope.
Problem: The Chapter 6 brief asks where these designs "do not win: capacity, large models, cost per token at high batch, ecosystem", and the chapter's T1 verdict is "supported by argument". The argument that fit depends on batch is not made: the text says only that the bound applies to each stream, not the total, and then that no source states batch. There is no passage showing why the advantage shrinks as batch grows (arithmetic intensity rises with batch, so the bandwidth slope matters less), no evidence on cost per token at high batch, and nothing on the software ecosystem of SRAM designs (compiler, kernel support) beyond the FPGA toolchain. RISC-V many-core and in-package memory designs, named in the brief, appear only as table rows, and the scope paragraph does not exclude them. The T1 verdict therefore states a conclusion whose argument is absent.
Resolution: add a short paragraph in Proposition 1 or 2 that makes the batch argument from the roofline with one worked figure (at batch B the intensity is about 2B operations per byte of weights), say that no high-batch cost per token for the family was found, and add ecosystem and RISC-V many-core designs to the "Not covered" list or cover them.

**8. Rubric 3, 26. SUBSTANTIVE.**
Location: "The counter-position at its best, and what this book concludes", first reason ("capacity is the vendors' own stated limit ... before a KV cache that grows with context and users").
Problem: The counter-position's last step is that capacity "is met by adding chips". The first reason does not answer it: that capacity is finite is what the counter-position grants, and Table 6.2 shows that adding chips works (4 wafers, a consistency check against the analyst). The reason with force is the KV cache, which the chapter mentions and never sizes, though it is derivable and the chapter's own 3,431 tokens/s figure is at 100K context. With the published Llama 3.1 70B configuration (80 layers, 8 key-value heads, head dimension 128, 16-bit cache: 2 x 80 x 8 x 128 x 2 B = 0.33 MB per token) a 100K-token context is about 33 GB per user, so one wafer (44 GB) holds the cache of one user (my arithmetic from a configuration I recall; not in the bibliography, to be verified before use). Without a figure the rebuttal is an assertion and the strongest case is answered only by hedging.
Resolution: add a KV-cache worked line with a cited model configuration (E5 derived), show how many wafers or chips the cache of N users at a stated context adds to Table 6.2, and rest reason 1 on it; or restate reason 1 as conceding that adding chips meets capacity at a cost the chapter has not found.

**9. Rubric 8, 16. SUBSTANTIVE.**
Location: "What the evidence supports today ... LPX, the SN40L, Corsair and Blackhole pair on-chip or fast memory with a larger tier ... That the end state is a hierarchy ... is *expected*, on the basis of those pairings"; Summary.
Problem: The basis named for an *expected* label has to be shown. For Blackhole the chapter shows only 32 GB of GDDR6 per card (Tables 6.2 and 6.4) and no on-chip tier; the ledger has the Galaxy's 6.2 GB SRAM, but that part was removed from the chapter. For Corsair the chapter says "2 GB performance memory" and "capacity memory" and `open_issues_06.md` item 10 says the 2 GB is not stated to be SRAM. Two of the four pairings are therefore not shown in the text, and "on-chip or fast memory" is vague enough to cover anything. Two shown (LPX, SN40L) support a trend only weakly.
Resolution: base the *expected* on the two documented pairings (LPX beside HBM GPUs, SN40L's three tiers) and say that Blackhole and Corsair are not shown to have an SRAM tier in the sources opened; or add the sourced SRAM figures.

**10. Rubric 23, 27, 8. SUBSTANTIVE.**
Location: Nordvik Region paragraph ("Within the Union, hosting in the evidence is only announced or signed capacity (Helsinki, Norway, Finland)").
Problem: Norway is not a member of the Union. The sentence places Norwegian hosting inside the Union in the paragraph whose subject is residency for health and social-care records, where the difference between the Union, the EEA and the United Kingdom is the point. The round-2 correction (EPCC in the United Kingdom) introduced the wrong list. Hansa's paragraph then recommends "a latency tier bought as a service inside the Union" although the chapter has found no operating in-Union service (Helsinki and Finland are announced or signed; Norway is outside), so the recommendation is not supported by the chapter's own finding.
Resolution: "Within the Union, hosting in the evidence is only announced or signed capacity (Helsinki, Finland); Norway is in the European Economic Area but not the Union; EPCC is in service in the United Kingdom". For Hansa say that no in-Union operating service of the family was found and the candidate status is conditional on one.

**11. Rubric 26. SUBSTANTIVE.**
Location: Hansa Mutual paragraph ("two to four wafers at about 100 kW rated").
Problem: Two to four wafers at 27 kW per system is 54 to 108 kW. "About 100 kW" is the four-wafer figure and misstates the range's lower end by a factor of nearly two. The number is a derived one and must be reproducible (rubric 26); it carries the Hansa colocation comparison.
Resolution: "54 to 108 kW rated (2 to 4 systems at 27 kW)", with the 55 kW rack rating applied as in the worked example.

**12. Rubric 8, 12, 19. SUBSTANTIVE.**
Location: Table 6.4, d-Matrix Corsair, limitation column ("whose authors include d-Matrix's co-founder and chief technology officer (company profiles)").
Problem: The claim about a named role of an individual is stated as fact with "company profiles" as its source, which is not a bibliography entry. `research/open_issues_06.md` item 21 records that it was "not verified on a d-Matrix page" and `revision_06_round2.md` says the affiliation "is not on the page". The grade "vendor co-authored, E4" rests on it. A statement about a person's role without a verified primary source is both an unsupported claim and a rubric 19 risk.
Resolution: write "author affiliations are not stated on the article; a company profile found by search describes one author as a d-Matrix officer (not verified)", or delete the role and keep "published by a firm that partners with d-Matrix; authors' affiliation not verified", and keep the grade E4 on the vendor's own citation of it.

## Cosmetic objections

**13. Rubric 29. COSMETIC.** Location: Open question ("is 28 months old"). 27 August 2024 to 4 December 2026 is 27 months. Write "27 months" or "from August 2024".

**14. Rubric 23. COSMETIC.** Location: Proposition 4 ("not delivered capacity", "live capacity"), Proposition 6 ("Hosted capacity in Europe", "announced or signed capacity"). The defined term is memory capacity; bare "capacity" is used for service or power in these places and for the memory sense in the counter-position ("capacity is the vendors' own stated limit"). Write "service capacity" or "installed power" in the first group and "memory capacity" in the second.

**15. Rubric 28. COSMETIC.** Location: whole chapter. 6,440 words of prose by my count (tables, code, citations, Sources excluded) against the guide's 3,600 to 5,500, which is the stricter limit, and the plan's 7,000. The count fell from 6,950 but the limit is not met. Candidates: the outline paragraphs that Proposition 3 repeats (SemiAnalysis sharding twice, Groq licence in four places), and the SambaNova 114 and 132 figures stated in five places.

**16. Rubric 8, 13. COSMETIC.** Location: Table 6.1 and Sources (716). The H200 page is source 716, which lives in `research/bibliography_07.md` and is outside Chapter 6's reserved range; the revision log says integrators must retain it. If Chapter 7 drops it, three tables break. Record in the integration notes or give it a number in the Chapter 6 range.

**17. Rubric 4, 10. COSMETIC.** Location: outline (Groq papers of 2020 and 2022), Table 6.2 (Groq 220 MiB), Table 6.4 (E2). `open_issues_06.md` item 35: both papers were read at abstract level only. Rubric 4 asks that abstract-level checks be carried into the chapter. Add "abstract only" to the Table 6.4 limitation; confirm the 220 MiB figure against the PDF before print.

**18. Rubric 10, 29. COSMETIC.** Location: outline, LPX sentence ("Because on-chip SRAM capacity is finite, larger models are scaled across many interconnected LPU accelerators."). A full-sentence quotation with no citation adjacent; the cite precedes it in the paragraph, and the quotation uses "LPU accelerators", not the chapter's "LP30". Cite it directly and say it is NVIDIA's wording.

**19. Rubric 16. COSMETIC.** Location: Proposition 5 ("last-time-buy at 30 October 2026 and last deliveries on 2 April 2027 (*expected*, on the notice)"). The first date has passed at the as-of date of 4 December 2026; label only the 2 April 2027 date *expected* and state the first as a past fact.

**20. Rubric 21. COSMETIC.** Location: opening paragraph ("The chapter tests T1 (fit beats rank) and T0"). The text also touches T2 (price per task, Proposition 3) and T5 (Proposition 6 and the Hansa exit condition). Say which it tests and which it only touches.

**21. Rubric 4. COSMETIC.** Location: Proposition 3, third reading ("most others score 96.6 to 104"). Two of the 14 (Google Vertex 78.2, Together 81.1) score lower than Cerebras and Groq; the sentence omits them, which hides that a low index is not specific to the fast providers. Add "two score lower still (78.2 and 81.1)".

**22. Rubric 6. COSMETIC.** Location: repetition. "Contracted, not delivered" appears in Proposition 4, the counter-position and the Summary's body; the Groq licence in the outline, Table 6.5, Proposition 4 and the counter-position; the 114 and 132 figures in Proposition 1, Table 6.1 caption, Table 6.4 and the reading. Keep each once and point.

**23. Rubric 12. COSMETIC.** Location: `research/open_issues_06.md` item 25 says independent tokens per second per provider is open, which round 2 closed (6Y-01). Update the ledger note; no change to the chapter.

## Rubric items checked and found satisfied

Items 5 (scope stated, though item 7 above asks for additions), 11 (as-of dates on every table, apart from the two undated labels in objection 5), 13 (every cited ID is in Sources and every Sources entry is cited; no placeholder or YYYYMM string; the chapter's list has 74 entries), 14 (earlier volumes cited only for series conclusions: usage modes, stop path), 18 (no legal statement beyond programme level; none needs an article), 19 (no uplift; allegations absent apart from objection 12), 24 (no anthropomorphism found), 27 (structure complete: H1 anchor, opening, question box, figure and caption, usage modes, Nordvik and Hansa before the Summary, three-paragraph Summary, Sources; artefact YAML of 27 lines parses and recomputes; identifiers HWD-NR-0601 and HWD-HM-0601 follow the profile's HWD-NR-NNSS pattern, NN = 06), 29 (no em-dashes or en-dashes; British English; headings in sentence case; "fastest" and "largest" occur only in "three fastest providers", "largest GRU" and quoted titles), 30 (diagram has 7 boxes; labels are at most 7 words and 45 characters; box G says it is open). Items 12 and 20 to 22 are for the fact-check and Chapters 1 and 26.

## Counts and verdict

12 SUBSTANTIVE (1 to 12), 11 COSMETIC (13 to 23). By rubric: items 8 and 23 to 25 (objections 1, 2, 3, 5, 10), items 2 to 3 and 26 (4, 7, 8, 11), item 1 and 21 (6), items 8 and 16 (9), items 8, 12 and 19 (12).

VERDICT: CANNOT CLOSE. Twelve substantive objections remain. None reopens the chapter's argument; each needs a sentence to a short paragraph. The most important are (1) and (2), where the Table 6.3 reading rests on hardware the chapter says is not documented; (4), a logical error in the GPU comparison that reaches the Answer in brief and Summary; (6) and (7), the Answer in brief and the T1 argument; and (10), the Norway error in the residency paragraph. Round 4 can close if these are fixed and the fact-check of the new text finds no mismatch; the cosmetic items can go to the editor pass.
