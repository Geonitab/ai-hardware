# Critic report, Chapter 6, round 2 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md` (as at commit 0fa0ce2, "Revise Chapter 6 (round 1 revision)"). Checked against `research/QUALITY_RUBRIC.md` (items 1 to 30), `research/WRITING_PLAN.md` sections 0.1, 1, 1.1 and the Chapter 6 brief, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `research/claims_06.md`, `research/open_issues_06.md`, `research/critic_06_round1.md` and `research/revision_06_round1.md`. The chapter was not edited. Factual re-verification of sources is for the fact-check agent, except where flagged.

Totals: 24 SUBSTANTIVE, 12 COSMETIC (36 objections).

## Part A. Round-1 objections checked against the text

I did not accept the revision log. Result: 31 of 31 round-1 objections are addressed in the text; 27 are fully resolved. Four are resolved only in part, and each leaves a residue that is raised again below.

| Round 1 | Status in the text | Residue |
|---|---|---|
| 1 (proposition 7 premises) | Resolved. "Open question" names both premises and the operating-point rival. | The T0 verdict still draws a conclusion about "the layer" (objection 3 below). |
| 2 (bound as law) | Resolved. Bound qualified, SN40L check shown (35.6 to 39.5 against 114). | NVIDIA's 3,431 tokens/s is not tested against the same bound (objection 22). |
| 3 (SambaNova as SRAM evidence) | Resolved in Proposition 1. | SambaNova is still counted as "SRAM-based" in Proposition 3 and the Answer in brief (objection 2). |
| 4 (GPU baseline) | Partly. 2, 4, 8 H100 at 16 bits now shown. | The baseline is still H100 only, two generations old at the as-of date (objection 5). |
| 5 (snapshot reading) | Resolved in wording. | The metric choice carries the argument and the decode-isolating metric was not read (objection 1). |
| 6 (question) | Partly. First half declared unanswered. | The question still promises "price" (objection 19). |
| 7 (counter-position) | Resolved. Cerebras answered; Tenstorrent removed. | "Strongest commercial case" is an unsupported superlative (objection 18). |
| 8 (Table 6.2 split) | Resolved. | The LPX row still counts all weights in SRAM against the chapter's own description of how NVIDIA deploys it (objection 6). |
| 9 to 11 | Resolved. Graphcore named; SRAM scaling moved to "unsettled"; "pivoted" deleted. | None. |
| 12 (binding constraint) | Partly. Defined once and held. | The definition is narrower than the plan's canon (objection 4). |
| 13 to 20 | Resolved. T1 stated as "supported by argument"; Nordvik arithmetic fixed; labels added; Register test regraded E5. | New grading rule is itself inconsistent (objection 15); some labels are now stale (objection 10). |
| 21 (repetition) | Partly. Duplicate table rows removed. | Prose repetition remains (objection 29). |
| 22 (out-of-class items) | Resolved. | Etched and Axelera remain marginal to scope (objection 31). |
| 23 to 31 | Resolved. | None that matter. |

## Arithmetic recomputed (all derived numbers)

Reproduce: 3,350 / 70 = 47.9; 6,700 / 140 = 47.9; 13,400 / 140 = 95.7; 26,800 / 140 = 191.4; 84 PB/s / 140 GB = 600,000; 21 PB/s / 140 GB = 150,000; 28.8 / 810 = 35.6; 32 / 810 = 39.5; 450 / 191.4 = 2.35 (2.4) and 450 / 95.7 = 4.70; 114 / 39.5 = 2.9 and 114 / 35.6 = 3.2; 600,000 / 450 = 1,333 and 150,000 / 450 = 333; 140 GFLOP x 450 = 63 TFLOP/s = 0.0126 per cent of 500 PFLOPS; Table 6.2 counts (140, 280; 304, 607; 78, 156; 2, 3 SN40L at 68.7 GB; 3, 5 Blackhole; 1, 2 H100); 810 / 44 = 18.4 so 19 wafers; 288 / 44 = 6.5; 16 x 520 MiB = 8.7 GB and 16 x 64 GiB = 1,100 GB; 4 x 27 = 108 kW; 2 x 55 = 110 kW; Table 6.3 ratios (3.3 / 0.9 = 3.7; 4.2 / 0.9 = 4.7; 14.3 / 0.9 = 15.9; 32.9 / 0.9 = 36.6; 0.76 / 0.0727 = 10.5; 4.2 / 3.3 = 1.27; 5.3 / 3.3 = 1.6); 8 listed + 6 omitted = 14 providers, 13 others, 11 other than Groq and SambaNova; FPGA ratios (300 / 76.8 = 3.9; 485 / 404 = 1.2; 3,350 / 820 = 4.1; 820 / 190 = 4.3; 3,350 / 700 = 4.8); YAML units and ceilings (47.9, 600,000, 35.1 from 3 x 820 / 70) and margins over 20 (2.4, 30,000, 1.8).

