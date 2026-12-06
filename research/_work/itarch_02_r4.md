# IT architecture review, Chapter 2 (docs/02_foundations.md), round 4

Method: fenced blocks extracted by script into the scratchpad (outside the repo), run or parsed with `python3 -I` and PyYAML; every changed number recomputed independently. Chapter not edited. Line numbers refer to docs/02_foundations.md as of this round. Sources were not re-fetched; inputs are checked against the chapter's own tables, research/_work/claims_02_B.md and claims_02_C.md, and round 3. `bookengine` and `mmdc` are not installed in this session, so `bookengine test -q` and `check_mermaid_diagrams` were not run. The PNG (20:38:01) is newer than the .mmd (20:37:50); I read the PNG and it matches the .mmd.

## 1. Code blocks

| Block | Fence lines | Body lines | Result |
|---|---|---|---|
| Python worked example | 74-120 | 45 | Runs under `python3 -I`, no error |
| YAML claim card | 287-325 | 37 | Parses (10 top-level keys) |
| YAML TKL-NR-0201 | 377-413 | 35 | Parses (15 keys) |
| YAML TKL-HM-0201 | 415-452 | 36 | Parses (14 keys) |

All under 60 lines. No attack tooling. TKL identifiers occur only in this file (earlier research notes aside) and fit TKL-XX-NNSS with NN = 02 and the reserved families TKL-NR and TKL-HM.

Script output: ridge 247 / 295 / 281 / 315; share at batch 1 0.41, 0.34, 0.36, 0.32 per cent; at batch 256 100.0, 86.7, 91.0, 81.4; KV 131,072 / 327,680 / 516,096 B per token, 16.0 / 40.0 / 63.0 GiB; break-even 11.97; 8B on one H100 batch 59 (fit 59), 23.7 ms vs 0.95 ms, 2,491 tok/s per GPU, 42.2 per user; 70B on one H100 "does not fit"; 70B on two H100 batch 7, 23.7 ms vs 0.50 ms, 148 per GPU, 42.2 per user; 70B on one MI300X batch 19, 36.0 ms vs 2.03 ms, 527 per GPU, 27.7 per user; 0.28 J per token, 3,558,342 tokens/s per MW.

Code observations (no error): (a) the TPOT batch is 141 (8B, H100), 73 (70B, two H100) and 46 (70B, MI300X), so in all three cases capacity sets the batch and the target is met, as the text says ("capacity, not the target, sets both batches", line 151); (b) the TPOT batch is computed from memory time alone, which equals the step time only while arithmetic time is below it (0.95 against 23.7 ms, 0.50 against 23.7, 2.03 against 36.0: true in all cases); the docstring could say so; (c) line 118 hard-codes batch 59 and 16e9 weights, so the site line does not follow a change of case; cosmetic.

## 2. Arithmetic

### Changed since round 3

