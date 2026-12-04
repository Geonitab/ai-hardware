# Critic report, Chapter 4 (GPUs), round 4 (final pass)

Date: 2026-12-04. File reviewed: `docs/04_gpus.md` (round 4 revision), read in full, with `research/QUALITY_RUBRIC.md` (stop rule, section 6), `critic_04_r3.md`, `critic_04_r3_response.md`, `factcheck_04_r2.md`, `open_issues_04.md`, `claims_04.md` (rows 04a-39, 04c-26, 04e-01), `trace_04.md` and the figure `docs/images/diagram_04_gpu_generations_and_constraint.png` with its `.mmd`. The chapter was not edited. Accepted documented limitations, as instructed: MLPerf tables unread, `bookengine` not installed (so `bookengine test`, `audit_references`, `format_citations`, `renumber_sources` not run), Chapter 2 and Appendix A are stubs.

Checks run by me in this pass:

- **Length.** My own script strips comments, code blocks, `## Sources`, table rows and citations and keeps headings: 6,931 words, against a ceiling of 7,000. Within the ceiling by 69 words. No em-dashes.
- **Citations.** 89 distinct citation numbers in the body and 89 in `## Sources`; no number is cited without an entry, none is listed uncited, and every number above 400 is in `research/bibliography_04.md`.
- **Source 452.** I opened NVIDIA's press release and confirmed that it is dated 18 March 2024, names the GB200 NVL72 with "72 Blackwell GPUs and 36 Grace CPUs" and says Blackwell products "will be available from partners starting later this year". It supports "announced on 18 March 2024" and nothing more, which is all the chapter uses it for. `bibliography_04.md` holds exactly one entry 452, this press release, and no other chapter file cites 452.
- **Arithmetic.** Re-run: MI455X 5,000 / 23.3 = 215, 20,100 / 23.3 = 863, batch 431, bound 582.5, spare 392 GB; Rubin 208 and 911, 182 and 795, bounds 480 and 550; 17.5 / 4 = 4.4; 20.1 / 5 = 4.0; 276 / 172 = 1.6; 35 / 15 = 2.3; 19.2 / 8 = 2.4; 23.3 / 8 = 2.9. All agree with the chapter and with Table 6.
- **AMD MI455X page.** I re-read the live page (HTTP 200). FP8 20.1, MXFP4 40.3, FP16 and BF16 5 (10.1 with structured sparsity), FP64 5, 432 GB, 23.3 TB/s and 3.6 TB/s UALoE are as the chapter says. The page's own comparison table sets MI455X FP8/FP6 20 and FP16 5 against Vera Rubin 18 and 4 (and Rubin bandwidth 22.0 TB/s). That is evidence, in AMD's own presentation, that the 20.1 is meant on the same dense basis as NVIDIA's 18, and it supports the chapter's reading.
- **Figure 4.1.** Nine boxes; every label is at most 7 words; the B200 label is 6 words (r3 m8 resolved); the Rubin box is tagged L3 scale-up (1,800 GB/s to 3 TB/s, section 5); the MI455X box is tagged L1 FP8, L2 bandwidth, L3 rack (FP8 4.0 times, bandwidth 2.9 times, 72-GPU rack); there is no L4 node; Rubin and MI455X are marked vendor statements, as in the caption. The figure agrees with Table 6 and section 2.

## A. Status of the r3 objections and the fact-check round 2 mismatches

