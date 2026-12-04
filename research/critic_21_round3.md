# Critic report, Chapter 21 (Economics), Round 3

Date: 2026-12-04. Chapter: `docs/21_economics.md` (414 lines). Read: WRITER_COMMON.md, QUALITY_RUBRIC.md, critic_21_round2.md, factcheck_21_R2.md, open_issues_21.md, model_21/RESULTS.md (tables 12 to 21), WRITING_PLAN thesis and brief, docs/EXAMPLE_ORGANISATIONS.md. I did not edit the chapter.

## Checks requested

**Prose length.** Counted with tables, code, citations, image lines and Sources removed: 6,081 words including headings, captions, research-question box and E-grade tags; 5,737 without headings and captions. The strict count (R2 method, about 5,880 then) is about 5,900 to 5,930 now: inside 5,200 to 6,000. The raw count with headings is 43 over the R2 figure and above 6,000; cosmetic.

**Citations.** 182 citations in the body, every one matches exactly `([N, Author, Year](29_references.md#source-N))`: no grade inside, no multi-source parenthesis (adjacent separate parentheses in Tables 21.1 and 21.2 are allowed). 69 distinct numbers cited, 69 Sources entries, no unlisted, no uncited. `format_citations --check` skipped: `docs/29_references.md` holds no `source-2150` (bibliography not merged).

**GAP markers.** None remain (`grep GAP` finds nothing).

**Arithmetic re-derived (own script, from the Table 21.2 inputs).** All agree unless marked. CRF(5, 8%) 0.2505, CRF(14, 8%) 0.1213; worked cell EUR 9.945 + 2.407 + 0.988 = 13.340, 14.674 with uplift, 356.8 and 214.1 million tokens, EUR 0.0685; H200 EUR 9.342 against 37.57, a* 24.9%. Table 21.3 all four rows: own at 30/60/90% (0.254/0.127/0.0847; 0.137/0.0685/0.0457; 10.95/5.48/3.65; 0.151/0.0753/0.0502), pay-per-use b = 1.0 (0.307, 0.166, 13.2, 0.182) with u* 24.9%, 24.8%, and b = 0.8 (0.383, 0.207, 16.6, 0.228) with u* 19.9%, index columns (0.712/0.356/0.237 and so on), ratios 2.80 and 3.62. Table 21.4 both ends of all rows and swings (0.0558/0.0813; 0.0966/0.0616; 0.061/0.0827; 0.0746/0.0635; 0.0623/0.0748; 0.0765; 0.0679/0.0695; 4.11/0.0457 = +5,933%), elasticities by construction. Shares: capital 67.8% (B200), 66.5% (H200); energy 6.7% and 7.1%; German 15.5% and 16.2%; 590 to 1,260 servers; 8 to 17 MW. Flip multiples 2.91 (u = 60%) and 1.28 (u = 30%). gpt-oss owned USD 0.173/0.087/0.058 and matches at 8.7% and 30.6%; reasoning 3 to 11; InferenceX 6.7. Table 21.5 ratios 2.66, 2.28, 1.56, 43.9%, 3.55, 5.0, 2.7 to 3.0, Stockholm +7.0% and Azure +30%. Table 21.6 shares 24.7 (24.6 with 11.946), 25.2, 15.8, 17.9, 16.5. Nordvik: 324.7 million tokens an hour, 237.1 billion a month, u = 0.84%, EUR 10,712 a month, EUR 5.36 per million, hosted EUR 1,043 (USD 0.60 = EUR 0.522), break-even 8.66%, annual EUR 128,544 passes 216,000 in 1.7 years. Hansa: capacity 112,242.6 tokens/s x 3,600 x 8,760 = 3,539.7 billion, u = 22.6%, own EUR 279,942 and 295,265 (colocation) and 271,593 and 286,916 (owned facility), rent EUR 234,137 / 292,672 / 312,183 at b = 1.0 / 0.8 / 0.75, all twelve Table 21.7 cells, u* at b = 0.8 of 21.6% and 22.8%, committed EUR 931,150 and 465,575. One slip: the ratio 1.07 (see objection 9). Table 21.7 and the prose agree.

