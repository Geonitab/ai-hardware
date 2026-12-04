# Session report: Chapter 3 (From CPU to accelerator: how AI hardware came about)

Date: 2026-12-04. Same session and branch as Chapter 2 (`chapters/02-foundations`); see `research/session_report_02.md` for the shared setup, checks and decisions. Nothing was merged, no pull request was opened, `docs/29_references.md` was restored before every commit.

## What was written

- `docs/03_from_cpu_to_accelerator.md`: about 6,700 words of prose by the strict count (6,994 counting citation links as words; ceiling 7,000). Seven numbered propositions, each with a *Wrong if* clause. 87 sources cited. An argument table (seven rows, each marked source-stated (s) or the book's reading (b)) and a dated status register (one product and one grade per source number, ordering convention stated), a Python artefact (40 lines, growth rates and ridge points) and a YAML claim-dating record (32 lines) with a practical guide, `### Across the usage modes`, `### Nordvik Region and Hansa Mutual`, `## What this means`, Summary and Sources.
- Diagram `docs/images/diagram_03_from_cpu_to_accelerator.mmd` and `.png` (layers as parallel lanes, dashed non-causal edges, three evidence styles).
- Evidence: `research/claims_03.md` (Parts A to D plus late additions; corrected after each fact-check), `research/bibliography_03.md` (sources 301 to 399 less the unused 336, 376 and 320 is the Digital Decade Board opinion; duplicates of Chapter 2 sources 203, 208, 209 and 334 removed), `research/open_issues_03.md` is NOT written separately: the open items are listed below and in `research/_work/ch03_report_input.md`.
- Fragments: `research/glossary_03.md` (30 terms), `research/tools_03.md` (3 rows), `research/appendix_a_03.md` (Python 76 lines, YAML 53 lines).

## Rounds

Critic: four rounds (R1 17 substantive objections, R2 10, R3 2, R4 none). Fact-check: four rounds (12, 12, 9 and 1 mismatches, all applied). IT-architect: three rounds, no arithmetic error after round 1. Editor: one pass after round 3. Stop rule: criterion (a) met in round 4 (critic: no substantive objection); (b) fact-check mismatches all applied after the last report; (c) editor applied; (d) four rounds.

## Checks (bibliography fragment merged in a working copy, then restored)

`format_citations --check` 0 problems; `audit_references` 0 malformed, 0 missing anchors; `check_doc_numbering`, `validate_heading_capitalization`, `validate_figure_captions` pass; Mermaid diagrams of my chapters render and are readable at 800 px (the template `diagram_02_conclusions.png` diverges from its source; not mine). `bookengine test -q`: 3 failures, none in my files (stub-chapter length and paragraph tests; LaTeX captions test).

## What the chapter finds

- T0 is supported only in a weaker form: sources name memory beside arithmetic and training time (AlexNet, the first TPU) and as a design reason (GPT-3); the order L1, L2, L3 is the book's reading and coexistence describes the history better; the step to L3 rests on one vendor post; L4 and L5 are for Part V.
- The counter-position (algorithms and data) is answered only in part: on one vision task algorithmic efficiency gained 44 times against 11 for Moore's law; in the decomposition found for language models compute scaling contributed more than algorithms. The chapter does not apportion progress between hardware, algorithms and data.
- Europe: the Chips Act has no 20 percent figure (it is in Decision (EU) 2022/2481, Article 4(1), point (2)(b)); the ECA finds the strategy very unlikely to be sufficient for it; the sentence "Europe's strengths lie upstream" is supported for lithography tools, qualified for IP (Arm is UK-registered and SoftBank-controlled), and for data-centre accelerator volume supported only by absence in this chapter's evidence base (Axelera AI accelerators appear in two documented AI Factory systems, no volume stated). T5 is open.

## Decisions and facts other chapters and the integrators must know

1. **Pre-Volta GPUs.** Chapter 3's scope sentence sends the 2012 to 2017 GPU generations (Pascal, P100, NVLink 1, DGX-1) to Chapter 4, but Chapter 4's brief starts at Volta: either Chapter 4 adds a short pre-Volta paragraph or Chapter 3's sentence changes.
2. **T0 wording.** The canon (WRITING_PLAN 0.1) and Chapter 1 state that the constraint "moved" L1, L2, L3 and now L4, L5. Chapter 3 finds the order is the book's reading and T0 open at L3 to L5. Chapter 1 and Chapter 26 should word T0 consistently with Chapters 2 and 3 (the Chapter 1 disconfirmation for T0, "a generation in which the binding constraint did not move", is compatible).
3. **Chapters 4 and 5 specifications.** Chapter 3 gives peaks only for ridge points (V100 125 TFLOPS and 900 GB/s; A100 dense 312 TFLOPS and 1,555 GB/s; first TPU 92 TOPS and 34 GB/s; the H100, B200, MI300X and MI355X values of Chapter 2). Chapters 4 and 5 must use the same numbers and say which precision. Chapter 5 should say who Axelera AI is and whether volume exists.
4. **Chapter 7** carries the part of the Europe sentence on industrial and automotive edge silicon, which Chapter 3 does not test.
5. **Chapter 4, 14, 15** carry E1 evidence (audited MLPerf) for later generations; Chapter 3's evidence base holds none for the pre-2017 generations and says so.
6. **Status as of 2026-12-04, per the vendors:** Rubin, Ironwood, Trainium3 and Maia 200 are shipping or deployed according to vendor statements (E4), not roadmap items; Chapters 4 and 5 should say "per the vendor" the same way.
7. **Grades used:** vendor general-availability and status statements E4, announcements and datasheets E3, company filings E2, preprints with no peer-reviewed version found E4 (reports) or E5 (estimates), as in Chapter 2.
8. **Late correction:** the first TPU's "30 to 80 times in TOPS per watt" is the abstract's figure; the paper's body gives 14 to 34 times with host power included and 25 to 83 times with it subtracted. Any chapter that quotes the 30 to 80 figure should say which.

## Not verified or open

No E1 evidence for any generation step and no search for documents naming a different limit (the argument-table rows are not a systematic sample); 16 of the 19 AI Factory sites not looked up and no Axelera or SiPearl volumes; no Article 4(2) report or revised target under Decision (EU) 2022/2481 found (absence of evidence), the Commission's 2027 review is *expected*; the Digital Decade Board opinion is retrievable only from a copy hosted by the Slovenian government and is an expert-group opinion, not a Commission position; first delivery of the V100, general availability of the A100 and H100, the month of the first TPU's deployment and TPU v2 as such not found; whether a delegated act under AI Act Article 51(3) changed 10^25 not searched; Intel Crescent Island row rests on the evidence file (page returned 403); Hennessy and Patterson, Dennard and Horowitz were read from course-page or mirror copies; Hernandez and Brown, Ho et al., Kaplan and Hoffmann are preprints with no peer-reviewed version checked; derived dates (the 13-week quarter, the Blackwell Ultra quarter end) come from the fiscal calendar.

## Glossary words wanted

All in `research/glossary_03.md`. Principal: Dennard scaling, dark silicon, end of free speedup, domain-specific architecture, tensor core, mixed precision, scaling laws, compute-optimal training, announced versus shipped, general availability, argument table, status register, claim-dating record.

## Suggestions for shared files (not edited by this session)

`docs/EXAMPLE_ORGANISATIONS.md` "Where each fact appears": no row lists Chapters 2 and 3; no new organisational fact was introduced. `docs/29_references.md`: integrate sources 201 to 281 and 301 to 399 from the fragments.
