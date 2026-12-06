# Revision log, Chapter 6, round 1 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md`. Prose about 6,900 words by a rough count that includes headings, captions and the research box (tables, code and citations excluded); the plan ceiling is 7,000. Checks were run in a throwaway copy (`scratchpad/ch6copy`), `integrate_refs.py` applied there only; `docs/29_references.md` in the real tree is unchanged. Results: `format_citations --check` 0 problems; `check_doc_numbering` passed; `check_mermaid_diagrams` passed after rendering (diagram 06 PNG copied back to the real tree; the copy also re-rendered diagrams 01 and 02, which were not copied); `validate_diagram_readability` passed; `bookengine test -q`: 262 passed, 3 failed, none in Chapter 6 (stub chapters 2 to 25 fail minimum length and paragraphs; `test_latex_has_captions_lists_and_index` is an engine unit test on its own fixture). YAML artefact (22 lines) parses and the derived values recompute; the Appendix A fragment parses and compiles.

Table numbers changed: 6.1 ceilings (new), 6.2 capacity, 6.3 Artificial Analysis, 6.4 dated record, 6.5 commercial record.

## Critic objections

1. Resolved. Proposition 7 downgraded to an "Open question" (sub-section heading, list at top). Both premises stated (four-wafer count is a 2026 analyst statement against a 2024 speed; 450 is not stated to be a limit-point speed); operating-point reading added as rival; SemiAnalysis pipeline-sharding text used (F08, F33). Summary and Answer in brief restated.
2. Resolved. Bound stated for non-speculative dense single-stream decoding, with MoE, speculative and batching exceptions and a pointer to Chapter 14; SN40L check added (35.6 to 39.5 against 114, 2.9 to 3.2 times).
3. Resolved. SambaNova 114 removed from SRAM evidence; stated as HBM-tier (8.7 GB SRAM against 1,100 GB HBM) and listed in Table 6.4 with that limitation.
4. Resolved. Table 6.1 gives 2, 4 and 8 H100 at 16 bits (47.9, 95.7, 191.4); 450 is 2.4 to 4.7 times those ceilings; 330 to 1,300 re-stated as report-against-specification gap. H100 attribution closed against the live page (F30); the SXM PDF still not obtained (open issue 15).
5. Resolved. Finding restated (one provider, 3.7 times over Groq and SambaNova, 4.7 to 36.6 over the other eleven); Groq and SambaNova closeness to Azure and Baseten; time to first answer token read; confounders named; "shows it" and "fastest provider" removed.
6. Resolved. Research question reworded; Answer in brief says the first half (like-for-like tokens per second per user) is not answered.
7. Resolved. Cerebras named as the strongest commercial case and answered (backlog contracted, one customer's 750 MW, delivery unknown); Tenstorrent removed from the hybrid list and from SRAM-first; commercial evidence stated as pointing both ways.
8. Resolved. Table 6.2 split into SRAM-resident designs and tiered designs with the tier that holds the weights; SRAM-only counts for SN40L and Galaxy dropped; design-intent claim removed for Tenstorrent and d-Matrix.
9. Resolved. SRAM scaling moved to "unsettled" (Proposition 2); dropped from the counter-position reasons (now three).
10. Resolved. "Pivoted" deleted; both readings of the financing rows given; absence of a baseline stated.
11. Resolved. Graphcore (UK) named as the European SRAM-first case, status unknown; search scope stated (Jülich, BSC, CSC, Swedish centres, Openchip not searched); SambaNova Europe not examined.
12. Resolved. "Binding constraint" defined once in the Chapter 2 sense; capacity treated as a limit on size and cost; compiler not called a layer ("fabric or software"); figure boxes relabelled and caption says the sequence is the book's reading; T0 conclusion moved to the Summary.
13. Resolved. Summary: T1 "supported by argument, open on evidence", missing observation named (batch sweep for one model on one system).
14. Resolved. Artefact id HWD-NR-0602; target 20 (TKL-NR-0601); derived margins added; text says 2.4 and 1.8 times (thin for upper bounds) and more than four orders for SRAM.
15. Resolved. Forward statements labelled *expected* with basis: SN50, CS-4, Etched, 700 MW, OpenAI roll-out, AMD last deliveries, Microsoft retirement, Groq 2027, Axelera; Summary lists them.
16. Resolved. Register test regraded E5 and moved to "Press tests"; ledger 6C-09 regraded.
17. Resolved. Claim restricted to press submitter lists of three rounds; "no audited comparison exists" replaced by "found none there"; results tables, Open division and Edge, Mobile, Tiny stated as unchecked.
18. Resolved. Sub-heading retitled; per-watt parity stated; V80 described as compute and networking card with no AI figure; strongest FPGA case and answer added.
19. Resolved by stating the selection rule and listing the six omitted times (ratios unchanged).
20. Resolved. Rule for filings stated in the Table 6.5 caption; Cerebras results release now E4; Intel 8-K E2.
21. Resolved in part. d-Matrix, LPX, SN50 and CS-4 facts now appear once (Table 6.4); duplicate rows removed from Table 6.5; Groq licence prose shortened.
22. Resolved. SiPearl, VSORA, NanoXplore, FuriosaAI, Alveo UL3524, IPO price, defect-yield and Apache-licence sentences removed; sources 603, 645, 651, 652, 671, 672, 690, 694 dropped from Sources.
23. Resolved. "newest SRAM design" replaced by chip counts; "fastest provider" removed.
24. Resolved. "decides" replaced by "determines" or "settles"; "They accept" removed.
25. Resolved. Exit condition stated as this book's.
26. Resolved. Summariser limitation deleted from the Graphcore row (F73); H100 re-checked.
27. Resolved. "at the stated unit count" added to the rule.
28. Resolved. Column headed "(the book's reading)".
29. Resolved. Open question has its own heading.
30. Resolved. Clause under Table 6.4 and "announced" markers; Groq row notes the 2020 and 2022 papers.
31. Resolved. Figure redrawn (open question and capacity branches, book's reading box) and caption states it.

## Fact-check rows (non-MATCH, and notes on MATCH rows)

- F06 UNVERIFIABLE (602 year): text keeps "Lie, 2025" for citation format; year basis recorded in open issue 23.
- F08, F33 MISMATCH: reworded with SemiAnalysis pipeline sharding, per-hop latency, KV cache (E5).
- F29 UNVERIFIABLE: "per user" asserted only for NVIDIA's 3,431; Cerebras and SambaNova described as not stating batch or concurrency; Table 6.4 limitation says "per user not stated".
- F32 NO LEDGER ROW: ledger rows 6X-01 to 6X-11 added.
- F34 MISMATCH: "a 288 GB package holds about 6.5 times as much".
- F35 MISMATCH: exact quote "it's been particularly difficult to shrink SRAM"; density used without baseline.
- F51 MISMATCH: date label fixed in text, caption and Table 6.4 (captured 2026-12-04; 5-day averages; cache panel 26 November).
- F64 MISMATCH: AMD and Intel stated as submitters with GPU and CPU systems, no FPGA submission named.
- F67, F82 MISMATCH: 41 per cent on four cards (QuietBox); 8B about half on one card.
- F75 MISMATCH: "to select customers".
- F86: summariser caveat removed (also F73).
- F93 UNVERIFIABLE: month dropped ("in 2025"); IPO price removed.
- F96: Groq raise hedged (USD 650 million in June; USD 350 million Series A subject to closing conditions).
- F109 MISMATCH: d-Matrix/Gimlet rewritten as given (draft step of speculative decoding, measured and modelled data, about 25 s to about 2 s, vendor-cited, E4); Gimlet article not in bibliography (open issue 21); ledger 6C-14 rewritten.
- F124 MISMATCH: "procurement contract within a co-funded total budget of EUR 290 million".
- F126 UNVERIFIABLE: "double the capacity of two CS-2" removed; ledger 6E-22 fixed.
- F127 MISMATCH: EPCC/LRZ wording replaced as given.
- F139 NO LEDGER ROW: SambaNova European capacity stated as not examined.
- F142 UNVERIFIABLE (source 2, usage modes): not checked in this round; the series volume is not in the bibliography fragment.
- F12 optional inconsistency (40 against 38.4 PB/s) added to the LPX row; F14 DOI not added (bibliography unchanged); F18 5.76 GB note moot (Galaxy SRAM row dropped); F24 686 called a preprint; F63 "one an individual" added; F102 "net of warrant amortisation" added; F140 "Groq's inference technology".
- Other rows MATCH and unchanged in substance. Ledger rows 6A-10, 6E-22, 6C-09, 6C-14 corrected as listed.

## Not done or left open

- Gimlet article and SambaNova European items not added to the bibliography; 686 and 656 optional notes not applied; Nordvik and Hansa facts untouched against EXAMPLE_ORGANISATIONS beyond ids. No Mermaid change copied for diagrams 01 and 02.
