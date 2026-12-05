# Fix report, session A (Chapters 1 to 5 and 26), 2026-12-05

Branch `fix/A` from `claude/affectionate-cannon-2lx2zq`. Tooling: `bookengine` installed from the pinned engine commit (cloned locally because pip could not reach the repository); `fetch_eu_law` works.

## Changes per chapter
- **Chapter 1:** T3 reworded to the agreed text (thesis, Table 1.1, register, Summary) with a new falsifier; verdict vocabulary supported / consistent / open / not tested; rack power points to Chapter 16 (GB300 135 kW, source 839); Nordvik's assistant is Mode 1 with the single target TKL-NR-2501; prose about 4,900 words.
- **Chapter 2:** F7 (TKL-NR-0201 superseded by TKL-NR-2501, Mode 1), F8 (the Hansa cloud agent is not the estate workload), F13 (MFU range attributed to PaLM and Llama 3, Chapter 13 reports higher), L1 (nested wall, facility meter, grid meter), L2 (filings E2, preprints E4 until peer review), L4 (utilisation sense per chapter); trimmed to about 8,000 words of prose.
- **Chapter 3:** Figure 3.1 caption sourced; T0 now "consistent at L1 and L2, open at L3 to L5, movement not tested", T5 open; D1 phrase; trimmed to about 6,800 words.
- **Chapter 4:** F1 and F2 (rack power defers to Chapter 16; 440 kW is nameplate shelf capacity), F14 (FP8 ridge columns renamed and reconciled), D1, V1 (facility binding is Chapter 16's reading, not measured), V3, T3 wording; BIS licence citation corrected to 742.6(a)(6)(iii); the FP16 board figure marked derived; diagram 4 created and rendered; about 7,000 words.
- **Chapter 5:** D1, V3, V6 ("supported for financing and volume, open for T5 as stated"), records marked chapter-local illustrative, an InferenceX sentence that mixed two throughput figures separated; diagram 5 rewritten and rendered; about 7,000 words.
- **Chapter 26:** Table 26.1 is the single master verdict table (T0 to T5, one word per sub-claim); T3 rewritten; Meta building-life figures removed because the citation does not support them; about 7,000 words. Parts I, II (486 words) and VII (464 words) written or revised. Diagrams 1 and 26 redrawn.
- Final verdict pass read fix/A (8411606), fix/B (3e01285), fix/C (9c23526), fix/E (91576f3) and the base for Chapters 15 and 17 to 21 (940e9d8). **fix/D did not exist**, so Chapters 15 and 17 to 21 were read from the base. No verdict changed; the details are in `research/fix_report_A_part_notes.md`.

## Could not be verified
- AMD MI300X, MI355X and MI455X pages (HTTP 503), the B200 datasheet (Chapter 2), InferenceMAX (paywalled), Intel, TOP500 and EuroHPC rows (Chapter 4).
- Chapter 3: 10-K rows for fiscal 2023 and 2024, the Compute and Networking split, vendor release notes, Hernandez, Ho, Epoch and Thompson figures.
- Chapter 5: call transcripts, Marvell filings, AWS price files, Epoch AI, Chinese vendor pages, SemiAnalysis report, Anthropic posts, MLCommons pages.
- Claims-file rows were not compared line by line for Chapter 4. Details in `research/open_issues_0N.md`, section "Consolidation (fix/A)".
- The critic, fact-check and editor rounds were done by the chapter workers in one pass each, not three; some brief step-2 coverage is partial as listed above.

## What remains
- Re-read Chapters 1 and 26 against fix/D once it exists (T2, the T3 accounting-life row, Chapters 17 and 24 T3 wording).
- Two tests fail outside my files: captions in Chapters 7, 9, 19 and 30, and the LaTeX caption test (failing on the base too).
- `validate_diagram_readability` still flags diagrams 11 and 18 (not mine).

## Cross-fixes needed from others
See `research/cross_fix_A.md`: Chapters 7, 9, 19, 30 captions; Chapter 16 "profiles undefined"; Chapter 21 source 141 for Meta; Chapter 17 "4.4"; glossary verdict words; grades in 7, 11, 17.

## New sources
None; `research/bibliography_fix_A.md` was not created.
