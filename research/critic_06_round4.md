# Critic report, Chapter 6, round 4 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md` as at commit 22cfbe2 ("Revise Chapter 6 (round 3 revision)"; the chapter was not edited). Checked against `research/QUALITY_RUBRIC.md` (items 1 to 30), `research/WRITING_PLAN.md` (0.1, 1, 1.1, brief 2.1 Chapter 6), `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `research/critic_06_round3.md`, `factcheck_06_round3.md`, `revision_06_round3.md` and `claims_06.md` (6Z rows). I checked each round-3 objection against the text, not the log. Source 606 (Llama 3 paper) I re-read from the arXiv PDF for the KV-cache inputs; other sources are for the fact-check.

Totals: 7 SUBSTANTIVE, 13 COSMETIC (20 objections).

## Part A. Round-3 objections checked against the text

| Round 3 | Status in the text | Residue |
|---|---|---|
| 1 ("GPU-based") | Resolved. No "GPU-based" remains; Groq is set against 11 providers "whose hardware the page does not state" (1.3 to 10). | None. |
| 2 (SambaNova serving hardware) | Resolved in Proposition 3 ("one or no SRAM-resident comparator"; hardware serving this model not documented). | The same care is not carried to Groq in the Answer in brief (objection 4). |
| 3 (headline speed, time per task) | Resolved: definition from 681, E1 for the speed only, 73,460 tokens stated once. | Sensitivity of "3.7" to the headline definition not stated (cosmetic 12). |
| 4 (ceiling as lower bound) | Direction corrected ("at least 1.6 times against eight H200, none that can be shown against eight MI355X"). | The bound only holds if 450 is per user, which the chapter says is not stated (objection 3). |
| 5 (dates) | Resolved: "2025-generation" and "2022 design" gone; availability "not established". | None. |
| 6 (Answer in brief) | Resolved in the end-state clause. | FPGA clause and a few words still differ from the Summary (cosmetic 11). |
| 7 (batch, cost, ecosystem) | Resolved in part. The batch subsection exists; ecosystem and RISC-V are in the scope sentence. | The batch argument is weights-only and conflicts with the chapter's own new KV-cache sizing (objection 2). |
| 8 (KV cache) | Resolved in part. The sizing is present and recomputed below; reason 1 rests on it. | "or 66 LP30 chips" contradicts the chapter's account of the LPX (objection 1); reason 1 then concedes its own point (cosmetic 14). |
| 9 (basis of *expected*) | Resolved: basis is LPX and SN40L; Blackhole and Corsair stated as not shown to have an SRAM tier. | None substantive (cosmetic 18). |
| 10 (Norway) | Resolved: EEA, not Union; EPCC in the United Kingdom; Hansa's service tier conditional. | "Hosting" is the chapter's gloss of "capacity" (cosmetic 15). |
| 11 (Hansa kW) | Resolved: 54 to 108 kW. | The verdict drawn from it does not follow (objection 6). |
| 12 (d-Matrix role) | Resolved: the role is removed; "does not state its authors' affiliations". | None. |
| 13 to 14, 16 to 21, 23 | Resolved or recorded (27 months; "service capacity"; NVIDIA quotation without closing full stop; 30 October 2026 stated as past; T2 and T5 listed as touched; Vertex 78.2 and Together 81.1 named). | None. |
| 15 (length), 22 (repetition), 17 | Not met or only in part. | Cosmetic 17 and 20. |

## Arithmetic recomputed

Reproduced with no difference beyond rounding: all of Table 6.1 (47.9; 95.7; 191.4; 274.3; 457.1; 600,000; 150,000; 35.6 and 39.5; 1,238,710 and 361 times 3,431); 450 over 191.4, 95.7, 274.3 and 457.1 (2.35, 4.70, 1.64, 0.98); 4.8 / 3.35 = 1.43 and 8 / 3.35 = 2.39; 330 to 1,300; 114 / 39.5 = 2.89 and 132 / 35.6 = 3.71; Table 6.2 counts (including 303.4 to 304, 606.9 to 607, 77.8 to 78, 155.6 to 156, 62.05 GB, 2 wafers, 125 LP30); the YAML (units, ceilings 47.9, 114.3, 600,000, 548,571, 35.1; margins 2.4, 5.7, 30,000, 27,429, 1.8); Table 6.3 ratios (3.75 to Groq, 3.74 to SambaNova, 4.82 to Azure, 37.6 to DeepInfra, 10.05 Groq to DeepInfra, 1.29, 1.63) and the constant 73,460 tokens (73,460 / 1,399.4 = 52.5 s; / 37.2 = 32.9 minutes); the batch ridges (3,958 / 3.35 = 1,181; half 591; ridge at B of about 295 to 591, "300 to 600"; WSE-3 125 / 21 = 5.95); 108 kW and 54 kW; 750 MW / 27 kW = 27,778.

