# IT architecture review, Chapter 2 (docs/02_foundations.md), round 2

Method: fenced blocks extracted by script into the scratchpad (outside the repo), run or parsed with `python3 -I` and PyYAML; every new or changed number recomputed independently. Chapter not edited. Line numbers refer to docs/02_foundations.md as of this round. Sources were not re-fetched; inputs are checked against the chapter's own tables and round 1.

## 1. Code blocks

| Block | Fence lines | Body lines | Result |
|---|---|---|---|
| Python worked example | 74-109 | 34 | Runs. |
| YAML claim card | 279-317 | 37 | Parses (10 top-level keys). |
| YAML TKL-NR-0201 | 369-403 | 33 | Parses. |
| YAML TKL-HM-0201 | 405-440 | 34 | Parses. |

All under 60 lines. No attack tooling. TKL-NR-0201 and TKL-HM-0201 occur only in docs/02_foundations.md (identifier form TKL-XX-NNSS, NN = 02; inside the reserved TKL-NR and TKL-HM families). The mermaid source renders with the local `mmdc` (the `bookengine` command is not installed in this session, so `check_mermaid_diagrams` was not run); the committed PNG (20:11:05) is newer than the .mmd (20:10:55).

Script output: ridge 247 / 295 / 281 / 315; share at batch 1 0.41, 0.34, 0.36, 0.32 per cent (table 0.4, 0.3, 0.4, 0.3: ROUNDING); at batch 256 100.0, 86.7, 91.0, 81.4; KV 131,072 / 327,680 / 516,096 B per token; 16.0 / 40.0 / 63.0 GiB; break-even batch 11.97; case: 59 sequences, 23.7 ms vs 0.95 ms, 2,491 tok/s per GPU, 42.2 per user, 0.28 J per token, 3,558,342 tok/s per MW. All agree with prose lines 111, 138-141.

## 2. Arithmetic

### End-to-end Llama 3 8B decode case (lines 97-108, 136-143)

Assumptions made explicit (the chapter states the first three; the rest are mine):
- Weights 2 B x 8e9 = 16.0 GB (stated). The model has about 8.03e9 parameters; 16.06 GB still gives 59, so no effect.
- HBM 80e9 B, fully usable, no overhead (stated in the script comment and line 138).
- KV 131,072 B per token x 8,192 = 1,073,741,824 B (1.07 GB, 1.0 GiB) per sequence; BF16 KV, 8 KV heads, head dimension 128, 32 layers.
- No kernel overhead, activations or attention FLOPs in the arithmetic time (stated line 111).

| Item | Stated | My value | Verdict |
|---|---|---|---|
| Capacity limit on batch | 59 | (80e9 - 16e9) / 1.0737e9 = 59.6, floor 59 | MATCH |
| Batch 256 not holdable | cannot | 256 x 1.0737 GB = 275 GB > 64 GB | MATCH |
| Bytes per step at 59 | about 79 GB | 79.35 GB | MATCH |
| Memory time at 3.35 TB/s | 23.7 ms | 23.69 ms | MATCH |
| Arithmetic time | 0.95 ms | 59 x 16e9 / 989.5e12 = 0.954 ms | MATCH |
| Intensity vs ridge 295 | "far below" | 59 x 16e9 / 79.35e9 = 11.9 FLOP/byte (25 times below) | MATCH (value not printed; optional to add "about 12") |
| Tokens/s per GPU | 2,491 (line 111), "about 2,490" (line 139) | 59 / 23.69 ms = 2,490.8 | MATCH / ROUNDING |
| Tokens/s per user | 42.2, "42" | 1 / 23.69 ms = 42.2 | MATCH |
| 12.5 per s target | 80 ms | 1000/80 = 12.5; 42.2 > 12.5 | MATCH |
| Joules per token, chip TDP | 0.28 | 700 / 2,490.8 = 0.281 | MATCH |
| Tokens/s per MW | "about 3.6 x 10^6" | 1e6 / 0.281 = 3.558e6 | ROUNDING |
| Site-test formula (line 132) | tokens/s per MW = 10^6 / J per token | 1e6 W / (J/token) | MATCH |

Sensitivity to the "no overhead" assumption (not in the chapter; for information): 10 per cent of HBM reserved gives 52 sequences, 2,425 tok/s, 46.6 per user, 0.289 J, 3.46e6 per MW; 20 per cent gives 44, 2,331, 53.0, 0.300, 3.33e6. The throughput bound moves by 3 to 6 per cent, the batch by 12 to 25 per cent. The chapter labels the result a bound with no overhead, so this is not an error; one clause ("with 10 per cent reserved the batch falls to 52 and the bound to about 2,430") would make the assumption's weight visible.

### FP8 ridge and batch-threshold argument (line 54)

