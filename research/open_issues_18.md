# Open issues, Chapter 18 (energy supply), after round 2

As of 2026-12-04. Written with the revised `docs/18_energy_supply.md`. Prose count: about 6,500 words by the strict rule (everything outside tables, code blocks, figure and table captions, the ledger-ID lists of the seven propositions, citations and `## Sources`); 6,730 on a raw whitespace count of everything outside tables, code and Sources.

## 1. Ledger rows not used (50 of 172)

C18-A08, A13, A15, A19, A20, A21, A25, A28, A30; B10, B12 to B15, B21, B22, B30, B34, B45 to B49, B51; C15, C19, C22, C25, C31, C33, C34, C38 to C41; D07, D13, D14, D15, D23, D24, D26, D32, D34, D36, D38, D39, D40, D42.

- Superseded or duplicated: A08, A15, A28, A20 (same slide as B04, B05), A21 (trade press, superseded by B01), A13 (press; date conflict now moot), D39 (same as B06), D40 (replaced by B19), D07.
- Dropped for length or overlap with Chapters 17, 19 and 22: A19, A30, B10, B21, B22, B30, B34, B45 to B49, B51, C15, C25, C31, D34, D42.
- Dropped because the area-price comparison invited an inference the evidence does not carry (price is for Chapter 21): B12 to B15 (B11 is used for the review date).
- Dropped because the ledger or the fact-check says to re-open the source first: D13, D14 (PJM event), D15, D26, D32, D36, D38 (the colocation-consent point was not re-located).
- Dropped because no numbered source exists: C19 (Oklo, source X5), C33, C34 (IEA slides; used only through C35), C38 to C41, D23, D24 (Regulation (EU) 2016/1388 and 2019/943 have no bibliography entry), A25.
- C18-A11 (EirGrid 32% of demand by 2030) is used in the opposite-position case with its ambiguity stated; the ledger asks for page 59 of the report to be read, which was not done.

## 2. Corrections applied after the fact-check of round 1

Market-failure quote (C18-B14), TransnetBW report date and "co-location" meaning (B18), Crane chief executive not "rejecting" the PJM analysis (C04), Duane Arnold "late 2028" removed (C09), Hermes flags removed and the 28-month extension dated 22 April 2026 (C14), NERC review of 8 January 2025 for the event of 10 July 2024 (D04), GHG Protocol status note (16 October 2026; ISB views of July 2026) (B42), Berkeley Lab downward revision limited to 2023 and 2024 values and the one-third share made conditional on the NERC data (A29, A32), Statnett peak comparison deleted (A23), the 30 October 2026 date of the court step given as the plaintiffs' posting date (C29), GE Vernova statement as a paraphrase reported on 23 April 2026 (C30), Denmark "projects" (A24), Loviisa "capacity" (C23), Susquehanna constraint as "on this reading" (C11), EnEfG cabinet date attributed to the law-firm note with the 10 July conflict stated (B20, D41), Irish tiers stated as "as summarised by two law firms" and the implementing proposals of March 2026 stated as not examined. Ledger corrections are appended to `claims_18_a.md`, `claims_18_b.md` and `claims_18_c.md`.

## 3. Statements still resting on secondary or unopened primary texts (flagged in the text)

1. CRU decision CRU2025236 (law-firm summaries, 1888 and 1889); the firms differ on the 1 to 10 MVA tier.
2. FERC order of 16 July 2026 (law-firm memorandum, 1864).
3. EnEfG bill 21/8027: status after 17 September 2026 not established; cabinet date 24 June (one law-firm note) against 10 July. The chapter says the 1 January 2027 duty is unresolved. The Bundestag documentation system was not consulted.
4. EirGrid's 32% by 2030 (wording ambiguous, A11) and its 30% by 2032 in the fault-ride-through paper (not used) differ.
5. Annex VII of Directive 2018/2001 and the absence of other data-centre provisions rest on a full-text search by the researcher; stated as such.
6. Ember labels "lifecycle" and "provisional" (methodology PDF not re-opened by the fact-check); the Ember load factors are secondary compilations (E5).
7. The latest-consolidation statement for Directive 2018/2001 was verified with `bookengine run fetch_eu_law latest 32018L2001` (latest listed: 2024-07-16). Directive (EU) 2023/1791 Article 12 and Delegated Regulation (EU) 2024/1364 Article 1 were read with `fetch_eu_law get` (500 kW).
8. Ledger rows whose quotation was a paraphrase or a summarising read: C18-C30 (marked paraphrase in the text).

## 4. Conflicts between ledger rows

| Item | Values | Treatment |
|---|---|---|
| EU data-centre use 2024 | 68 TWh (September 2026) against about 70 TWh (November 2025) against Ember's 96 TWh for "Europe" including the United Kingdom | 68 TWh with the 70 TWh note; 96 TWh not used |
| Swedish queue | 5,500 MW (November 2025); 6,984 MW (1 September 2026, secondary); 7,000 MW (September 2026, trade press); 8,200 MW (1 November 2026, primary) | Svenska kraftnät figures only; the rise from about 7,000 to 8,200 MW in two months is unexplained |
| Swedish present data-centre use | 2.5 TWh (table) against 3 TWh (text) | 2.5 TWh with the text value noted |
| Irish decision date | 12 December 2025 (CRU, confirmed by the fact-check) against 16 December (EirGrid) | 12 December |
| EirGrid share of demand | 32% by 2030 (A11) against 30% by 2032 (D18, EirGrid and SONI) and 24% in 2024 | 24% for 2024; 32% by 2030 as the sponsor's expectation with its two readings stated |
| EnEfG cabinet date | 24 June 2026 against 10 July 2026 | Both stated |
| Crane | 835 MW against 837 MW; 2027 against 2028 (2024) against a reported PJM 2031 | 835 MW, 2027, 2028 as the earlier date, PJM stated |
| NERC 2024 event | 1,500 MW (NERC) against "60 points and 25 substations" (Willkie, citing NERC) | NERC figure only |
| Ledgers C and D | C18-C41 (X10) and C18-D28 (1867) are the same Google page | 1867 used |
| German applications | 211 GW is battery storage alone (Q3 2025); 156 GW is all types (first cycle) | Both stated with their dates; no comparison of shares across the two procedures |