| Item (location) | Stated | My value | Verdict |
|---|---|---|---|
| Case 1 TPOT target | 50 ms, 20 tok/s per user | 1/0.050 = 20 | MATCH |
| Case 1 TPOT batch | not printed | (0.05 x 3.35e12 - 16e9) / 1.0737e9 = 141; fit 59 is the smaller | MATCH (rule: smaller of fit and TPOT batch) |
| Case 1 KV per sequence | 1.07 GB | 131,072 x 8,192 = 1.0737 GB | MATCH |
| Case 1 fit | 59 sequences | (80 - 16) / 1.0737 = 59.6, floor 59 | MATCH |
| Case 1 bytes per step | about 79 GB | 16 + 59 x 1.0737 = 79.35 GB | MATCH |
| Case 1 step time | 23.7 ms | 79.35e9 / 3.35e12 = 23.69 ms | MATCH |
| Case 1 arithmetic time | 0.95 ms | 59 x 16e9 / 989.5e12 = 0.954 ms | MATCH |
| Case 1 intensity | about 12 FLOP/byte | 59 x 16e9 / 79.35e9 = 11.90 | MATCH |
| Case 1 bound | about 2,490; 42 per user | 2,491 (59 / 23.69 ms); 42.2 | MATCH / ROUNDING |
| Case 1 peak-based figure | about 61,800 tok/s | 989.5e12 / 16e9 = 61,844 | ROUNDING (61,844 to three figures is 61,800) |
| Case 1 factor (lines 7, 149, 343) | about 25 | 61,844 / 2,491 = 24.83 | MATCH |
| Case 1 site | 0.28 J; about 3.6 x 10^6 per MW | 0.281 J; 3.558e6 | ROUNDING |
| Case 2 TPOT target | 50 ms | TPOT batches 73 (pair), 46 (MI300X) exceed the fit batches 7 and 19 | MATCH (capacity sets both) |
| Case 2 KV per sequence | 2.68 GB | 327,680 x 8,192 = 2.684 GB | MATCH |
| Case 2 MI300X batch (192 GB) | 19 | (192 - 140) / 2.684 = 19.4 | MATCH |
| Case 2 H100 pair batch | 7 | (160 - 140) / 2.684 = 7.45 | MATCH |
| Case 2 MI300X step | about 191 GB, 36.0 ms | 191.0 GB; 36.04 ms | MATCH |
| Case 2 MI300X arithmetic | 2.0 ms | 2.03 ms | MATCH |
| Case 2 MI300X bound | about 527; 28 per user | 527.2; 27.7 | MATCH |
| Case 2 H100 pair | about 159 GB, 23.7 ms, about 148 per accelerator, 42 per user | 158.8 GB; 23.70 ms; 147.7; 42.2 | MATCH (round-3 E-1 resolved) |
| MI300X in GiB | 24 sequences, about 622 tok/s | 192 GiB = 206.16 GB; (206.16 - 140) / 2.684 = 24.65, floor 24; step 38.57 ms (meets 50 ms); 24 / 38.57 ms = 622.2 | MATCH |
| Tie pair, B200 and MI355X | bandwidth 1.00, peak 1.12, capacity 288 against 180 GB | 8 / 8 = 1.00; 2,516.6 / 2,250 = 1.1185; 288 / 180 = 1.6 | MATCH |
| Peak ratios "1.1 to 2.5" | 1.1 to 2.5 | pairwise 1.12, 1.32, 1.72, 1.93, 2.27, 2.54 | MATCH (round-3 E-2 resolved) |
| "Five of six pairs the same order" | 5 of 6 | MI300X-H100, MI300X-B200, MI300X-MI355X, H100-B200, H100-MI355X agree; B200-MI355X ties on bandwidth | MATCH (round-3 E-3 resolved) |
| MI300X to H100 | 1.32 and 1.58; 20 per cent between ratios | 1.321; 1.582; 1.58/1.32 = 1.197 | MATCH |
| Fabric observable (row 3, line 144) | communication time (ms) = collectives per step x latency per collective + bytes / link bandwidth | dimensionally consistent (count x s + B / (B/s) = s); stated and not computed, as the text says | MATCH |
| Table rows 2 and 3, per accelerator | divided by the accelerators in the replica | agrees with the code (`/ accs`) and with line 138 (round-3 E-4 resolved for row 2; row 3 says "per accelerator") | MATCH |
| Row 4 | P_cap per accelerator divided by joules per token attributed to one accelerator | units: W / (J/token) = tokens/s per accelerator | MATCH |

### Earlier numbers, re-confirmed

Ridge 246.7, 295.4, 281.25, 314.6 (247, 295, 281, 315); batch-1 shares 0.41, 0.34, 0.36, 0.32 against table 0.4, 0.3, 0.4, 0.3 (ROUNDING); batch-256 shares exact; batch threshold "about 250 to 315" against 247 to 315 (ROUNDING); three of four below ridge at 256; H100 to B200 peak 2.27, bandwidth 2.39, ridge -4.8 per cent (ROUNDING of "about 5"); MI300X to MI355X peak 1.92, bandwidth 1.51, ridge +27.5 per cent (ROUNDING of "about 28"); 62 TB/s gives ridge 290; GB200 +11.1 per cent; FP8 argument; 10 per cent HBM reserve gives batch 52 and -2.6 per cent ("about 3"); KV sizes 128, 320, 504 KiB; 63 GiB; 810 GB; break-even 11.97 ("about 12"); 6ND 3.79e25; attention shares 7.7 and 57 (PaLM term), 4.0 and 40 (Kaplan); Mixtral 27.7 per cent; DeepSeek 5.51 per cent; PaLM 0.457; 21.3 to 46.2 = 2.17; 9.67 (9.7); $1.47 and $6.00, ratio 4.08; Google 0.24 Wh = 864 J, 0.24/0.10 = 2.4, 0.06 + 0.02 + 0.02 = 0.10; Epoch 2.16 J; Luccioni 151 J; claim card `fields_not_stated: 7` (count: 2 precisions, sparsity, 2 stacks, energy, cost = 7). All MATCH or ROUNDING; no ERROR in any number.

