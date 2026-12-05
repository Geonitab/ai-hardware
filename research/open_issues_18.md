# Open issues, Chapter 18 (energy supply), after the fix/D pass

As of 2026-12-05. Written with the revised `docs/18_energy_supply.md`. Prose count: about 7,000 words by the rule of the fix brief (outside tables, code, captions, citations, ledger-ID lists and `## Sources`); the count was made with a script that strips those parts, and the chapter is at the ceiling, not under it. Earlier rounds of this file (2026-12-04) are superseded; their still-valid items are carried below.

## 1. Quality rounds: what was and was not done

The sub-agent rounds the brief asks for (critic, fact-check, editor) could not be run: this agent had no tool for starting sub-agents. In their place the chapter agent re-opened the primary sources itself (claims `C18-F01` to `F30` in `research/claims_18_d.md`) and read the chapter once against `research/QUALITY_RUBRIC.md` items 1 to 3, 8, 12, 13, 16 to 18 and 21 to 26. That is one round by one reader, not three rounds by three. A critic, a fact-check of the rows not re-opened (section 4) and an editor pass remain for the coordinator.

## 1b. Critic round (2026-12-05, coordinator-supplied objections 1 to 19)

Resolved in `docs/18_energy_supply.md`: one verdict word per thesis (T0 open, T3 open) with the four verdict words defined in the Answer in brief; T3 wording kept, with the clause that the connection is committed before the chip generation is known against a range of joules per token, and cadence, accounting life and building life pointed to Chapters 17 and 21; powered shells and leasing named as an unexamined counter-position (a gap); T0 counter separates observable delay for applicants (Svk 2,750 MW directly affected, Statnett stop) from unmeasured AI capacity lost; selection stated once, vendor and press waiting times named as reported, unverified; forecasts labelled; Table 18.2 and 18.3 relabelled by the chapter's rule (Crane, Palisades, Hermes 2, Susquehanna 2032 speculation; Data4 past date noted; Table 18.3 row split); re-opened items named; annual-matching sentence made neutral; claim IDs removed from reader text; "no European duration" in the Answer in brief; Danish interim period and categories 3 and 4 described from 938, 939, 941 (no size thresholds in the releases; what applied between 3 June and 13 November is stated only as far as 938 says); Svk 22,500 MW is not the sum of the area peaks (23,800 MW), so the 36% share is dropped and both figures are flagged as the book's inference; bill and 136 TWh cited; years on Irish shares; 74% (6,000 of 8,150, 73% of 8,200). Remaining: item 12 (Chapters 1, 26, BOOK_BLUEPRINT) is in `research/cross_fix_D_18.md`. The Hermes 2 and Crane relabels rest on the chapter's own rule, not on a new source. Prose count by script about 7,000 (ceiling), no new sources used (3325 to 3339 unused).

## 2. Resolved in this pass

