# IT architecture review, Chapter 2 (docs/02_foundations.md), round 1

Method: fenced blocks extracted by script (scratchpad, outside the repo) and run or parsed with `python3 -I` and PyYAML; every derived number recomputed independently. Chapter not edited. Line numbers refer to docs/02_foundations.md.

## 1. Code blocks

| Block | Lines | Length | Result |
|---|---|---|---|
| Python worked example | 76-109 | 32 | Runs. Output reproduces the ridge table and the decode and KV lines (below). |
| YAML claim card | 265-303 | 37 | Parses (10 top-level keys). |
| YAML TKL-NR-0201 | 354-387 | 32 | Parses. |
| YAML TKL-HM-0201 | 389-422 | 32 | Parses. |

All four are under 60 lines. No attack tooling. Identifiers TKL-NR-0201 and TKL-HM-0201 are unique in the repository (grep outside research/_work) and follow TKL-XX-NNSS with NN = 02. `as_of` parses as a date; fine.

Script output: MI300X ridge 247, 0.4% / 100%; H100 295, 0.3% / 86.7%; B200 281, 0.4% / 91.0%; MI355X 315, 0.3% / 81.4%; weight read 4.776 ms; 209.4 tokens/s; KV 131072, 327680, 516096 B/token; 16.0, 40.0, 63.0 GiB at 131,072; break-even batch 11.97. All agree with the prose and the table (lines 49-52, 111).

Script remarks (no error): the comment "printed 1,979 is 'with sparsity': halved" and the B200 division are correct. `intensity = batch` in FLOP/byte times TB/s gives TFLOP/s, so the units close.

## 2. Arithmetic

