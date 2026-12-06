# Critic, Chapter 7, round 1

Chapter: `docs/07_cpus_npus_and_the_edge.md` (prose about 6,880 words by my count, excluding code, tables, citations and Sources). Date of review: 2026-12-04. Checked against `research/QUALITY_RUBRIC.md` (30 items), WRITING_PLAN 0.1, 1, 1.1 and the brief in 2.1, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `research/claims_07.md` and `research/open_issues_07.md`. Source-by-source fact-checking is left to the other agent. Every derived number in the chapter was recomputed (see the last section). Each objection gives the rubric item, location, problem, remedy and class (SUBSTANTIVE or COSMETIC per rubric section 6).

## Substantive objections

**1. Item 1. SUBSTANTIVE. The research question cannot be answered from the evidence on one of its two limbs.**
Location: the research-question box: "give the lowest cost per token or the only feasible placement".
Problem: the chapter has no cost-per-token, euro or joule-per-token figure for any CPU, NPU or edge module. It says so itself ("Power, price and cost per token are not compared"; "no cost per token exists for CPU or edge hardware"). The question's first limb is therefore unanswerable here, and the "Answer in brief" does not say so. It answers the "only feasible placement" limb (memory fit, duties) and silently drops the cost limb.
Resolve: either narrow the question to feasibility and measured throughput, or add a clause to the answer in brief and the Summary: "cost per token is not answered by the evidence". Also say the cost leg of the brief's "privacy, latency, energy and cost trade" is not covered (see 12).

**2. Items 2, 8. SUBSTANTIVE. Proposition 2 is not supported as worded.**
Location: Proposition 2, "CPU-only inference is viable for small models and retrieval at stated scale, and for no more"; "Retrieval" paragraph, "a CPU alone serves a small model at moderate concurrency, and an existing CPU estate may serve retrieval at modest volume".
Problem: (a) The only retrieval evidence is CAGRA (GPU 33 to 77 times faster at large batch, 3.4 to 53 times faster for single queries), which points against CPU retrieval. No CPU retrieval result at any stated scale is cited, so "retrieval at stated scale" has no stated scale. (b) "Moderate concurrency" is not defined and no concurrency is given for the MLPerf Server row. (c) "Viable" is never defined (no latency per user, power or cost). (d) "And for no more" is a universal negative. The evidence covers one 8B model at INT8, and ledger row 7A-27 shows 4-socket CPU rows that the chapter does not discuss.
Resolve: restate as "one audited result shows a two-socket Xeon node producing X tokens/s on an 8B INT8 model at the Server latency constraint (state it); no evidence either way for retrieval cost or for larger models". Drop "and for no more" or support it. Define "viable".

**3. Items 2, 26. SUBSTANTIVE. The bandwidth argument for CPUs does not match the regime of the cited measurement.**
Location: "Its theoretical peak memory bandwidth ... 5.7 times lower ... For decode, which streams the weights once per token, that ratio is the first-order reason a CPU yields fewer tokens per second per socket than a GPU."
Problem: the "once per token" premise holds only at batch 1. The MLPerf Server and Offline rows are batched. Recomputation: 8 B parameters at INT8 is about 8 GB; at 1,139.51 tokens/s that would need about 9.1 TB/s if the weights were streamed once per token, against about 1.69 TB/s peak for two sockets (2 x 844.8 GB/s). The measured rate is therefore possible only through batch amortisation of at least about 5.4 requests per weight pass. The "first-order reason" is wrong in the regime of the E1 anchor (there compute, AMX throughput and KV traffic enter). The comparison GPU is also an H200 that is not the GPU of the anchor result.
Resolve: say the 5.7 ratio is the batch-1 ceiling; show the batched check above; drop "first-order reason" or tie it to batch 1 only. Optionally add the derived AMX per-core peak with an assumed clock (labelled assumption) so the TOPS discussion can place a server CPU beside the NPUs.