Reproduce only with a stated assumption, or carry false precision: the YAML LPX ceiling 571,429 (objection 17); ratios to three figures from a denominator of 0.9 (objection 30). Prose word count by my script (tables, code, citations, Sources excluded): 6,950. The guide's range is 3,600 to 5,500 and the stricter applies; the plan ceiling is 7,000. The count rose from about 6,800 in round 1.

## Substantive objections

**1. Rubric 4, 25, 26. SUBSTANTIVE.** (A vendor of Groq or SambaNova raises this first.)
Location: Proposition 3, Table 6.3 reading ("Second, the snapshot separates one provider and not a class"); Answer in brief ("two other providers of the class sit close to GPU-based ones").
Problem: The argument that the snapshot cannot show the architecture is the cause rests on time per task, a metric that mixes decode speed with reasoning length, queueing, time to first token and network path (the chapter says so for time to first token). The metric that isolates decode, output tokens per second per provider, was not read ("Tokens per second per provider could not be read"). `claims_06.md` open item 1 records a search snippet that attributes about 1,7xx to 1,8xx tokens/s to Cerebras, about 700 to 760 to SambaNova and about 470 to Groq on this model; unverified. If those figures are right, Groq and SambaNova are far above GPU providers on the decode metric and the chapter's "close to GPU-based" reading is an artefact of the metric chosen. The chapter's central question (first half) is left unanswered when the answer sits on a public page.
Resolution: open the Artificial Analysis page chart or record a dated screenshot and add output speed per provider to Table 6.3; if unreadable, say that the "class not separated" reading holds for time per task only and is not a reading of decode speed. Record the failure in `open_issues_06.md` and in the Answer in brief.

**2. Rubric 23, 25. SUBSTANTIVE.**
Location: Proposition 3, "Groq and SambaNova, the other two providers whose vendors sell SRAM-based hardware"; Answer in brief ("two other providers of the class").
Problem: Proposition 1 and Table 6.2 state that SambaNova's 405B weights sit in HBM and call the SN40L an "HBM tier" design. Proposition 3 then counts SambaNova as one of two SRAM-based comparators whose closeness to GPU providers undermines the architecture reading. A tiered, HBM-resident design finishing close to GPU providers is the expected result and says nothing about SRAM. Only Groq tests the SRAM reading, which leaves one comparator, not two.
Resolution: describe SambaNova as tiered (SRAM, HBM, DDR) in this paragraph and the Answer in brief, and state that the snapshot has one SRAM-resident comparator (Groq) and that the model served by each provider is not documented as SRAM-resident.

