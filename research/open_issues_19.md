# Open issues, Chapter 19 (heat reuse and efficiency)

As of 2026-12-04. Written with the chapter draft `docs/19_heat_reuse_and_efficiency.md`. Round 2 prose count 6,380 words by the counting rule in section 9 (round 1: 6,860). Section 10 records round 2.

## 1. Unresolved status (stated as such in the chapter)

1. **Rating-scheme delegated act, C(2026) 3472 final.** The Commission's page and one law-firm note call it proposed and in scrutiny; another note says adopted. No Official Journal publication, objection or entry into force found. The chapter says "adopted by the Commission, transmitted, not yet law" and labels the 15 August 2027 label date *expected*.
2. **Prop. 2026/27:20** (Sweden, 2026-11-19, proposed in force 2027-04-01): Riksdag decision not found; the chapter says "proposal, not adopted". The Riksdag database also lags SFS (Fjärrvärmelag header "t.o.m. SFS 2022:334"); SFS 2023 to 2026 amendments were not searched. A Regelrådet snippet (bemyndigande in 18 §, parts in force 2026-07-01 and 2027-01-01) was not opened.
3. **German bill Drucksache 21/8027**: submitted 2026-09-16; first reading and hearing on 2026-10-05 only from a search summary; not enacted as far as shown. Cabinet date 2026-06-24 (CMS) against 2026-07-10 (other source); the chapter does not state a cabinet date.
4. **Finnish act** (data-centre electricity tax class, 1 July 2026): Statute Book number not obtained; the Tax Administration page says the move was made.
5. **Commission proposal on minimum performance standards**: consultation until 2026-12-14, proposal planned Q2 2027; content undecided.

## 2. Conflicts between ledger rows (how the chapter handles them)

| Item | Values | Chapter treatment |
|---|---|---|
| Odense homes and energy | Meta 2018: 100,000 MWh, about 6,900 homes (C19-B17); Ramboll: 215,000 MWh, 12,000+ homes (B16, C27); Alfa Laval 2026: 100,000 MWh, 7,000 homes (B30); press: 11,000 households per Fjernvarme Fyn 2025 (B18); Meta opening year 2019 (Ramboll) against 2020 scheduled (Meta) | All four quoted with sources; no delivered figure claimed; opening year not stated |
| Telia, Helsinki | 7,000 homes or offices (B08) against 14,000 apartments, rising to 28,000 (B10) | Telia's count as delivered per operator; Helen's as potential |
| Stockholm apartments | 11,000 (Exergi page, B02) against 30,000 and over 100 GWh for 2022 (B03) | Both in the table limitation; GWh and 1.5 % used |
| Mäntsälä data-centre size | 15 MW (Sitra, B19) against 75 MW (search result only) | 15 MW with the caveat |
| EU reuse share | about 1.8 % (COM(2026) 500, A20) against about 1.9 % and ERF 0.019 (first technical report, C29); eu-LISA "EU average" ERF 0.02 (B34, E5) | Both Commission figures given with sources; eu-LISA figure not used |
| Average PUE | 1.3625 (EU, energy-weighted, 2024), 1.54 (Uptime 2025), 1.52 (Uptime 2026); 1.36 capacity-weighted Uptime figure (Update 518) not read | First three used, with the warning not to subtract them; 1.36 Uptime figure not used |
| Reuse-benefit figure in the rating memorandum | 20 % (March 2026 draft) against 50 % (transmitted) | Both given; the 4 million households figure labelled *speculation* (basis untraced) |
| Review date of the rating regulation | 31 March 2029 (draft) against 31 December 2028 (transmitted) | Both given |
| ERF scope sentence in EN 50600-4-6 | iteh: ERF reflects the efficiency of the reuse process outside the data centre; BSI summary: the opposite | Conflict stated, not resolved |
| Bahnhof Thule | 1.6 MW heat from 1.2 MW cooling with COP 3.0 (B06): the figures do not close (1.6 / 3.0 = 0.53 MW electricity, so 1.07 MW source heat, not 1.2) | Design values quoted as stated; the table notes the COP is stated, not measured; no arithmetic made on it except "a third of the heat as electricity" at COP 3.0 |
| Hamina heat pump | 5 MW against 7.5 MW in press; Google page gives none | No MW stated |
| BET study percentages | Row C19-C33 says 11.4 % and 14.1 % "of the data-centre heat"; its limitation says the percentages are of the region's heat (14,800 GWh) | Percentages dropped; 4.3 TWh and the qualitative finding used |
| EnEfG new-data-centre threshold | Commission report (C19-C32): over 300 kW; statute row (C19-D33) states no threshold | Threshold not stated in the chapter |
| Swedish energy tax rate | 36.0 öre per kWh for 2022 (memo) and in the statute as amended by Lag 2025:1357; equal figures of different years | Both given as dated; not linked; "year of the rate not checked" flagged in the table |
| 4.5 TWh third-party waste heat (Ei, 2023) against 4,748 GWh recovered industrial waste heat (Energiföretagen, 2024) | Different year and boundary | Both given, not as a series |

