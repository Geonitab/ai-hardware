# Critic report, Chapter 20, Round 4 (2026-12-04)

Chapter: `docs/20_supply_chain_and_geopolitics.md` (309 lines, working tree after commit 9334554 "revision round 3"). Read against `research/QUALITY_RUBRIC.md` items 1 to 30, `research/critic_20_round3.md`, `research/factcheck_20_R3.md`, `research/open_issues_20.md`, `research/claims_20A.md` to `claims_20E.md`. The chapter was not edited.

Measured.
- Length: strict prose count (headings, Refuted-if lines, practical guide, usage-modes lead-in, What this means and Summary included; citation labels, tables, code block, figure caption and Sources excluded) **6,326 words**. Inside 5,800 to 6,500, with 174 words of margin. (Open issue 22 says about 6,220 by its own method; the difference is method, not content.)
- Sources: every number cited in the text or tables (54 distinct 20xx numbers and [15]) is in the Sources list (55 entries, numbered 1 to 55 without gaps) and in `research/bibliography_20A.md` to `20E.md`. No source is listed and uncited, none cited and unlisted. 2040 is not cited, as open issue 21 says.
- Ledger: I found no new factual claim in the revised text without a ledger row (spot-checked about 35 figures and quotations against `claims_20A` to `20E`). Two exceptions are objections N1 and N2 below, where the ledger holds evidence the chapter denies.
- Fact-check: the Round 3 fact-check read commit 6350884. Commit 9334554 changed about 180 lines after it (see N5).
- YAML block: 7 entries, 33 lines, parses; L4 Facility and L5 Energy entries now present. No em-dashes seen. No double parentheses remain.
- Diagram: `diagram_20_supply_chain.mmd` and `.png` are modified in the working tree and not committed.

## 1. Round 3 objections, status

| No | Status | One line |
|---|---|---|
| S1 | Resolved | Heading now "the sources differ on which layer binds"; the Refuted-if defines the evidence base openly and the text says Supermicro is the only source that ranks and ranks facilities first. Residual quotation issue is new N3. |
| S2 | Resolved | Answer in brief and Summary now say "no source read gives a delivery time, allocation or price outcome for a European buyer" and list effects "on vendors and operators"; identical in both places. |
| S3 | Resolved | Proposition 4 title and Answer in brief now say 2 nm-class wafers have no date or volume. Residual (Samsung Taylor date, the 30% share) is new N2. |
| S4 | Partly | The 30% Arizona sentence was deleted instead of relabelled (open issue 20 gives the reason, acceptable as to labelling), but the chapter now says the sources hold no "node split", which source 2001 contradicts; see N2. |
| S5 | Resolved | "Never enforced" is cited to the interim rule (2041), whose text says "has never been enforced" (fact-check R3 confirms). |
| S6 | Resolved | Scope narrowed to "the documents cited in this chapter"; the absence claims are worded "no source read". |
| S7 | Resolved | Now "has a date of 2027 or later, or no date"; the implication about existing memory fabs is gone. |
| S8 | Mostly | "Place to act" and "lever" reworded as the book's reading with a basis; step 2 now cites Articles 67(3) and 18 and says counsel confirms. Residual: the Nordvik paragraph still says flatly "The region of the capacity is not scored" (C2 below). |
| S9 | Resolved | *expected* added with the body named for the auditors, the Court's 20% conclusion, the IEA outlook and Bull and Foxconn. |
| S10 | Resolved | Now "the target and the BCG and SIA figure concern where production is, and the auditors' baseline and the Commission and SIA figures count headquarters revenue or sales"; matches Table 20.4. |
| C1 | Resolved | Research question now says "what the sources show limits". |
| C2 | Resolved | Answer in brief names T0, T3 and T5 as the Summary does. |
| C3 | Resolved | "Stayed or suspended" replaces "not repealed"; counter-position "is not supported where". (The new wording creates N4.) |
| C4 | Mostly | Recital 23 sentence and Article 1(1) sentence cut. Intel Germany and Poland still appears in the counter-position and again in P6 ("cited above"); acceptable as a back-reference. |
| C5 | Partly | Rows are not tied one by one to propositions; the lead-in names 2, 3 and 7 only. Cosmetic, left. |
| C6 | Resolved | L4 and L5 entries added to the YAML. |
| C7 | Resolved | No doubled parentheses; Sources numbered 1 to 55. |
| C8 | Resolved | What this means is shorter; the Summary is three paragraphs. |
| Diagram (round 3 C5, open issue 6) | Partly | Working-tree edit makes HBM a plain primary box and gives the foundry and EUV box the accent; the tariff arrow still enters the accelerator package and there is no legend (open issue 6 is therefore half open). Commit the edit and re-render; see C5 below. |

## 2. New objections

### Substantive

