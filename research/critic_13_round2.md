# Critic report, Chapter 13 (Training hardware), round 2

Date: 2026-12-04. Object: `docs/13_training_hardware.md` as revised. Measured against `research/QUALITY_RUBRIC.md` (30 items), WRITING_PLAN sections 0, 1, 1.1 and brief 2.1, the Authoring Guide and Style Guide. Evidence: `research/claims_13.md`, `research/bibliography_13.md`, `research/open_issues_13.md`.

Totals: 17 objections, 9 SUBSTANTIVE, 8 COSMETIC. Prose count (outside tables, code, headings, Sources and citation text): 6,790 words, under the 7,000 ceiling. This report: about 2,300 words.

## Checks performed

- AI Act Articles 51, 52, 53 and 111 re-read with `fetch_eu_law`. The chapter's statements on 51(2), 51(3), 52(1), 52(2), 52(6), 53(1)(a), 53(1)(d), 53(2), 53(5) and 111(3) match the text. Annex XI was not re-read this round.
- Commission guidelines C(2025) 7719 downloaded from the ledger URL and read as text. Confirmed: paragraph 129 reads "For some dense large language models based on the transformer architecture ... C ≈ 6 · P · D, where P refers to the total number of model parameters"; footnote 14 qualifies "large"; a search for expert, sparse, activated, mixture and routing finds nothing relevant. The writer's account is accurate. Paragraphs 120 (any method, "in the providers' best judgement, accurate within an overall error margin of 30%"), 122 (all operations counted equally, whatever the precision), 128 (C = full passes times operations per full pass) and 30 (estimate before the run starts; notify if the estimate meets 10^25) were also read. See objection 3.
- Arithmetic recomputed and correct: 6ND checks, the sizing table, checkpoint table rows, the 10^25 table, MareNostrum allocation (6.6 × 10^24, 66%, 13.7 months), energy table (1.62, 1.29, 2.25 and 1.72 at 90 kW), the YAML (8.4 × 10^19, 9.1 × 10^19, 59 hours), BLOOM 6.1 × 10^23, Epoch-independent ratios. No arithmetic objection.
- Round 1 resolutions verified in the text and holding: 1 (superlative gone), 3 (T0 open, opening "may limit"), 6 (T3), 7 (BLOOM, GPT-SW3, mid-size defined), 8 (legal item 5), 11 (E1 stated once), 12 ("this chapter found"), 15 (21 MW), 16 (confound at first use), 20 (no first-person residue, no em-dashes found), 23, 25. Partly holding: 2, 4, 9, 10, 13, 14, 18; the remaining defects are the objections below.

## A. Substantive objections

**1. Rubric 25, 4, 9. The energy example's bias note is wrong on the node boundary and the pairs are called "like-for-like". SUBSTANTIVE.**
Location: table "Boundary pair", row 1, "The rack figure includes 72-GPU switch fabric and Grace CPUs that the node figure excludes, which lowers the ratio"; paragraph after the table, "between about 1.3 and 1.6 for the two like-for-like pairs".
What is wrong: the ledger (C13B-41) records the DGX H100 10.2 kW as a node boundary that includes GPUs, CPUs, fans, NICs and storage; it excludes only the network switches and cooling. The node figure therefore does include host CPUs, and the DGX H100 carries its scale-up switching on the baseboard. The stated asymmetry (CPUs and switch fabric on one side only) is not supported by the cited source, and the direction of bias it asserts ("lowers the ratio") is not established. The table's own second row says "Direction unknown", and the opening paragraph says the boundaries differ, so "like-for-like" for either pair contradicts the chapter's own rule (plan 1.1(3)). The main driver of the gap between time ratio (2.21) and energy ratio is stated correctly (higher draw per accelerator), but the boundary caveat is partly wrong.
Resolve: say that both figures include host CPUs and scale-up switching, that both exclude the scale-out network and cooling, and that what remains unlike is the nature of the figure (maximum against provisioned or nominal). Replace "like-for-like" by "the two boundary pairs". Keep the 1.3 to 1.6 range as E5 with direction of bias unknown.

