# Critic report, Chapter 5 (TPUs and custom ASICs), round 3

Date: 2026-12-04. File reviewed: `docs/05_tpus_and_custom_asics.md` as revised after round 2 (HEAD 7f258cf; the chapter was not edited). Read: `research/QUALITY_RUBRIC.md`, `critic_05_r2.md`, `critic_05_r2_response.md`, `factcheck_05_r2.md`, `open_issues_05.md`, the chapter in full, Chapter 4 for the balance and B200 figures, the figure (`.mmd` and the rendered PNG), `research/bibliography_05.md`, `source_aliases.md`, `claims_05.md` rows 05c-18, 05c-20 and 05f-01 to 05f-15, and `integrate_refs.py`. Not run: `bookengine test`, `fetch_eu_law`, `audit_references` (engine not installed; accepted limitation). `python3 research/integrate_refs.py --check` ran: 182 new entries, 0 problems (no collision, no range error for 553 to 559).

Recomputed from the printed inputs, all matching the chapter: Table 5.2 (every row, both readings of Ironwood), Table 5.7 (all 12 GB/s per dollar values and all 12 sequence counts, the 12.5% spread, 2.22 and 2.40 factors, 13% and 0.2% and 58% reductions), the Trainium divisors (171.928/16 = 10.7455; 286.08/64 = 4.47; 35.7608/16 = 2.235), the KV size (0.537 GB), the Trillium (49 and 47) and B200 (320 and 342) alternatives, the Broadcom and NVIDIA increases (11.5, 56.4, 4.9, 0.204, 6.4), the Europe premiums (inf2 +10/25/50%, p5 +7/25%, p4d +8/8/25%, g5 +6/12/25%). Prose count by my own script (tables, code, comments, citations, Sources and images excluded): 6,791 words, under the 7,000 ceiling (the engine's method was not run). Em-dashes in the file: 0. The chapter's Chapter 4 numbers agree (H100 295 FLOP per byte; B200 180 and 192 GB both named by source, as Chapter 4 line 90 does).

## Status of the round 2 substantive objections

| r2 | Status | Note |
|---|---|---|
| 1 Ironwood basis | **Resolved** | Both readings in Table 5.2; Proposition 2, T0 remark, "What this means" and Summary carry the condition; Table 5.8 records the missing basis; GiB, die count and the 10X-is-FP8 point stated. One wording defect in the falsifier (minor 4) |
| 2 Trainium divisor | **Resolved** | Instance, price and chip count in the YAML and Table 5.7; unit confirmed per accelerator on both AWS pages; two rival readings stated; absence from Europe stated. One generalisation built on it remains (objection 2 below) |
| 3 Labels | **Mostly resolved** | One rule stated and applied; Broadcom outlook and capex guidance moved to *expected*. Two residual defects (objection 3 below, minor 6) |
| 4 "Taking work" | **Resolved** | Two named thresholds, aggregate revenue excluded, the same definition in the question, counter-position, labels, Proposition 6 and Table 5.9 |
| 5 Revenue boundary | **Resolved** | Neither line is accelerators only, quarters differ, "bounds a direction, not a share"; "about a fifth" carries the boundary in the Answer in brief. Cosmetic slip (minor 1) |
| 6 Falsifiers | **Mostly resolved** | Rows 3, 5, 6 and the split of 7 and 8 are real tests. Row 7 is mis-specified against the chapter's own data (objection 1); rows 1 and 2 have small defects (minor 4, 5) |
| 7 Absence scope | **Resolved** | "None found among the programmes examined", the six listed, four not examined named, "second source" defined, pre-v5.0 MLPerf stated as unsearched and the Google-reported 4.1 Trillium entry named |
| 8 Capacity Block contradiction | **Resolved** | Trainium2 and Trainium3 stated in the answer, Table 5.9 and the Europe section; Trn1 Stockholm stated |
| 9 Summary and opening | **Resolved in form** | Opening "bears on T1, T2 and T5"; one verdict vocabulary. T5 verdict wording still leans (minor 3) |
| Minor 10 to 19 | **Resolved** except as noted | Hansa wording, Trillium 34.4 GB, B200 sentence, margin sentence marked, FLOP per byte given once, Europe cells filled, UK marked, Table 5.7 Europe column corrected, figure re-rendered and agrees with the text (10 boxes, labels within limits, in-house route is a path) |

Fact-check r2 items N1 to N9: N1 (bibliography entries 553 to 555), N2, N3, N4, N5, N6, N7, N8 are applied in the text as proposed. N9 is a ledger note.

## Substantive objections

**1. Proposition 7's falsifier is mis-specified, and the chapter's own premiums nearly meet it on a like-for-like baseline.**
Location: Table 5.9 row 7 (falsifier: "a custom family whose premium exceeds the p5 premium by more than 10 points in two or more European regions"); Europe section ("A regional premium is therefore mostly a regional price level ... Inf2 in Frankfurt is the exception"); Answer in brief; Hansa paragraph; Summary.
Rubric: 2 (a claim that can be wrong), 4, 23; r2 objection 6.
Problem: the p5 premium is undefined in Ireland (not listed), so the test cannot be applied in one of the three regions. Inf2 is a 2022 part; the same-era baselines the chapter prints are p4d (+8%, +8%, +25%) and g5 (+6%, +12%, +25%). Against either, Inf2 (+10%, +25%, +50%) exceeds the GPU premium by 17 points in Ireland (against p4d; 13 against g5) and by 25 points in Frankfurt, that is in two of three regions, which is the falsifier's own threshold. The text names only Frankfurt as the exception and tests only against p5. The verdict "mostly like those of GPU instances" is therefore a conclusion about p5 and one Frankfurt comparison, and an expert reading Table 5.9 would apply the threshold to p4d and g5 and call the proposition already falsified for the custom family the chapter has the most data on. (Trainium has no European price at all, so "custom silicon" in the proposition rests on Inf2 and the Google rows.)
Fix: name the GPU baseline set and the rule (for example: the median of the p5, p4d and g5 premiums listed in the region), state that Inf2 exceeds it by 17 points in Ireland and 25 in Frankfurt, and restate the proposition as "Inf2 carries a larger regional premium than same-era GPU families in two of three AWS regions; Google's premiums (10% for Ironwood and Trillium, 10% to 30% for v5e) are within the range of the GPU rows". Change the Answer in brief, Hansa paragraph and Summary wording to match ("mostly like" holds for Google, not for Inf2).

**2. Proposition 3 and the Summary generalise a purchase-model factor from two cases and ignore the AWS GPU rows that contradict it.**
Location: Table 5.9 row 3 ("differs more by purchase model than by chip ... factors 2.2 and 2.4 by purchase model"); Summary paragraph 2 ("differs by 2.2 to 2.4 times across purchase models"); "What the arithmetic shows".
Rubric: 2, 17, 23 (an argument step that does not follow; a new generalisation in a summary).
Problem: the factor is 2.2 for the Ironwood three-year commitment and 2.4 for Trainium3 Capacity Blocks. For AWS H100 and B200 the Capacity Block per-chip price is 13% and 0.2% below on demand (factor 1.15 and 1.00), smaller than the 15% difference between H100 and B200 on demand (487 against 562). On AWS GPUs the purchase model therefore moves the result no more than the chip does, so "differs more by purchase model than by chip" holds for two of four vendor-and-model pairs. The body says "the purchase model moves the result more than the chip" about Google's Ironwood and then gives the AWS figures, but the proposition and the Summary drop the range.
Fix: state the range as 1.0 to 2.4 (GPU Capacity Blocks 1.0 to 1.15; Ironwood commitment 2.2; Trainium3 2.4), restrict the proposition to "for the two parts with a large commitment or reservation discount", and say in the Summary that the large factors appear only for Ironwood and Trainium3.

**3. The Qualcomm label rests on an unsourced assertion, and the rule is applied differently to Qualcomm and Anthropic at the margin.**
Location: Table 5.5 Qualcomm row ("no delivered predecessor in this class and no shipment found"); labels paragraph (Anthropic's gigawatt capacity under *expected*, "no delivered capacity confirmed").
Rubric: 8, 16.
Problem: "no delivered predecessor in this class" is stated as a fact and is not in the ledger, the bibliography or the open issues; the sources opened were two Qualcomm pages on AI200 and AI250 (`open_issues_05.md` gaps_05c item 20 says only that no shipment or customer delivery was found). Qualcomm has sold a data-centre inference accelerator before (the Cloud AI 100 line, not researched here), so the sentence may be wrong, and the label *speculation* depends on it by the chapter's own rule (expected needs a delivered predecessor or a reported milestone). Separately, Anthropic's capacity is labelled *expected* with the basis "no delivered capacity confirmed", while OpenAI and Broadcom (a term sheet) and Qualcomm are *speculation* for the same absence of delivery; the Anthropic basis (earlier TPU and Trainium use at scale) is a predecessor but is not stated as the basis.
Fix: replace the Qualcomm phrase with "no delivered predecessor in the sources opened" and add the check to the open issues, or search Cloud AI 100 and cite it; if a predecessor exists, the Qualcomm label is *speculation* only because no milestone is reported, and the row should say that. State Anthropic's predecessor (TPU and Trainium capacity in service) as the basis of its *expected* label.

## Minor objections (do not block; fix in the same pass or at integration)

**1. "An order of magnitude" for 6.4.** Level and trajectory paragraph: "NVIDIA's is about 6.4 times Broadcom's, an order of magnitude, not a share". 6.4 is under ten. Write "several times" or drop the phrase. (Rubric 25.)

**2. Stale provisional-number notes would reach the public bibliography.** `research/bibliography_05.md` entries 557, 558, 559 end with "Provisional number: see open_issues_05.md R3-1."; `integrate_refs.py` copies the whole entry body into `docs/29_references.md`. The numbers are now inside the chapter's range 501 to 599 (the commit 8a3c250 renumbered 600, 698, 699), so the notes are false. Also stale: `source_aliases.md` line 21 and `open_issues_05.md` R3-1 (still say 600, 698 and 699), and the "Revision" response, which uses the old numbers. Remove the notes and update R3-1 before integration. (Rubric 12, 15.)

**3. Ledger rows 05c-18 and 05c-20 still cite [557] and [559] in their old senses** (BIS 2023 rule; Yicai on Cambricon), while the same numbers now mean Vahdat 2025 and Singhal Lee 2025 (05f-02, 05f-13). `source_aliases.md` lists 05c-07 and 05c-13 to 05c-16 as retired but not these two. The chapter does not cite either old source, so it is a ledger-trace fault, not a chapter fault. Mark both rows retired, or remap them. (Rubric 8, 12.)

**4. Proposition 2's falsifier is circular for the Ironwood part.** Row 2 lists "Google or an audited source stating that Ironwood's 2,307 TFLOPS bf16 is sparse-equivalent" as what would show the proposition wrong, but the proposition is already conditional on the printed peak, so such a statement would confirm the conditional and withdraw the unconditional reading. Reword: "... would show the Ironwood step not supported, and a statement that it is dense would make it supported without condition".

**5. Three of the eight propositions cannot be wrong on the record.** Propositions 1 and 6 are "not testable on the record" and 8 is "not found", so the argument that can fail rests on 2, 3, 4, 5 and 7. The chapter says this at the verdict level, which is honest, and the author declined to move Proposition 1 (r2 minor 15). I accept that for this round but record it as a limit of the chapter as a thesis: the central question (Proposition 6) is answered by an absence of data, not by a test. The 20% energy threshold in row 1 is called "the book's threshold" with no stated reason; say why 20% (for example, the smallest gain the book would count against a GPU's own year-on-year change in energy per operation) or mark it as arbitrary. (Rubric 2, 4.)

**6. T5 verdict leans on a fact.** "Supported in one respect, the design dependency that merchant and custom parts share": the Europe section shows that every part named is US-designed (or Chinese), which establishes the dependency, not that it is a risk (T5 is "dependency is an architectural risk"). Say "dependency shown, risk not measured here" in "What this means" and the Summary. (Rubric 21.)

**7. The half reading treats only the dense-or-sparse question, not the two-die package.** Table 5.2 compares an Ironwood package (two dies) with single-die earlier chips on both readings. The text states it, but no row shows the per-die step (printed peak halved for two dies gives a v5p step of 2.51 as well, the same as the half reading, and a bandwidth per die step of 1.33). One sentence saying that the half reading also equals the per-die reading would let the reader see that two different uncertainties give one number. (Rubric 26.)

**8. Answer in brief, "Not yet".** The research question is answered "Not yet, and the record cannot yet show the opposite". "Not yet" reads as "it has not happened"; the body says it is not testable. Use "Not shown, and not testable on the record". (Rubric 1, 23.)

**9. Practical guide rule 4 and Table 5.7 text:** the chapter says no comparison is made across blocks, then compares Trainium Capacity Blocks with GPU Capacity Blocks ("about twice") and Trainium on-demand with GPU on-demand. These are within-block comparisons and are correct; the sentence "No comparison is made across blocks" follows them and is clearer if it reads "Comparisons are made only within a block". (Rubric 23.)

## Items checked and found sound

- Figure: ten boxes, labels at most 7 words and 45 characters, in-house route reaches the programme box, the rented-service box is reached from three branches, text and caption agree.
- Table 5.9 verdicts for rows 3 (first half), 4, 5 and the split of 7 and 8 are stated with thresholds; row 5 has a multi-family or multi-round threshold; row 8 is labelled "not found; the search is limited".
- Definition of "taking work" and its use in the counter-position, the labels, Proposition 6 and the Summary.
- Counter-position: stated at strength (six arguments, the price signal with its rival reading, independent evidence with its conflicts), attributed to the book's construction, with the segmentation answer.
- Sources 553 to 559: each cited label matches its bibliography entry; no collision (`integrate_refs.py --check` passes); 553 to 555 are restored entries, 557 to 559 are the three renumbered ones; every cited number is in the bibliography.
- Length: 6,791 words by the stated method, under the ceiling by a margin of 209.
- Chapter 4 consistency: 295 FLOP per byte for the H100; 180 and 192 GB B200 reconciled by one sentence; "Chapter 4 states balance as FLOP per byte" is true.
- Labels rule: Google 8t and 8i, MTIA 450 and 500, Trainium4, Maia 300, OpenAI, Huawei 950PR and 950DT, Rhea1, SiPearl and Axelera server are consistent with the stated rule, apart from objection 3.

## Verdict

**Not closable in this round, by one small step.** Round 2's nine substantive objections are resolved or reduced to the three above. Each of the three is a local fix and none needs a new source search except a one-line check for objection 3 (the Qualcomm sentence can be softened instead of searched):

1. Objection 1: define the GPU baseline for Proposition 7 and state the Inf2 premium difference against p4d and g5 (Ireland, Frankfurt).
2. Objection 2: restate the purchase-model factor as 1.0 to 2.4 and restrict Proposition 3 and the Summary to the two parts that show a large factor.
3. Objection 3: "in the sources opened" for the Qualcomm predecessor, and state Anthropic's basis.

Count of substantive objections: **3**. Minor: 9 (items 1 to 9; items 2 and 3 should be done before integration because they affect the public bibliography and the ledger). If the three substantive fixes are applied and the arithmetic of the revised sentences recomputed, I would regard the chapter as closable at round 4 without a further full rewrite; the documented limitations (engine not installed, so `bookengine test`, `fetch_eu_law` and `audit_references` unrun; MLPerf Inference before v5.0 unsearched and stated as such; the Broadcom and NVIDIA press releases read through a relaying tool; the Ironwood basis stated only by Google) are accepted and do not count against closing. Round 3 of the minimum of three is complete with this report; the fact-check of the round 3 revision is the remaining part of the stop rule (b).
