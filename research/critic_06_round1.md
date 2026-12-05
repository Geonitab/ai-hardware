# Critic report, Chapter 6, round 1 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md`. Checked against `research/QUALITY_RUBRIC.md` (items 1 to 30), `research/WRITING_PLAN.md` sections 0.1, 1, 1.1 and 2.1 (Chapter 6 brief), `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `research/claims_06.md` and `research/open_issues_06.md`. Factual verification of sources is left to the fact-check agent. Classification follows rubric section 6.

Totals: 18 SUBSTANTIVE, 13 COSMETIC.

## Arithmetic recomputed (all reproduce unless stated)

- H100 ceiling 3,350 / 70 = 47.9 tokens/s; 10 GB spare. Reproduces.
- Table 6.1 counts (decimal GB; 220 MiB = 230.7 MB; 520 MiB = 545.3 MB): WSE-3 2 and 4 wafers; LP30 140 and 280; Groq-1 304 and 607; GC200 78 and 156; SN40L SRAM 129 and 257; SN40L HBM 2 and 3; Galaxy 12 and 23; H100 1 and 2. All reproduce. 810/44 = 18.4, so 19 wafers. Reproduces. 288/44 = 6.5. Reproduces.
- Wafer read time 35 GB / 21 PB/s = 1.67 microseconds; parallel ceiling 600,000; sequential 150,000; 600,000/450 = 1,333 and 150,000/450 = 333, so "330 to 1,300" reproduces. 140 GFLOP x 450 = 63 TFLOP/s; 63 / 500,000 TFLOPS = 0.013 per cent. Reproduces.
- Table 6.2 ratios: 3.3/0.9 = 3.7; 14.3/0.9 = 15.9; 32.9/0.9 = 36.6 (the text says 37); 0.76/0.0727 = 10.5. Reproduce.
- FPGA ratios: 300/76.8 = 3.9; 485/404 = 1.2; 3,350/820 = 4.1; 820/190 = 4.3; 3,350/700 = 4.8 GB/s per W. Reproduce.
- YAML: parses; 22 lines. Derived ceilings 47.9, 600,000, 571,429, 35.1 reproduce.
- Figures that do not reproduce or contradict the text: objections 2 and 14.
- Prose word count (tables, code, citations excluded): about 6,800.

## Substantive objections

**1. Rubric 2, 26 (argument step). SUBSTANTIVE.**
Location: "What the memory ceiling says, and what it does not": "held across four WSE-3 wafers, the number SemiAnalysis reports (E5)" and "This is the argument of proposition 7. When the weights are in SRAM, the bandwidth ceiling stops being the limit that the reported speeds approach."
Problem: Proposition 7 rests on two unsupported premises. (a) That the hosted service keeps the 70B weights resident in SRAM across four wafers. The chapter admits "the documents opened do not describe how the hosted inference service spreads a model across wafers" (ledger 6A open item 3: not documented). The four-wafer number is a 2026 analyst statement (E5) applied to a speed Cerebras reported in August 2024. (b) That the reported 450 tokens/s is a single-stream limit. The chapter itself says the sources "do not state batch or concurrency". A provider that serves many concurrent streams per wafer would show per-user speeds far below the batch-1 ceiling by design. The gap then reflects an operating point or utilisation choice, not "another limit binds".
Resolution: state both premises where proposition 7 is argued, add the operating-point explanation as a rival reading, and weaken "another limit binds" to "the reported speeds do not tell us whether a physical limit or an operating choice explains the gap". Restate the Summary accordingly.

**2. Rubric 23, 25, 26. SUBSTANTIVE.**
Location: same subsection: "tokens per second cannot exceed memory bandwidth divided by the bytes of weights read per token", and Proposition 1: "SambaNova reported ... 114 tokens per second for Llama 3.1 405B at BF16 weights on 16 SN40L chips".
Problem: The "cannot exceed" bound is stated as a law. It fails under speculative decoding or multi-token prediction and, for mixture-of-experts models, because only active parameters are read. It is also contradicted by the chapter's own cited figure. With the 810 GB of 405B BF16 weights held in HBM (ledger 6B-25), 16 sockets at 1.8 TB/s (the paper's table) give 28.8 TB/s / 810 GB = 35.6 tokens/s, or 39.5 at the text's 2 TB/s. The reported 114 is 2.9 to 3.2 times above the stated ceiling. The chapter never tests its own bound on this figure.
Resolution: qualify the bound ("for non-speculative dense decoding of one stream"), show the SN40L check and say what it implies (speculative decoding, a different batch, or a vendor figure that cannot be reproduced from the specification). State that vendor speeds may include techniques that lift them above the bound. Cross-refer to Chapter 14 for speculative decoding.

