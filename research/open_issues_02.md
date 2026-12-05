# Open issues, Chapter 2 (2026-12-04)

Items that could not be verified or decided for `docs/02_foundations.md`. None is stated in the chapter at a higher grade than its source supports.

## Not re-opened or not verifiable
- **AMD Instinct MI300X and MI355X datasheets (sources 266 and 267).** The datasheet PDFs and AMD product pages returned HTTP 503 or an empty reply at fact-check. AMD's ROCm documentation (MI300 and MI350 series microarchitecture pages) corroborates BF16, FP8 and bandwidth values to the precision it prints; the exact 2,516.6 TFLOP/s of the MI355X, the document number, and the 750 W and 1,400 W board powers rest on the datasheets as recorded in the claims file.
- **Published versions of Pope et al. (MLSys 2023) and PaLM (JMLR 24(240), 2023).** Opened and checked at the figures quoted (round 3 fact-check); the bibliography entries should name the venues.
- **Llama 3.** No peer-reviewed version found; the chapter grades the technical report E4.
- **SemiAnalysis InferenceMAX article (source 242).** Paywalled; only the excerpt was read. TCO method not checked.
- **Mixtral, DeepSeek-V3, DistServe, Splitwise, Vaswani, vLLM, FlashAttention, Kaplan, Hoffmann, Shazeer and GQA quotes.** Carried from round 1; not re-opened in round 2.
- **Review-committee composition of MLPerf.** Taken from the submission rules (source 236); compliance tests are not described in any source opened and are not mentioned in the chapter.
- **Patterson et al. (2021) and Luccioni et al. (2024).** Peer-review status of the versions cited not re-checked; Patterson graded E5 as the authors' estimate.

## Gaps in the evidence
- No H200 (or other same-peak, different-bandwidth) specification, so no pair that would discriminate bandwidth from peak ranking; no measured H100, MI300X or B200 decode comparison; sustained bandwidth as a fraction of the datasheet figure is absent.
- No AMD-originated vendor claim and no AMD reply to NVIDIA's 2023 post (could not be opened).
- No measured communication time or per-collective latency for the cases in any source opened (NVLink 1.8 TB/s for the HGX B200 is a specification); the fabric test is defined and not computed.
- No source row on Multi-head Latent Attention, sliding-window attention, KV quantisation, prefix caching, offload, speculative decoding, or the bytes per step of mixture-of-experts layers; the chapter states these are outside its evidence.
- W4 and W5 limits and units are the book's classification, not evidenced.
- Fleet (production) utilisation is absent; all utilisation sources are builders' best-tuned runs.
- AI Act Article 51 compute threshold and energy reporting: left to Chapters 13 and 22.

## Decisions for the integrators
- MLPerf grading rule (audited E1, unaudited submission E4, rules E2) and InferenceMAX throughput E1 (limits stated) must be applied alike in Chapters 4, 14 and 15.
- Claims-file rows needing correction by their owner: C2-B34 (InferenceMAX limits), C2-C23 (Patterson boundary and grade), C2-B18 (review committee, source 236), C2-C09 (GB200 wording).
- Sources 201 to 280 must be merged into `docs/29_references.md`; labels and author fields via `format_citations --fix`.
- The H100 and MI300X examples assume HBM fully usable and no fabric time; Chapter 4 should replace them with measured or vendor-reported serving results.

- MI300X capacity unit: ROCm prints 192 GiB, the datasheet unit is not confirmed; the chapter gives the sensitivity (24 sequences, about 622 tokens/s).
- ISO/IEC 30134-2 (source 272 removed from the bibliography) is named without a citation and was not consulted.
- Decode bounds assume HBM fully usable and no fabric time; the TPOT target of 50 ms is the book's assumption.

## Consolidation (fix/A)
- F7: TKL-NR-0201 kept as an illustrative record, superseded for the worked case by TKL-NR-2501 (Chapter 25); usage mode Mode 1 Conversational assistants added to the record.
- F8: the text now says TKL-HM-0201 (cloud claims agents, 7,500 output tokens a claim) is not the estate workload of Chapter 21 (200,000 output tokens a claim); euro per claim is not comparable between them.
- F13: MFU range attributed to the PaLM table and the Llama 3 report; Chapter 13's higher values (38 to 56 per cent) pointed to.
- L1: wall, facility meter and grid meter boundaries stated as nested. L2: filings E2, preprints E4 until peer review, in the grade table. L4: sentence that each chapter defines its sense of utilisation.
- Length: prose (excluding tables, code and sources) trimmed from about 8,080 plus additions to about 8,100 by my count; the ceiling of 8,000 is missed by roughly 100 words, because the definitions kept intact are most of the chapter. Not re-verified in this round: the primary sources listed above (no web re-opening done; law is not cited in this chapter).
- Re-verification (fix/A, second pass): re-opened and matched to the text: PaLM Table 3 and 46.2/45.7/57.8 (arXiv 2204.02311); Llama 3 Table 4, 430/400/380 TFLOPs, 43/41/38 per cent; Pope et al. Table 2 (43, 14, 76, 33 per cent), the 33 against 46 per cent FasterTransformer text and the "typically much" lower decode MFU sentence; Splitwise abstract; DistServe 7.4x and 12.6x; Kaplan eq. 2.2 and C = 6N; NVIDIA H100 page (1,979 with sparsity, 80 GB, 3.35 TB/s, 700 W); MLPerf Inference v6.1 post (5.7x, 16 September 2026, Endpoints quote). Not re-opened: AMD MI300X and MI355X pages (HTTP 503), B200 datasheet, InferenceMAX article (paywalled). No mismatch found. Prose now about 8,000 words by the book's count.
- check_mermaid_diagrams reports a divergence only for diagram_05 (not this chapter); Chapter 2's diagram passes.
