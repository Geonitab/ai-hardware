# Critic report, round 2: Chapter 3, From CPU to accelerator

Date: 2026-12-04. File read in full: `docs/03_from_cpu_to_accelerator.md` (round 1 revision applied). Read against `research/QUALITY_RUBRIC.md`, the Chapter 3 brief, `research/_work/critic_03_r1.md`, `research/claims_03.md` (grades), and `docs/02_foundations.md` (terms). I recomputed the worked example (all printed results reproduce) and parsed the YAML (it loads). `bookengine` is not installed, so I did not re-run `fetch_eu_law`; the Decision citation was verified in `factcheck_03_r1.md` and the chapter now follows it. I did not edit the chapter. Dead anchors and citation labels are ignored as instructed.

Length: prose is 6,913 words with citation labels stripped and 7,219 with the visible labels, tables and code excluded. That is at the 7,000 ceiling by either count, and objections S1 to S5 need words. Cuts are listed under C2.

## Verdict

Round 1 was taken seriously. The chapter has moved from a sequence it could not support to an honest finding that it can: T0 is open at L3, L4 and L5, memory is named beside arithmetic, and no row is E1. Every proposition now has a "Wrong if". The scope paragraph, the argument/status split of the timeline, the ECA 20 percent treatment, the capex caveats and the "dense first" ridge-point rule are good. It is an argument, not a survey, in Propositions 1, 2, 4, 5 and 6. It is not yet closable: ten substantive objections remain (S1 to S10), most of them cheap to fix, and this is round 2 of the three the stop rule requires.

---

## Round 1 objections, status