**4. Items 4, 9, 25. SUBSTANTIVE. The E1 grade and "the one audited result" misstate the evidence.**
Location: "The audited anchor ... (E1)"; Proposition 2; Summary "one audited result ... (E1, vendor-submitted)"; modes table "One E1 row".
Problem: (a) Plan rule 1.1(4) says a benchmark run by the vendor is E4 and "never carries a conclusion alone", while section 0.1 gives an audited MLPerf result as E1. The chapter holds the Intel row as E1 and in the same paragraph says the submitter is the vendor with its own software, and does not resolve the conflict. (b) Ledger 7A-27 records five other CPU-only closed-division Llama 3.1 8B rows (Dell, Supermicro twice, Cisco, Red Hat/Intel), 33 CPU-only rows in all. The chapter omits them and says "one audited result". Those rows would show the result replicates across OEM submitters (Supermicro 2 x 128-core 1,833.97 Offline against Intel's 1,916.74) and that scaling is not linear. The omission removes both support and a limit.
Resolve: state the grade rule applied (E1 as an audited round, with the submitter caveat in the grade cell) and add the other submitters' rows in one sentence, with the note that all use Intel Xeon 6 and Intel software.

**5. Item 25 (like with like; token-ledger terms). SUBSTANTIVE. The 27 to 42 per cent comparison and its parameters.**
Location: "reaches 27 to 42 per cent of a four-GPU node" (Answer in brief, Summary) and the MLPerf paragraph.
Problem: (a) The Answer in brief and Summary omit that the GPU node is workstation-class Arc Pro B70 (given only in the body). A reader will read "four-GPU node" as data-centre. (b) The ledger terms are incomplete: model and precision are given, but not context length, the Server latency constraint, or which version of the software stack each system used. (c) The ratio compares two Intel submissions and can move with software, as the chapter's own v6.0 to v6.1 paragraph shows (2.4 times).
Resolve: put "workstation-class" into the headline sentences; state the Server TTFT/TPOT constraints and the input and output lengths (read from the v6.1 rules), or say they were not read.

**6. Items 21, 26. SUBSTANTIVE. A derived ceiling is reported as an observation.**
Location: Answer in brief "on-device decode runs at about one per cent of it"; Summary "at about one per cent of the rated arithmetic peak"; Proposition 3.
Problem: 1.2 per cent is an upper bound at batch 1 (4 ops per byte divided by 333 ops per byte). The chapter's own worked example shows measured decode at 26 per cent of the bandwidth ceiling, which is about 0.3 per cent of the arithmetic peak (0.26 x 1.2). "Runs at" reads as measured. The result also depends on the precision of the 45 TOPS, which the chapter says is unstated: with INT8 weights the ops per byte halve and the bound is 0.6 per cent. The chapter itself notes that the figure of Cheng and Lai calls it INT8 while Qualcomm's brief does not (ledger 7B-25).
Resolve: "can use at most about one per cent of the rated peak at batch 1, and measured decode reached about a quarter of even that" and state the precision dependence.

**7. Items 3, 4. SUBSTANTIVE. Selective use of the independent NPU studies; an unreconciled contradiction inside the chapter.**
Location: TOPS section: "TOPS therefore matters for prefill (W2), which is compute-bound"; the paragraph "The independent evidence on NPUs is mixed and thin"; Proposition 3; Summary "independent results on phones go against it in prefill".
Problem: (a) Ledger 7B-24 records that Cai et al. (the study cited for energy) state that NPUs perform best at compute-heavy prefill. The chapter cites that study for the energy loss but omits its prefill finding, which contradicts Li et al. (NPU 1.27 to 1.62 times slower in prefill). The summary claim "go against it in prefill" rests on one experimental llama.cpp Hexagon backend on one SoC. (b) The chapter says TOPS matters for prefill but then reports an NPU slower than a 6-core CPU in prefill, and never reconciles the two (the experimental backend is the obvious candidate and is mentioned only as a limit). (c) "Costlier per decoded token" rests on Cai alone, and the confound the chapter itself names (different frameworks for CPU and NPU) leaves the claim on framework, not hardware.
Resolve: report Cai's prefill finding, state that the two phone studies disagree on prefill, weaken Proposition 3 and the Summary accordingly, and state that the energy result is framework-confounded in the proposition itself.

**8. Item 21. SUBSTANTIVE. The chapter tests the wrong theses and the Summary credits T1 with a T2 finding.**
Location: opening paragraph "It tests T1 ... and, only where the evidence reaches, T0 ... T3 is not tested"; Summary "On T1, fit beats rank, the evidence supports the thesis for the host CPU and for the TOPS figure".
Problem: the TOPS argument (peak figures mislead; a peak is not a workload) and the host CPU as a ledger term are T2 (the token ledger is the unit), which the chapter never names as tested. The opening says it "tests" T0 and then the Summary says it "does not test T0 across generations". It is internally inconsistent about T0, and it states the T3-flavoured sentence "five years outlasts several silicon generations" while declaring T3 untested.
Resolve: name T2 as the thesis tested by Sections 1 and 3, keep T1 for CPU-alone and NPU fit, and say T0 is illustrated, not tested, in the opening as well as in the Summary.

**9. Item 3. SUBSTANTIVE. The counter-position is not answered point by point and is incompletely stated.**
Location: "The strongest counter-position: the edge will take most inference", the four parts and "The answer has five points".
Problem: (a) The case has four parts (privacy and sovereignty, cost, supply, trajectory) but the answer's five points do not map to them. Energy is rebutted, yet energy was never stated as a leg of the edge case. Cost (the vendor white paper) and trajectory (models compress) are never answered; "Apple's 2-bit model" is left standing as an undisputed premise although the chapter itself reports an MMLU fall from 67.8 to 64.4. (b) The cost leg rests only on a vendor paper (E4). The strongest form is the marginal cost of silicon already bought by the user, offline use and avoided backhaul, and it appears only later as a concession. (c) "Edge" is not defined. A phone, a hospital-site server, a vehicle ECU and a regional platform differ in the property that decides the argument (can the load be pooled). (d) Model quality is not a test in Figure 7.1 or in the answer, although the chapter's own sources show a quality loss with size and quantisation. A cloud-side expert would raise it first.
Resolve: restate the case in the same four legs plus energy and offline, answer each leg, define "edge" once with the three sub-cases, add quality to the placement rule.

**10. Items 2, 3, 23. SUBSTANTIVE. Proposition 5 rests on one preprint and a confounded contrast.**
Location: Proposition 5 "Location matters less than batching"; section "Location matters less than batching"; counter-position point three.
Problem: (a) One preprint (two 2022 to 2023 phones, one A100, 1B to 4B models, energy without prefill, battery against RAPL and nvidia-smi counters) carries a headline proposition. (b) The contrast is confounded: a phone serves one user and cannot batch, so the batching advantage of the server is the pooling advantage of central placement, that is, a location effect. "Matters less than" treats two aspects of one variable as rivals. The 5.4 times unbatched-server arm shows that a server also needs a pooled load, not that location is secondary. (c) "The gap comes mostly from utilisation" is taken from the study's own interpretation (ledger 7E-02) and is not separated from the measurement. (d) "The edge wins on energy only against an under-utilised server" is stated without a hedge and is generalised from one study with a best-case 100-prompt batch.
Resolve: rename the proposition ("a server's advantage comes from pooling users"), separate the report from the interpretation, and hedge to "in one preprint" at every point it is repeated, including the modes table.

**11. Items 7, 8. SUBSTANTIVE. Unsupported "only" claims about benchmarks.**
Location: Proposition 4 "The only audited energy per inference"; "The only standardised, audited energy per inference at the edge is MLPerf Tiny"; "nothing at module scale has an independent figure: not Thor or Orin".
Problem: ledger 7C-31 shows that an MLPerf Inference edge category exists (and Orin-class modules are routine submitters, with optional power measurement). The chapter never mentions it and did not open its results (open_issues: "MLPerf Inference v6.0 edge ... not opened"). The universal "only" is therefore unverified. The same applies to "nothing at module scale".
Resolve: say "the only one I opened" or open the MLPerf Inference edge and power results and state what they contain.

**12. Item 5 (affecting conclusions). SUBSTANTIVE. No statement of scope.**
Location: absent. The opening and the research-question box say what is covered, not what is not.
Problem: the brief includes microcontroller-class inference, automotive latency envelopes and "automotive and industrial edge as a European strength". The chapter gives MCUs one benchmark paragraph, states "Deadlines for control loops ... I could not source", and (per open_issues) does not assert the European-strength claim. The reader cannot tell that cost, MCU parts, control-loop latency, mobile GPUs and the European-strength claim are outside the evidence.
Resolve: one short scope paragraph after the research-question box.

**13. Items 2, 6. SUBSTANTIVE. Proposition 4 is a catalogue, not a proposition.**
Location: Proposition 4 and the section "Memory, power and safety bound the edge".
Problem: memory is argued. Power and safety are not: there is no evidence that power binds anything (the section lists peaks on different bases and a Renesas ASIL wording). The claim "bounded by memory, power and safety envelopes" is asserted for two of three limbs. The memory-fit arithmetic also tests cases nobody proposes (405B on a Jetson module, an 8B model on a 1 GB vision card, 70B on a phone) while the live case (a 4-bit 8B model, about 4.5 GB, on 12 to 16 GB phones and 16 GB laptops, which fits) is not stated as a finding for the edge.
Resolve: restrict the proposition to what is argued (memory fit and the peak-basis problem) or supply evidence for power and safety; state the fitting case explicitly.

**14. Items 6, 17. SUBSTANTIVE. Repetition of other chapters' home concepts.**
Location: Omnibus timeline and Annex I Section A/B mechanics (EU law section); batching and joules per token (section "Location matters less than batching"); KV offload and tier ratios ("Coherent links move the boundary"); roofline derivation (TOPS section).
Problem: open_issues_07 itself assigns the AI Omnibus dates and the machinery date to Chapter 22, batching and energy per token to Chapter 14, and KV offload and memory tiers to Chapter 9. WRITING_PLAN 0.1 allows a concept in its home chapter only. Chapter 2 owns decode memory-boundness and arithmetic intensity. The chapter restates all four at length. It also runs near 6,900 words of prose against the Authoring Guide's 5,500 (the stricter rule applies; item 28 itself points to the Writing Plan's 7,000).
Resolve: keep the hardware-specific finding and the pointer, and move the mechanics out. A reduction of 800 to 1,200 words is feasible without losing a claim.

