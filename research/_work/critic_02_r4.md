# Critic report, Chapter 2 (Foundations), round 4

Date: 2026-12-04. Object: `docs/02_foundations.md` (520 lines, after the round 3 revision and the editor pass). Against: `research/QUALITY_RUBRIC.md` (sections 1 to 4 and 6), `research/WRITING_PLAN.md` (0.1, 1.1, Chapter 2 brief), `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/STYLE_GUIDE.md`, `research/claims_02.md`, `research/open_issues_02.md`, `critic_02_r3.md`. Nothing but this file was written.

Recomputed and found correct: the ridge-point table (247, 295, 281, 315; batch 1 and batch 256 shares), the FP8 invariance of the batch threshold, both worked cases and the script (Case 1: batch 59, 23.7 ms, 2,490 tokens/s, 0.28 J, 10 per cent reserve gives batch 52 and about 3 per cent; Case 2: MI300X batch 19, 36.0 ms, 527; H100 pair batch 7, 23.7 ms, 148 per accelerator; GiB variant 24 sequences and 622), the 25-times factor (61,800 against 2,490), KV sizes and the break-even of 12, the PaLM and Kaplan attention shares (7.7, 57, 4.0 and 40 per cent), 0.457, the price mixes (1.47, 6.00, 9.7), the energy table arithmetic (864 J, 151 J, 2.16 J, 0.02 Wh overhead, 2.4 times), the 1.58 and 1.32 ratios (their quotient 1.20) and the 1.12 ratio of MI355X to B200 peak. WRITING_PLAN 0.1 canon: the binding constraint is defined more narrowly than the canon (it adds the operating point, a refinement that keeps the canon sense), the token ledger terms are all present, and E1 to E5 carry the canon names. No departure.

## A. Round 3 objections N1 to N6

| Obj. | Status | Location and reason |
|---|---|---|
| N1 method not applied; no latency target | RESOLVED | A 50 ms TPOT target is stated in both cases and in the script (`decode_bound` takes the minimum of the fit batch and the TPOT batch); the step times (23.7, 36.0, 23.7 ms) are checked against it. Tests 3 and 4 are now said to be stated and not computed (test table row 3, Case 1 "Fabric", Case 2 "Fabric", Summary para 1: "fit and roofline are computed in the two decode cases"). Case 1 says "a maximum at the largest batch that fits, not a recommendation". Residue, cosmetic: at 50 ms the TPOT clause never binds in either case, so the case shows the clause only as a check (C2 below). |
| N2 fabric test and the fabric figure | RESOLVED | Test table row 3 now has collectives per step times latency per collective plus bytes over bandwidth, says the latency term can bind in small-message decode, and separates the NVLink 1.8 TB/s specification from a communication time. |
| N3 "same order" for every pair | RESOLVED | Counter-position para 3: "five of the six pairs", the B200 and MI355X tie on bandwidth against 1.12 on peak, capacity named, the pair named as the first for Chapters 4, 14 and 15. Summary keeps "no pair inverting", which is correct (a tie is not an inversion). |
| N4 "predicted better" | RESOLVED | "What this means" bullet 5 and the Answer in brief now claim a difference in level, with the ratio open (proposition 7). One wording residue (C1). |
| N5 grading rule | PARTLY | Resolved: the section opening is now "follows the type of the version cited"; E2 reads "in the version cited or one confirmed for the same paper" and `open_issues_02.md` records that the Pope and PaLM venue versions were opened in the round 3 fact-check; E5 states "definitions taken from white papers" (Green Grid is then a stated rule); Luccioni's E2 is explained; the redundant "lowest grade" clause is gone. Residue, all cosmetic or a disclosed convention: see C3. |
| N6 falsifier tolerances | PARTLY | Proposition 4 now has thresholds; proposition 6 is split into convention and empirical claim; thresholds 1 to 5 are marked "assumed". Not resolved for propositions 6 and 7: see N7. |

## B. New objections

**N7. Propositions 6 and 7 attribute to MLCommons a tolerance the source gives for another quantity. SUBSTANTIVE (narrow).** Rubric 2 (a proposition traceable to evidence), 8 and 10 (a claim that rests on a source states no more than the source). Location: "The argument in brief", propositions 6 and 7 ("the ±5 per cent MLCommons states").
The only MLCommons figure in the chapter is the run-to-run variance of training time-to-quality, "very roughly ±2.5 per cent for imaging and ±5 per cent for other benchmarks" ([238], "MLPerf" section, Training paragraph). Propositions 6 (audited against unaudited results of one benchmark) and 7 (inference or independently measured decode throughput ratios) use it as if MLCommons stated it for those quantities. The paragraph before the list says thresholds that no source gives are the book's assumptions "and are marked so"; these two are not marked, and their attribution suggests a source basis that does not exist. This is the unresolved half of N6; it is the same size as the 1.58 against 1.32 difference the counter-position calls below the utilisation spread, so the choice matters to proposition 7.
Fix: write "within 5 per cent (an assumed threshold, borrowed from the upper MLCommons training variance, which no source gives for inference)" in both. No new source, no change of meaning. Grep check: no occurrence of "MLCommons states" remains in propositions 6 or 7.