- F3: the two Svenska kraftnät quantities are labelled (the peak load of February 2025, 22,500 MW, on a slide of November 2025; the present highest withdrawal, "about 25,000 MW", on the news item of 2026-12-03). No share is computed on the second. Page 913 calls the 25,000 MW "topplasttimmen"; the two Svk wordings are for one 2026 figure.
- F4: the 50 MW between 8,150 MW (area table) and 8,200 MW (national table) is stated as unexplained by Svk. It is not a difference of date (both pages reviewed 2026-11-10) and the use totals agree at 26,700 MW; the area table gives 50 MW more to "other use". Chapter 17 says "a table of a different date" and has been sent a cross-fix.
- D5: Denmark (pause 2026-03-02 to 2026-06-03, allocation resumed 2026-11-13, categories 3 and 4 not connectable until the grid is expanded, 2026-11-30) and the Svk pause of 2026-12-03 (50 MW or more per user until 2027-06-30) are read on the primary releases. The press-report wording is gone; the technology-press figure of about 60 GW is named as not used.
- D3 and T3: line 228 corrected; the T3 verdict uses the wording of the brief and the vocabulary consistent, not tested, open.
- FERC order of 2026-07-16 (RD26-7-000) read at ferc.gov: standards and registry revisions to be filed by 2026-12-31, workplan by 2027-03-01. The law-firm-only wording is replaced.
- EnEfG bill 21/8027: printed paper of 2026-09-16 read; § 11(5) moves 100% to 2030-01-01; Bundesrat opinion 2026-07-10 (explains the 10 July date); first reading 2026-09-24, hearing 2026-10-05; nothing later found.
- CRU decision: a third law-firm summary (Eversheds Sutherland, 2025-12-16) agrees on the 80% share and the six-year glide path.
- Law: EED Article 12 is quoted as "installed IT power demand of at least 500 kW" and contrasted with the "total rated energy input" of Article 26 (D7); Directive 2018/2001 Articles 2(17), 15(8), 19(7)(a), 24(6)(b) and Annex VII read in the consolidated text of 2024-07-16; Delegated Regulation 2023/1184 Articles 5, 6 (with the 2027-07-01 option), 10; Delegated Regulation 2024/1364 citation corrected to Annex II (o) to (r) and Annex III; Recommendation 2026/917 recitals 4, 9, 28 read, and "virtual" no longer attributed to recital 9.
- Diagram redesigned (vertical, 10 boxes, 706 x 644 px at 1x, PNG 1412 x 1288); passes `validate_diagram_readability`.
- Attribution of the 44% load factor corrected (IEA and McKinsey data cited by Ember).
- "Decides" removed for non-delegated subjects; T3 "quarters" removed; SRD-NR-1801 described as an illustrative record, superseded for the worked case by SRD-NR-2501 (Chapter 25).

## 3. Statements still resting on secondary or unopened primary texts (flagged in the text)

1. CRU decision CRU2025236: three law-firm summaries (1039, 1040, 3323); the CRU page links only the proposed decision (CRU202504); the decision PDF returned HTTP 403 at the guessed address. The firms differ on the 1 to 10 MVA tier.
2. EnEfG bill: no second or third reading, Bundesrat second passage or promulgation found; the Bundestag procedure register (DIP) returned no dates to the tool. The cabinet date (24 June 2026) rests on the CMS note; the printed paper does not state it.
3. EirGrid: the 32% by 2030 has two readings in the same paragraph (of demand; of growth); the 30% by 2032 in the fault-ride-through paper is not used.
4. Ember labels "lifecycle" and "provisional" and the load factors (E5, secondary compilation); the methodology PDF was not re-opened.
5. Annex VII and the absence of other data-centre provisions rest on full-text search of the cached consolidated text (2024-07-16) and of Directive 2023/2413, re-run 2026-12-05.
6. Rows not re-opened in this pass (kept as checked on 2026-12-04): Berkeley Lab (832, the page returned no text), JRC (980), CSO GWh figures (981; the key-findings page gave only the shares 5%, 22%, 23%), CBS (984), Ember generation data (1001), Google (1034), GHG Protocol (996, 997), Princeton, MIT, Riepin and Brown, nuclear items other than the NRC pages (Meta, Loviisa, Data4, Kairos, Videberg, Susquehanna, xAI and Entergy rows), GE Vernova and PwC statements, Colangelo, Radovanović, Choukse, Allsup, Cremona, Recommendation 2026/917 beyond recitals 4, 9, 28.
7. The sentence "the 2030 date is expected, with the review as the point at which it could change" (Delegated Regulation 2023/1184) replaces an unverified remark on a targeted review; none was found in a primary text.

## 4. Conflicts between ledger rows (carried and updated)

