# IT-architecture validation, Chapter 4 (GPUs)

Date: 2026-12-04. Scope: `docs/04_gpus.md` (one Python block, one YAML block), `research/appendix_a_04.md`, `research/tools_04.md`, the arithmetic of Tables 5 to 7 and the diagram source. The chapter was not edited.

## Result in brief

- Both chapter blocks parse and run (`python3 -I`); the chapter's output equals Table 6 in all nine rows and four columns.
- One defect, in `research/appendix_a_04.md`: the B200 and B300 FP16 column used the HGX-board per-GPU figure (2,250 TFLOPS) beside the top-SKU FP8 (5,000). Fixed. No chapter number changes.
- Two non-blocking chapter remarks (below). The diagram source renders.

## Checks and outcomes

| Artefact | Check | Outcome |
|---|---|---|
| Chapter Python (26 lines) | `python3 -I`, exit 0 | Output identical to Table 6 (ridge, batch at ridge, batch-1 bound, spare HBM, all 9 rows). 625/2 prints 312 (Python rounds 312.5 to even); the table says 312. |
| Chapter inputs vs ledger | Each tuple against `claims_04.md` | H100 1,979 / 3.35 / 80: 04a-13. H200 1,979 / 4.8 / 141: 04a-15. B200 top SKU 5,000 / 8 / 192: 04a-20. B300 5,000 / 8 / 288: 04a-21. Rubin 17,500 / 19.2 / 288: 04a-26 (corrected row, footnote 3, dense); at 22 TB/s: 04a-27. MI300X 2,614.9 / 5.3 / 192: 04b-02. MI325X 2,614.9 / 6 / 256: 04b-05. MI355X 5,030 / 8 / 288: 04b-07. All match. Source numbers in the dict (407, 409, 415, 419, 420, 427, 429, 425) match the ledger. |
| Chapter YAML HWD-NR-0401 | `yaml.safe_load` | Parses; 21 lines as `tools_04.md` says. `as_of` loads as a date type, which is intended. Contains no attack tooling; a requirement record only. |
| Appendix Python | `python3 -I`, before and after the edit | Runs, exit 0. Its 40 GB section equals the chapter's Table 6 on every row (set comparison of batch, bound and spare). |
| `tools_04.md` | line counts and descriptions | "26 lines" and "21 lines" are correct; no edit needed. |
| Diagram `.mmd` | `node_modules/.bin/mmdc` | Renders to PNG; only a harmless zenuml store notice. Content has no figures, matching the brief. |

## Arithmetic recomputed

- Ridge points (TFLOPS over TB/s): FP16 139, 201, 295 (V100, A100, H100) and Rubin FP16 208; FP8 591, 412, 625, 625, 911, 795, 493, 436, 629. The Rubin FP8 to FP16 ratio 17.5/4 is 4.4. The Rubin FP8 balance over the H100 is 911/591 = 1.54 (54 per cent).
- Ratios: H200 bandwidth 4.8/3.35 = 1.43; Rubin over B300 FP8 17.5/5 = 3.5; bandwidth 19.2/8 = 2.4; dense FP4 35/15 = 2.33; Rubin over GB200 FP4 35/10 = 3.5. Single-stream bound 480/83.8 = 5.7 and 550/83.8 = 6.6.
- Table 5: 620/1,307 = 47.4 per cent; 720/989.5 = 72.8; 161.2/383 = 42.1; 430/989.5 = 43.5 and 380/989.5 = 38.4 (MFU 38 to 43 as reported); 163/312 = 52.2. All agree.
- Table 7 and section 5: 14.3/8 = 1.79 kW; 120/72 = 1.67 kW; 100 MW/40,000 = 2.5 kW; 4 x 110 = 440 kW; 13,400/1,440 = 9.3; 7 x 144 = 1,008 GB/s; per-GPU FP64 296/8 = 37 and 10/8 = 1.25; MI355X against MI300X FP64 78.6/81.7 is a 3.8 per cent fall (chapter says 4); 2,978 x 4 = 11,912; software factors 11.213/8.080 = 1.39 and 2.829/1.628 = 1.74. All agree.

## What I changed (`research/appendix_a_04.md` only)

1. B200 and B300 FP16 changed from 2,250 to 2,500 TFLOPS. The 2,250 was the HGX B200 board's 36 PFLOPS sparse, halved and divided by 8 (04a-17), which is the 9/4.5/2.25 PFLOPS HGX SKU, while the FP8 column (5,000), capacity (192/288 GB) and 8 TB/s are the top SKU of 04a-20 and 04a-21. The consistent value is derived from the rack pages: GB200 NVL72 FP16/BF16 360 PFLOPS sparse (04a-22) and GB300 NVL72 360 (04a-25), divided by 2 for dense and by 72 GPUs, is 2,500 per GPU. The same arithmetic on the FP8 rows (720/2/72) gives exactly the 5,000 in the FP8 column, so the SKU is one. It is derived (E5), not a printed vendor figure; the row note says so.
2. Rows renamed "B200 top SKU" and "B300 top SKU" (the "HGX/top" label described the mixed state); sources changed to 415, 413 and 415, 416; `generation_steps()` pair names updated to match, otherwise the lookup would fail.
3. Intro sentence now says one top SKU per generation and how Blackwell FP16 is obtained.
4. The comment cited source "503" for the MI455X page; no such entry exists in the bibliography. Changed to 433, the AMD MI455X page (04b-13).

Effect on output: B200 and B300 FP16 ridge 281 becomes 312. Nothing else in the output changes (decode bounds and FP8 ridge points are unaffected).

## Chapter numbers that must change

None. The chapter never prints the B200 or B300 FP16 ridge (its FP16 balance is Volta to Hopper only, plus Rubin 208). `research/trace_04.md` lines 55 to 58 still describe the removed 2,250 and 281; the trace file was outside my edit scope and the chapter text no longer uses them (its own line 72 records their removal), so the stale rows should be deleted by whoever owns it.

## Chapter remarks for the author (no change required to pass)

- Section 2, "at dense FP4 the ratio is unchanged (about 1,800 FLOP per byte on both)": the figures are 35,000/19.2 = 1,823 for Rubin and 15,000/8 = 1,875 for the B300, a 3 per cent difference. "About 1,800" understates the B300 by 4 per cent; "about 1,850" or "1,823 and 1,875" is exact. "Unchanged" is a fair reading at that tolerance.
- The chapter's Table 6 and the appendix rely on 40 GB of weights for "40B at FP8"; consistent.
- Comparing a "sparse specification" 50 PFLOPS with dense figures is correctly avoided in the text.

## Not checked

The appendix runs against its own inputs; I did not re-fetch vendor pages. Ledger grades are as recorded there. `bookengine test` was not run, since the chapter was not touched.
