# Critic report, Chapter 5 (TPUs and custom asics), round 2

Date: 2026-12-04. File reviewed: `docs/05_tpus_and_custom_asics.md` as revised after round 1. Read: `research/QUALITY_RUBRIC.md`, the Chapter 5 brief (`research/WRITING_PLAN.md` 2.1), `research/critic_05_r1.md`, `research/critic_05_r1_response.md`, `research/open_issues_05.md`, the claims ledger rows cited below, Chapter 4 for the B200 figures, and the figure (`docs/images/diagram_05_custom_silicon_decision.png` and its `.mmd`). The chapter was not edited. `bookengine` is not installed in this session, so `bookengine test` and `fetch_eu_law` were not run.

I recomputed every derived number in Tables 5.2 and 5.7, the Broadcom and NVIDIA growth figures (11.5 and 56.4 billion, ratio 4.9, level 6.4), the 66.9% margin, the Europe premiums (10, 25, 50 and 7, 25 per cent), the 8t and 8i ratios, the Trn3 3.75 and Trn2 1.95 ratios, and the KV cache (0.537 GB per 4,096-token sequence). They match, with one unit error (objection 11). The objections below concern argument, grading and labels.

Prose count by my own method (tables, code, citations, Sources and the usage-mode table excluded): about 6,870 words. That is under the 7,000 ceiling, but 120 above the author's stated 6,750 and above the author's own 6,800 ceiling. Treat the count as unverified until it is run with the engine's method.

## Status of the round 1 substantive objections

| r1 | Status | Note |
|---|---|---|
| 1 Proposition 2 baseline | Resolved in form; a new dependency is exposed (objection 1) | Baseline rule, Table 5.2 and the restated proposition are sound on the printed numbers |
| 2 T0 | Resolved | Opening, "What this means" and Summary agree that T0 is open for the TPU line |
| 3 Worked example and T2 | Resolved | No price per token; InferenceX figure placed beside it with reasons; "T2 untested" |
| 4 Table 5.7 like for like | Mostly resolved; three residual defects (objections 2 and 11, and B200 in 12) | Model fits one chip, KV column, blocks by purchase model, INT8 named, crossover dropped |
| 5 Counter-position | Mostly resolved; two defects (objections 4 and 5) | Defined, attributed to the book, six arguments, growth rates, labels boundary |
| 6 Falsifiers | Declared, not truly resolved (objection 6) | Several falsifiers do not test the proposition they sit beside |
| 7 MLPerf | Resolved for v5.0 to v6.1; scope and one omission remain (objection 7, minor 14) | |
| 8 Labels | Not fully resolved; the standard is applied unevenly (objection 3) | |
| 9 Proposition 1 | Resolved, but see minor 15 | |
| 10 Figure | Resolved against the text; one internal tension (minor 17) | |
| 11 Inf1 and T5 | Resolved in the body; the Summary overstates (objection 9) | |
| 12 InferenceX limits | Resolved | Price basis, 30% external figure, E4 for Google-submitted recipes are in the text |
| 13 Europe | Resolved except two items (objections 7 and 8) | GPU baseline added, availability limited to files checked, DORA by article |
| 14 Research question | Resolved in wording; the definition of "taking" does not match the falsifiers (objection 4) | |

## Substantive objections

**1. Proposition 2, Table 5.2 and the T0 remark depend on an Ironwood peak whose basis the chapter says is not stated.**
Location: Table 5.1 Ironwood row ("dense or sparse not stated"); Table 5.2 rows "v5p to Ironwood" and "v4 to Ironwood"; "Two lines, and what grew in each"; Table 5.9 row 2; "What this means" T0 paragraph; Summary paragraph 1.
Rubric: 2, 21, 25, 26; the rule in WRITING_PLAN 1.1 (record "basis not stated" and do not compare).
Problem: The finding "bandwidth per TFLOPS fell at Ironwood (6.0 to 3.2)" and "peak grew 5.03 times against bandwidth 2.67" holds only if the 2,307 TFLOPS bf16 is a dense figure. If it is a sparse-equivalent figure, as the chapter itself allows for Trainium3, the peak step halves to about 2.5 times, roughly level with bandwidth (2.67), and bandwidth per TFLOPS rises to about 6.4. The v5p-to-Ironwood step, the "memory binding harder" remark and the weakened-proposition verdict then reverse or vanish. The chapter applies its own rule to Trn3 and Ironwood in Table 5.8 and Practical guide rule 1, and not to Table 5.2. The Trillium and v5p rows are not affected; the Ironwood rows are the ones that carry the conclusion. A chip with two dies (press-reported, not verified) is also compared per package with single-die parts, unstated.
Fix: Add a sensitivity line to Table 5.2 (Ironwood at dense and at half), and state that the Ironwood-step conclusion holds only on the dense reading; restate Proposition 2 as holding for v4 to v5p and v5e to Trillium without condition and for the Ironwood step conditionally. The T0 remark ("consistent with memory binding harder") must carry the same condition.

