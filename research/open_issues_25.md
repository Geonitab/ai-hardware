# Open issues, Chapter 25

1. Volumes: the profiles give no demand, so Nordvik's 2.0 billion output tokens a month and Hansa's 4 million claims at 200,000 output tokens are assumptions of Chapter 21 carried here.
2. Hosted price: one provider's list (Together AI); hosting location not checked; no EU-hosted price retrieved. The decision for Nordvik rests on a factor of 2.2 (all-in) to 10.3 (output-only), not on the price.
3. Inconsistency between Chapters 2 and 21 (Hansa): Chapter 2's cloud agent target uses 7,500 output tokens a claim and EUR 0.20 a claim; Chapter 21's estate case uses 200,000 and a cost per claim. Chapter 25 treats them as two workloads. Chapter 21's Nordvik budget (EUR 1,500 a month) covered output tokens only; Chapter 25 sets EUR 5,000 all-in. Integrators should align.
4. Chapter 17 (3 MW and 6 MW stages) and Chapter 22 (1.2 MW IT, 1.8 MW input) disagree on the site; Chapter 25 uses 1.2 MW as the first phase and 3 MW as the grid reservation. Chapter 22's Appendix A example is consistent with this.
5. Delegated Regulation 2025/2152: the mapping of Art 4(c) to sub-central authorities was not re-opened in the consolidated Directive; the chapter says "sub-central threshold" only.
6. Svk data date inferred from file names; the MLPerf rules were read on master, not the v6.1 tag; 12.5 tokens/s is derived from the 80 ms limit.
7. Whether tokens-as-a-service is an Annex 2 service under Lag (2016:1145) is for counsel.
8. No cost per kilometre for the 2 km heat pipe in the record; payback excludes it.
9. Facts added to the profiles (for the integrators): Nordvik site in SE3, first phase 1.2 MW IT, 3 MW reservation, municipal network 120 GWh a year at 70 °C, 2 km; Hansa research cluster 512 H100-class accelerators; Hansa cloud route 8% of estate tokens. All marked illustrative in the chapter.
10. bookengine could not be installed in this session (the pip install of the engine from GitHub failed), so bookengine tests, audit_references and format_citations were not run; YAML and Python blocks, citations against the bibliography and the diagram were checked by script.
11. Svk figures: 8,150 MW (SE1 to SE3 sum on the page reviewed 10 Nov 2026) against Chapter 17's 8,200 MW on 2026-11-01; not reconciled.
12. Site PUE 1.5 (Chapter 22) against the model's PUE 1.3 for the server cost: two different boundaries (hall design against cost model); not reconciled.
13. CRA provisions and dates (Annex I Part II; application dates) are carried from Chapter 22 and were not re-verified, because bookengine and fetch_eu_law were unavailable.
14. The cost of holding a grid reservation or land option is not in the record; the chapter lists it as the missing number.
15. Pump life for the heat model is not in the record.
16. Chapter 21's sentence that the hosted option costs about EUR 12,500 a year (output tokens only) is superseded by Chapter 25's EUR 59,478 all-in; Chapter 21 should be corrected by the integrators.
17. EED Art 26(6) (Chapter 17) against Art 26(7)(d) (Chapters 19, 22, 25) for the 1 MW cost-benefit analysis: align across chapters.
18. Chapter 24 was an outline stub when this chapter was written; references to its six steps follow WRITING_PLAN 2.1 and must be rechecked against the written chapter.
19. Chapter 21 still carries EUR 12,500 a year, EUR 1,500 a month, a tenfold trigger and the 25% break-even in its Summary; Chapter 6's TKL-NR-0601 keeps 20 tokens/s.
20. Eurostat "excluding taxes" price basis for network charges was not checked against the dataset metadata; the heat margin therefore names taxes and pipe costs, not grid charges, as omissions.
