# Critic report, Chapter 19, round 3

As of 2026-12-04. Chapter `docs/19_heat_reuse_and_efficiency.md` (not edited), read in full with `research/critic_19_r1.md`, `critic_19_r2.md`, `open_issues_19.md`, `appendix_a_19.md`, `QUALITY_RUBRIC.md` and the Chapter 19 brief and T4 in `WRITING_PLAN.md`. `bookengine` not run (argument review).

**Verdict: no substantive objection remains.** All eight SUBSTANTIVE round 2 objections (N1 to N8) are resolved in the text. Thirteen COSMETIC points follow; none changes a claim, but C1 to C3 should be applied before closing because they concern the T4 wording the round 2 report was about. The stop rule items outside the critic's list (ledger reconciliation, rendered diagram, fact-check of the round 3 changes, editor pass) are not met yet; see C11 and C12.

## A. Round 2 objections

| Objection | Status | Evidence in the text |
|---|---|---|
| N1 T4 stated five ways | Resolved | Opening and "What the evidence supports for T4" use the same three-part wording verbatim; "net energy use" is declared read as heat production. Residual wording drift in C1. |
| N2 sign of combined electricity | Resolved | No "raises the combined demand" remains. The chapter says the pump adds 29.9 GWh, the net is unmeasured, and gives the bounded example (35.0 GWh overhead against 29.9 GWh, 85 per cent) as arithmetic with assumed inputs. See C6 for the example-specific threshold. |
| N3 counter-position answered by redefinition | Resolved | "What remains" now says the chapter neither rebuts nor confirms the position on system effect; the physics leg is conceded and answered only by the inequality. |
| N4 additionality bound | Resolved | Inequality stated in the counter-position, "What the district gains" and the T4 section. Algebra correct (see B). Refinement in C7. |
| N5 delivered cases | Resolved in text | One definition (delivered, reported, scheduled, planned, could) applied to every row; Mäntsälä E5 and "reported"; ledger remark replaced. Residual count wording in C4; ledger not yet updated (C11). |
| N6 heat price and hours | Resolved | 6,541 equivalent hours stated, EUR 29 reading, break-even 131, revenue 3.90 (capacity reading 3.91), margins 2.41 and -0.91, payback 9.7 years, in the text, YAML and script. Residual sentence in C5. |
| N7 "quoted for effect" | Resolved | Gone from Summary; the speculation label is tied to a conditional future state and an untraced basis. |
| N8 conclusions outside conclusions section | Resolved | Ei inference replaced by "concerns mainly industrial heat and does not show whether the law constrains data-centre heat"; Directive, Germany and Nordvik readings labelled "on the chapter's reading". |
| N9 "gains cooling" | Resolved | "no source states what the data centre gains in return". |
| N10 broken text | Resolved | Forms named. |
| N11 24 MW | Resolved in chapter | "24 MW average facility input". Appendix A YAML still says "at winter peak" (C11). |
| N12 ledger | Open, recorded | B03, B04, B19 still E2 in `claims_19_b.md`; chapter uses E4, E4, E5 (C11). |
| N13 Patterson year | Open, recorded | Unconfirmed; confirm before print (C13). |
| N14 labels | Resolved | "Helen, n.d." style, "Bang & Bjerre Milling Eriksen, 2024". |
| N15 diagram | Open | `docs/images/diagram_19_heat_reuse.png` still absent (C12). |
| Partly resolved r1 items 2, 8, 20, 23, 27 | Resolved | See N1, N5, N8; "the book" uses acceptable; ASHRAE row gone. |
| r1 item 18 transposition deadline | Still unstated | No error; C13. |

## B. Recomputation

