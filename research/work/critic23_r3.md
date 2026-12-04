# Critic report, Chapter 23, round 3 (stop-rule round)

Date: 2026-12-04. Chapter: `docs/23_operating_securing_and_retiring.md` (515 lines). Read: QUALITY_RUBRIC (including section 6), WRITING_PLAN (0, 1, 1.1, 2.1 Chapter 23), critic23_r2, reply_23_r2, the chapter in full, ledger rows 23C-16 to 23C-19, 22D-34 and 23D-59, `research/open_issues_23.md`, `research/appendix_a_23.md`. `bookengine` was not run (not installed in this environment); no EU-law text was fetched; legal points are compared with the ledgers only. My own prose count (headings, tables, code, citations, Sources excluded) is about 6,700 words; the lead's counter decides.

## Status of round-2 SUBSTANTIVE objections

N1 (CRA, Article 14 and installed estate): RESOLVED. Lines 165 and 171 now say that support-period, bill-of-materials and conformity duties start on 11 December 2027, that earlier placements are outside them unless substantially modified (Article 69(2)), and that Article 14 reporting has applied since 11 September 2026 and reaches earlier placements (Article 69(3)), labelled observable. Agrees with rows 22D-34 and 23D-59 and with Chapter 22. (Residue C1.)

N2 (confidential-computing verdict is one defined test): PARTLY. The test is now defined once, in four ordered conditions, with basis and "defensible, not assured" (lines 195 to 204), and rule 1 no longer contradicts Proposition 5. The residues are the arithmetic error in the conclusions (S1) and the undefined "adversary" in the Answer in brief and the Summary (C2).

