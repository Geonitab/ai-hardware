# Critic report, Chapter 13 (Training hardware), round 3

Date: 2026-12-04. Object: `docs/13_training_hardware.md` as edited in round 3. Measured against `research/QUALITY_RUBRIC.md` (30 items), brief 2.1 of `research/WRITING_PLAN.md`, prior reports and logs, and the editor log `research/editor_13_round3.md`.

Totals: 15 objections, 2 SUBSTANTIVE, 13 COSMETIC. Prose count (headings, caption and Answer in brief included; tables, code, citations and Sources excluded): about 6,950 words; 6,775 without headings; the editor's own rule gives 6,977. Under the 7,000 ceiling by every count, with about 23 words of headroom. This report: about 1,500 words.

## Checks performed

- AI Act Articles 51, 52 and 53 re-read with `fetch_eu_law get ai_act --article N`. The chapter's statements on 51(2), 51(3), 52(1), 52(2), 52(6), 53(1)(a), 53(2) and 53(5) match the text. The Annex XI quotation was not re-fetched (the tool takes no annex argument); it rests on ledger C13B-34.
- Guidelines C(2025) 7719: the chapter's account (paragraph 129 dense only, "total" P, footnote 14, 120, 122, 128 general, no mixture-of-experts treatment) agrees with round 2's reading of the PDF and with the ledger. The text is fair to the guidelines: it states what is given, what is not and that the reading for a mixture of experts is the book's (E5) and unconfirmed by the Commission.
- Arithmetic recomputed from the chapter's inputs and correct: sizing table, 6ND checks, MoE 3.29 and 5.96 × 10^25, chip-hours and days for A100, H100 and GH200, 66% and 1.3 × 10^25 allocation figures, 7.1 × 10^22, bubble 19.0% and 5.5%, checkpoint sizes and times, 21 MW, MLPerf ratios (2.21, 1.43, 1.54, 30.2%), energy table (2,928, 1,804, 2,234, 1,732, 1,299 kWh), 21.6, 30.0 and 39.3 GWh, 20 to 24 GWh cross-check, Mode 4 and YAML figures (8.4 × 10^19, 59 hours, 0.045 MWh, 6 × 10^9 tokens), 14.8 ratio, 342 TFLOP/s.
- Ledger traceability sampled across all three ledger blocks (C13A, C13B, 13C): every sampled number has a row. "Over Ethernet" is now cited to 1332 and verified in the fact-check.
- Diagram: 12 boxes, source and PNG agree with the caption (expert parallelism on both fabrics); `check_mermaid_diagrams` flags only the Chapter 1 and 2 diagrams.
- Real tree: `bookengine test -q -k 13` gives 5 failures, all outside the chapter text: the stub-chapter clarity tests and two `test_reference_consistency` tests that fail because sources 1301 to 1393 are not yet in `docs/29_references.md` (integration step, as in round 2).
- Em-dashes: none. Anthropomorphism scan: none ("decides" is used of the compliance lead, a person).

## Round 2 substantive resolutions, verified in the text

| Round 2 objection | Holds? |
|---|---|
| 1 Energy bias note, "like-for-like" | Holds. Table says the node figure lists host CPUs and the rack figure is not itemised; "neither matched"; direction unknown. |
| 2 Non-developer claim | Holds for the claim. The quantity is named. A residual problem with "small" is S1 below. |
| 3 Mixture of experts | Holds. Fair and complete. |
| 4 MFU headline | Holds (38% to 55% at 10,000 or more accelerators; 59.1% and 56.3% below that scale). |
| 5 "inside" and "over Ethernet" | Holds. |
| 6 Host-memory remedy | Holds. |
| 7 Gigafactory labels | Holds. |
| 8 Record fields | Holds (43 lines; role, site, energy fields present and the arithmetic reproduces). |
| 9 "Run" for a slice | Holds in prose and heading; three residual code labels, see C1. |

## A. Substantive objections

