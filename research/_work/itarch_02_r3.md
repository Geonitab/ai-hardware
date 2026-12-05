# IT architecture review, Chapter 2 (docs/02_foundations.md), round 3

Method: fenced blocks extracted by script into the scratchpad (outside the repo), run or parsed with `python3 -I` and PyYAML; every new or changed number recomputed independently. Chapter not edited. Line numbers refer to docs/02_foundations.md as of this round. Sources were not re-fetched; inputs are checked against the chapter's own tables, the claim files in research/_work (claims_02_B, claims_02_C) and round 2. The `bookengine` and `mmdc` commands are not installed in this session, so `bookengine test -q` and `check_mermaid_diagrams` were not run; the PNG (20:27) is newer than the .mmd (20:26) and I read the PNG: it matches the .mmd.

## 1. Code blocks

| Block | Fence lines | Body lines | Result |
|---|---|---|---|
| Python worked example | 74-117 | 42 | Runs under `python3 -I`, no error |
| YAML claim card | 284-322 | 37 | Parses (10 top-level keys) |
| YAML TKL-NR-0201 | 374-410 | 35 | Parses (15 keys) |
| YAML TKL-HM-0201 | 412-451 | 38 | Parses (14 keys) |

All under 60 lines. No attack tooling. TKL identifiers occur only in this file and fit TKL-XX-NNSS with NN = 02.

Script output: ridge 247 / 295 / 281 / 315; share at batch 1 0.41, 0.34, 0.36, 0.32 per cent (table 0.4, 0.3, 0.4, 0.3, ROUNDING); at batch 256 100.0, 86.7, 91.0, 81.4; KV 131,072 / 327,680 / 516,096 B per token; 16.0 / 40.0 / 63.0 GiB; break-even 11.97; 8B on one H100: batch 59, 23.7 ms vs 0.95 ms, 2,491 tok/s per GPU, 42.2 per user; 70B on one H100 "does not fit"; 70B on two H100: batch 7, 23.7 ms vs 0.50 ms, 148 per GPU, 42.2 per user; 70B on one MI300X: batch 19, 36.0 ms vs 2.03 ms, 527 per GPU, 27.7 per user; 0.28 J per token, 3,558,342 tok/s per MW.

## 2. Arithmetic

### Case 2 (lines 148, 109-113)

| Item | Stated | My value | Verdict |
|---|---|---|---|
| Weights, 70B BF16 | 140 GB | 140.0 GB; exceeds 80 GB (H100), fits 192 GB (MI300X) | MATCH |
| KV per token | 327,680 B | 2 x 8 x 128 x 80 x 2 = 327,680 | MATCH |
| KV per 8,192-token sequence | 2.68 GB | 2.684 GB | MATCH |
| Batch, MI300X | 19 | (192 - 140) / 2.684 = 19.4, floor 19 | MATCH |
| Batch, H100 pair | 7 | (160 - 140) / 2.684 = 7.45, floor 7 | MATCH |
| MI300X bytes per step | about 191 GB | 140 + 19 x 2.684 = 191.0 GB | MATCH |
| MI300X memory time | 36.0 ms | 191.0e9 / 5.3e12 = 36.04 ms | MATCH |
| MI300X arithmetic time | 2.0 ms | 19 x 140e9 / 1307.4e12 = 2.03 ms | MATCH |
| MI300X bound | about 527 tok/s, 28 per user | 527.2; 27.7 | MATCH |
| H100 pair step time | 23.7 ms | 158.8e9 / 6.7e12 = 23.70 ms | MATCH |
| H100 pair per accelerator | about 148; 42 per user | 7 / 23.70 ms / 2 = 147.7; 42.2 | MATCH |
| H100 pair "reads the same bytes" | same bytes as the MI300X | 158.8 GB (batch 7) against 191.0 GB (batch 19) | **ERROR** (E-1) |
| Fabric omission | stated, applies to the pair only | code comment and text agree | MATCH |

### Site bound and units

P_cap (W = J/s) divided by joules per token (J/token) gives tokens per second, the stated unit; tokens per second per MW = 10^6 / (J per token) is consistent (3.558e6 against "about 3.6 x 10^6": ROUNDING). Note for information: in Case 1 the 0.28 J per token is the 700 W TDP divided by the roofline rate, so a site bound computed from it with P_cap = 700 W returns exactly the roofline rate. The chapter correctly leaves the test open (line 146); one clause saying that the figure is circular and cannot discriminate would make the reason explicit.

### Within-vendor ridge changes and FP8