| Item | Verdict | Note |
|---|---|---|
| r3 1 (InferenceX Rubin sentence) | Resolved | The contradictory sentence is gone. A new paragraph says pre-release software, NVIDIA staff helped bring up and verify, 276 against 172 (1.6 times) against specification ratios of 2.3 to 3.5, GB300 on SGLang reached similar interactivity, two generations, not delivery evidence, graded E4. The arithmetic is right and nothing is called an excess. Table 4 says the run is not delivery evidence. Wording residue at m1 and m2. |
| r3 2 ("announced in 2024") | Resolved | Proposition 3, Table 1 and section 5 say "announced on 18 March 2024" and cite 452, which I verified. Bookkeeping residue at m3. |
| r3 3 (author's L4 projection) | Resolved | Gone from Conclusion 2. Conclusion 2 now says the evidence is precision-dependent, does not show the constraint moving and is undecided for W1 and for deployments. The pointer to Chapters 16 and 17 stays in the opening, where T3 is placed. |
| r3 m1 to m10 | Resolved | Table 3 has a Status column; B200 is in Table 4; the MLCommons counts are graded E3 by analogy and the rules E2 (m4); "in service" is replaced by "online" for both vendors; "upper bound" is restricted to the tokens-per-second column; the FP64 wording names the B300 and the MI355X matrix figure; stub pointers are recorded for the integrators; the Table 4 rows are realigned; "alone." is fixed. |
| r3 m11 | Documented limitation | Engine steps not run. Table 8 says "by a separate count" for the 16 further systems. |
| fc2 1 (23.3 TB/s basis) | Resolved | Section 3 cites the MI455X page and the white paper (about 2.9 times 8 TB/s) and labels the brochure's 19.6 an engineering projection; Table 4 no longer says "derived". |
| fc2 2 (MI455X row) | Resolved | Row in Table 6, the chapter script and Appendix A; I recomputed it. The dense basis of 20.1 is stated in Table 4, section 4 and open issue 6. |
| fc2 3 (4.4 against "about 2") | Resolved | "2.0 on Hopper, Blackwell, the MI300X and the MI355X, 4.0 on the MI455X, 4.4 on Rubin" appears in the propositions, the Answer in brief, section 2, section 4, Conclusion 2 and the Summary. I checked each ratio. |
| fc2 4 (HGX page, DGEMM) | Resolved | 411 is cited as a second NVIDIA page; the NVL72 HTML page is the outlier; the 200 TFLOPS emulated FP64 is added. |
| fc2 5 (AMD 95 per cent) | Resolved | "on 72 MI355X GPUs, from 8 to 72 across multi-node clusters and not a 72-GPU scale-up domain". |
| fc2 6 (InferenceX) | Resolved | The AMD-ahead result for single-node aggregated serving and the FP4 caveat (disaggregation, wide expert parallelism and the other optimisations combined) are stated. The source is paywalled and the open issue says it was read second-hand (item 7 of the round 4 addendum); accepted. |
| fc2 7 to 12 | Resolved | MI350 "unveiled and launched", the Rubin FP8 row labelled Training, the "not re-verified" labels (none remain: grep finds no occurrence), the LUMI per-module basis, the double full stop and the Gefion country, and the brochure date and projection label. |

## B. Objections

No substantive objection remains.

I looked for what the last pass could have introduced and found only the minor items below. The MI455X row, the Rubin 4.4 and MI455X 4.0 wording, the InferenceX paragraph, the status tables and source 452 are each consistent with their evidence and with each other; the T0 verdict is the same in proposition 2, section 2, Conclusion 2 and the Summary; every forward-looking sentence carries *observable*, *expected* or *speculation* with its owner; no grade is above its ledger row (the Rubin InferenceX run is graded E4 in the chapter against E1 for the throughput in ledger 04c-26, which is the conservative direction and is recorded in open issue 5); the counter-position is stated at its strongest and answered or left open with the reasons; legal statements are attributed and disclaimed; Nordvik and Hansa agree with `EXAMPLE_ORGANISATIONS.md`.

## C. Minor (do not block)

**m1. Section 6, InferenceX on Rubin: pointer.** "specification ratios of 2.3 to 3.5 for the same step (section 3)". Section 3 gives 2.3 (dense FP4) and 2.4 (bandwidth); the 3.5 (FP8) is in section 2. Write "(sections 2 and 3)". Cosmetic.

**m2. Section 3, InferenceX limits against the Rubin run.** "Its throughput is E1 (independent of the chip vendor, published method, vendor staff contributing recipes)" is stated for InferenceX in general; section 6 then grades the Rubin run E4 because NVIDIA staff verified the results. Add "except the Rubin run (section 6)" so that the two sentences do not appear to disagree. Also record in ledger 04c-26 that the chapter grade is E4 (the `(grade)` row does, the first row still reads E1).

**m3. Stale bookkeeping about the GTC press release.** The chapter and `bibliography_04.md` use number 452. These still say 500: `claims_04.md` row 04a-39 (source column), `trace_04.md` line 80 ("new source 500") and `open_issues_04.md` addendum round 4, item 2 (including "integrate check reports one range problem", which no longer applies). More important for the integrators: `critic_04_r3_response.md` (m11) and `trace_04.md` line 76 list 452 among the sources "to drop at renumbering", but 452 is now cited three times in the chapter. Correct the four files, and add 452 to the list of sources that must stay. Risk if left: `renumber_sources --apply` run from the old list would remove a cited source.

**m4. Headline MI455X ratio without its basis.** The Answer in brief, proposition 2 and the Summary state "4.0 to 4.4 times" and "4.0" without the dense-basis caveat that Table 4, section 4 and open issue 6 carry. The caveat matters because the same AMD page marks FP16 and INT8 "with structured sparsity" (10.1) and marks none for FP8, and 20.1 is exactly twice 10.1. Add to section 2 the one sentence that AMD's page lists Vera Rubin at 18 and 4 beside the MI455X's 20 and 5 in one table, which is why the book reads both as dense, and that if 20.1 were sparse the MI455X ratio would be 2.0 and the FP8 ridge 431 rather than 863. Cosmetic as to the result (the chapter already says the constraint is not shown to move), but it is the first thing a hostile expert would ask.

**m5. Section 2, "NVIDIA's figures appear on three of its pages and AMD's MI455X page lists Vera Rubin at 18 and 4".** The sentence carries no citation. Cite 419, 411 and 433 there. (Rubric 8, cosmetic because the three sources are cited in the same section.)

**m6. Figure caption and Table 6 caption.** The Table 6 caption says the B200, B300, Rubin and MI455X rows rest on an undated page or the vendor's statement; the figure marks only Rubin and MI455X. Say in the figure caption that B200 and B300 availability rests on an undated page (Table 4), or leave it, since the figure shows which figures changed and not availability.

**m7. MLCommons E3 "by analogy".** The opening defines E3 as vendor specification. An organiser's count of its own rounds is neither a vendor specification nor a measurement. The sentence is explicit and open issue 3 asks Chapter 2 to cover it; if Chapter 2 does not, cut to "ungraded".

**m8. NVIDIA's ten-times projection labelled *expected*.** Rubric 16 reserves *expected* for a stated trend or a decided instrument. A vendor projection for one model is nearer *speculation*, though the chapter says "a projection and not a result, and ungraded" and names the owner. Accepted in r3; I would relabel *speculation (NVIDIA's projection)* if the integrators touch the paragraph.

