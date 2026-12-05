# Cross-fixes from the Chapter 18 agent (fix/D)

As of 2026-12-05. For the owners of the files named. Evidence is in `research/claims_18_d.md`, addendum D-fix (C18-F01 to F10).

## Chapter 17 (`docs/17_establishing_a_data_centre.md`)

1. **Line 52, "6,000 of 8,150 MW, a table of a different date".** Not supported. The national table ("Statistik per 1 november 2026", reviewed 2026-11-10, source 911) and the area table (reviewed 2026-11-10, source 912) carry the same review date. The area table gives data centres 500 + 1,650 + 6,000 = 8,150 MW and gives 50 MW more to "other use" (100 + 400 + 800 + 550 = 1,850 against 1,800 MW nationally); both use totals are 26,700 MW; a third Svk page (913) gives 26,650 MW applied for use; the pages round to the nearest 50 MW. Correct text: "(6,000 of 8,150 MW in the area table, 50 MW below the national table of 8,200 MW; Svk does not explain the difference, and both pages were reviewed on 2026-11-10)". Chapter 18 now says the same: unexplained, not a different date, not rounding of a total.
2. **Line 52, "close to 30 per cent of the national peak of about 25,000 MW".** The source (910) says "Sveriges nuvarande högsta effektuttag uppskattas till omkring 25 000 MW". Label it "highest withdrawal (högsta effektuttag), about 25,000 MW (Svenska kraftnät, 2026)" and add a clause that Chapter 18 uses a different quantity, the peak load of February 2025 of 22,500 MW (a Svk slide of November 2025, source 990), and that the two shares are not comparable. Note that page 913 calls the same 25,000 MW "topplasttimmen i Sverige cirka 25 000 MW" (peak hour); the two Svk wordings are for one 2026 figure, the 22,500 MW is a different year.
3. **Line 115, "a maximum consumption just over 25,000 MW".** Label it as Norway's ("maksimale effektforbruket i Norge litt over 25 000 MW", Statnett 2026-11-09, source 932), so that it is not read as Sweden's figure; add that it is a different quantity from Sweden's highest withdrawal.
4. **Denmark (lines 92, 115).** Re-verified against the three Energinet releases (938: pause 2026-03-02 to 2026-06-03; 939: allocation resumed 2026-11-13, 17 GW more consumption incl. signed agreements against 12 GW, "kategori 3 og 4 ... meget vanskeligt"; 941: 2026-11-30 "kan ikke finde plads til nye projekter i kategori 3 og 4, før transmissionsnettet er udbygget"). Chapter 17's wording agrees. One caution: 939 says the model was approved by "et bredt flertal i Folketinget" in October; approval of the TSO-DSO-BNA product by Forsyningstilsynet was still "usikkerhed" on 2026-11-13.
5. **Svk pause (line 54).** Re-verified: 910 gives the threshold as 50 MW or more "i effektuttag per enskild elanvändare", until 2027-06-30, about 2,750 MW directly and about 6,900 MW possibly affected. Chapter 17 agrees.

## Chapter 25 (`docs/25_practice_nordvik_and_hansa.md`), line 109

Chapter 25 assumes SE3 and cites "6,000 MW ... about 73% of Svenska kraftnät's transmission queue for data centres". The 73% is 6,000 of 8,150 MW (the area table), against 8,200 MW in the national table (6,000 of 8,200 is 73.2%; both round to 73%). No change needed; if the sentence is touched, add "(area table; the national table gives 8,200 MW)". Chapter 25's 3 MW reservation is below the 50 MW per user of the Svk pause of 2026-12-03, and Chapter 18 says so.

## Chapter 19 (`docs/19_heat_reuse.md` or its file name)

Chapter 18 now says Article 12 of Directive (EU) 2023/1791 uses "power demand of the installed information technology (IT) of at least 500kW" and Delegated Regulation (EU) 2024/1364 Article 1 uses "installed information technology power demand of at least 500 kW", while Article 26 uses "total rated energy input". Chapter 19 should use the same terms for each (D7). The German bill 21/8027 (§ 12(3) and (5) EnEfG as amended) uses "installierte Leistung der Informationstechnik ab 1 Megawatt" and "ab 50 Kilowatt" for management systems, and its new § 11 (printed paper of 2026-09-16, source 3320) sets minimum shares of reused energy (10, 15, 20 per cent by commissioning date) and a PUE of 1.2 for new data centres; Chapter 19 may cite the same printed paper.

## Chapters 1, 24 and 26 (T3)

Chapter 18 now uses the T3 wording of the brief and the verdict "consistent for the reported United States lead times, not tested here for European connection and equipment durations, and open for T3 as stated"; T0 "open: consistent in named grid areas, not tested for prevented capacity". `docs/BOOK_BLUEPRINT.md:16` still says "Chips are replaced in quarters" (coordinator-owned).

## Item 12 (coordinator-owned)
`docs/BOOK_BLUEPRINT.md:16` and Chapters 1 and 26 keep the old T0/T3 wording. Chapter 18 now gives one verdict per thesis: T0 open (consistent in named grid areas, not tested for prevented capacity); T3 open (consistent for United States lead times, not tested for European durations or for the comparison with chips). Chapter 17 line 52 should also not compute a share on 25,000 MW without saying page 913 calls it the peak hour and the 22,500 MW of the slide is not the sum of area peaks.