**15. Items 2, 26, 27. SUBSTANTIVE. The Nordvik placement conclusion is produced by its assumptions.**
Location: "Worked example" part two and the Nordvik section: "For imaging, the evidence supports one conclusion: latency does not decide, since payload and link dominate"; YAML `latency_argument: does not decide`.
Problem: the inputs are assumptions (500 km, 100 Mbit/s uplink) and 2007 image sizes. Ledger 7E-27 itself warns that "at hospital LAN speeds transfer is not the obstacle". Nordvik's candidate alternative is its own regional shared-services platform, not a site 500 km away. At 1 Gbit/s the ratio is about 87 and at 10 Gbit/s about 9, so the "870 times" is an artefact of the assumed link. Breast screening reads are also not real-time. The conclusion is then presented as what "the evidence supports". The R2 rule is `undecided`, which contradicts the outcome line `does not decide`.
Resolve: present a sensitivity table (link 0.1 to 10 Gbit/s, distance 50 to 500 km), call the result "under these assumptions", change the Nordvik sentence, and reconcile R2 with the outcome.

**16. Item 18. SUBSTANTIVE. Legal section: terms, audience and an unresolved central example.**
Location: "EU law for hardware with AI components", Table 7.2 and the Nordvik paragraph.
Problem: (a) The AI Act's own terms are not used for the actors. The text says "manufacturer that ships AI with its product" and "high-risk AI product" (CRA Article 12 says "high-risk AI system"); "provider" and "deployer" do not appear. (b) The section is written for manufacturers, but the readers (and the profile: Nordvik is a deployer of vendor high-risk systems with Article 26 duties) are buyers and operators. Nordvik's road-maintenance machine due March 2027, in the canonical profile, falls under the Machinery Regulation date the chapter discusses and is not used. (c) For the one worked medical example the chapter says the AI Act route "depends on class rules I did not read" (MDR Annex VIII Rule 11), so its own advice ("Classify the product by its sector instrument first") is not carried out for its own case, while the Table 7.2 caption says "verified". (d) Ledger 7D-20 (Delegated Regulation 2022/30 Article 2 exempts MDR equipment from RED Article 3(3)(d) to (f)) is omitted, although the chapter says MDR devices are outside the CRA.
Resolve: use provider and deployer; add one paragraph for the deployer or buyer (procurement requirement, fleet owner duty); run `fetch_eu_law get mdr` for Rule 11 and Annex VIII or delete the claim; add the RED exemption; amend the caption.