1. **Sequence L1, L2, L3 asserted as time order. RESOLVED.** Proposition 4, the Answer in brief, the timeline note and "What this means" now say "coexistence is the better description" and that the order is the book's reading; AlexNet's "memory and training time" is quoted whole; Proposition 4 has a "Wrong if". Residue: the figure (S10).
2. **"Binding constraint" in two senses. RESOLVED, with one cosmetic residue.** The opening paragraph states the proxy (authors' own limit statements, leading deployment, hypotheses for Chapters 4 to 15) and uses Chapter 2's definition; the timeline has a Workload column. Residue C1.
3. **No row shows L2 relieved; L3 on one source. RESOLVED by downgrade.** The timeline note says so, the scope paragraph says HBM, NVLink and InfiniBand are absent and homed in Chapters 9 and 11, and T0 is "open at L3, L4 and L5". This was my second option in round 1 and it is accepted.
4. **Three (s) rows: selection, GPT-3, no E1. RESOLVED.** GPT-3 is now (b) with "the paper's design response"; the note says the rows are not a systematic sample, no search for a contrary document was run and none is E1. Residue: S9 (E1 exists for training time).
5. **Proposition 3 non sequitur. PARTLY.** The AlexNet paragraph is retitled "the moment the hardware limit became visible" and Proposition 3 now says "a hardware event among others, with data and network design as co-causes". The claim is now small enough to hold. But its "Wrong if" (CPUs reaching the same result at comparable cost in 2012) is never tested or reported as untested, and the Summary's "was ready when deep learning needed arithmetic" is stronger than the Raina 2009 evidence (dual-core baseline, "up to 70 times"). See S4 and C6.
6. **Counter-position not at its best. PARTLY.** Proposition 6 is correctly restated as compute scaling; the 60 to 95 percent is correctly labelled as chips, money and time; the limits on the 44 times and the 8-month halving are in. Still open: data, and the converse views, are named but dismissed as "not in the bibliography and not tested" (S2), the "matched Moore's law" misreading (S3), and the research question's third clause is unanswerable by its own account (S1).
7. **Demand shock untested chain. PARTLY.** Revenue is called supply-side, FY2023 is called mostly pre-ChatGPT, rival causes are named, Proposition 5 is "consistent with, does not prove". Residue: the capex half of Proposition 5 (S6).
8. **Conclusions outside "What this means". RESOLVED.** "The sentence tested", "The book concedes" and the verdicts in the Europe subsections are gone; the Europe section reports. What remains in the body is labelled "the book's reading" or "the book's arithmetic", which is acceptable. Residue in the Summary (S4).
9. **New claims in Summary / T5 verdict placement. PARTLY.** "As well as in silicon" is cut and the T5 verdict is in "What this means". But the Summary still misattributes the 20 percent target and gives no T5 verdict (S4).
10. **Europe test. PARTLY.** Done: the unit is defined (Union versus United Kingdom), "volume" is defined and scoped to data-centre accelerators, edge and automotive are excluded by name, "volume is the book's yardstick", the ASML control test is announced, Intel is demoted to "bears on the Chips Act's ambition, not on the sentence". Open: S5.
11. **Legal precision. RESOLVED.** Decision 2022/2481 is cited at Article 4(1), point (2)(b) as the fact-check found; the AI Act paragraph says "systemic risk" and the Article 51(1)(a) link; the Chips Act 2.0 sentence is attributed to the Commission's page in the text.
12. **Demand label and mixed column. RESOLVED.** The quarter is separated from the annual table; "Data Center revenue of USD 107.6 billion" and the total-revenue outlook of USD 130.0 billion are distinguished, and the fact-check settled the headline (total 115.8, Data Center 107.6). The 2.3 times FY2024 recomputes (2.26).
13. **Ridge-point issues. PARTLY.** (b) fixed: 2,706 for two operations per MAC, the paper's 1,350 for one, the convention stated. (a), (c), (d) fixed: dense first, FP8 caveat, "illustrates, does not show", on-chip reuse. New error in the same paragraph: S8.
14. **Spec detail against the chapter's own rule. RESOLVED.** TDP, node, core counts, partitioning and NVL72 composition are gone; only dates and the inputs to the ridge-point example remain.
15. **Timeline half empty. RESOLVED.** Split into a seven-row argument table with Workload, relieved and next columns, each marked (s) or (b), and a dated status register, one product-event per row. New dating defect in the register: S7.
16. **No falsifier per proposition. RESOLVED, with residue.** All seven propositions have "Wrong if". T0's Chapter 1 falsifier is answered in "What this means". Residue C6, C9.
17. **Scope. RESOLVED.** The Scope paragraph is present and honest ("weighted towards United States suppliers"). The only remaining question is whether its list of omitted hardware leaves T0 testable; it does, because T0 is now reported open.

---

## New and remaining objections

### Substantive

**S1. Rubric 1. The research question contains a clause the chapter says it cannot answer.**
Location: research question box; Answer in brief last sentence; "What this means", last sentence of the T0 paragraph.
Problem: the rubric requires a question "that can be answered from the evidence the chapter uses". The third clause ("how much of the progress is owed to hardware rather than to algorithms and data") is answered "cannot be stated". An unanswerable question is a scope statement, not a research question, and a hostile economist will say the chapter poses it and walks away.
Fix: drop the clause from the question and state it once in the scope paragraph ("the chapter does not apportion progress between hardware, algorithms and data; the best decomposition available separates compute scaling from algorithms, not chip efficiency from spend"), or add the missing decomposition. Keep the Answer in brief and the Summary aligned.

**S2. Rubric 3. The counter-position is still not stated at its best.**
Location: "The counter-position" first paragraph, last two sentences.
Problem: data and the two rival readings (that available hardware decided which algorithms won; that scale and compute were the cause) are named and then set aside as "not in the bibliography and not tested". A reader cannot tell whose views these are. A computing historian will name them in one breath (the hardware-lottery and bitter-lesson arguments) and note that the second is the strongest argument for the book's side and the first the strongest against its framing. Data enters the chapter only as the Chinchilla token ratio and "the ledgers do not measure the data". The rubric requires the strongest opposing view "with the evidence for it".
Fix: verify and add one source for each position to the bibliography (writers' range), state each in two sentences, and say what in the chapter's evidence bears on it (for example, that a GPU programmable in C existed in 2006 to 2007 is the hardware-lottery point read from the other side). If that cannot be done within the word limit, remove the sentence naming them, so the chapter does not point at a gap it will not fill.

**S3. Rubric 8, 10. "What this means" misstates Hernandez and Brown.**
Location: "On the counter-position": "The book accepts that algorithmic gains in vision matched Moore's law".
Problem: the source reports 44 times in algorithmic efficiency against 11 times from Moore's law, which is about four times larger (30 against 11 on the footnote's epoch count), and says hardware and algorithmic gains "can be on a similar scale". "Matched" is neither. The body of the chapter is correct; the conclusion contradicts it.
Fix: "that algorithmic gains on one vision task exceeded the Moore's-law comparator (44 times against 11)", and keep the comparator caveat already in the body.

**S4. Rubric 17, 21. The Summary still makes claims the body does not carry, and omits T5.**
Location: Summary paragraphs 1 and 3.
Problems:
(a) Paragraph 3: "the auditors find the Chips Act very unlikely to reach its 20 percent target". The body says the 20 percent is in Decision (EU) 2022/2481, not in the Chips Act, and that the ECA says the strategy "is very unlikely to be sufficient". The Summary reintroduces the misattribution that the chapter takes care to correct. Substantive on rubric 18.
(b) Paragraph 3 says "supported by absence for data-centre accelerator volume" and drops the qualifier that the body and "What this means" give ("an absence in an evidence base built for this chapter", no search method). A Summary that reads as support where the body says no one looked is the new-claim defect of round 1 item 9 in smaller form.
(c) Paragraph 1: "AlexNet, the V100, the first TPU and the A100 each raised arithmetic throughput at L1 Silicon" and "was ready when deep learning needed arithmetic" are the book's reading (b) in the timeline and are not stated in "What this means". The first TPU raised the energy and cost of 8-bit inference, not "arithmetic throughput" in the sense used for the V100.
(d) Rubric 21 asks for supported, weakened or open per tested claim. The chapter tests T0 and T5; the Summary says what happened to T0 and to the Europe sentence but gives no status for T5. "What this means" has it ("does not measure their effect on delivery time or cost, which T5's falsifier requires").
Fix: (a) "the auditors find the strategy very unlikely to be sufficient for the 20 percent target of Decision (EU) 2022/2481"; (b) restore the qualifier or relabel as "open: no evidence either way in the ledger"; (c) move to "What this means" with the (b) label, or cut; (d) one sentence: T5 is open here, dependencies are sourced facts, their cost is unmeasured.

**S5. Rubric 3, 4. The Europe test is fairer but still asymmetric and still leaves a one-line fact open.**
Location: "Upstream", "IP: Arm", "Compute programmes", "European processors and accelerator companies"; "What this means", Europe paragraph.
Problems:
(a) Asymmetric control test. Arm is "weakened" because it is UK-registered, SoftBank-controlled and its cores need export licences. The text then says "The same control test applies to the tools" and "the ledger does not evidence ASML's dependence on United States content", but "What this means" still calls the tools claim "supported". The ledger does hold the ECA sentence that export of ASML's equipment to China was restricted "as the outcome of discussions between the US and the Netherlands". One test has been run on IP and announced but not run on tools; the difference in verdicts partly reflects effort. Fair: "supported as a statement about where tools are made; control and export decisions not tested", for both.
(b) "Supported by absence" for volume (see S4(b)). The chapter does not say what search for European data-centre accelerator volume was run. Graphcore, the one European accelerator maker with shipped systems and a documented commercial outcome, is cited only for its acquisition date with "the ledger holds no record of its shipments". An absence is evidence only if the search was capable of finding the thing; state the search, or call the volume part open.
(c) "Which accelerators the AI Factory sites chose was not established" appears in the Europe section, in "What this means", in the Nordvik paragraph and (as "not established") in the Summary. A Commission official can answer it from EuroHPC procurement pages. It is also direct T5 evidence (public European compute buying non-European accelerators would be the dependency, sourced). Leaving it open four times draws attention to the gap.
(d) The ECA "focuses on ASICs" is quoted in the scope sentence of the section without a citation (rubric 8).
Fix: (a) state the tools verdict with the same qualifier as IP; (b) state the search or relabel "open"; (c) open the EuroHPC pages and report, or drop the three repeats and say once that it is outside the evidence; (d) add the ECA citation.

**S6. Rubric 8, 2. The capex half of Proposition 5 is not shown by the table.**
Location: Proposition 5 ("Revenue and capital expenditure rose steeply after November 2022"); capex table and the sentence "The table has no pre-2022 series and so cannot show a shock".
Problem: the capex table starts in 2024 (Microsoft fiscal 2024, Alphabet and Amazon 2024, Meta 2025 only), so it cannot show a rise "after November 2022", and the chapter says so beside the table. The proposition and the table disagree. Six sources (394 to 399) are cited once each for a table whose only job is to show a rise that its own caveat says is not comparable.
Fix: restate the proposition as "NVIDIA Data Center revenue rose from fiscal 2024; company capital expenditure rose in the years shown and is expected to rise (labelled)", or give a pre-2023 point for each company; or reduce the capex table to a sentence and drop sources.

**S7. Rubric 11, 25. The status register assigns calendar years that its sources do not give.**
Location: register rows "2022, H100, shipping started in fiscal 2023, to 29 January 2023" and "2024, Blackwell, Q4 of fiscal 2025, to 26 January 2025"; "What this means", "NVIDIA's filings record four production steps".
Problem: the chapter's contribution is dating, and its own guide step 5 says to convert a fiscal date to a period. NVIDIA fiscal 2023 ran from 31 January 2022 to 29 January 2023, so "started shipping in fiscal 2023" does not place the start in calendar 2022. The fiscal fourth quarter of 2025 ran from 29 October 2024 to 26 January 2025, so the year column's "2024" is a choice, not the source's statement. The register note says the year is "the year of the first dated statement of the kind named", and a fiscal period is not a dated statement. In "What this means", "NVIDIA's filings record four production steps" counts Vera Rubin NVL72, whose source is an unaudited earnings release (E4, "per the vendor"); "four years and nine months" depends on that fourth step.
Fix: put the fiscal period in the year column ("FY2023 (to 29 Jan 2023)", "FY2025 Q4 (to 26 Jan 2025)"); in the buyers paragraph say "three filed production steps and one vendor-reported".

**S8. Rubric 23, 26. The ridge-point paragraph contradicts its own numbers.**
Location: the paragraph after the results table: "Chapter 2 computes 247 to 315 ... 295 for the H100, so the ridge point did not rise further at BF16".
Problem: the chapter's own sequence is 139 (V100), 201 (A100), and Chapter 2's 295 (H100): the ridge point rose by about 47 percent from the A100 to the H100, as much as from the V100 to the A100. "Did not rise further" is true only after the H100 (B200 281, a fall of about 5 percent, and MI300X to MI355X, a rise of about 28 percent, both Chapter 2). As written a reader takes the opposite from the chapter's own table. It also leaves out the one comparison that would help T0: the rise from the V100 to the H100 on FP16 or BF16 dense, and the flat or opposed movement after it. Chapter 2's T0 sentence ("neither confirms nor refutes movement") should be quoted as the shared reading.
Fix: "dense FP16 or BF16 ridge points of 139, 201 and 295 for the V100, A100 and H100 (the H100 from Chapter 2), then 281 for the B200 and 315 for the MI355X: a rise over three generations and none after, at BF16; the precision matters (Chapter 10)". State that the A100 and H100 are not in the argument table.

**S9. Rubric 3, 4, 25. Independent evidence exists for "relieved" and is not used or mentioned.**
Location: timeline note ("None of the rows is E1"); Practical guide step 2.
Problem: Chapter 2 grades an audited MLPerf result E1 and cites the MLPerf Training benchmark and rules (sources 231 and 235 in its bibliography). A vendor's competitor will say at once that every "constraint relieved" claim in the argument table is E3 or E4 while audited time-to-train results across generations exist. The chapter admits "none of the rows is E1" but not that E1 for the relief claims exists. For the 2012 to 2017 generations it may not (the benchmark is later); that is the answer, but it must be given.
Fix: one sentence in the limits note: audited training results exist for later generations and were not used, with the date the series begins; or add one row of E1 evidence for the A100 or H100 (source to be verified before use). Do not assert the dates from memory.

**S10. Rubric 30, 2. The figure draws the sequence the text disclaims.**
Location: Figure 3.1 and its `.mmd` (A to H chain: L1 to L2 to L3 to "L4, L5" with arrows).
Problem: arrows between layers read as an ordered sequence, which Proposition 4, the Answer in brief and "What this means" say the evidence does not show ("coexistence is the better description"). The caption supplies the status, but the first thing a board reader sees is a staircase. The figure also adds no content the text does not already hold.
Fix: redraw with L1 to L5 as parallel lanes tagged "source-stated", "one source", "book's reading", no arrows between them, and the Dennard to token-ledger frame kept; re-render the PNG.

### Cosmetic

**C1.** The opening paragraph says the history applies the idea "not to a workload class", and the timeline has a Workload column ("W1" for AlexNet and V100, "Inference" for the TPU, "Not stated" for GB200). "Inference" and "Not stated" are not Chapter 2 classes (the first TPU's workloads are MLPs, LSTMs and CNNs, outside W1 to W5 as Chapter 2 scopes them). Say so in one clause.
**C2. Padding, rubric 6.** Of 88 sources 59 are cited once; about 25 of those are register-only and do work as dated evidence. Candidates to cut or fold: Arm 1985 dates and history (349, 351, 352), which serve no part of the sentence tested; Intel Germany and Poland (348), which the chapter itself says "bears not on the sentence tested"; Moore 1965 and 1975 (303, 304) for a side correction about 18 months; three CUDA date sources (322, 323, 324) for one date; the four-row capex table (394 to 399; see S6). Cutting these gives about 250 to 350 words and 8 to 10 sources of room for S1 to S5.
**C3. Rubric 16.** "Whether the Chips Act and the compute programmes will change the picture is open" is a future statement without one of the three labels. Use "speculation" or "expected" with a basis. Esmaeilzadeh's 2024 horizon has passed and the chapter says it does not test it; one sentence could.
**C4. Rubric 23, grades.** Ho et al. is "E2, preprint" in the code comment, Thompson and Spanuth (a working paper) is E5 in the table, and Chapter 2 grades an arXiv preprint (Erdil) E5. Align with Chapter 2's final rule and put the grade in the text beside the 60 to 95 percent, since it carries the answer to the research question.
**C5.** Self-reference: "The chapter writes", "The book accepts", "the book reads". Plain statements are better in the author's voice.
**C6. Falsifiers fit evidence.** Proposition 1's falsifier ("single-thread performance per watt kept scaling") is not what the cited Hennessy and Patterson series measures (single-thread SPECint). Proposition 2's falsifier is system-level while the cited energies are circuit-level; the chapter says so in the text but not in the proposition, and does not report that the TPU's 30 to 80 times TOPS per watt (builder-measured, E2) is the nearest system-level datum. Proposition 3's and 4's falsifiers are named but not reported as untested.
**C7.** Proposition 5's falsifier (the pre-launch growth rate continuing unchanged) is not applied: 1.4 before against 3.2 after is the datum; say that the falsifier was not met and by how much, and that supply limits are not excluded.
**C8.** "Horowitz and Dally show that data movement already dominated energy in 2014" credits a 2020 source with a 2014 statement; say "Horowitz (2014) shows" and cite Dally for the instruction-overhead point.
**C9.** Employee-representative reading: nothing in the chapter reaches that reader; one sentence under Mode 2 pointing to where the workforce effect is treated would satisfy the brief.
**C10.** The usage-modes row for Mode 1 ("the best-documented load behind the revenue series") is the book's reading and not sourced; soften to "a documented launch that coincides with the revenue rise".

---

## Consistency with Chapter 2 (as it stands in the working tree)

- Binding constraint: used as defined, with the proxy disclaimed (C1 only).
- Ridge point: same definition, same two-operations-per-MAC count, same dense BF16 figures (247 to 315, 295 for the H100). The "did not rise further" sentence is the inconsistency (S8).
- Grades E1 to E5: used as Chapter 2 defines them for products (peak E3, quotient E5, vendor result E4, peer-reviewed paper E2 with builder limitation stated). Preprint handling differs (C4).
- Token ledger: referred to as "method in Chapter 2, record in Chapter 15", not redefined. Consistent.
- Workload classes: W1 to W5 used correctly in the usage-modes table and the demand paragraph; see C1.
- Re-check all four when Chapter 2 is final; Chapter 2's T0 sentence (ridge fell about 5 percent at NVIDIA and rose about 28 percent at AMD) should be cited in Chapter 3's T0 paragraph.

## Specific judgements requested

- **Argument/status split of the timeline.** Largely clean. The argument table holds six of seven rows with a workload, a relieved constraint and a next layer, each marked (s) or (b); the register holds dates, one event per row. Leaks: two argument rows carry status words in the year cell ("2017, announced", "2024, announced"), and the register's fiscal-period rows need S7. The register is justified by the brief ("later chapters use and do not repeat"); it supports the buyers conclusion (T3) and the practical guide, but no numbered proposition rests on it. Adding "status statements mix announcement, deployment and availability" as an explicit proposition would let the register carry argument, not only reference.
- **Is the Europe test fair?** Closer. The unit, the yardstick and the scope are stated, the 20 percent is in the right instrument, the ECA's measure mismatch is reported, and Intel is not misused. Not fair yet on the control test (S5a) and on the volume absence (S5b, c).
- **Thesis-level or survey?** Thesis-level in its reporting of what cannot be shown, which is the right bar for T0 and T5; the weaker parts are the survey residue (Arm history, programme detail, a 29-row register) and the unanswerable question (S1).
- **Length and padding.** 6,913 words stripped, 7,219 with labels. The cuts in C2 pay for the additions.
- **Labels on future statements.** Correct for Epoch, ASML, SiPearl, MTIA, Crescent Island, NVIDIA outlook, Amazon; one gap in C3.
- **Book's conclusions confined.** Yes, except the Summary items in S4.

## Hostile experts

- **Hardware vendor.** Ridge point and precision handled. Still: no E1 time-to-train for any "relieved" row (S9); the A100 to H100 step is the largest and is missing from the chapter's own series (S8).
- **Computing historian.** The 2009 to 2011 and 2012 CPU-cluster work remains outside the ledger, now stated; the converse positions are named but unsourced (S2); the 1990s to 2004 are scoped out only implicitly.
- **Policy economist.** Revenue as supply-side is conceded; the capex claim outruns its table (S6); "supported by absence" needs a stated search (S5b).
- **Commission official.** The AI Factory hardware question is a one-line lookup (S5c); the Chips Act is correctly separated from the 20 percent target in the body and then confused again in the Summary (S4a).

## Stop-rule verdict

**Not met.** (a) Ten substantive objections remain (S1 to S10). (b) Fact-check status for the revision is not part of this report. (c) Editor pass not yet applied. (d) This is round 2; the rubric requires at least three full rounds. Estimated remaining work is small and concentrated: S1, S3, S4, S6, S7, S8 and S10 are wording, table or figure fixes; S2, S5 and S9 each need a short verification or a deliberate cut. If S2, S5c and S9 cannot be researched in round 3, the stated alternative in each (remove the pointer, state the limit) closes the objection and the item goes to `research/open_issues_03.md`.
