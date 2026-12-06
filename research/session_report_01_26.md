# Session report: Chapters 1 and 26 (and Part I and Part VII introductions)

Branch `chapters/01-26-introduction-conclusions`, from `claude/affectionate-cannon-2lx2zq`. Date 2026-12-05.

## What was written
- `docs/01_introduction.md` (about 4,700 words of prose, one YAML thesis register), `docs/26_conclusions.md` (about 6,300 words, YAML verdict register), `docs/part_i_the_question.md`, `docs/part_vii_conclusions.md`.
- `docs/images/diagram_01_introduction.mmd/.png` and `docs/images/diagram_26_conclusions.mmd/.png` (rendered with the repository's mermaid-cli and theme). The template leftover `diagram_02_conclusions.*` was removed (no file references it after this change).
- `research/claims_01.md`, `claims_26.md` (maps to the line of each earlier chapter that holds the finding), `glossary_01.md`, `bibliography_01.md` and `bibliography_26.md` (no new source), `integration_notes.md`, `factcheck_01_26.md`, `critic_01_26_round1.md`.

## Rounds
One full round of critic and fact-check, applied to both chapters (see the two review files). A second critic round was not run, so the stop rule is not met: the edits made after round 1 are not re-reviewed. Chapters 24 and 25 were fetched twice (2026-12-05); Chapter 24 changed editorially between fetches and no cited finding changed.

## Not run
`bookengine` could not be installed (pip cannot fetch the engine), so `bookengine test`, `audit_references`, `format_citations`, `check_doc_numbering`, `validate_diagram_readability` and `fetch_eu_law` were not run. Substitutes: citation numbers and labels checked by script against the fragments, YAML parsed, em-dash and word counts, diagrams rendered. No law was re-opened; Chapters 1 and 26 state no article.

## Where the chapters differ from the plan's thesis wording (adjusted in Chapters 1 and 26)
1. T0 split into four claims (movement, present step, unit cost, demand), because the chapters test them with different evidence (Chapters 4, 15, 17, 18).
2. T3 no longer says chips are replaced "in quarters": Chapter 17 found no source; it names two comparators (vendor cadence about a year, expected; buyer accounting life about six years in one filing) and a late-binding clause labelled speculation, with its own falsifier.
3. T5's falsifier is read as an effect on a buyer, because the only measured effects fall on vendors (Chapter 20). Disclosed in Chapter 1. The plan's wording (`WRITING_PLAN.md` 0.1) and `BOOK_BLUEPRINT.md` should be updated by the integrators.
4. T4 "strongest European case" became "best-documented"; the sink clause is open (Chapters 16, 19, 22, 25).
5. Verdict vocabulary introduced: supported, supported in part, open, weakened, not supported (with "with limits" as a qualifier). Chapters differ on T3 (17 and 24: open overall), T5 (5, 11, 20, 21 supported for narrower claims; most others open), T2 (25: consistent, not tested). Chapter 26 states T3 open overall, T5 supported in part, T2 supported with limits.

## Verdicts (as of 2026-12-04)
T2 supported with limits; T0(a), T0(b), T0(c), T1, T4, T5 supported in part; T0(d) and T3 open. One falsifier met (T3, against the buyer's accounting life).

## For integrators
See `research/integration_notes.md` (rack power in Chapter 4 against 16; the "quarters" text in Chapter 18:228; Nordvik site and ledger-target identifiers; cost-model inputs of Chapters 15 and 21; Svk national peak in Chapters 17 and 18; duplicate source numbers) and the last section of `research/factcheck_01_26.md` (Chapter 17 line 52 cites 1704 for a figure whose source may be 1707; sources 3 and 1289 duplicate). Chapter 1 cites *Architecture as Code* without a chapter number because the plan's "Chapter 1" is not in the verified map. Unresolved critic items not applied: nesting of the two required `###` sections in Chapter 26, a practical-guide form for the Monday section, and trimming repetition of verdicts.

## Glossary words
L1 to L5, thesis register, falsifier, outcome of a falsifier check, verdict words (`research/glossary_01.md`).

## Consolidation (fix/A, pass 1)
- Chapter 1: T3 reworded to the exact wording of FIX_BRIEF D3 (thesis text, Table 1.1 falsifier, register v1, reading rule for T3, summary). Verdict vocabulary replaced by the four words supported, consistent, open, not tested (V1 to V7). Answer in brief rewritten to match Chapter 26. GB300 rack power (135 kW designed, source 839) added to the observations; Chapter 16 named as holder of the record (F1). Svk pause labelled "legal form open". Nordvik citizen-facing assistant named as Mode 1 with the single ledger target TKL-NR-2501 (F7). Source 839 added to the Sources list.
- Chapter 26: verdicts restated per part in four words in a new Table 26.1 (master table), the claim-by-claim text, the register v2 and the summary. T3 section rewritten for the new wording: the "met against the buyer's accounting life" finding is gone (the accounting life is now part of the claim, supported as an accounting fact); the order-of-decisions sentence is "not tested" and labelled speculation. Table 26.1 of the old file is now 26.2 (disconfirming observations) and 26.2 is 26.3. No observation counts as met. F7 sentence added. Prose about 7,000 words, Chapter 1 about 4,900.
- Figures checked against Chapters 4, 5, 6, 7, 9, 10, 11, 13, 15, 17, 18, 19, 20, 21, 22, 23, 25 as they stand on fix/A; primary sources re-opened: Svk news item of 2026-12-03 (50 MW, until 2027-06-30, about 2,750 MW directly affected) and the NVIDIA GTC 2025 post ("an annual rhythm"). Diagrams 01 and 26 redrawn (short labels) and pass validate_diagram_readability.
- Part I, II and VII introductions: 435, 486 and 464 words.