**2. The Trainium3 price rows rest on a chip-count divisor that is not in the text and that the open issues record as unconfirmed.**
Location: YAML (`Trainium3` on demand, 10.7455; capacity block 4.47; `Trainium2` 2.235); Table 5.7 rows "AWS on-demand: Trainium3" and the Capacity Block Trainium rows; "What the arithmetic shows" (2.4 times; "On AWS on-demand Trainium3 is lowest (456 against 487 and 562)"); counter-position "price signal"; Table 5.9 row 3 (factors 2.2 and 2.4); `open_issues_05.md` gaps_05d item 8 and gaps_05b item 4.
Rubric: 26 (reproducible), 8, 12, 25.
Problem: GPU on-demand is stated as instance price divided by eight. The Trainium3 on-demand price is given per chip with no instance price and no divisor, and the ledger gaps say that the Trn3 UltraServer chip count was not confirmed on an AWS page (64 on the price list, 144 in the announcement, Table 5.3 says "up to 144"). The on-demand ordering (the only cross-part on-demand statement) and the "2.4 times" factor are proportional to that divisor. The factor is also anomalous: Trainium3 Capacity Block is 2.4 times cheaper per chip-hour than its own on demand, while the GPU Capacity Blocks are 0% to 15% above theirs. A unit difference (chip, accelerator, NeuronCore pair or instance) would produce exactly this pattern, and the chapter does not rule it out. The same rows are then used as the "price signal" in the strongest case for the counter-position, so an unchecked ratio is carried into the argument that matters most. The Europe column says these Capacity Blocks cannot be bought in Europe, which the chapter does state.
Fix: Show instance price, instance chip count and source for each Trainium row in the YAML and Table 5.7; confirm the unit of the Capacity Block fee on the AWS page; if it cannot be confirmed, remove the 2.4 factor, the "Trainium3 is lowest" sentence and the price signal from the argument, or label them "unit unconfirmed". Add one sentence on why a reservation could be priced far below on demand for Trainium and not for GPUs (promotional or capacity-fill pricing is a rival reading to margin pass-through).

