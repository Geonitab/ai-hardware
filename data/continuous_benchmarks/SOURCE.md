# Continuous benchmarks and energy measurement: dataset sources (Chapter 15, part B)

Source numbers: the `source_id` values are the canonical numbers of `docs/29_references.md`. The researchers' provisional keys were converted on 2026-12-06 by matching each source's address (key to address from `research/claims_15.md` and `research/bibliography_15.md`; table in `research/final_report_G6.md`). `unlisted:<address>` marks a source that is in no bibliography entry yet: the ML.ENERGY Benchmark paper (arXiv 2505.06371, rows ML.ENERGY 2025) and Jegham et al., the "How Hungry is AI?" paper (arXiv 2505.09598). The chapter does not cite either, and the ledger did not record their authors or full titles, so no bibliography entry was written.

Retrieved 2026-12-04. Columns: source_id,benchmark,model,hardware,precision,isl,osl,metric,value,unit,boundary,grade,notes. Empty cell = not stated on the page read. Values marked "~" or "approx." are approximate as printed in the source. Page text was read through a fetch tool that summarises pages; the quoted sentences in `research/claims_15_B.md` were returned verbatim by that tool, other values are as extracted and should be re-checked against the page by the fact-check round.

| Rows | Source | Grade | Place in source |
|---|---|---|---|
| InferenceMAX GPT-OSS 120B MI300X 750,000 and MI355X 2,550,000 tokens/s/MW at 90 tok/s/user | 36 | E1 (vendors supplied hardware and configs) | Results section on tokens per all-in provisioned MW, reasoning workload |
| InferenceMAX H100 900,000 and B200 2.8M tokens/s/MW | 36 | E1 | Sentence "an H100 can process 900,000 token/s per MW while a B200 can process 2.8M token/s per MW" |
| InferenceMAX ratios (8x, 4x, 20%), TCO share <20% | 36 | E1 / E5 for TCO model | Results and TCO discussion |
| AA-SLT 3-minute phases, 1,000/1,000 tokens | 39 (the AA methodology page; the System Load Test page itself is a sub-page) | E1 | Methodology page, phases and workload |
| AA-AgentPerf mean input 27K tokens; hardware list | 788, 789, 833 | E1 | Launch article workload paragraph; methodology page workload |
| ML.ENERGY 2026 Qwen 3 32B on B200 (Table 1), Qwen 3 235B FP8 4xB200 ~0.4 J/token | 795 | E2 | Table 1, Section 3.1 |
| ML.ENERGY 2025 energy per generation (H100, GPQA) | unlisted:arxiv.org/abs/2505.06371 | E2 | Table 1 (unit not stated in the table as extracted) |
| Samsi 3-4 J per output token | 796 | E1 | Section "Energy per Decoded Token: LLaMA 65B" |
| Luccioni text generation 0.047, image generation 2.907 kWh per 1,000 inferences | 52 | E2 | Table 2 (means) |
| Jegham per-query Wh by scenario | unlisted:arxiv.org/abs/2505.09598 | E5 | Table 4 (means); GPT-4o short is 0.423 in Table 4 and 0.42 in Sections 5.3 and 6.1 |
| Epoch 0.3 Wh | 51 | E5 | Summary and assumptions |
| Google 0.24 Wh, 0.10 Wh, 0.14 Wh | 50 | E4 | Table 1 and Table 2, Section 4.1 (read from the PDF text) |
| Mistral 1.14 gCO2e, 45 mL | 715 | E4 | Impacts per 400-token response |