**Verdicts across Answer in brief, propositions, What this means and Summary.**
- T0: not tested in the opening, Answer in brief and Summary. Consistent.
- T2: "open on its disconfirmer" in Answer in brief, What this means and Summary. Consistent in label; What this means also says "the entry is the right unit on the chapter's evidence", which reads as support (objection 3); the opening says the chapter "tests" T2.
- T3: Answer in brief "holds as an accounting fact, which is not a test of it"; Summary adds "open as an economic claim", which the Answer in brief and What this means omit. Label consistent, wording not (cosmetic C3).
- T5: "supported for term" in all four places, but T5's stated disconfirmer is untested (objection 2); the 1.07 is mis-rounded (objection 9).

**Nordvik and Hansa against `docs/EXAMPLE_ORGANISATIONS.md`.** Nordvik: consistent (regional shared-services platform, public cloud contract, EuroHPC allocation for the heaviest work, procurement as constraint; identifier TKL-NR-2101 in range; marked illustrative). Hansa: Hamburg group, German colocation, cost per claim, TKL-HM-2101, research cluster unpriced: consistent in outline, but see objection 6.

## Part 1. Status of the Round 2 substantive objections

| R2 | Status | Location and one line |
|---|---|---|
| 1 | Resolved | Table 21.3 prints b = 1.0 and b = 0.8 with u* 25% and 20%; the artefact prints both; recomputation from either column reproduces its u*. |
| 2 | Resolved | Hansa now carries Table 21.7 on three headrooms; sign stated as dependent on b; u* at b = 0.8 compared with u. |
| 3 | Resolved | Colocation at EUR 145 per kW-month (assumption, power added) is the Hansa base; owned-facility figure is the variant. |
| 4 | Resolved | All 182 citations canonical; grades moved out. |
| 5 | Resolved in substance | Answer in brief now carries the bound, ranges, ratios and T-verdicts; it still omits Propositions 5 and 7 (cosmetic C2). |
| 6 | Resolved | "10% to 27%" for pay-per-use lists, 28 to 30% only as variants. |
| 7 | Resolved | "Index rent" named E5; E3 contract offers beside it (but see objection 1). |
| 8 | Resolved | T2 reported as open in all places. |
| 9 | Resolved | T3 "not a test"; wording residue C3. |
| 10 | Partly | Ranges split into lists and index; "supported for term" persists (objection 2); 1.07 slip (objection 9). |
| 11 | Resolved | Five quantities are listed; the evidence for "differ by more than two" is narrower than stated (objection 4). |
| 12 | Resolved | "Two index series rose ... composite and lists did not"; but "lists" generalises one list (objection 5). |
| 13 | Resolved | "assumed range; no observation of billable utilisation". |
| 14 | Resolved | "In the infrastructure rows of Table 21.1". |
| 15 | Resolved | Article 68(2) conditional on life-cycle costing everywhere. |
| 16 | Resolved | "In the price lists retrieved"; open issue 11 records what was not searched. |
| 17 | Resolved | Proposition 5 limited to one lessor and two vendors; Nscale E4. |
| 18 | Resolved | "Six filers extended, Nebius is considering". |
| 19 | Resolved by deletion | Successor-generation sentence removed; Proposition 4 keeps the labelled speculation with source 2153. |
| 20 | Resolved | No GAP marker remains. |

## Part 2. New objections

### Substantive

1. **Items 4, 8, 25. "price-list contract offers 3.4 to 6.7 times" (Answer in brief, "What the model gives", Summary).** The range is taken from the five-row "Contract offers used for the ratios" in Table 21.5. Table 21.5 itself holds cheaper committed price-list offers that are left out: AWS p5 three-year all upfront USD 2.59, Google a3-highgpu three-year USD 4.86, Azure H100 three-year USD 5.40. On the chapter's own H100 cost (same server price and 7.0 kW as the H200, so USD 1.343 per GPU-hour) these are 1.9, 3.6 and 4.0 times own cost. The lowest committed list ratio in the chapter is therefore about 1.9, not 3.4, and a hyperscaler customer will say the range was selected from the higher offers. The conclusion (no break-even against committed rent) survives, but the range quoted is not the range the table supports. What resolves it: state "1.9 to 6.7 across price-list committed offers (H100 offers priced against the H100-equivalent own cost)" and say which offers fix each end, or state why the AWS and Azure H100 three-year prices are excluded.