**3. Rubric 2, 4, 25. SUBSTANTIVE.**
Location: Proposition 1: "Three kinds of evidence say that SRAM changes the outcome" followed by the SambaNova 114 tokens/s result.
Problem: The ledger records that the SN40L 405B weights sit in HBM (810 GB against 16 x 64 GiB), not in the 8 GB of node SRAM (6B-25). The result is therefore an HBM-tier result and is not evidence that SRAM removes the bandwidth limit. The chapter files it under evidence for the SRAM claim.
Resolution: remove it from the list of evidence for proposition 1, or place it under the hybrid discussion with the HBM-tier reading stated.

**4. Rubric 3, 26. SUBSTANTIVE (the objection a GPU vendor raises first).**
Location: same subsection: the 48 tokens/s H100 ceiling and "The comparison is also not like with like".
Problem: The only GPU ceiling computed is one H100 at 8 bits (47.9). The decisive like-for-like case is absent: the same 16-bit 70B model on the smallest number of H100s that holds it, and on the standard 4 or 8 GPU tensor-parallel deployment. Four H100 give 4 x 3,350 / 140 = 96 tokens/s; eight give 191. The chapter says only that "serving engines raise this ceiling" without a number. The reader cannot see how large the claimed advantage is against a fair baseline (450 against 96 to 191 is 2.4 to 4.7 times, not "330 to 1,300 times"). The single-GPU comparison reads as a straw baseline. The H100 bandwidth figure also carries an open attribution risk (open issue 15: SXM and PCIe columns interleaved in extraction).
Resolution: add a short table of GPU ceilings at 16-bit for 2, 4 and 8 H100, with units, next to the wafer ceilings, and re-check the 3.35 TB/s figure against the datasheet PDF.

**5. Rubric 2, 4, 25. SUBSTANTIVE.**
Location: Proposition 3, Table 6.2 and the paragraph after it; Answer in brief ("the one independent, provider-level measurement available shows it for one reasoning model (E1)"); Summary ("a Cerebras-served model finishing a task 3.7 to 37 times faster than the others compared").
Problem: (a) The E1 snapshot measures providers, not chips or memory, so it cannot "show" that the off-chip bandwidth limit is removed. The Answer in brief and Summary use it as if it did. (b) The table contradicts a class-level reading. Groq (3.3 min) and SambaNova (3.3 min) are the other two members of the class, and Azure (4.2) and Baseten (5.3) are within 1.3 to 1.6 times of them; only Cerebras is separate. (c) The table shows Groq's time to first answer token (5.81 s) worse than Azure (4.83 s) and Baseten (5.78 s), and SambaNova (4.56 s) only marginally better. The class is sold on latency, yet this is not read or discussed. The chapter nowhere says the snapshot is consistent with one provider's engineering and capacity rather than with the architecture.
Resolution: restate the finding as "one provider of the class was 3.7 times faster per task than the next two, which are of the same class, and 4 to 37 times faster than the rest"; add the time-to-first-token reading; say that provider, serving stack, quantisation, speculative decoding and capacity cannot be separated from architecture here; remove "shows it" from the Answer in brief.

**6. Rubric 1. SUBSTANTIVE.**
Location: Research question box: "give a buyer lower decode latency per user than HBM-based accelerators".
Problem: The question asks about decode latency per user. The evidence the chapter holds is (i) vendor tokens/s per user without a same-model GPU comparator (Cerebras 450 and 1,800; SambaNova 114; LPX 3,431), (ii) one research system on the previous generation against A100, and (iii) time per task, which mixes reasoning length, first-token latency and network path (ledger 6E-01, 6E-02, 6E-06). No independent tokens per second per provider for one model was obtained (open issue 1). The question cannot be answered as worded from the chapter's evidence. The Answer in brief nevertheless gives a confident part-answer.
Resolution: reword the question to what the evidence addresses (time per task on one reasoning model, and vendor-reported single-stream speed), or obtain the chart data, and make the Answer in brief say which half of the question is not answered.

