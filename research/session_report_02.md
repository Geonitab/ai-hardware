# Session report: Chapter 2 (Foundations) and Chapter 3 (From CPU to accelerator), Part II introduction

Date: 2026-12-04. Branch `chapters/02-foundations`, from `claude/affectionate-cannon-2lx2zq`. Chapter 3 has its own report, `research/session_report_03.md`. Nothing was merged, no pull request was opened, and `docs/29_references.md` was restored before every commit.

## What was written (Chapter 2)

- `docs/02_foundations.md`: about 6,980 words of prose by the strict count of the writer (paragraphs only), 7,743 counting list items, about 8,060 counting citation links as words. The plan's ceiling for Chapter 2 is 8,000 words. Seven numbered propositions, each with a section, evidence and a *Wrong if* clause with a metric, a sample and a tolerance.
- Diagram `docs/images/diagram_02_foundations.mmd` and `.png` (the four tests: fit, roofline, fabric, site, bounds in parallel into the lowest).
- Artefacts: a Python script (45 lines) for ridge points and two worked cases (Llama 3 8B on one H100, Llama 3 70B on H100 and MI300X), a claim card (YAML, 37 lines), TKL-NR-0201 and TKL-HM-0201 token-ledger target records (YAML, about 35 lines each). Longer versions in `research/appendix_a_02.md`.
- Evidence: `research/claims_02.md` (49 Part C rows plus Parts A and B; corrected after each fact-check), `research/bibliography_02.md` (sources 201 to 281 less 215, 232, 241 and 272, removed as uncited), `research/open_issues_02.md`.
- Fragments: `research/glossary_02.md` (38 terms), `research/tools_02.md` (6 rows), `research/appendix_a_02.md`.
- Part II introduction `docs/part_ii_silicon.md` (335 words, written last).

## Rounds

Critic: four rounds (R1 19 substantive objections, R2 12, R3 6, R4 1 narrow, applied directly). Fact-check: four rounds (11, 6, 7 and 5 mismatches, all applied). IT-architect (recomputation of every derived number, run of every code block, diagram logic, consistency with `EXAMPLE_ORGANISATIONS.md`): four rounds, no calculation error after round 1. Editor: one pass after round 3. Stop rule met: criterion (a) after the round 4 correction (the critic's own wording), (b) fact-check zero open mismatches after the last application, (c) editor pass applied, (d) four rounds.

## Checks run (bibliography fragment merged in a working copy, then restored)

`format_citations --check`: 0 problems. `audit_references`: 0 malformed, 0 missing anchors. `check_doc_numbering`, `validate_heading_capitalization`, `validate_figure_captions`, `check_mermaid_diagrams`, `validate_diagram_readability`: pass. `bookengine test -q`: 3 failures, none in my files (stub-chapter length and paragraph tests, LaTeX captions test). Outside the working copy, citations to sources 201 to 281 do not resolve until the integrators merge the fragment.

## Decisions the integrators and other chapters must know

1. **Grading rule.** The grade follows the document type of the version cited: E1 an independent measurement under a published method; E2 a standard, regulator's text or peer-reviewed paper; E3 datasheet; E4 what a vendor or builder reports about its own product (unaudited vendor-submitted benchmark results, technical reports with no peer-reviewed version found, vendor blogs); E5 estimates, derivations, definitions from white papers. Audited MLPerf results are E1; unaudited vendor-submitted ones E4; InferenceMAX throughput E1 with its limits stated (independently run, vendor-tuned recipes). Chapters 4, 14 and 15 must apply the same rule.
2. **T1 and T2 status.** Chapter 2 establishes the mechanism (decode is memory-bound at interactive batch, the binding layer is the lowest bound at an operating point) and leaves the ranking question open: the evidence shows a difference in level (peak-based bound about 25 times too high in the worked case), not in ranking. Chapters 4, 14 and 15 are asked to test whether bandwidth-plus-capacity predicts measured decode throughput better than peak FLOPS (the MI355X against B200 pair is named as the discriminating pair, conditional on the 62 versus 64 TB/s figure). Chapters 1 and 26 must not state T2 as established by Chapter 2.
3. **Binding constraint.** Defined as the layer with the lowest attainable rate at a stated operating point, found by four tests that return one comparable quantity (tokens per second per accelerator at a batch set by capacity and the TPOT target). The fabric and site tests are defined but not computed, because no source opened holds a communication time. Later chapters should use this definition and the same reading of "bound".
4. **Terms.** Peak figures are specifications (E3). The roofline uses the machine-learning term arithmetic intensity; Williams et al. call it operational intensity. MFU is not HFU (PaLM 540B 46.2 per cent with attention, 45.7 without); the highest training MFU in the sources is PaLM's, not 60 per cent.
5. **Evidence-file items to re-check by the owner of the claims file:** none outstanding in Chapter 2; the corrections of rounds 3 and 4 are applied.

## Not verified or open (full list in `research/open_issues_02.md`)

AMD MI300X and MI355X datasheets (HTTP 503; ROCm documentation corroborates, source 281; MI300X capacity unit unconfirmed, GiB sensitivity given); no H200 or other same-peak, different-bandwidth part; no measured cross-vendor decode comparison; no sustained-bandwidth figure; no measured communication time; no source on MLA, sliding-window attention, KV quantisation, prefix caching or speculative decoding (the chapter says its arithmetic covers multi-head and grouped-query attention only); W4 and W5 limits are the book's classification; no fleet utilisation figure; SemiAnalysis article paywalled; ISO/IEC 30134-2 not consulted.

## Facts that conflict with another chapter's brief or the canon

- WRITING_PLAN 2.1 (Chapter 2) suggests MFU of 30 to 60 per cent; the sources give training MFU of 21.3 to 46.2 per cent (PaLM 540B highest) and decode MFU of 8 to 37 per cent (PaLM, Pope et al., Table 2 and 3). The chapter follows the sources.
- WRITING_PLAN 2.1 (Chapter 2) lists "Interactive" as an MLPerf scenario; the rules define Server/Interactive as one table row, with a stricter latency tier for LLM benchmarks (the book's reading, labelled).
- MLPerf Inference now has three divisions (Closed, Network, Open); Training has two.

## Glossary words wanted

All in `research/glossary_02.md`. Principal: binding constraint, token ledger, ridge point, arithmetic intensity, prefill, decode, KV cache, MFU, TTFT, TPOT, evidence grades E1 to E5, claim card, falsifier.

## Suggested additions to shared files (not edited by this session)

- `docs/EXAMPLE_ORGANISATIONS.md`: the "Where each fact appears" table does not list Chapters 2 and 3 (illustrative TKL-NR-0201 and TKL-HM-0201 in Chapter 2: Nordvik's citizen assistant on a regional cloud; Hansa's claims agents on the commercial cloud inside the Union); no new organisational fact was introduced.
- `docs/29_references.md`: sources 201 to 281 and 301 to 399 (fragments `research/bibliography_02.md`, `bibliography_03.md`) are to be integrated.
