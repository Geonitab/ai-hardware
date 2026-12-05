# Fix notes C, Chapter 16 (2026-12-05)
## Changed
- Intro: T3 reworded to the lead's wording; summary and verdict (What this means) say T3 is supported for grid-scale equipment, rest open.
- D1: "NVIDIA states that it has shipped; no delivery count is public" in Answer in brief, Table 16.1, summary; the 17 November 2026 statement added with source 125 (racks at CoreWeave, Google Cloud, Azure, OCI, Nebius).
- Profiles: datasheet defines MaxLPS only (footnote); MaxP and MaxQ undefined. The old text said none defined.
- F2: Proposition 6 now states once: 4 x 110 kW = 440 kW nameplate; three required = 330 kW (SuperPOD, source 626); N+N per that document; three of four is N+1 at shelf level (book's arithmetic); neither is load; MaxP 227 kW.
- I4/F10: Nordvik has no data centre today; candidate site dormant (Chapter 25); class A reading is for the supplier hall (Nordvik section, SRD-NR-1601 subject and comment).
- Law: Article 12(1) of 2023/1791 requires Member States to make Annex VII information public (old text listed contents not verified); 2015/2193 Art 2(1) verified (1 MW to under 50 MW); 2024/1364 Arts 1, 3 verified. Annexes not retrievable.
- Stale source numbers in CALC-16-01 comments replaced with book numbers.
- Sources added: 626, 125, 3280 (fragment research/bibliography_fix_C_16.md); 860 (Roach) no longer cited, remove at renumber.
- Length: 7,283 to 6,994 (prose2), by cuts in Props 2, 4, 5, 6, 7 and the summary; no argument or evidence row dropped.
## Verified (2026-12-05)
- 839 FAQ table: GB200 120 kW, GB300 135 kW "designed rack power". 840 datasheet: MaxP 227, MaxQ 187, MaxLPS 156 kW, 45 C inlet. 841: four shelves, 110 kW, six 18.3 kW PSUs, two 100 A whips at 415-480 V AC. 149: about 120 kW, eight shelves, N+N, 33 kW. Press release 17 Nov 2026 text confirmed.
## Not verified
- Oracle release 906 (extract); MaxLPS blog figure label conflict; Annexes.
## Cross-fixes
- Chapter 12 line 48: cites 626 correctly; add "N+N per NVIDIA" and point to Chapter 16 for 440/330. Chapters 4, 15: point to Chapter 16 for 135 and 156/187/227 kW. Chapter 13: its 125/90 kW and the blog's 136/101 kW are the MaxLPS blog (3280), which labels 136/101 as Vera Rubin in text and GB300 in figure.
## Diagram
- diagram_16 passes validate_diagram_readability; .mmd unchanged.

# Round 2 (2026-12-05), critic items 21-30 and editor rows
Prose2: 6,994 -> 6,986 (ceiling 7,000), additions paid by cuts of repetition in the abstract, summary, Props 1-7 and the Nordvik/Hansa text.
## Applied
- 21 (T3): opening says "buildings last decades" is the book's premise, not sourced; verdict, What this means and Summary now say grid-scale equipment is slower than a chip generation and T3 is open for the hall (no source for hall time to power or hall life). Lead-time paragraph says so too.
- 22 (GB200 year): NVIDIA's 2024 kept for the statement of shipment (source 842); lead-time paragraph states "more than two generations if 2024, about two if 2025 (Chapter 15's year of first availability or sale reported)" and that cadence evidence is NVIDIA only. The 2025 vs 2024 question could not be settled from a second source, so no "general availability 2025" claim was added. Cross-fix: Chapter 15 Table 15.2 row GB200 NVL72 is 2025 by its own D2 definition; no change needed if the column is labelled as D2 says.
- 23 (class A): critic confirmed: 41 kW x 157 cfm/kW = 6,437 cfm = 3.4 tiles of 1,900 cfm and above ASHRAE's 5,000 cfm for 40-50 kW. 41 kW is kept as the vendor-supported maximum (40.8 kW design guide) with the condition stated (abstract, Prop 3, step 2, YAML airflow fields, summary, What this means). "best-in-class" removed.
- 24 (feed): whips: two 100 A per shelf at 415-480 V AC (source 841, verified earlier); if three-phase, about 72 kW per whip, about 575 kW for eight whips, 2.5 x MaxP; at 80 per cent derating about 115 kW per shelf, near the 110 kW rating (book's arithmetic, phase count not stated in the text opened). Reconciled: upstream capacity is sized from the class load (227 kW MaxP, class C 250 kW) and the connection from the whips (about 500 kW), supplier to state permitted draw; labelled the book's judgement. N+N is NVIDIA's SuperPOD wording (626), N+1 at shelf level is the book's arithmetic; both kept, neither resolved by a source (the guide names no scheme). YAML feed_basis rewritten.
- 25 (annexes): fetch_eu_law returns articles only; Annexes of 2023/1791 and 2024/1364 not retrievable. Removed the claims about water input, refrigerant items and what the Regulation does not ask for; steps 6 and 8 reworded as unverified. 2024/573 Annex IV 7(d) kept, marked as read earlier and not re-opened, wording doubt stated. Art. 3 of 2024/1364 re-read: reporting of Annex I and II information annually (verified).
- 26 (reservation): conditional wording ("if a hall cannot be rebuilt per generation") in abstract, What this means, summary; megawatt route and "costs routes and space, not equipment" labelled the book's judgement, no cost source; class D *expected*.
- 27 (2.9): stated as 2.9 to 3.2 (120 or 132 kW); "mostly from 72 GPUs" now "indicatively mostly GPU count" in abstract, Prop 2, summary.
- 28 (Table 16.3): caption states the dates differ (US rows Q2 2025); YAML basis "United States, Q2 2025, E5" with european_figure: pending; counter-position notes the 10-week easing is the same quarter.
- 29 (11 to 29): first sentence leads with the like-for-like 2.9 to 3.2; 11 to 29 given as the extreme pair with inputs named (120 vs 11; 227 MaxP vs 7.8); Prop 1 heading no longer says "order of magnitude".
- 30 (source 3280): left as cited; it exists in research/bibliography_fix_C_16.md, in my range; the lead integrates it (audit reports it missing until then).
- Editor: "decides" -> "sets"/"determines" (lines 98, 184 heading, 285); "best-in-class" removed; captions of Tables 16.1, 16.2 (and 16.3) now end "Sources: as cited in the rows." Figure 16.1 caption unchanged (form accepted).
- Cross-chapter: item 3 (Chapter 14's 140 kW) belongs to Chapter 14; Chapter 16 does not carry it.
## Rejected
- None rejected. Item 22 partly: no source found to state "GA 2025" so only the conditional wording was used.
## Checks
format_citations --check: only 3280 (pending integration); audit_references, validate_figure_captions, validate_diagram_readability: no findings for file 16. .mmd unchanged.