### Proposition tolerances (arithmetic consequences)

- Proposition 2 (decode within 10 points of prefill): Pope et al. gaps are 43 - 14 = 29, 76 - 33 = 43, 36 - 8 = 28, 73 - 37 = 36 points, all above 10; consistent. The chapter's own Case 1 gives decode MFU of 0.95 / 23.7 = 4.0 per cent. Consistent.
- Proposition 3 (8 to 76 per cent; falsified if the ratio varied by less than 20 per cent): training alone spans a factor of 2.17. Consistent.
- Proposition 7 (tolerance of plus or minus 5 per cent). The two predicted ratios per pair differ by: MI300X-H100 19.7 per cent; MI300X-B200 14 per cent; MI300X-MI355X 27 per cent; B200-MI355X 11.8 per cent (the tie pair); H100-B200 5.0 per cent (2.388 / 2.274 = 1.0501); H100-MI355X 6.3 per cent (2.388 / 2.542 = 0.939). **Finding F-1 (not a number error):** at a ±5 per cent tolerance the pair H100-B200 cannot separate the two predictors (5.01 per cent apart, on the edge), and H100-MI355X separates them only marginally. If the proposition's ten results are drawn from pairs like these, the test has little power. Suggest one clause in proposition 7 or in the counter-position paragraph: "pairs whose two predicted ratios differ by less than the tolerance, such as H100 and B200 (5 per cent), do not count toward the ten".
- **Finding F-2 (attribution of the tolerance, lines 22 and 23):** the ±5 per cent comes from source 238, which gives it as the "very roughly" run-to-run variance of MLPerf Training for non-imaging benchmarks (line 228). Propositions 6 and 7 apply it to audited against unaudited inference results and to decode throughput ratios. That is a choice of the book, not a statement of MLCommons. Correction: "within an assumed ±5 per cent, the run-to-run variance MLCommons gives for training results" in both propositions, or mark it "(assumed threshold)" as the other propositions do.

## 3. Diagram against the method

`docs/images/diagram_02_foundations.mmd` (checked against the PNG): W to F; F to K on Yes; F to C on "No: cap batch"; C to K; K to R (Roofline: L1 or L2), K to X (Fabric if several: L3) and K to S (Site: L4 and L5) in parallel; R, X, S each to N (Binding layer: lowest bound); N to T (Ledger line and grade). Against lines 11 and 136-138: the fit test sets the batch, the three bounds run in parallel from that batch, the lowest names the layer, the result is a graded ledger line. The method is stated correctly, and the caption (line 11) agrees. The roofline node splits L1/L2 and the site node L4/L5, as the table does. The edge F to C to K sends a failing fit through the batch cap, as the worked example does. **Verdict: correct.**

Remaining wording points, unchanged from round 3 and optional:

- **D-4.** "No: cap batch" omits the case that not even one sequence fits (row 1: "below 1, the replica needs more accelerators"; the H100 case of Case 2). Suggested label: `No: cap batch, or add accelerators if below 1`.
- **D-5.** Node C "Capacity: L2 Memory" suggests a binding layer, yet its edge bypasses N, which is right because fit is a precondition and not a rate (line 138). Suggested label: `Batch capped by HBM capacity (L2 Memory)`.
- Node K could read "Batch: largest that fits and meets TPOT", since the label alone omits the fit half of the rule on the Yes branch; the edge labels cover it, so minor.
- Row 1 of the table (line 142) returns "the largest batch that fits" and row 2 then uses "that batch"; the TPOT cap of line 138 is not in row 1. One clause ("and, with the TPOT target, the batch used below") would align table, text and diagram.

