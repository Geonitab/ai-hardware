# Fact-check, Chapter 22, round 3 (2026-12-04)

Chapter: `docs/22_law_regulation_and_reporting.md` at HEAD (edit 0b2ecea on revision 6e7bc14). Diffed against 6e7bc14~1 (the text checked in round 2): about 80 changed hunks, all changed sentences read against sources below. Line numbers are the file's.
Sources re-opened this session: `fetch_eu_law get` Directive 2023/1791 (consolidated 20260805) Arts 12, 26, 33, 34, 36; `fetch_eu_law sfs get` Ellagen 4 kap. 1, 2, 5, 8, 8 a §§; Miljöprövningsförordningen 21 kap. 8-11, 16 §§; Miljöbalken 2 kap. 2, 3, 7 §§, 9 kap. 6 §; PBL 4 kap. 2 §, 9 kap. 3 §; Lag (2025:570) 3, 7 §§; Cybersäkerhetslag 1 kap. 1, 7 §§, 2 kap. 3, 5, 6, 8 §§; Prop. 2026/27:20 (regeringen.se PDF); Council ST 13443/26, 13444/26 and ADD 1, 16007/26; Guidelines C(2025) 7719 (PDF); AI Act consolidated 02024R1689-20260727 (Arts 2, 3, 51-54, 97, 101, 111, 113, Annex XI); Delegated Reg 2024/1364; Directive 2026/470; Directive 2013/34/EU consolidated (Art 40a); Delegated Reg 2026/1563 (ESRS E1-7, E1-8, E3-4); CRA Arts 13, 14, 69, Annex III; NIS 2; Reg 2024/2690 Annex 5.1.2(d); ESPR Art 79(1); NVIDIA H100 page; Commission energy page; data.riksdagen.se.

## A. Round-2 defects: fixed or not

| Item | Where now | Result |
|---|---|---|
| B1 stray comma | l.67 "(U held at 0.5)." | FIXED |
| B2 Scope 2 is E1-8 | l.89, l.295 | FIXED (E1-7 energy para 26, E1-8 para 30(a), E3-4 para 16 verified) |
| B3 "operation in 2023" inferred | l.79 | FIXED (Art 3(1) of 2024/1364 "calendar year immediately preceding the reporting year" verified) |
| B4 dense BF16 is the book's halving | l.54 | FIXED (page prints 1,979 BF16 and 3,958 FP8 only, "* With sparsity"; SXM column) |
| B6 "placed on the market before 11 December 2027" | l.151 | FIXED (Art 69(2), (3) verified) |
| B7 "does not follow" | l.102 | FIXED |
| B30 label 2201 | l.23 etc., Sources 4, docs/29_references.md l.35, research/bibliography_22.md l.1 | FIXED (all "European Union (2024)"; `format_citations --check`: 0 problems) |
| Reply claims N1-N8 (tally, T3, Art 26(6), CRA, 1 MW arithmetic, Ellagen 4 kap. 5 §) | l.98-108, 137-143, 167-177 | FIXED, see section B |

## B. Changed or added sentences and Propositions 4, 5, 8

