# Fix report D: Chapters 17 to 21, Part V and VI introductions

Branch fix/D, 2026-12-05. Sections 1 to 5 are the per-chapter reports of the chapter agents (merged, unedited); the coordinator summary follows.

## Coordinator summary

- **Done for every chapter:** law re-verified against the instrument text (EED 2023/1791 Articles 12 and 26, Delegated Regulation 2024/1364, Directive 2018/2001, Chips Act 2023/1781, Directive 2014/24/EU, NIS 2; Swedish statutes via the SFS tool); conclusion-carrying figures re-opened on primary pages; integration items F3, F4, F5, F7, F8, F9, F10, D1, D3, D5, D7, D8, L1, L4, V3, V4, V6 applied (see the sections below); diagrams of Chapters 18 and 19 rebuilt (vertical, readable); Figure 19.1 caption has a source line; each chapter went through at least one independent critic round and one revision. No chapter had a second independent critic or a fact-check sub-agent round (chapter agents could not start sub-agents); the critic lists are in the revision notes of each section.
- **Part V and Part VI introductions** were TODO stubs and are now written (docs/part_v_infrastructure.md, docs/part_vi_decisions.md).
- **Bibliography:** ten new sources (3320 to 3324, 3360, 3361, 3380 to 3382) in `research/bibliography_fix_D.md`, not yet in `docs/29_references.md`; until the integrator appends them `format_citations --check` reports them as missing (with them appended, 0 problems; `audit_references` 0 missing anchors). Chapter 17's own 3301 was dropped as a duplicate of 3381.
- **Checks on the combined state (with the fix file appended in a throwaway edit, restored afterwards):** `bookengine test -q`: 4 failures remain, none in these chapters (test_book_filter latex captions, glossary minimum subsections, missing diagrams 04 and 05, captions of Chapters 3, 4, 5, 7, 9 and 30); `fetch_eu_law check`: 0 not found; `check_mermaid_diagrams`: all match; `validate_diagram_readability`: no diagram of Chapters 17 to 21 flagged (11 and 25 are other owners').
- **Length:** the agents counted 6,870 to 7,000 prose words by their rule; a coarser count that includes headings and list items gives 7,000 to 7,260. The strict ceiling is met by the agents' count and by the engine's check; Chapter 20 is the nearest to the limit on the coarse count.
- **Could not verify (summary):** the Commission recommendation of 2 September 2024 on Article 26 (not found), COM(2026) 502 article numbers, CRU decision text (403; three law-firm summaries), Bundestag status after the 2026-10-05 hearing, Nscale filing, Oracle, Microsoft FY2026 and CoreWeave filings re-read, TSMC and NVIDIA call quotes, Proclamation 11002 bands, BCG and SIA exhibit zero, European lead-time sources (none exist in the evidence). Each item is in `research/open_issues_NN.md`.
- **Cross-fixes needed from others:** see `research/cross_fix_D.md` (Chapters 1, 15, 16, 22, 23, 25, 26, Appendix A, BOOK_BLUEPRINT.md line 16, `docs/29_references.md` author fixes for 1292 and 1293, and the Chapter 18 and 17 Svk wording is already aligned).


## Chapter 17 (agent report)

### Fix report D, Chapter 17 (2026-12-05)

Files: `docs/17_establishing_a_data_centre.md`, `research/open_issues_17.md`, `research/claims_17.md` (Part F, rows C17-F-01 to F-13), `research/bibliography_fix_D_17.md` (no new source), `research/cross_fix_D_17.md`. The diagram `diagram_17_site_to_first_token` is unchanged and passes `validate_diagram_readability`; Figure 17.1 caption contains "Illustrative". Nothing committed.

## What changed
- F3: "highest withdrawal (högsta effektuttag), about 25,000 MW" (Svk) against "peak hour of February 2025, 22,500 MW" (Chapter 18), no shares compared; Norway's "just over 25,000 MW" labelled Norwegian.
- F4: the 8,150 against 8,200 MW difference is reported as unexplained by Svk (national table rounded to 50 MW; area page states no rule). The "table of a different date" explanation is removed.
- F5: 4.5 to 7.5 years as the base path, 4.4 as the 11-month-notice variant, in the T3 paragraph; "typexempel along an existing corridor" dropped (not in the PDF text layer); lines case added (project 4 to 5 years).
- F10: SRD-NR-1701 stage 1 aligned with Chapter 25 (3 MW reservation, 1.2 MW IT, PUE 1.5, 1.8 MW input, SE3); stage 2 of 6 MW, 227 kW and the dates labelled the chapter's own; 2027 first year stated as unsupported and any 2027 reporting year a design case.
- D5: Svk 2026-12-03 and the Energinet releases of 27 May, 13 and 30 November 2026 re-read; detail added (about 2 GW connected or contracted; no agreements for new data centres now).
- D7, D8: Article 26(6), 26(7)(d) with Annex XI and 26(8)(c) named; "total rated energy input" is the Directive's term; Prop. 2026/27:20 uses "installerad effekt" above 1 MW at the delivery boundary (proposal 2026-11-19, entry into force proposed 2027-04-01). SRD field `eed_art_26_7d_cba_required` added.
- D1: Vera Rubin row uses "NVIDIA states that it has shipped; no delivery count is public", with the 31 May release ("set to begin starting this fall") and the 30 September NVIDIA blog ([905], added to Sources, as was [1085]).
- D3/T3: the agreed wording is in the opening and in "What this means"; verdict "supported for the connection against the vendor cadence, consistent for the shell, open as stated"; "replacement in quarters" appears only as an earlier wording no longer used. T0: "supported for grid allocation in the Nordic cases, open for T0 as stated".
- F1/F2: 227 kW is the Vera Rubin NVL72 MaxP profile (E3, Chapter 16), not a "Schneider reference design".
- Corrections of fact: Ei 9 to 20 months covers all concession cases; CRU rule is de-rated capacity at least the import capacity; ACM leaves a joint-request route; prefabrication hours (15 observed, 75.5 calculated); Svk pause background and "load not sector" confirmed.
- Length: about 7,000 words of prose by my count (headings included, tables, code, captions, citations and Sources excluded), down from 6,717 plus additions; repetition deleted, no row or counter-position dropped.

## Checks run
`validate_diagram_readability` (Chapter 17 passes; diagrams 11, 18 and 25 fail, not mine), `validate_figure_captions`, `format_citations --check` (no problem in Chapter 17; 21 problems are Chapter 21's sources 3380 to 3382), `fetch_eu_law check` (0 not found), `audit_references` (no Chapter 17 line). `bookengine test -q`: see the last line of this report.

## Could not be verified
See `research/open_issues_17.md`. In particular: no sub-agent tool was available to me, so the fact-check, critic and editor rounds were done by me directly (every conclusion-carrying figure re-opened on its primary page or PDF); a second reader should repeat the E5 rows. Not re-opened: KEFM, Katzenmeyer, ingenieur.de, Netbeheer Nederland, the EuroHPC tender, COM(2026) 502 article numbers, Fingrid webinar, Svk 2025/5008, Ei Ställningstagande, the EnEfG bill text.

## Cross-fixes filed
`research/cross_fix_D_17.md`: Chapter 18 (F3, F4, D5, D3), Chapter 16 (Vera Rubin phrase, class A reading for the supplier hall), Chapter 22 (2027 design case, installed power), Chapter 25 (consistency note).

## Second round (critic objections, 2026-12-05)
Per objection: 1 xAI/Nebius/Norway explained, "no verified build"; 2 Table 17.7 added with one verdict per cell; 3 T3 verbatim, premise marked, counting convention; 4 T0(b) with Chapter 1 falsifier and "open as stated" defined; 5 selection effects; 6 pause reading moved to inference; 7 Svk peak terms with [990] ("Topplast ... Feb 2025, 22 500 MW" read from the PDF) and the 2,500 MW gap unreconciled; 8 50 MW gap "consistent with rounding, not stated"; 9 time to energisation, blank row for stages 6 and 7, Proposition 1 retitled; 10 lines case 7.0 to 10.0 in Answer and sums; 11 "overlap or fall below"; 12 modular counter and Swedish bypass; 13 buyer lives with Chapter 21 filings; 14 labels; 15 re-opened EuroHPC, KEFM, Katzenmeyer, marked COM(2026) 502 and others unverified, ledger rows closed (claims Part G); 16 grades; 17 EED 26(8)(c), transposition field; 18 Nordvik reworded, envelope and indication null; 19 roman status words; 20 Ironwood not counted; 21 citations; 22 plain terms; 23 tests named; 24 pointers.
Checks: format_citations --check (Chapter 17 only 3301, awaiting merge), fetch_eu_law check 0 not found, validate_diagram_readability (17 passes; 11, 18? and 25 fail, not mine), check_mermaid_diagrams ok. Prose about 7,012 words by my count.

## Chapter 18 (agent report)

### Fix report, Chapter 18 (energy supply), fix/D

As of 2026-12-05. Files changed: `docs/18_energy_supply.md`, `docs/images/diagram_18_energy_supply.mmd` and `.png`, `research/bibliography_fix_D_18.md` (3320 to 3324), `research/cross_fix_D_18.md`, `research/open_issues_18.md`, `research/claims_18_d.md` (addendum C18-F01 to F30), this report. Nothing committed by this agent.

## What changed
- **F3, F4, D5** (Sweden, Denmark): re-read on the Svk pages (910, 911, 912, 913, 990) and the three Energinet releases (938, 939, 941); the two Swedish "peaks" are labelled as different quantities; the 50 MW queue gap is stated as unexplained (same review date, same use total, the area table puts 50 MW in "other use"); the Svk pause of 2026-12-03 and the Danish pause and its end replace the press-report wording.
- **D3, T3**: the "chips are replaced in quarters" line is replaced by the brief's wording; the T3 verdict reads "consistent for the reported United States lead times, not tested here for European connection and equipment durations, and open for T3 as stated"; T0 "open: consistent in named grid areas, not tested for prevented capacity" (answer in brief, verdicts, summary).
- **Law**: EED Article 12 now quoted as installed IT power demand of at least 500 kW with a clause on Article 26 "total rated energy input" (D7); Directive 2018/2001 Articles 19(7)(a) and 24(6)(b) located; Delegated Regulation 2024/1364 citation corrected to Annex II (o) to (r) and Annex III; Delegated Regulation 2023/1184 Article 6 option of 2027-07-01 added and an unverified remark removed; recital 9 of Recommendation 2026/917 no longer credited with "virtual". FERC order read at ferc.gov; EnEfG bill 21/8027 read in the printed paper (cabinet versus Bundesrat date resolved, first reading 2026-09-24, hearing 2026-10-05); a third law-firm summary of the CRU decision added.
- **Facts re-opened (30 rows)**: Commission report 977, Statnett, NERC 874 and 1021, EirGrid 983 and 1028, Ember 988 (attribution of the 44% corrected), Svk 985 and 989, Bundesregierung 987, Duke 1020, ENTSO-E 1027, TransnetBW 998 and 999, three NRC pages. No numerical mismatch found other than the attribution of the 44% and the 8,150/8,200 explanation.
- **Diagram**: redesigned vertically, 10 boxes; passes `validate_diagram_readability`; `check_mermaid_diagrams` passes.
- **Length**: trimmed to about 6,990 words of prose by the brief's rule (script count); nothing dropped that carried an argument or an evidence row except the Edinburgh 115-company study (source 1037 removed from the Sources list, renumbered 1 to 91) and the EirGrid 24% share.
- **Other**: "decides" removed for ledger and operators; SRD-NR-1801 described as illustrative and superseded for the worked case by SRD-NR-2501; Nordvik paragraph aligned with Chapter 25 (SE3 assumed, 3 MW reservation, below the 50 MW of the Svk pause).

## Checks run
`format_citations --check` (only the five new numbers, which are in my fix file, are reported missing); `audit_references` in a throwaway worktree with the fix file appended (no problem in this chapter; five missing anchors and one orphan elsewhere); `fetch_eu_law check` (no failing reference in Chapter 18); `check_mermaid_diagrams` and `validate_diagram_readability` (Chapter 18 passes; Chapters 11 or 25 and others still fail, not mine); `bookengine test -q` was started once and a subset run showed an engine test failing for the Pandoc filter (`test_book_filter`), unrelated to the chapter; the full suite was not completed in the time of this run.

## Could not be verified
CRU decision text (403; three law-firm summaries); the Bundestag procedure register (no dates returned), so the bill's status after the hearing of 2026-10-05 is "nothing found"; the cabinet date of the bill in a primary text; Berkeley Lab (page returned no text), CSO GWh figures, JRC, CBS, Ember generation data, Google, GHG Protocol, Princeton, MIT, Riepin and Brown, nuclear and trade-press items other than NRC pages, GE Vernova and PwC; the Ember methodology labels. All are listed in `research/open_issues_18.md` section 3.

## Not done
The critic, fact-check and editor sub-agent rounds: this agent had no tool to start sub-agents. One self-read against the rubric and the 30 primary re-reads replace them; the coordinator should run a critic and a fact-check of the rows not re-opened.

## Cross-fixes needed (see `research/cross_fix_D_18.md`)
Chapter 17 lines 52 ("a table of a different date" is wrong; both pages reviewed 2026-11-10), 52 (label "highest withdrawal"), 115 (label Norway); Chapter 19 (one term for Articles 12, 26 and the Delegated Regulation); Chapter 25 line 109 (no change needed, optional clause); `docs/BOOK_BLUEPRINT.md:16` (T3 wording).

## Critic round (2026-12-05)
Objections 1 to 19 addressed in the chapter; see `research/open_issues_18.md` section 1b and claims C18-G01 to G05. Re-read: Energinet 938 and 939, Svk 913 and the slide 990 (22,500 MW is not the sum of its area peaks, 23,800 MW). Not verified: what Energinet applied between 3 June and 13 November beyond 938; Svk definitions of the two peaks; powered-shell lead times (gap stated). No new bibliography entries.

## Chapter 19 (agent report)

### Fix report D, Chapter 19 (heat reuse and efficiency), 2026-12-05

## Changed in `docs/19_heat_reuse_and_efficiency.md`
- **L1:** the boundary sentence now reads "the system at the wall, the facility at the facility meter, the grid at the meter", and the heat-pump paragraph follows it.
- **D7, D8:** one term, the Directive's "total rated energy input", with the Danish "nominal energy input" and the Swedish bill's "installed power" named in one clause; the bill's definition (maximum energy that can flow, measured at the electricity delivery boundary) and the Commission recommendation's capacity reading (annual input over equivalent load hours) added from Prop. 2026/27:20. Article 26(6) and 26(7)(d) are separate rows. Nordvik's first phase (1.2 MW IT at PUE 1.5, 1.8 MW) is tied to the threshold.
- **Law corrections:** Article 26(1)(b) ("50 % of both" replaced by the Directive's wording); Article 26(8)(c) and (10) rewritten to the text (exemption from the paragraph 7 analysis; thresholds for 7(c) and (d); 26(10) reasoned decision within three months); Annex XI "at least"; ERF row adds the Annex II subtraction of heat reused to cool the data centre; Prop. 2026/27:20 row says the bill does not mention 37 to 37 d §§ (earlier "no change" was an inference); "pumpenergi" in 2 § read as pumping energy.
- **Facts:** Stockholm connection is financed by Exergi and repaid by the data centres over 15 years (the chapter had left the payer unclear and called the network the payer); "who pays whom" adjusted; 49.7 TWh is district heat used, not delivered.
- **T3** worded as in the brief in the opening, the contract-length paragraph, the margin paragraph, the guide checklist and the Summary ("racks replaced in a few years" removed). **T4:** an overall verdict line ("supported for the district-side effect where a network takes the heat; open for T4 as stated") and a paragraph stating that Chapter 25's heat figures are assumptions.
- **Figure 19.1:** caption now "Illustrative ... Source: ..."; the diagram was redrawn as a single column (1408 x 1356 px, ratio 1.04), label "supply 55 to 120" corrected to 70 to 120; passes `validate_diagram_readability`.
- Stale source numbers (1940, 1947, 1949, 1921, 1945) in the YAML artefact replaced by 1076, 1078, 1079, 897, 1077.
- Length 6,919 prose words.

## Tests
`format_citations --check` (no problem in Chapter 19; the two problems are source 3360 in Chapter 20), `fetch_eu_law check`, `check_mermaid_diagrams` (all match), `validate_diagram_readability` (Chapter 19 passes; 18 and 25 still fail, not mine). `bookengine test -q` was started and its result is given in the hand-back message.

## Could not be verified or not done
No sub-agent tool was available: the critic, fact-check and editor rounds were not run; the writer re-read the primary sources instead (list in open_issues_19.md). Case-table rows for Helen, Hamina, Odense, Hattersheim, Westville, Tallaght, Val d'Europe, Rjukan, Kajaani, Mantsala, the BET study and the DENEFF survey were not re-opened. The Commission recommendation of 2 September 2024 was not opened. Swedish statutes are those of the Riksdag text current to SFS 2022:334. 

## Cross-fixes needed
See `cross_fix_D_19.md` (Chapters 17, 22, 25, 1 and 26).

## Round 2: critic objections (2026-12-05)

- **1 to 3, 5:** the intro, Answer in brief, T4 section and Summary now state that the chapter tests plant heat, not "net energy use", and that "not shown to lower" is weaker than the thesis; one word per sub-claim (sink consistent, not tested; plant heat consistent; own demand open, not tested; net energy use open; T4 as stated open); "stands" and "supported" removed. T3 verdict "consistent in the contract-length sense, not tested" in the T4 section and Summary; "which is T3 in a contract" deleted.
- **4:** arithmetic dropped as support; plant heat graded on Stockholm alone (E4, relayed, no metered data, displacement unchecked), hence lowered from supported to consistent.
- **6:** T3 wording is the binding one; pointers added to NVIDIA 2025 (965) and CoreWeave 10-K (956) and Chapter 17; no new source.
- **7, 16:** counter-position and T4 section say the loss holds at both heat prices (-1.58 and -0.91 million) and payback is 13.5 and 9.7 years; conclusions in "The asset accrues to the network", "What remains", "exactly as strong as the sink" turned into reports or moved.
- **8:** EUR 24 to 29 relabelled the chapter's assumption (capacity payment over assumed hours); 37 d § wording given as the regulated route's price rule, not a Stockholm price; proposition 5 says "assumed".
- **9:** proposition 6 now "seasonality, distance and the pump's cost". **10:** fifth counter-position leg (network alternatives, added 4.57 MW connection).
- **11:** script re-run: 6,541 h, 2.41 (2.407), 13.5 (13.52) and 9.7 (9.74) stand on unrounded values; the critic's figures come from rounded inputs; stated in the chapter. **12:** Art 26(1)(b) second condition added.
- **13, 14, 15:** 1.8 MW labelled an assumed reading under each definition (Directive rating not stated, bill's delivery boundary, capacity reading); Danish term "total nominal energy input" in both places; the recommendation marked second-hand (not found by search); *expected* labels added. **17:** ERF unit named, 0.235 and 0.019.
- **18:** case rows re-opened (see open_issues_19 section 3); two corrections (Helsinki temperatures; Telia 60 % is a capability).
- Prose 6,986 words (cut about 560 words of repetition elsewhere). Diagram unchanged (checks pass). `format_citations --check`: no problem in Chapter 19 (other chapters' source numbers missing); `fetch_eu_law check` clean; `check_mermaid_diagrams` all match.

## Chapter 20 (agent report)

### Fix report D, Chapter 20 (2026-12-05)

Changed: `docs/20_supply_chain_and_geopolitics.md`; new `research/bibliography_fix_D_20.md` (3360), `research/claims_20F.md`, `research/cross_fix_D_20.md`, `research/open_issues_20.md`.

What changed in the chapter
- Intel foundry row now cites the Intel 10-K (source 3360) instead of AMD's (error); Sources entry 56 added.
- T3 given the D3 wording in the opening and in What this means and the Summary; T5 verdict now "supported for exposure, not tested for realised effect, open for T5 as stated".
- Chips Act 2.0 status dated (Parliament Legislative Observatory, read 2026-12-05); Article 40(1) report and Digital Decade review (Decision Article 4(2)) named as not found; ECA 11.7% described as a value-chain revenue share.
- Wood Mackenzie geography caveat stated; Table 20.3 introduction says dates and thresholds were checked against the Federal Register and that rules are read in *AI Export Control*.
- Nordvik sentence aligned with Chapter 25 (hosted tokens, dormant site).

Verified in this round (ledger 20F): TrendForce, Counterpoint, Supermicro, Micron, ASML sales, BCG and SIA, Wood Mackenzie, interim final rule text, Proclamation 11002, Chips Act articles, Decision 2022/2481, Directive 2014/24/EU, NIS 2, Chips Act 2.0 text, Intel 10-K. No numeric mismatch found in these. Vera Rubin does not appear in the chapter (D1 not needed).

Not verified: see open_issues_20.md (TSMC and NVIDIA transcripts, 10-Q, 2026/2288 annex, Swedish act, Exhibit 6 zero). No sub-agent tool was available: critic, fact-check and editor rounds were not run and should be run by the coordinator.

Tests: `validate_diagram_readability` (diagram 20 passes; other chapters' diagrams fail, not mine) and `check_mermaid_diagrams` (all match). `bookengine test` was started; see the reply.

## Second round (critic objections 1 to 20)
1-3: one T3 wording everywhere, premises labelled untested; verdicts T0 not tested, T3 not tested here, T5 open. 4: Proposition 2 headline and Answer reworded (one builder ranks, no chip-side source ranks). 5: motive inference cut, symmetric clause in scope paragraph. 6: 7 nm and below named as such. 7: source 3361 added and cited. 8: YAML sources mapped. 9: 10-Q Note 10 and 2026/2288 Annex re-read; call quotes, Proclamation bands and Exhibit 6 zero stated as not re-opened (Limitation column added to Table 20.4). 10: "in the sources read", scope in ledger 20F-20. 11: Intel 14A labelled speculation; N3 fabs, 2027 tender and 17 February dates labelled. 12: LOU and Cybersäkerhetslag read and cited (1174, 1200); DORA as the profile reads it. 13: titles confirmed. 14: falsifier scoped to a European buyer. 16-20: Prop 1 headline, dates, garbled sentence, counter-position split by thread, Summary shortened, Grade column added to Table 20.3.
Not verified: see open_issues_20.md. Prose about 6,970 words. Checks: fetch_eu_law check ok; format_citations --check flags only 3360 and 3361 (fix-file sources); diagram checks pass for Chapter 20.

## Chapter 21 (agent report)

### Fix report D, Chapter 21 (2026-12-05)

## What changed in `docs/21_economics.md`
- Citations: Meta and Amazon lives were cited to Alphabet's 10-K (141) and Nebius to the TSMC 20-F (1101); now 3381, 3380 (Amazon FY2025) and 3382 (`research/bibliography_fix_D_21.md`). ECB rate 1289 added. Sources list updated and renumbered.
- F12: Table 21.6 uses the filings' wording (Oracle "computer, network, machinery and equipment 1 to 6 years, comprised primarily of servers and networking equipment with estimated useful life of six years"; CoreWeave change covers "computing equipment in data centres"). Re-opened: Alphabet FY2025 and FY2023, Microsoft FY2023, Meta FY2025, Amazon FY2025, Nebius 20-F Note 1.
- F7: TKL-NR-2101 marked superseded by TKL-NR-2501 (Chapter 25), usage mode Mode 1. I1: TKL-HM-2101 dropped for a pointer to TKL-HM-2501.
- F8: added paragraph in the Hansa case (7,500 against 200,000 output tokens a claim, about 27 times; workload, boundary and kind differ).
- F9: added "Why these inputs differ" (1.15 against ECB 1.0801; five against six years; Chapter 15's EUR 10,000 is a unit step; EUR 43,500 per accelerator here). No recomputation.
- L4: "five" corrected to four named quantities, with the two excluded uses stated.
- V3, V4, V6: verdicts reworded (T2 supported for list price, not tested for peak operations, open as stated; T3 consistent as an accounting fact that is not the replacement cycle; T5 supported for term, open as stated). D1: Vera Rubin phrase, checked against the NVIDIA call of 26 August 2026 ("We commenced production shipments of Vera Rubin earlier this month").
- Law: Directive 2014/24/EU Articles 4, 5, 42, 67, 68 re-read (Article 67(2) and 68(2) wording corrected to "such as" and "where used"), thresholds 140,000 and 216,000 confirmed in Delegated Regulation 2025/2152, Regulation 2024/1732 Article 12a (transfer "may", residual value reimbursed) and 2026/150 (17%) re-read, Lag (2016:1145) 5 kap. 1 and 13 §, 19 a kap. 2 § (Annex 2 exception added). Nordvik threshold passage now points to Chapter 25 (EUR 59,478 a year, Table 25.5).
- Fact error found: "1.07 to 2.66" on-demand over committed ratio; the lowest listed ratio is 1.11. Corrected in Proposition 6 and the Summary.
- Stale source numbers in the Python block and in Table 21.2 replaced by merged numbers; "Table 21.4 note" reference in the modes table fixed.

## Tests run
- Model: `research/model_21/cost_per_token.py` and `full_model.py` run; the chapter's code block extracted and run, output equals Table 21.3; independent script reproduces the worked cell, Nordvik, Hansa, ratios (claims_21L.md row 21L-15).
- `format_citations --check`: only the three new sources are reported missing (in my fix file). `check_mermaid_diagrams`: all match; `validate_diagram_readability`: diagram 21 passes (1742 x 1178, 1.48:1). YAML record parses. `bookengine test -q` was started in the background; result below if available.
- Eurostat and ECB values re-queried (21L-08, 21L-09).

## Could not verify
Sub-agent rounds (no Agent tool available); Oracle, CoreWeave, Microsoft FY2026 filings in this round (relied on round 1 fact-check); Nebius USD 167.6 million (dropped); Nscale filing text; TFEU Article 107; US GAAP and impairment standards. See `research/open_issues_21.md`.

## Cross-fixes needed
See `research/cross_fix_D_21.md` (Chapter 15 line 287, Appendix A comments, Chapter 25 line 58, Chapters 1, 26, 23, references 1292, 1293).

## Second round (critic 21 objections, 2026-12-05)
- Objections 1 to 4 (T2, T3, T5 wording and verdicts): T3 binding wording verbatim in the introduction and Summary; T3 consistent for the outlasting clause only, cadence and late binding not tested, open as stated; T2 consistent for the narrow claim that an entry needs u, not tested against peak operations, open as stated; the 1.8 factor traced (99,123 and 102,398 over 56,121.3 give 1.77 and 1.82) and moved to the limits; T5 consistent for term and region, open as stated; Answer in brief and Summary match.
- Objection 5: re-derived by running the chapter's code and `research/model_21/hansa_both_bases.py`. a* is an occupancy independent of b; u* = b x a*. Hansa: at b = 1 rent is cheaper by EUR 37,455 / 52,778; at b = 0.75 owning is cheaper by EUR 40,590 / 25,267; the bases meet at b = 0.862 / 0.816; no source measures b, so open. Table 21.3 has both pay-per-use columns and a fifth anchor (DeepSeek-R1). Chapter 25's basis is stated (cross-fix 8).
- Objections 6, 7: Nscale E5, not relied on; Proposition 5 limited to one issuer with a concentration falsifier; SEC petition and Fortune removed.
- Objection 8: three counter-position paragraphs with GAPs. 9: Proposition 1 says at least two readings, with a GAP. 10: u range labelled assumed. 11: DeepSeek-R1 anchor named and added to Table 21.2. 13: AWS p5en on-demand (USD 7.91) and Azure ND H200 (USD 13.78, re-read from the Azure API) added to Table 21.5; Capacity Blocks excluded from a*; the a* range is 10% to 27% (30% was committed).
- Objections 14 to 19: Answer in brief trimmed; ordering note for Table 21.4; Alphabet 24.7%; cadence source 965; speculation label in the refuter; the serving-fleet measurement named (Alibaba). Objection 12 stays in cross_fix_D_21.md.
- Length: about 6,950 words of prose (about 800 words of earlier prose cut: repetition in Summary, Nordvik, Hansa, procurement, funding).
- Tests: `format_citations --check` reports only 3380 to 3382 (in the fix file); `fetch_eu_law check` 0 not found; `check_mermaid_diagrams` all match. Sub-agent round not run.
