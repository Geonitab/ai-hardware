# Fix report D, Chapter 17 (2026-12-05)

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