| Item | Stated | My value | Verdict |
|---|---|---|---|
| H100 to B200 peak, bandwidth | 2.27, 2.39 | 2.274, 2.388 | MATCH |
| NVIDIA ridge change | about -5% | 281.25 / 295.37 - 1 = -4.78% | ROUNDING |
| MI300X to MI355X peak, bandwidth | 1.92, 1.51 | 1.925, 1.509 | MATCH |
| AMD ridge change | about +28% | 314.58 / 246.68 - 1 = +27.5% (27.52) | ROUNDING |
| FP8 peak = 2 x BF16 for all four | stated | MI300X 2,614.9 / 1,307.4; MI355X 5.0332 / 2.5166 PF; H100 3,958 / 1,979; B200 72 / 36 PF (claims_02_B, claims_02_C) | MATCH |
| FP8 threshold | unchanged | intensity 2B, ridge x 2, so B = ridge / 2 as in BF16 (247 to 315) | MATCH; "for all four parts" now stated |
| Batch threshold "about 250 to 315" | | 247 to 315 | ROUNDING |
| Batch 256 below ridge for three of four | 3 | H100, B200, MI355X | MATCH |
| Table shares, batch 1 and 256 | as table | see section 1 | MATCH / ROUNDING |
| 62 TB/s alternative | 290 | 2250 / 7.75 = 290.3 | MATCH |
| 10 per cent HBM reserve (line 119) | batch 52, bound down about 3% | 52; 2,425 tok/s, -2.6% | MATCH |

### Earlier numbers, all intact

6ND 3.79e25; attention shares 7.71 and 57.2 per cent (PaLM term), 4.01 and 40.05 (Kaplan); break-even 11.97; 810 GB; 63 GiB; Mixtral 27.7 per cent; DeepSeek 5.51 per cent; GB200 +11.1 per cent; MI300X to H100 1.32 and 1.58; 20 per cent between the two ratios (19.8); PaLM 0.457; 46.2/21.3 = 2.17; 9.67 (written 9.7); $1.47 and $6.00, ratio 4.08; Google 0.24 Wh = 864 J, 0.24/0.10 = 2.4, 0.06+0.02+0.02 = 0.10; Epoch 2.16 J; Luccioni 151 J; claim card `fields_not_stated: 7`. All MATCH or ROUNDING.

### Two new errors in the counter-position paragraph (line 326, line 330)

| Item | Stated | My value | Verdict |
|---|---|---|---|
| Peak ratios between parts "1.3 to 2.5" (line 326) | 1.3 to 2.5 | pairwise: 1.12 (MI355X/B200), 1.32, 1.72, 1.93, 2.27, 2.54 | **ERROR** (E-2) |
| "bandwidth bound and the peak give the same order for every pair" (line 330) | same order | MI355X and B200 have equal bandwidth (8 TB/s): the bandwidth bound gives a tie (1.00), peak gives 1.12 | **ERROR** (E-3, wording) |

### TKL records

| Item | Stated | My value | Verdict |
|---|---|---|---|
| NR mix | 15:1 | 6000/400 = 15 | MATCH |
| NR min tokens/s per user | 12.5 | 1000/80 | MATCH |
| HM mix | 20:1 | 30000/1500 = 20 | MATCH |
| HM min tokens/s per user | 6.7 | 1000/150 = 6.667 | ROUNDING; see R-1 |
| HM tokens per claim | 150,000 and 7,500 | 5 x 30,000; 5 x 1,500 | MATCH |
| HM euro per claim | 0.1875, ceiling 0.20 | 0.15 x 1.00 + 0.0075 x 5.00 = 0.1875; headroom 6.7% | MATCH |
| Informational, not printed | | NR 0.0076 EUR per request, blended 1.19 EUR per million; HM blended 1.19; HM about 1,150 s per claim at the TPOT target | |

## 3. Diagram against the method

Resolved since round 2: D-1. The edge `F -->|No: cap the batch| C --> R` now sends a failing fit to the roofline, as the worked example does (batch 256 refused, batch 59 run). Fabric is labelled "if several chips", the end node reads "lowest attainable rate", and the caption (line 11) agrees. Roofline above ridge gives L1, below gives L2; site gives L4 or L5. The four-test order is that of the table.

Remaining points (all minor):

- **D-4.** "No: cap the batch" does not cover the case that not even one sequence fits (table row 1: "below 1, the replica needs more accelerators"), which is the H100 case in Case 2. Suggested label: `No: cap the batch, or add accelerators if below 1`.
- **D-5.** Node C reads "Capacity binds: L2 Memory", but line 135 says test 1 is a precondition and "not a rate", and that the binding layer is the lowest bound among the other tests. Suggested label: `Batch capped by HBM capacity (L2 Memory)`.
- **D-6.** The fabric node has no bypass edge for one accelerator; the label carries the condition. Acceptable.