| Item (line) | Stated | My value | Verdict |
|---|---|---|---|
| 6ND, Llama 3 405B (33) | 3.79e25 | 6 x 405e9 x 15.6e12 = 3.7908e25 | MATCH |
| Training = serving at 3D (33) | 46.8e12 | 3 x 15.6e12 = 46.8e12 | MATCH |
| Attention share, T = 8,192 (33) | about 7.7% | 12LHQT/(6N+12LHQT), L=126, H=128, Q=128: 7.71% | MATCH |
| Attention share, T = 131,072 (33) | about 57% | 57.2% | MATCH, but see E-1 |
| Horowitz DRAM/FP32 multiply (43) | 350 to 700 | 1.3 nJ/3.7 pJ = 351; 2.6 nJ/3.7 pJ = 703 | MATCH |
| Ridge H100 SXM | 295 | 989.5/3.35 = 295.4 | MATCH |
| Ridge B200 | 281 | 2250/8 = 281.25 | MATCH |
| Ridge B200 at 62 TB/s (54) | 290 | 2250/7.75 = 290.3 | MATCH |
| Ridge MI355X | 315 | 2516.6/8 = 314.6 | ROUNDING |
| Ridge MI300X | 247 | 1307.4/5.3 = 246.7 | ROUNDING |
| Intensity batch 1 and 256 (45) | about 1 and 256 | 2Bd^2 / 2d^2 = B | MATCH |
| Fraction of peak, batch 1 | 0.4, 0.3, 0.4, 0.3% | 0.405, 0.339, 0.356, 0.318% | ROUNDING (all under half of one per cent: MATCH) |
| Fraction of peak, batch 256 | 100, 86.7, 91.0, 81.4% | 100 (256/246.7 = 1.04), 86.67, 91.02, 81.38 | MATCH |
| "Three of four below ridge at batch 256" (56) | 3 | H100, B200, MI355X | MATCH |
| Batch threshold 250 to 315 (56) | 250 to 315 | 247 to 315 | ROUNDING |
| Erdil b* with 2 bytes and H100 (56) | 295 | 2 x 989.5/(3.35 x 2) = 295.4 | MATCH |
| Peak ratios H100 to B200, MI355X (56) | 2.3, 2.5 | 2.274, 2.543 | ROUNDING |
| Bandwidth ratio 8/3.35 (56) | 2.4 | 2.388 | ROUNDING |
| GB200 vs HGX B200 (54) | about 11% | 2.5/2.25 = 1.111 | MATCH |
| Decode weight read, 8B BF16, one H100 (111) | 4.78 ms | 16e9/3.35e12 = 4.776 ms | MATCH |
| Decode bound (111) | about 209 tokens/s | 209.4 | MATCH |
| Arithmetic of the step (111) | 16 microseconds | 16e9/989.5e12 = 16.17 us | ROUNDING |
| Read/arithmetic ratio | about 300 | 4776/16.17 = 295.4 (equals the H100 ridge point, as the text says) | MATCH |
| KV per token, Llama 3 8B / 70B / 405B (64) | 131,072 / 327,680 / 516,096 B (128 / 320 / 504 KiB) | 2 x 8 x 128 x {32, 80, 126} x 2 B = same | MATCH |
| KV per 131,072-token sequence | 16, 40, 63 GiB | 16.0, 40.0, 63.0 GiB (405B = 6.765e10 B) | MATCH |
| OPT-13B 800 KiB, "more than six times" (64) | >6 | 819,200 B = 800 KiB; 6.25 x 128 KiB | MATCH |
| 128 KV heads, 16x (66) | 1,008 GiB | 63 x 16 = 1,008 | MATCH |
| 405B weights BF16 (66) | 810 GB | 2 x 405e9 | MATCH |
| Break-even batch (66, 111) | about 12 | 810e9/(516,096 x 131,072) = 11.97 | MATCH |
| Mixtral active share (68) | about 28% | 13/47 = 27.7% | ROUNDING |
| DeepSeek-V3 active share (68) | about 5.5% | 37/671 = 5.51% | MATCH |
| PaLM MFU (119) | 0.457 | 238.3e3 x 6 x 540e9/(275e12 x 6144) = 0.4570 | MATCH (this reproduces the 45.7% without attention, not the 46.2%; see M-2) |
| Llama 3 implied peak (119) | near 1,000 | 430/0.43 = 1,000; 430/989.5 = 43.5% | MATCH |
| Training MFU spread (307) | "a factor of about two" | 46.2/21.3 = 2.17 | MATCH |
| Thinking-token ratio (166) | 9.7 | 348/36 = 9.667 | ROUNDING |
| Blended price 7:2:1, Sonnet 5.5 (170) | $1.47 | (7 x 0.10 + 2 x 2 + 1 x 10)/10 = 1.47 | MATCH |
| Uncached 1:1 (170) | $6.00 | (2 + 10)/2 = 6.00 | MATCH |
| "Fourfold" (170) | 4 | 6.00/1.47 = 4.08 | ROUNDING |
| Google components (178) | 0.24 Wh, 864 J | 0.14+0.06+0.02+0.02 = 0.24; x 3600 = 864 J | MATCH |
| Google PUE check (184) | 9% of 0.22 = 0.02 | 0.0198 | ROUNDING |
| 0.24/0.10 (184) | 2.4 | 2.40 | MATCH (see E-2 on the attribution) |
| Epoch J per token (180, 184) | 2.16 and "about 2.2" | 0.3 x 3600/500 = 2.16 | MATCH / ROUNDING |
| Epoch internal check (my own) | 0.3 Wh | 2 x 100e9 x 500 = 1e14 FLOP at 10% of 989e12 = 1.01 s; x 1,500 W x 0.7 = 1,061 J = 0.295 Wh | MATCH (the 70% of peak power is an Epoch input the chapter does not list; see M-5) |
| Luccioni (181) | 0.042 kWh per 1,000 = 151 J | 151.2 J | MATCH |
| MFU/HFU PaLM (117) | 57.8 vs 46.2 | as in claims ledger | MATCH |
| Pope MFU figures (121, 136, 137) | 43/76 prefill, 14/33 decode, 8/37 and 36/73 for 62B | as claims C2-A42 | MATCH |
| "8 to 76 per cent" (19, 428) | 8 to 76 | min decode 8 (62B batch 32), max prefill 76 | MATCH |
| MI300X vs H100 (309, 432) | 1.32 and 1.58 | 1.321, 1.582 | MATCH |
| H100 to B200 (309) | 2.27 and 2.39 | 2.274, 2.388 | MATCH |
| MLPerf Training cloud share (216) | 37% | 57/153 = 37.3% | MATCH |
| TKL-NR tokens/s per user | 12.5 | 1000/80 | MATCH |
| TKL-HM tokens/s per user | 6.7 | 1000/150 = 6.67 | ROUNDING |
| TKL-HM euro per claim | 0.45 | 3.00 x 0.15 (150,000 tokens = 0.15 M) = 0.45 | MATCH |
| Claim card `fields_not_stated` | 7 | precision 3 + stack 2 + boundary 2 = 7 | MATCH |

