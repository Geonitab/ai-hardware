# Critic report, round 3: Chapter 3, From CPU to accelerator

Date: 2026-12-04. Read in full: `docs/03_from_cpu_to_accelerator.md` (446 lines, round 2 revision), `research/QUALITY_RUBRIC.md`, `research/_work/critic_03_r2.md`, `research/_work/factcheck_03_r2.md` (first 40 lines), the relevant rows of `research/claims_03.md`, the ledger notes `ch03_notes.md`, and the relevant parts of `docs/02_foundations.md` (binding constraint, ridge points 247 to 315, grades E1 to E5, W1 to W5, usage modes). I viewed the rendered figure PNG and its `.mmd`. `bookengine` is not installed here, so I did not re-run `fetch_eu_law`; I rely on factcheck_03_r2 for the legal citations and did not edit the chapter.

Length by the strict method (paragraphs and list items; tables, code, headings and Sources excluded; citation labels stripped): about 6,800 words. Under the 7,000 ceiling. No length objection.

## Verdict

The chapter now meets the rubric on every ground that mattered in round 2: the research question can be answered, the counter-position is stated with its evidence and limits, the Europe test is symmetric and states its search, T0 and T5 are reported open with reasons, and no row is claimed E1. Two small substantive defects remain, both in the book's conclusions (a sentence that contradicts the paragraph around it, and a Summary verb stronger than Proposition 2 allows). Each is a one-clause fix and needs no research. Otherwise there is nothing that a hostile expert would raise first.

---

## Round 2 substantive objections S1 to S10

