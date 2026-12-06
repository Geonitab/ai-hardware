# Final report, key G4 (Chapters 20 to 25, Part VI, glossary), 2026-12-06

## Finding that drove most edits
The renumbering mapped five of the fix-round sources to wrong bibliography entries: no error was raised, because `format_citations` regenerates the labels from whatever number it finds. Meta's 2025 10-K, Amazon's 2025 10-K and Nebius's 20-F in Chapter 21 pointed to CoreWeave (1140) and TSMC (1099); Intel's 10-K in Chapter 20 pointed to AMD (1103); the official EnEfG text in Chapter 22 pointed to a third-party mirror (1030). The entries never reached `docs/29_references.md`. They are re-created in `research/bibliography_final_G4.md` (range 5400 to 5499) and cited from there:

| No. | Source | Used in |
|---|---|---|
| 5401 | Meta Form 10-K FY2025 | Ch 21 (Table 21.6, prose, Sources 72), Ch 24 |
| 5402 | Amazon Form 10-K FY2025 | Ch 21, Ch 24 |
| 5403 | Nebius Form 20-F FY2025 | Ch 21 |
| 5404 | Intel Form 10-K FY2025 | Ch 20 (Table 20.2 Intel row, Sources 59) |
| 5405 | EnEfG, official federal text (rechtsinformationen.bund.de) | Ch 22 |
| 5406 | Riksdag case page, Prop. 2026/27:20 | Ch 22 |

Chapter 17 also cites 5401 (my range; its owner must not add a second entry). Until the integrator appends the file, `format_citations --check` and `test_citation_labels_match_bibliography` fail on these numbers. I appended the file temporarily to a copy to check the labels (only the Intel label needed a correction, now `Intel Corporation`) and restored `docs/29_references.md` unchanged.

I re-opened the Meta and Amazon 10-Ks on sec.gov. Meta: "Servers and network assets Five to 5.5 years", "Buildings 25 to 30 years", 5.5-year change effective 1 January 2025, depreciation reduction USD 2.92 billion, net income up USD 2.59 billion. Amazon: subset from six to five years from 1 January 2025 "due to the increased pace of technology development, particularly in the area of artificial intelligence and machine learning"; "Five to six years". Both agree with the chapters. The Meta building life is now cited to a Meta filing, which was the open cross-fix.

