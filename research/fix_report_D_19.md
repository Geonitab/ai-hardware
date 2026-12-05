# Fix report D, Chapter 19 (heat reuse and efficiency), 2026-12-05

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