Inputs against research/claims_02.md: Llama 3 layers 32/80/126, 8 KV heads, d_model 4096/8192/16384, heads 32/64/128, head dimension 128 derived (C2-A23, A24); GQA used for all three sizes (C2-A22); peaks and bandwidths (C2-C01 to C12); Google components and 0.10 Wh (C2-C15, C16); Epoch inputs (C2-C20, C21); thinking tokens 312 of 348 (C2-C37); prices (C2-C35). All agree.

GQA configuration used: 8 KV heads, head dimension 128, 16-bit KV, full-length K and V in every layer. The chapter says so at line 64 and 66 (16-bit, 8 heads each, 128 derived). The 128-KV-head case is correctly labelled hypothetical.

## 3. Findings (errors and weaknesses, by severity)

No numerical ERROR was found. The items below are logical or presentational.

### Errors of statement

**E-1 (line 33).** "about 57 per cent at 131,072 ... counting full attention with no causal discount". The number is right for the PaLM term 12LHQT, but the two sources the chapter cites differ by a factor of two on the attention term. With Kaplan's per-token term (2 n_layer n_ctx d_model forward, so 6 L T d in training) the shares are 4.0% at 8,192 and 40.1% at 131,072, which equals the PaLM term with a causal discount. The chapter already names "no causal discount", so it is defensible, but 57% is the upper bound. Proposed: "about 7.7 per cent ... and about 57 per cent (an upper bound; with a causal discount, or with Kaplan's term, about 4.0 and 40 per cent)".

**E-2 (lines 178-179, 184, 430).** "The factor of 2.4 between 0.24 and 0.10 Wh is a difference of boundary alone" and Summary "the boundary changed a published energy figure by a factor of 2.4". The chapter's own table row for 0.10 Wh says the sample is "the 10% most efficient data centres", and the comprehensive row accelerators are 0.14 Wh. So 0.14 to 0.10 is a sampling and method difference, and only 0.10 to 0.24 is boundary. Proposed: "a difference of method within one paper: the boundary (host, idle capacity and overhead add 0.10 Wh) and the sample (0.14 Wh against 0.10 Wh for the accelerators alone)". Apply the same wording in the Summary.

**E-3 (line 303 comment, line 298).** `roofline_bound_recomputed: false  # needs per-GPU peak and bandwidth`. The chapter itself holds per-GPU dense peak and bandwidth for H100 (989.5, 3.35) and B200 (2,250, 8). What is missing is the stated precision and the active parameter count of the 1.8T model. Proposed comment: `# needs the precision and active parameters, not stated on the slide`.

### Records (item 3)