## Per file
- **Chapter 20.** Intel row re-sourced to 5404. Added one sentence on Mobileye (all EyeQ SoCs from a single supplier, "substantially reliant" on STMicroelectronics; Mobileye 10-Q, source 402; checked in the filing). Cut one clause to offset. Sources 59 and 60 added. T3 wording and verdicts were already as the brief requires.
- **Chapter 21.** Table 21.6 rows for Amazon, Meta and Nebius, the Meta building-life sentence, the Amazon quotation and Sources 47, 48 re-pointed; Sources 72 (Meta 10-K) added. Hu et al. reading made consistent with Chapter 23: I read arXiv 2403.07648. The paper does not define "GPU utilization" (DCGM-based) and says it "may sometimes be a weak utilization indicator [8, 94]". Chapter 21 now says both, and Chapter 23 reads "the authors say may sometimes be a weak indicator" instead of "call a weak indicator". The reasons for 1.15 USD per EUR and five years, the hosted all-in figure, TKL-NR-2101 as superseded (Mode 1), the b = 1 and b = 0.75 bases and the estate-versus-cloud-agent distinction were already in the text and were checked.
- **Chapter 22.** Over-ceiling trimmed from 7,059 to 7,000 words (my plain count, tables, code, citations and Sources excluded). T3 now quoted exactly as in the brief. "Weakened" removed from the T4 test and verdict; the model/product-layer counter-position reads "open" instead of "weakly supported". EnEfG now cites the official text (5405); Prop. 2026/27:20 committee status and the 1 April 2027 row cite the case page (5406); Sources 58 added. `facility_at_input` and `facility_at_meter` were already in place. The Machinery Regulation is not mentioned in Chapter 22 or anywhere in my files, so the 14 January 2027 correction has nothing to land on; the dated provisions that are there (2 December 2027, 2 August 2028, 11 December 2027) are labelled expected, and the 11 September 2026 CRA date is correctly unlabelled.
- **Chapter 23.** Over-ceiling trimmed from 7,061 to 6,998 words. "Not supported" for a physical adversary replaced by "open" (Answer in brief, conclusions, Summary) because "not supported" is a superseded verdict word. Summary no longer says "interruption is the normal state" without scoping it to that training. A duplicated T3 sentence removed. The table of filed lives was already replaced by a pointer to Chapter 21 Table 21.6, and the remark about Chapter 22's `wall` key is gone.
- **Chapter 24.** Meta and Amazon citations moved from 1140 (CoreWeave) to 5401 and 5402, and added to Sources. Verdict paragraph and Answer in brief rewritten in the four words, using Chapter 17's T3 reading (supported for the connection, consistent for the shell, open as stated), Chapter 21's T2 and T5, and Chapter 20's T5. The CRA application date of 11 December 2027 is relabelled *expected*, not *observable*. The prose is now about 25 words longer than before; Chapter 24 was not on the over-ceiling list, but see "Left".
- **Chapter 25.** Verdict sentence (T2, T3, T5) rewritten in the four words. The reserve sentence at line 347 ("interruption the normal state of synchronous training at scale", reserve labelled an assumption), the TKL-NR-2101 and Mode 1 wording, the two-workload statement and the rent-basis clauses were already in place.
- **Part VI.** No change needed (it uses "consistent ... open as stated").
- **Glossary.** The entry "Verdict (supported, supported in part, open, weakened, not supported)" is replaced by "Verdict (supported, consistent, open, not tested)" with the Chapter 1 definitions, and four entries (Supported, Consistent, Open, Not tested) were added. Edited in `research/glossary_01.md` and regenerated into `docs/27_glossary.md` by calling only `glossary()` from `research/assemble_backmatter.py`. The other glossary fragments contain no superseded verdict words.

## Checks run
`validate_diagram_readability`: all 26 readable. `bookengine test -q -k "figures or citation or numbering"`: 15 passed, 1 failed (citation labels, only because 5401 to 5406 are not yet in the bibliography; the failure also lists Chapter 17's use of 5401).

## Could not be verified or left undone
- Intel 10-K figures (USD 307 million external revenue, USD 10.3 billion loss, 18A, "may pause or discontinue" 14A) rest on the round D reading; I did not reopen the filing.
- CRA Annex I Part II is not served by `fetch_eu_law get`; unchanged from open_issues_24.
- Nebius USD 167.6 million, Nscale, TFEU Article 107, AWS p5en price and the other items listed in open_issues_20 to 25 as "not re-verified" were not reopened; the text already says so.
- Source 716's label ("Oliver & Bommasani") is a bibliography-owner fix: the entry's author should be "European Commission, AI Office". Chapter 22's citation of it will read wrongly until then. The same applies to the labels for 881 ("Michael & A. and Cottier") and 1168 (Patel), and to the duplicate DORA entries 687 and 1287.
- Source 1030 (EnEfG mirror) is no longer cited by Chapter 22; Chapter 25 still cites it (marked unverified there).
- Machinery Regulation 14 January 2027 and Article 8 wording: no passage in my files; whoever owns the chapter that states "20 January" must change it.
- Length: Chapters 22 and 23 are at or under 7,000 by my plain count. My count gives larger numbers for Chapters 20, 21 and 24 (7,354, 7,110, 7,099) than the owners' methods (6,970, 6,950, 6,900), because it includes headings and the Answer in brief. I cannot tell which one the ceiling check uses, so the chapters I did not trim may need a run of the integrator's counter.
- No critic, editor or fact-check sub-agent rounds were run (no sub-agent tool).