**N1. Items 3, 4, 8. "No source read says that any of them produces CoWoS-class packaging" is contradicted by a source the chapter cites.**
Location: counter-position paragraph two, "In NVIDIA's own words the added suppliers make substrates and advanced packaging, and no source read says that any of them produces CoWoS-class packaging"; Table 20.2 row "Interposers and packaging in the US" (source 2033).
Wrong: the added suppliers named in the chapter include Amkor and SPIL. Source 2033 (Focus Taiwan, cited in the same table) reports that "TSMC will procure advanced packaging and testing services from Amkor ... including Chip-on-Wafer-on-Substrate (CoWoS) technology" (ledger 20B-37). Ledger 20B-33 to 20B-35 record ASE (of which SPIL is part) running packaging at full utilisation and a secondary summary line giving full-process CoWoS revenue of US$300 million for 2026 and over US$1 billion targeted for 2027. These are weak (E5, a news report and a machine summary) but they are exactly the counter-evidence a hostile packaging-industry reader raises first, and the chapter's own source says the opposite of the absence claim. P1's TSMC quotation covers 5x reticle size only; the counter-position sentence is about CoWoS-class in general.
Resolve: restrict to "no source read says that any of them produces packaging at 5x reticle size in volume", and state in one sentence that the TSMC and Amkor agreement is reported to include CoWoS in Arizona (E5, no capacity or start date) and that ASE's CoWoS revenue appears only in a secondary summary (E5). Carry the 2028 Amkor start only if a primary source is found (ledger holds it as secondary).

**N2. Items 3, 4, 16. "No date, node split or volume" for 2 nm-class wafers outside Taiwan omits what the chapter's own sources contain, and the strongest counter-point is no longer stated.**
Location: counter-position paragraph two, "For 2 nm-class wafers outside Taiwan the sources read give no date, node split or volume, and the installed Arizona capacity is fab 1"; P4 title; Table 20.2 Samsung row; open issue 20.
Wrong: (a) Source 2001 (cited throughout) contains the sentence that around 30% of TSMC's 2 nm and more advanced capacity would be in Arizona once the cluster is complete (ledger 20A-09, E2 as a transcript line, restated by the IR director). That is a node-share statement; "no node split" is therefore false as worded. Deleting the sentence removes the counter-position's strongest 2 nm point, which Round 3 asked to be labelled and answered, not dropped; the reason in open issue 20 (original of March 2025 not read) justifies not using it as TSMC's own statement but not denying that the source says it. (b) Samsung gives a Taylor start in 2027 and 2 nm order wins in the same release; the chapter says "no date" for 2 nm-class wafers, while Table 20.2 shows a 2027 date for a site and 2 nm orders without linking them.
Resolve: one sentence in the counter-position paragraph: "TSMC's call restates, in an analyst's question, an earlier statement that around 30% of its 2 nm and more advanced capacity would be in Arizona once a cluster is complete; no date, quantity or node split is given and the original statement was not read (*speculation* as to timing; E4)." In the Taylor case add "the release does not say which node Taylor will make". Then "no date" in the P4 title can stay, as "no dated volume".

**N3. Items 3, 10, 17. The Supermicro quotation is cut at the point where it names component supply, and the T0 conclusion rests on the cut.**
Location: P2, "the binding constraints on AI build-outs across this industry right now are land, power and datacenter shells ... and it ranks facilities first"; What this means, "one builder ranks facilities first".
Wrong: in the same guidance paragraph (ledger 20E-18, 20E-16) Supermicro says what governs the range is "the pace at which customer facilities become ready to receive what we have already manufactured, and the availability of key components", and that growth is "gated by supply constraints and datacenter readiness". The company therefore names chip-side supply as a co-constraint immediately before the sentence the chapter quotes. A chip-side reader will say the chapter selected the half that fits the facility-first reading. The proposition's own thesis (the sources differ) survives, but the quoted evidence is stronger than its source.
Resolve: quote the preceding clause or add "and, in the same passage, the availability of key components"; change "ranks facilities first" to "ranks facilities among its constraints and names them as the industry's binding ones".

**N4. Items 17, 21. The Summary states a finding that is not carried in the argument: "several are stayed or suspended to dates in January 2027".**
Location: Summary paragraph 2, "Export controls and trade measures are dated, several are stayed or suspended to dates in January 2027".
Wrong: none of the three measures in Table 20.3 (interim rule, Section 232 duty, Delegated Regulation 2026/2288) is stayed or suspended. The stay of the Affiliates Rule and the two MOFCOM announcements appear only in practical-guide step 7 and the YAML note, where the text says "the sources read do not tie the Chinese measures to AI hardware for Europe, so they are dates, not findings". A Summary sentence that reads as a finding about "export controls and trade measures" in the argument is therefore a new claim in the Summary (rubric 17, 21) and, as worded, implies relevance the body disclaims.
Resolve: either add one sentence to Proposition 5 (with the three citations 2050, 2051, 2052 and the "dates, not findings" qualifier) or change the Summary to "the dates the register must track include the 10 January 2027 end of a US stay and of a Chinese suspension", with the same qualifier.

