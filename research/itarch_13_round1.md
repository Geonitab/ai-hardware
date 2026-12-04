# IT architecture review, Chapter 13 (Training hardware), round 1

Scope: `docs/13_training_hardware.md` (443 lines), `research/appendix_a_13.md`, against `research/claims_13.md`. The chapter was not edited. Line numbers refer to the chapter unless "App." is given.

## Method and result of the mechanical checks

- Extracted every fenced block. The chapter has two: the Python block (lines 131 to 163, 31 lines) and the YAML record HWD-NR-1301 (lines 294 to 330, 35 lines). Both are under 60 lines. Appendix A has five Python blocks, three output blocks and one YAML block.
- Ran the chapter script and the four appendix scripts with `python3 -I`. All run without error. The printed output matches the output reproduced in Appendix A and the chapter's table and prose, except where findings 5, 8 and 17 say otherwise.
- The chapter YAML parses with PyYAML (`yaml.safe_load`). `parameters`, `tokens` and `mfu_planned` load as floats, `gpu_hours_planned` as int, `next_review` as a date. The Appendix A.13.5 YAML is byte-identical to the chapter's. The `notification_check.py` script reads the record and reproduces 8.40e19 and 9.11e19.
- Identifier HWD-NR-1301 follows the pattern HWD-NR-NNSS (NN = 13), is defined in the chapter and collides with nothing. HWD-NR-1201 in Chapter 12 is distinct.
- Every `[NNNN,` citation in the chapter appears in `## Sources`, and every Sources entry is cited.
- No block contains attack tooling. Assumptions in the Python block and the YAML are marked.
- Independently recomputed and found correct: 6ND for Llama 3 405B (3.79e25), DeepSeek-V3 (3.29e24), Chinchilla (5.88e23); 16 B/param (1.12 TB); H100-hours (412,875); wall-clock days at the unrounded input (16.8 and 4.2); checkpoint sizes, per-GPU shares and write times (4.86, 5.67, 6.48 TB; 297, 346, 396 MB; 2.4, 48.6, 486 s); 419/54 = 7.76 a day, one per 3.09 h, one per 50,677 GPU-hours; 148/419 = 35.3% and 268/419 = 64.0%; 6.50 × 2,048/1,000 = 13.3 a day and 1.7 times the Llama 3 rate; OPT 47.1%; MLPerf ratios 2.21, 2.80, 3.68, 4.61, 30.2%; MI355X against B200 5.6% to 8.7%; TPU7x against GB300 11%; the six slice energies (1,608, 2,928, 2,234, 1,732, 1,948, 1,208 kWh) and ratios 1.69, 0.93, 1.29; the 973 W anchor (498.0 kW over 512); 21.6, 30.0 and 39.3 GWh; 141 tokens/s/GPU; 342 TFLOP/s; 0.0074% and 8.4 minutes; the 10^25 chip-hour and day table (all cells); 6.6e24, 66%, MFU 0.60, 7.1e22 and 0.7%; 13.7 months; the guideline examples (6.6e23, 7.5e22); 58.98 H100-hours; YAML ratios 0.0008 and 0.0025; and 7.7e24 = 1e25/1.3.

## Findings

Severity: S = serious (wrong or misleading in a way a reader would act on), M = moderate, L = low.

### Technical accuracy of parallelism statements

1. **S. Pipeline bubble formula read as an idle fraction (line 50 table; line 54; App. A.13.1 `bubble()` and its output).** The chapter calls (p−1)/m "idle fraction" and gives 23% at m = 64 and 5.9% at m = 256 for p = 16. The source (ledger C13A-18, Narayanan et al., §2.2) defines the bubble time fraction as t_pb / t_id = (p−1)/m, the bubble relative to the ideal useful time, not to the total step time. The share of the step that is idle is (p−1)/(m+p−1): 19.0% at m = 64 and 5.5% at m = 256. The ledger's own wording ("idle fraction") has the same error. Correction: write "bubble time as a fraction of ideal compute time, (p−1)/m, for a non-interleaved schedule with equal stage times; the idle share of the step is (p−1)/(m+p−1), 19.0% and 5.5%", and note that the interleaved schedule divides the bubble by the number of chunks v (ledger C13A-18). Fix `bubble()` and its printed label in Appendix A.