At 1 B per weight the dense-layer intensity is 2Bd^2 / d^2 = 2B FLOP/byte. The printed FP8 peak is twice BF16 on the same basis (H100 1,979 vs 3,958 sparse; MI355X 2x), so the ridge becomes 2 x 295.4 = 591 (H100) and 2 x 314.6 = 629 (MI355X) FLOP/byte, and the threshold batch is 591/2 = 295 and 629/2 = 315, unchanged. MATCH. The text names only the H100 and MI355X; MI300X (FP8 2,614.9 dense) and B200 (FP8 72 vs 36 PFLOPS per board) also double, from the ledger values in round 1, so the unqualified "batch threshold is unchanged" holds for all four but is argued for two. Optional: say "for all four parts" or restrict the sentence to the two.

### Within-vendor ridge changes (line 54, 450)

| Item | Stated | My value | Verdict |
|---|---|---|---|
| H100 to B200 peak | 2.27 | 2250/989.5 = 2.274 | MATCH |
| H100 to B200 bandwidth | 2.39 | 8/3.35 = 2.388 | MATCH |
| NVIDIA ridge change | about -5% | 281.25/295.37 - 1 = -4.78% | ROUNDING |
| MI300X to MI355X peak | 1.92 | 2516.6/1307.4 = 1.925 | MATCH |
| MI300X to MI355X bandwidth | 1.51 | 8/5.3 = 1.509 | MATCH |
| AMD ridge change | about +27% | 314.58/246.68 - 1 = +27.5% (using the printed 315/247: +27.5%) | ROUNDING, borderline. Value is 27.5; "about 28 per cent" or "27.5" is more exact. Same wording in line 450. |
| "peak rose by 1.9 to 2.3 times" (450) | 1.9 to 2.3 | 1.925 and 2.274 | MATCH |
| Ridge table values | 247, 295, 281, 315 | 246.7, 295.4, 281.25, 314.6 | ROUNDING |
| 62 TB/s alternative | 290 | 2250/7.75 = 290.3 | MATCH |
| Batch threshold "250 to 315" | | 247 to 315 | ROUNDING |
| "three of four below ridge at 256" | 3 | H100, B200, MI355X | MATCH |

### Previously verified numbers still intact

6ND 3.79e25 (3.7908e25) MATCH. Attention share PaLM term 7.7 and 57 per cent (computed 7.71, 57.20) MATCH; Kaplan term 4.0 and 40 per cent (4.01, 40.05) MATCH, and equals the PaLM term halved, as round 1 said. KV sizes, 63 x 16 = 1,008 GiB, 810 GB, break-even 11.97, Mixtral 27.7 per cent, DeepSeek 5.51 per cent, GB200 +11 per cent, 1.32 / 1.58 (MI300X to H100), 2.27 / 2.39, PaLM 0.457, 46.2/21.3 = 2.17, 9.7 (9.67), blended $1.47 and $6.00 (ratio 4.08, "fourfold"), Google 0.24 Wh = 864 J, 0.24/0.10 = 2.4, Epoch 2.16 J, Luccioni 151 J, 37 per cent (57/153), claim card `fields_not_stated: 7` (3 precision + 2 stack + 2 boundary). All MATCH or ROUNDING as in round 1. The 209 tokens/s, 4.78 ms and 16 microsecond lines of round 1 no longer occur (replaced by the 8B case above); the Horowitz ratio and the OPT-13B 800 KiB sentence were removed. No orphaned references to them remain.

### TKL-NR-0201 and TKL-HM-0201

| Item | Stated | My value | Verdict |
|---|---|---|---|
| NR input:output | 15:1 | 6000/400 = 15 | MATCH |
| NR min tokens/s per user | 12.5 | 1000/80 | MATCH |
| NR cost per request (not printed) | | 6000 x 1.00/1e6 + 400 x 4.00/1e6 = EUR 0.0076; blended EUR 1.19 per million tokens | informational |
| HM input:output | 20:1 | 30000/1500 = 20 | MATCH |
| HM min tokens/s per user | 6.7 | 1000/150 = 6.67 | ROUNDING |
| HM tokens per claim input | 150,000 | 5 x 30,000 | MATCH |
| HM tokens per claim output | 7,500 | 5 x 1,500 | MATCH |
| HM euro per claim | 0.1875 (comment), ceiling 0.20 | 0.15 x 1.00 + 0.0075 x 5.00 = 0.15 + 0.0375 = 0.1875; ceiling 0.20 is 6.7% headroom | MATCH |
| HM blended (not printed) | | 0.1875 / 0.1575 M tokens = EUR 1.19 per million | informational |

Round 1 R-2 (mix) is resolved: both records give input and output euro separately and state the mix; the earlier 0.45 per claim is gone. Informational feasibility: NR 70B at FP8 is 70 GB per step, so one H100 bounds a single stream at 47.9 tok/s, above 12.5. HM: 5 sequential calls at the TPOT target and 1,500 output tokens is 5 x (5 s + 225 s) = 1,150 s per claim (not stated; a claim-latency consequence the chapter need not state).

## 3. Diagram (docs/images/diagram_02_foundations.mmd) against the four-test table (lines 127-132)