**3. Rubric 2, 21, 26. SUBSTANTIVE.**
Location: Open question (last paragraph: "off-chip bandwidth is not the layer the reported speeds approach"); Summary ("in the Chapter 2 sense, off-chip bandwidth is no longer the layer that the reported speeds of this class approach").
Problem: The chapter's own bound says that under batching the limit applies "to each stream, not the total". On the operating-choice reading, many concurrent streams share each wafer, so per-stream speed is low by design while aggregate bandwidth (on-chip) may be fully used. Then per-stream speed tells nothing about which layer limits the system, and the binding constraint of the system is not shown to have moved. The T0 verdict "supported in part" draws a system-level conclusion from a per-stream figure that, by the chapter's own account, cannot support it. A speed far below a ceiling shows only that the ceiling is not what sets that speed; it does not show that a different layer binds, and the chapter admits it cannot name one.
Resolution: restate the T0 finding as "the evidence is consistent with the off-chip ceiling no longer setting per-stream speed; whether any layer binds the system is open", and downgrade T0 from "supported in part" to "open on this evidence, with the bandwidth ceiling moved by specification".

**4. Rubric 23. SUBSTANTIVE.**
Location: opening paragraph ("the layer that limits the speed of a given system now; capacity ... is not called the binding constraint").
Problem: The plan's canon (0.1) defines the binding constraint as "the layer that limits a given system or generation now", and T0 lists "memory bandwidth and capacity (L2 Memory)" as one stage. The chapter narrows the definition to speed and removes capacity, which departs from the canon that Chapter 2 is to define and from T0's wording. A reader of Chapter 26 will find capacity inside T0 and outside this chapter. The chapter also decides for itself that the layer is not named "capacity" while arguing that capacity is what the price of SRAM is.
Resolution: follow the canon: binding constraint = layer that limits a given system; say that for decode speed it is bandwidth and for deployable model size and cost it is L2 capacity, both L2, and that the chapter tests the speed sense. Check Chapter 2's final text before print.