All derived numbers match the stated inputs. Q = 16 x 4.5 / 3.5 = 20.571 MW; W = 4.571 MW; deliverable 180.2 GWh and 40.0 GWh; heat taken 134.55 GWh (74.6 + 42.0 + 18.0 with the period figures 20.57, 14.34, 8.15 MW); 100 GWh network 50.0; cap 30 per cent 90.0; summer 8 and 16 per cent 128.6 and 140.6; pump electricity 29.90 GWh, 104.65 GWh from the loop; 4.5 to 1; equivalent hours 6,541 (6,540.7); EUR 190,000 / 6,541 = 29.05 and / 8,000 = 23.75, taken as 29 and 24; facility 210.24 GWh, IT 175.2 GWh; outside PUE 1.20, ERF 0.498, ERE 0.603; inside E_DC 240.14, PUE 1.371, ERF 0.560, ERE 0.603; ERE equal under both boundaries (0.60); revenue 3.229 and 3.902 (capacity reading 20.57 x 0.19 = 3.908); margins at heat 24: 1.73 and -1.58; at 29: 2.41 and -0.91; at 14.3 and 50 (electricity 50): 0.43 and 5.23; break-even 108, 130.5 (printed 131), 64.4, 225; capex 23.45 (23.5); payback 13.5 and 9.7 years at EUR 50; COP 3.7 gives 27.0 per cent and break-even 88.8 (EUR 89 at heat 24); connection 4.57 / 24 = 19.0 per cent; 29.9 / 210.2 = 14.2 per cent; overhead 4 MW, 35.04 GWh, pump 85.3 per cent of it; Hyvönen 55.8 / 204.5 = 27.3 per cent; Stockholm 100 / 49,700 = 0.20 per cent.

**The inequality f_heat > f_elec / COP.** Per MWh of heat delivered the pump draws 1/COP MWh of electricity and the network avoids 1 MWh of heat production, so reuse saves where f_heat x 1 > f_elec x 1/COP. Correct. At COP 4.5, 1/4.5 = 0.222, so "0.22 x f_elec" is right; "about a fifth" is loose (see C7). It is stated as the chapter's arithmetic and the chapter says it cannot close it for lack of factors; consistent with the ledger.

## C. T4 consistency

| Place | Part 1 (sink) | Part 2 (heat production) | Part 3 (own demand, pump) |
|---|---|---|---|
| Opening | "heat is an asset only where there is a sink" | "reuse reduces the heat a district's plants must produce" | "reuse is not shown to lower the data centre's own electricity demand, while a heat pump adds electricity at the meter" |
| Question | "under what conditions" | "reduce the heat a district's plants must produce" | asks about facility and combined electricity |
| Answer in brief | "A sink is needed: open" | "supported ... one delivered case (Stockholm) and arithmetic" | "not shown to fall"; pump adds 22 to 27 per cent; saving unmeasured |
| T4 section | open | supported | "not shown to fall (open)" |
| Summary | "is open" | "is supported" | "stands" |

Opening and T4 section are word-for-word identical. The Answer paraphrases parts 1 and 3. Part 2 verdicts agree everywhere. Part 3 carries three different verdict words (none, "open", "stands"). The three-part verdicts otherwise agree (sink open, heat production supported, own demand not shown). No sentence implying that reuse lowers the facility's own electricity demand remains: Telia's cooling and tax savings are attributed to Telia, the cooling saving is "plausible and unmeasured", and the Hamina and Tallaght sentence is fixed. The thesis wording "without lowering" appears once, in the opening, as the book's wording before the reading; acceptable.

## D. Other checks

Prose about 6,627 words by the rule in `open_issues_19.md` section 9 (reproduced by my count), under 7,000. Em-dashes and en-dashes: none. American spelling: only "center" inside a quotation. Anthropomorphism: none ("decides" is used of a boundary, a lift, a supervisory authority and a person; "wants" of a network is an organisation, acceptable). Rhetorical questions: none. Structure per rubric 27: present (seven propositions, usage modes, Nordvik and Hansa before Summary, three-paragraph Summary). Facts for Nordvik and Hansa agree with `EXAMPLE_ORGANISATIONS.md` as checked in round 2.

## E. New objections (all COSMETIC)

**C1. COSMETIC (apply before close). Rubric 21, 23. T4 verdict vocabulary.** Locations: Answer in brief (3), "The data centre's own demand", Summary ("stands"). Problem: part 3 has no verdict word in the Answer, "open" in the T4 section and "stands" in the Summary; the Answer paraphrases parts 1 and 3 where the opening and T4 section are verbatim. Remedy: use the opening's three clauses verbatim in the Answer and Summary, each followed by one of supported or open; part 3: "open: not shown to lower; the pump's added electricity is supported".

