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