| Location | Sentence (short) | Ledger row | Verdict | Exact correction |
|---|---|---|---|---|
| l.3 | Implementing Reg 2024/2690, NIS 2, makes supplier diversification a documented criterion | 22D-31 | MATCH | Annex 5.1.2(d) "the ability of the relevant entities to diversify sources of supply and limit vendor lock-in, where applicable" |
| l.15 | label definitions; decided instrument with date is expected, no co-legislator position is speculation | n/a | MATCH | book's own rule; cross-reference to AI Governance Ch. 22 UNVERIFIABLE here |
| l.38 | Art 52(1) two weeks; Guidelines read notification before training ends | 22A-10 | MATCH | |
| l.40 | Art 51(3) delegation; power "until at least 1 August 2029" | 22A-43 | MATCH | Art 97(2): five years from 1 August 2024, tacitly extended |
| l.42 | Art 101: 3 % or EUR 15 million, whichever is higher; Art 111(3) by 2 Aug 2027 | 22A-04, 22A-37 | MATCH | |
| l.46-48 | 10^23 criterion, "imperfect proxy", one third / replacement values, synthetic data, red-teaming, 30 %, "independently of floating-point precision" | 22A-18..25 | MATCH | Guidelines paras 16, 17, 60, 61, 117, 119, 120, 122 |
| l.50 | Hooker; Sastry; Arts 51(1)(a), (b), 52(2), 51(3) | 22A-42, 22A-47 | MATCH | unchanged since R2 |
| l.54-67 | H100 989 / 1,979 / 3,958; table; 10^1.18; 67 % | 22A-46 | MATCH | arithmetic re-run in R2, unchanged |
| l.75 | Art 12(1), 12(3), 12(4) wording | 22B-03, 22B-04 | MATCH | |
| l.77 | E_IT summed over every UPS, E_DC before supply transfer switchgear, 15 Sept 2024 / 15 May yearly | 22B-12 | MATCH (minor) | Regulation's text reads "uninterruptible power system (UPS)"; chapter says "uninterruptible power supply". Optional: "uninterruptible power system" |
| l.79 | 770 sites, 36 %, six Member States none, 70.1 %, PUE 1.36, WUE 0.58, REF 0.86, colocation | 22B-17 | MATCH | COM(2026) 500 text confirmed ("weighted average"; 1.3625) |
| l.81 | 21 Sep 2026 adoption; Art 34(6) two months + two; classes A at most 1.15 to G above 1.9; WUE A at most 0.1 to G above 1.0; flag; labels from 15 Aug 2027; review by 31 Dec 2028 incl. ICT indicators; consultation to 14 Dec 2026, proposal Q2 2027 | 22B-19..23 | MATCH | Art 34(6) of Directive; ADD 1 tables; Art 3, Art 6(d) of act; energy page |
| l.89 | 2026/470: EUR 450 million and 1,000 employees; transposition 19 Mar 2027; financial years from 1 Jan 2027; Prop. 21; taxonomy 8.1 | 22C-01..07 | MATCH | in-force date 18 March 2026 carried from R2 |
| l.100 | Art 26(6) "total rated energy input exceeding 1 MW ... unless ... assessment referred to in paragraph 7"; para does not say new or existing; 26(7)(d) "newly planned or substantially refurbished" | 22B-27 | MATCH | text re-read |
| l.100 | Recommendation and bill read rated input as theoretical maximum | 22B-35 | MATCH | Prop. 2026/27:20 comment to 2 §: "ett teoretiskt maximum ... Mätpunkten vid elleveransgränsen" |
| l.102 | transposition due 11 Oct 2025 | 22B-26 | MATCH | Art 36(1) |
| l.102 | Recommendation quote "applies to all operating data centres above 1 MW ..." | 22B-34 | MATCH | carried from R2 |
| l.102 | bill "of 19 November 2026, submitted on 24 November"; "not fully in line with the wording" | 22B-35 | MATCH (note) | Bill s. 72: "inte helt i linje med direktivets ordalydelse". The English in quotation marks is the book's translation; optional "(the book's translation)" as at l.141 |
| l.102 | new 4 a § in lag (2014:268), from 1 April 2027; text; analysis conditional; duty only for sites built or rebuilt; no duty to locate near a sink | 22B-34 | MATCH | bill 2.4, 4 a § and comment; s. 5.4 "Regeringens förslag: Datacenter som har utfört en kostnads-nyttoanalys och ... mer än 1 megawatt"; "fortfarande fri att välja en plats" |
| l.102 | motions open to 9 Dec 2026, undecided | 22B-36 | MATCH | see section C |
| l.104 | lag (2014:268) has no data-centre rule; none found in Swedish texts read | 22B-37 | MATCH (negative) | text search of 2014:268, MB, PBL, MPF, Ellag: no "datacent" |
| l.106 | 1 MW = 0.74 MW IT at PUE 1.36; 0.67 MW at 1.5 | n/a | MATCH | 1/1.36 = 0.735; 1/1.5 = 0.667 |
| l.108 | 67 of 770, about 1.8 %, 36 % sample, "may not be fully representative", known projects in Member States that reported none, no breakdown of the 67 | 22B-17 | MATCH | COM(2026) 500 fn 39 |
| l.112 | Prop. 5 statement | n/a | MATCH | consistent with l.139 |
| l.118-134 | calendar rows and labels | various | MATCH | AI Act Art 113(b), (c); Art 101 from 2 Aug 2026; EED Art 36(1); Cybersäkerhetslag 15 Jan 2026; CRA 11 Sep 2026; ESPR Art 79(1)(a)(i) servers to 31 Dec 2026; Cybersäkerhetsförordning provisions in force 2027-01-01; 111(3); labels 15 Aug 2027; Q4 2027; 11 Dec 2027 |
| l.135 | CADA: Q4 2027 target, 24 April 2026 roadmap, partial compromise, Parliament position 27 April 2027 | 22D-47 | MATCH | 16007/26 points 3, 4 and l.83. "No Council position" is an inference from absence, as in R2 |
| l.137 | four clocks; Art 26(7)(d) cost-benefit analysis, planning-stage; no measured duration | 22B-27, 22D-60 | MATCH | |
| l.139 | five duties on institutions, all late or pending; 2.5, about 16, about 15, about 13, more than 13 months; Annex III 2 Aug 2026 to 2 Dec 2027 | 22D-65 | MISMATCH (minor) | 15 May 2024 to 1 July 2025 is 13.5 months and ledger 22D-65 says "about 13.5". Replace "about 13 months late" with "about 13.5 months late". Other intervals verified: 31 Dec 2023 to 14 Mar 2024 = 2.5; 15 May 2025 to 21 Sep 2026 = 16.2; 17 Oct 2024 to 15 Jan 2026 = 14.9; 11 Oct 2025 to 4 Dec 2026 = 13.8 |
| l.141 | AI Continent Action Plan "often lies upwards of 48 months"; Svenska kraftnät 29 April 2026; Art 13 12 months; application 12 to 18 months | 22D-43, 22D-64 | MATCH | 16007/26 point at l.271 ("from 12 to 18 months from the date of entry into force"); others as R2 |
| l.143 | T3 open | n/a | MATCH | book's reading |
| l.149 | NIS 2 Annex I point 8, Arts 6(30), 6(31), 2(1), 26(1)(b), 21(1)-(2) incl. "the physical environment of those systems", (d) direct suppliers; proposal at committee stage | 22D-31, 22D-63 | MATCH | |
| l.151 | CRA 3(1), (2), recital 12, Annex III item 13-15, Art 13(8), 13(19), Annex I Part II, Art 14, Art 69(2), (3); ENISA SRP | 22D-33..35 | MATCH | Art 69(2), (3) text read |
| l.157-165 | Prop. 7: Art 40a thresholds EUR 200 million subsidiary and branch, EUR 450 million Union turnover for each of last two years; extension assessment by 30 April 2031; EnEfG 1.2-1.3 and 300 kW; Art 2(1)(a); Art 54 ten years; open-source exemption | 22C-09, 22B-36, 22A-21 | MATCH | Directive 2026/470 Art 6(1)(c) assessment, report by 30 April 2031 (it also covers third-country undertakings operating directly into the market); Art 54(3)(b) "10 years", 54(6) exemption "shall not apply to ... systemic risks" |
| l.169 | Prop. 8 statement: no data-centre timeline or priority; three general clocks | 22D-60 | MATCH | no "datacent" in the statutes read |
| l.171 | Lag (2025:570) 3 §, 7 §, in force 1 July 2025; Energy Agency 15 May 2026; Cybersäkerhetslag "delvis", 1 kap. 1, 7 §§, 2 kap. 5, 6, 8 §§ (24 h, 72 h, one month) | 22B-31, 22B-33, 22D-20 | MATCH | 2 kap. 6 §: 24 h for trusted-service providers, otherwise 72 h; one month final report (8 §) |
| l.173 | MB 2 kap. 2, 3, 7 §§, 9 kap. 6 §; MPF 21 kap. 8-11 §§ permit above 20 MW, notification above 500 kW; 16 § above 10 MW; backup engines excluded from notification only | 22D-57, 22D-58 | MATCH | 21 kap. 10 § "mer än 20 megawatt"; 11 § "mer än 500 kilowatt", exclusion for "stationär förbränningsmotor avsedd endast som reservaggregat"; 16 § "mer än 10 megawatt"; no "datacent" |
| l.175 | PBL 4 kap. 2 §, 9 kap. 3 §; Ellag 4 kap. 1, 2 §§; 4 kap. 5 § (two years only "endast" if necessary or special reasons); no queue rule | 22D-59, 22D-60 | MATCH | 4 kap. 5 § text exact |
| l.175 | "A time plan is required (4 kap. 8, 8 a §§)" | 22D-60 | MISMATCH (minor) | 8 § requires the time plan; 8 a § requires distribution network companies to give information on how the request is handled within three months and at least quarterly. Replace with "A time plan is required (4 kap. 8 §), and distribution network companies must report progress within three months and then quarterly (8 a §)". Same wording as ledger 22D-60 |
| l.183 | architect conclusions | n/a | MATCH | book's own |
| l.200-215, 220-267 | guide steps, YAML | n/a | MATCH | E_IT, E_DC, W_IN, 1,200 kW x 1.5 = 1.8 MW verified; cross-references (Chapters 19, 23, 24, 25, Appendix A) UNVERIFIABLE here |
| l.281-296 | registers | n/a | MATCH | 1,000 H100-hours = 1.78 x 10^21; 3.33 x 10^22 / 1.78 x 10^21 = 18.7; 512 x 2,160 x 1.78 x 10^18 = 1.97 x 10^24; profile facts as R2 |
| l.307-311 | Summary: 5.6 x 10^6 H100-hours, about half at dense FP8, 16 months late, 67 data centres 1.8 %, T3, T4, T5, reach | 22A-46, 22D-65, 22B-17 | MATCH | all agree with body and ledger |
| Editor flags | l.3 wording; "Wave 2" (not in text); Ellagen 4 kap. 5 § "relies on the ledger" | 22D-60 | RESOLVED | 4 kap. 5 § re-read in this session |