**S1. Rubric 3, 8, 23, 1. The verdict on the counter-position says "small", which the cited shares do not show, and the denominators differ. SUBSTANTIVE.**
Location: Answer in brief, "As a share of fleet energy, training is small at the fleets measured; for developers the evidence is mixed"; proposition 6; Summary, same sentence; body, "Measured shares, of energy and power capacity ... support it for the fleets they cover."
What is wrong: the two measured shares are not both small and are not of the same thing. Google's figure is training as two fifths of machine-learning energy, and machine learning as 10% to 15% of total energy, so about 4% to 6% of company energy: small only against a denominator (whole-company energy) that is not the counter-position's quantity, since almost any single workload is small against that. The counter-position concerns training against inference for the same models; on that denominator Google's figure is two fifths. Meta's is 20% of AI power capacity, 30% with experimentation (10:20:70); the chapter does not call this small in the body but the Answer and Summary do. The same Wu et al. source (ledger C13A-57) gives for one recommendation model an end-to-end split of 31:29:40 across data, experimentation and training, and inference, which the chapter omits and which shows inference at 40%. A hostile expert from either side (an inference vendor, a model developer) would read "training is small" as overstated against two fifths and one fifth to three tenths.
Resolves it: replace "small" in the Answer, proposition 6 and Summary by the figures and their denominators, for example "training is the smaller part of machine-learning energy at Google (two fifths) and of AI power capacity at Meta (one fifth, three tenths with experimentation); against whole-company energy Google's training is about 4% to 6%". Either add the RM1 split to the body or say in a clause that single-model footprints differ. Needs about 25 words, offset by cutting a clause elsewhere (the ceiling leaves 23 words).

**S2. Rubric 21, 17, 14 (new claim in a Summary; argument step). The Summary's T3 sentence adds a claim that the body does not make and that does not bear on the falsifier. SUBSTANTIVE (small).** (Editor note 6.)
Location: Summary, "the one observation is that machines outlive a chip generation, as the A100 Berzelius installed in 2021 remains in service".
What is wrong: the body gives Berzelius's installation date and its November 2026 TOP500 listing in a table, but never states that machines outlive a chip generation, and the Summary has no label and no citation. More important, T3 is "buildings are slower than chips" (falsified by facilities delivered faster than the chips' replacement cycle). A cluster in service says nothing about how long a building took, so the clause is offered as an observation for T3 and does not bear on it. The sentence also sits beside the claim "no evidence here either way".
Resolves it: delete the clause (the sentence "T3 has no evidence here either way: its falsifier needs facility delivery data that no source examined supplies" stands alone), or move it to the Berzelius row as the book's reading with a citation to 1385, and drop the word "observation" for T3.

## B. Cosmetic objections

**C1. Rubric 23. "Run" for a benchmark result remains in the script labels.** (Editor note 1.) Location: code, `"H100 measured, other run"`, the comment "one E1 measurement of another run", and the printed `PAIRS` labels; prose "the benchmark's three measured runs". The prose is acceptable as MLPerf's own term; the labels contradict the opening definition and the table beside them ("another benchmark result"). Resolve: "other result" in the three label places. COSMETIC.

**C2. Rubric 23. "Entry", "submission", "row" and "benchmark result".** (Editor note 2.) Near-synonyms for one defined thing; no claim turns on the difference. Resolve: use "result" for the object and "row" only for a dashboard row. COSMETIC.

**C3. Rubric 29. "It tests T0 ..." takes "each quantitative product claim" as nearest subject.** (Editor note 3.) Resolve: "The chapter tests T0 ...; it touches T5 ...". COSMETIC.

**C4. Rubric 13, 27. Build-process remark in the manuscript.** (Editor note 4.) "(the A.13 sections are held in `research/appendix_a_13.md` until the integrators copy them across)" must not reach a release. Judged cosmetic because integration is a stated step and the appendix pointers cannot resolve before it, but it is a release blocker for the integrators: they remove the parenthesis when they copy A.13.1 to A.13.6 into `docs/28_appendix_a_code_examples.md`. Also `research/open_issues_13.md` item 6 (line 118, "Ethernet not re-verified") is stale beside line 131; correct it. COSMETIC.