**5. Rubric 3, 25. SUBSTANTIVE.** (A GPU vendor's first objection.)
Location: Table 6.1 and the first reading ("the like-for-like GPU baseline for a 16-bit 70B model"); Summary ("2.4 to 4.7 times the four- to eight-H100 ceiling").
Problem: The baseline is the H100 SXM (3.35 TB/s, 2022), compared with a 2026 wafer service and a 2026 SRAM rack. NVIDIA's current parts (H200 at 4.8 TB/s, B200 at about 8 TB/s per GPU, as I recall the datasheets; not in the bibliography and not checked here) lift the same ceiling: 8 x 4.8 / 140 = 274 and 8 x 8 / 140 = 457 tokens/s, which is level with the reported 450. The advantage "of a few times" therefore depends on the choice of GPU generation, and the chapter does not say that the baseline is two generations old. The opposite error is also possible (the H100 is what most providers in Table 6.3 deploy), so the chapter should state the choice, not leave it implicit.
Resolution: add one row for the current GPU generation from a datasheet added to the bibliography (verify first), or state in the reading that the H100 is an older baseline, that newer parts raise the ceiling in proportion to their bandwidth, and that the advantage is stated against that baseline only. Ask Chapter 4's owner for the canonical GPU figures.

**6. Rubric 3, 25, 26. SUBSTANTIVE.**
Location: Table 6.2 row "NVIDIA Groq 3 LP30" and the outline text ("the LPX takes the feed-forward and expert layers of the decode loop, Rubin GPUs prefill and decode attention"); Summary ("140 to 280 chips of the newest SRAM design"); Hansa ("one to two racks of 256 chips per 70B-class replica").
Problem: The chapter's own description of the NVIDIA design places only the feed-forward and expert layers on LPX. Table 6.2 counts the whole 70 GB or 140 GB in LPX SRAM, a configuration that NVIDIA's cited page does not describe. The chip and rack counts, the Summary range and the Hansa colocation demand all inherit this. A NVIDIA reader will say that the count overstates the SRAM needed in the product as sold.
Resolution: label the LPX row "all weights in SRAM (hypothetical; NVIDIA places attention on GPUs)" and, if the split is documented, give the fraction of parameters in feed-forward and expert layers and the resulting chip count; or remove LPX from the minimum-units table and say why. Reword the Summary and Hansa range.

**7. Rubric 17, 21, 23. SUBSTANTIVE.** (Summary claim not matched by the body.)
Location: Summary, second paragraph ("the designs of the class that sell today pair SRAM with a larger tier"); Proposition 4 ("hybrids throughout").
Problem: Cerebras is named as the strongest commercial case and is counted in Table 6.2 as SRAM-resident (4 wafers for 140 GB, which the chapter checks against the analyst). Groq's first-generation service is SRAM-only by the 2020 and 2022 papers. Neither pairs SRAM with a larger tier in the sources opened. The Summary generalises from LPX, SambaNova and Corsair to the class.
Resolution: "most of the newer products (LPX, SN40L, Corsair, Blackhole) pair SRAM or on-chip memory with a larger tier; Cerebras inference is documented as SRAM-resident only through an analyst".

**8. Rubric 16, 17. SUBSTANTIVE.**
Location: end of "The counter-position ... what this book concludes" ("the end state for decode is more likely a hierarchy ... That is the book's reading"); Summary ("fabric or software may limit speed next (the book's reading)"); Figure 6.1 box G.
Problem: Both are statements about the future ("end state", "next") that carry none of the three labels, and the author's own projections are confined to the concluding chapters (CLAUDE.md, rubric 17). "Is more likely" is a forecast with no basis named. The caption's "book's reading" is not one of the three labels.
Resolution: label each (*expected*, on the evidence that every current product pairs tiers, or *speculation* for "fabric or software next") and name the basis, or restate in the present tense as a finding about current products ("every product with a stated capacity plan today uses a tier") and leave the end state to Chapter 26.

**9. Rubric 2, 5, 27. SUBSTANTIVE.**
Location: Nordvik paragraph ("European hosting is only announced or signed capacity (Helsinki, Norway, Finland)").
Problem: Proposition 6 reports EPCC's four CS-3 systems in service from 8 April 2025 and LRZ's CS-2 (status unverified). The sentence contradicts the chapter's own section. It holds only as "within the Union": EPCC is in the United Kingdom, and the chapter says "the United Kingdom is in Europe but not in the European Union". A Swedish authority's residency rule depends on that distinction, and the paragraph does not draw it.
Resolution: "within the Union, hosting in the evidence is only announced or signed capacity; EPCC in the United Kingdom is in service, outside the Union and so subject to the residency question for records".

**10. Rubric 16. SUBSTANTIVE.**
Location: Table 6.4 (CS-4: "first shipments 'this quarter'"; Etched "this summer"); Summary ("CS-4 shipments ... *expected*").
Problem: CS-4 was announced on 18 August 2026 with shipments "this quarter" (Q3, ended 30 September). At the as-of date of 4 December 2026 that statement is past, and the chapter has read Cerebras's Q3 release of 12 November 2026 (source 616). "Expected" is the wrong label for a date that has passed; the question is whether shipments were reported, which is *observable*. The same applies to Etched's undated "this summer", which cannot be labelled expected without a date.
Resolution: state what the Q3 release says about CS-4 (shipped, or silent), relabel as observed or "not confirmed", and remove CS-4 from the Summary's expected list unless a future date is stated. For Etched, label "undated; no basis for a future label".

**11. Rubric 4, 25, 26. SUBSTANTIVE.**
Location: Proposition 3, Table 6.3 (gpt-oss-120b (high)); Table 6.4 Cerebras row ("one reasoning model").
Problem: The model is named but its size, architecture and precision are not. It is a mixture-of-experts model, so the book's own bound (which "does not hold for a mixture-of-experts model") does not apply, and its weights are not the 70B dense case of Tables 6.1 and 6.2. The E1 snapshot and the arithmetic of the chapter therefore describe different workloads and the reader cannot connect them. The Answer in brief joins the 3.7 to 37 times to the 70B capacity story without saying so.
Resolution: state total and active parameters and precision from a cited source added to the bibliography, say that Tables 6.1 and 6.2 do not describe this model, and, if possible, add the units needed for it.

**12. Rubric 2, 25. SUBSTANTIVE.**
Location: Open question; Table 6.1 reading ("the 330 to 1,300 times by which the reported speed falls below the wafer ceilings").
Problem: The 450 tokens/s figure is from the August 2024 launch (Llama 3.1 70B, 28 months before the as-of date). The analyst report that supplies the four-wafer sharding and pipeline reading is of 2026; the E1 snapshot is of a different model in 2026. The chapter notes that the 2026 statement "may describe a different deployment" but the gap, the open question and the Summary are still built on the 2024 speed. No 2026 Cerebras tokens-per-second figure for any model is given.
Resolution: state the age of the figure wherever the gap is quoted (including the Summary), say that no later vendor or independent speed was read, and add the later figure if the page in objection 1 supplies one.

**13. Rubric 4, 17, 25. SUBSTANTIVE.** (An FPGA vendor's first objection.)
Location: Proposition 5 heading and list item 5 ("FPGAs win at batch 1 and in niches"); "FlightLLM (2024) is the nearest peer-reviewed study of LLM decode"; "the FPGA evidence for LLMs compares compressed models with GPUs of 2020 and earlier".
Problem: The heading asserts a win; the strongest case section ends "The case is open, not refuted", and the evidence is a vendor-written 2018 paper on RNNs on pre-production silicon and one paper against GPUs from 2020 or earlier. "Nearest" and "the FPGA evidence for LLMs" claim a complete search that the chapter does not describe; peer-reviewed multi-FPGA text-generation appliances (for example DFX at MICRO 2022; I recall it, not checked) and commercial FPGA-based LLM inference start-ups exist and are not mentioned or excluded. The chapter's closing claim therefore generalises from two papers.
Resolution: retitle ("FPGAs show low batch-1 latency in niches; the LLM case is open"), state the search scope (which databases and terms) and what was not examined, and either cite the further papers after verification or delete "nearest" and the sentence that generalises.

**14. Rubric 4, 17. SUBSTANTIVE.**
Location: Proposition 5, last paragraph ("These facts say that large buyers and vendors chose GPUs for data-centre inference"); "The vendor record is a retreat from the data-centre accelerator card".
Problem: The sources record discontinuations and a retirement without reasons (the chapter says Microsoft "gives no reason"). Product-line consolidation, supply or a shift to other FPGA families are equally consistent. "Chose GPUs" is a causal claim, "retreat" is the book's judgement, and the V80 is still on sale (the chapter says so). The Altera row of Table 6.5 (51 per cent sold to Silver Lake) is shown but never read in the prose.
Resolution: "are consistent with" and list the alternative explanations; delete "chose"; either use the Altera row (it concerns ownership of the FPGA maker, not demand) or remove it from Table 6.5.

**15. Rubric 9, 23. SUBSTANTIVE.**
Location: Table 6.5 caption ("Rule for filings: a regulated filing by a third party to a transaction (the Intel Form 8-K) and a public body's text are E2; a company's own results release ... is vendor-reported (E4)"); Table 6.4 EuroHPC and Leibniz rows (E2).
Problem: The rule rewrites the grade definitions, whose home is Chapter 2 (E2 is a standard, regulator's text or peer-reviewed paper). Intel is a party to the transaction, not a third party, so its 8-K is a company's own statement of the same kind as Cerebras's release, yet is graded E2 against E4. The Cerebras 10-Q (source 615) is a regulated filing by the company itself and is not graded under the rule. A public body's own press release about its own contract is a statement, not a standard or a regulator's text.
Resolution: grade by the canonical definitions: company statements and filings of the company about itself E4; a regulator's text or a standard E2; delete the new rule, or agree it with the owner of Chapter 2 and apply it to the 10-Q. Re-grade the Intel, EuroHPC and Leibniz rows accordingly.

**16. Rubric 4, 8, 25. SUBSTANTIVE.**
Location: Proposition 3 ("the three fastest providers are the three most expensive per task"); Summary ("at the highest cost (E1)"); Table 6.3 caption ("they leave every ratio below unchanged").
Problem: The cost of the six omitted providers is not shown ("The eight rows are those for which all three columns were read"). The caption protects the time ratios but not the cost ranking, and the Summary says "highest cost" against 13 others. The claim holds only among the eight rows as listed, unless the six omitted costs were read (round 1 recorded cost for ten).
Resolution: read the cost of the omitted providers and say how many have a recorded cost, or restrict the sentence and the Summary to "the highest of the providers with a recorded cost".

**17. Rubric 26. SUBSTANTIVE.**
Location: YAML artefact, `sram_rack_lpx` (`bandwidth_gb_s_per_unit: 40000000`, `units: 1`, `ceiling_tokens_s: 571429`); Table 6.4 limitation for LPX.
Problem: The artefact uses the 40 PB/s rack figure that the chapter itself flags as inconsistent with 256 x 150 TB/s = 38.4 PB/s. It also attributes the whole rack's bandwidth to a 70 GB model that fits in 140 of the 256 chips (21 PB/s, a ceiling of 300,000 if weights sit on 140 chips; 548,571 if spread over all 256 at 38.4 PB/s). The value is therefore neither the vendor's figure reconciled nor the book's recomputation, and it is not derivable by the stated rule in the file ("ceiling = units x bandwidth / 70 GB").
Resolution: use 38.4 PB/s with the assumption that weights are spread over all chips of the rack (548,571), or 150 TB/s per chip over the chips used (300,000), and say which; recompute the margin (27,429 or 15,000 times the target).

**18. Rubric 7. SUBSTANTIVE.**
Location: Proposition 4 ("Cerebras is the strongest commercial case"); counter-position ("Cerebras is the strongest commercial case of the class"); Proposition 5 ("The strongest case for the FPGA").
Problem: "Strongest" has no stated measure. The comparison is a backlog (contracted, unaudited by delivery) against valuations and a raise (different units). The counter-position relies on the phrase to carry its commercial case, and the chapter then says the backlog is not delivered capacity.
Resolution: "reports the largest contracted backlog among the companies of Table 6.5, USD 26.1 billion (E4)", with the basis stated, or drop the superlative; keep "the strongest case" only for the book's own construction of an argument, and say so.

**19. Rubric 1. SUBSTANTIVE.**
Location: Research question ("what do they cost in capacity and price"); Answer in brief ("The price is capacity").
Problem: The question promises a price. The chapter's price evidence is the cost per task of one E1 snapshot (a service price, T2) and one card list price (Tenstorrent). No system price for a wafer, LPX rack or SN40L node is given, and the Answer in brief substitutes capacity for price. The question cannot be answered from the evidence as worded.
Resolution: "what do they cost in capacity and, where a price was found, in price per task"; and say in the Answer in brief that no system or per-token cost was found.

**20. Rubric 23. SUBSTANTIVE.**
Location: opening ("the workload classes W3 Decode"), then throughout ("this class", "the class", "the record of the class", "the class is sold on latency").
Problem: "Class" is a defined term in the book (workload class, W1 to W5). The chapter also uses "the class" for the family of architectures it covers, in both senses within the first paragraph and in the Summary. A board reader will take "this class" as a workload class.
Resolution: use "family" or "group of designs" for architectures and keep "workload class" for W1 to W5.

**21. Rubric 23. SUBSTANTIVE.**
Location: opening ("capacity, the number of chips needed to hold a model"); Proposition 4 ("700 gross megawatts of data-centre capacity", "live capacity", "capacity for Groq's customers"); Proposition 6 ("hosted capacity in Europe"); Summary ("LPX capacity for Groq's customers").
Problem: "Capacity" is defined as memory capacity (bytes needed to hold weights), then used for compute or power capacity (MW, capacity ramping, hosted capacity). The two are different quantities, and the chapter's argument ("the price is capacity") depends on the first.
Resolution: "memory capacity" for the defined sense throughout; "installed power (MW)" or "service capacity" for the second.

**22. Rubric 26. SUBSTANTIVE.**
Location: Proposition 1 (NVIDIA 3,431 tokens/s on Gemma 4 31B at 100K context, "per user").
Problem: The chapter applies its own bound to Cerebras and SambaNova but not to the one speed that is stated as per user and comes from a 2026 system. At 31 GB of 8-bit weights and a rack bandwidth of 38.4 PB/s the weight-read ceiling is about 1.2 million tokens/s (if dense; the model type is not stated), more than 300 times the reported figure, so the same gap that the open question treats as a Cerebras puzzle appears in the second vendor. Long context (a 100K-token KV cache) is the obvious candidate and is not discussed.
Resolution: apply the bound to the LPX figure, or say why it cannot be applied (model type, precision, rack share not stated), and mention that the gap is not specific to the wafer.

**23. Rubric 8, 25 (re-check). SUBSTANTIVE if wrong.**
Location: Proposition 2 ("an SRAM block density of 38.1 Mb/mm² for TSMC N2 and Intel 18A").
Problem: The same density is given for two processes. I recall different values for the two at ISSCC 2025 (about 31.8 Mb/mm² for Intel 18A), unchecked here; `claims_06.md` 6C-28 and open item 8 record a cell and macro mix-up risk and that only the secondary article was opened. A matching figure for two firms is exactly what an error in a secondary source looks like.
Resolution: re-open source 660 for each firm's figure, or drop the density and keep only "particularly difficult to shrink SRAM".

**24. Rubric 17, 21. SUBSTANTIVE.**
Location: Summary ("large contracted demand and a licence to NVIDIA on one side, continuing capital needs and discontinued FPGA cards on the other").
Problem: "Continuing capital needs" restates the reading that Proposition 4 says has no baseline ("Raising capital is normal for chip companies"); "discontinued FPGA cards" is a different class of design from the SRAM family. The Summary weights the two sides by items the body does not hold equal.
Resolution: "capital raised by every independent company, a subsidiary status for one, and no baseline against which to judge that"; keep FPGA record in the FPGA sentence.

## Cosmetic objections

**25. Rubric 8. COSMETIC.** Location: worked example ("the rack rated at 55 kW for two systems means two racks"). The 55 kW rack rating is in ledger row 6A-05 (source 601) but the sentence has no inline citation. Add `([601, ...])`.

**26. Rubric 5, 6. COSMETIC.** Location: Etched in the outline and Table 6.4, and Axelera in Proposition 6. The chapter's Scope excludes in-memory designs (Chapter 8) and Etched is not shown to be SRAM-centric or dataflow (no figure, "None verified"). Reduce to one clause each or move to the chapter that owns them.

**27. Rubric 25. COSMETIC.** Location: Proposition 3 ("the attribution to Cerebras, Groq and SambaNova hardware is the vendors' (E5)"). A vendor's statement about its own hardware is E4 under the canon. Regrade or remove the grade.

**28. Rubric 27, 21. COSMETIC.** Location: Hansa paragraph. (a) The price per task of Table 6.3 is the price of an Intelligence Index task, not of a claim handled, so it is not a comparator for "cost per claim". (b) Table 6.2 is said to show what the colocation estate would need but gives no kW; rack power for LPX is not in the sources (ledger open item 5) and the paragraph gives kW for wafers only. (c) For a grid engineer, 750 MW and 700 MW of "gross" capacity are not converted into systems (750 MW / 27 kW is at most about 27,800 CS-3 systems before cooling and conversion losses, an upper bound that tests the scale of the claim). Say that LPX power was not found and that the comparison is illustrative.

**29. Rubric 6. COSMETIC.** Location: repetition. The SemiAnalysis pipeline-sharding reading appears in the outline (Cerebras paragraph) and again in the Open question. "Contracted, not delivered" appears in Proposition 4, the counter-position and the Summary. The SambaNova 114 figure appears in Proposition 1, Table 6.1 (row and caption), the reading, Table 6.4 and the Summary. The Groq licence appears in the outline, Table 6.5, Proposition 4, the counter-position and the Summary. The opening of Proposition 1 re-explains decode intensity and the memory-wall growth rates, of which the home is Chapter 2 or 3; keep one sentence and a pointer. Keep each fact once.

**30. Rubric 26. COSMETIC.** Location: Table 6.3 reading. Ratios of 36.6 and 15.9 are given to three figures from a denominator of 0.9 minutes, which is a one-decimal rounding (0.85 to 0.95). Quote "about 4 times" and "about 37 times (35 to 39)" or state that the ratio carries about 6 per cent uncertainty.

**31. Rubric 25. COSMETIC.** Location: Table 6.1 first WSE-3 row and the reading. A "ceiling" of 600,000 tokens/s is 1.7 microseconds per token, which the chapter itself says no hop latency allows. Label that row "specification arithmetic, not a plausible speed" or drop the parallel row, since the only sharding source describes the pipeline reading.

**32. Rubric 7, 25. COSMETIC.** Location: Proposition 4, Groq. The chapter reports a licence (Groq, December 2025) and a later statement of the prior company having "exited to NVIDIA for $17 billion". The two wordings differ in kind (licence and hiring against an exit) and the chapter does not say which the reader should take, only that the figure is Groq's. State the conflict in one clause.

**33. Rubric 12, 25. COSMETIC.** Location: Nordvik paragraph ("none did in three rounds"). The qualifier "on the press lists of submitters" is dropped; restore it.

**34. Rubric 27. COSMETIC.** Location: artefact id HWD-NR-0602. In `docs/EXAMPLE_ORGANISATIONS.md`, HWD-NR-NNSS denotes a hardware demand profile; a screening record under a profile is a different record type. Give it its own illustrative id or state that it is a sub-record of HWD-NR-0601.

**35. Rubric 23. COSMETIC.** Location: Table 6.2 ("NVIDIA Groq 3 LP30") against the text ("Groq 3 LPX", "LPU accelerators" in the quotation). LP30 is never introduced in prose. Say once that LPX is the rack, LP30 the chip.

**36. Rubric 28. COSMETIC.** Location: whole chapter. 6,950 words of prose against the guide's 5,500 (stricter) and the plan's 7,000 ceiling, up from about 6,800 after a revision that removed material. Cuts that lose nothing: repetitions in objection 29, the Etched and Axelera detail in objection 26, and the FPGA niche paragraph reduced to its three sources in one sentence each.

## Rubric items checked and found satisfied

Items 5 (scope stated once, with the Europe search scope), 11 (as-of dates on every table), 13 (every cited ID is in Sources and vice versa; no invented source), 14 (references to earlier volumes are conclusions of the series only), 18 (no legal statement beyond instrument-level), 19 (no uplift), 24 (no anthropomorphism found: "reasoning", "finishing a task" and "the arithmetic does not wait" are descriptive), 27 (structure, usage-mode table headed "the book's reading", Nordvik and Hansa before the Summary; facts agree with `EXAMPLE_ORGANISATIONS.md`: no data centre, regional shared services, residency and procurement, German colocation, cloud inside the Union, AIDR range 1750 to 1799), 29 (British English, no em-dashes or en-dashes), 30 (figure has 7 boxes, labels short; box G is labelled the book's reading). Items 12 and 20 are for the fact-check and Chapter 1.

## Counts and top five

24 SUBSTANTIVE, 12 COSMETIC. By rubric: items 23 (objections 2, 4, 15, 20, 21, 35), 25 and 26 (1, 5, 6, 11, 12, 16, 17, 22), 16 and 17 (7, 8, 10, 14, 24), 3 and 4 (5, 6, 13), 1 (19), 7 (18).

Top five, in order:
1. Objection 1: the decode-isolating metric was not read, and the "class not separated" argument rests on time per task.
2. Objection 2: SambaNova is counted as an SRAM comparator while the chapter shows its weights in HBM.
3. Objection 3: the T0 verdict draws a system-level conclusion from per-stream speed that the chapter's own bound disallows.
4. Objection 5: the GPU baseline is two generations old at the as-of date and a current part is level with the reported 450.
5. Objection 6: the LPX capacity count (and the Summary and Hansa ranges built on it) assumes a pure-SRAM configuration that the chapter's own description of NVIDIA's design contradicts.