**m9. Slender length margin.** 69 words under the ceiling by my count. Any addition (m1, m4, m5) should be paid for by cutting a clause; the first sentence of "The V100 was a 125 TFLOPS part ... the first reason a bare comparison of peaks misleads" is a candidate, since section 3 repeats the point under "Four ways a vendor's figures differ".

**m10. Stub dependencies (documented).** "Grades follow Chapter 2", "Chapter 2 defines the roofline and the ridge point" and "The long version ... is in Appendix A" point to stubs; the E1 definition and the ridge are self-contained in the chapter. Recorded in open issue 3. The 16 further European systems (ranks 51 to 100) rest on the fact-check parse and are labelled "by a separate count".

## D. Rubric walk (items 1 to 3, 8, 12 to 14, 16 to 26)

- 1, 2: research question in the box, answered by the Answer in brief; seven propositions, each with its section. 3: the co-design counter-position, with HIP, ROCm and Autorité evidence, answered or left open for stated reasons.
- 8, 12, 13: every cited source is in the bibliography; the new source was re-opened by me; no placeholders; no invented sources. Ledger row for each new claim exists (the number in 04a-39 is stale, m3).
- 14: earlier volumes (*AI Export Control*) are used only for the framework pointer, not as evidence of an outside fact.
- 16, 17: the future is labelled; the author's projection is out of the chapter; conclusions are confined to "What this means" and the Summary, and the Summary adds no new claim.
- 18: export-control statements are attributed to the rule (91 FR 74970) and state that no licence position is established.
- 19, 24: no anthropomorphism found; no hazardous content.
- 20 to 23, 25, 26: red-thread concepts named in the opening, T0 to T5 placed in the opening and the Summary, terms consistent (dense, sparse, specification, result, E1 to E5), derived figures shown with inputs and the script reproduces Table 6.

## Verdict

**Closable.** No substantive objection remains. All three substantive objections of round 3 and all twelve fact-check round 2 mismatches are resolved in the text, and the last pass introduced no substantive problem. Stop rule: (a) no substantive objection (this report); (b) no fact-check mismatch known open, with the AMD-ahead InferenceX result read second-hand and recorded; (d) four rounds completed; (c) the editor's pass and (e) the engine checks are the integrators' steps (documented limitation). Before the chapter goes to the integrators, apply m3 (stale source number in the ledger, trace and open issues, and the drop list that wrongly includes 452), which is a bookkeeping fix and the only item that could cause damage downstream. m1, m2, m4 and m5 are one-line edits that can be made if length allows (m9).