## 5. Bibliography

1. **Numbering.** Overflow sources numbered 1880 to 1899: XB1 = 1880, XB2 = 1881, XB5 = 1882, XB7 = 1884, XB8 = 1885, XB9 = 1886, XB10 = 1887, XB13 = 1888, XB14 = 1889, X2 = 1892, X3 = 1893, X4 = 1894, X9 = 1896, X11 = 1897, X12 = 1898, X14 = 1899. Reverted to their labels in round 2 because the text no longer cites them: XB6 (was 1883), XB15 (was 1890), X1 (was 1891), X8 (was 1895). Numbers 1883, 1890, 1891 and 1895 are therefore unused.
2. **Duplicates deleted.** The lines for 1811 (same slide deck as 1823) and 1874 (same report as 1820) were deleted from `bibliography_18_a.md` and `bibliography_18_d.md`; ledger rows now cite 1823 and 1820. `integrate_refs.py --check` no longer reports them.
3. **Entries completed.** 1853 (title and address of SFS 2025:587), 1893, 1814, 1846, 1856, 1858 (headlines and authors), 1849 (dated 22 April 2026), 1851 (9 January 2026); author keys cleaned so that the engine derives clean labels (1804, 1805, 1806, 1817, 1836, 1837, 1842, 1848, 1855, 1859, 1885, 1897; 1884 and 1887 in round 1).
4. **Duplicates with Chapter 19 fragments** (output of `integrate_refs.py --check`): 1915 = 1831; 1916 = 1801; 1918 = 1803; 1976 = 1880. `renumber_sources` merges them.
5. **Numbered but uncited in the final text:** 1807, 1813, 1816, 1818, 1824, 1825, 1834, 1835, 1850, 1863, 1875, 1877, 1879.
6. **Still open:** 1880 (the official statute page returned HTTP 503 twice; the text was read at 1877); 1844 (page date 26 October 2026 not printed in the text read); 1853 (a later amendment, SFS 2026:1079, reported in a search result, not opened).

## 6. Gaps (stated in the chapter)

No IEA report page; no measured AI share of European data-centre electricity; no verified waiting time for a European grid connection; no European equipment lead time; no independent measurement of the shiftable share of AI load or of hourly data-centre response in Europe; no regional-grid queue figures; no Energinet primary and no Norwegian national peak; the order-to-power times of the Southaven and Abilene gas plants; the Duke report itself, the Joule, Nature Climate Change and Energy Strategy Reviews articles, Google's methodology document and the assurance status of Google's report; the status after 4 December 2026 of the bill, the Swedish proposals, the FERC filing, the Crane and Palisades approvals and the Talen reconfiguration.

## 7. Objections not followed in full (with reason)

1. **Critic 36 (proposition lists not matching every sentence).** The lists were rebuilt from the sentences actually carrying each token; a sentence-by-sentence check is for the next fact-check.
2. **Critic 42 (collapse Table 18.4 to a paragraph).** Kept as a two-row table because the authoring guide asks for a compact table with the exact mode names.
3. **Critic 43(a) (list of new role titles for the integrators).** The role titles were replaced by titles already in the profiles (engineering lead, third-party risk manager, architecture board, procurement, legal counsel); the 20 MW hall, the 2 MW share, the 0.70 load factor and the 5 J per token are assumptions and are stated as such in the chapter. `docs/EXAMPLE_ORGANISATIONS.md` is unchanged.
4. **Critic 37 (cross-reference to *AI Environment*, Chapter 18 for share numbers).** Given as a pointer only; the content of that chapter was not read.
5. **Critic 20(d), the process disclaimer.** Recast as "a full-text search found"; the search itself was not re-run.
6. **Critic 1 and 3 request an explicit falsifier for T0.** Given for the present step only; a falsifier for the movement across generations belongs to Chapters 1 and 26.

## 8. For the integrators and other chapter owners

1. Chapter 19's commits swept my in-progress files into its history. The final chapter text and this file may be uncommitted; I did not commit or push.
2. Chapter 17 treats the Swedish connection sequence; this chapter gives one sentence and a pointer. Chapter 19 defines the reporting scheme and the Renewable Energy Factor; this chapter points to it. Chapter 22 treats the reporting duty and the GHG Protocol accounting; this chapter keeps only what the supply argument needs.
3. Chapter 25 must fix Nordvik's electricity area (SE1 to SE4). Identifiers used: SRD-HM-1801 and SRD-NR-1801. Chapter 15's measured joules per token should replace the assumed 5 J (range 2 to 10 J shown).
4. Chapters 1 and 26: T0 is stated as tested only at its present step and open; T3 as tested only for durations and open. Chapter 26 should use these words or revise them with evidence.
5. *AI Environment*, Chapter 10 is used only for the rebound as a conclusion of the series, *AI Governance*, Chapter 2 only for the usage modes, and *AI Environment*, Chapter 18 only as a pointer.