N3 (grades against the chapter's own rule): PARTLY. E1 is gone and the three preprint rows are regraded E5 in text and ledger, so no grade now exceeds its row. But the rule at line 30 redefines the canonical grades (S2).

N4 (T3, T2, T5 verdicts and the Summary): PARTLY. (a) T3: argued at lines 284, RESOLVED as to argument (residue C3). (b) T2: "open", RESOLVED. (c) T5: the Summary and the Answer in brief say "dependence is documented at the container toolkit", but no body subsection concludes this; the body says "two data points and not a rate" (line 155) and, for vendor remote services, "a watched risk and not a documented dependence" (line 159). The word "dependence" is therefore a new claim in the Answer in brief and the Summary (S3).

N5 (isolation rule follows from its table): RESOLVED. Each rung now names its residual risk (shared fate and unisolated timing for MPS; launch-pattern inference for MIG-class; AMD partitions not ranked; dedicated nodes leave host, BMC and network shared) and the rule is called a conservative default.

N6 (boundary vocabulary): RESOLVED. `it_at_ups`, `wall`, `meter` match Chapter 22 (docs/22 lines 207 and 264); `gpu` and `system` are declared as inside `it_at_ups`; `research/appendix_a_23.md` carries the same boundary list. (The appendix is still a fragment; the integrators must merge it into `docs/28_appendix_a_code_examples.md`, which has no Chapter 23 block today.)

Round-2 cosmetic items: C1 serial comma, C3, C4, C5, C6, C7 resolved on reading. Word count: see above.

## Required checks

**Confidential-computing verdict.** One test, in the same words in the Answer in brief (line 7: four-part test, production when it holds, pilot otherwise), Proposition 5 (line 19), the conclusions section (lines 197 to 204) and the Summary (line 399). Names and order of the four conditions are identical wherever listed (adversary; supported platform and mode; overhead within a threshold the buyer sets in advance; verifier with an exit path). Defects: the "pilot otherwise" is qualified "with physical controls added" in two places and not in two (C2), and the figure error S1. Two applications elsewhere diverge slightly from the test (C4).

**T3 and T5.** T3: "open" in the Answer in brief, in the body (line 284, "T3 stays open") and in the Summary: identical. T5: the Answer in brief and the Summary say the same ("documented at the container toolkit, two Critical flaws in ten months, not a rate; open at attestation and for AMD"), but the body never states this verdict (S3); the Summary also adds the vendor-services sentence, which is in the body (line 159) and consistent.

**Summary adds no claim.** One breach: "dependence is documented" (S3). Everything else traces to the body.

**Nothing beyond the ledgers.** Breaches: the "45 to 70 per cent loss of throughput" (S1) contradicts row 23C-18, which says throughput was 45 to 70 per cent higher without confidential computing. No grade exceeds its row. Row 23C-19's note ("roughly 0% to 70%") is itself loose and should be corrected with S1.

**Uplift.** None. Attacks are by class, the TEE.fail, WireTap and Battering RAM sentences give outcomes and not methods, the CDI sentence gives a patched condition from the bulletin, and no payload, configuration or step appears.

**The editor's flag (45 to 70 per cent).** The case-against text (line 185) is right and the conclusions (line 197) are wrong. Row 23C-18 reads "without CC ... throughput 45-70% higher", abstract only. If unprotected throughput is 1.45 to 1.70 times the protected one, protection costs 1 - 1/1.45 = 31 per cent to 1 - 1/1.70 = 41 per cent of unprotected throughput (derived, E5), not 45 to 70 per cent. Line 197 should read: "the published range runs from near zero to a throughput 45 to 70 per cent higher without protection on a model-swapping workload (a loss of about 31 to 41 per cent with it, derived, since the abstract gives no baseline)". Line 185's last sentence ("from near zero to 45 to 70 per cent more throughput without protection") may stay. Note also that the other studies report overhead (below 9 per cent) and a fall (17.7 and 21.1 per cent) on different bases; the sentence should say that the figures are not one metric.

## New objections

**S1. SUBSTANTIVE. Items 8, 23, 26. Line 197 (and ledger note 23C-19).** "A 45 to 70 per cent loss of throughput" contradicts the source row and line 185 and overstates the loss by a factor of about 1.5 (a figure contradicted by its source, and the one number the test's threshold is meant to be set against). Resolve as above; correct the ledger note.

**S2. SUBSTANTIVE. Items 23, 25 (a term used in a sense other than its definition). Line 30 and the grade column of Proposition 1, 4 and 5 tables.** WRITING_PLAN 0.1 (line 38), which is canon from Chapter 2, defines E1 as an independent measurement under a published method (a university measurement with the method stated qualifies), E2 as a standard, a regulator's text or a peer-reviewed paper, E4 as a vendor-reported result and E5 as an analyst, press or the book's own estimate. Line 30 redefines these: E4 now covers operators' and discoverers' statements and operator preprints; E5 covers "a benchmark preprint with no confirmed venue and no replication"; and the sentence "No source here is graded E1" rests on a stricter private reading of E1. Application is also uneven: Hu et al. (2303) and Gu et al. (2356), both arXiv papers with venue unconfirmed, are E2, while Zhu (2353) and Wang (2355), arXiv preprints, are E5, on a distinction (trace analysis against benchmark) the canon does not make. Open issue 1 records the Hu and Gu decision as the lead's. Resolve either by grading to the canon and carrying "preprint, not replicated, venue unconfirmed" as a limitation beside the grade, or by stating at line 30, in one clause, that these are the chapter's extensions to the canonical grades and recording the same in the open issues for Chapter 2; in either case apply one rule to all four preprints.

**S3. SUBSTANTIVE. Items 17, 21 (Summary and Answer in brief carry a verdict the body does not conclude). Lines 7 and 401, body lines 155 and 159.** "For T5 dependence is documented at the container toolkit" is a conclusion about dependence; the body documents two flaws and two fixes and calls them "two data points and not a rate", and never says what the buyer depends on (the vendor's fix date and the buyer's own patch time). Resolve: add one sentence to "Conclusions: procurement and patching" saying that the buyer's exposure window in these two cases was set by the vendor's bulletin and fix and by its own patch time, that this documents a dependence on one vendor's patching at the container toolkit but not a cadence, and that attestation and vendor remote services remain open; or reword the Answer in brief and the Summary to "two Critical flaws in ten months at the container toolkit, not a rate; open at attestation, for AMD and for vendor-run services".

## COSMETIC objections

C1. Item 11. Lines 165 and 171: the CRA application dates have no as-of date, and row 22D-34 says the status of Digital Omnibus changes to reporting could not be settled. Add "as of 2026-12-04, no amending act found".

C2. Item 1. Line 7 and line 399: "adversary" is a label and not a definition, and "a pilot otherwise" is not "a pilot with physical controls added otherwise" in the Answer in brief. Add the clause "(software or logical access the operator does not control)" and make "pilot with physical controls" identical in both places. Also, "otherwise" covers a failure of condition 3 (overhead), for which physical controls are irrelevant; word as "pilot, with physical controls where condition 1 fails".

C3. Item 21 (T3). Line 284: the test applied ("would the building shorten a rack's life") is narrower than T3 ("buildings are slower than chips"). Say in one clause that the chapter holds only the chip side (accounting lives) and that the building's lifetime is for Chapters 17 to 19, which is why T3 stays open.

C4. Item 17. Line 389: "a pilot is considered only ... once the threat model confirms that the adversary is not physical" inverts the test (a physical adversary gives a pilot with physical controls). Reword to "production use only if the four conditions hold; otherwise a pilot". The Hansa block and the Mode 4 row are consistent.

C5. Item 17. Line 66 now carries "(the book's reading)"; accepted. Labels "(the book's reading)" inside evidence sections (lines 41, 179, 193) are labelled; accepted.

C6. Item 28. The word count is near the ceiling (my count about 6,700; the writer's 6,997). If the lead's counter exceeds 7,000, cut first the four-row e-waste table (lines 250 to 259) and the second sentence of line 163.

C7. Item 30. The diagram has still not been run through `validate_diagram_readability`; the lead should run it.

## Verdict

**OPEN.** Three substantive objections remain:

1. S1: line 197 states a 45 to 70 per cent loss of throughput; the ledger says throughput was 45 to 70 per cent higher without protection (loss about 31 to 41 per cent, derived). Correct the text and ledger row 23C-19's note.
2. S2: line 30 redefines the canonical grades E1, E2, E4 and E5 and applies the preprint rule unevenly (Hu and Gu E2; Zhu and Wang E5).
3. S3: "dependence documented at the container toolkit" (Answer in brief, Summary) is not concluded in the body.

All three are one-sentence or one-clause repairs. After them, and with the cosmetic items applied, I expect no substantive objection.