2. **Items 3, 21. T5 verdict "supported for term" (Answer in brief, What this means, Summary).** T2 and T3 are reported "open" because their disconfirmers are untested. T5's stated disconfirmer (WRITING_PLAN) is "supply, controls and software lock-in having no measurable effect on delivery times or cost". The chapter measures a price ratio between on-demand and committed rent, which prices a rental option, not dependency on foundry, packaging, memory, controls or a proprietary stack. Proposition 6's refuter concerns only a sovereign-region price. The same standard applied to T2 gives "consistent with T5 for the term component; disconfirmer untested". Also, in Proposition 6 the ratios "1.11 and 1.44" divide a Nebius list by Silicon Data's term-standardised index (two sources, term of the index unstated), so only the 1.07 (Silicon Data's own 36-month against spot) is a same-source term ratio. What resolves it: write "consistent with T5 for the price of term; T5's disconfirmer is not tested", and call 1.11 and 1.44 cross-source comparisons, not term prices.

3. **Items 2, 21, 17. What this means: "the entry is the right unit on the chapter's evidence, since cost per token differs by a factor of 1.8 between DeepSeek-R1 and Llama 2 70B on the same hardware at one u"; Summary: "the token is not a fixed quantity of work across models".** (a) The 1.8 (0.121 against 0.0685, checked) appears in no table or text before this sentence; the DeepSeek-R1 anchor (56,121.3 tokens/s) is introduced only in Hansa, and is a different submitter and round (v6.1 CoreWeave) from the Llama 2 70B anchor (v5.1 NVIDIA, fp4), which the chapter elsewhere says confounds comparison. Table 21.3 already shows a factor of 80 (405B against 70B), so the figure is neither traceable in the chapter nor the best one. (b) The step does not follow: that cost per token varies by model shows that the token is not a fixed unit of work, which is a reason to state the model in the entry, not evidence that the ledger entry "is the right unit". It also sits beside "T2 is open". (c) The Summary carries the argument as a new claim. What resolves it: cite Table 21.3 (70B against 405B, same system), delete or derive the 1.8, state that the evidence shows the entry must name the model, and keep "right unit" out of a section that says T2 is open.

4. **Items 2, 4, 25. Proposition 1 and Summary: "can differ by more than a factor of two in one cluster" and "'Utilisation' differs by a factor of 2.4 to 2.5 within one cluster by definition,."** The only measurement of two of the five quantities in one cluster is driver utilisation (97% and 99%) against SM activity (about 40%) in Shanghai AI Laboratory's two clusters. MFU (Llama 3, another system), allocation (Alibaba, another system) and billable u (no measurement anywhere) are not measured beside them. "A driver reading of 97% is compatible with a u of 30%" is true by the definition of u, not an observation, and the refuter ("agreed within 20%") names billable utilisation, for which no fleet record exists. The Summary sentence also says "by definition" for an empirical ratio and ends ",.". What resolves it: "two of the five, driver utilisation and SM activity, differ by a factor of 2.4 to 2.5 in two measured clusters; the other three are different quantities by definition and no source measures billable u beside them"; correct the Summary sentence.

5. **Items 4, 8, 16. Proposition 3 heading and Summary: "the composite and the lists did not [rise]", "composite and hyperscaler lists were flat".** The text evidences one list, Azure's H100, unchanged since 1 December 2023, and one hyperscale-weighted composite (USD 2.79 in July 2025, 2.80 in March 2026). No time series for AWS or Google lists, or for any list after late 2025, is cited (the AWS price-cut sentence, source 2120, was deleted in round 2). "The lists" and "hyperscaler lists" are a generalisation from one list. What resolves it: "Azure's H100 list is unchanged since 1 December 2023 and the hyperscale-weighted composite was flat; no time series of the AWS or Google lists was retrieved".

6. **Items 27, 21 (profile consistency). Hansa Mutual.** The profile places Hansa's agents and assistants for claims and underwriting (W2 and W3 at volume) on a commercial cloud inside the Union, and the colocation estate serves "regulated workloads". The chapter puts "4 million agent-handled claims a year" on the colocation estate without saying that this moves the profile's cloud workload onto it. The profile also records "compute may sit outside the Union (Chapter 21)" and Chapter 21 never mentions it. What resolves it: one sentence in the Hansa paragraph ("Assume (A) the estate carries the claims agents that the profile runs on a commercial cloud inside the Union, to price the alternative"), and either a sentence on compute outside the Union (priced not at all, referred to export-control chapters) or a note for the integrators that the profile's pointer to Chapter 21 needs adjusting (extend the profile through the report, never edit it).

