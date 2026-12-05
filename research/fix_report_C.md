# Fix report, key C (Chapters 12 to 16 and Part IV introduction), branch fix/C

Date: 2026-12-05. Per-chapter detail, with line references, verification sources and rejected review items, is in `research/fix_notes_C_NN.md`; what remains is in `research/open_issues_NN.md` ("Consolidation round" sections). Reviews: `research/review_C_critic_12_13.md`, `review_C_critic_14_16.md`, `review_C_editor_12_14.md`, `review_C_editor_15_16.md`. Two rounds were run (owner fix, then critic and editor reviews applied by each owner). No third round.

Prose by the stricter count (citations kept as text; headings, tables, code, captions and Sources excluded): 12 = 6,992; 13 = 6,985; 14 = 6,990 (was 7,321); 15 = 7,599 (ceiling 8,000); 16 = 6,986. Ceiling 7,000 for all but Chapter 15.

## What changed, per chapter
- **12.** Rack-power gap closed by pointing to Chapter 16 (440 kW installed shelf capacity, 330 kW with three of four shelves, 227 kW MaxP; NVIDIA's SuperPOD guide calls the arrangement N+N). TKL-NR-1201 and HWD-NR-1201 dropped; the Nordvik case uses HWD-NR-2501 and TKL-NR-2501. D1 phrase, T3 wording. Review round: table captions, E1 pointed to Chapter 2, overreaching T1 and Proposition 6 verdicts reworded.
- **13.** T3 restated (no evidence either way). F13: 38 to 56 per cent is the chapter's table rows, with completed-run MFU 38 to about 47 per cent and vendor-run up to 56; Chapter 2's 21.3 to 46.2 is a narrower set. F11: 125 kW provisioned and 90 kW capped labelled, pointer to Chapter 16. Energy-example range, T0 verdict, "training is a small share", checkpoint assumptions, 11 table captions. Hansa cluster size taken from the profile (512 H100-class).
- **14.** Trimmed about 330 words of repetition. HWD-NR-1401 labelled illustrative and superseded for the worked case by TKL-NR-2501 (Mode 1, TPOT 80 ms, output 400). F6 clause on the two ratio ranges. T1 now "premise established, fit across architectures untested, ranking open". Ironwood GA corrected to 31 March 2026 (Cloud TPU release notes, fetched 2026-12-05). Unverified Qualcomm 140 kW removed. AI Act Art 113(c)(i) and 111(2) re-read.
- **15.** F9 inputs stated, not recomputed; EUR 10,000 is a unit step, not comparable with Chapter 21's about EUR 43,500; embedded model files made equal to `charts/cost_model_15.*`; break-even capex added. D1 (with the 17 November 2026 release), D2 column label, F7 (TKL-NR-1501 superseded, Mode 1), F1 pointer. T2 verdict: narrow support, "in size and channel dependence, not in direction"; FP8-peak test labelled a straw comparison, FP4 added; the 24 to 41 per cent claim given with its full span; "chip half of T3" no longer cites accounting life as evidence about buildings. Meta's 5.5-year life removed (not in the cited sources). `check_charts` passes.
- **16.** Rack-power facts verified (GB300 135 kW designed, source 839; Vera Rubin 156/187/227 kW, source 840) and stated once with the shelf arithmetic; D1 phrase and 17 November statement (source 125); T3 stated as open for the hall (grid-scale equipment only, US Q2 2025); class A 41 kW now states its airflow condition (6,437 cfm against a 1,900 cfm tile); feed sizing split between class load and whips; the 1 MW reservation labelled judgement; Nordvik has no data centre today and the 41 kW reading is for the supplier hall (I4); Directive 2023/1791 Art 12(1) reworded; annex claims removed. GB200 NVL72 "shipped 2024" had no source: now "announced 2024".
- **Part IV introduction** (`docs/part_iv_tokens.md`): written (467 words), Chapters 13 to 15.

## New source
[3280] NVIDIA MaxLPS blog, in `research/bibliography_fix_C.md`. It is not in `docs/29_references.md`, so `format_citations --check` and `audit_references` flag it for Chapter 16 until the integrator merges it. Chapters 14 and 15 cite existing numbers (391, 545, 125, 1147). Source 860 is no longer cited in Chapter 16 (renumbering will drop it). I did not run `update_reference_backlinks` (it edits `docs/29_references.md`); the integrator should.

## Could not verify
- Annexes of Directive 2023/1791, Delegated Regulation 2024/1364 and 2024/573 (`fetch_eu_law` serves articles only); the claims were removed or marked unverified in Chapter 16.
- The Vera Rubin and MaxLPS blog: text labels 136 to 101 kW as Vera Rubin, its figure as GB300; unreconciled with the 156 kW datasheet figure; flagged in Chapter 16.
- Chapter 14: NVIDIA LPX and Tom's Hardware figures, Artificial Analysis primary page, T-553/23 appeal status. Chapter 13: Young and Daly papers, IEA, Epoch split, MLPerf dashboard rows, EuroHPC pages; DGX H100 10.2 kW page not re-fetched. Chapter 15: SemiAnalysis and Silicon Data indices, OpenRouter share, Google token statements, LBNL, Samsi. Chapter 12: PyTorch/XLA archive status.
- GB200 NVL72 first availability: no source; Chapter 15 keeps 2025 with its limitation stated, Chapter 16 says "announced 2024".

## What remains
Per-chapter lists in `open_issues_NN.md`. Chapter 15 sits at 7,599 words with no extra headroom. `validate_diagram_readability` still fails for diagrams 19 and 25 and others (not mine); Part V's introduction (`docs/part_v_infrastructure.md`, first chapter 16) is still a TODO stub and was not in my ownership list.

## Cross-fixes needed from others (details in `research/cross_fix_C.md`)
- Chapter 4: lines about 21, 68, 235, 238, 307, 355 (F1: "documented once", "not published").
- Chapter 21 about line 193 and Chapter 23 about line 267: "Meta 5.5 years" is not in the cited sources; Chapter 21 about line 200 quote and source 1147; Chapter 21 should say why 1.15 USD per EUR and five years; Chapter 21 about line 267 mark the Mode 4 record superseded by TKL-NR-2501.
- Chapter 2: name the MFU set behind 21.3 to 46.2 per cent.
- Integrator: front matter has no author's note on AI-assisted drafting (suggested by the Chapter 12 owner); Part V introduction; the Hansa profile now carries the 512-accelerator fact.
