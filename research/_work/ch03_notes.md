# Chapter 3 writer notes (draft 1, 2026-12-04)

File: `docs/03_from_cpu_to_accelerator.md`. Diagram: `docs/images/diagram_03_from_cpu_to_accelerator.mmd` (PNG rendered in a throwaway copy with the repository's mmdc, 1314 x 1356 px, passes `validate_diagram_readability`, copied to `docs/images/`). Prose: about 6,730 words (blockquote box, propositions, Summary and the practical-guide steps included; code, tables, headings, caption and Sources excluded). Citations are in the tool-derived form; `format_citations --check` reports 0 problems in a throwaway copy with the bibliography fragment merged.

## Checks run (throwaway copy, fragment merged, then discarded)

- `format_citations --check`: 0 problems. `check_doc_numbering`: passes. `check_mermaid_diagrams --write-missing`: renders. `audit_references`: no malformed citation, no missing anchor for Chapter 3.
- `bookengine test -q`: 4 failures, none caused by Chapter 3: `test_book_filter` (latex captions), `test_clarity` length and paragraph checks (other chapters are stubs), `test_reference_consistency` (flags only Chapter 2's table citations that lack the outer parentheses, `[267, AMD, 2025](...)`; Chapter 3 no longer appears in the list).
- Python block (35 lines) runs; YAML block (22 lines) parses; output of the Python block is the results table in the chapter.

## Rows used per section

- Dennard scaling: A01, A02, A03 (long-line sentence), A05, A06, A07, A09, A10; table: A13 (H&P 2007 to 2012), A26 (Thompson and Spanuth). Not used: A04, A08, A11, A12.
- End of the free lunch: A15, A14, A17, A19, A22, A23, A25. Not used: A16 (slides), A18, A20, A21, A24.
- GPU: B01, B02 (in the B01 sentence), B03, B05, B06, B07, B08 (GTX 280, 240 cores), B09 to B13, B14, B15. Not used: B04 (8 November 2006 shop date).
- Tensor cores: B16, B17, B18, B20, B21 (B19 via B17).
- First TPU: B22, B23, B24, B25, B26.
- Training silicon: B27, B28, B29, B30 (gain range only), B33, B34, B35.
- Scaling laws: B31, B32, B36, B37, A34, A36, A32, A33. Not used: A31 (Sevilla et al., 2022), A35, A37.
- Demand shock: C01, C02, C03, C04, C26, C14 to C19, C09, C11, C38 to C45 (C45 as method). Capex 2026 expectations from C41 and C43 labelled expected.
- Counter-position: A27, A28, A29, A30, A36 (recipe), A34, A32/A33.
- Timeline table: B09 to B13, B22 to B25, B16/B17, B27/B28, C25, B33 to B35, C20, B36/B37, C03/C04, C26, C01, C05/C06, C21, C22, C29, C33, C07/C08/C09, C31, C27, C23, C10, C34, C24, C28, C30, C32, C13, C35, C37. Not used: C36 (Gaudi 3), C02 outside the demand section.
- YAML record: C12 and C13 (Rubin unveiled in fiscal 2026, expected statement superseded by the shipping statement).
- Europe: D01 to D04, D06, D08, D10 (Arm); D07 (Arm AGI CPU, no specification); D11 to D13 (SiPearl, Graphcore); D14 to D21 (ASML, imec; D16 only the 2027 expectation; D17 history; D20 joint lab; D21 imec self-description); D22, D23, D25, D27 to D32, D34 to D36 (Chips Act, Decision, ECA, SIA and BCG, Intel, Chips Act 2.0); D37 to D40 (AI Factories, gigafactories). Not used: D05, D09, D24, D26, D33.

## Ledger errors and doubtful rows (please check before the fact-check round)

1. **C3-C18 arithmetic error in the limitation column.** It says one quarter of FY2027 Data Center revenue "now exceeds the full-year FY2025 figure". USD 107.6 billion is below USD 115.186 billion (93 percent). It exceeds FY2024 (USD 47.525 billion) by 2.3 times. The chapter uses 2.3 times FY2024 and 93 percent of FY2025.
2. **C3-C18 quote and claim differ in scope.** The quote reads "Third-quarter revenue was $107.6 billion, up 21 percent ... up 110 percent" with no label; the claim reads it as Data Center and gives total revenue as USD 115.8 billion. The chapter follows the claim. The paragraph label in the release should be re-opened. The ledger grades the unaudited release E2; the chapter uses E4 (company-reported, unaudited).
3. **C3-B32 cross-reference slip.** It says GPT-3 is C3-B35; GPT-3 is C3-B36.
4. **C3-A15 internal inconsistency in the source's printed labels.** "2X per 20 years" compounds to 3.5 percent a year and "2X per 1.5 years" to 59 percent a year, against the printed 3 and 52 percent. The chapter uses the printed percentage with its scope (about 3 percent a year in the latest period of the figure, single-thread SPECint, to about 2018), and shows the rounding in the worked example. This is also where the brief's 3.5 probably came from.
5. **C3-D30 measure mismatch.** The 11.7 percent forecast and the ECA's "20 % share in the global market value chain by revenue" are on a revenue measure; Decision 2022/2481 Article 4(2)(b) speaks of production in value. The chapter says so.
6. **Statements taken from limitation columns, not from quotes** (the fact-check should confirm they sit in the source): Dally works at NVIDIA (A23); the UK left the EU on 31 January 2020 (D06); the 15.3 percent is an ensemble with pre-training (Section 6) (B12); K80 run without Boost mode (B24); the Chinchilla optimum is for training cost only (A36); the ECA forecast is Commission-contracted (D30); the scan of the Chips Act finds no 20 percent figure (Findings 1); 1,725 and 1,575 are read with decimal commas (D23); the EUR 43 billion figure and "only a small part the Commission's" (D23); "goal 10x better cost-performance" and "deployed in 15 months" (B26). The `first` for ASML's first High NA system and first prototype is attributed to ASML's own history page.
7. **Chapter 2 dependency.** The worked example cites Chapter 2 for ridge points of 247 to 315 operations per byte and 295 for the H100 (Chapter 2 table of 2026-12-04). If Chapter 2's table changes, the sentence at the end of the worked example needs the same change.
8. **Derived numbers (book's arithmetic, E5), all in the Python block or shown in the text:** ratio GPT-3 / Transformer 13,652 (about 14,000); 10^25 / 3.14 × 10^23 = 31.8 (about 32); 1.7 versus 20 tokens per parameter (300/175 and 1.4 trillion/70 billion); revenue factors 1.4, 3.2, 2.4, 1.7 and 12.9; Q3 FY2027 107.6 / 47.525 = 2.26 and 107.6 / 115.186 = 0.93; Networking and Compute factors 1.5, 2.6, 2.4, 1.6 and Networking shares 18, 11, 16 percent; capex factors 1.74, 1.65, 1.80, 1.71 (Amazon expectation) and 1.87 to 2.01 (Meta range on 72.22; assumes the 2026 range uses the same definition as the 2025 figure, which the ledger implies in C3-C43); the four production steps from fiscal 2023 to Q3 fiscal 2027 within at most 4 years 9 months (31 January 2022 to 25 October 2026); 7.3 weeks between Trn1 availability and ChatGPT; 253 days between the H100 announcement and ChatGPT.

## Bibliography and citation-label issues for the integrators

- The label tool splits author strings on commas and "&". Entries written "Surname, I. and Surname, I." give labels such as "Hennessy & J.L. and Patterson, 2019" (305, 306, 310, 311, 314, 333, 335, 377, 378). Writing "&" instead of "and" in those fragment lines gives "Hennessy & Patterson". The chapter uses the tool-derived labels so that `--check` passes; after the fragment is normalised, `format_citations --fix` corrects them.
- "(n.d.)" entries (344, 355, 357) derive "NVIDIA (n.d.), n.d."; "N.V." and "Inc." lose their final full stop (354, 394); 358 and 359 derive "European Union" from "European Parliament and Council". Cosmetic, same fix.
- Sources 308 (Horowitz) duplicates 215 in the Chapter 2 fragment; 203, 208 and 209 are shared with Chapter 2; `renumber_sources` will merge.
- Bibliography entries not cited by Chapter 3 and so removable by `renumber_sources`: 306, 313, 325, 336 (never existed), 345, 376 (never existed), 391.
- Chapter 3 cites 93 sources, so its `## Sources` list is long; the integrators may prefer a table.

## Gaps (stated in the text where they matter)

- No source in the ledger shows what binds L3, L4 or L5 at any generation, apart from the vendor's description of a liquid-cooled rack and TPU pods with a custom network. T0 is judged "open" at L4 and L5; Part V must supply the evidence. Timeline "next binding layer" cells are marked (b) except three (s) rows (AlexNet, first TPU, GPT-3).
- TPU v2 and v3 as training systems: the CACM 2020 paper was not opened; only the 2017 announcement and the TPU v4 paper are used. No availability date for TPU v2 or v3.
- First delivery of the V100, general availability of the H100, the A100, TPU v5p and Maia 100, and the first month of the first TPU are not in the ledger; the timeline says so.
- No evidence on which accelerators the AI Factories use, on any European accelerator volume, or on Arm's data-centre share. The Europe verdict on volume rests on absence from an evidence base built for this chapter, and says so.
- Alphabet and Microsoft numeric 2026 guidance not in the ledger; the capex table says "no figure".
- The ImageNet organisers' ILSVRC-2012 table was not opened; 15.3 and 26.2 percent rest on the AlexNet paper.
- The Chips Act 2.0 proposal text and the Article 40(1) report were not opened.
- The AI gigafactory call deadlines have moved twice; recheck on the publication date.
- Not covered by design: specifications (Chapters 4 and 5), EUV exposure of the nodes in the timeline (Chapter 20), cost per token (Chapter 15).

## Choices to review

- The timeline starts in 2012; the 2006 to 2009 GPU steps are in the text only.
- The ridge-point arithmetic (TPU v1 2,706; V100 139; A100 201) is the book's own derived observation from E3 inputs. It is labelled E5 and "not comparable across rows".
- The chapter reports that the Networking share of NVIDIA's Data Center revenue fell before it rose (18, 11, 16 percent) as evidence that does not straightforwardly support the L3 reading.
- A claim-dating record (YAML) is used instead of a new identifier range, because no record type in `docs/EXAMPLE_ORGANISATIONS.md` fits and the profile must not be extended from this chapter.


# Revision round 1 (2026-12-04)

Prose now about 6,720 words by the same count (box, propositions, Summary included; tables, code, Sources excluded): above the 6,500 target, inside the 7,000 ceiling. Sources cited: 88 (the register uses most of them). Removed from the chapter: 303/304 kept as one clause; 313, 325, 345, 306, 391, 357, 355, 367, 350, 344 no longer cited.

## Open items resolved in the text
- FY2026 Data Center split: the ledger's Compute 162,361 + Networking 31,334 = 193,695, not 193,737. SEC page read through the fetch tool gave only the total growth (Data Center up 68 percent, computing 59 percent, networking 142 percent as printed in the MD&A text). The chapter uses the printed total and printed rates only. Ledger row C3-C16 needs re-opening (31,334 implies 141 percent growth, so the networking amount is probably mistyped).
- Q3 FY2027: 107.6 bn is Data Center, with NVIDIA's 110 percent; the 13-week length is inferred from the fiscal calendar and says so. 1.21 dropped.
- TPU ridge point: 2,706 counts a MAC as two operations (as the 92 TOPS and Chapter 2); the paper's 1,350 counts one. Both shown.
- Decision (EU) 2022/2481 cited as Article 4(1), point (2)(b) per the fact-check; the Article 4(2) review due 30 June 2026 is stated as not checked.
- Regulation (EU) 2026/150: supply-chain, strategic-autonomy, Article 12b(3) and framework-contract points added from the fact-check's reading of the Cellar text (not re-read by me).
- Arm: two events, 25 April (Furber) and 26 April (Walshe); 2016 SoftBank date from source 351. The 'UK left the EU' date removed (no source). Intel date 25 July 2025 as report date.

## Not resolved, with reasons
- Critic 3: no HBM, NVLink, InfiniBand rows were added (no ledger rows; scope paragraph says they belong to Chapters 9 and 11). The L3 step is stated to rest on one vendor post.
- Critic 6: no 'hardware lottery' or 'bitter lesson' source exists in the bibliography; the chapter says they are not tested. Data is stated as not measured.
- Critic 10(d): AI Factory accelerator choices still not established (no ledger row; a research task for EuroHPC pages). Graphcore shipments not in ledger.
- Critic 13(c) kernel-level reuse is stated as a limit; no cache data added (not in ledger).
- Critic 21 forward label for Esmaeilzadeh: stated as not tested. Critic 22 (glosses): added for MOSFET, subthreshold leakage, SPECint, Amdahl's law, deep belief network; no boxed plain readings (length).
- MLPerf E1 evidence: none in this chapter's ledger.
- 'Focuses on ASICs' (ECA) is quoted from the Part D bullet list (C3-D32 context), not from an exact-quote cell; fact-check should confirm the sentence and paragraph.
- AI Act: 'high impact capabilities pursuant to Article 51(1), point (a)' is in the ledger quote; the link to 'systemic risk' is stated from the instrument's structure and should be confirmed with fetch_eu_law.
- Register: TPU v2/v3 general availability dates (27 June 2018, 31 January 2019 per the fact-check's reading of Cloud TPU release notes) were not added because that page is source 379 only for later entries; add if the integrators extend the ledger.

# Revision round 2 (2026-12-04)

Prose about 6,800 words (same count). Sources cited: 85. New: 316 to 319, 231 (Mattson et al., MLPerf Training, for the E1 note). Dropped from the chapter: 348 (Intel), 377, 378, 384 (register rows without argument), 335 (bfloat16), 296/310 text sentence (Thompson and Spanuth kept in the Dennard table only), 396 to 398 and 397 (Meta and Microsoft capex), 324 and 322 retained for the CUDA date.

Resolved: S1 (question cut to two clauses, apportioning stated once in Scope and in "What this means"), S2 (pointers removed; says which parts the evidence answers), S3 (44 against 11), S4 (Summary rewritten: Chips Act has no 20 percent figure, Decision Article 4(1) point (2)(b), absence qualifier, T5 sentence, AlexNet sentence), S5 (ECA ASICs sentence with paragraphs 06 and 03, search stated, three AI Factory systems with HammerHAI, IT4LIA, MeluXina-AI facts, Axelera reported, Regulation 2026/150 per fact-check with Articles 3(1), 3(3), 12b(3), 12b(21), Decision review and Commission 2027 review, symmetric control test in the verdicts, Intel removed), S6 (Proposition 5 and capex limited to Alphabet and Amazon, 2024 onward), S7 (fiscal keys, ordering convention, TPU rows from release notes, one grade rule, derived Blackwell Ultra date, Vera Rubin vendor-reported in the production-steps sentence, Ironwood keyed 2026), S8 (139, 201, 295 then 247 to 315, 47 percent, Chapter 2 within-vendor statement), S9 (E1 note with MLPerf source 231), S10 (lanes with dashed edges and three styles), preprints marked "not graded E2", Ho 8 versus 8.4 months, YAML fields, C1, C3, C5 (partly), C6, C7, C8, C9, C10.

Not resolved or only partly:
- The Digital Decade Board opinion of 29 June 2026 is stated in the text without a bibliography entry (it is in the evidence file only as a limitation note on C3-D48); needs a source number or removal.
- The 2027 review and the 9 percent figure are cited to source 319 only; the "no Article 4(2) report found" statement rests on the fact-checker's search, not a bibliography source.
- Regulation 2026/150 Article 12b(3), 12b(21) and 3(1) wording rests on rows C3-D41 to D43 (source 362).
- 16 of 19 AI Factory sites not looked up; no volumes of Axelera or SiPearl parts.
- Critic 5 (CPU test of the AlexNet falsifier) and the proposition 3, 4 falsifiers are reported as untested, not tested.
- C5 self-reference ("the book accepts") kept in "What this means".
- Mattson et al. (231) is cited only for the existence and date of the audited benchmark; the claim that E1 results for later generations are 'for Chapters 4, 14 and 15' follows the WRITING_PLAN, not a ledger row.

# Final revision (round 3 items, 2026-12-04)
Strict prose count about 6,790. Applied: critic N1 to N6; fact-check 1 to 8 (Networking 31,376 sum, source 320 for the Board opinion dated 27 June 2026 as an expert-group opinion with the Slovenian copy, source 350 for "up to seven", Article 3 wording of the EuroHPC Regulation as replaced, YAML window 27 July 2026 and Rubin platform scope, MI350 E3, E1 sentence without reliance on 231 for audit or dating, "one cited Commission page and two others"); itarch E2 to E10 (one grade per row for 332, Crescent Island keyed 2025 before Trainium3, filings E2 in the grade rule). Preprints: Hernandez and Brown E4 (Chapter 2 rule for reports with no peer-reviewed version found), Ho et al. E5 (estimate). Evidence file amended per section D of factcheck_03_r3.md (C3-C12, C23, C24, C33, C34, D40, D43, D47, D48, new D49, Unverified items). Not done: A100 grade rows, bibliography integration (sources 301 to 399 and 320 are not in docs/29_references.md).
