# Critic report, Chapter 15, round 3 (final)

Date: 2026-12-04. Chapter: `docs/15_generations_of_tokens.md`. Read against `research/QUALITY_RUBRIC.md`, `research/critic_15_r2.md` (with "Round 2 responses") and `research/editor_15.md`. Recomputed from the chapter's numbers: 4.6 (v5.0) and 4.8 (v6.0) times with 2.2 a year as a geometric rate over 2.0 years and 1.9 for v6.1; every cross-round percentage in the second observation of Table 15.3 (B200 +5.8 and +5.3, -1.8 and -1.2; B300 +8.0, +4.6, +12.5, +12.1; MI355X 0.99, 0.97, +3.7, +2.1); Table 15.8 cells (-24, -64, +25, +77); Table 15.9 relative-utilisation row and break-even; 9.5 and 3.4 million tokens per second per MW. All agree. Not done: re-opening of external sources, the Mermaid diagram, the rendered charts, ledger rows beyond W07 and W11.

## A. The five round-2 substantive objections

1. **Growth-rate endpoint dependence: closed.** The rate is given as 4.6 times in about one year (v5.0) and 4.8 times over 2.0 years, 2.2 a year (v6.0), v6.1 marked outside the compatibility table; "upper bound" is gone; the step is called "a step, not a stable trend" with no extrapolation; Table 15.10 last row and Proposition 6 are restricted to the 10 to 40 times a year fits, and Gundlach's 5 to 10 is left undecided.
2. **Energy-per-token inference: closed.** The rebound section says a ratio of entity tokens to global electricity "bounds nothing" and that the direction is open. Proposition 4, Proposition 7, the Answer in brief and the Summary agree. No residual sentence asserts a fall in joules per token (searched).
3. **NVIDIA-only cost step: closed.** Stated in the scope paragraph, Proposition 5 and the Answer in brief; the ledger holds no MI300X or MI355X hourly price.
4. **MI355X sign across rounds: closed.** Both rounds are given with the sign change, the differences (submitters, software, systems) are named in one clause, and the B300 step is given for both rounds.
5. **Ironwood consistency with Chapter 14: closed.** Chapter 14 (line 115) carries the same status as Chapter 15's Table 15.2 (Preview 24 November 2025, generally available 31 March 2026, from the Cloud TPU release notes). Chapter 15 no longer discloses a disagreement. `research/open_issues_14.md` lines 22 and 37 now agree as well.

Round-2 cosmetic objections 6 to 13: applied as recorded, or declined with the reason stated in the captions; the declined chart changes (Figure 15.2 labels, range bars in Figure 15.5, derived-point markers in Figure 15.4) are disclosed in the captions and remain cosmetic.

## B. The central rule across every table, caption and the Summary

Rule: no vendor-reported figure stands as a cross-vendor comparison without saying what differs.

- Table 15.3 and Figure 15.2: cross-vendor cells are audited E1, and the second observation states "different submitters, software and systems, so the gaps are between submissions, not chips". The Figure 15.2 caption names submitter, software, precision and scale. Holds.
- Table 15.5 (six vendor ratios): every row has a baseline, precision, workload and scale column, and the following paragraph says none is comparable. Holds.
- Table 15.6: the caption says the figures are not comparable. Holds. Table 15.8: the caption says the pairings are not like with like. Holds. Tables 15.10, 15.11 and 15.12: differences stated. Holds.
- The counter-position MW paragraph says the vendors' megawatt figures "cannot be set beside" the audited ones. Holds.
- Table 15.2 sets NVIDIA, AMD and Google peak figures side by side. The Limitation column gives per-row definitions (dense is the book's halving; AMD "peak theoretical, dense"; no FP8 row for TPU v6e), and the paragraph after the table warns that a ratio of peaks changes by a factor of two with the precision. The caption does not say that peak definitions differ by vendor. Cosmetic: add one clause to the caption.
- Summary: contains no cross-vendor figure. Holds.

## C. Summary check (T0 and T2, no new claims)

T2 is stated as "not refuted by the one pair tested", with the limit that the test cannot fail in the direction tested. T0 is split: unit-cost part holds for NVIDIA's H100 to B200 step within one price channel and is open in magnitude and across channels; energy part open. Each clause traces to Propositions 4, 5 and 7 and to the body of the test of T2. The Summary introduces no new claim. The Answer in brief matches it.

## D. Fresh hostile review: remaining objections

1. **Item 8 (citation), SUBSTANTIVE by the rubric's letter, one-line fix.** Table 15.13, Mode 2 row: "8,192-token inputs in the summarisation workload of InferenceMAX" appears nowhere else in the chapter and carries no citation, while the caption says "the figures are cited above". Resolution: cite ([1537, Chen et al., 2025]) if the ledger holds the row, or delete the clause. The same defect, at lower weight: the "Fourth" observation after Table 15.3 (Interactive is 0.45, 0.57, 0.63 and 0.70 of Offline) has no citation at the sentence, although the figures are in ledger row W07 and the sources are in the table caption. Add ([1533], [1536]).
2. **Item 17/23, COSMETIC.** Proposition 5 and the Summary say the unit-cost part of T0 "holds" within one channel and "the B200 lowered cost", while the body says the 24 to 41 per cent is "a market state, not the effect of the generation". The two are reconcilable (the claim is about the buyer's price, not causation), but a hostile reader sees "lowered" beside "not the effect". Resolution: "the derived price was lower by 24 to 41 per cent" in Proposition 5 and the Summary.
3. **Item 25, COSMETIC.** Table 15.2 caption, see B above.
4. **Item 5, COSMETIC.** The quality target (99.9 per cent ROUGE on one task) is the only evidence for "constant quality" in T0, and the chapter says so in the scope paragraph; the Summary repeats it. No change needed beyond the wording in item 2.
5. Editor flag carried: "Utilisation dominates." is stronger than a result shown for one pair; "Utilisation sets the cost most" is safer. COSMETIC.

No new argument gap was found in the rebound section, the owner's case (break-even called a condition), the counter-position (both halves stated at strength, answered) or the practical guide.

## E. Stop rule

(a) Round-2 substantive objections 1 to 5: all closed. (b) One objection, D1, is substantive under the rubric's letter (item 8: a claim without a citation) and is a one-citation fix that does not change a figure or conclusion; once it is applied, no substantive objection remains. (c) The cross-vendor rule holds in every table, caption and the Summary except a cosmetic clause in the Table 15.2 caption. (d) Fact-check of rounds 1 and 2 and the editor pass are on file; this is round three. The chapter may close after D1 is applied and `bookengine test -q` and `audit_references` pass. Nothing is left for `open_issues_15.md` except the declined chart changes.

## Counts

5 objections checked from round 2: 5 closed. New: 5 objections, 1 SUBSTANTIVE by the letter (D1, mechanical citation fix), 4 COSMETIC (D2 to D5).