## 3. Bibliography duplicates and collisions for the integrators

- Same address, different numbers inside Chapter 19: 1920 and 1951 (Exergi page); 1921 and 1950 (Stockholm case study); 1928 and 1958 (Ramboll Odense, two URL forms); 1933 and 1959 (Google Hamina); 1955 and 1971 (Energiföretagen deck); 1914 and 1963 (EED); 1979 and 1986 (Commission news of 2026-09-21). The chapter cites 1920, 1921, 1928, 1933, 1955 and 1971, 1914, 1979. `renumber_sources` should merge the pairs and the writer of Chapter 19 should not be asked to renumber.
- Same address as Chapter 18 sources (from `integrate_refs.py` in the throwaway copy): 1915 = 1831, 1916 = 1801, 1918 = 1803, 1976 = 1880. Merge on integration.
- Labels the tool derives are poor for undated entries and one multi-author entry: 1920 "Stockholm Exergi (n.d.), n.d.", 1925, 1928, 1931, 1932, 1935, 1938, 1941 (author field carries "(n.d.)" or a note), 1985 "Bang & U. and Bjerre", 1922 "European Commission, n.d." (Smart Cities Marketplace). The fragments should be tidied by the integrators (author field without "(n.d.)"). The chapter uses the tool's labels as derived.
- Sources 1956, 1957, 1970, 1986, 1987, 1989 to 1999 are not cited by this chapter. No new source was numbered in the 1989 to 1999 range.

## 4. Ledger rows not used

- **A:** C19-A30 (recitals 85, 87, 101, 105); the PUE 1.6 to 1.2 sentence of C19-A38.
- **B:** C19-B34 (eu-LISA 0.02, no sample); C19-B32 (duplicate of B12); B09's tax claim is used only as "Telia reports".
- **C:** C19-C02 (vendor definition of W-number), C19-C11 (Hyvönen 35 °C outlet air, 67 % of electricity as heat; the 67 % appears only through the derivation in the heat-pump section), C19-C14 (45 °C in radiator buildings), C19-C22 (revenue highest in winter), C19-C32 (Commission description of EnEfG), C19-C38 (Ei PM 2024 background), C19-C24 to C28 (duplicates of B01, B04, B03, B16, B20 in other numbers), **C19-C39 (placeholder, not used)**.
- **D:** C19-D07 (90 to 140 TWh potential, dropped for length), D09 (price publication, 5 §), D10 and D11 (Prisdialogen, transparency platform), D17 (plan for non-efficient systems; summarised in one line), D21 (recital on KPIs), D30 (Danish Act 2606, title only), D37 (Ei link to the cost-benefit act).

## 5. Rows used with care (the quote came through a summariser or an extract: re-check before print)

C19-A03 and A04 (ISO 30134-2 edition and scope), A07 (ISO 30134-5 scope: accelerator servers excluded; the strongest verified point on IT-side metrics), A08, A09, A11, A15, A39; C19-C01 to C08 (ASHRAE via Upsite, Lenovo, NVIDIA, Facilities Dive, Compass); C19-C21 to C23 (Hyvönen, Wahlroos abstract); C19-D20 (Energimyndigheten page), D24 (Skatteverket item), D35 and D36 (Bundestag and Commission pages). The chapter marks the ISO entries as "read on the ISO committee pages, not in the standards" and the ASHRAE classes as "reported by a trade source".

## 6. Not verified or dropped

