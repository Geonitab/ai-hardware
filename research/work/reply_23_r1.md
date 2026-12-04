# Reply to round 1, Chapter 23 (2026-12-04)

Prose after revision: 6,831 words by the counter used here (headings, tables, code, citation labels and Sources excluded), against 6,688 for the same counter on the first draft; the writer's earlier count method gave 6,878 for the draft, so the equivalent figure is about 7,020. The chapter was cut in many places to pay for the additions. YAML blocks: chapter 58 and 52 lines, appendix 127, 12, 15 and 71; all parse with PyYAML.

## Lead's decisions

- "Mature" is gone from the answer in brief, Proposition 5, the conclusions and the Summary. One wording is used in all four places: confidential computing on accelerators is *suitable for named threat models and workloads and a pilot otherwise*, with "suitable" defined in the conclusions by four conditions the buyer can check (software or logical-access adversary; platform on the supported list; overhead measured on the organisation's own workload; verifier recorded as a dependency with an exit path). The case for adoption now includes the Intel TDX reviews (2362) and the controlled-facility argument.
- T3 is "weakly supported" on the operating half and open on the replacement cycle; T5 is documented at the container toolkit, open at attestation and open for AMD. T2 and the binding constraint are reported in the Summary; fleet failure rate is stated to be an operating loss within L1 and L2 and not a layer (opening and Summary).
- Llama 3: the six GPU terms (148, 72, 19, 17, 6, 6) are printed, both 58.7 per cent (the paper's text, the sum of the printed column) and 64.0 per cent (derived from counts) are given, the paper's own effective training time above 90 per cent is stated, and the source is said to disagree with itself. The 268 is kept because ledger row 23A-05 lists all six terms; ledger row corrected (the nine listed rows sum to 389).
- Scale: stated in the opening question, the answer in brief, a paragraph after the interruption table and the Summary that all interruption and goodput evidence is training at 1,000 to 16,000 GPUs, that no inference-fleet figure and no 100 to 1,000 GPU estate was found, and which rows transfer (8-GPU job MTTF of 47.7 days; Delta availability).
- WEEE Article 13 corrected in the chapter and in ledger row 22C-40 (the row still carried 15 August 2018).

## Critic objections

1. Done. Question restated as what the evidence supports at the scale measured; scale paragraph added.
2. Done. Proposition 8 restated as a testable claim (loss from protection settings, not the grid fault alone, one incident); Proposition 7 narrowed to the sanitisation of accelerator boards, network cards and DPUs; Proposition 5 defined (see above).
3. Done. Case for adoption extended (TDX reviews, controlled facility); "mature" defined away and one wording used throughout. The consortium scoping stays in the threat model as counter-evidence.
4. Done. "In the vendors' own documents" removed; attribution is to what the researchers report on their project pages, said to be so. TEE.fail relay sentence replaced by the fact-checker's text. The three pages were not re-opened this round; the weaker attribution makes that unnecessary, and the open issue is recorded.
5. Done. Mean below 9 per cent, abstract below 7 per cent for most typical queries, the different CPU TEEs, the 2.5 tokens per second configuration and the preprint status are all stated; "near zero for the largest model" removed from the headline.
6. Done. Buyer's implication, isolation rule, vendor-scoping synthesis and facility implication moved to new "Conclusions:" subsections or to the decision rule; the "survived" remark in the evidence paragraph removed; the opening claim reworded.
7. Done. Summary reports T2 and the binding constraint, calls the T3 operating half weakly supported and T5 at attestation open; the sentence "a faster chip does not remove" removed. The Summary was shortened and adds no claim.
8. Done. See lead's decisions.
9. Done. The block now has `stated_with`, `boundaries`, `rules`, per-user, per-accelerator and per-rack terms, joules at gpu, it_at_ups, wall and meter, and euro per million tokens; the Chapter 22 boundary names are used and `gpu` and `system` are mapped explicitly as device-level names inside it_at_ups; Regulation 2024/1364 (2226) is cited for the UPS output and supply input; the ISO/IEC preview is stated as a preview.
10. Done (a to d). See lead's decisions; "confirmed or suspected" confirmed by the fact-checker and the ledger quote completed.
11. Done. Delta wording corrected; GH200 variant, academic mix and 92 per cent mitigation added.
12. Done. One scope statement; Proposition 1 now reads "for synchronous training"; Mode 1 row no longer says "counted at the API" and says a failed replica is lost capacity (labelled as without inference data).
13. Done. Sample (23 devices found by other means), authors' experience and the meaning of the figure stated; Summary tempered.
14. Done. Step 4 now re-runs the triggering workload within a tolerance or in a deterministic mode and is labelled the book's adaptation.
15. Done in part. X8 numbered (2326) and cited for January; 2332 repointed to the 2026 folder; the three counts are no longer presented as a trend and the scope differences are stated. Not done: filtering to data-centre Linux branches (the table was not re-counted).
16. Done. Discoverer's allegation (bypass, persistent control) with E4 grade and the scoring difference (6.6 and 6.4 against 7.2) added, citing 2341.
17. Done. A "Vendor remote services" paragraph (reported opt-in service, "no kill switch", legislative proposal, all secondary, E4) with sources 2347 and 2369. X2 and X3 are not cited.
18. Done. The row says no supply-chain incident on accelerators was found; the RAND vectors were removed from it.
19. Partly. The earlier volume is cited in the required form and the sentence no longer asserts United States regulation content beyond pointing to its treatment there; no external EAR source was added (bibliography range full). Recorded as open.
20. Done. DORA Article 2(1)(n) and 2(3) added to the ledger (23D-58) and cited; the Omnibus sentence removed; X5 numbered (2346) and cited for a positive statement.
21. Done. Time-slicing removed from the rule, the table says "not covered", the cost of the top rung is stated and operator practice noted.
22. Done in part. Scope, dates and the Swedish and implementing-act detail replaced by pointers or removed (law subsection cut by about 120 words); article-to-control mapping kept. Declined: cutting the six-filer table, because Chapter 21 as it stands does not hold it; flagged in the open issues.
23. Done. 16,384-GPU case *expected*, 131,072-GPU case *speculation*; CRA date *observable*, market consequence *expected*.
24. Done. One grading rule stated before the interruption table and referred to in Proposition 4; discoverer write-ups wording replaced.
25. Done. AWS statement added (E4, storage media only, silent on baseboards) with source 2320; the thin-record claim restricted to boards, NICs and DPUs.
26. Done in the main places (AMD, time-slicing, national rules, paper not read); a few "was not opened" remain where the limit is the point.
27. Done. "Best-documented" and "the one measured" replaced.
28. Partly. ECC cost cited to the primary page (2336); the withdrawn NIST text and deprecated ATLAS file are caveated in their Sources entries; the Microsoft 10-K third-party copy is flagged there too and not replaced.
29. Done.
30. Done. Azure regions marked as launch regions; EUCS dated.
31. Declined for the serial comma: neither STYLE_GUIDE nor AUTHOR_PERSONA contains the rule, and Chapters 22 and 23 use both forms. "Survived" removed.
32. Left to the integrators (open issues).
33. Done. Data paths described generically; "low-cost interposer" removed; disclosure to the vendor stated with remediation status not established.
34. Done in part. Sovereignty paragraph cut to three sentences, retired-statistics table kept (it supports no length cost as a table) and the chapter held to the ceiling elsewhere. Diagram not checked against readability limits; not changed.

## Fact-check corrections applied

Delta MTBE sentence; Zhu abstract and ITL figures (5.29 and 6.87); TEE.fail relay sentence; Kokolis validation range; NERC mechanism sentence; Titan sentence (six-year production period, failures from 2016, "Kepler" removed); Ecodesign firmware sentence; WEEE Article 13 (chapter and ledger rows 22C-40); Summary lives; link labels normalised by the engine's canonical form; the DCGM earlier field name removed (unverifiable; ledger row 23B-52); January bulletin numbered; CRA Annex III note on network interfaces added; DORA Article 2 row added to the ledger. The confirm-against-Book-15 item (chapter numbers 6 and 8): the pointer to Chapter 8 was dropped with the cut; Chapter 6 remains and is unverified here.

## IT-architect findings

4, 5, 6, 9, 10: the chapter and appendix retirement and metrics blocks now share keys and structure (`decided_by`, `contract`, `registers_updated`, object-valued `volatility_statement`, `stated_with`, `boundaries`, `rules`); the appendix adds only `unit`, `note` and two assets. 8 (water term) belongs to Chapter 22. 11, 12, 15, 17 are for Chapter 22, Chapter 19, Chapter 25 and the integrators. 13 consistent.

## Figure

Not changed; the claims it carries (procure, accept, operate, defend, refresh, retire with the controls named) are unaffected.
