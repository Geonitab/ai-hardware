# IT architecture review, Chapter 13 (Training hardware), round 2

Scope: `docs/13_training_hardware.md` (441 lines when read; the chapter and the figure changed during the review, see "Figure 13.1"), `research/appendix_a_13.md`, `docs/images/diagram_13_training_demands.mmd`. Round 1: `research/itarch_13_round1.md` (25 findings); resolutions: `research/revision_13_round1.md`. The chapter was not edited. Line numbers refer to the chapter as read.

Severity: S = serious, M = moderate, L = low.

## Mechanical checks

- Fenced blocks in the chapter: two. The Python block (lines 137 to 165) is 29 lines; the YAML record HWD-NR-1301 (lines 293 to 327) is 35 lines. Both are under 60. Appendix A.13 has five Python blocks (35, 41, 55, 59 and 20 lines), five output blocks and one YAML block.
- Re-ran with `python3 -I`: the chapter script, A.13.1, A.13.2, A.13.3, A.13.4 (with `HWD-NR-1301.yaml` as argument, PyYAML) and A.13.6. Each printed output is identical to the output reproduced below it in Appendix A (compared line by line, trailing white space ignored). The chapter script's output reproduces every figure of the energy table and prose: 652.8, 498.2, 888.9, 853.3 and 640.0 kW; 2,928, 2,234, 1,804, 1,732 and 1,299 kWh; time ratio 2.21; energy ratios 1.62 and 1.29; sensitivity 2.25 and 1.72; 2,029 kWh for eight racks.
- A.13.6: run on Epoch CSVs (downloaded 2026-12-04, held in the session scratchpad): 539, 1,103 and 3,734 rows; 25, 26 and 28 at or above 10^25; 4, 4 and 4 at or above 10^26. The flag "Estimated over 1e25 FLOP" is True on 23 of 138 rows of the Frontier file, as the docstring says. The script needs the files named `<name>.csv` as in `FILES`; no download command is given beyond the URL pattern in the docstring.
- The chapter YAML parses (`yaml.safe_load`): `parameters` and `tokens` load as floats, `gpu_hours_planned` as int, `next_review` as a date. The A.13.5 record is byte-identical to the chapter's. The identifier HWD-NR-1301 is unique.
- No em-dashes, no US spellings found in the chapter. Every `[NNNN,` citation in the body appears in Sources; one Sources entry is not cited in the body (finding 12).
- Not run: `bookengine test -q`, `check_mermaid_diagrams` (the `bookengine` command is not installed in this session; `mmdc` is absent). The round-1 log reports 262 passed and 3 failed in other chapters' stubs.

## Round-1 serious findings: verified resolved