KV cache, inputs checked in the Llama 3 paper (Table 3, 70B: 80 layers, model dimension 8,192, 64 attention heads, 8 key-value heads): 2 x 80 x 8 x 128 x 2 B = 327,680 B = 0.33 MB per token; x 100,000 = 32.8 GB; 32.8 / 44 = 0.745 wafer ("three-quarters"); 32.8 / 0.5 = 65.5, so 66 LP30 chips; four wafers 176 GB less 140 GB weights = 36 GB, so one such user. gpt-oss-120b: 2 x 8 x 64 x 2 B = 2,048 B per token per dense layer; 18 dense layers = 36,864 B; x 100,000 = 3.69 GB ("about 3.7 GB"); the 18 banded layers add 18 x 128 x 2,048 B = 4.7 MB, negligible. All arithmetic is correct. The problems are in what the figures are made to say (objections 1 and 2).

Not reproducible as stated: the direction of "at most about 27,800 systems" (objection 7).

## Substantive objections

**1. Rubric 3, 23, 25, 26. SUBSTANTIVE.**
Location: counter-position, reason 1 ("three-quarters of a 44 GB wafer, or 66 LP30 chips").
Problem: The chapter says twice (outline; Table 6.2 and YAML comment) that NVIDIA places decode attention on Rubin GPUs and only the feed-forward and expert layers on the LPX ([624]). The KV cache is read by attention, so on the LPX it sits with the GPUs, in HBM, not in the 500 MB per chip of LP30 SRAM. Converting 33 GB into 66 LP30 chips therefore puts the cache where the chapter says it is not, and the paragraph's own Table 6.2 caveat is dropped. The wafer figure is sound (the SemiAnalysis report places the cache in the 44 GB, in the chapter's open question).
Resolution: delete "or 66 LP30 chips", or say that on the LPX the cache of the attention layers is held by the GPUs ([624]) so the capacity cost there moves to HBM and is not sized by this chapter.

**2. Rubric 2, 3, 26. SUBSTANTIVE.**
Location: "Batch, cost per token and ecosystem" ("Bandwidth is worth most at small batch"; "decode on that part stays under the bandwidth slope up to a batch of about 300 to 600"; WSE-3 "reaches the compute limit at a batch of a few").
Problem: The ridge arguments count only weight traffic, where intensity grows as 2B operations per byte. The chapter has now sized the KV cache at 33 GB per user at 100,000 tokens, and that traffic does not amortise with batch: each user reads their own cache every token. For Llama 3.1 70B at 16 bits and 100,000 tokens, ops per step are 1.4 x 10^11 x B and bytes are 140 GB + 32.8 GB x B, so intensity is 0.81 at B = 1, 2.3 at B = 5 and tends to 4.3 ops per byte as B grows (my arithmetic). That is far below the H100 ridge (about 295 to 590) and below the WSE-3 figure the chapter gives (about 6, or 3 dense). At long context, decode stays bandwidth-bound at every batch, so "the family wins less as batch grows" is conditional on short context, and T1 names context length as a determinant of fit. The T1 argument as written (batch only) is incomplete in the way the new sizing exposes; the artefact YAML also sets `kv_cache_included: false`, so the screening ceilings are short-context ceilings.
Resolution: add two sentences to the subsection: weight reads amortise over batch, the cache does not; at 100,000 tokens the intensity of the 70B case tends to about 4 ops per byte, so the batch argument holds for short context and weakens, for every design, at long context; the T1 verdict says fit depends on batch and context length.

**3. Rubric 3, 25. SUBSTANTIVE.**
Location: Proposition 1, first reading ("450 over a ceiling is a lower bound on the advantage over a real GPU ... at least 1.6 times against eight H200"); Answer in brief; Summary ("these are lower bounds on the advantage").
Problem: The step holds only if the 450 is what one stream receives. The chapter states in the same proposition that "the Cerebras source does not say whether its figures are per user" and, in the open question, that "450 is what one stream receives" is not established. A ceiling for one stream compared with an aggregate over several streams is not like with like (WRITING_PLAN 1.1, rule 3). The Answer in brief and Summary state the lower bound flatly.
Resolution: add "if 450 is a per-user speed (not stated)" in the reading, and a clause in the Answer in brief and Summary, or give the comparison as ratios of two numbers without "advantage".