**R-1 consistency with the profile (lines 397-398 against EXAMPLE_ORGANISATIONS.md and the chapter's own table, lines 347-348).** TKL-HM-0201 places "claims-handling agents" on "the fixed-size inference estate, colocation, Germany". The profile puts "the agents and assistants of its claims and underwriting functions (W2 and W3 at volume)" on the commercial cloud inside the Union, and the colocation estate serves "regulated workloads". The chapter's table follows the profile. Proposed: either `use: regulated claims-handling workloads on the fixed-size inference estate` (and keep site colocation) or move the record to the commercial cloud and change the boundary lines.

**R-2 ledger term (lines 156, 379, 416).** The ledger table says euro per million tokens is "input and output separately". TKL-NR gives only `euro_per_million_tokens_output`, TKL-HM gives `euro_per_million_tokens_blended` with no mix, and the chapter itself warns that a blend rests on an assumed mix (line 170). With 30,000 input and 1,500 output tokens the mix is about 20:1, so the blend is not neutral. Proposed: give input and output separately in both records, or state the mix next to the blended value; for HM also state whether the 150,000 tokens per claim include input, and whether it is a p95 or a mean (the per-call p95 is 31,500 tokens, so 150,000 is about 4.8 calls at the p95 size; say that this is an assumption on the number of calls).

**R-3 reasoning tokens (line 404).** `reasoning_tokens_billed_as_output: counted`. On an owned colocation estate nothing is billed; "counted in output_tokens_p95" or "counted in tokens per claim" would be the precise term. Also state whether the 1,500 output tokens include the reasoning tokens.

**R-4 TPOT percentile (lines 367-370).** Both records give `tpot_ms_p95`, and NR says it matches the MLPerf tier "for comparability". The chapter states (line 212) that MLPerf TPOT is an average interval, not a tail. Proposed: label the NR line `tpot_ms_p95  # assumed; the MLPerf tier (source 234) is an average interval, so it is comparable in value only`.

**R-5 meter boundary (line 413).** `wall x PUE` is an approximation: PUE is facility energy over IT-equipment energy, and the wall boundary of a system under test omits shared fabric and storage. Acceptable for an illustration; add "approximation" to the string.

**R-6 (lines 280-281).** `workload_class: W3` in the claim card, while the claim carries a 32,768-token input and a 5 s first-token target, so it spans W2 and W3. Proposed `[W2, W3]`.

Other record checks pass: NR is Sweden and Swedish tokeniser (profile: Sweden, Chapter 2 named); NR citizen-facing assistant at interactive latency on a cloud contract matches the profile; units are consistent (ms, tokens, euro per 10^6 tokens, currency date); all values are marked assumptions or `to_be_measured`; nothing contradicts the AIDR ranges (no AIDR used). Feasibility, not shown in the record but consistent: a 70B model at FP8 reads 70 GB per step, so one H100 bounds a single stream at 3.35e12/70e9 = 47.9 tokens/s, above the 12.5 target.

### Diagram (item 4): docs/images/diagram_02_foundations.mmd

The flow is a reasonable first view of the roofline test but is not a correct statement of how the binding constraint is found, as the chapter defines it (lines 125-131).

1. **Capacity is missing.** The chapter says L2 covers "bandwidth, or capacity where weights and cache do not fit" (line 127). A workload whose weights and KV cache do not fit in HBM is capacity-bound whatever its intensity, so "Above ridge, therefore L1" is false for it. A fit test must precede, or accompany, the ridge comparison.
2. **The "stop at the first that fails" rule is not drawn and is not well defined.** The roofline test always returns L1 or L2, so under the text's rule the later tests could never be reached. The proper formulation is that the binding constraint is the layer with the lowest attainable rate at the operating point, and the order is the order of diagnosis. The chapter text (line 125) should say this; the diagram should end in a node "binding constraint = lowest attainable rate".
3. **Node N is a decision with unlabelled branches.** "More than one chip?" has two outgoing edges without Yes or No. Only L3 is conditional on it; the site test applies to a single chip as well (a single server can be unhoused or unpowered). A single-chip system has no valid path to the ledger line except through the site node.
4. **The result is not a constraint.** L3 and F both feed T, so the diagram produces a ledger line with no stated binding layer; the caption promises that the result "names the first binding layer".
5. **Sequence versus parallel.** L3 and F are drawn in parallel, while the text orders them (roofline, fabric, site).

Proposed flow: W -> fits in memory? (No: L2 capacity) -> intensity at operating batch against ridge point (Below: L2 bandwidth; Above: L1) -> spans several accelerators? (Yes: fabric test; scaling loss and collective share visible? then L3) -> site test, always (housed, powered, cooled? if not, L4/L5) -> binding constraint = layer with the lowest attainable rate -> token-ledger line (model, precision, context, latency, boundary) -> evidence grade E1 to E5. The PNG must be regenerated with `bookengine run check_mermaid_diagrams --write-missing` after the edit.

### Minor presentation points

**M-1 (lines 54, 135-137, etc.).** Citation anchors are inconsistent and some are malformed: `[262, NVIDIA (n.d.), n.d.]` in prose against `[261, NVIDIA, n.d.]` in the table; `[247, Salvator & D. and Eassa, 2023]`, `[248, Tirumala & A. and Wong, 2024]`, `[277, Google (n.d.), n.d.]`, `[205, Llama Team, 2024]` against `[205, Llama Team & AI @ Meta, 2024]`. Run `bookengine run format_citations --fix` and correct the bibliography author fields.

**M-2 (line 119).** "reached 46.2 per cent (45.7 without attention); the book reproduces it from ... 0.457". The product reproduces the 45.7 figure (without attention), not 46.2. Say "reproduces the figure without attention".

**M-3 (lines 56, 311, 432).** "ridge points lie between 247 and 315 although peak rose 2.3 to 2.5 times": the four parts include the MI300X (2023), and the 2.3 to 2.5 and 2.4 ratios are H100 to B200/MI355X only. The spread 247 to 315 is 28%; for the H100, B200 and MI355X alone it is 281 to 315 (12%), as claims C2-C13 says. Suggest stating both, and "stable" in line 311 should read "within about 12 per cent for the three current parts".

**M-4 (line 50 vs 57).** The ridge table columns are headed "Bound at batch 1 / 256" but the cells are fractions of peak; header "Share of dense peak reachable".

**M-5 (line 180).** Epoch row omits the 70% of peak power input that the 0.3 Wh depends on (my recomputation needs it).

**M-6 (line 302).** "above the default limit of 2" while the rule (261) says "two or more ... not used"; 2 would already trigger it. Write "at or above the default threshold of 2".

## 4. Cited versus assumed (item 5)

- Cited E3 specs: peaks and bandwidths (sources 261-267); prices (278); billing (275-277). Dates stated ("as of 2026-12-04").
- Cited E2 and E1: Pope, PaLM, Llama 3 inputs (layers, heads, KV heads); Kwon; Horowitz; Recasens.
- Marked as the book's derivation (E5) in the text: head dimension 128, halving of H100 and B200 peaks, 8 TB/s per B200, all quotients, 28%, attention share, 3D, 9.7, blended price, break-even batch.
- Marked as assumption in the text: BF16 KV at 2 bytes; weights read once, activations ignored; 16-bit KV; "36 visible tokens" in the thinking-token ratio (line 166 says "if the remaining 36 are the visible answer": good).
- Epoch assumptions (1,500 W, 10%, 500 tokens, 100B) listed as assumptions of Epoch (line 180), except the 70% (M-5).
- Records: every value is stated as an assumption in the header comment; TKL-NR `4.00` and TKL-HM `3.00`, `150000`, `6.7`, `150` are labelled "placeholder" or "assumption" individually in two cases (`euro_per_million_tokens_output` placeholder; `tokens_per_claim_handled` assumption); `tpot_ms_p95: 150` carries "(assumption)". Not individually marked but covered by the header comment: `input_tokens_p95`, `output_tokens_p95` for both records. Acceptable under the header; individually marking the token counts would be tidier.
- Future statements: MLPerf Endpoints and Preview qualification carry "Expected"; continuous benchmarks taking over carries "speculation"; no unlabelled forward-looking statement found in the sections checked.
