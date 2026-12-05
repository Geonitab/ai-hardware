# Session report: Chapter 25 (Practice: Nordvik Region and Hansa Mutual)

Branch `chapters/25-practice`, from `claude/affectionate-cannon-2lx2zq`. Date 2026-12-05.

## What was written
- `docs/25_practice_nordvik_and_hansa.md`: about 6,100 words of prose (tables and code excluded), seven propositions, six tables, five YAML records (HWD/TKL-NR-2501, SRD-NR-2501, AIDR-1701 with companions 1702 and 1703, HWD/TKL-HM-2501, AIDR-1751 with companion 1752) and one Python model (34 lines).
- `docs/images/diagram_25_practice.mmd` and `.png` (9 boxes).
- `research/claims_25.md` (22 rows), `bibliography_25.md` (one new source, 2501, ECB rates of 2026-12-04), `appendix_a_25.md`, `glossary_25.md`, `tools_25.md`, `open_issues_25.md` (20 items).

## Rounds
Three rounds: (1) researcher re-opened 10 primary sources; critic and it-architect; (2) editor and critic; (3) final critic (see end of this file for its outcome if recorded). All YAML and Python blocks parse and run; every cost figure is recomputed and matches Chapter 21's model to the euro. `bookengine` could not be installed (pip install of the engine from GitHub failed), so `bookengine test`, `audit_references`, `format_citations`, `check_doc_numbering`, `validate_diagram_readability` and `fetch_eu_law` were NOT run. Citations were checked by script against the bibliography fragments; the diagram was rendered with the repository's mermaid-cli and theme.

## Result of the case (assumed inputs)
Nordvik: u = 0.84% of one 8x B200 server; hosted all-in EUR 59,478 a year; owning EUR 128,540; hall of 1.2 MW would serve 2,951 to 5,903 times its demand; heat margin about EUR 85,000 a year, payback 16.6 years. Hansa: one owned server plus a cloud route EUR 0.0386 to 0.0405 a claim against rent 0.0585 and two servers 0.0679 to 0.0717; reverses at server price 1.83 times, rent list 0.63 times, reserve 17% of a committed server. Verdicts: T2 supported with limits, T3 not tested, T4 and T5 open.

## Facts the integrators must add or reconcile
1. `docs/EXAMPLE_ORGANISATIONS.md`, Nordvik "In this book": candidate site in electricity area SE3; first phase 1.2 MW IT at PUE 1.5 (1.8 MW rated input); 3 MW grid reservation; municipal heat network of 120 GWh a year at 70 °C supply, 2 km from the site (all illustrative; Chapter 25 is the only place for distance and temperature).
2. Hansa "In this book": research cluster of 512 H100-class accelerators (assumption of Chapters 13 and 22); 8% of estate tokens through the cloud route (assumption).
3. Chapter 21 still says about EUR 12,500 a year for Nordvik's hosted option (output tokens only), a EUR 1,500 budget, a tenfold trigger and "about 25%" in its Summary; Chapter 25 supersedes the first two (all-in EUR 59,478; trigger 4.3 billion tokens a month).
4. Chapters 2 and 21 describe different Hansa claim workloads (7,500 and 200,000 output tokens a claim); Chapter 25 treats them as two.
5. Chapters 17 and 22 disagree on site size (3 MW and 6 MW stages against 1.2 MW IT); Chapter 25 uses 1.2 MW as the first phase and 3 MW as reservation. EED Art 26(6) (Chapter 17) against 26(7)(d) (Chapters 19, 22, 25).
6. Identifiers used: AIDR-1701 to 1703 and 1751 to 1752 (builds on AIDR-1700 and 1750 of Chapter 5); HWD/TKL/SRD-NR-2501 and HWD/TKL/SRD-HM-2501 (SRD-HM-2501 is described in prose only). TKL-NR-0201, 1501 and 2101 placeholders are superseded for Nordvik by TKL-NR-2501.
7. Chapter 24 was a stub; references to its six steps follow WRITING_PLAN 2.1 and should be rechecked.
8. The brief said earlier session reports exist (`research/session_report_*.md`); none were on the branch, so inputs for Chapter 25 were collected from the chapters, open-issues files and ledgers.

## Unverified or carried items
See `research/open_issues_25.md`: the MLPerf rules were read on master; the Svk data date is inferred; Art 4 point letter of Directive 2014/24/EU not re-opened in the consolidated text; CRA provisions and dates and EnEfG § 11 carried from Chapters 19 and 22 and not re-verified; no cost for the 2 km heat pipe, pump life, or reserve of a grid connection; the Nebius and Together AI lists are neocloud and one-provider lists.

## Glossary words
Dormant site option; Cloud second route; Demand ladder (`research/glossary_25.md`).

## Outcome of round 3
The round 3 critic reported nine objections (verdict wording, Proposition 5, the screening nature of gate G1, the heat verdict at the EUR 29 price, rate invariance, a number range, labels, citing Directive 2014/24/EU, and the Chapter 21 contradiction). All were applied to the chapter except two: (a) verifying the legal provisions with `fetch_eu_law` (the tool was unavailable; the statements remain labelled as read in Chapters 19 and 22 and are listed in `open_issues_25.md`), and (b) correcting Chapter 21 and Chapter 6, which belongs to the integrators. No fourth round was run, so the stop rule (a critic list with no substantive objection) is not met: the edits of round 3 have not been re-reviewed. The integrators should treat the chapter as complete in content and unverified in law, and run the engine checks listed above.