## 4. TKL records, assumptions and citations

**Against docs/EXAMPLE_ORGANISATIONS.md: consistent.** TKL-NR-0201: Sweden, Swedish tokeniser, citizen-facing assistant at interactive latency (W2, W3), public cloud contract, facility not observable; family TKL-NR, NN = 02, within the identifier rule (line 63). TKL-HM-0201: claims agents on the commercial cloud inside the Union (W2, W3 at volume), colocation estate deferred to its own record, cost per claim as the commercial constraint, family TKL-HM. The table (lines 363-373) follows the profiles row by row; Hansa has no W4 or W5, and the text says so. The records say nothing about export control, DORA or the AI Act, so nothing contradicts the profile.

**TKL arithmetic.** NR mix 6000/400 = 15 (15:1); NR 1000/80 = 12.5; HM mix 30000/1500 = 20; HM 1000/150 = 6.667 (written 6.67, round-3 R-1 resolved); HM tokens per claim 150,000 and 7,500; euro per claim 0.15 x 1.00 + 0.0075 x 5.00 = 0.1875, ceiling 0.20 (6.7 per cent headroom). All MATCH.

**Assumptions.** Each record's header says "All values assumed"; model and precision lines carry "(assumption)"; TPOT is "assumed"; `calls_per_claim` is tagged; prices are "placeholders" with a currency date; the cost-component and utilisation fields are filled. The TTFT, token counts and HM TTFT carry no individual tag; the header covers them (acceptable). Roofline inputs cite sources 261 to 267, with the book's halving and divisions marked; the AMD figures are stated as unchecked against a re-opened datasheet, which is disclosed. Case TPOT of 50 ms is marked "an assumption" (line 149) and "again 50 ms" (line 151), and in the code docstring "(50 ms, assumed)". Proposition thresholds are marked "assumed" except the ±5 per cent in propositions 6 and 7 (F-2). No unlabelled future statement found: line 240 labels *Expected* and *speculation*; line 343 labels *Expected, from the roofline*.

**Claim card (lines 287-325).** The header says "Every value is taken from the cited source", but `as_of`, `grade`, `workload_class`, `object`, `convertible_to_ledger_line`, `reason` and `fields_not_stated` are the book's. The footnote values (400 GB IB network, NVL36, 32,768/1,024, 5 s, 50 ms) match the slide in claims_02_B (C2-B40) and the round-2 fact-check. Suggested header: "Values of the claim and its footnote are taken from the cited source; grade, class and decision are the book's."

## Errors and corrections, by location

No ERROR in code or arithmetic. Round-3 items E-1, E-2, E-3, E-4, R-1 and R-2 are resolved.

- **F-1, line 23 or line 333 (consequence of the tolerance).** H100-B200 predictions differ by 5.0 per cent, inside a ±5 per cent tolerance; exclude pairs below tolerance from the ten, or say that they cannot discriminate.
- **F-2, lines 22 and 23.** "the ±5 per cent MLCommons states" is the training run-to-run variance (source 238, line 228); mark it as an assumed threshold borrowed from that figure.
- **D-4, D-5 (diagram, optional).** Labels as above.
- **Row 1 wording (line 142, optional).** Add the TPOT cap, so that "that batch" in row 2 has one definition.
- **Claim card header (line 288, optional).** Narrow "every value" as above.
- **Presentation (optional).** Double parentheses at line 52 (`(([266...), ([267...))`) and in line 333 (`(([266...), ([264...))`); run `bookengine run format_citations --fix` and check. Code docstring: say the TPOT batch assumes memory time is the step time.

## Summary

All four blocks run or parse and stay under 60 lines. Every changed number reproduces: the 50 ms TPOT rule (smaller of the fit and TPOT batch; step times 23.7 and 36.0 ms), the MI300X GiB sensitivity (24 sequences, 622 tokens/s), the tie pair (bandwidth 1.00, peak 1.12, capacity 1.6), the Case 1 peak figure (61,844, factor 24.8) and the fabric observable's units. The diagram states the method correctly. The TKL records agree with the organisation profiles and their values are marked as assumptions. Two findings concern the tolerance of propositions 6 and 7 (F-1, F-2) and neither is a calculation error.