**3. The three labels for the future are applied by an uneven standard.**
Location: Table 5.5 (Label column); "Labels for the forward statements"; Europe section (Rhea1, SiPearl and Axelera server); counter-position paragraph 2 ("the capital and revenue above" under *Observable*).
Rubric: 16, 25.
Problem: The rubric's *expected* needs a stated trend or a decided instrument. (a) Qualcomm's AI200 "expected in 2026", dated and with a named customer (28 October 2025, unmet), is *speculation*, while Google's 8t and 8i "later this year" (22 April 2026, also unmet at the as-of date) and the SiPearl and Axelera server "from 2027" (basis: "their statement") are *expected*. A dated vendor promise is the basis in all three. (b) Huawei's 950PR "Q1 2026" is already past, shipment unconfirmed, and the label *expected* is attached to a date that has gone by; the 2026 keynote does not mention it. (c) "The capital and revenue above" is labelled *observable*, but "the capital and revenue above" includes Broadcom's USD 21.7 billion next-quarter outlook and Alphabet's 2026 capex guidance, which are forward statements. (d) The "Observable/Expected/Speculation" boundary in the paragraph is explicit for the counter-position items but not for Table 5.5, which uses its own wording ("dated vendor commitment").
Fix: State one rule (for example: *expected* only where the vendor's statement is dated, priced or contracted and the part has a delivered predecessor or a reported milestone; an undated, unpriced or already-missed date is *speculation* or "overdue"), apply it to Google 8t and 8i, Qualcomm, Huawei 950PR, Rhea1, the SiPearl and Axelera server and Anthropic's 2026 capacity, and move the Broadcom outlook out of *observable*.

**4. The operational definition of "taking work" does not match the falsifiers or the answer.**
Location: "The propositions this chapter tests" (definition: "a rising share"); Table 5.9 row 6 falsifier ("a disclosed share of incremental capacity above half"); "Labels" (*speculation*: "over half of a large provider's incremental inference capacity"); counter-position claim ("take the larger share of the next increment"); research question; Answer in brief ("Not yet").
Rubric: 1, 3, 23.
Problem: The definition in the propositions is a rising share. The claim as stated in the counter-position, the label boundary and the falsifier are a majority of the increment. These are different thresholds. On the first definition, a disclosed rise in custom share at any provider would count as "taking work", and the Answer "Not yet" needs a stated reason why Broadcom's faster growth does not already meet it at the aggregate level (the chapter's reason is that Broadcom's line is not a provider-level share, which should be said at the definition). The research question uses the weaker definition and the falsifier the stronger.
Fix: Give one definition with one threshold (or two named thresholds: "rising share" and "majority of increment") and use the same one in the question, the counter-position, the labels and the falsifier. State in the definition that aggregate vendor revenue is not a provider-level share.

**5. The level-and-trajectory comparison does not state the boundary of either revenue line.**
Location: Answer in brief; "Level and trajectory differ"; Summary paragraph 3.
Rubric: 25 (energy and cost figures state their boundary; like with like), 26, 4.
Problem: "Broadcom's AI semiconductor revenue" is set against "NVIDIA's Data Center revenue" for the headline result that custom parts "grew faster in percentage and slower in dollars". The chapter says Broadcom's line understates custom silicon (Marvell and in-house programmes are outside it) but not that, to my knowledge, Broadcom reports AI revenue as accelerators plus AI networking, and that NVIDIA's Data Center line also holds networking and non-accelerator systems. Neither boundary is stated or checked against the cited press releases ([581], [421]). The dollar ratio (4.9) and the "one fifth" in the Answer in brief are the book's own arithmetic (E5) on two lines with different contents, in different quarters, the Broadcom base being a year-ago quarter in which its AI line was a small fraction of the later figure.
Fix: State from [581] and [421] what each line contains (XPU, networking, other) and the quarter ends; say whether the XPU or compute-only figures are disclosed; if they are not, call the comparison a bound on the direction of the percentage and the dollars and remove "about one fifth" from the Answer in brief or carry the boundary there.

**6. Table 5.9 falsifiers do not test the propositions they sit beside.**
Location: Table 5.9 rows 1, 2, 3, 5, 7.
Rubric: 2 ("a claim that can be wrong"), r1 objection 6.
Problem, by row:
- 1: the proposition states that the question is not measured. Its "falsifier" is a measurement, which would resolve it either way ("ahead of, or level with"); it does not show the statement wrong, and a measurement that put the array behind a tensor core would be left out.
- 2: the proposition is about past generations (Table 5.2). A future generation extends the record and does not refute it. The real way to show it wrong is a recomputation on the dense and sparse readings of Ironwood (objection 1) or a different peak basis. The second falsifier (a per-generation roofline) belongs to T0, not to this proposition.
- 3: "list price per chip-hour ranks parts in the order of measured cost per token" would support the proposition's first half (price tracks a physical quantity) and says nothing against "is not a token price". The test of "not a token price" is a measured cost per token that differs from bandwidth per dollar in rank.
- 5: "an audited decode result for a custom part" cannot falsify "thin": one result is still thin. A threshold is missing (for example, entries at stated models in more than one round or by more than one custom family).
- 7: a three-part proposition (rented service; no European inference result; US-designed second source) with two falsifiers that address the first two parts only. The third part is a fact, not a claim that can be wrong, and should be separated.
Fix: Rewrite each falsifier as an observation that would make the verdict false, with a threshold, and split proposition 7. Where a verdict is an absence ("not measured", "not found"), say "not testable on the record" rather than a verdict.

**7. Proposition 7 states an absence more widely than the search supports.**
Location: Proposition 7 ("no European-designed data-centre accelerator has published inference results"); Table 5.9 row 7; Europe section last sentence ("No published inference result ... was found"); Summary paragraph 3 ("a European organisation has no European second source in data-centre accelerators").
Rubric: 8, 4, 12.
Problem: The body says "was found"; the proposition and the Summary say "has published" and "has no second source". `open_issues_05.md` gaps_05c item 19 records that Graphcore (UK), Kalray, Semidynamics, Chips JU and other European efforts were not researched, and MLPerf rounds before v5.0 were not searched, so a European submitter in an earlier round would not be seen. The search covered EPI, SiPearl, Axelera, VSORA, Openchip and DARE only. "Second source" is also undefined (an accelerator a European buyer can buy, rent or both).
Fix: Restate as "none found among the programmes examined (list them)", add the unsearched programmes to Table 5.8, and either search earlier MLPerf rounds for European submitters or state that they were not searched at the proposition.

**8. The Answer in brief, Table 5.9 and Proposition 7 contradict the Europe section on Trainium Capacity Blocks.**
Location: Answer in brief ("without Trainium Capacity Blocks in the regions checked"); Table 5.9 row 7 ("Trainium Capacity Blocks are not listed in the regions checked"); Europe section ("Trn1 Capacity Blocks are offered in Stockholm").
Rubric: 1 (answer matches body), 23.
Problem: The body says a Trainium1 Capacity Block is listed in Stockholm; the answer and the verdict say there are none. The intended statement is Trn2 and Trn3 only.
Fix: Say "Trainium2 and Trainium3 Capacity Blocks" in the answer, the verdict and the falsifier.

**9. The Summary's verdict on T5 and the "tests" claim in the opening are stronger than the body.**
Location: Opening paragraph ("It tests T1 ... T2 ... T5"); Summary paragraph 3 ("T5 is supported by two software-lifetime cases, the financing structure ... and the US design dependency"); Table 5.9 (no T5 row); "Software lifetime" paragraph ("Two cases are not a pattern"); "What this means" T5 paragraph.
Rubric: 21, 17.
Problem: The body says two cases are not a pattern, one of them (TPU v2) is a documentation line about an API, and the Inf1 case is "virtual environments and AMIs" with the instances still priced. "What this means" says "finds a dependency"; the Summary upgrades it to "supported". The financing dependency (a design partner's credit exposure) is a dependency of the supplier, not shown to be a dependency of the buyer. T1 is called "tested" in the opening, but the Summary says it has no independent measurement behind it, and T2 is "untested here". The opening says the chapter tests three theses of which one is untested and one rests on statements.
Fix: Use one verdict vocabulary (supported, weakened, open) per thesis in the Summary, consistent with "What this means"; for T5 say "supported in one respect (design dependency common to all merchant and custom parts) and illustrated by two software-lifetime cases"; reword the opening to "bears on T1, T2 and T5".

## Minor objections (do not block, several should be fixed in the same pass)

**10. Hansa paragraph contradicts the Europe section.** The Hansa paragraph cites Frankfurt Inf2 (+50%) against p5 (+25%) and concludes "the regional premium is not specific to custom parts". The Europe section says the Inf2 Frankfurt premium is twice that of the GPU families. Use the Europe section's wording ("mostly a regional price level, with Inf2 in Frankfurt the exception") in the Hansa paragraph and the Answer in brief. (Rubric 23.)

**11. Unit error for Trillium capacity.** Table 5.1 and Table 5.7 give Trillium as 32 GB; ledger row 05a-18 quotes the vendor page as 31.25 GiB usable "out of 32 GiB". Every other Google and AWS capacity is converted from GiB (v5e 17.2, Ironwood 206.2, Trn2 103.1). Trillium should be 34.4 GB, and the sequences that fit become 49, not 44; the 2.0 times in Table 5.2 is unchanged. Table 5.7 also takes full capacity, not the usable figure the vendor gives. (Rubric 25, 26.)

**12. B200 capacity, with the page of each figure.** Chapter 5 uses 192 GB in Table 5.6 (from [415], "HBM3e up to 192 GB at up to 8 TB/s") and 180 GB in Table 5.7 and the YAML (DGX B200 page [412], 64 TB/s over eight). Chapter 4 gives both in its Table 1 B200 row (line 65: "180 GB (DGX B200 page) or 192 GB (blog table)", with "must not be mixed"), says in "The SKU" (line 116) that Blackwell has 180, 186 or 192 GB depending on the source and that the chapter uses one source per statement, uses 192 in its balance paragraph (line 102) and in its script (line 167), and 186 GB per GPU for GB200 NVL72 by division (line 66). The Chapter 5 text explains the 64 TB/s division but not the 180 GB, so the reader sees 192 in one table and 180 in the next. Add a sentence in the assumptions that the capacity is from [412], that [415] gives 192, and that the 192 reading adds 22 sequences (342 against 320). Open issue R2-9 is therefore real; reconcile by sentence, not by changing the figure. (Rubric 23, 25.)

**13. "Specialisation wins on energy (E2)" in the counter-position.** The sentence opens the strongest case as if established, while Proposition 1 is "open" and the energy section lists the limits (45 nm, DRAM not HBM). Write "the case holds that specialisation wins on energy (E2 for the principle, not measured against a current tensor core)". The sentence "the margin a designer can hope to avoid" repeats the NVIDIA gross-margin reading that the business-logic section says the book does not draw; mark it as the counter-position's argument. (Rubric 17, 3.)

**14. MLPerf scope and a known omission.** The ledger records that Google's post on v5.0 mentions a Trillium submission to MLPerf 4.1; the chapter says only that earlier rounds were not searched. Say that an earlier Trillium entry is reported (Google's own post), or search v3.0 to v4.1; the repositories exist and only the file path differs. Proposition 5 in the list at the top carries no round scope. The InferenceX "E1 for SemiAnalysis's own runs" differs from gaps_05d item 9 ("not E1 in the strict sense"); state the E1 criterion used. (Rubric 4, 9, 12.)

**15. Proposition 1 verdict language.** Table 5.9 row 1 and the Summary say "open", which is right. The brief for the chapter asks for a stated claim; as written, proposition 1 is a statement that a measurement is missing. Consider moving it to "What the chapter does not establish" and keeping five or six real propositions. (Rubric 2.)

**16. Answer in brief wording.** "Financed and deployed at scale by their designers" conflicts with the labels paragraph ("deployment at that scale is not [shown]"). Use "financed at gigawatt scale and deployed in counts of hundreds of thousands of chips (Meta, AWS), with no power figure". Table 5.9 row 2 says "Weakened as first framed" and row 5 "narrower than first stated": these refer to earlier drafts the reader never sees. State the verdict on the proposition as printed. (Rubric 6, 29.)

**17. Figure.** Eleven boxes; labels within 45 characters and 7 words. It now agrees with the Marvell text. One internal tension: the "In-house" note and the two "Partner model" notes hang on the same programme box, but the decision path reaches that box only through "Design partner and financing in place?" So an in-house programme is not a path of the figure. Either split the programme box into "In-house" and "With a design partner", or move the in-house note to the caption. The box "Merchant GPU or rented service" and "Rent as a cloud service" overlap; the second is a rented custom or merchant service. (Rubric 30.)

**18. Cross-chapter measure.** Chapter 4 reports the balance of a part as FLOP per byte (139, 201, 295 for V100, A100, H100). Chapter 5 reports the inverse, GB/s per TFLOPS. Ironwood at 3.2 GB/s per TFLOPS is 312 FLOP per byte on the dense reading, close to the H100's 295, a comparison the reader cannot make without converting. Use one measure or give both once. (Rubric 23.)

**19. Europe scope.** Table 5.7 marks Ironwood "Yes, europe-west2" (London); the book's regime is the Union. State that europe-west2 is in the United Kingdom, or use an EU region. Trn2 and Trn3 cells read "No: Ohio, Hyderabad, ..." (a list of where they are, under a column about Europe); rewrite as "Not listed in Europe; listed in ...". DORA articles were read from the Cellar text and `fetch_eu_law` was not run (R2-4): run it and record the date before closing. (Rubric 18, 29.)

**20. Length and the stop rule.** About 6,870 words by my count against the 7,000 ceiling; the author's own count of 6,750 differs by 120 words. Run the engine's count. This is round 2 of a minimum of three; the factcheck of the revised text (new sources [553], [592], [555], [698]/[699] provisional numbers in R2-1) is outstanding.

## Verdict

Not closable. Round 1 is largely resolved: T0, T2, the worked example, the counter-position and the Europe findings are now argued honestly, and the arithmetic reproduces. What remains are defects that the revision introduced or exposed: the Ironwood basis on which Proposition 2 and the T0 remark turn, an unconfirmed chip-count divisor under the Trainium rows that feed the "price signal", an uneven labelling standard, a definition of "taking work" that does not match its falsifiers, an unstated revenue boundary under the headline dollar comparison, falsifiers that do not test their propositions, an absence stated more widely than it was searched, a contradiction between the Answer in brief and the Europe section, and a Summary that upgrades two verdicts.

Count of substantive objections: **9** (items 1 to 9). Minor objections: 11 (items 10 to 20). Objections 1, 2, 5 and 8 change the Answer in brief or the Summary and should be done before round 3.
