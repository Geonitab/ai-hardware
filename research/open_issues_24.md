# Open issues, Chapter 24 (as of 2026-12-05, after fix/E)

## Not verified or not done

1. **Law.** Verified against the instrument text with `fetch_eu_law get` on 2026-12-05: Data Act Article 25 (2)(a), (d), (4) and (5); DORA Article 28(8); CRA Articles 13 (8) and (19), 69(2), 69(3) and 71(2); Directive 2014/24/EU Articles 42(4), 67(5) and 68(2); Directive (EU) 2023/1791 Article 12(1). Not verified: CRA Annex I Part II (software bill of materials; the annex is not served by `fetch_eu_law get`, restated from Chapters 22 and 23); the Swedish procurement act (as in Chapters 12 and 20). Whether Data Act Article 25 reaches bare-metal rental or colocation is not examined in the book.
2. **Vera Rubin.** The chapter uses "NVIDIA states that it has shipped; no delivery count is public" (D1) as Chapter 16 has it ("in production, no delivery count"); no independent delivery count was searched for.
3. **Method untested.** No source compares outcomes of buyers with and without a decision method; no search of the decision-analysis literature was made.
4. **Length.** Prose is about 7,110 words by the count of `research/_work24` conventions plus headings excluded (ceiling 7,000 on the reviewers' method, about 6,970); no margin.
5. **Sources 3450 and 3451** (Meta and Amazon 10-K for 2025) are in `research/bibliography_fix_E_24.md` and are not yet in `docs/29_references.md`; `format_citations --check` reports them until the integrator appends them. The earlier citation of 141 (Alphabet) for these two statements was wrong.
6. **Review rounds.** No critic, fact-check or editor sub-agents were run in this fix pass (no agent tool in this session); the verification was done by the author against the chapter texts and primary sources.

## Inconsistencies in other chapters (owners: other sessions; see `research/cross_fix_E_24.md`)

1. Source 141 cited for Meta and Amazon in Chapters 15, 21 and 23.
2. Chapter 18 line 228 "replaced in quarters".
3. Chapter 21 gives no reason for 1.15 USD per EUR and five years.
4. Nordvik site: Chapters 12, 16, 20 and 23 say no data centre; Chapters 16 and 22 assume a candidate hall. Chapter 24 treats the site as an option evaluated, not assumed.
5. Chapter 14's ratio ranges (0.32 to 0.71 against 0.32 to 0.85) describe different sets; Chapter 24 states both with the sets.
6. Svenska kraftnät national peak differs between Chapters 17 and 18 (not used here).
7. "Wall" differs between Chapter 2 and Chapters 19, 22 and 23 (Chapter 24 points to Chapter 2).
8. Appendix A (`docs/28_appendix_a_code_examples.md`) is a stub; the long artefacts are in `research/appendix_a_24.md`.

## Glossary words requested

AI Decision Record (hardware), fit screen, envelope class, late binding, rank robustness, review trigger (`research/glossary_24.md`).