**17. Items 8, 17 (conclusion in the text; unsupported). SUBSTANTIVE. GDPR Article 25 reading stated as the Article's.**
Location: "inference on a device that keeps raw data on it is such a measure" (counter-position); Table 7.2 "Placement is a measure, not a requirement".
Problem: ledger 7E-12 says the reading that location is a measure is the book's own, not the Article's, and that Article 25(1) is conditioned by "the state of the art, the cost of implementation". The text marks "the reading is the book's" only for Article 32.
Resolve: mark it as the book's reading and quote the conditions at the same point.

**18. Item 16. SUBSTANTIVE. Future statements lacking labels, and an inconsistent label.**
Location: EU law section and Table 7.2 dates ("applies from 14 January 2027", "from 2 December 2027", "from 11 December 2027", "from 2 August 2028"); Summary "dates to plan against"; counter-position "Qualcomm ... expects the scale of inference to exceed that of training"; "five years outlasts several silicon generations".
Problem: the dates of decided instruments are future statements with no label and no stated basis (rubric: *expected*, supported by a decided instrument). The final paragraph both says "treat the 2027 and 2028 dates as *expected* until the delegated acts appear" and "the dates are decided in the instruments", which mixes a decided date with undecided acts. Qualcomm's forecast is attributed but unlabelled. "Five years outlasts several silicon generations" is a forward claim with no cadence evidence (the chapter's own table has the Intel NPU at 11 TOPS in Q4 2023 and 50 TOPS in Q1 2026, which would support it if stated).
Resolve: label each date *expected* (basis: instrument and article) and separate it from the delegated acts; label the Qualcomm expectation; support or delete the cadence sentence.