| Item | Values | Treatment |
|---|---|---|
| EU data-centre use 2024 | 68 TWh (September 2026) against about 70 TWh (November 2025) against Ember's 96 TWh for "Europe" including the United Kingdom | 68 TWh; 70 TWh in a clause; 96 TWh not used |
| Swedish data-centre queue | 8,200 MW (national table) against 8,150 MW (area table) | Both given; gap stated as unexplained by Svk |
| Svk "national peak" | 22,500 MW (peak load, February 2025, slide of November 2025) against about 25,000 MW (highest withdrawal, news item of 2026-12-03; "peak hour" on page 913) | Labelled as different quantities; no share on the second |
| Swedish present data-centre use | 2.5 TWh (table) against 3 TWh (text) | 2.5 TWh with the text value noted |
| Irish decision date | 12 December 2025 (CRU) against 16 December (EirGrid; also the date of the Eversheds note) | 12 December |
| EnEfG cabinet date | 24 June 2026 (CMS) against 10 July 2026 (Bundesrat opinion in the printed paper) | Both explained |
| Crane | 835 MW against 837 MW; 2027 against 2028 (2024) against a reported PJM 2031 | 835 MW, 2027, 2028 as the earlier date, PJM stated |
| NERC 2024 event | 1,500 MW (NERC) against "60 points and 25 substations" (Willkie, citing NERC) | NERC figure only |
| German applications | 211 GW is battery storage alone (Q3 2025); 156 GW is all types (first cycle) | Both stated with dates; no comparison of shares |

## 5. Ledger rows not used and gaps (from the 2026-12-04 file, still valid)

Rows not used: C18-A08, A13, A15, A19, A20, A21, A25, A28, A30; B10, B12 to B15, B21, B22, B30, B34, B45 to B49, B51; C15, C19, C22, C25, C31, C33, C34, C38 to C41; D07, D13, D14, D15, D23, D24, D26, D32, D34, D36, D38, D39, D40, D42 (reasons in the 2026-12-04 file: superseded, dropped for length, price belongs to Chapter 21, or no numbered source). New in this pass: the EirGrid 24% share of 2024 energy and the Edinburgh study of 115 companies were cut for length; the Edinburgh entry (1037) was removed from the chapter's `## Sources`, which was renumbered 1 to 91.

Gaps stated in the chapter: no IEA report page; no measured AI share of European data-centre electricity; no verified waiting time for a European connection; no European equipment lead time; no independent measurement of the shiftable share of AI load or of hourly response in Europe; no regional-grid queue figures; no Norwegian national peak used (Statnett's "litt over 25 000 MW" is Norway's own maximum consumption); order-to-power times of the Southaven and Abilene gas plants; the Duke report itself, the Joule, Nature Climate Change and Energy Strategy Reviews articles, Google's methodology and the assurance status of Google's report; status after 5 December 2026 of the German bill, the Swedish proposals, the FERC filing, the Crane and Palisades approvals and the Talen reconfiguration.

## 6. Bibliography

New sources 3320 to 3324 in `research/bibliography_fix_D_18.md` (Drucksache 21/8027; Bundestag first reading; Bundestag hearing; Eversheds Sutherland; FERC order). Existing sources newly cited in the chapter: 910, 913, 938, 939, 941. Numbered but uncited in the final text, from the earlier file: 1807, 1813, 1816, 1818, 1824, 1825, 1834, 1835, 1850, 1863, 1875, 1877, 1879 (old numbers, `research/bibliography_18_*.md`; the merged bibliography renumbers them), and 1037 now. The official statute page for SFS 2025:587 (1880) returned HTTP 503 earlier; 1844 and 1853 as in the earlier file.

## 7. For the integrators and other chapter owners

1. Cross-fixes for Chapters 17, 19, 25 and for the T3 wording are in `research/cross_fix_D_18.md`.
2. Chapter 25 assumes SE3 for Nordvik's site, with a 3 MW reservation; Chapter 18 says the Svk pause of 2026-12-03 (50 MW or more per user) does not reach it on the text of the announcement.
3. Chapter 15's measured joules per token should replace the assumed 5 J in the worked example when it is available (range 2 to 10 J shown).
4. Chapters 1 and 26: T0 is stated as tested only at its present step and open; T3 as consistent for reported United States lead times, not tested here for European durations, open as stated.
5. `docs/BOOK_BLUEPRINT.md:16` still reads "Chips are replaced in quarters" (coordinator-owned).