## C. Cosmetic residue (do not block)

**C1. "Predict the level" is a ceiling, not a prediction.** Rubric 23. "What this means" bullet 5 and Answer in brief: the bandwidth and capacity bound is an upper bound (the chapter itself says sustained bandwidth is absent). Write "bound the level of decode throughput from above, which peak overstates by about 25 times in Case 1". In counter-position para 3, "the roofline predicts a tie" and "capacity favours the MI355X" can be read as contradictory; say that the bandwidth bound ties and the bandwidth-and-capacity bound does not.

**C2. The TPOT clause is never exercised.** Rubric 26. At 50 ms the fit batch binds in all three results. One clause in the paragraph after Case 2 ("the TPOT limit did not bind here; at about 20 ms it would for the MI300X") would show the rule at work. Optional.

**C3. Grade residue.** Rubric 9, 23. (a) Practical guide step 1 says "standard or paper E2", but the E2 definition says peer-reviewed, and the chapter's own papers are E1 (Recasens), E4 (Elsworth, Llama 3) and E5 (Patterson); write "standard or peer-reviewed paper". (b) An independent measurement that is peer-reviewed (Luccioni) gets E2 while an independent, unreviewed one (Recasens) gets E1; the ordering E1 above E2 therefore lets review lower a grade. It is disclosed ("the book grades it E2 because it cites the peer-reviewed paper"); state the tie-break as a rule in the E2 row ("a peer-reviewed independent measurement is E2 by convention"). (c) The InferenceMAX E1 meets the E1 wording literally (third party, open-source method) with the limits stated; no change needed beyond keeping them.

**C4. Test 4 assumes a constant joules per token.** Rubric 2. P_cap divided by joules per token is a bound on rate only if joules per token holds as throughput rises toward the cap (idle power makes it fall with load). One clause ("assuming joules per token at the meter holds at the cap") makes the assumption explicit. Case 1's 700 W over 0.28 J reproduces the roofline rate by construction; the text already says it is "for scale" and "not completed".

**C5. Citation labels and dead anchors.** Integrators' matter; not raised.

## D. Hostile-expert pass

- Accelerator vendor architect: sparsity, per-GPU division, GB200 difference, FP8 invariance and the MoE scope are stated; the AMD-originated claims were not examined and the text and `open_issues_02.md` say so. Accepted as a recorded limit, not an objection.
- Benchmark organiser: audit, review committee, categories and the Preview rule are quoted; the training variance is correctly scoped in the MLPerf section, which is why N7 is only about the propositions.
- Statistician: the utilisation spread (2.17), the 20 per cent difference of ratios and best-case selection are stated; N7 is the one tolerance defect left.
- Interconnect and grid engineer: the fabric latency term and the site observables (L4 and L5) are stated; C4 is a one-clause assumption.
- Peer on the method: one quantity, one unit, a batch rule, two tests computed on two cases, two stated and left open. Coherent.

Future statements (MLPerf Endpoints, Preview qualification, continuous benchmarks) carry a label and a basis; no unlabelled forecast found. Book conclusions sit in "What this means" and the Summary; the sentence "must not be mixed" (energy boundaries) is the book's classification and is marked as such. No em-dash, no anthropomorphism, no earlier volume used as evidence for an outside fact.

## E. Stop-rule verdict on criterion (a), rubric section 6

Criterion (a) is NOT met, by one narrow substantive objection (N7), which is a two-phrase correction with no new source and no change to any argument, number or label. Five of six round 3 objections are resolved in substance (N1 to N4 resolved, N5 resolved apart from cosmetic residue), and the only remaining defect of N6 is N7. No new class of problem was found in round 4, and I raise no objection on the arithmetic, the structure, the counter-position, the labels or the canon.
Recommendation: apply N7 (and, at the editor's discretion, C1, C3a and C4, about 40 words net); then criterion (a) is met on a grep check that propositions 6 and 7 no longer cite "the ±5 per cent MLCommons states" without the assumption mark. The three-round minimum of (d) is already met (this is round 4, within the limit of six); a further full round is not warranted by N7 alone, and the closing check can be done by the fact-checker or integrator confirming the corrected wording.