1. ISO/IEC 30134-2:2026 equations and the rule for reused energy; ISO/IEC 30134-1, -3, -6, -7 titles; EN 50600-4-2, 4-3, 4-9 titles. The ERF-excludes-heat-pump-electricity claim (C19-C39) is not made: the chapter says no primary document opened settles whether pump electricity outside the handover point counts anywhere.
2. Green Grid WP#29 (ERE), WP#32 (CUE), WP#49 (PUE): ERE formula from a secondary review (source 1909); CUE equation not verified beyond ISO's "ratio" wording.
3. ASHRAE TC 9.9 and OCP documents; NVIDIA GB200 coolant specification; **return temperatures of direct-to-chip systems** (the worked example treats 40 °C as an assumption).
4. Swedish district heating supply and return temperatures; monthly absorption profile of any network (the example's seasonal shares are assumptions); share of the year a network can absorb heat; the Hamina CEO remark; Fortum's 75 % annual use figure.
5. Kajaani delivered output after May 2026; Microsoft's own 2026 schedule; Odense metered delivery; Hamina operation in 2025; Hattersheim delivery; Westville delivery; Tallaght MW.
6. Danish ministerial answer (2022) and the Energistyrelsen tally (year unconfirmed, paywalled); Danish Act 2606 tax text; Apple Viborg, Google Fredericia; the Uptime count of about 60 European projects; Stockholm Exergi 2025 annual report figures (about 2 % recovered heat from snippets); GlobalConnect, atNorth, Bahnhof Pionen.
7. Whether data-centre heat is "waste heat" in the sense of the Renewable Energy Directive (EED Article 26(1) criteria): not checked; the chapter says the Article 26(1) criteria do not oblige a network to take data-centre heat.
8. "Total rated energy input" (EED 26(6), 26(7)(d)) is undefined in the Directive; the Swedish bill uses "installed power" and the Commission's recommendation on Article 26 (Recommendation (EU) 2024/2395, seen only in a search) was not opened.
9. Whether any Member State has published the Article 26(12) data (not searched). EnEfG § 16 (undertakings above 2.5 GWh) not read.
10. The Swedish consultant estimate of data-centre electricity (2.8 to 3.2 TWh in 2022; 4.0 to 4.4 TWh by 2025) mixes years with the 2024 district heating deliveries in the chapter's scale check (5.6 to 6.4 %); flagged in the text as the book's arithmetic with different years. Chapter 18 owns the data-centre share of electricity.
11. The Stockholm "removal of the rebate reduced the incentive" statement (C19-B05) is a case-study statement, not checked against a statute or a study; the chapter says so.
12. No peer-reviewed author arguing the "marketing device" position was found; the chapter says the counter-position is built from scale figures.

## 7. Judgement calls for the editor

- The chapter states 22 to 27 % as the supported range of heat-pump electricity share. The 22 to 25 % comes from the catalogue values (COP 4.52 and 3.95) and 27 % from the Finnish model's implied annual COP (3.7, derived); a third at COP 3.0 is a design value of one Stockholm case.
- The worked example's assumptions (20 MW load, PUE 1.2, 80 % capture, 40 °C return, three seasons with 60/28/12 % shares, a 50 % acceptance cap, EUR 24 per MWh) are marked as assumptions. The 24 EUR/MWh is derived from the Stockholm EUR 190,000 per MW with an assumed 8,000 hours (the ledger's own derivation, C19-C25). Heat-pump capital cost is catalogue planning value for industrial heat and excludes connection.
- ERE equal under both pump boundaries is the book's algebra from the forms in sources 1907, 1909 and 1915; the ERE form comes from a secondary review. The example's PUE and ERF under the two placements are derived values, not reported ones.
- Inference flagged as the book's: a seller of heat is not a "fjärrvärmeföretag"; liquid-cooling heat that needs a pump is not "prima värme"; "the statute is not the binding constraint" (a reading of Ei's finding).
- "Speculation" label on the Commission's four-million-households figure is for untraced basis, not a challenge to the Commission.
- Section "What the evidence supports for T4" is the chapter's conclusions section for rubric item 17; the seven numbered propositions precede it and each carries an invisible HTML comment with ledger IDs.
- No Level 0 to 4 delegation language is used; "decides" does not occur for a system.

## 8. Proposition to ledger trace

| Proposition | Ledger IDs |
|---|---|
| 1 No metric reports joules per token | C19-A01, A04, A07, A08, A12, A13, A14, A15 |
| 2 Reuse outside the boundary leaves PUE unchanged and lowers ERE | C19-A02, A09, A10, A11, A33, A34, C30 |
| 3 Heat pump needed, adds 22 to 27 % electricity | C19-C03, C04, C05, C09, C10, C12, C13, C15, C16, C17, C18, C19, C20 |
| 4 Few delivered, many planned figures | C19-B01 to B35 (table), C19-C27, C28 |
| 5 Economics turn on heat to electricity price ratio | C19-B01, B04, B07, B20, B25, C18, C21, C23, C25, D28 |
| 6 Seasonality and distance limit uptake | C19-A20, B27, B28, B29, C29, C31, C33, C34 |
| 7 Law makes reuse conditional on feasibility and a sink | C19-A21 to A29, A32 to A39, D01 to D06, D08, D12 to D16, D18 to D20, D22 to D29, D31 to D36 |