**C5. Rubric 16. Editor note 5, and one unlabelled quoted future.** The editor's point stands: "the Commission has not said" is present-tense and needs no label; the other future statements are labelled correctly (Gigafactory dates and funding, revision date, 4 GW to 16 GW). One gap: the Sweden AI Factory row quotes installation that "will start in 2026" with no label. Resolve: add "(*expected*: a signed contract, not shown operating)" or drop the quotation. COSMETIC.

**C6. Rubric 29. Very long sentences.** (Editor note 7.) The research question (about 55 words, one sentence) and the first Summary paragraph are hard to read but are structurally required and complete. Resolve: split the question after "lose", if words are freed. COSMETIC.

**C7. Rubric 28. Engine completeness warning on whole-file length.** (Editor note 7.) The WRITING_PLAN ceiling is on prose (7,000), which is met; the engine counts tables and code too. Chapter 12 shows the same pattern (11,511 words whole-file). Not a manuscript defect; record in `open_issues_13.md` for the integrators and the engine owners. COSMETIC.

**C8. Rubric 26. M = 2.5 h in the checkpoint table has no stated origin.** It is 1.8 h scaled by GPU count to about 12,000 (ledger C13A-54), which a reader cannot see. Resolve: "(1.8 h scaled to about 12,000 GPUs)" in the row or in the sentence below. COSMETIC.

**C9. Rubric 23, 29. "operations performed, which the Commission has not said" (Answer, proposition 7, Summary).** The relative clause has no clear antecedent. The body is clear. Resolve: "points to operations performed, though the Commission has not said so for a mixture of experts". COSMETIC.

**C10. Rubric 8, 2. Proposition 8 and the Summary say "mid-size runs" and "BLOOM ... among them".** Only BLOOM has a stated FLOP figure (6 × 10^23, a French national system, 2022); GPT-SW3 has none. Resolve: "a mid-size run (BLOOM, about 6 × 10^23 FLOP) and an unquantified Swedish model". The conclusion (no documented 10^25 run) is unaffected. COSMETIC.

**C11. Rubric 17. Conclusion 6 omits its premise.** "Probably a small part of your demand" holds only if the organisation serves more than about 6 × 10^9 tokens on that model; the equality is given, the premise is not. Resolve: add "once the model serves more than that". COSMETIC.

**C12. Rubric 17. Thesis-linking sentences in body sections.** "For T0, a run at 40% of peak shows ...", "For T0 only the unit matters" state the book's reading outside the conclusion sections. They are arithmetic or scope statements and are marked as T0 readings; the Summary repeats the verdict. Resolve: leave, or prefix "In this book's reading". COSMETIC.

**C13. Rubric 12 (integration state). Bibliography not yet integrated.** Sources 1301 to 1393 exist only in `research/bibliography_13.md`; two `test_reference_consistency` tests fail in the real tree until the integrators run the integration and `renumber_sources`. Not a chapter defect. COSMETIC.

**C14. Rubric 23. E1 is redefined locally.** The chapter says once that E1 here means a result published under a stated method and audited or listed, not independent; round 1 asked for exactly this. Accepted; no change. Listed so that the integrators reconcile it with Chapter 2's definition. COSMETIC.

**C15. Rubric 4. A hostile expert's remaining asks, none blocking.** (a) An AMD rival: the 10^25 table omits AMD and Google chips and says why. (b) An HPC director: MFU 0.4 for GH200 at 24,000 is unevidenced and says so; the 13.7-month allocation against the page's 12-month minimum is noted. (c) A grid engineer: no source gives a load profile or ramp rate and the chapter says so, with the 21 MW bound. All three are stated at the point of use. No change. COSMETIC (recorded for completeness).

## Judgement on the stop rule

Two substantive objections remain: S1 (the counter-position verdict says "small" where the shares show two fifths and one fifth to three tenths, with mixed denominators) and S2 (a new, unsupported and non-pertinent T3 claim in the Summary). Both are fixable in a few words each. The chapter therefore does not yet meet the stop rule on the critic's side. After S1 and S2 are fixed, with the cosmetic items taken as the author prefers, I expect no substantive objection to remain; all round 2 resolutions hold, the legal statements match the instrument, the arithmetic reproduces, the MoE handling is fair to the guidelines and the T0, T1, T3 and T5 verdicts are consistent across opening, Answer in brief and Summary.