**19. Items 8, 25. SUBSTANTIVE. "Idle" overstates the host-CPU evidence.**
Location: Answer in brief "can leave a GPU idle"; Proposition 1 "can starve a GPU"; Summary "can idle a GPU"; modes table Mode 5 "can idle GPUs at continuous load".
Problem: the sources report GPUs at 28 per cent of rated TDP (Meng, KV offload over PCIe) and a 1.47 to 7.11 times TTFT penalty for a starved allocation (Chung). Neither says idle, and neither says "continuous load". Both are abstract-level preprint readings.
Resolve: "under-utilised" and the figures. Delete "at continuous load".

**20. Items 8, 17. SUBSTANTIVE. Modes table assertions with no source.**
Location: Mode 3 "Host-CPU load rises with orchestration"; Mode 5 "A starved host can idle GPUs at continuous load".
Problem: the "Limit" column admits "no measured agent workload", but the left cell asserts a mechanism as an implication of "this chapter's evidence". No chapter evidence concerns agents.
Resolve: state "no evidence in this chapter" for Modes 3 and 5, or cite a measurement.

**21. Item 8. SUBSTANTIVE. An absence claim stated as fact.**
Location: Proposition 6 and Summary: "No named body forecasts the edge share of inference".
Problem: the body says "I found no named body". The proposition and Summary drop "I found" and the search scope. Ledger open_issues records "no IEA statement on edge versus data-centre inference" as not found, not as searched exhaustively. A hostile expert will name one (a telecom or analyst edge forecast).
Resolve: state the sources and queries searched, and write "none found in [scope]". Say what a forecast of this kind would have to define.