## 9. Counting rule

Prose words are counted after removing fenced code, table lines, the figure line, inline citations, HTML comments and the Sources section; headings, list items, the research-question box and bold labels are counted.

## 10. Round 2 (critic_19_r1, factcheck_19_r1)

**Changed.** T4 restated in three parts and used in the research question, answer in brief, T4 section and Summary: reuse reduces the heat a district's plants must produce; not shown to lower the data centre's own electricity demand (the 210.2 GWh is an assumption of the example); a pump on the same connection raises the combined demand (29.9 GWh a year, 4.57 MW, about 19 % of the 24 MW input, derived). Primary energy and emissions stated as not computed (no ledger row for a displaced plant or a marginal electricity source); boiler sentence deleted. Counter-position restated with four legs (scale, additionality, operator margin, physics) and answered or conceded. ERF compared like with like (23.5 % among reusers, size averages 0.20 to 0.26; C19-C29, C31). Grades: Stockholm case study E4; Mäntsälä "reported by an undated Sitra page", not "delivered"; Bahnhof inconsistency in Limitation; Rjukan and Val d'Europe kept as direct-use counterexamples; heat-pump claim limited to networks at 70 C or above; the Lenovo tier corrected (80 to 85 % is the middle tier, supply 27 to 32 C, so the 40 C return is now above the supply); sensitivity on summer share and heat price (Espoo EUR 14.3 to 50) added to chapter and appendix script; Fjärrvärmelag status stated as current to SFS 2022:334; search scope for "no Swedish reuse duty found in force" stated; Summary stripped of new claims. Cut from 6,860 to about 6,380 words: Swedish and Finnish tax detail, taxonomy, coolant rows (ASHRAE, 4GDH), Uptime PUE means, RISE scale check (Chapter 18 owns it), Danish price-cap prose, Ingeniøren 1938, Falsafi.

**Fact-check corrections applied:** Lenovo tiers; Swedish tax rate (now only "abolished 1 July 2023"; the 36.0 öre is labelled 2026 and recalculated from 2027); Exergi "invites contact"; DENEFF wording; Lag 2025:570 3 § and 4 §; Helen "in return" and Telia 14,000 apartments as Helen's page states; EnEfG share dates; Tallaght; Val d'Europe; Capes/Haddon sentence deleted with the CES passage; Article 12(4) wording; Article 26(1)(b); Ei translation marked "own translation"; "mostly air-cooled" dropped; Borealis year dropped; Drucksache date now "Bundestag notice of 2026-09-17"; Prop. 2026/27:20 4 a § named as in the act on cost-benefit analyses (2014:268); "Commission" no longer attributed to the technical report; "survey" for Wahlroos dropped with the sentence.

**Bibliography fragments.** Edited: 1908 title, 1909 (Ray 2010, arXiv:1208.0593), 1929 title, 1937 title, 1941 (Gross 2021), 1972 note, 1985 (Bjerre Milling Eriksen). Duplicate lines deleted: 1950, 1951, 1956, 1958, 1959 (bibliography_19_c), 1963, 1971 (bibliography_19_d), 1986 (bibliography_19_b). Ledger rows that cite a deleted number map as: 1950 to 1921; 1951 to 1920; 1956 to 1960; 1958 to 1928; 1959 to 1933; 1963 to 1914; 1971 to 1955; 1986 to 1979. Cited-in-draft but dropped from the chapter in round 2 (fragment lines kept, uncited): 1911, 1913, 1919, 1938, 1941, 1943, 1944, 1946, 1954, 1967, 1984; the integrators' renumbering removes uncited entries.

**Ledger errors found by the fact-check, for the ledger owners:** C19-C04 (Lenovo columns: 95 to 100 % is Gold, 80 to 85 % is Silver, 70 % is Bronze); C19-C08 (the 40 C remark is LiquidStack's; "chillers not going away" is the article author's); C19-B07 and B08 (Helen: 14,000 apartments is current consumption of the Telia heat, not a potential); C19-B25 (Tallaght apartments connect in early 2025); C19-B35 (page names no heat pump); C19-D23 (36.0 öre is the 2022 rate); C19-B01 (no "on request" on the Exergi page); C19-B29 (survey percentages are obstacles named by all respondents).