2. **M. Heaviest-traffic families "sit inside the scale-up domain" (line 54) against the chapter's own evidence.** DeepSeek-V3, cited in the same paragraph, runs 64-way expert parallelism across eight nodes, with tokens dispatched to at most four nodes, so its heaviest traffic crosses InfiniBand (ledger C13A-24, NVLink 160 GB/s against 50 GB/s). The expert row (line 51) also says "the densest fabric available". The tensor row says "tensor degree up to the GPUs per server", which is Narayanan's Takeaway #1 for g-GPU servers (C13A-17); with a 72-GPU NVLink rack the scale-up domain is larger than the server. Correction: say that tensor and sequence parallelism are placed inside the scale-up domain, that expert parallelism is placed on the densest fabric and in DeepSeek-V3 spans nodes, and that the server-sized rule is the source's, with the NVL72 reading the book's.

3. **M. ZeRO stages are not stated, and the traffic unit differs from the memory unit (line 30 against line 48).** Line 30 uses Ψ as bytes (16Ψ bytes). Line 48 gives traffic as "2Ψ" and "3Ψ" without a unit, but the ZeRO paper counts elements per step (ledger C13A-12), which at 16 bits is 4Ψ and 6Ψ bytes. The row also folds three stages into "with ZeRO". Correction: state "elements per device per step"; name the stages (stage 1 partitions optimiser states, stage 2 adds gradients, both 2Ψ; stage 3 adds parameters, 3Ψ, 1.5 times the baseline); and say that DeepSeek-V3 used ZeRO-1 data parallelism (C13A-24), which the layout sentence on line 54 omits.

4. **M. Sequence or context parallelism row rests on Ulysses alone (line 52; line 54).** The row (two all-to-alls, constant volume, head count bounds the degree) is the Ulysses design (C13A-25). The same paragraph reports Llama 3 context parallelism of 16, whose implementation is not in the ledger. The head-count bound, flagged as the book's inference, holds for an all-to-all head-split design and need not hold for other context-parallel schemes. Correction: either add a ledger row for Llama 3's context-parallel method from the paper and say which design each number belongs to, or label the row "Ulysses-style" and drop the implication that it describes Llama 3's context parallelism.

### Compute, utilisation and unit consistency

5. **S. Headline utilisation range "38% to 57%" mixes MFU and HFU (lines 7, 19, 355; line 73).** The highest MFU in the table is 56.3% (Megatron, A100). The values 57.8% (PaLM) and 57.0% (Korthikanti) are hardware FLOPs utilisation, which counts recomputation. Line 73 correctly says the stated MFUs lie "between 38% and 57%", and 56.3% rounds to 56%. Correction: "38% to 56% model FLOPs utilisation (HFU up to 58%)" in the answer in brief, proposition 2 and the summary. Also note that 47% (OPT) and 52% (Megatron 1T) are derived or per-GPU figures, not stated MFU.

6. **M. AI Act estimate for a mixture of experts uses activated parameters while the guideline text, as recorded, says total parameters (lines 28, 221, 284; ledger 13C-18).** The ledger quotes the guidelines as "P refers to the total number of model parameters" for C ≈ 6PD and records only the dense case. The chapter's step 2 tells a reader to use activated parameters for a mixture of experts. For DeepSeek-V3 that is 3.29e24; on total parameters it is 6 × 671e9 × 14.8e12 = 5.96e25, which is above 10^25. The two readings are on opposite sides of the threshold, so line 221 ("a third of it") and step 2 depend on a point the ledger does not settle. Correction: read paras 127 to 130 and footnote 14 of C(2025) 7719 for the mixture-of-experts treatment and add a ledger row. Until then state both figures and say that the guideline's treatment of sparse models was not established.

7. **L. Unit error in the chip-hour formula (line 213).** "chip-hours are 10^25 / (peak × MFU)" gives chip-seconds with peak in FLOP/s. Correction: 10^25 / (peak × MFU × 3,600).

8. **L. Displayed arithmetic does not reproduce its result (lines 39 and 40).** 4.1 × 10^5 / 1,024 / 24 = 16.7 and 4.1 × 10^5 / 4,096 / 24 = 4.17. The stated 16.8 and 4.2 come from the unrounded 412,875 (Appendix A). Correction: write 4.13 × 10^5 in the rows, or state that the days use the unrounded hours.

9. **L. Llama 3 MFU and TFLOP/s are not reproducible against 989 (line 68).** 430, 400 and 380 TFLOP/s against 989 give 43.5%, 40.4% and 38.4%. The reported 41% for 400 implies a denominator of about 976. The cell says only "Denominator not stated". Correction: add "430, 400 and 380 TFLOP/s are 43.5%, 40.4% and 38.4% of 989; the reported 41% does not follow from 989". Also say on line 77 that the run average of 342 TFLOP/s is 34.6% of 989, which is below the 38% floor of the headline range.

