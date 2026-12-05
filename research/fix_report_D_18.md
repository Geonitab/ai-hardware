# Fix report, Chapter 18 (energy supply), fix/D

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