**4. Rubric 1, 8, 25. SUBSTANTIVE.**
Location: Answer in brief ("Groq, the one other provider documented as SRAM-resident").
Problem: Proposition 3 says the sources "do not document that it serves this model from SRAM" and that the page does not state any provider's hardware. The headline sentence drops that qualification and reasserts, for Groq, the provider-level hardware attribution the chapter refuses for Azure, Baseten and SambaNova. It is the objection-2 logic of round 3 in the text the reader reads first. The Summary is correct ("11 providers whose hardware the page does not state").
Resolution: "Groq, whose first-generation design is documented as SRAM-resident (the sources do not say it serves this model from SRAM), was 1.3 to 10 times faster than 11 providers whose hardware the page does not state."

**5. Rubric 3, 26. SUBSTANTIVE.**
Location: Proposition 1, third reading ("This is an upper bound, since NVIDIA places only the feed-forward and expert layers on LPX"); YAML comment on `sram_rack_lpx`.
Problem: The reason points the wrong way. If only part of the 31 GB sits on the LPX, the time spent on the LPX part is smaller and its own ceiling is higher, not lower. The 1.24 million figure is an upper bound on the system because the attention layers on GPUs add time to every token, not because of how the weights are split. The same reason is right for chip counts (Table 6.2: fewer chips) and wrong for the speed ceiling.
Resolution: "an upper bound on the system, since the attention layers on GPUs add time to every token and the cache is read there; the LPX share alone would have a higher ceiling". Align the YAML comment.

**6. Rubric 3, 27. SUBSTANTIVE.**
Location: Hansa Mutual paragraph ("On those inputs the family is not a candidate for the fixed estate").
Problem: The inputs are 54 to 108 kW rated per replica. The profile (`docs/EXAMPLE_ORGANISATIONS.md`) states a "fixed-size inference estate" in German colocation and no size, power budget or rack density, and the paragraph adds none. A verdict needs a comparison; none is made. The sentence reads as a finding of the chapter about Hansa.
Resolution: state what is missing: "the profile gives no power or space budget, so the screening cannot reject the family for the estate; at 54 to 108 kW per replica the question for Hansa's colocation provider is the rack density it supports and whether liquid cooling is offered (Chapter 21)". Keep "illustrative".

**7. Rubric 25, 26. SUBSTANTIVE (lowest).**
Location: Proposition 4 ("750 MW at 27 kW per system is at most about 27,800 systems (book's arithmetic)").
Problem: 27 kW is a maximum per system (datasheet), so if the 750 MW were system draw the quotient is a lower bound on the count; if the 750 MW includes cooling and conversion, the count is lower. "At most" holds only under the second boundary, which the chapter does not state and the sources do not give. A derived number must state its boundary (items 25 and 26).
Resolution: "about 28,000 systems if the 750 MW were drawn by systems at their 27 kW maximum; fewer if it includes cooling and power conversion; the boundary is not stated in the filings".

## Cosmetic objections

**8. Rubric 29. COSMETIC.** Proposition 3 opens "falls in five groups" and four are labelled (provider-level, audited, peer-reviewed, press tests; the vendor-claims sentence sits inside the last). Say four, or label the fifth.

**9. Rubric 23. COSMETIC.** Open question: "the only Cerebras speed read for a dense model". Proposition 1 reports 1,800 tokens per second for the Llama 3.1 8B (dense). Write "for a 70B-class dense model".

**10. Rubric 1, 23. COSMETIC.** Answer in brief: "every reported speed sits far below it". The SN40L reports (114, 129, 132) sit above its HBM ceiling (35.6 to 39.5), by speculative decoding. Write "every reported speed of an SRAM-resident design".

**11. Rubric 1. COSMETIC.** Answer in brief against Summary: the FPGA clause lacks "with near parity per watt" (the Summary also states it without "at rated power, not measured"); "one half stays open" is unclear when T1 and T0 are both qualified; "no system price or cost per token was found" sits beside a price per task in Table 6.3 and a card price in Table 6.4 (write "no system price or price per million tokens"); "a long-context KV cache" lacks "100,000 tokens, 16-bit cache assumed".

**12. Rubric 4, 26. COSMETIC.** Table 6.3 reading: the "3.7" lower end of the range uses the headline for SambaNova (374); the chapter itself says the plain mean of its four workloads is 418, which would give 1,403 / 418 = 3.4. Say that the lower end is 3.4 to 3.7 depending on the definition, or that the headline is used throughout.

**13. Rubric 6, 21. COSMETIC.** Heading "Batch, cost per token and ecosystem" promises ecosystem, which the subsection does not treat (it is in the scope sentence only); retitle "Batch and cost per token".