**2. Rubric 3, 8, 17, 23. Proposition 6 and the Answer extend the counter-position to "organisations that do not release models" with no evidence, and "share" changes sense. SUBSTANTIVE.**
Location: proposition 6, "holds for the fleets measured and for organisations that do not release models"; section "The counter-position", "For an organisation that does not release a model the counter-position holds: its training demand is the fine-tuning of Mode 4, small beside serving"; Answer in brief and Summary, "Training is a small share of lifetime compute for organisations that do not release models" and "training is a small share of demand".
What is wrong: the evidence offered (Google 10% to 15% of energy with two fifths training, Meta 10:20:70, the second-hand 80% to 90%) concerns hyperscale fleets that train and release models. No source and no computation in the chapter measures a non-developer's training against its serving. The Mode 4 example (8.4 × 10^19 FLOP) is not set beside any serving figure. The clause is the book's inference, stated as a finding in a body section and in the Answer. The same word covers three quantities: a model's lifetime compute (the brief's counter-position), a fleet's energy or power share, and "demand" of an organisation. A reader cannot tell which "small share" is claimed.
Resolve: move the non-developer claim to "What this means" as the book's conclusion, with its basis (amortisation per served token, an arithmetic that the reader can run: fine-tuning FLOP against tokens served times 2 × activated parameters), or delete it from the Answer and proposition. Name the quantity in each use (lifetime compute of a model; share of fleet energy; share of an organisation's accelerator-hours).

**3. Rubric 3, 10, 18. The handling of the guidelines for a mixture of experts is accurate but not fair to the guidelines' own text. SUBSTANTIVE.**
Location: "Dense and sparse models", "For DeepSeek-V3, read literally, P gives 5.96 × 10^25 FLOP, above the presumption"; Answer in brief and proposition 7, "the guidelines leave the compute method open"; practical guide step 2.
What is wrong: the writer's factual statements hold (paragraph 129, total parameters, no sparse treatment). But the chapter reads a formula whose stated scope is "some dense" models outside that scope and calls the result a co-equal reading. The guidelines do speak to the general case: paragraph 128 defines C as the number of full passes times the operations in a full pass (for a sparse model, the operations actually performed), paragraph 122 counts all operations, and paragraph 120 requires the estimate to be, in the provider's best judgement, accurate within 30% of the true value. A provider who knows that a model performs 3.3 × 10^24 FLOP could not in good judgement report 6.0 × 10^25 as within 30%. The chapter omits paragraphs 120 and 128 and so makes the text look more open than it is. The conservative guide step ("treat the run as potentially across the line") is defensible as planning advice, but the Answer and proposition 7 state an openness that the text narrows. The footnote-14 point (large dense) also cuts against applying 129 to a model whose per-token compute is not governed by P.
Resolve: state that 129 is given for dense models only; that 128, 122 and 120 set the general rule (operations performed, all precisions, 30% accuracy in best judgement); that this points to activated parameters for a sparse model but the Commission has not said so in the guidelines; keep the 3.29 × 10^24 and 5.96 × 10^25 figures as the two ends and label the first as the reading the general paragraphs support (E5). Reword the Answer and proposition 7 to "the guidelines give the shortcut for dense models only".

**4. Rubric 8, 25. The headline MFU range and "the highest stated MFU" are contradicted by the chapter's own table. SUBSTANTIVE.**
Location: sentence after the utilisation table, "The highest stated MFU is 56.3% (Korthikanti et al., A100), then 55.2% (MegaScale)"; Answer in brief, proposition 2 and Summary, "38% to 56%".
What is wrong: the MegaScale row states "MFU 55.2%, down from 59.1% as GPUs grow at fixed batch". 59.1% is a stated MFU, higher than 56.3%. The range and the sentence hold only for the largest scale reported in each source, which is not said. The headline therefore drops a stated MFU that the chapter itself quotes.
Resolve: write "at the largest scale each report states" in the sentence, in proposition 2 and in the Answer, or widen the range to 59% with the scale noted.

