# Session report, Chapter 24 (Choosing hardware: from workload to architecture)

Branch `chapters/24-choosing-hardware`, from the integration branch `claude/affectionate-cannon-2lx2zq`. Date 2026-12-05.

## What was written

- `docs/24_choosing_hardware.md`: the decision method as six steps (demand profile, ledger targets, fit screens S1 to S6, sourcing form then site and power, portability test and exit conditions, review point), seven propositions, a worked example of the capacity and tier screens (reusing Table 14.2 of Chapter 14), a generic illustrative AI Decision Record (yaml, no organisation id, placeholder `AIDR-NNNN`), a practical guide, a scoring model with its weaknesses and a robustness check (python), a table of documented hazards, the counter-position (false precision) and the book's labelled conclusions. Prose about 6,950 words by the reviewers' method (about 7,270 if headings, the research box, the argument list and the figure caption are counted); code, tables and Sources excluded. Ceiling 7,000: no margin.
- `docs/images/diagram_24_choosing_hardware.mmd` and `.png` (10 boxes, GEON classes; renders with mmdc).
- `research/claims_24.md` (41 rows; update row numbers if the chapter changes; chapter-file line pointers, because the chapter restates figures verified in the ledgers of Chapters 2 to 23), `bibliography_24.md` (no new source; 2401 to 2499 unused), `appendix_a_24.md`, `tools_24.md`, `glossary_24.md`, `open_issues_24.md`, `_work24/score_model.py`.

## Method of work

Five reader agents digested Chapters 2, 4 to 8, 12, 14 to 21, 23 (and the Sources-free parts of 16, 20, 22), I drafted from the digests and re-read each restated figure in its chapter, then reviewed in three rounds: round 1 critic and fact-check (27 substantive and 27 fact-check items), round 2 critic and fact-check (17 and 24 new items), round 3 combined review (3 substantive and 6 small items, all applied; the reviewer judged that no substantive objection remains after them). Each round was applied to the chapter, the ledger and the artefacts. A fourth check of the final text by a reviewer was not run; the last edits were swaps of the round 3 items.

## Not done or not verified (see `research/open_issues_24.md`)

- `bookengine` could not be installed (pip failed to clone the engine), so `bookengine test`, `audit_references`, `format_citations`, `check_mermaid_diagrams`, `validate_diagram_readability`, `check_doc_numbering` and `fetch_eu_law` were not run. Substituted: label checks against the bibliography fragments, yaml and python execution, mmdc rendering, em-dash and word-count checks. The integrators must run the standard checks and `format_citations --fix`.
- Law: restated from Chapters 12, 20, 22 and 23; reviewer agents opened Data Act Article 25, DORA Article 28(8), Directive 2014/24/EU Articles 42, 67, 68, CRA Articles 69 and 71 and the Svenska kraftnät notice from primary pages. EED Article 12 and CRA Article 13 and Annex I were not re-opened. The Swedish procurement act is unverified (as in Chapters 12 and 20).
- No `research/session_report_*.md` of other sessions existed on the branch; the brief's instruction to read them could not be followed.
- No search of decision-analysis or architecture-decision-record outcome literature was made; the chapter says only that no source in the book's bibliography compares buyers with and without such a method.

## For other chapters and the integrators

1. **Nordvik ledger targets.** TKL-NR-0201, 0501, 0601, 0701, 0901, 1001, 1101, 1201, 1501 (and 2101 in Chapter 21) are opened for overlapping workloads with different values (Chapter 2: TTFT 2,000 ms, TPOT 80 ms; Chapter 12: 1,500 ms and 50 ms); TKL-NR-1201 is cited by Chapter 12 and defined nowhere. Chapter 25 must consolidate to one HWD and one TKL per organisation and workload; Chapter 24 states the rule and does not choose.
2. **Nordvik site.** Chapters 12, 16, 20 and 23 say no data centre; Chapter 16 (SRD-NR-1601) and Chapter 22 (DCDR-NR-22-01) assume a build option; Chapter 20 says it buys capacity in 2027. Chapter 24 treats the site as an option evaluated, not assumed. Chapter 25 sets the heat-network distance and temperature.
3. **Chapter 18 line 228** says chips are replaced in quarters; Chapter 17 (lines 143, 286) says no source supports that. Chapter 24 follows Chapter 17.
4. **Chapter 17** prints 4.4 and 4.5 for the lower end of the transmission path (lines 56, 286); Chapter 14 prints 0.71 and 0.85 as the upper end of the Interactive/Offline ratio (lines 164, 172); Svk national peak differs between Chapters 17 and 18.
5. **Cost models.** Chapters 15 and 21 use different exchange rate, life, server price and electricity band; Chapter 24 reuses neither's euro figure. Chapter 21's "five utilisation numbers" names four.
6. **AIDR.** The hardware AI Decision Record is defined here (yaml in the chapter, full form in Appendix A, `research/appendix_a_24.md`); Chapter 25 uses AIDR-1700 to 1799. Appendix A (`docs/28_appendix_a_code_examples.md`) is a stub that Chapters 7, 8, 12, 22 and 23 also point to.
7. **Duplicate sources** (integrators): 1460 = 1536, 1461 = 1533, 2171 = 1275.
8. Chapter 24 cites *AI Governance*, Chapter 10 for "a near-zero override rate on a system with a known error rate is evidence that oversight has become ceremonial", read by a reviewer on aig.geon.se; the earlier plan's gloss ("approvals in seconds") was not found there.

## Glossary words

AI Decision Record (hardware), fit screen, envelope class, late binding, rank robustness, review trigger (`research/glossary_24.md`).

## Artefacts

AI Decision Record (yaml), scoring model with robustness check (python), practical guide, screens S1 to S6, review triggers (`research/tools_24.md`).