10. **L. 14 accelerators is the exact lower bound with no headroom (line 37).** 1.12 TB / 80 GB = 14.0, with no memory left for context, buffers or fragmentation. "At least 14" is true but reads as a sizing. Correction: say "at least 14, with no headroom; in practice more, before activations".

11. **M. 10^25 FLOP "beyond any single AI Factories allocation" is conditional on BF16 and MFU 0.4 (lines 7, 23, 359 against line 258).** Line 258 says an FP8 recipe could reach 10^25. The same 4,644,864 GPU-hours at the FP8 dense peak of 1,979 TFLOP/s (line 75) and MFU 0.4 give 1.3 × 10^25. Correction: add "in BF16 at MFU 0.4" to the three places, or soften to "not at the BF16 peak and planned utilisation".

12. **M. "Years on a mid-range one" is not supported for the mid-range machine the chapter names (lines 7, 23, 359; table line 219).** Arrhenius, which EuroHPC calls mid-range, takes 191 days (0.52 year) at MFU 0.4 used whole. Years apply to Berzelius Ampere (3.4) and 512 H100 (1.6). Correction: "months to years on a mid-range one" and name the cases. "Weeks of the largest European machine" (12.2 days of JUPITER, whole machine, no failures) should carry that qualifier in line 7 and proposition 7 as well as in the table note.

### Failures, checkpoints and the Young/Daly model

13. **M. First-order interval model outside its range of validity in rows 1 and 3 (lines 89 to 99; App. A.13.2).** For M = 1.8 h with 300 s writes τ/M is 0.51; for M = 3.1 h with 300 s it is 0.23. Against the exact exponential model (effective time = τ / (M e^(R/M) (e^((τ+δ)/M) − 1))), the table's 0.65 is 0.69 and 0.74 is 0.76, and the best interval is 30 min and 40 min, not 33 and 43. Rows 2, 4 and 5 are within 0.007. The conclusion survives: at M = 3.1 h a 30 s write gives 0.904 exact against 0.900 first-order. Correction: add a sentence that the first-order lost fraction overstates the loss by up to four points when δ is a tenth of M or more, and consider tabulating the exact value.

14. **L. Grade labels missing on derived values (lines 77, 91 to 97, 123, 176, 355).** The 342 TFLOP/s and the table of rows 1 and 2 are the book's arithmetic without an E5 label (line 99 labels only the Llama 3 rows). The summary labels the 2.21 time ratio "(E1)", but a ratio of E1 times is a derivation. The 0.0074% and 8.4 minutes carry no label. Correction: label these E5 (or "derived from E1 inputs").

### Energy brackets and boundaries

15. **M. "Vendor maxima and nominal figures bound draw from above" is not true of the GB200 figure (lines 129 and 174).** The 120 kW is a nominal design figure; the ledger (C13B-44) records that NVIDIA's later material quotes 125 kW provisioned. Eight racks at 125 kW are 1,000 kW, above the 960 kW "upper bound" row (and 1,000 kW over 512 is 1.95 kW per GPU). Correction: say the figures are nominal and maximum ratings, not guaranteed bounds, and that the eight-rack row is an upper bound only at 120 kW per rack.

16. **M. Patterson cross-check mixes boundaries (line 180).** The 1,287 MWh includes PUE 1.10 (line 188, ledger C13B-30), while the 21.6 GWh to which it is compared is before PUE. The efficiency ratio of 7.7 uses 400 TFLOP/s, while the chapter's own run average is 342; with 342 the scaling gives 23.8 GWh. Correction: state "about 20 to 24 GWh including a PUE of 1.10, against 21.6 GWh before PUE", and keep the "same order" wording.

17. **L. Joules per token and the 973 W anchor (line 180; line 129).** The three joule figures sit on three different boundaries (GPU TDP; system under test of a 512-GPU GPT-3 run extrapolated to 16K GPUs without the scale-out network; node maximum), and the 141 tokens/s/GPU assumes all card hours belong to the 15.6T tokens. The first caveat is partly stated, the extrapolation is not. The 973 W is the AC-wall figure; the DC configuration gives 1,676,757 kJ against 1,699,340 kJ (ledger C13B-22), 1.3% lower. Correction: add one sentence naming the boundary beside each joule figure and the AC basis of the anchor.