Correct: five stages in the table's order (fit, roofline, fabric, site); roofline returns L1 above and L2 below the ridge; fit failure returns L2 capacity; site returns L4 and L5; the end node "Binding layer: lowest rate" matches "the binding layer is the lowest" (line 125) and the caption (line 11); the ledger line with a grade follows. Round 1's items 1 (capacity missing), 4 (no binding layer) and 5 (parallel L3 and F) are resolved.

Remaining defects:

**D-1 (ERROR, edge F -No-> C -> X).** The diagram skips the roofline test when the fit test fails. The text table (line 129) says test 1 returns "L2 Memory (capacity) if it does not fit; otherwise the largest batch that fits", and the worked example (lines 138-139, 143) fails the fit for batch 256, caps the batch at 59, and then runs the roofline at 59, ending at "L2 Memory, capacity first and then bandwidth". The diagram cannot express that path (a failing fit goes straight to fabric). Correction: `F -->|No: batch capped at the largest that fits| C`, then `C --> R` (and keep `F -->|Yes| R`), so every case passes through the roofline.

**D-2 (omission, node X).** Line 131 says the fabric test is "not applicable to one accelerator" and returns "not binding" unless communication time is the largest term; the diagram draws X as an unconditional step labelled "L3 Interconnect", though the worked example skips it. Correction: label `X[Fabric test, if more than one accelerator: L3]` or add a bypass edge for one accelerator. Optional, as the caption is accurate.

**D-3 (clarity, optional).** The diagram shows a pipeline; the rule "each test returns a rate and the lowest binds" appears only in N's label. Acceptable.

## 4. TKL-HM-0201 against docs/EXAMPLE_ORGANISATIONS.md

Consistent. The profile puts "the agents and assistants of its claims and underwriting functions (W2 and W3 at volume)" on commercial cloud inside the Union; the record says `use: claims-handling agents`, `site: commercial cloud inside the Union`, boundary "cloud service; facility not observable by the group", and defers the colocation estate to a separate record (line 367). The table (lines 362-365) places colocation space in Germany with the fixed-size regulated inference estate (W2, W3), the research cluster with W1, and catastrophe models outside W1 to W5; it adds no W4 or W5 for Hansa, as the profile has none. Cost per claim handled as the constraint matches the profile. TKL-NR-0201: Sweden, Swedish tokeniser, citizen-facing assistant at interactive latency, cloud contract boundary, all consistent with the profile; its table rows (357-361) follow the profile, with "same platforms" for W4 and small W1 an inference the profile does not contradict. Identifier ranges: TKL-NR and TKL-HM, chapter number 02, sequence 01, as the profile defines.

## 5. Assumptions cited or marked

- E3 specifications and sources cited per row; AMD no halving stated; the book's halving and division marked (lines 52).
- The 8B case: HBM, weights, KV precision and "no overhead" stated; the 700 W is cited to source 261 and labelled chip-only, so a site conclusion is correctly left open. Not marked: the 3.35 TB/s and 989.5 inputs are those of the ridge table (cited there), fine.
- Records: header "All values assumed" plus line 367 "Every value is an assumption"; model and precision lines carry "(assumption)"; `calls_per_claim` "assumption"; TPOT "assumed"; prices "placeholders". The two token counts and TTFT carry no individual tag but are covered by the header. Acceptable.
- Weakness W-1 (minor): the ledger table (line 168) demands that euro per million tokens state "cost components, utilisation assumed", and the records carry the mix and currency date but no cost-components or utilisation field. Add `cost_components: provider price (assumption)` and `utilisation: not applicable to a service price` or relax line 168 for service-priced records.
- Weakness W-2 (minor): `tokens_per_s_per_user_min: 6.7` lacks the `# 1000 / 150 ms` comment that the NR record has.
- Future statements: MLPerf Endpoints and Preview qualification carry "Expected"; benchmark succession carries "speculation". None unlabelled found.

## 6. Residual presentation items (from round 1, still open)

M-1 citation anchors remain inconsistent and some are malformed: `[262, NVIDIA (n.d.), n.d.]` (lines 52, 54), `[205, Llama Team, 2024]` (line 147) against `[205, Llama Team & AI @ Meta, 2024]` (elsewhere), `[247, Salvator & D. and Eassa, 2023]`, `[248, Tirumala & A. and Wong, 2024]`, `[277, Google (n.d.), n.d.]`, and double-parenthesised pairs in line 52. Fix in the bibliography author fields, then `bookengine run format_citations --fix`. Cosmetic: double space at line 33 ("(E5).  For").

## Summary of verdicts

No numerical ERROR. One structural ERROR in the diagram (D-1: failing fit bypasses the roofline, contradicting the worked example and table row 1). Two ROUNDING points worth fixing in wording: AMD ridge change is +27.5 per cent (write "about 28"), and the FP8 sentence generalises beyond the two parts it argues. Round 1 items E-1, E-2, E-3, R-1 to R-6, M-2 to M-6 are resolved; M-1 remains.
