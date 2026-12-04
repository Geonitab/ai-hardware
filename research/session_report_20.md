# Session report: Chapters 20 and 21 and the Part VI introduction (*AI Hardware*, Book 17)

Date: 2026-12-04. Branch: `chapters/20-supply-chain-and-geopolitics` (from `claude/affectionate-cannon-2lx2zq`). Nothing was pushed to `main` or the integration branch; no pull request was opened.

## What was written

| File | Content | Prose words (strict, headings and captions in; tables, code, citations, Sources out) |
|---|---|---|
| `docs/20_supply_chain_and_geopolitics.md` | Chapter 20, seven propositions, counter-position, four dated tables, supply-dependency register (YAML, 7 entries) and practical guide, Nordvik and Hansa, What this means, Summary, 55 sources plus series source 15 | about 6,400 to 6,600 (ceiling 7,000) |
| `docs/21_economics.md` | Chapter 21, seven propositions, Tables 21.1 to 21.7, the codified model (33 lines), practical guide with a TKL YAML record (TKL-NR-2101, TKL-HM-2101), Nordvik and Hansa, What this means, Summary, 66 sources plus series sources 2 and 10 | about 6,150 (ceiling 7,000) |
| `docs/part_vi_decisions.md` | Part VI introduction, 511 words with the chapter list | 511 |
| `docs/images/diagram_20_supply_chain.mmd/.png`, `diagram_21_economics.mmd/.png` | Figures 20.1 and 21.1; 12 and 11 boxes; readability check passes | |
| `research/claims_20.md`, `claims_21.md` | Merged evidence ledgers: 211 rows (Chapter 20) and 222 rows (Chapter 21), with Limitation columns, Not verified and Notes for the writer | |
| `research/bibliography_20.md`, `bibliography_21.md` | Only cited sources: 55 (2001 to 2099, with gaps) and 66 (2101 to 2199, with gaps) | |
| `research/appendix_a_21.md`, `research/model_21/` | Appendix A: the long cost-per-token model, RESULTS.md (inputs, outputs, sensitivity, hand checks, ledger issues), `cost_per_token.py` (33 lines) and `full_model.py` | |
| `research/glossary_20.md`, `glossary_21.md`, `tools_20.md`, `tools_21.md`, `open_issues_20.md`, `open_issues_21.md` | Fragments of section 4 of the plan | |
| `research/critic_*`, `research/factcheck_*` | The round reports (kept as the audit trail) | |

## Rounds

Chapter 20: four critic rounds (20, 12, 10 and 5 substantive objections) and four fact-check rounds (Round 1: 11 and 9 mismatches; Round 4: 4 text mismatches, corrected), editor pass. Chapter 21: four critic rounds (24, 20, 9 and 7 substantive objections), five fact-check rounds (every changed figure of the final text was recomputed from the model), editor pass. The cost model was recomputed by the IT architect three times and re-derived by hand in each fact-check. The last critic rounds' remaining items were fixed in the text and fact-check delta; no further critic round was run on the last fix pass of Chapter 21 (three small items: the AWS lower bound, the Hansa uplift figure, Nordvik's ratio of demand). The stop rule of the rubric (d) is met on rounds; (a) is met for the text as revised but was not re-confirmed by a fresh critic on the last pass of Chapter 21.

## Checks run (research copy with the fragments merged, then restored)

`integrate_refs.py` (2 duplicate-address notes across chapters, below), `format_citations --check` 0 problems, `audit_references` 0 malformed, 0 missing anchors, `validate_diagram_readability` passes, `check_doc_numbering` passes, `bookengine test -q`: 3 failures, none in these files (stub chapters of other owners fail the minimum-length and paragraph tests; `test_latex_has_captions_lists_and_index` is an engine test that also fails at baseline). `check_mermaid_diagrams` reports `diagram_02_conclusions.png` as diverging in this environment (a renderer difference; not touched). `docs/29_references.md` is restored to the committed state.

## Unverified items and open issues

Full lists are in `research/open_issues_20.md` and `research/open_issues_21.md`. The ones that matter:

- Chapter 20: no source quantifies an effect of controls or shortages on a European buyer's delivery time, allocation or price (the chapter says so; T5 is "supported for exposure, untested for realised effect"). No European lead time for facility equipment was found (T3 open for Europe). The NVIDIA 10-Q management discussion was not read. TSMC's 20-F node tables and the ASML sole-EUV-supplier wording were not reached; the chapter does not claim them. SEC filings, TSMC investor pages and Counterpoint refused scripted access in this environment and were read through a page-reading tool; the quotes carry that limit in the claims ledger.
- Chapter 21: no primary price per accelerator or rack exists in the record (server prices are E5 estimates and assumptions); the exchange rate (1.15 USD per EUR) is illustrative, not an ECB rate; billable utilisation and renter headroom are measured nowhere in the record, so the sign of own against rent is not determined (Hansa is the worked case); State-aid treatment of EuroHPC funding was not verified; Nscale is not claimed.
- Verdicts: T0 open (not tested in Chapter 21; Chapter 20 gives only "differs by buyer in the sources"); T2 open on its disconfirmer; T3 open (accounting fact is not a test; European lead times missing); T5 supported for exposure and priced for term and region on lists, untested for realised effect.

## What the integrators and other chapters must know

1. Series cross-references: `docs/EXAMPLE_ORGANISATIONS.md` says "compute may sit outside the Union (Chapter 21)"; the dependency treatment of that arrangement is in Chapter 20 (register) and Chapter 21 prices only the colocation estate. Suggest "(Chapters 20 and 21)". No profile fact was added.
2. *AI Export Control* (Chapter 14 as read at its website) treats the EU list update as not yet in force; Delegated Regulation (EU) 2026/2288 was published on 19 November 2026. Chapter 20 dates its statement and does not contradict the earlier book.
3. The Chips Act's 20% figure is not in Regulation (EU) 2023/1781; it is in Decision (EU) 2022/2481 Article 4(1)(2)(b). Europe's "share" has four definitions that must not be mixed (Table 20.4). Chapter 1, 17 and 26 should not quote a single share without its definition.
4. NIS 2 Article 21(2)(d) says "supply chain security" and has no multi-sourcing wording; do not cite it as a dual-sourcing duty (Chapters 22, 23, 24).
5. Chapter 15 (record of generations) and Chapter 21 use different anchors: Chapter 21's model uses MLPerf Inference v5.1 and v6.1 Server rows (Table 21.2) and states which are mixed-submitter. Euro per million tokens in Chapter 15 should state its own assumptions; the Chapter 21 model is in `research/model_21/` and Appendix A and can be reused.
6. Chapter 24 and 25: the TKL record format of Chapter 21 (TKL-NR-2101, TKL-HM-2101; sequence numbers 2101 onward, chapter number 21) is the template; Chapter 25 should use TKL-NR-25SS and TKL-HM-25SS. Chapter 20's supply-dependency register is the template for the portability and exit plan.
7. Bibliography: both fragments use sparse ranges (2001 to 2099, 2101 to 2199) after dropping uncited sources; `renumber_sources --apply` will close the gaps. Two entries have the same address as entries of Chapter 20 (Chapter 21's 2167 and 2111 against Chapter 20's 2081 and 2095): the integrators' `renumber_sources` merges duplicates.
8. Hansa: Chapter 21 prices only the German colocation estate; agents and assistants in the commercial cloud inside the Union are read from the cloud lines of Table 21.5; compute outside the Union is not priced.
9. Glossary words: Chapter 20: supply-dependency register, layered concentration, CoWoS-class packaging, take-or-pay agreement, Open EU Foundry, integrated production facility. Chapter 21: billable utilisation (u), model FLOPs utilisation, break-even utilisation (u*), renter headroom (b), pay-per-use rent, capital recovery factor, accounting life and economic life, modelled gap (see `research/glossary_20.md` and `glossary_21.md`).

## Process notes

A `git stash` run by a sub-agent briefly reset `docs/21_economics.md`; the writer restored its edits from its own snapshot, the stash was dropped after the chapter was verified, and later revisions were re-checked by the fact-checkers. Sub-agents were told not to use `git stash`, `checkout` or `reset`. No sub-agent circumvented an access block; sources that refused scripted clients are marked in the ledgers.