**N5. Item 12. The Round 3 revision has not been fact-checked.**
Location: whole chapter; `research/factcheck_20_R3.md` states it read commit 6350884; commit 9334554 changed about 180 lines after it.
Wrong: the changed text includes the Proposition 2 Refuted-if scope, the Proposition 5 evidence-base sentence, the "never been enforced" attribution to 2041, the Table 20.4 lead-in (S10), the step 2 wording on Articles 67(3) and 18, the T0 and T5 wording in What this means, the Answer in brief and Summary, and the diagram. I could not find a ledger row missing, but rubric item 12 requires a re-opening of every changed sentence against its source; that has not been done for the delta.
Resolve: a short Round 4 fact-check of the delta (git diff 6350884..HEAD), including the Federal Register wording of "never been enforced" and Article 67(3) and 18 of Directive 2014/24/EU, before the stop rule can be met.

### Cosmetic

**C1. Item 2 (wording).** P1: "HBM revenue is split among three makers" and the Summary "the counter-position holds for HBM". Three makers with the two Korean firms at 83% (derived: 50% plus 33%) is concentrated by any standard measure; the one-half test is the chapter's own and is stated. Add "two of the three, both Korean, hold 83% together (this chapter's arithmetic)" so a rival-supplier reader sees that "split" means shifted, not dispersed.

**C2. Items 17, 18.** Nordvik paragraph, "The region of the capacity is not scored." Step 2 says a region score is hard to link to the subject-matter and counsel confirms; the Nordvik sentence is flat. Write "On the book's reading of Article 67(3), the region of the capacity is not scored; counsel confirms."

**C3. Items 4, 11.** P2, Wood Mackenzie figures: the ledger records the data as second quarter 2025 and falling ("down 10 weeks"), published 15 October 2025, so 17 months old at the as-of date. The prose says "reported in October 2025" and omits the data quarter and the direction; the YAML says "Q2 2025". Add both to the prose; a grid engineer will ask first.

**C4. Item 16 (label fit).** Table 20.2 Intel row: "14A may be paused or discontinued ... (*speculation*, Intel's own risk statement, not a plan)". The rubric defines speculation as plausible but unsupported by present evidence; a company's conditional risk statement is *expected* on a stated condition or simply a risk disclosure. Re-label or write "risk statement, no label needed".

**C5. Item 30.** Diagram edit not committed; tariff arrow still ends at the accelerator package although P5 says the Section 232 duty is on imports into the United States; no legend for the accent class; the caption says layers where "a few suppliers carry most of the volume" are marked while the PNG now marks foundry and EUV only (consistent with P1, but packaging is unmarked although P1 reports a one-firm claim there). Commit, run `bookengine run check_mermaid_diagrams`, and either redirect the tariff arrow to "Rack in a data centre (US)" or label it "US imports only".

**C6. Item 2.** Proposition 7 title and the Summary say the instruments "are sellers' instruments for large customers". The text says the evidence is silent on mid-size and public buyers; Supermicro's deferred revenue (customers "paying in advance", customers unnamed) does not say the customers are large. Title as "the instruments in the public evidence are agreements with strategic or hyperscale customers".

**C7. Item 6.** Intel Germany and Poland is told twice (counter-position and P6); the second telling could be a pointer only.

## 3. Consistency checks

Tables 20.1 to 20.4 agree with the text. The arithmetic stands (40.2 / 53.49 = 75.2%; 128 weeks is about 2.5 years; 19 November 2026 plus 90 days is 17 February 2027). Hansa and Nordvik paragraphs agree with `docs/EXAMPLE_ORGANISATIONS.md` (Hamburg headquarters, no data centre of Nordvik's own, Cybersäkerhetslag (2025:1506)); "buys capacity, not racks" remains in open issue 14. T0 open, T3 open for Europe, T5 supported for exposure and untested for realised effect: the Answer in brief, What this means and Summary agree. The Summary has three paragraphs and, apart from N4, no new evidence. Europe-first content is present (Directives 2014/24/EU and 2022/2555, Chips Act, Decision 2022/2481, Delegated Regulation 2026/2288).

## 4. Count

Substantive new objections: **5** (N1 to N5; N5 is procedural and closes with a fact-check of the delta). Cosmetic: 7 (C1 to C7). Round 3 substantive: 10, of which 8 are resolved and S4 and S8 are partly resolved with their residue carried into N2 and C2. The chapter does not yet meet the stop rule; N1 to N4 are four editorial changes of one or two sentences each and net about +120 words, within the length range.