**5. Rubric 12, 8. Two MLPerf statements do not match their ledger rows. SUBSTANTIVE (small).**
Location: "in v6.1 it took 72.94 to 78.34, inside the 69.68 to 78.25 range of eight B300"; Summary, "the MI355X sits inside the B300 range"; "A 128-accelerator MI355X entry took 14.07 minutes (Crusoe, cloud, over Ethernet)".
What is wrong: 78.34 exceeds 78.25, so the MI355X range overlaps the B300 range and is not inside it (six MI355X rows, 72.94 to 78.34, in the ledger's own revision note). The conclusion (parity at eight accelerators) holds; the word is wrong at the upper end, and the Summary repeats it for T1. The ledger revision for C13B-18 states that "Ethernet" for the 128-accelerator entry "was not re-verified from the record", yet the chapter states it as fact; an unverified item must be removed or recorded in `open_issues_13.md` (rubric 12), and it is in neither.
Resolve: "overlaps the B300 range (72.94 to 78.34 against 69.68 to 78.25)"; delete "over Ethernet" or verify it and log the verification.

**6. Rubric 21, 8. Proposition 3 and the Summary say operators "meet" the checkpoint requirement by writing first to host memory, which the sources show for two operators only. SUBSTANTIVE.**
Location: proposition 3, "met by writing first to host memory"; Summary, "which operators meet by writing first to host memory"; body, "the operators wrote first to memory".
What is wrong: the model's requirement (about 30 seconds, E5) is derived at the Llama 3 failure rate. The evidence for the remedy is MegaScale (more than 10,000 GPUs, host memory then background drain) and Google's Gemini job (in-memory copies, goodput 85% to 97%, a different metric from effective time). For Llama 3 itself, which is the case that sets the requirement, the sources read do not say how Meta kept effective time above 90%; with a 2 TB/s file system a whole-state write takes 2.4 seconds if the job had the file system, which the chapter says no single job gets. "Operators" in the body is ambiguous between Meta and the others. The step "this is how it is met" is asserted for the case that the sources do not describe.
Resolve: "two operators report writing first to host memory; the sources do not say how Meta met the 90% figure", and keep the buyer item (ask for first-stage write time and drain rate) as the book's conclusion.

**7. Rubric 16. The Gigafactory timetable is labelled *expected* although the text says it fails the definition of *expected*. SUBSTANTIVE (small).**
Location: "AI Gigafactories", "selection in early 2027 and operations within 18 months (*expected*, a programme statement, not a decided instrument)".
What is wrong: the book defines *expected* as supported by a stated trend or a decided instrument (rubric 16). The sentence says in the same breath that it is not a decided instrument. Council Regulation 2026/150 is decided, but it fixes the definition and the 17% contribution, not the dates. The selection date comes from the call page.
Resolve: label the dates *expected* only with the call's own deadlines as the instrument (Lot 2 on 30 December 2026, Lot 1 on 4 February 2027) and label the 18-month operations claim *speculation*, or label the whole sentence *speculation* and name EuroHPC JU as its author.

**8. Rubric 27, 8. The practical-guide record lacks the fields that the Definition of done and the Hansa paragraph rely on. SUBSTANTIVE.**
Location: Definition of done, "the compliance lead has signed the role decision ... the Model Documentation Form's compute and energy fields can be filled from the record"; Hansa paragraph, "The record adds where the run executes".
What is wrong: the YAML HWD-NR-1301 has no field for the role decision (step 1 is a question to the compliance lead), none for energy, and none for where the run executes. The Hansa sentence describes a field that the record does not have, and the record shown is Nordvik's. A reader who follows the Definition of done cannot satisfy it from the artefact as printed.
Resolve: add `provider_role_decision`, `site` (with a Union or non-Union flag) and `energy_estimate_mwh` (with boundary) to the record, within the 60-line limit; or cut the three claims from the Definition of done and the Hansa paragraph.

**9. Rubric 23. "Run" is used for an MLPerf slice in the worked example after the opening defines the two terms apart. SUBSTANTIVE (small).**
Location: opening, "A *run* is a full pre-training or large fine-tuning job; an MLPerf entry is a *benchmark result*"; worked example, "The run is the Llama 3.1 405B slice of MLPerf Training on 512 accelerators"; heading "the energy and time of a stated run"; MLPerf limits, "the median of three runs counts".
What is wrong: the chapter's own definition excludes a benchmark result from "run", and then the worked example, the heading and the MLPerf sentence use it for one. The closing line of that example ("a slice ... is not the time or energy to train a model") states the distinction the heading blurs.
Resolve: "The benchmark result is ..."; heading "of a stated benchmark result on two generations" (the brief's "run" wording may stay in the brief); for MLPerf's own median-of-three say "MLPerf's three measured runs" once, marked as the benchmark's term.

## B. Cosmetic objections

**10. Rubric 29, 30. Figure caption is stale.** The caption says expert parallelism "is drawn on the scale-up fabric, its preferred place". The figure now draws Expert under both fabrics (edge `O --> E` added). Rewrite: "Expert parallelism is drawn on both fabrics; DeepSeek-V3 spans eight nodes with it." COSMETIC.

**11. Rubric 1. Answer in brief covers fewer propositions than the Summary.** It omits the checkpoint figure, the worked example, the Europe finding (mid-size runs, no documented 10^25, Gigafactories) and T5, which the opening says the chapter touches. Add one sentence for Europe and T5; the figures already agree. COSMETIC.

**12. Rubric 27. Appendix pointers dangle.** `docs/28_appendix_a_code_examples.md` has no A.13 section; the chapter cites A.13.1, A.13.3, A.13.4 and A.13.6, and the Epoch filter and the training-ledger pre-view live only in `research/appendix_a_13.md`. Round 1 recorded this for the integrators; it stays COSMETIC only until integration, and the chapter's Epoch count and ledger pre-view cannot be reproduced from the chapter until it is done.

**13. Rubric 6. Chapter 16 material remains.** The cluster table still carries Epoch's MW figures for Colossus 2, New Carlisle and Stargate Abilene, and the 2.2-times-a-year and 4 to 16 GW sentences stay, with no pointer to Chapter 16 where that content belongs. Add the pointer or cut to one row. COSMETIC.

**14. Rubric 25, 26. The silicon-share bracket is illustrative, not a bound.** "the silicon share lies between about 1.5 and 2.2" applies a v5.0 to v5.1 software gain (one year, GB200 only) to a v5.0 NeMo 25.01 to 25.04 difference and ignores H100's own software gains. Say "illustrative bracket, not a bound". COSMETIC.

**15. Rubric 8, 9. Opening overclaims grading.** "Every quantitative claim is graded E1 to E5" is not true of the prose (counts, derived ratios and many arithmetic statements carry no grade in the text, only in the ledger). Say "Each quantitative product claim carries its grade where it matters to a conclusion". COSMETIC.

**16. Rubric 2, 4. Proposition 1 has no uncertainty band.** "can be sized in advance, which fixes the class of cluster needed" rests on an assumed MFU of 0.4, while the chapter's own table spans 0.38 to 0.56 (a factor of 1.5), the compute rule was checked on dense models only and traffic is not sized in the chapter. Replace "fixes" by "bounds to within a factor that the MFU range sets". COSMETIC.

**17. Rubric 26. The cross-check inputs are not in the text.** The "20 to 24 GWh" cross-check uses a V100 at 24.6 TFLOP/s and 330 W; only the 330 W appears (in a table cell), and the ratio 7.7 is unexplained in the chapter. Add the two inputs. COSMETIC.

## Checks against the requested list

| Check | Finding |
|---|---|
| Answer in brief against Summary | Figures agree; Answer is shorter (11); both carry the objection 2 clause |
| T0, T1, T3 verdicts | Consistent across opening, Answer and Summary (open, open, no evidence); T1 wording needs objection 5 |
| Labels for the future | Objection 7; other future statements carry labels |
| Terms in two senses | Objections 2 and 9 |
| Repetition of home concepts | Objection 13; AI Act content is within the brief |
| Anthropomorphism, superlatives | None found; "highest-ranked" is sourced to TOP500 rank |
| Legal statements | Correct; objection 3 on completeness of the guidelines reading |
| Guidelines paragraph 129 and MoE | Writer's account verified; handling judged partly unfair (objection 3) |
| Notification clock advice (step 4) | Consistent with guidelines paragraph 30 (estimate before the run, notify on meeting the estimate) |
| New unsupported claims from the revision | Objections 1, 2, 5, 6 |

## Most serious objections

1. Objection 3: the guidelines' general paragraphs (120, 122, 128) are not shown, so the "open for a mixture of experts" claim, repeated in the Answer and proposition 7, is stronger than the text supports.
2. Objection 1: the energy bias note misdescribes the node boundary and the pairs are called like-for-like.
3. Objection 2: the non-developer claim of the counter-position has no evidence and the "share" changes meaning.
4. Objection 4 and 6: a headline range and a remedy statement that the chapter's own rows and sources do not support.
5. Objection 8: the practical-guide artefact does not carry what its definition of done and the Hansa paragraph require.

## Verdict

Substantive objections remain: 9. None needs new research; each is a rewording, a one-field change or a scoped deletion. The chapter does not meet the stop rule until they are resolved, and the integration of Appendix A.13 (objection 12) must also be done before closing.
