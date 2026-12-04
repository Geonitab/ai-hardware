# Reply to round 2, Chapter 22

Prose by plain count (citations and italic opening included; tables, YAML, headings and Sources excluded): 6,960 words. Checks run: `format_citations --check` (0 problems in Chapter 22; the 31 reported are in Chapter 23's working copy), `audit_references`, `validate_heading_capitalization`, `validate_figure_captions`; YAML blocks of the chapter and Appendix A parse. `bookengine test -q`: 4 failures, none in Chapter 22 content (test_clarity x2, book_filter, and a Chapter 23 citation label).

## A. Round-1 objections
- S1 done. T3 is now "open" in the Answer in brief, Proposition 5 and the Summary; the late reporting calendar is stated as a finding about the law, and the chapter says it holds no chip cadence.
- S2 done. CADA Q4 2027 adoption is *speculation* (rule in "Reading the instruments" aligned: "no co-legislator has yet taken a position"); only Parliament's planned 27 April 2027 position is *expected*; the second label is removed; the *speculation* definition now fits present evidence.
- S3 residual (refuter differs from Chapter 1's electricity half): not changed; T4 remains open, stated with prediction and refuter; noted for the lead.
- S4 done. "The book's reading:" prefixes the four-clocks paragraph, the T3 paragraph, the T4 verdict, and the reach concession; "hold nothing up" replaced.
- S5 done. Reach is limited to compute located outside the Union and the corporate layer; Article 54 open-source exemption added (22A-21).
- S6 done. See N4; Proposition 4 and 8 now agree on what of Miljöbalken was read.
- S9 residual done (U held at 0.5 stated; stray comma removed). S11 partly: ownership of registers stays open issue 39 (lead). S12 done (survey paragraphs of Proposition 8 merged into one and said to set no timeline). S16 residual done (Implementing Regulation 2024/2690, not NIS 2, in the opening; T5 added to the Answer in brief).

## B. New objections
- N1 done. The five-of-ten tally is deleted from body and Summary. Only duties on institutions are counted (five, all late or pending, "not a sample, no rate drawn"), now including Lag (2025:570) as 13 months late against Article 12(1); the omnibus move of Annex III is a postponement, separate. New ledger row 22D-65.
- N2 done (as S1). N3 done: four clocks, with the Article 26(7)(d) analysis (and the bill's 4 a § conditional on it) as a planning-stage duty with no measured duration; title of Proposition 5 changed.
- N4 done. Article 26(6) re-read in the consolidated text (data/law/02023L1791): "in accordance with the assessment referred to in paragraph 7"; the paragraph does not say new or existing, and 26(7)(d) applies to "newly planned or substantially refurbished". Proposition 4 now says the two readings differ, the bill limits the duty to sites that made the analysis, and the text read does not settle it. Ledger 22B-27 extended. The Article 26(8)(c) sentence was cut for length (22B-29 unchanged).
- N5 done. Ellagen 4 kap. 5 § (22D-60) added to Proposition 8 and its statement, the summary paragraph and the Nordvik row: general, conditional, two-year marker, no measured outcome. Proposition 8 now names three general clocks that can bind a build.
- N6 done. The "consistent with T4" clause on the bill is deleted; Answer in brief now carries T3, T4, T5 and the reach verdict, equal to body and Summary.
- N7 done. CRA Article 69(2) read with `fetch_eu_law get cra --article 69`; quoted in ledger 22D-34; chapter wording now "products placed on the market before 11 December 2027 only if substantially modified from that date".
- N8 done. The 1 MW conversion is called an indicative boundary on an annual-average ratio; the design's own peak ratio governs; YAML comment says "assumed design ratio".
- N9 for the lead: Chapter 23 line 80 uses `facility_at_wall` and `facility_at_meter` while Chapter 22 and Appendix A use `wall` and `meter`. Chapter 22 unchanged. Open issue 40.

## C. Cosmetic
C10 done. C11 done. C12 done (title). C13 done: "in their territory" is in Article 12(1) as read; ledger 22B-04 notes it. C14 done. C15 done. C16 done: identifier is DCDR-NR-2201 (profile pattern) in chapter, Appendix A and tools file; open issue 28 notes the coincidence with source 2201. C17 done. C18 done ("a criterion a provider can estimate").

## D. Fact-check
B1, B2 (E1-8 for Scope 2, also in the Hansa row), B3 ("operation in 2023" marked as inferred from 2024/1364 Article 3(1), the report saying "in 2024"), B4 (dense BF16 stated as the book's halving; the page prints only the sparse value), B6, B7 ("does not follow"), B30 done. B30: source 2201's entry is "European Union (2024)" in fragment and docs/29_references.md line 35 (edited by hand); label reads "European Union, 2024" in the chapter and, via `--fix`, in Chapter 23. Also done: E_IT is "summed over every UPS connected to IT equipment" (Regulation 2024/1364), in text, guide step 2, YAML and Appendix A; ledger 22B-12 corrected. Serial comma applied throughout.

## E. Bibliography
Removed from `research/bibliography_22.md` as uncited: 2208, 2209, 2210, 2231, 2241, 2250, 2253, 2254, 2258, 2279, 2284, 2286, 2287. They remain in `docs/29_references.md` (lead's `renumber_sources --apply` removes them). The chapter's Sources cite 2201 to 2298 exactly as in the text; no entry added. "n.d." appears only for the two undated pages (2207, 2264).

## F. Figure
Unchanged; no claim of the diagram is affected.

## For the lead
Boundary identifiers (N9); ownership of the registers (issue 39); S3 refuter wording against Chapter 1.