**22. Items 11, 12. SUBSTANTIVE (pending fact-check). Dates and identifiers that do not trace cleanly.**
Location: Guégain and Coignion, "arXiv:2609.11940, submitted 10 July 2026" (an identifier in the 2609 block normally means September 2026); Meng et al., "arXiv:2601.19910 (submitted 16 December 2025)"; "Machinery Regulation applies from 14 January 2027" (my recollection of Article 54 of Regulation (EU) 2023/1230 is 20 January 2027; open_issues says the researcher deliberately wrote "14 January (not 20 January)").
Problem: possible identifier-date mismatches and a date that the Chapter 22 note flags as contested.
Resolve: the fact-check agent should re-open the arXiv pages and run `bookengine run fetch_eu_law get machinery --article 54` and record the quoted text in the ledger.

## Cosmetic objections

**23. Items 24, 29. COSMETIC. First-person process narration.**
Location: about twenty uses of "I found no", "I read the abstract only", "I confirmed", "I could not verify".
Problem: AUTHOR_PERSONA allows "I" "sparingly and purposefully" for the author's own experience. These are research-log statements and the persona is the author.
Resolve: move to limits sentences in the passive or in the Limitation column ("abstract only"; "not found in the sources opened").

**24. Item 24. COSMETIC. Metaphors that read as agency.**
Location: "the NPU lost in prefill ... it won", "the edge wins on energy", "the edge fits whatever the energy ratio".
Resolve: "the NPU was slower and used more energy"; "the edge has the lower energy per token".

**25. Item 23. COSMETIC. Term consistency.**
Location: "the one energy measurement" (the chapter reports at least four energy measurements: Cai, Cheng and Lai, Li, Guégain); "They cannot be compared with one another" (the INT8 figures of Intel 388H, Qualcomm X2 and Hailo can be compared as peak specifications); no use of "sustained" anywhere although plan section 1 asks "peak against sustained" (thermal throttling of phones is in ledger 7E-08 and Ehsani).
Resolve: say "the one edge-against-server energy measurement"; "cannot be compared across precision and sparsity"; add one sentence on sustained against peak for phones and passively cooled devices.

**26. Items 9, 25. COSMETIC. Table 7.1 gaps and grading rule for preprints.**
Location: Table 7.1 rows for Grace ("first availability not verified"), Jetson AGX Orin ("year not stated"), Hailo-10H ("year not stated"); Guégain graded E1 while Li and Cheng and Lai (also preprints with measurement) carry no grade in the text.
Resolve: fill the years from a primary page (Orin 2022 per NVIDIA) or leave blank with a note; state one rule for when a preprint measurement is E1 or E2.

**27. Item 27. COSMETIC. Structure and ending.**
Location: the worked example, "Across the usage modes" and "Nordvik Region and Hansa Mutual" sit as ### sections under "## The dated record"; the Summary ends on the pointer to Chapter 8; the actionable advice (bill of materials, support period, measure joules per image) is inside the legal section.
Resolve: promote or reorder the headings; add a short `### Practical guide: placing a workload` (roles, steps, definition of done) or end the Summary with the three measurements a reader should request (joules per image or token at the meter, tokens by location, the software release and precision behind every peak).

**28. Item 29. COSMETIC. Length and density of the front matter.**
Location: the opening paragraph (about 190 words) and the "Answer in brief" (a single sentence of about 150 words with seven semicolon clauses).
Resolve: split the answer into three sentences; shorten the opening.

**29. Item 30. COSMETIC. Figure 7.1.**
Location: caption "A placement rule built from the chapter's evidence".
Problem: the rule is the book's conclusion, shown before the evidence, and no source supports the order of the tests. It has no quality or cost test and no cascade branch although the text recommends cascades.
Resolve: caption it as the author's rule; add the quality test (see 9) and the cascade outcome; keep within 12 boxes.

**30. Item 11. COSMETIC. Forecast dates.**
Location: Gartner "143.1 million AI PCs in 2026, 54.7 per cent" has no publication date in the prose (28 August 2025); IDC's forecast is from February 2024; ledger 7E-29 and 7E-30 record later downward revisions seen but not opened.
Resolve: date each forecast in the text and add "later revisions not opened".