**Objections not accepted or only partly accepted (reasons).**
1. Critic item 4(i) asserts that displaced heat in Stockholm and Helsinki is largely CHP, incineration or biomass. No ledger row supports it, so the chapter states the additionality leg conditionally and says what evidence would settle it.
2. Critic item 2 offers computing a bounded net with stated plants. Not done: it would need plant efficiencies and an electricity emission factor that are in no ledger row; the chapter says "not computed".
3. Critic item 18 asks for the transposition deadline of the Directive (11 October 2025): not in a ledger row and not verified here; left out.
4. Critic item 20 asks to move the two legal readings to a conclusions section: kept in place under a heading that marks them as the chapter's readings.
5. Critic item 34: the usage-mode table stays as the book's reading, with the training sentence labelled *speculation*.
6. Fact-check: Patterson et al. year left at 2013 (conference year, as the ledger); the PDF shows a 2011 copyright mark; confirm before print.
7. Word cut is about 480 words, below the 600 to 900 requested, because round 2 added the additionality leg, the connection-capacity line, the like-for-like ERF and the sensitivities.

## 11. Round 3 (critic_19_r2, factcheck_19_r2)

**Changed.** T4 stated once in three parts in the opening (with "net energy use" read as the heat the district's plants must produce) and in the same three parts in the question, the answer in brief, the T4 section and the Summary, each with a verdict: sink open (consistent, untested); district heat production supported where a network takes the heat (one delivered case, Stockholm, plus arithmetic); own electricity demand not shown to fall, the pump's added electricity supported, the net sign settled only by assumed inputs (non-IT overhead 35.0 GWh at PUE 1.2 against 29.9 GWh of pump electricity, so a saving of 85 per cent of the whole overhead would be needed to offset it). Additionality answered with the chapter's own inequality f_heat > f_elec / COP (0.22 at COP 4.5), no new numbers; the physics leg is conceded; "What remains" no longer claims a rebuttal on system effect. Delivered cases defined once: Stockholm and Telia delivered; Mäntsälä "reported" on a Sitra page published 18 October 2019 (archived), graded E5 (figures not attributed to a named operator or measurement). Heat price: EUR 24 is the 8,000-hour reading; the second reading EUR 29 at the example's 6,541 equivalent hours gives break-even EUR 131, revenue EUR 3.90 million, margins 2.41 and -0.91 million, payback 9.7 years; proposition 5, the cost text, the YAML and the appendix script show both. Summary: "quoted for effect" removed; speculation label tied to the conditional future state; Ei inference replaced by a statement that the finding concerns industrial heat; readings in the Directive and Germany paragraphs labelled; "gains cooling, tax or reputation" removed; "from the forms in , and" repaired; 24 MW called the average facility input; size-class ERF averages given as 0.10 to 0.26 (0.20 to 0.26 above 1 MW); ITUE/TUE row "measured in January 2011"; Kauniainen removed; Val d'Europe sentence fixed; Borealis "reported 2025"; the March 2026 draft "20 per cent" clause removed (no source number); Tallaght "estimated" and "carbon emissions"; Swedish tax refund wording; fleet ERF "sites that report no reuse".

**Bibliography fragments edited:** 1910 (DOI and pages), 1920, 1922, 1925, 1928, 1931, 1935 (organisation author without "(n.d.)"), 1921 (title order, integrator note resolved), 1927 (page title), 1932 (Sitra 2019, published 18 October 2019), 1977 (notice title), 1985 (author field "Bang, U. & Bjerre Milling Eriksen, K." so the label reads "Bang & Bjerre Milling Eriksen"; full headline; note deleted), 1988 (page title). Labels for undated pages remain "Name, n.d." because those pages show no date.

**Ledger corrections for the ledger owners:** C19-B03 and B04 should read E4 (company-originated figures in a case study; C19-C25 already does); C19-B19 should read E5 and note the page date 18 October 2019; C19-C10 is a secondary statement in a peer-reviewed article (E2 for the article, not for the figure); C19-A38 and the draft memorandum (Ares(2026)3247482) have no source number, so the 20 per cent comparison is not used.

**Not changed, with reason.** The diagram PNG is not rendered (instruction of round 1; render with `bookengine run check_mermaid_diagrams --write-missing`). The Directive transposition deadline is still not stated (no ledger row; one `fetch_eu_law` check would settle it). Prop. 2026/27:20 "in committee" is not stated (the status page has no source number). Patterson et al. stays 2013 (Crossref, ISC 2013 proceedings). The legal readings stay in the body under labels (critic N8 asked for labels or a move; labels were chosen). Prose is 6,630 words (round 2: 6,380); the rise is the required additions.