## C. Open items since the morning

- Prop. 2026/27:20 and :21: no change. data.riksdagen.se (HE0320, HE0321): bordlagd and inlämnad 24 Nov, hänvisad 25 Nov, motionstid slutar 9 Dec 2026; no committee report listed (latest betänkanden 1 Dec 2026, unrelated). Chapter wording correct.
- Rating act C(2026) 3472: no change. Cellar `latest 32024R1364` still 02024R1364-20240517; Commission energy page unchanged (consultation until 14 December, proposal Q2 2027); web search finds no objection, extension or OJ publication (law-firm notes only). Chapter wording ("adopted and not shown to be in force") stands. Notification date still not found.
- CADA 16007/26 unchanged (26 Nov). NIS 2 simplification (2026/0012) not re-opened since R2 (same day); unchanged as far as found.

## D. Citations and Sources

93 inline citations: every number is in the chapter's Sources and every Sources entry (53) is cited. `format_citations --check`: 0 problems. `audit_references`: 0 malformed, 0 missing anchors. The chapter's short labels follow the engine's convention (Author, Year) against docs/29_references.md; years agree in every case; 2207 reads "n.d." as in the references file.

## E. Unverifiable this round

Series cross-references (Chapters 2, 19, 23, 24, 25, Appendix A); "no Council position" on the CADA (inference from absence); notification date of C(2026) 3472; German EnEfG official text; negatives (no Art 51(3) or 53(5) act, no Art 52(6) list, no revised 2019/424).

## F. Required changes (all minor)

1. l.139: "about 13 months late" to "about 13.5 months late".
2. l.175: "A time plan is required (4 kap. 8, 8 a §§)" to "(4 kap. 8 §), and distribution network companies must report progress within three months and then quarterly (8 a §)".
3. Optional: l.77 "uninterruptible power system"; l.102 mark "not fully in line with the wording" as the book's translation.