Single quantity. The text (line 135) says every test but the first returns an upper bound on output tokens per second per accelerator. The code divides by `accs` and the cases agree (Case 2 H100: 295 per pair, 148 per accelerator). The table does not. Row 2 returns "Batch divided by the larger of memory time and arithmetic time", which is tokens per second per replica, and row 3 likewise; only row 4 is per accelerator by construction. **ERROR** (E-4, line 140 and 141): the per-replica quotient equals the per-accelerator one only for a single accelerator. Correction: "Batch divided by the larger of memory time and arithmetic time, then divided by the accelerators in the replica". A second clarity point (R-2): line 135 requires the batch to meet the TPOT target, but the code does not test it and Cases 1 and 2 state no TPOT target (the step times, 23.7 and 36.0 ms, would pass an 80 ms target). Add "TPOT target 80 ms met" to the cases or drop the condition from the code docstring.

Row 4 ("provisioned power per accelerator", "joules per token at the meter") returns tokens per second per accelerator only if the joules per token are those attributed to one accelerator's share; say so in the row.

## 4. TKL records against docs/EXAMPLE_ORGANISATIONS.md, and assumptions

Consistent. NR: Sweden, Swedish tokeniser, citizen-facing assistant at interactive latency (W2, W3), cloud contract boundary, no facility visibility; identifier in the TKL-NR family, NN = 02. HM: claims agents on a commercial cloud inside the Union (W2, W3 at volume), colocation estate deferred to a separate record, cost per claim as the commercial constraint, TKL-HM family. Table rows 360-370 follow the profiles; no W4 or W5 is added for Hansa. The round-2 weaknesses W-1 (cost components, utilisation) and W-2 (comment on 6.7) are resolved: both records now carry `cost_components` and `utilisation`, and the HM record has `# 1000 / 150 ms`.

Assumptions: the header of each record says "All values assumed"; model and precision lines carry "(assumption)"; `calls_per_claim` is tagged; TPOT is "assumed"; prices are "placeholders" with a currency date. The two token counts and the HM TTFT have no individual tag and are covered by the header; acceptable. The spec figures in the table cite sources 261 to 267 with the book's halving and division marked. No unlabelled future statement found.

## Errors and corrections, by location

- **E-1, line 148.** "the H100 pair reads the same bytes over twice the bandwidth, 23.7 ms per step". The pair at batch 7 reads 158.8 GB, not 191 GB; at 191 GB the time would be 28.5 ms. Correction: "the H100 pair, at batch 7, reads about 159 GB over twice the bandwidth, 23.7 ms per step".
- **E-2, line 326.** "(1.3 to 2.5)" should read "(1.1 to 2.5)"; the smallest pairwise peak ratio is MI355X over B200, 1.12.
- **E-3, line 330.** "the bandwidth bound and the peak give the same order, so no pair here inverts" should add the tie: "give the same order, except that MI355X and B200 tie on bandwidth (8 TB/s) while peak differs by 1.12 times; no pair inverts". The next sentence ("a pair that would discriminate has equal peak and unequal bandwidth") then holds, and this tied pair is its mirror image.
- **E-4, lines 140-141.** Rows 2 and 3 return rates per replica, while line 135 says per accelerator; add division by the accelerators in the replica.
- **R-1 (rounding), line 435.** `tokens_per_s_per_user_min: 6.7` is slightly stricter than a 150 ms TPOT (6.67); write 6.67 or "6.6".
- **R-2, lines 135, 146-148.** TPOT target in the definition but not in the cases or code (see section 3).
- **D-4, D-5 (diagram)** as above.
- **Presentation, optional.** Double parentheses at line 52 (`(([266...), ([267...))`) and line 54 (`(([280, Erdil, 2025](...)); a preprint, E5)`); run `bookengine run format_citations --fix` and check. Optional clause on the circular site figure in Case 1.

## Summary of verdicts

No code error: all four blocks parse or run and stay under 60 lines. The arithmetic of Case 2, the site-bound units, the ridge changes (-4.8, +27.5 per cent), the FP8 argument and the TKL euro figures are correct (MATCH or ROUNDING). Four ERRORs remain, all wording or structure and none of them a miscalculated figure: E-1 (same bytes), E-2 (range 1.1 to 2.5), E-3 (tie on bandwidth between MI355X and B200), E-4 (table rows 2 and 3 are per replica, not per accelerator). Round-2 items D-1, D-2, the FP8 generalisation, the AMD wording, W-1 and W-2 are resolved.
