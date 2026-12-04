# Chapter 3 report input (state of docs/03_from_cpu_to_accelerator.md at commit d945bb1 plus the editor's pass in progress, 2026-12-04)

## Counts
- Strict prose word count: 6,713 (paragraphs and list items, with citation links stripped; tables, code, headings, figure line and caption, and Sources excluded; the research-question box, the propositions and the Summary are included). The editor's pass may change it.
- Sources cited: 87 (the chapter's `## Sources` list has 87 entries; 2, 7, 14, 15 are series entries, 203, 208, 209, 231 come from the Chapter 2 range, the rest are 301 to 399 and 320).
- Artefacts: Python block 40 lines, YAML block 32 lines (both parse and run); fragments in `research/glossary_03.md` (30 terms), `research/tools_03.md`, `research/appendix_a_03.md` (Python 76 lines, tested with `python3 -I`; YAML 53 lines, three records).

## The seven propositions
1. Free speedup ended between about 2004 and 2012, and power, not transistor count, became the limit on single-thread performance.
2. Specialisation pays because moving data and decoding instructions cost far more energy than arithmetic (circuit-level evidence; the nearest system-level datum is the first TPU's builder-measured TOPS per watt).
3. A GPU programmable in C was available when deep learning needed arithmetic; AlexNet in 2012 is a hardware event among others, with data and network design as co-causes.
4. Two sources name memory as a limit (AlexNet beside training time, the first TPU beside arithmetic) and a third records it as a design reason; the order L1, L2, L3 is the book's reading, and coexistence fits better.
5. NVIDIA Data Center revenue rose steeply from fiscal 2024 after a mostly pre-ChatGPT fiscal 2023, which is consistent with a demand shock but does not prove one; capital expenditure data begin in 2024 and cannot show one.
6. Compute scaling (chips, money and time) outweighed algorithms in the decomposition found for language models, but no source separates chip efficiency from spend, so "hardware-driven" is not established.
7. Europe's strengths lie upstream, in lithography tools and IP, and no source in the evidence base built for this chapter shows European data-centre accelerator volume; Axelera AI accelerators appear in two documented AI Factory systems with no volume stated.

Verdicts: T0 supported only in a weaker form and open at L3, L4 and L5; T5 open; the Europe sentence supported for tools, qualified for IP, supported only by absence for volume.

## Unverified or open items
- No E1 evidence for any generation step; the argument-table rows are not a systematic sample and no search for documents naming a different limit was run.
- The step to L3 rests on one vendor post (source 333); L4 and L5 are the book's reading, for Part V.
- 16 of the 19 AI Factory sites were not looked up; no volumes of Axelera or SiPearl parts are stated; delivery of the three documented systems is not confirmed (contract announcements).
- No Article 4(2) report or revised target under Decision (EU) 2022/2481 was found (absence of evidence); the Commission's 2027 review is *expected*; the Digital Decade Board's "autumn 2026 review of the Chips Act" is not reconciled with the Chips Act 2.0 proposal of 3 June 2026, which is not assessed; the Board opinion is only retrievable from a Slovenian government copy (source 320).
- First delivery of the V100, general availability of the A100 and H100, the month of the first TPU's deployment, and availability of TPU v2 as such (the 2018 release note does not name v2) are not found.
- Whether a delegated act under AI Act Article 51(3) has changed 10^25 was not searched.
- The Hennessy and Patterson, Dennard and Horowitz texts were read from course-page or mirror copies, not the publisher versions; Hernandez and Brown, Ho et al., Kaplan and Hoffmann are preprints with no peer-reviewed version checked.
- The ASML, SIA and BCG 87 percent, SiPearl, Arm and Graphcore statements are company or analyst statements (E4, E5); US-content dependence of ASML tools is not evidenced.
- Q3 FY2027 length of 13 weeks and the Blackwell Ultra quarter end (27 July 2025) are derived from the fiscal calendar, not stated by the sources; the Vera Rubin step rests on an unaudited release.
- Sources 301 to 399 and 320 are not yet in `docs/29_references.md`; citation labels derive from the bibliography author strings (entries written "Surname, I. and Surname, I." give labels such as "Hennessy & J.L. and Patterson") until normalised.
- The Digital Decade Board and the 16 June 2026 Commission pages are cited or described only partly in the bibliography (319, 320 only).

## Conflicts with other chapters' briefs (WRITING_PLAN section 2.1)
1. Chapter 4 brief: "the generations from Volta to the current and announced data-centre parts". Chapter 3's scope paragraph says the GPU generations between 2012 and 2017 are "Chapter 4"; the brief starts at Volta, so Pascal, P100, NVLink 1 and DGX-1 are in neither chapter. Either Chapter 4 adds a short pre-Volta paragraph or Chapter 3's scope sentence changes.
2. Chapter 1 and the canon T0 in section 0.1 state the binding constraint as having "moved" from L1 to L2 to L3 and, at present, to L4 and L5. Chapter 3 finds the order to be the book's reading, coexistence the better description, and T0 open at L3 to L5. Chapter 1 and Chapter 26 need wording consistent with that (the Chapter 1 "what would show it wrong" for T0 is stated as a generation in which the constraint did not move).
3. Chapter 5 brief: "other hyperscaler and Chinese designs (Ascend and others)" and "European sovereign-silicon efforts (EPI, SiPearl, others)". Chapter 3 names Rhea1 only as a CPU and sends detail to Chapter 5, and names Axelera AI (accelerators in two AI Factory systems); Chapter 5 should say who Axelera is and whether Axelera volume exists, since proposition 7 depends on it.
4. Chapter 5 and Chapter 4 own specifications; Chapter 3 gives only peaks needed for the ridge points (V100 125 TFLOPS and 900 GB/s; A100 dense 312 TFLOPS and 1,555 GB/s; first TPU 92 TOPS and 34 GB/s) and the Chapter 2 values for the H100, B200, MI300X and MI355X. Chapter 4 must use the same numbers and say which precision.
5. Chapter 6 (FPGAs, wafer-scale) and Chapter 7 (CPUs, NPUs, edge): Chapter 3's scope assigns "CPUs, FPGAs and edge silicon" to Chapters 6 and 7 (FPGAs in 6, CPUs and edge in 7: consistent) and Cerebras and Groq to Chapter 6 (consistent). Chapter 7's brief makes automotive and industrial edge a European strength; Chapter 3 does not test it and says the ECA's "focuses on ASICs" (industrial applications such as automotive and manufacturing) is not tested, so Chapter 7 carries that part of the Europe sentence.
6. Chapter 8 brief: no conflict found.
7. Chapters 9, 11, 13, 14, 15, 17, 20, 21, 22: Chapter 3 points to Chapters 9 and 11 for HBM, NVLink and InfiniBand, 10 for the ladder of formats, 12 for the software cost, 13 and 22 for AI Act Article 51 consequences, 14 and 15 for workloads and audited E1 results, 17 for T3, 20 for the EUV chain, 21 for refresh economics; each matches the brief's ownership. Chapter 15's brief says charts under `charts/`; the audited MLPerf results Chapter 3 defers to Chapters 4, 14 and 15 are not yet written there.