**14. Rubric 3, 26. COSMETIC.** Counter-position, reason 1: after sizing, the paragraph concludes "Adding chips does meet the need ... and no price was found". That concedes the counter-position's point, yet the paragraph opens by calling the cache "what makes adding chips costly". Say "multiplies the chip count" and state that the reason is about footprint, with cost unsettled; or reorder so the concession comes first.

**15. Rubric 8, 11. COSMETIC.** Proposition 4 and 6 and the Nordvik paragraph: "contracts for hosting in Norway and Finland" and "Finland" as in-Union hosting. The source says "additional capacity in Norway and Finland" (fact-check A10); that this is service for European customers is not shown. Use "capacity" and "not shown to serve European customers".

**16. Rubric 8. COSMETIC.** Summary: "LPX expansion for Groq's customers in 2027". The letter says Groq will expand with LPX and Vera Rubin systems; "for Groq's customers" is added.

**17. Rubric 28. COSMETIC.** Prose is about 6,380 words by my count (6,290 by the round-2 script) against the guide's 5,500 (the stricter limit; the plan allows 7,000). Item 28 is not on the substantive list, but the limit has not been met in four rounds. The Answer in brief is about 270 words and repeats the Summary; a decision on the length limit for Chapter 6 belongs in the editor's pass or in the brief.

**18. Rubric 16. COSMETIC.** The *expected* hierarchy rests on two documented pairings and is honest about it and about its falsifier. The paragraph does not weigh the contrary evidence it cites elsewhere: the contracted 750 MW and the CS-4 are wafer-scale SRAM-resident designs (by the analyst). Add one clause so the label is weighed, not only based.

**19. Rubric 21. COSMETIC.** The Summary ends on a pointer to Chapter 7. The reader's action is in the YAML decision rule and in the organisation paragraphs; one closing sentence in the Summary would carry it (ask for a measured result at stated model, precision, context length and concurrency; set the review point at the first audited result from a vendor of the family). Also "memory fit decides" (Summary, last sentence) wants "determines", and "up to 140 to 280" wants "from 140 to 280".

**20. Rubric 4, 10, 13. COSMETIC (carried; all open in `open_issues_06.md`).** Groq papers read at abstract level only (622, 623); Chapter 2 definitions not yet written (the term "binding constraint", the two senses, the token ledger must be re-checked against it); source 716 lives in `bibliography_07.md` and must stay; links to `29_references.md#source-6xx` do not resolve until integration. Repetition remains in the Groq licence (outline, Table 6.5, Proposition 4, counter-position) and the SambaNova 114 and 132 figures (Proposition 1, Table 6.4, Table 6.4 limitation).

## Rubric items checked and found satisfied

Items 5 (scope now covers ecosystem and RISC-V), 7 (superlatives only as derived from the table or in titles), 9, 10 (apart from 20), 11 (as-of dates on every table; "n.d." where the page is undated), 13 (74 distinct cited IDs, 74 Sources entries, labels equal to bibliography entries, no placeholders), 14 (earlier volumes cited only for series conclusions), 15, 17 (conclusions in headed sections), 18 (no legal statement needing an article), 19 (no uplift; d-Matrix role removed), 20 and 21 (T1 and T0 tested, T2 and T5 touched, stated in the opening and Summary), 22 (not for this chapter), 24 (no model anthropomorphism), 27 (structure complete; YAML parses and recomputes; identifiers follow the profile pattern), 29 (no em-dashes or en-dashes; British English; sentence-case headings), 30 (diagram unchanged, within limits). Round-3 date and label points are resolved: past dates stated as past, future items labelled *expected* with a basis.

## Counts and verdict

7 SUBSTANTIVE (1 to 7), 13 COSMETIC (8 to 20). By rubric: items 3, 23, 25, 26 (objections 1, 5), 2, 3, 26 (2), 3 and 25 (3), 1, 8, 25 (4), 3 and 27 (6), 25 and 26 (7).

VERDICT: CANNOT CLOSE. Seven substantive objections remain. None reopens the argument and each is a sentence or two, but two are new errors introduced by the round-3 additions (1 and 2, from the KV-cache sizing, which is arithmetically correct and misapplied), one is a residue of round 3 that was fixed in the body and not in the Answer in brief (4), and one is a residue of round 3 objection 4 whose premise the chapter itself denies (3). Objections 5, 6 and 7 are derivation or boundary points of the kind the stop rule counts. The cosmetic items can go to the editor pass. Round 5 can close if these seven are fixed, the fact-check of the new sentences finds no mismatch, and the editor's pass is applied (rounds completed: 4 of at most 6).