18. **L. Energy ratio range in the summary includes a case the body calls not like-for-like (line 355 against line 174).** "Between 0.93 and 1.69" uses 0.93, which line 174 says is not like with like. Correction: "1.29 to 1.69 at comparable boundaries (0.93 for GPU TDP against rack, not like for like)".

19. **L. Facility and run power figures lack a boundary (lines 235 and 237).** The Epoch table says "estimated IT power" (good) but not that cooling and conversion losses are excluded (ledger C13B-49, default PUE about 1.2). The sentence "exceeds 100 MW" and the forecast of 4 to 16 GW (Epoch and EPRI, C13B-50) give no boundary at all: IT, chip, or facility, peak or average. The T0 argument uses the unit (megawatts) as evidence. Correction: state "IT power, excluding cooling" for Epoch's list and "boundary not stated in the source" for the 100 MW and 4 to 16 GW figures.

20. **L. MLPerf energy row attribution and equivalence (lines 129, 164 to 172; ledger C13B-12).** The H100 submission is NVIDIA's "Eos-dfw" with 2 × Xeon 8462Y+, while the 10.2 kW figure is for the DGX H100. That the two are the same node is assumed, not shown. Correction: say "assumed to be DGX H100-class".

### Cross-references, appendix and record

21. **L. Appendix reference does not match the appendix (line 176).** "Appendix A has the longer script with the v5.1 and v6.0 rows" is true for times and accelerator-hours, but the appendix script has no energy for GB200 v5.1 (the 1,208 kWh in the chapter table) or v6.0, and chooses the time by label prefix. The 1,208 kWh can be reproduced only from the chapter's block. Correction: add the v5.1 row to `KW`/energy output in A.13.3, or reword the sentence.

22. **L. Run record header overclaims (line 296; App. A.13.5).** "Every figure is an assumption of the chapter" is wrong for the thresholds (10^23, 10^25, 0.3333, 3.3e22, margin 0.30), which come from the AI Act and the guidelines and are cited inline; only 7e9, 2e9, 64, 0.40, 7.7e24 and the review date are assumptions. Correction: "Run figures are assumptions; thresholds are cited."

23. **L. Record and text differ in hours without explanation (line 304 against line 344; line 310).** The record plans 64 GPU-hours (9.1e19); line 344 says the run needs 59 H100-hours. The 8% difference is a planning allowance that is not stated. The record's agreement test divides by the architecture estimate (0.083); the script divides by the larger value (0.077). Both are under 0.30. The record says `allocation.mode: none` while the script prints "Fast Lane ... or local capacity". Correction: state the allowance, name the denominator in the comment, and align the allocation wording.

24. **L. Unverifiable date (line 357).** "An A100 datasheet dated June 2021" and "five years" are not in the ledger (13C-40 gives the URL only; June 2021 to December 2026 is 5.5 years). Correction: add the datasheet date to the ledger or drop the date.

25. **L. Rounding (line 110).** The 121.76 and 121.09 difference is 0.55%, which rounds to 0.6%, not 0.5%. Correction: "0.55%".

## Parallelism statements confirmed against the ledger

Tensor parallelism traffic (two all-reduces forward, two backward, 8bsh(t−1)/t; C13A-17), pipeline traffic bsh (C13A-17), the GShard O(√D) cost and the 16 times, 3.75 times, 16% to 36% figures (C13A-22), the DeepSeek-V3 layout and 160 against 50 GB/s (C13A-24), the Llama 3 layouts (8 × 16 × 1 × 128 and 8 × 16 × 16 × 8 both equal 16,384; C13A-26), the 70% and 65% activation savings with 2.7% and 1.6% overhead (C13A-14), and the 12 + 2 + 2 = 16 bytes recipe with DeepSeek's BF16 moments exception (C13A-09, C13A-11) all match.

## Count and most serious

25 findings: 2 serious (1, 5), 9 moderate (2, 3, 4, 6, 11, 12, 13, 15, 16), 14 low (the rest). Finding 6 is moderate only because the guidelines were not re-read; it has the largest regulatory consequence. The most serious are finding 1 (the pipeline bubble formula is a ratio to ideal time, so the chapter overstates the idle share: 19.0% and 5.5%, not 23% and 5.9%), finding 5 (the headline "38% to 57%" mixes MFU and HFU; MFU tops at 56.3%), and finding 6 (the mixture-of-experts compute estimate for an AI Act check is not established against the guidelines' "total parameters" wording and straddles 10^25).
