# Session report: Chapters 14 and 15 (*AI Hardware*, Book 17)

Branch `chapters/14-inference-hardware`, date 2026-12-04. One session owned both chapters; this report covers both (`research/session_report_15.md` points here).

## What was written

- `docs/14_inference_hardware.md`: eight propositions, architecture-by-workload table with grades, worked KV-cache and batch-1-against-batch-N examples, latency tiers, counter-position ("inference is commodity capacity"), Europe section, practical guide with a parsed YAML profile (HWD-NR-1401), usage modes, Nordvik and Hansa, Summary, Sources (63 sources, 1401 to 1463). Diagram `docs/images/diagram_14_inference_serving.{mmd,png}`.
- `docs/15_generations_of_tokens.md`: seven propositions, dated record tables, audited MLPerf series (E1) with rule-change caveats, vendor-reported claims set beside what differs in each baseline, boundary table for joules per token, derived euro per million tokens (YAML and Python, under 60 lines each, long version in `research/appendix_a_15.md`), separate list-price series, rebound section, Summary, Sources (98 sources, 1501 to 1598). Four charts (`charts/*.vl.json`, `data/*/tidy.csv`, `SOURCE.md`), cost model `charts/cost_model_15.{py,yaml}`, diagram `diagram_15_token_ledger`.
- Fragments: bibliography, claims ledger (146 and 246 rows), glossary, tools, open issues; Appendix A for Chapter 15.

## Rounds

Both chapters: research (8 researcher agents), draft, then three full rounds of critic, fact-check and revision, and an editor pass. Chapter 15 also had an independent arithmetic validation. Final critic round: no substantive objection open for Chapter 14 after its final edits; for Chapter 15 one uncited claim was cited and four cosmetic items applied after round 3. Reports: `critic_*`, `factcheck_*`, `editor_*`, `validation_15_r1.md`.

## Length

Prose by the writers' count: Chapter 14 about 6,990 words, Chapter 15 about 7,995. My stricter count (headings, answer box, captions and list items included, tables, code and Sources excluded): Chapter 14 7,457, Chapter 15 8,080. Both are at or slightly over the ceilings by that count. The integrators may trim.

## Checks (bibliography fragments merged in a working copy, `29_references.md` restored)

`format_citations --check` 0 problems; `audit_references` 0 malformed citations and 0 missing anchors; `check_charts` and `validate_diagram_readability` pass; `check_doc_numbering` passes; YAML parses and the Python runs. `bookengine test` shows 4 failures, none in these chapters' content: the stubs of other chapters (`test_clarity`), the Figure 1.1 and 2.1 captions and the author photo (`test_figures`), and a Pandoc filter test. `check_mermaid_diagrams` diverges for the Chapter 1 and 2 diagrams only.

## Unverified items and gaps (details in `open_issues_14.md`, `open_issues_15.md`)

- AMD MI300X, MI355X and MI400 primary pages returned HTTP 503: no AMD bandwidth or ship-date claims are made.
- No independent measurement of Cerebras or Groq was found; Rubin CPX is announced-only and may be withdrawn (press, unconfirmed); Groq 3 LPX has no GA date.
- No public-service latency requirement was found; the MLPerf TTFT and TPOT limits are benchmark rules only.
- TPUs have no LLM result in audited MLPerf Inference; the TPU rows are specifications or vendor claims.
- No source decomposes the generational gain into silicon, memory, precision, interconnect, software and batching; Chapter 15 says so and gives none.
- Many provider-page quotes were summaries and have been re-opened where possible; the Lenovo raw wall-power figure and a Google blog quote of 6 November 2025 were not re-read in the last round. The IEA 2026 slides were blocked (HTTP 403).
- The euro conversion uses the ECB reference rate 1.0801 USD per EUR (2026-12-04); every euro figure scales with it.
- Mooncake's paper prints "ratio approximately 720" next to 8,590 / 182, which is about 47; Chapter 14 states only the averages.

## For the integrators and other chapters

- Duplicate addresses across the two fragments (about nine, for example 1544 and 1462, 1598 and 1437): `renumber_sources --apply` will merge them. Chapter 14 uses 1401 to 1463, Chapter 15 1501 to 1598.
- Chapter 14 uses the tier names Live, Completion and Deadline; `docs/BOOK_BLUEPRINT.md` (not edited) may want them.
- Facts other chapters should match: Ironwood general availability 2026-03-31 (Cloud TPU release notes); MLPerf Inference v6.1 published 2026-09-16 and MLCommons says MLPerf Endpoints will replace it for the data centre; Eurostat nrg_pc_205 band IG S1 2026: Sweden 0.0881, Germany 0.1267 (provisional), EU-27 0.1128 EUR/kWh.
- The Chapter 14 YAML record HWD-NR-1401 follows the identifier scheme of the plan (chapter number 14 is not the 01 in NNSS; the integrators may renumber to HWD-NR-1401 as the sequence for Chapter 14).

## Glossary words

See `research/glossary_14.md` and `research/glossary_15.md`.