Recomputed independently (separate script, not the chapter's):

| Item | Recomputed | Chapter |
|---|---|---|
| Pipeline idle share (p-1)/(m+p-1), p = 16 | 19.0% at m = 64; 5.5% at m = 256; bubble/ideal 23.4% and 5.9% | States (p-1)/m for bubble time and (p-1)/(m+p-1) for idle share, 19.0% and 5.5%. Resolved |
| MFU range | Highest stated MFU 56.3%; 57.0% and 57.8% are HFU | "38% to 56% MFU", HFU separate (lines 7, 19, 77, 353). Resolved |
| MoE total vs activated | 6 x 37e9 x 14.8e12 = 3.29e24; 6 x 671e9 x 14.8e12 = 5.96e25; ratio 18.1 | Both shown, 18 times, E5, guidelines' silence on MoE stated. Resolved |
| Energy ratios | 2928/1804 = 1.62; 2234/1732 = 1.29; 2928/1299 = 2.25; 2234/1299 = 1.72; time ratio 2.21 | All match. Resolved |
| Young/Daly | First-order and exact values: 33/0.65 and 30/0.69; 7/0.92 both; 43/0.74 and 40/0.76; 19/0.87 and 19/0.88; 14/0.90 and 13/0.90; 8/0.93 both | Table matches; exact formula is Daly's T_w = M e^(R/M)(e^((tau+delta)/M) - 1) with effective time tau/T_w. Resolved (but see finding 1) |
| Patterson basis | 1,287 MWh x 121 / 7.7 = 20.3 GWh; / 6.6 = 23.8 GWh, both with PUE 1.10; 21.6 GWh is before PUE | "20 to 24 GWh with PUE, against 21.6 before it". Resolved (but see finding 4) |
| 10^25 table | A100 29.7, 22.3, 17.8 M; H100 9.4, 7.0, 5.6 M; GH200 9.4, 7.0, 5.6 M; Leonardo 67.1 d; Berzelius 1,233 d (3.38 y); 16,384 H100 17.9 d; 512 H100 571 d (1.56 y); JUPITER 12.2 d | All match; formula has x 3,600 |
| 4,644,864 GPU-hours | 6.62e24 (66.2%); MFU needed 0.605; FP8 1.32e25; 13.70 months; 50,000 GPU-hours 7.12e22 (0.71%) | All match |
| Arrhenius, Berzelius | 191.3 days (0.52 year); 3.38 years | Match |

Other derived numbers recomputed and found correct: 5.88e23 FLOP, 412,875 H100-hours, 16.80 and 4.20 days, 1.12 TB, 14 devices; Llama 3 3.79e25; Llama 3 TFLOP/s as 43.5%, 40.4% and 38.4% of 989; OPT 47.1%; run average 342.3 TFLOP/s (34.6%); 419/54 = 7.76 a day, 3.09 h, 50,677 GPU-hours; 148/419 = 35.3%; 268/419 = 64.0%; 13.3 a day and 1.72 times; checkpoint sizes 4.86 and 6.48 TB, 297 and 396 MB per GPU, 2.4, 48.6 and 486 s, 162 GB/s and 8.1%; 21.6, 30.0 and 39.3 GWh; 20.9 MW; 0.0074% and 8.4 minutes; software factor 1.43, silicon-only 1.54; 2.80, 3.68 and 4.61; 0.55% between the two v5.0 GB200 rows; 5.6% and 8.7%; 11%; BLOOM 433,196 kWh, 117.5 days and 6.08e23 FLOP; GPT-3 1,289 MWh against 1,287; DeepSeek-V3 USD 5.576M; 14.8 FP64 ratio; YAML 59 H100-hours, 0.00084 and 0.0025.

Technical accuracy of parallelism, ZeRO and units: tensor (two all-reduces forward, two backward), pipeline bubble, GShard cost, layouts (8 x 16 x 1 x 128 and 8 x 16 x 16 x 8 both 16,384), DeepSeek-V3 layout and 160 against 50 GB/s, ZeRO volumes 2Psi, 2Psi, 3Psi in elements, and the 2 + 2 + 12 = 16 byte recipe are consistent with the sources recorded in the ledger. Boundaries are stated for each energy figure (board TDP, node maximum, rack provisioned, rack nominal, rack limited, AC system under test, IT power excluding cooling), and facility overhead is stated absent. E5 labels are present on the derived figures of the sizing table, bubble, checkpoint table, energy example, 10^25 table, allocation and BLOOM; gaps are in finding 7.

## Figure 13.1

The edge now exists. During this review the writer committed `510176b` (20:47:42), after my first read of the chapter. `docs/images/diagram_13_training_demands.mmd` now contains both `U --> E` and `O --> E`; Tensor and Sequence sit under scale-up only, Data and Pipeline under scale-out only, matching the table (lines 48 to 53) and the layout paragraph (line 58). The alt text ("scale-up fabric, the scale-out fabric or both") and the caption ("Expert parallelism is drawn on both fabrics ... as in the DeepSeek-V3 run") agree with the source and the text. The PNG in the working tree (1262 x 822, 20:47) postdates the source; I could not render or compare it here, so `bookengine run check_mermaid_diagrams` must be run before merge.

## Findings

1. **M. The "about 30 seconds" checkpoint threshold depends on the restart time, which the conclusions do not carry (proposition 3, line 19; item 3, line 271; summary, line 353; body line 100).** Line 89 states a 5-minute restart assumption, but the three places that tell a reader what to specify give "about 30 seconds" without it. Recomputed with the exact model at M = 3.09 h, the longest write that keeps effective time at 0.90 is 59.7 s with no restart cost, 48 s at 2 minutes, 33 s at 5 minutes, 14.5 s at 10 minutes and 3 s at 15 minutes. A reader with a 10-minute restart (spare-node swap, job relaunch, data loader warm-up) needs half the stated figure. Correction: in proposition 3, item 3 and the summary add "with a 5-minute restart (E5); about 15 seconds at 10 minutes", and in line 100 give the 5-minute basis beside "about 30 seconds".

2. **M. Modification fallback omits the systemic-risk branch (YAML lines 313 to 315; guide step 3, line 288; A.13.4 `classify`).** Line 208 correctly states that for a modification with unknown original compute the criterion is one third of 10^25 (3.3 x 10^24) with systemic risk and one third of 10^23 otherwise. The record has only `modification_fallback_if_original_unknown: 3.3e+22`, step 3 says "3.3 x 10^22 if unknown", and the script uses `(modification_of or INDICATIVE) / 3` with no second branch. For the record's 7B fine-tune the 3.3e22 reading is the conservative one, so the verdict stands, but a reader who fine-tunes a base that is a general-purpose AI model with systemic risk gets the wrong limit. Correction: add `modification_fallback_if_original_systemic_risk: 3.3e+24` to the record, name both in step 3, and give `classify` a flag for it.

3. **L. DeepSeek-V3 per-GPU figure for the total hours (line 74).** 6 x 37e9 x 14.8e12 = 3.2856e24 FLOP; over 2.788 million GPU-hours that is 327.4 TFLOP/s, not 328. The 328 follows only from the rounded 3.29e24. (343 is correct: 342.6.) Correction: "327 on the 2.788 million total".

4. **L. The Patterson cross-check cannot be reproduced from the chapter (line 179).** The factors 7.7 and 6.6 use a V100 of 24.6 TFLOP/s at 330 W and an H100 at 700 W with 400 or 342 TFLOP/s; only 330 W and 400 are stated elsewhere in the chapter, and 24.6 and 700 W appear only in Appendix A.13.3. The efficiency ratio also compares a measured V100 power (330 W) with an H100 board TDP (700 W). Correction: add "V100 at 24.6 TFLOP/s and 330 W against H100 at 700 W (board TDP)" to the sentence, and say that the cross-check mixes a measured and a rated power.

5. **L. ZeRO row header says "Gradient reduction" for a volume that includes parameter gathers (line 50).** The 3Psi of stage 3 is the baseline 2Psi plus the parameter all-gather; "gradient reduction of ... 3Psi" misdescribes it. Correction: "Communication of 2Psi elements per device per step ... 3Psi in stage 3, which adds parameter gathers".

6. **L. Ulysses "two all-to-alls around attention" is a count of phases (line 53).** The design applies all-to-all to the query, key and value tensors before attention and once to the output after it. Correction: "two all-to-all phases around attention (query, key, value; then output)". Check against the ledger row C13A-25.

7. **L. Grade labels missing on four derived values.** The 13.7 months (line 259, "by arithmetic"), the 14.8 FP64 ratio (line 242), the 35.3% and 64.0% recount of the root-cause table (line 85) and the 160 GB/s requirement (line 100, covered only by the "derived (E5)" of the previous sentence) carry no E5. Correction: add (E5).

8. **L. "Like-for-like" is applied to a pair the table calls direction unknown (line 173).** "Between about 1.3 and 1.6 for the two like-for-like pairs" includes measured-against-nominal, whose bias direction the table says is unknown. Correction: "for the two pairs at stated boundaries".

9. **L. YAML comment and script print different agreement values (line 308; A.13.4 output).** The comment gives 0.08 (from the rounded 9.1e19, 0.083); the script prints 0.085 from 9.11e19, which rounds to 0.09 at two places. Correction: write "0.083 on the rounded figures; the script prints 0.085".

10. **L. Proposition 3 says the 30 seconds is "met by writing first to host memory" (line 19; summary line 353).** The sources show MegaScale and Google doing so; Meta's own checkpoint method and blocking cost are not stated, and the 90% figure is Meta's. Correction: "is met by operators that write first to host memory (MegaScale, Gemini)".

11. **L. Summary states the allocation result without its conditions (line 357).** "Reaches 66% of it in BF16" omits MFU 0.4; the body (line 261) has it, with FP8 giving 1.3e25. Correction: "in BF16 at MFU 0.4 (1.3e25 at the FP8 peak)".

12. **L. Sources entry 1320 (Wang et al., 2023, in-memory checkpoints) is listed but not cited in the body.** Round 1 recorded every Sources entry as cited; this one is not now (the Google in-memory statement on line 100 cites 1321). `audit_references` would flag it. Correction: cite 1320 where in-memory checkpointing is discussed, or remove the entry.

## Count and most serious

12 findings: 0 serious, 2 moderate (1, 2), 10 low. All round-1 serious findings (pipeline bubble, MFU against HFU, MoE total against activated parameters) and the listed derived numbers are resolved and reproduce. The most consequential remaining item is finding 1: the 30-second blocking-write threshold is stated without its 5-minute restart assumption and halves at 10 minutes. Finding 2 (the modification limit when the base model has systemic risk) is next. The figure now has the Expert edge to both fabrics; the PNG still needs the engine's diagram check.