| # | Status | Location and reason |
|---|---|---|
| S1 Unanswerable third clause in the question | RESOLVED | Research question box now has two clauses. The apportioning of progress between hardware, algorithms and data is stated once in the Scope paragraph ("does not apportion ... separates compute scaling from algorithms, not chip efficiency from spend") and in Proposition 6. Answer in brief and Summary agree with the box. |
| S2 Counter-position not at its best | RESOLVED (by the alternative the critic allowed) | "The counter-position" no longer names unsourced positions. It states Hernandez and Brown and Ho et al. with figures and limits, adds Chinchilla, then says what the evidence answers (two parts) and cannot answer (data; whether available hardware shaped which algorithms succeeded). The strongest quantitative form of the opposing view is present, and the converse is conceded in the final sentence of the first paragraph. No dangling pointer to an unsourced position remains. |
| S3 "Matched Moore's law" misstatement | RESOLVED | "What this means, On the counter-position" now reads "algorithmic efficiency gained 44 times against 11 for the Moore's-law comparator", which is what the source reports. The body keeps the 30-times footnote and the comparator caveat. |
| S4 Summary misattribution, absence qualifier, TPU "arithmetic", missing T5 | RESOLVED, with one residue (see N2) | (a) The Summary says the Chips Act has no 20 percent figure, names Decision (EU) 2022/2481, Article 4(1), point (2)(b), and says the ECA finds the strategy "very unlikely to be sufficient". (b) "supported only by absence in the evidence base built for this chapter". (c) The Summary now says "in the book's reading, the V100, the first TPU and the A100 each raised throughput at L1 Silicon", labelled, and consistent with the (b) marks in the argument table. (d) The final paragraph gives T5: "open: dependencies are visible in the sources, and their effect is not measured here". |
| S5 Europe test asymmetric; open lookups; uncited ECA ASICs | RESOLVED | (a) Both IP and tools carry the same qualifier in "What this means" (E4 and E5, ECA corroboration, control and export decisions not tested beyond the ECA's sentence). (b) The search is stated in the section opening (ECA, Chips Act and Decision, three of 19 EuroHPC sites, SiPearl, Graphcore; 16 sites not looked up) and the volume sentence is marked "not secure". (c) The three AI Factory systems are opened and reported (HammerHAI, IT4LIA, MeluXina-AI; Axelera in two, NVIDIA in all three, no volume stated). (d) ECA paragraph 06 and 03 are quoted and cited. The two senses of "Europe" (Union, United Kingdom) are separated, and "volume" is defined as the book's yardstick. |
| S6 Capex half of Proposition 5 | RESOLVED | Proposition 5 now says "the capital expenditure data begin in 2024 and cannot show one". The capex table is cut to Alphabet and Amazon with their definitions, and the text beside it repeats the limit. |
| S7 Calendar years assigned to fiscal periods | RESOLVED | Register rows are keyed "FY2023 (to 29 January 2023)", "FY2025 Q4 (to 26 January 2025)", "FY2026 Q2 (to 27 July 2025, derived)", "FY2027 Q3 (to 25 October 2026)". The ordering rule is stated. The buyers paragraph says "three filed production steps ... and one vendor-reported step in an unaudited release". The "four years and nine months" and Hansa's "four production steps in under five years" recompute from the fiscal calendar (31 January 2022 to 25 October 2026). |
| S8 "Did not rise further" contradicted the numbers | RESOLVED | The paragraph now gives 139, 201 and 295, the 47 percent step from the A100 to the H100 (295/201 = 1.47, recomputed), then 247 to 315 across Chapter 2's 2023 to 2025 parts, "a rise over three generations and no clear rise after", with Chapter 2's within-vendor statement (about -5 percent NVIDIA, about +28 percent AMD) quoted as the shared reading. It says the H100 is not a row of the argument table and that FP8 is not shown. |
| S9 E1 exists for later generations and is not mentioned | RESOLVED | The note under the argument table says none of the rows is E1, names Chapter 2's audited benchmark (MLPerf Training, source 231), says it post-dates the generations before 2017, and says audited results for later generations are for Chapters 4, 14 and 15. The limit is stated and the pointer given. |
| S10 Figure drew a sequence | PARTLY (residue is COSMETIC, see N5) | The arrows between layers are gone and the PNG shows L1 to L4 and L5 as separate boxes with three styles; dashed edges and the caption say none is causal. Residue: the vertical stack in L1, L2, L3, L4-L5 order with one dashed arrow into L1 and one out of the last box still invites a top-to-bottom reading, and the caption's "L1 and L2 are source-stated" sits beside a table that marks every "constraint relieved" cell for L1 as (b). See N5. |

Summary of round 2: nine RESOLVED, one PARTLY with a cosmetic residue.

Round 2 cosmetic items: C1 (Workload column outside W1 to W5) resolved by the sentence in the timeline introduction; C2 padding cut (Intel, Meta and Microsoft capex, register-only rows dropped); C3 resolved (the Chips Act sentence is labelled *speculation*); C6, C7, C8, C10 resolved; C4 and C9 remain in part (N4, N6 below).

---

## Consistency with Chapter 2 (final)

- **Binding constraint.** Chapter 2 (line 136): "the layer with the lowest attainable rate". Chapter 3 states that definition and says plainly that the history applies it to the leading deployment of each generation, with the authors' own statements as a proxy, so it yields hypotheses, not tests. One sense, disclosed.
- **Ridge point.** Same definition, same two-operations-per-multiply-accumulate count, same dense BF16 values (295 for the H100; 247 to 315). The TPU's 2,706 against the paper's 1,350 is stated with the convention. Consistent.
- **Grades.** Peaks E3, quotients E5, vendor status statements E4, peer-reviewed builder measurement E2 with the limitation stated: as Chapter 2 applies them. One difference remains: Chapter 3 labels preprints (Hernandez and Brown; Ho et al.) "not graded E2" and gives no grade, where Chapter 2 grades its preprints E4 or E5 by type (N4).
- **Workload classes.** W1 used for AlexNet, the V100 and the A100 rows; "Inference" and "Not stated" are declared outside W1 to W5. The usage-modes table is consistent with Chapter 2's mapping.
- **Token ledger.** Referred to as method in Chapter 2 and record in Chapter 15; not redefined.
- **Series titles and cross-references.** "*AI Governance*, Chapter 2", "*AI Export Control*, Chapter 6", "*AI Environment*, Chapter 10", "*AI Boss*" are written in the series form; no later volume is referred to.

---

## New objections

### Substantive

**N1. Rubric 17, 23 (argument step that does not follow; a conclusion contradicts its paragraph).**
Location: "What this means", "On the demand shock", last clause: "the rebound of *AI Environment*, Chapter 10 is visible here only on the demand side".
Problem: the same paragraph says that revenue is a supply-side figure and capital expenditure begins in 2024, "so neither shows demand". The body says the same ("it records what was sold, not what was asked for"). A rebound is a rise in demand as unit cost falls. The final clause then says it is "visible" on the demand side, which is the one thing the chapter has said its data cannot show. It also leaves the reader unsure whether the book accepts the series' rebound finding or is testing it.
Fix: "and the rebound of *AI Environment*, Chapter 10 is not tested here, because neither series measures demand or unit cost". Cite as now.
Class: SUBSTANTIVE (low severity; a one-clause fix).

**N2. Rubric 16, 17, 21 (the Summary states a causal conclusion stronger than the evidence the chapter reports).**
Location: Summary, paragraph 1: "the energy of data movement explained why specialisation paid".
Problem: Proposition 2 says the cited energies are circuit-level (Horowitz at 45 nm, Dally on instruction overhead), that the two sources are not independent and that two authors build accelerators, and that the nearest system datum is the first TPU's builder-measured TOPS per watt. "Explained" in the Summary reads as an established cause at system level. The Answer in brief ("moving data costs far more energy than arithmetic, so specialised parallel hardware took over") has the same causal "so" but is bounded by the Proposition's "Wrong if" two paragraphs later; the Summary is the sentence a board reader will quote and carries no bound.
Fix: "and circuit-level energy figures, from authors who build accelerators, indicate why specialisation could pay; the system-level datum is the first TPU's builder-measured 30 to 80 times in TOPS per watt". Mirror the bound in the Answer in brief ("circuit-level energies suggest").
Class: SUBSTANTIVE (low severity; wording that carries a conclusion).

No other objection meets the substantive test of rubric sections 1 to 4. Specifically I checked and found no objection on: an unlabelled future statement (Epoch, ASML EXE, SiPearl, MTIA, Crescent Island, NVIDIA outlook, Amazon, the Chips Act review and Commission 2027 review are labelled *expected*; the Chips Act effect is *speculation*; Esmaeilzadeh's horizon is stated as passed and untested); a wrong date or status against the evidence file (the register's FY rows, the CUDA two dates, Vera Rubin as vendor-reported and unaudited, Rhea1 samples not general availability, Crescent Island not confirmed); an unsupported superlative (Axelera, SiPearl's "most complex" is attributed; Chinchilla "outperformed" is the paper's); a term used in two senses (Europe is split, "volume" defined, "binding constraint" proxy disclosed, "peak" and "specification" used consistently); or an unfair Europe test (the falsifier "one source names such volume" is stated and the search is limited and disclosed).

### Cosmetic (do not block)

**N3. Rubric 23 (wording).** The Answer in brief, Proposition 4 and the Summary say AlexNet and the first TPU "state memory as a limit beside arithmetic". AlexNet's sentence is "memory ... and ... training time", which the argument table correctly reports as "L2 Memory beside training time (s)". Training time is a rate-and-bandwidth outcome, not L1 arithmetic. Say "beside training time or arithmetic throughput (the book reads training time as L1)" once in Proposition 4. COSMETIC.

**N4. Rubric 9 (grade of two preprints).** "A preprint, not graded E2" names what the grade is not. The Ho et al. decomposition (60 to 95 percent) answers the research question's counter-position, so say the grade: E5 on Chapter 2's rule (an independent statistical estimate, not an audited measurement), or state that Chapter 2 gives no rule for independent preprints and the book grades them E5 here. COSMETIC.

**N5. Rubric 30 (figure and caption).** The stack in L1, L2, L3, L4-L5 order with one entry arrow and one exit arrow can still read as a path. Also the caption says "L1 and L2 are source-stated", while the table marks L1's "constraint relieved" as (b) for every row. Reword the caption: "L2 is source-stated (AlexNet, first TPU), L3 rests on one vendor post, L1 is stated by sources as the power limit on single-thread performance, and L4 and L5 are the book's reading", or lay the layers out left to right with the entry and exit arrows attached to the frame, not to L1 and L4. COSMETIC.

**N6. Rubric 6, 27 (small inconsistencies).**
(a) Section heading "Training silicon: TPU v2, v3, bfloat16 and the A100": bfloat16 is not discussed (source 335 was dropped) and v3 appears only in the register. Retitle "Training silicon: TPU v2 and the A100".
(b) Proposition 7 says Europe's strengths lie "in lithography tools"; the Europe section's test sentence says "lithography tools and IP". Add "and IP" to the Proposition so the Proposition, the section and "What this means" test the same sentence.
(c) Practical-guide YAML: the second-half window starts "26 July 2026" while the Q3 key says "27 July to 25 October 2026". On the chapter's own derived calendar (Q2 ended 26 July 2026) the half begins 27 July. Change the window start to 27 July 2026.
(d) "Horowitz's figures show that data movement already dominated energy in 2014" (body and "What this means"): the figures show a DRAM access two orders of magnitude above an operation, not that movement dominated a workload's energy. Say "was far costlier per access than arithmetic".
(e) "the best decomposition available" (Scope, Proposition 6): the chapter holds one decomposition; "the decomposition found" avoids a superlative the evidence does not support. Rubric 7 is cosmetic here because Proposition 6 is already worded "no source separates chip efficiency from spend".
(f) "Multicore was the response from 2005" has its citation (Esmaeilzadeh) in the next sentence; move the label up. Employee-representative reading: one sentence under Mode 2 points to *AI Boss*, which suffices for the brief.
COSMETIC.

---

## Stop-rule verdict on rubric section 6, criterion (a)

**Criterion (a) is not yet met, by two low-severity substantive objections (N1 and N2).** Both are one-clause rewrites in the conclusions ("What this means", Summary, Answer in brief) that need no new source and no fact-check beyond a reread. Apart from N1 and N2, the chapter has no substantive objection against rubric sections 1 to 4: S1 to S9 are resolved, S10 is resolved but for a cosmetic residue. Once N1 and N2 are applied the critic's list holds no substantive objection and criterion (a) is met without further research. Criteria (b) fact-check, (c) editor pass and (e) checks are outside this report; (d) at least three full rounds is satisfied by this round if the fact-check and editor round run on the revision that applies N1 and N2.