**31. Item 28 (rounding). COSMETIC. "About 870 times".**
Location: Worked example, Nordvik section and YAML (`transfer_over_propagation: 870`).
Problem: from the rounded inputs shown (4.3 s and 4.9 ms) the ratio is 878; from unrounded inputs it is 874 (53.5 x 8 / 100 = 4.28 s; 4.897 ms). It should read "about 880" or "about 870 from unrounded inputs".

**32. Item 29. COSMETIC. Small wording points.**
Location: "Hansa ... cannot add GPUs to hide an under-sized host" (unclear; the point is that a fixed estate cannot add capacity, so CPU sizing is the lever); "the Article does not name them" sentence order; "Table 7.2 ... verified on 4 December 2026" while the MDR class rules were not read; "built for vision models" for the Axelera card is not in a ledger quote.
Resolve: reword; check the Axelera datasheet wording.

## Recomputation of derived numbers (all by me, from the stated inputs)

| Statement | Inputs | My result | Agrees |
|---|---|---|---|
| HBM against LPDDR5X per superchip | 16,000 / 512 | 31.25 | yes |
| HBM against C2C | 16,000 / 900 | 17.8 | yes ("about 18") |
| Vera link against Grace | 1.8 / 0.9; 1.2 / 0.512 | 2.0; 2.34 | yes |
| Xeon 6980P peak per socket | 12 x 8,800 x 8 | 844.8 GB/s | yes |
| H200 against Xeon socket | 4,800 / 844.8 | 5.68 | yes (5.7) |
| CPU node against GPU node | 1,139.51 / 4,173.25; 1,916.74 / 4,613.28 | 27.3%; 41.5% | yes |
| v6.0 to v6.1 gains | 1,139.51 / 471.54; 1,916.74 / 1,229.56 | 2.42; 1.56 | yes |
| Ops per byte, X Elite | 45e12 / 135e9 = 333; 4 / 333 | 1.2% | yes |
| X2 Elite Extreme | 80e12 / 228e9 = 351; 4 / 351 | 1.14% | yes (1.1) |
| Decode ceilings | 135/4.0; 135/4.5; 152/4; 228/4 | 33.75; 30.0; 38.0; 57.0 | yes |
| Qwen3-4B | 135 / 2.5; 14.19 / 54; 8.17 / 54 | 54; 26.3%; 15.1% | yes |
| T5000 ceiling | 273 / 4 | 68.25 | yes |
| Weights at 4 bit | 8e9, 70e9, 405e9 x 0.5 | 4; 35; 202.5 GB | yes (publisher: 203) |
| Fibre speed | c / 1.4682 | 204.19 km per ms | yes |
| Round trips | 100, 500, 1,000, 2,000 km | 0.98; 4.90; 9.79; 19.59 ms | yes |
| 7 ms budget | 7e-3 x 204.19e3 / 2 | 714.7 km one way | yes (the 7 ms is a round trip; wording could say so) |
| Transfers | 8.4 and 53.5 MB at 100 Mbit/s and 1 Gbit/s | 0.672, 4.28 s; 0.067, 0.428 s | yes |
| Ratio to propagation | 4.28 s / 4.897 ms | 874 (878 from rounded inputs) | rounding only (item 31) |
| Not in the chapter, needed for item 3 | 8 GB x 1,139.51 tokens/s against 2 x 844.8 GB/s | 9.1 TB/s against 1.69 TB/s | exposes the batch-1 assumption |

Nordvik and Hansa facts agree with `docs/EXAMPLE_ORGANISATIONS.md` (no data centre of its own, regional shared-services platform, imaging at the modality, retrieval over records, German colocation, fixed-size inference estate, record identifiers HWD-NR-0701, TKL-NR-0701, HWD-HM-0701 in the book's format). The chapter adds no new organisational fact. It does not use the profile's road-maintenance machine due March 2027 (item 16). The YAML parses. The reference in the YAML comment to "the Python check in Appendix A" depends on `research/appendix_a_07.md` reaching `docs/28_appendix_a_code_examples.md`.

## Counts

Total 32: 22 SUBSTANTIVE (items 1 to 22; item 22 is pending the fact-check) and 10 COSMETIC (items 23 to 32).
