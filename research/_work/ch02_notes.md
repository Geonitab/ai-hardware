# Notes for the critic: Chapter 2 draft (2026-12-04)

Draft: docs/02_foundations.md. Diagram source: docs/images/diagram_02_foundations.mmd (no PNG written: not permitted by the brief; render with check_mermaid_diagrams --write-missing). `bookengine` was not installed in this session, so no engine check was run; YAML blocks parse (PyYAML), Python block compiles and was run. docs/images/diagram_02_conclusions.* is a template leftover, not touched.

Citations were written as placeholders and expanded from bibliography_02.md and docs/29_references.md by a script; table-cell citations are not wrapped in a second pair of parentheses. Run format_citations --fix. Sources list is generated from the bibliography (ISO/IEC 30134-2 entry hand-set, em-dash in title replaced by commas).

## Ledger rows used, per section
- Opening, argument: C2-A11, A20, A42, C2-C13 (summarised).
- Counting: A10, A11, A12, A13, A14, A15, A18; derived attention share (PaLM term on Llama 405B config, A23) and 3D = 46.8e12 are the book's E5.
- Roofline: A01, A02, A03, A38, A39, A36, C01 to C13, C40 (b*), C02 reading rule, C05 (62 TB/s), C09 (GB200 11%).
- Transformer in service: A06, A16, A07, A08, A09, A22 to A26, A35, A31 to A34, A28 to A30, A26 (vLLM 65/30%).
- Worked example: C03, C08, C11, C12, A24, A09 (derived 4.78 ms, 209 tok/s, break-even batch 11.97).
- Utilisation: A17 to A21, A40, A41, A42 to A46, A45.
- Binding constraint, W table: A42, A45, A44, B33 (tokens per MW), B13/B14 (latency tiers).
- Token ledger: B31, C25/C26 (boundaries), C38 to C41, C28 to C34, C35 to C37, C14 to C24, C27, C42.
- Evidence grades: WRITING_PLAN 0.1 definitions verbatim in substance; examples from A45, B33 to B37.
- Benchmarks: B01 to B32 (B05 three divisions, B13 inference), B23 to B30, B33 to B40.
- Counter-position: A40, A42, A45, A46, A47, C13 and derived ratios 1.32/1.58, 2.27/2.39.
- Usage modes: C43 (names only; rows are the book's reasoning).
- Orgs: EXAMPLE_ORGANISATIONS.md only; no new organisational fact added; all TKL values are assumptions.

## Gaps (not in ledger, left out)
- Swedish tokenisation premium: C2-C30 says the cell is unconfirmed; not quoted. Chapter names German, French, Italian, Romanian, Bulgarian only.
- AI Act Article 51 compute threshold: not in ledger; pointer to Chapter 22 only.
- W4 and W5 limits: no ledger evidence; the table marks them "classification by the book, not evidenced".
- No independent decode utilisation for 70B+ models or non-NVIDIA hardware (stated in text).
- MLPerf grade rule (audited E1, unaudited vendor-submitted E4) is my reading of WRITING_PLAN 0.1; Chapters 4 and 15 must grade the same way. Please confirm.

## Ledger rows I doubt or handled with care
- C2-B25 (Rubin Preview, MI350P Available): ledger says near-exact quote only; text states it as "the release lists".
- C2-C38 (AIPerf numbers): relayed by a fetch summary, not re-read; 0.6B model, E4.
- C2-B13 (Interactive): the book's inference; labelled so.
- C2-C05 vs C06: 62 vs 64 TB/s; text uses 64 and states the 62 alternative (ridge 281 vs 290).
- C2-C25 grades the Green Grid paper E5; used as the PUE definition, with ISO/IEC 30134-2:2026 cited for existence only.
- C2-A42: Pope Table 2 configurations (int8 low-latency, bf16 high-throughput) stated; decode 14% is batch 64.
- Anthropic price list (C2-C35): product names and prices as in ledger, as of 2026-12-04; the 9.7x thinking ratio assumes the other 36 output tokens are visible answer (my assumption, flagged in text).
- "2.2 J per output token" (Epoch) and "151 J per inference" (Luccioni) are the book's divisions; Luccioni conversion appears only in the table.
- Hansa TKL: "wall x PUE" for the meter boundary is an assumption.

# Revision round 1 (2026-12-04)

Rewrote the chapter against critic_02_r1, factcheck_02_r1, itarch_02_r1 and the coordinator's decisions. Prose about 7,000 words (strict count), about 8,200 including lists and headings. Diagram redrawn (flowchart TD, 11 boxes); PNG not rendered. Source 215 (Horowitz) is no longer cited; the Sources list is regenerated from the bibliography.

## Remaining ledger and evidence gaps
- C2-B34 (InferenceMAX limits) over-reads multi-node and disaggregated coverage; the chapter uses the fact-check wording ("wide expert parallelism with disaggregated prefill covered only for NVIDIA's rack-scale DeepSeek-R1 runs, not yet on multi-node 8-way systems"). Ledger row still to be corrected by its owner.
- C2-C23 (Patterson) boundary wording says "measured"; the chapter says "the authors' estimate from reported processor power and PUE and an assumed system size" (numbers from the fact-check not printed). Ledger row to be corrected.
- C2-C38 (AIPerf): numbers dropped; qualitative only (fact-check re-read shows the figures cannot be reconciled with per-GPU arithmetic).
- AMD MI300X and MI355X figures (sources 266, 267): fact-check could not re-open the datasheets; the text says "as recorded in the ledger from the AMD datasheets".
- No H200 specification in the ledger: the proxy example pairs H100 and MI300X and says so; a same-generation pairing is left to Chapter 4.
- No measured H100 against MI300X (or B200) decode comparison in the ledger (InferenceMAX/X data not read); T2 is stated as mechanism supported, ranking open, with the falsifier.
- No AMD-originated vendor claim in the ledger and AMD's reply to NVIDIA's 2023 post could not be opened; the dispute example is stated as one-sided.
- MLPerf compliance tests and the composition of the review committee are not in the ledger; the text says confidential review among submitters exists and was not verified in composition. The "numerics column" question (critic 10) is not asserted either way.
- Latent attention, sliding window, KV quantisation, prefix caching, offload, speculative decoding: not quantified by any ledger row; the text states the arithmetic covers multi-head and grouped-query attention only.
- W4 and W5 limits and units: the book's classification, no ledger evidence. W1 fabric limit: not evidenced here.
- Fleet (production) utilisation: not in the ledger; stated as outside the evidence.
- Petrov Swedish cells (1.58 for cl100k_base, 1.95 for GPT-2/RoBERTa) used on the strength of the fact-check; C2-C30 itself still says "confirm".

## Items for the integrator
- Grading rule for MLPerf (audited E1, unaudited vendor submission E4, rules E2) must be shared by Chapters 4, 14 and 15.
- Citation labels in table cells are not wrapped in parentheses; run format_citations --fix and correct the author fields of sources 247, 248, 261 to 265 and 277.
- Sources 201 to 280 must be merged into docs/29_references.md (research/integrate_refs.py) before links resolve.

# Revision round 2 (2026-12-04)
Applied critic_02_r2 (S1 to S12, C1 to C5), factcheck_02_r2 (1 to 6) and itarch_02_r2 (D-1, D-2, W-1, W-2). Strict prose about 7,000 words. Row identifiers and the evidence-file sense of "ledger" removed from the text. open_issues_02.md written. Diagram redrawn (D-1: fit failure goes to the roofline with the batch capped; D-2: fabric only if several chips); PNG not rendered. Python block 42 lines; YAML blocks 37, 35 and 38 lines, all parse.

# Revision round 3 (2026-12-04)
Applied critic_02_r3 (N1 to N6, C1 to C4), factcheck_02_r3 (1 to 6) and itarch_02_r3 (E-1 to E-4, R-1, R-2, D-4, D-5). TPOT target of 50 ms added to both cases and to the code (batch = min of fit batch and TPOT batch; capacity sets the batch in all cases). Fabric observable has a latency term. Grading rule restated once (type of version cited). Pope and PaLM E2 (published versions checked by the coordinator's source check); Llama 3, Mixtral, DeepSeek-V3 E4. Source 272 was removed from the bibliography, so the chapter names ISO/IEC 30134-2 without a citation and says it was not consulted. Diagram: parallel bounds into "lowest of the bounds", 9 boxes. Python 45 lines; YAML blocks 37, 35, 36 lines, all parse.

# Final small revision (factcheck_02_r4, critic_02_r4)
Applied directly to docs/02_foundations.md (the file had been edited by the editor pass, so the earlier source script was not used). Added Published-as lines to Sources 4 and 9; source 281 (ROCm) cited in the AMD reading rule and Case 2 and added to the Sources list after the AMD datasheets (entries renumbered); MI355X capacity GiB sensitivity (about 309 GB); the MI355X/B200 tie stated once with its condition (64 TB/s division against the 62 TB/s summary, MI355X leads by about 3 per cent); bandwidth bound called a ceiling; site-test row assumes constant joules per token; step 1 reads "peer-reviewed paper E2"; the tie-break rule was skipped because Luccioni is E2 although it meets the E1 definition. Rows C2-C44 to C2-C49 appended to claims_02.md Part C.