**C2. COSMETIC (apply before close). Rubric 21, 22. Summary does not say that T4 as worded in Chapter 1 stays open.** Location: Summary paragraph 1. Problem: "net energy use" was read as heat production, which makes part 2 true by construction (heat delivered is heat not produced). The Answer and T4 section say primary energy and emissions are open; the Summary only implies it. Chapter 26 will judge T4 as worded in Chapter 1. Remedy: add one clause: "T4 as worded, net energy use, is open: primary energy and emissions are not computed".

**C3. COSMETIC. Rubric 2, 26. Example used as support after being disclaimed.** Locations: example text ("They show the mechanism and are not evidence for T4") against T4 section ("One delivered case (Stockholm) and arithmetic: 134.6 GWh ... in the example"). Remedy: cite the identity (heat delivered is heat the plants need not produce) and the 4.5 to 1 ratio, and say the example illustrates and does not test.

**C4. COSMETIC. Rubric 8, 23. Count of delivered cases.** Locations: Answer, T4 section and Summary ("one delivered case (Stockholm)") against Proposition 4 and "Reading the table" (two: Stockholm, Telia). Remedy: "one quantified delivered case".

**C5. COSMETIC. Rubric 26. Payback sentence understates the loss.** Location: counter-position, operator's margin ("at the 2022 electricity price there is none at the EUR 24 reading"); T4 section ("a loss ... on the lower heat price"). Problem: at EUR 29 the margin at EUR 161 is also negative (EUR -0.91 million). Remedy: "none at either reading".

**C6. COSMETIC. Rubric 4, 26. The 85 per cent threshold belongs to PUE 1.2.** Location: "What the facility does not show" and T4 section. Problem: PUE 1.2 is a low-overhead hall; at the EU mean of 1.36 the overhead is 7.2 MW, 63.1 GWh, and 29.9 GWh is 47 per cent of it. Also the sentence addresses the combined net, while the heading is own demand. Remedy: add "at the EU mean PUE of 1.36, 47 per cent" and say the threshold falls as overhead rises.

**C7. COSMETIC. Rubric 3, 26. Inequality: CHP and rounding.** Location: "Additionality". Problem: where the displaced heat is cogenerated (the Stockholm and Helsinki networks are likely so, not shown in the ledger), cutting heat output may cut electricity output, so f_heat must include that co-product; "about a fifth" for 0.22 is loose and the threshold rises to 0.27 at COP 3.7 and 0.33 at COP 3.0. Remedy: define f_heat as net of any co-product electricity and give 0.22 to 0.33.

**C8. COSMETIC. Rubric 4, 17. "What remains".** Problem: the pattern "where a network is small and the data centre large, a high share is reported (Mäntsälä)" rests on one E5, undated, unattributed report. Remedy: "one E5 report suggests".

**C9. COSMETIC. Rubric 20, 21. Falsifier of part 3.** Location: "What would show T4 wrong". Problem: the second falsifier (saved cooling exceeds pump electricity) tests the combined net; part 3 says own demand not shown to lower. Remedy: add "or a metered fall in the facility's own electricity attributable to reuse".

**C10. COSMETIC. Rubric 4. Range 22 to 27 per cent.** Problem: Bahnhof Thule's design COP 3.0 (33 per cent) in the chapter's table lies outside the range given as supported. Remedy: say the range is catalogue values and one model, and the Stockholm design lies above it.

**C11. COSMETIC. Rubric 9, 12. Ledger and appendix.** C19-B03, B04 (E2) should read E4; B19 (E2) E5; C10 E3; Appendix A YAML line 44 "at winter peak" should read "at average facility input". Open issues records these for the ledger owners; apply before close.

**C12. COSMETIC (blocks the build). Rubric 30.** `docs/images/diagram_19_heat_reuse.png` is missing; run `bookengine run check_mermaid_diagrams --write-missing` and `validate_diagram_readability`.

**C13. COSMETIC. Rubric 11, 13.** Directive 2023/1791 transposition deadline unstated (one `fetch_eu_law get` check; it frames Denmark's "in force" against Sweden's proposal); Patterson et al. year to confirm before print.

## F. Order of work

C1 to C3 (T4 wording and Summary), C4 to C10 (one-line edits), then C11 to C13 (ledger, appendix, diagram), then fact-check of the round 3 changes and the editor pass. After that the stop rule is met on the critic's side.
