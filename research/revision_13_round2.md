# Revision log, Chapter 13 (Training hardware), round 2

Date: 2026-12-04. Reports resolved: `critic_13_round2.md` (17 objections: 9 substantive, 8 cosmetic), `itarch_13_round2.md` (12 findings: 2 moderate, 10 low), `factcheck_13_round2.md` (7 mismatches, 7 unverifiable, 3 ledger-only errors). Outcome: F = fixed, S = softened, R = removed, D = disputed (reason given), K = kept as instructed.

Length: 6,978 words by whitespace split (headings, caption and Answer in brief included; tables, code, citations and Sources excluded), from 6,944 by the same count before; ceiling 7,000. The additions were paid for by cuts (see "Cuts"). Checks in a throwaway copy (`/tmp/claude-0/s/972179347546/scratchpad/ch13_check2`, `integrate_refs.py` run there only): `format_citations --check` 0 problems; `audit_references` no malformed citation, no missing anchor, no chapter-13 problem; `check_doc_numbering` passes; `bookengine test -q -k 13` 262 passed, 3 failed (the clarity and LaTeX-caption tests of other chapters' stubs, as in round 1; none concerns Chapter 13); `fetch_eu_law check` ok; chapter YAML parses (43 lines); chapter Python block and A.13.2, A.13.4 scripts run and their output is reproduced in Appendix A. `docs/29_references.md` is unmodified in the real tree.

## Critic objections

| # | Resolution |
|---|---|
| 1 Energy bias note, "like-for-like" | F. The claim that the rack figure includes Grace CPUs and switch fabric that the node figure excludes is removed from text, table and script labels: ledger C13B-41 puts host CPUs inside the node figure, and the 120 kW "includes NVLink trays and Grace" was the ledger's gloss, not the page's. Table row 1 now says the node figure lists host CPUs, the rack figure is not itemised, direction unknown. "Like-for-like" replaced by "the two pairs, each at its stated boundary and neither matched (E5, direction of bias unknown)"; no pair is called matched. D in part: the critic's wording "both include scale-up switching" was not used, because no ledger row supports it for either figure. |
| 2 Non-developer claim, "share" | F. Removed from proposition 6, Answer in brief and Summary. Each now names the quantity: "share of fleet energy or power capacity (Google, Meta)"; the counter-position paragraph says the measured shares are of energy and power capacity, not of a model's lifetime compute. The book's inference for non-developers is moved to conclusion 6 with a reproducible arithmetic (8.4 × 10^19 FLOP equals serving about 6 × 10^9 tokens at 2 FLOP per parameter per token, E5) and labelled "the book's inference, not measured". The sentence "for organisations that do not release models" is gone from the body section. |
| 3 Mixture of experts and the guidelines | F. "Dense and sparse models" now states paragraphs 128 (operations performed), 122 (all operations count) and 120 (accurate within 30% in the provider's best judgement), paragraph 129 for some dense models only with P the total, footnote 14, no mixture-of-experts treatment; the general paragraphs point to the activated figure (3.29 × 10^24, E5, the book's reading) and the Commission has not said so; both ends kept. Answer, proposition 7 and Summary: "the guidelines give the 6PD shortcut for dense models only". |
| 4 MFU headline | F. Restricted to the scale of 10,000 or more accelerators: 55.2% (MegaScale, 12,288 GPUs) and 38% to 41% (Llama 3, 16,384 GPUs), so "38% to 55%" in the Answer, proposition 2 and Summary. The sentence under the table gives 59.1% (MegaScale, smaller scale) and 56.3% (Korthikanti) as the highest below that scale; HFU stays separate. The earlier "38% to 56%" is withdrawn. |
| 5 MLPerf "inside"; "over Ethernet" | F. "Overlapping the 69.68 to 78.25 range"; Summary "overlaps". "Over Ethernet" verified by the fact-check against 1332 ("running over standard Ethernet") and now cited to 1332; logged in C13B-18 and open_issues_13.md. |
| 6 Host-memory remedy | F. "Two operators report writing first to host memory" (MegaScale; Google, goodput, a different metric); "the sources do not say how Meta kept Llama 3's effective time above 90%" in proposition 3 and the body; the buyer item (first-stage write time, drain rate) kept as the book's conclusion. The Summary no longer says operators "meet" it. |
| 7 Gigafactory label | F. The timetable (seven sites, selection early 2027, operations within 18 months) is labelled *speculation* as "EuroHPC JU's stated aim ... a programme aim, not a decided instrument"; the deadlines of 30 December 2026 and 4 February 2027 are labelled *expected*, "set by the call". Regulation 2026/150 decides only the definition and the 17%. |
| 8 Record lacks fields | F. HWD-NR-1301 gains `role.provider_role_decision`, `site.where_run_executes` and `in_union`, `energy.estimate_mwh` (0.045 = 64 GPU-hours x 0.70 kW board rating, GPU only, no PUE, E5) and the second modification fallback; 43 lines (under 60). The Hansa sentence now refers to the record's `site` field. A.13.5 is identical; the A.13.4 script checks the three fields are present. |
| 9 "Run" for a benchmark slice | F. "The benchmark result is the Llama 3.1 405B slice"; heading "a stated benchmark result"; "a GPT-3 result"; table "another benchmark result"; MLPerf's median "of the benchmark's three measured runs". The bullet "A slice, not a run" keeps "run" in the chapter's sense. |
| 10 Figure caption | F, already fixed in commit 510176b and the engine-independent source `.mmd` has both edges; caption shortened to "Expert parallelism is drawn on both fabrics; DeepSeek-V3 spans eight nodes with it." The PNG was not re-rendered here (no `mmdc` in this session); `check_mermaid_diagrams` must be run before merge. |
| 11 Answer in brief coverage | F. Adds the Europe finding (no documented 10^25 run on a public system, mid-size runs, Gigafactories a call) and T5 (consistent, untested), and the T3 verdict. |
| 12 Appendix pointers | F. The chapter says once, beside the first pointer (A.13.1), that the A.13 sections are held in `research/appendix_a_13.md` until the integrators copy them. `appendix_a_13.md` updated (A.13.2, A.13.4, A.13.5). |
| 13 Chapter 16 material | F. The Epoch row of the cluster table carries "Chapter 16 owns the power series"; the rows stay as examples of grade. |
| 14 Silicon-share bracket | F. "An illustrative bracket for the silicon share, not a bound, is about 1.5 to 2.2 (E5)". |
| 15 "Every quantitative claim is graded" | F. "Each quantitative product claim carries its grade, E1 to E5, where it bears on a conclusion." |
| 16 Proposition 1 band | F. "Can be sized in advance, to within the factor of about 1.5 that the utilisation range sets; traffic is not sized here"; conclusion 1 "bound ... to within the utilisation range". |
| 17 Cross-check inputs | F. The Patterson sentence now gives the V100 (24.6 TFLOP/s, 330 W measured) and the H100 (700 W board rating) and the two ratios 7.7 and 6.6 (also IT finding 4; the measured-against-rated mix is stated by the words "measured" and "board rating"). |

## IT-architect findings

| # | Resolution |
|---|---|
| 1 30 seconds without restart basis (M) | F. The 5-minute restart basis (33 s; 14.5 s at 10 minutes) is stated in proposition 3, the checkpoint section, conclusion 3 and the Summary. Recomputed independently (59.6, 48.2, 33.3, 14.5, 3.3 s for 0, 2, 5, 10, 15 minutes) and added to A.13.2 with output. |
| 2 Systemic-risk fallback (M) | F. Both fallbacks (3.3e22 and 3.3e24) are in the record, guide step 3 and A.13.4 (`classify` has `original_systemic`; the record run prints both). |
| 3 DeepSeek-V3 328 | F. 327 (327.4). |
| 4 Patterson reproducibility | F. See critic 17. |
| 5 ZeRO row | F. "Communication of 2Ψ elements ... 3Ψ in stage 3, which also partitions parameters and so adds parameter gathers"; glossary aligned. |
| 6 Ulysses | F. "Two all-to-all phases around attention (query, key and value before it, the output after)"; verified against arXiv 2309.14509 (abstract and section 3) on 2026-12-04; glossary aligned. |
| 7 Missing E5 labels | F for 13.7 months, the 14.8 ratio and the 160 GB/s. R for the 35.3% and 64.0% recount (see Cuts). |
| 8 "Like-for-like" | F (critic 1). |
| 9 YAML comment | F. "0.083 on the rounded figures (the script prints 0.085)". |
| 10 Proposition 3 and Summary | F (critic 6). |
| 11 Summary 66% | F. "In BF16 at MFU 0.4"; the body already gave 1.3 × 10^25 at the FP8 peak. |
| 12 Source 1320 | R. Wang et al. is a different system also named Gemini and is no longer cited; removed from the Sources list and from `bibliography_13.md` rather than cited. Sources renumbered 1 to 80. |

## Fact-check

| Item | Resolution |
|---|---|
| Mismatch 1 (MI355X "inside") | F (critic 5). |
| Mismatch 2 (Llama 3 sequence lengths) | F. "BF16 MFU 43% (8,192 GPUs) and 41% (16,384 GPUs) at 8,192-token sequences, 38% at 131,072 tokens (16,384 GPUs)". |
| Mismatch 3 (v6.0 results) | F. "The last Llama 3.1 405B results are those of v6.0." |
| Mismatch 4 (GPT-SW3) | F. "A Linköping University press release of 11 June 2024, republished by the Wallenberg Foundation"; bibliography 1393 author is now Linköping University (2024) with the republisher in the note; tag and Sources entry changed; ledger 13C-49 corrected. |
| Mismatch 5 (Recital 6) | F. "No less than three to four times" (Recital 6: "at least, three to four times"). |
| Mismatch 6 (high demand) | F. "Because of high demand (exceptionally high, on the Large Scale page)". |
| Mismatch 7 (tags 1366, 1367) | F. The engine's `format_citations` normalises the author "European Parliament and Council" to "European Union", so the tag "European Union, 2026" was the engine's own form and the bibliography entries were the odd ones. Entries 1366 and 1367 now read "European Union (2026)", as 1350 does; the tags are unchanged; `format_citations --check` reports 0 problems. |
| Unverifiable 1 (TOP500 sentence) | F. Merged with the HPL sentence and labelled "the book's statements". |
| Unverifiable 2 (absence claims) | K. "None was found" stays. The sentence on the Epoch or IEA split that could not be opened was removed for length (open_issues_13.md). |
| Unverifiable 3 (Epoch 22.6% and 12.3%) | F. Live page re-read: lead sentence MiniMax 22.6%, Z.ai 12.3%; a later paragraph calls 12.3% MiniMax's. The chapter gives both figures and says the page assigns them inconsistently. |
| Unverifiable 4 (Young and Daly) | F. "The attribution is second-hand, the primary papers not read." |
| Unverifiable 5 ("defined in Chapter 2") | K, as instructed: Chapter 2 owns the definition. |
| Unverifiable 6 (E1 definition) | K. Stated as the book's. |
| Ledger-only: 13C-34, 13C-49, C13B-53 | F in `claims_13.md` (Round 2 corrections): Article 1 (Article 12b(5) of Regulation 2021/1173 inserted by Article 1); author of 13C-49 and 1393; the 1392 workload is inference. |
| Optional notes (297 to 396 MB; "related to the training"; "not publicly accessible"; GB200 120 kW gloss) | The Annex XI (d) quotation is replaced by a paraphrase, so the ellipsis point falls away. The 120 kW gloss is removed (critic 1). The 297 to 396 MB span and the synthetic-data qualifier are left as they are (no length to spare; neither is wrong). |

## Cuts made to stay under 7,000 (all logged in the ledger where a claim row was involved)

Llama 3 root-cause table recount (35.3%, 64.0%); node-failure-rate comparison (1.7 times); the second-hand NVIDIA and Amazon 80% to 90% claim; the Epoch 2025 or IEA sentence; the smaller EuroHPC systems and the four non-EuroHPC list entries (Eni HPC7, Alps, Isambard-AI, ISEG2); the notification-count sentence in the 10^25 section (the same is said in "What has been trained"); the H100 700 W sentence and the 576 GPU positions sentence in the energy example (the script still prints the figures); the "about eight minutes of the full cluster" clause; the repeated Article 52(2) clause in conclusion 5; the Berzelius and EuroHPC eligibility parenthesis in the Nordvik paragraph; Annex XI quotation of point (d); "MFU does not rank chips"; "Results are E1 in the sense stated above"; the Summary's "months to years on mid-range machines".

## Disputed in part

1. Critic 1 asked to say that both energy figures include scale-up switching; no ledger row supports that for either figure (C13B-41, C13B-44), so the chapter says only what the rows support: the node figure lists host CPUs, the rack figure is not itemised.
2. Critic 4 allowed either "38% to 59%" or restriction to 10,000 or more accelerators; the second was chosen, which changes the headline upper end from 56% to 55%, and Llama 3's 43% at 8,192 GPUs lies inside the range but is not at that scale.
3. The ledger records 13C-37's earlier label *expected* for the timetable; the label is reversed (see critic 7), so the dated correction states the new labels.

## Notes for the lead

- `bookengine` is at `/root/venv/bin/bookengine` (not on the default PATH in this session).
- Commits 82f4445 and 9ff75f2 (Chapter 12 sessions) swept in earlier working-tree states of Chapter 13 files; the final state of this revision is in the working tree, uncommitted by me.
