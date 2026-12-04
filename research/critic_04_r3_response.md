# Response to critic_04_r3 and factcheck_04_r2, Chapter 4 (round 4, final pass)

Date: 2026-12-04. `docs/04_gpus.md` revised; prose 6,891 words by the counter used in this pass (tables, code, citations, comments and `## Sources` removed; headings kept; the critic's count ran about 50 words higher on the same text in round 3, so about 6,940 by that count, under the 7,000 ceiling). No em-dashes. Both code blocks run (`python3 -I`; the chapter script prints Table 6 on every row, including the new MI455X row, and the Appendix A script prints the same values) and the YAML parses. Every cited source is in `## Sources` (89 entries) and none is listed uncited. The figure was re-rendered with `mmdc`. `bookengine` is not installed here: `bookengine test`, `audit_references`, `format_citations` and `renumber_sources` were not run.

## Substantive objections

| Objection | Action |
|---|---|
| 1. Rubin InferenceX sentence | Deleted from "Software on unchanged hardware". A new paragraph in section 6 ("InferenceX on Rubin, September 2026") states: pre-release software; NVIDIA staff helped bring it up and verify the results; 276 against 172 tokens per second per user (1.6 times) for GB300 NVL72 on Dynamo with TensorRT-LLM, against specification ratios of 2.3 to 3.5 (2.3 dense FP4, 2.4 bandwidth, 3.5 FP8); GB300 on SGLang reached similar interactivity; two generations, not delivery evidence; graded E4 in the chapter because of the vendor's part in the run. The "excess" wording is gone (there is none). Table 4 Rubin limitation says a pre-release run is not delivery evidence. Ledger 04c-26 (grade), 04e-01. |
| 2. "Announced in 2024" | Dated primary source found and read: NVIDIA press release, GTC, 18 March 2024 ("NVIDIA Blackwell Platform Arrives to Power a New Era of Computing"; names GB200 NVL72 with 72 Blackwell GPUs and 36 Grace CPUs). New bibliography entry, ledger 04a-39. The number is 500, not 495: 495 is already the CUDA programming guide (SIMT section) and 401 to 499 are all used (open issue 2). Cited in Proposition 3 ("announced on 18 March 2024"), Table 1 (GB200 row) and section 5. |
| 3. Author's L4 projection | Deleted from Conclusion 2. The pointer to Chapters 16 and 17 stays in the opening, where T3 is placed. The projection belongs in Chapter 26. Trace row and Conclusion 2 checked. |

## Minor objections

| # | Action |
|---|---|
| m1 | Table 3 has a Status column. Gaudi 2 is "Vendor statement, undated; no dated availability statement found"; the section 2 introduction now reads "a vendor availability statement or an independent record ..., dated where the Status column says so". |
| m2 | B200 moved from Table 1 to Table 4: status "Blackwell sales reported ... no SKU-level availability statement"; Table 6 caption now names the B200, B300, Rubin and MI455X rows as resting on an undated page or the vendor's statement. "Table 1" in the SKU paragraph is now "Table 4". |
| m3 | MLCommons round counts: graded E3 by analogy (a body stating the scope of its own product, not a measurement); the rules documents are E2. One sentence in section 3; open issue 3 notes that Chapter 2's grade definitions must cover it. |
| m4 | "In service" against "shipments" made like for like. Both vendors reported racks online: NVIDIA on 15 April 2025, AMD (prepared remarks, 3 November 2026: lead customers "brought their first Helios racks online quickly") in the third quarter of 2026; the gap is "more than a year" (14.5 to 17.5 months). Changed in the Answer in brief, Proposition 5, section 6 (Rack scale), "What the evidence allows" and the Summary; the AMD volume-shipment quotation stays in Table 4. |
| m5 | "Upper bound" restricted to the tokens-per-second column; the batch column is called an idealisation (section 4 assumptions). |
| m6 | Proposition 1 and the Summary: FP64 "fell in the B300 and, in matrix FP64, the MI355X (section 2)". Proposition 6 adds the MI455X's 5 TFLOPS. |
| m7 | Chapter 2 and Appendix A stub pointers kept; open issue 3 written for the integrators. |
| m8 | Figure: B200 label "L1 FP8, L2 bandwidth, L3 rack" (6 words); Rubin tagged "L3 scale-up" (scale-up bandwidth 1,800 GB/s to 3 TB/s, section 5); MI455X "L1 FP8, L2 bandwidth, L3 rack" (FP8 4.0 times the MI355X). Re-rendered `.png`. |
| m9 | Table 4 MI430X and Intel D-series rows realigned (status, key figures, label). |
| m10 | "alone.." fixed. Gefion row: "Danish Centre for AI Innovation, Denmark". |
| m11 | Engine steps not run (documented). Table 8: "16 further such systems, by a separate count". Uncited sources to drop at renumbering are unchanged (452, 453, 459, 465, 470, 478, 479, 481, 482, 483, 485, 487), except that 459, 465 and 470 are cited by Chapter 5 and must stay in the bibliography; check before `renumber_sources --apply`. |

## Fact-check items

| # | Action |
|---|---|
| 1 | 23.3 TB/s now rests on AMD's MI455X page and CDNA 5 white paper ("23.3 TB/s vs. 8 TB/s", about 2.9 times); the ROCm blog (467) is no longer the basis (it stays for 31 TB and 260 TB/s). Table 4 no longer says "derived". The brochure's 19.6 is labelled an engineering projection of September 2025; "PDF created June 2026" (the brochure prints no date). Ledger 04b-49, 04b-50. |
| 2 | MI455X row added to Table 6, the chapter script and Appendix A (the appendix script prints the same values): ridge FP16 215, FP8 863, batch 431, bound 582.5 tokens/s, spare 392 GB. I recomputed it: 5,000 / 23.3 = 214.6; 20,100 / 23.3 = 862.7; 23.3 x 1,000 / 40 = 582.5. The fact-check's 215 and 863 are correct; its 431 and 582.5 and 392 too. FP8 20.1 is taken as dense (the page marks no sparse FP8 figure; FP16 sparse is 10.1): stated in Table 4, section 4 and open issue 6. |
| 3 | "About 2 elsewhere" replaced by "2.0 on Hopper, Blackwell, the MI300X and the MI355X" and "4.0 on the MI455X (20.1 against 5)"; NVIDIA's figures appear on three of its pages (NVL72 HTML, markdown copy, HGX) and AMD's MI455X page lists Vera Rubin at 18 and 4. Propositions, Answer in brief, section 2, section 4, Conclusion 2 and the Summary now say Rubin and the MI455X. |
| 4 | HGX page [411] added as a second NVIDIA page giving 22 and 3.6; the NVL72 HTML page is called the outlier. FP64 paragraph adds the 200 TFLOPS FP64 DGEMM by Tensor Core emulation, read today from the markdown copy (footnote 3). |
| 5 | AMD 95 per cent: "scale efficiency on 72 MI355X GPUs, from 8 to 72 across multi-node clusters and not a 72-GPU scale-up domain". |
| 6 | InferenceX: AMD's SGLang beat NVIDIA's SGLang on performance per TCO for single-node aggregated FP8 serving; TensorRT-LLM on the B200 stayed ahead; FP4 caveat now names disaggregation, wide expert parallelism and the other optimisations combined. |
| 7 | MI350 "unveiled and launched 12 June 2025, 'already rolling out' at hyperscalers such as OCI; 'broad availability in 2H 2025' (a plan)". |
| 8 | Rubin FP8 row labelled Training on the page; use for decode stated as the book's assumption in Table 4, section 3 and section 4. |
| 9 | All AMD "not re-verified" labels cleared after reading AMD's own pages and PDFs today (MI325X 429; MI300A 428; MI250X 430; MI355X and MI350X 425, 426; MI300X 427; MI455X 433; MI430X 434; white paper 431; brochure 432; Q3 remarks 435). One correction to the fact-check: the MI250X page gives FP64 vector 47.9, matrix 95.7 (the chapter uses matrix only). Opening paragraph and section 2 introduction rewritten. |
| 10 | LUMI: "161.2 TFLOPS in the 48-node run, read per module", basis "inferred from 161.2 / 383". |
| 11 | "alone.." and Gefion country fixed. |
| 12 | Brochure: "PDF created June 2026", engineering projection (item 1). |
| extra | 54 per cent FP8 rise "holds at 19.2 TB/s only (34 per cent at 22)"; recomputed 795 / 591 = 1.345. |

## Length and what was cut to make room

The pass added the items above and cut to stay in budget (net plus 147 words on the 6,744 at the start of the pass), mostly repetition: the second half of Proposition 5 (duplicated in section 6), the Summary's restatement of the three findings, the Conclusion 6 repeat of Table 8, the Conclusion 2 parenthesis, the oneAPI and porting study wording, the Europe-section tail, and several short clauses in the introductions of sections 2 and 6 and the Nordvik and Hansa paragraphs.

## Remaining open

See `open_issues_04.md`, addendum round 4: bibliography number 500 outside the reserved range (integrate check reports one problem); Chapter 2 and Appendix A stubs; 16 ranks 51 to 100 systems not re-parsed; E4 for the Rubin InferenceX run; MI455X FP8 dense basis; the InferenceX AMD-ahead result read second-hand from fact-check r2; engine steps not run.