7. **Item 30; Figure 21.1 and its caption and alt text.** The diagram (`diagram_21_economics.mmd`) and the caption say owned cost and rent "are both divided by utilisation" and "the lines cross at break-even utilisation". If both are divided by the same u the cost-per-token curves are proportional and never cross; the chapter itself says "against committed rent there is no a*". The break-even exists only for pay-per-use rent, which is divided by headroom, not u, and which the figure does not draw. The figure asserts what the text denies. What resolves it: redraw so that committed rent and own cost both divide by u (no crossing, ratio constant) and pay-per-use rent divides by b and crosses at u*, and update caption and alt text.

8. **Item 1. Research question against Answer in brief.** The question asks "what does it cost to keep the option to rent, move or stop?". The answer prices term (1.07 to 2.66) and region differences only; "move" beyond region and "stop" (stranded capital recovery of an owned system, exit cost, egress) are not priced, and Proposition 6 says "exit cost is not priced". The Answer in brief says only "open for sovereignty and lock-in". What resolves it: narrow the question ("and what does the option to rent on a different term or in a different region cost, where lists price it?") or add one sentence to the Answer in brief that moving and stopping are not priced here.

9. **Items 8, 26. "ratio of 1.07" (Proposition 6, What this means, Summary, Answer in brief range "1.07 to 1.44").** The source gives a 36-month discount of 7% below spot. Spot over committed is 1 / 0.93 = 1.075, which rounds to 1.08, not 1.07 (the earlier 22% gives 1.28). The error is small and goes the way of understating the optionality price, but it is an arithmetic slip that recurs in four places. What resolves it: write 1.08 (or "about 1.07 to 1.08, from a 7% discount") and keep the 22% to 1.28 comparison.

Substantive count: 9.

### Cosmetic

C1. Prose length: raw 6,081 words with headings, captions and tags; trim about 80 words (Answer in brief, What this means and Summary restate the T-verdicts) to sit clear of 6,000 by any count.
C2. Answer in brief still omits Propositions 5 and 7; the research question does not require them, but the Summary carries them.
C3. T3 wording: Answer in brief "holds"; Summary "holds ... and is open as an economic claim". Use one sentence in both ("consistent as an accounting fact; not a test of T3; delivery time untested").
C4. The opening says the chapter "tests T2" and "tests ... T5"; it tests neither disconfirmer. Say "bears on".
C5. Table 21.2 gives headroom b = 0.75 as the base; Table 21.3, the Answer in brief and the code use 1.0 and 0.8, and 0.75 appears only in Hansa. Align the table with the headline.
C6. "Four limits qualify a* ([2150, Michael & Cottier, 2026]...)": the limits are the model's, not Epoch's; the citation does not support them.
C7. Table 21.5 model row gives a GB200 NVL72 cost (EUR 1.96, USD 2.26) whose inputs (rack USD 3.9 million, power) are not in Table 21.2.
C8. The 10.437 kW measured at the wall for Llama 2 70B is applied to the 405B, gpt-oss and DeepSeek-R1 anchors; energy is 7% of cost, so immaterial; say so in the Table 21.2 limitation.
C9. The "throughput factor 0.15" reproduces the InferenceX figure as a fit; the ratio of interactivity limits is 12.5 to 50 = 0.25, so the match is not independent corroboration.
C10. Nebius's US GAAP label remains unverified (open issue 7) yet is counted in "seven of eight".
C11. Proposition 4: "Both can hold: a GPU can leave frontier training and be re-let for inference" is the author's inference; move to What this means or label it as the book's reading.
C12. Table 21.1 note "Proposition 2 counts the euro-dollar rate among capital terms" persists (carried from R2 C8).
C13. Citation labels differ from the bibliography authors (2115, 2171) and nine bibliography entries wait for integration (open issue 14).
C14. Hansa's use of DeepSeek-R1 as the benchmark workload for a regulated insurer: open issue 8 stands.

## Count

Substantive: 9 (objections 1 to 9). Cosmetic: 14 (C1 to C14).