**7. Rubric 3. SUBSTANTIVE.**
Location: "The counter-position at its best", the fourth reason: "the designs that survive commercially keep a second tier: SambaNova's HBM and DDR, Tenstorrent's GDDR6 and DRAM, d-Matrix's off-chip capacity memory, NVIDIA's pairing of LPX with HBM GPUs."
Problem: The list omits the one design the chapter's own record shows to be commercially strongest and most SRAM-resident: Cerebras (USD 26.1 billion of remaining performance obligations, a 750 MW OpenAI agreement, an IPO). Groq's original SRAM-only chip is what NVIDIA licensed. Tenstorrent's Blackhole is a 32 GB GDDR6 card whose SRAM is incidental, so it is not an SRAM-first design that "accepted" a second tier. d-Matrix's "survival" rests on "full production" announcements and a missed Q2 2025 date. The reason therefore selects supporting cases. The counter-position is stated well, but its answer ignores its strongest evidence.
Resolution: answer the Cerebras backlog explicitly (backlog is contracted, not delivered; one customer concentration, ledger 6A-31, 6A-32), drop or reclassify Tenstorrent, and say that the commercial evidence points both ways.

**8. Rubric 2, 3. SUBSTANTIVE.**
Location: Table 6.1 rows "SambaNova SN40L, SRAM tier only", "Tenstorrent Galaxy Blackhole, SRAM only" and the paragraph "The tiers of SambaNova, Tenstorrent, d-Matrix ... are the vendors' own answer to this table. They accept that the SRAM tier cannot hold the model."
Problem: The table counts units "whose SRAM, taken alone, can hold the weights" for designs whose vendors never intended to do so. Proposition 2 ("the price is capacity") is then generalised to the class from a count that is a straw case for half of the rows. The sentence "They accept" attributes a design intent that the cited sources do not state for Tenstorrent or d-Matrix (ledger 6C-11: it is not stated that d-Matrix's 2 GB is SRAM).
Resolution: split the table into designs that claim weight residency in SRAM (Cerebras inference, Groq, LPX) and tiered designs, and state for the second group the tier that does hold the weights. Remove the intent attribution or support it with a source.

**9. Rubric 4, 8. SUBSTANTIVE.**
Location: counter-position, second reason: "SRAM scaling is slow: the analyst's inference and the trade-press account of record densities both point to modest gains (both E5)".
Problem: One of four reasons for rejecting "end state" rests on two E5 sources. One (IEEE Spectrum) reports record densities of 38.1 Mb/mm2 for N2 and 18A. No baseline is given (the N5 density, or the gain from N5 to N2), so "modest" is not shown. The ledger (6C-28 and open items 7 and 8) says to use the source only for "gains have been small" and not to combine the cell and macro figures, and that the primary papers were not opened. The SemiAnalysis "stalled" statement is the analyst's inference (the chapter says so in Proposition 2).
Resolution: give the numbers that make the claim (the N5 and N2 densities from a primary or clearly labelled secondary source), or move this reason to "unsettled" and carry only the capacity and price reasons.

**10. Rubric 3, 8. SUBSTANTIVE.**
Location: Proposition 4, bold lead "The independent start-ups have been financed, absorbed or have pivoted", and the closing paragraph "the independent companies of the class have needed continuing capital or a larger owner".
Problem: (a) No pivot is documented in the text; the SambaNova pivot was left out as unverified (open issue 8; ledger 6B open item 10). (b) The inference from capital raising to weakness has no baseline. Raising capital is normal for every chip company, and the same table shows USD 11 billion, USD 6.2 billion and USD 26.1 billion of valuation or backlog, which can be read as investor confidence in the class. The chapter reads the record only one way before conceding that it is "weak evidence".
Resolution: delete "pivoted" or support it; state the opposite reading of the financing rows next to the first; say what comparable incumbents' record would look like.

**11. Rubric 2, 5, 23. SUBSTANTIVE (claim contradicted within the chapter).**
Location: Proposition 6, last paragraph: "no European wafer-scale or SRAM-first accelerator was found"; Summary: "supplies no wafer-scale or SRAM-first accelerator on the evidence collected".
Problem: Graphcore, Bristol, UK, is a European maker of an SRAM-first accelerator (GC200, 900 MB SRAM on chip) and is the subject of three rows of the chapter's own tables (ledger 6B-34, 6E-26: headquarters stay in Bristol). The chapter counts the UK as Europe for EPCC. The statement is contradicted by the chapter's own tables. The scope of the search is also unstated: the ledger says Jülich, BSC, CSC, Swedish centres and Openchip were not searched or not verified (6E open items 6 and 11).
Resolution: acknowledge Graphcore as the European (UK) case, with its present status unknown, and say what was and was not searched before asserting absence.

**12. Rubric 21, 23. SUBSTANTIVE.**
Location: Summary, third paragraph: "the binding constraint moves from off-chip bandwidth to capacity and then to the fabric and the compiler"; Figure 6.1 box "Capacity binds: many chips per model"; Proposition 1 last sentence ("what replaced it is, first, capacity ... and, once a model spans many chips, L3 Interconnect and the compiler").
Problem: "Binding constraint" is used in two senses. In T0 it is the layer that limits a system's throughput or speed. In the chapter, capacity is the number of units needed to hold weights, a cost and footprint limit that the chapter itself says does not explain the reported speeds. The compiler is not one of L1 to L5. The Summary calls the last step "open", yet the figure and the text assert the sequence. The conclusion is also stated in the evidence section.
Resolution: define which sense of "binds" applies (speed, deployable model size, or cost) and use it consistently; replace "compiler" by a layer or say "software, outside L1 to L5"; label the figure's sequence as the book's reading in the figure itself, and move the T0 conclusion into the Summary.

**13. Rubric 21. SUBSTANTIVE.**
Location: Summary: "For T1 the chapter supports the thesis: the fit of this class depends on batch, latency target and capacity, and it fits latency-sensitive decode at small batch".
Problem: T1 says fit depends on batch, context, latency and precision. The chapter has no source that states batch for any SRAM result, none on context dependence (one 100K-context vendor figure), and treats precision only by linear arithmetic. "Fits ... at small batch" is a physics inference, not an observation. The ledger also records that no cost-per-token at high batch was found (6A open item 4). T1's own refutation condition (one architecture matching the best across W1 to W4 at stated latency) is not addressed.
Resolution: state T1 as "supported by argument, open on evidence" and name the missing observation, which is a batch sweep for one model on one system.

**14. Rubric 26, 27. SUBSTANTIVE.**
Location: Nordvik paragraph: "The screening record rejects nothing on speed, because the target is far below every ceiling"; artefact `HWD-NR-0601` with `tokens_per_second_per_user: 100`.
Problem: (a) The artefact uses a target of 100 tokens/s and its own derived values reject two candidates (H100 47.9 and FPGA 35.1), so "rejects nothing" contradicts the artefact. (b) Against the Nordvik target of 20 (TKL-NR-0601), the ceilings of 47.9 and 35.1 are 2.4 and 1.8 times the target, not "far above". (c) The artefact carries the id HWD-NR-0601, which the text uses for Nordvik's hardware demand profile, and a Nordvik record should not carry a target set "per use case".
Resolution: give the artefact its own illustrative id or set `target` to Nordvik's 20 and re-derive; correct "far below every ceiling" (say 1.8 to 2.4 times below the H100 and FPGA ceilings, and four orders below the SRAM ceilings).

**15. Rubric 16. SUBSTANTIVE.**
Location: Table 6.3 ("SN50 ... 'later this year'", Etched "first racks ship this summer", CS-4 "this quarter"); Proposition 3 last paragraph (CS-4 "will soon be in full production"); Proposition 4 first observation ("700 gross megawatts ... for delivery by the end of 2027"); Proposition 5 ("last deliveries on 2 April 2027"); Table 6.4 last row.
Problem: These forward statements carry no label (observable, expected, speculation). Only Microsoft's retirement, Groq's 2027 plan and Axelera's dates are labelled. The Summary names three "expected developments" but not the others.
Resolution: label each (*expected*, with the company or instrument as basis), or restate as the company's announcement in the past tense.

**16. Rubric 9, 25. SUBSTANTIVE.**
Location: Proposition 3, "Informal independent tests (E1 as graded in the ledger, with limits)" and Table 6.3 Tenstorrent row "(E1, informal)".
Problem: By the book's own definition (WRITING_PLAN 0.1), E1 is a measurement under a published method. The ledger says "one reviewer, one date, no published repeatable script" (6C-09), and the chapter says the same. A journalist's test is not E1 under the definition. The ledger also marks the opinion about software maturity E5 (6C-10). The grade is stated higher than the evidence warrants and sits among the E1 evidence of proposition 3.
Resolution: grade as E5 (press), or E4 if treated as informal third-party measurement, and move it out of the E1 list.

**17. Rubric 4, 8, 12. SUBSTANTIVE.**
Location: Proposition 3, Audited benchmarks: "there is no audited, like-with-like comparison of this class with GPUs on the benchmark that the field uses for that purpose."
Problem: The check was of press-release submitter lists for three Inference rounds. Results tables, the Open division and the Edge, Mobile and Tiny suites were not opened (open issue 18; 6E open item 3). The chapter itself cites FPGA designs in MLPerf Tiny. The sentence extends a limited absence check to a general negative and carries it into Nordvik's review point.
Resolution: restrict the claim to "no datacentre Inference submitter list names any of these vendors in three rounds (press lists only)" and drop "no audited ... comparison exists".

**18. Rubric 3, 4, 25. SUBSTANTIVE.**
Location: Proposition 5: "What the best evidence shows"; "FPGAs win at batch 1 ... and lose on bandwidth at batch".
Problem: (a) "Best evidence" is a 2018 vendor-written paper on pre-production silicon and RNNs, and a 2024 paper that compares a 3.5-bit compressed FPGA model with 2020 GPUs on different power boundaries. The heading overstates. (b) The chapter's own per-watt figures (4.3 against 4.8 GB/s per W) show near parity for the V80 and H100 on bandwidth per watt, which bears on the joules-per-token term; "lose on bandwidth" holds per card only. (c) The V80 is positioned as a compute and networking card with no AI figure (ledger 6D-09). (d) There is no FPGA counter-position at its strongest (for instance that a buyer scales cards, or that batch-1 latency is a larger market than the chapter allows).
Resolution: retitle the sub-heading, state the per-watt reading, say what the V80 is, and add one paragraph of the strongest FPGA-side case and its answer.

## Cosmetic objections

**19. Rubric 4 (selection). COSMETIC.**
Location: Table 6.2 shows 8 of 14 providers. The ledger holds all 14 (6E-05, 6E-07). The omitted rows (Google Vertex 5.4 min, Nebius 8.6, Parasail 9.5, Scaleway 9.6, Bedrock 13.3, Together 16.0) do not change the stated ratios or the cost ranking (checked: Cerebras is highest of the ten with a recorded cost). Resolution: show all 14 or state the selection rule, and say that the ratios hold for the full list.

**20. Rubric 9, 25. COSMETIC.**
Location: Table 6.4 grades the Cerebras Q3 results release (source 616) and the EuroHPC and Intel items E2. Under the book's definition E2 is a standard, regulator's text or peer-reviewed paper. A company results release filed as an exhibit is vendor-reported; the 10-Q and 8-K closing statement are arguable. Resolution: state a rule for filings and apply it throughout.

**21. Rubric 6. COSMETIC.**
Location: the same facts recur in several places. d-Matrix (planned Q2 2025, full production June 2026) appears in the outline, Table 6.3, Table 6.4 and the Proposition 4 prose. The Groq licence appears four times. Etched appears in the outline and Table 6.3. CS-4 shipping appears in Proposition 3 and Table 6.3. Tables 6.3 and 6.4 overlap row for row (LPX, SN50, CS-4, Corsair). Resolution: keep each fact once, in the table that serves the proposition, and point to it.

**22. Rubric 5, 6, 28. COSMETIC.**
Location: Proposition 6 and Table 6.4. Items that the chapter itself says are outside the class carry weight in a chapter near its length ceiling: SiPearl Rhea1 (a CPU), VSORA (HBM), NanoXplore (not an inference product), FuriosaAI (HBM), the IPO price per share (USD 185), Alveo UL3524 (network latency), hls4ml and CMS trigger latencies. About 6,800 words of prose against a plan range of 4,500 to 7,000 and a guide range of 3,600 to 5,500 (the stricter applies). Resolution: cut the items above, or reduce each to one clause, to bring the chapter to about 6,000 words.

**23. Rubric 7. COSMETIC.**
Location: Summary "the newest SRAM design" (unsupported: CS-4 and SN50 are newer); heading "What the best evidence shows"; "the fastest provider" in Answer in brief (qualify as "on this snapshot and model"). Resolution: use "the LP30 chip" and qualified wording.

**24. Rubric 24. COSMETIC.**
Location: Hansa paragraph "cost per claim handled ... decides whether the faster tier pays"; counter-position "fit decides"; "They accept that the SRAM tier cannot hold the model". No model is personified, but a metric decides and tiers accept. Resolution: "determines", "settles", or "the vendors state that".

**25. Rubric 14. COSMETIC.**
Location: Hansa paragraph: "the exit condition is the one of the series: no workload may depend on a single hosted provider without a second route." No volume or chapter is given and no source is cited. Resolution: cite the chapter (for example from the series map) or state it as this book's condition.

**26. Rubric 10, 12. COSMETIC.**
Location: Table 6.3, Graphcore row limitation "Page read through a summarising tool" and ledger rows 6B-32, 6B-36 (summarised text). A process note in a limitation column is not a limitation of the source. Re-open the page and quote it. Also re-check the H100 attribution (object. 4) before print.

**27. Rubric 26. COSMETIC.**
Location: YAML `decision_rule`: "A candidate whose ceiling is below the target is rejected for that target" against the later caveat "rejected at that count, not as a class". The rule as written rejects the candidate class; add "at the stated unit count".

**28. Rubric 17. COSMETIC.**
Location: "Across the usage modes" table, Mode 1, 2, 3 and 5 rows ("Strong fit in principle", "Low ... usually a service of a larger suite", "speed beyond the reader's has bounded value (the book's reading)"). These are the book's judgements outside a conclusions section, with only one marked. Resolution: head the column "The book's reading" and mark them as such.

**29. Rubric 2, 27. COSMETIC.**
Location: proposition 7 has no heading of its own; it is argued in the sub-section "What the memory ceiling says, and what it does not" under Proposition 1. Resolution: rename the sub-section "Proposition 7: ..." so the list at the top maps to the headings.

**30. Rubric 25. COSMETIC.**
Location: Table 6.3 column "Year (available, or status)". The plan requires year of availability, not announcement, but rows give announcement dates (GC200, SN50, CS-4) or 2024 for Groq's first-generation chip, which was documented in papers of 2020 and 2022. Resolution: state in a clause under the table that only some rows document availability, and mark the rest "announced".

**31. Rubric 30. COSMETIC.**
Location: Figure 6.1. Seven boxes and short labels pass readability. The figure ends with "Hybrid" as an end state before the chapter has argued it, and repeats the Summary. Resolution: caption already says "the book's reading"; add "(book's reading)" to the box D to G chain, or end at "Fabric or software may bind next".

## Rubric items checked and found satisfied

Items 5 (scope stated once), 11 (dates as of 2026-12-04 on tables and snapshots), 13 (no invented sources seen), 18 (no AI Act statements made; no instrument-level claims to verify), 19, 20 and 22 (outside this chapter), 27 (structure, usage-mode table, Nordvik and Hansa subsection before Summary; Nordvik and Hansa facts agree with the profiles: no data centre, regional shared-services, residency and procurement constraints; German colocation, cloud inside the Union, AIDR range 1750 to 1799), 29 (British English; no em-dashes found on reading), 30 (diagram within readability limits). Item 8 and 12 compliance is for the fact-check agent.
