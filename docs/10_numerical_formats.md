# Numerical formats, quantisation and sparsity {#numerical-formats-quantisation-and-sparsity}

Every number an accelerator multiplies has a format, and the formats a chip handles quickly are fixed in silicon before software chooses among them. This chapter concerns **L1 Silicon** and **L2 Memory**: which formats each accelerator's matrix units support natively and at what rate, and what the choice does to bytes moved, energy spent and the quality of the output. It bears on the workload classes **W2 Prefill** and **W3 Decode**, and on **W1 Train** where FP8 and FP4 are used for training. It concerns one term of the token ledger (Chapter 2), the precision at the stated model. It tests T2 (the token ledger is the unit, so precision is a stated term of every entry) and T1 (fit beats rank, so a chip's standing depends on the precision it runs at), and it bears on T0, because precision is one way the binding constraint moves from arithmetic towards memory. Evidence grades E1 to E5 are those of Chapter 2, and statements about the future carry the labels *observable*, *expected* or *speculation* of *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)). Facts are as of 2026-12-04.

*Research question: How far does the numerical format of weights, activations and the KV cache change the tokens a chip produces, the energy they cost and the quality they carry, and what must a token-ledger entry state so that entries at different precisions can be compared?*

*Answer in brief: Precision acts on the ledger through bytes in W3 Decode and through native matrix rates in W2 Prefill, and the rates differ by chip: doubling is a rule of some chips, not a law. No independent energy figure exists for FP8 or FP4. Quality is near lossless at 8 bits and a small loss at 4-bit weight-only on averages, but averages hide where models fail, and 4-bit weights and activations depend on the recipe. Structured sparsity is a smaller lever than its datasheet figure. A ledger entry must therefore state the weight, activation and KV-cache formats and the quality test run at that precision.*

![Where a precision choice lands in the token ledger: native rate in L1 Silicon, bytes in L2 Memory, and a quality delta that only a test at the deployed precision supplies.](images/diagram_10_numerical_formats.png)

*Figure 10.1: Where a precision choice lands in the token ledger. The first two effects are properties of the chip and the memory; the third is measured on the organisation's own workload.*

## Seven propositions

The chapter argues seven propositions, each supported in its own section.

1. **P1, precision is a hardware feature.** Native formats, their rate relative to BF16 and their block-scale cost differ by chip. "Lower precision doubles throughput" is a rule of some chips, and headline peaks across generations are not like with like.
2. **P2, in decode, precision pays mainly through bytes.** The batch-1 ceiling is memory bandwidth divided by bytes read per token, and it is a ceiling and not a prediction.
3. **P3, the energy evidence stops short of the usual claim.** Sourced energy per operation exists for INT8, FP16, BF16 and FP32 only, so the energy-per-token benefit of precision is an inference to be measured.
4. **P4, the quality evidence is graded.** 8-bit weights and activations are near lossless in most tested settings, 4-bit weight-only is usually a small loss, and 4-bit weights and activations depend on the recipe. The better-supported worry is that the average hides where a quantised model fails.
5. **P5, structured sparsity is a smaller lever than its datasheet suggests.** The 2:4 pattern doubles the peak figure by convention, and measured end-to-end gains are modest.
6. **P6, precision is a configuration item that law reaches only indirectly.** The AI Act does not mention numerical precision, but a quantised model is a different artefact from the one evaluated.
7. **P7, the ledger must carry precision and quality.** Entries at different precisions are comparable only with a stated quality delta. This is the chapter's own conclusion, drawn only in the closing section and the Summary.

## The formats

### Bit layouts

A floating-point format divides its bits into a sign, an exponent that sets the range and a mantissa that sets the resolution; the notation is sign.exponent.mantissa in stored bits. FP32 is 1.8.23, FP16 is 1.5.10 and BF16 is 1.8.7 ([1009, Kalamkar et al., 2019](29_references.md#source-1009)). IEEE 754-2019, an active standard, defines the 16-bit and 32-bit binary formats ([1001, IEEE, 2019](29_references.md#source-1001)); BF16 is not an IEEE format. Google states that it was conceived at Google Brain and keeps the FP32 exponent size, on the argument that networks are more sensitive to exponent size than to mantissa size ([1011, Wang & Kanwar, 2019](29_references.md#source-1011)). NVIDIA's TF32 has an 8-bit exponent and a 10-bit mantissa, 19 bits in all ([1012, NVIDIA, 2020](29_references.md#source-1012)).

FP8 has two encodings: E4M3 (1.4.3, maximum normal value 448) and E5M2 (1.5.2, maximum 57,344) ([1007, OCP, 2026](29_references.md#source-1007)). Their proposers recommend E4M3 for weights and activations and E5M2 for gradients ([1008, Micikevicius et al., 2022](29_references.md#source-1008)), and report that casting to FP8 without a scaling factor "resulted in a significant accuracy loss", so a scaling rule is part of the format's practical definition ([1008, Micikevicius et al., 2022](29_references.md#source-1008)). OCP MX defines FP6 as E2M3 or E3M2 and FP4 as E2M1 (1.2.1) ([1005, OCP, 2026](29_references.md#source-1005)). The FP4 element represents only zero and plus or minus 0.5, 1, 1.5, 2, 3, 4 and 6 ([1013, NVIDIA et al., 2026](29_references.md#source-1013)), so nearly all of its range comes from a scale shared between elements.

### Block scaling and the true size of a four-bit weight

A block-scaled format stores one scale per block of elements. In OCP MX the block has 32 elements and the scale is UE8M0, an unsigned 8-bit power of two. MXFP8, MXFP6 and MXFP4 use 8, 6 and 4-bit floating-point elements, and MXINT8 an 8-bit integer ([1005, OCP, 2026](29_references.md#source-1005)). NVIDIA's NVFP4 is a different format: E2M1 elements in blocks of 16, an E4M3 scale per block that need not be a power of two, and one FP32 scale per tensor ([1013, NVIDIA et al., 2026](29_references.md#source-1013)). OCP MX does not define it ([1013, NVIDIA et al., 2026](29_references.md#source-1013)).

The scales cost storage: d + 0.25 bits per element for an MX format with element width d, and 4 + 8/16 = 4.5 bits for NVFP4, the per-tensor scale being negligible ([1005, OCP, 2026](29_references.md#source-1005)). A "4-bit" weight therefore occupies 4.25 bits in MXFP4 and 4.5 in NVFP4, 6 and 12.5 per cent more than the name suggests. NVIDIA's footprint ratios of about 3.5 times against FP16 and 1.8 times against FP8 equal 16/4.5 and 8/4.5 ([1014, Alvarez et al., 2025](29_references.md#source-1014)). The worked example below uses these effective sizes.

### Standards and their status

The standards position is uneven, so the chapter names the document it cites. OCP MX version 1.0 dates from September 2023. Version 1.1 of 9 October 2026 renamed the scale from E8M0 to UE8M0 and retitled the document "MicroXcaling" ([1005, OCP, 2026](29_references.md#source-1005)). The OCP 8-bit floating point specification, revision 1.1, is dated 29 January 2026 and effective 22 June 2026 ([1007, OCP, 2026](29_references.md#source-1007)). Both are consortium specifications and not standards-body standards ([1005, OCP, 2026](29_references.md#source-1005)). IEEE P3109, a parameterised family of binary formats for machine learning, is a draft. On 2026-12-04 the IEEE page shows an active project authorisation request and no published standard, and the working group's interim report of 26 June 2026 is a draft ([1002, IEEE, n.d.](29_references.md#source-1002))([1003, IEEE P3109 WG, 2026](29_references.md#source-1003)). Two working-group members expect the format names to be standardised in 2027 ([1004, Lemieux & Overton, 2026](29_references.md#source-1004)); that is *expected*, on the basis of an author statement and not an IEEE schedule. P3109 and OCP formats can share a bit layout and differ in value, because P3109 has no negative zero and a single NaN pattern ([1004, Lemieux & Overton, 2026](29_references.md#source-1004)).

| Format | Bits stored | Layout (s.e.m) | Scale | Defined by | Status on 2026-12-04 |
|---|---|---|---|---|---|
| FP32 | 32 | 1.8.23 | none | IEEE 754 | Active standard ([1001, IEEE, 2019](29_references.md#source-1001)) |
| TF32 | 19 | 1.8.10 | none | NVIDIA | Vendor format ([1012, NVIDIA, 2020](29_references.md#source-1012)) |
| FP16 | 16 | 1.5.10 | none (loss scaling in training) | IEEE 754 | Active standard ([1001, IEEE, 2019](29_references.md#source-1001)) |
| BF16 | 16 | 1.8.7 | none | Google Brain, in wide use | Not an IEEE format ([1011, Wang & Kanwar, 2019](29_references.md#source-1011)) |
| FP8 E4M3, E5M2 | 8 | 1.4.3, 1.5.2 | per tensor, or finer in software | OCP OFP8 | Revision 1.1, effective 2026-06-22 ([1007, OCP, 2026](29_references.md#source-1007)) |
| MXFP8, MXINT8 | 8.25 | element 8 bits | 32 elements, UE8M0 | OCP MX | Version 1.1, 2026-10-09 ([1005, OCP, 2026](29_references.md#source-1005)) |
| MXFP6 | 6.25 | 1.3.2 or 1.2.3 | 32 elements, UE8M0 | OCP MX | As above ([1005, OCP, 2026](29_references.md#source-1005)) |
| MXFP4 | 4.25 | 1.2.1 | 32 elements, UE8M0 | OCP MX | As above ([1005, OCP, 2026](29_references.md#source-1005)) |
| NVFP4 | 4.5 | 1.2.1 | 16 elements, E4M3, plus FP32 per tensor | NVIDIA | Not in OCP MX ([1013, NVIDIA et al., 2026](29_references.md#source-1013)) |
| INT4, group-wise | about 4.1 | integer codes | per group of weights, 128 in the AWQ and GPTQ tests | method authors | Software convention ([1063, Lin et al., 2024](29_references.md#source-1063)) |
| P3109 family | parameterised | parameterised | by format | IEEE working group | Draft, approval *expected* 2027 ([1002, IEEE, n.d.](29_references.md#source-1002))([1004, Lemieux & Overton, 2026](29_references.md#source-1004)) |

*Table 10.1: The formats of the chapter. Bits stored include the scale for block-scaled formats (derived). The INT4 figure assumes one 16-bit scale per group of 128 weights, an assumption of the book.*

## P1: Precision is a hardware feature

A format is fast only if the matrix unit consumes it directly. Table 10.2 sets out what each chip's documentation lists below BF16, at what rate relative to BF16, and under which sparsity convention. Chapters 4 to 6 hold the full per-chip tables and this chapter does not repeat them. The availability column gives the basis the source supports and says where a first-availability date was not verified.

| Chip | Availability, as the source supports it | Formats below BF16 in the source | FP8 : BF16 | 4-bit : FP8 | Convention in the source |
|---|---|---|---|---|---|
| NVIDIA V100 | Announced May 2017; datasheet March 2018 ([1031, NVIDIA, 2018](29_references.md#source-1031)) | None listed; one tensor figure | n/a | n/a | Not stated |
| NVIDIA A100 | Datasheet, November 2020 ([1032, NVIDIA, 2020](29_references.md#source-1032)) | TF32, INT8, INT4; no FP8 | n/a (INT8 is 2.0) | n/a | Dense and sparse printed side by side |
| NVIDIA H100 | "In full production" 2022-09-20, partners planning rollout from October ([1034, NVIDIA, 2022](29_references.md#source-1034)) | FP8, INT8; no INT4 row ([1026, NVIDIA, n.d.](29_references.md#source-1026)) | 2.0 | n/a | Only with-sparsity values printed; dense derived as half |
| NVIDIA H200 | Page says "Now available", undated ([1036, NVIDIA, n.d.](29_references.md#source-1036)) | As H100 | 2.0 | n/a | As H100 |
| NVIDIA B200 | First sales in the quarter ended 2025-01-26 ([1037, NVIDIA, 2025](29_references.md#source-1037)) | FP8, FP6, FP4 (NVFP4), INT8 ([1027, NVIDIA, n.d.](29_references.md#source-1027)) | 2.0 | 2.0 | Rows sparse; "dense is one-half" |
| NVIDIA B300, GB300 | Page says "Available Now", undated ([1040, NVIDIA, n.d.](29_references.md#source-1040)) | As B200; INT8 and FP64 cut ([1027, NVIDIA, n.d.](29_references.md#source-1027)) | 2.0 | 3.0 | FP4 row carries a dense value |
| NVIDIA Vera Rubin NVL72 | Reported as shipped, fiscal Q3 2027 ([1042, NVIDIA, 2026](29_references.md#source-1042)) | NVFP4, FP8/FP6, INT8 ([1027, NVIDIA, n.d.](29_references.md#source-1027)) | 4.4 | 2.0 | NVFP4 inference row "sparse specification"; training rows dense |
| AMD MI355X | 2025, "rolling out" in June 2025 ([1047, AMD, 2025](29_references.md#source-1047)) | MXFP8, MXFP6, MXFP4 ([1046, AMD, 2025](29_references.md#source-1046)) | 2.0 | 2.0 | Dense and sparse columns; MX formats have none |
| Google TPU v5p, v6e | v6e generally available 2024-12-16 ([1050, Google Cloud, n.d.](29_references.md#source-1050)); v5p date not found | "FP8" listed, emulated on v5p ([1051, Google, 2025](29_references.md#source-1051)) | 1.0 | none | Not stated |
| Google TPU7x Ironwood | Generally available 2026-03-31 ([1050, Google Cloud, n.d.](29_references.md#source-1050)) | FP8, native ([1049, Google Cloud, n.d.](29_references.md#source-1049)) | 2.0 | none listed | Not stated |
| AWS Trainium2 | Documentation read 2026-12-04 ([1052, AWS, n.d.](29_references.md#source-1052)) | cFP8 ([1054, AWS, n.d.](29_references.md#source-1054)) | 1.95 | none | One "sparse" figure for four formats |
| AWS Trainium3 | Documentation read 2026-12-04 ([1053, AWS, n.d.](29_references.md#source-1053)) | MXFP8, MXFP4 ([1030, AWS, n.d.](29_references.md#source-1030)) | 4 as stated by AWS | 1.0 | One "sparse" figure for four formats |
| Intel Gaudi 3 | Availability date not verified | FP8 E4M3, E5M2 ([1055, Intel, 2025](29_references.md#source-1055)) | 1.0 (Gaudi 2: 2.0) | none | Not stated |

*Table 10.2: Precision support and rate ratios by chip, per chip, peak specification (E3, vendor documentation), as of 2026-12-04. Ratios are the book's arithmetic on the cited tables. Sources for the ratios: H100 ([1026, NVIDIA, n.d.](29_references.md#source-1026)), B200 ([1027, NVIDIA, n.d.](29_references.md#source-1027)), B300 ([1027, NVIDIA, n.d.](29_references.md#source-1027)), Rubin ([1041, NVIDIA, n.d.](29_references.md#source-1041)), MI355X ([1046, AMD, 2025](29_references.md#source-1046)), v5p and Ironwood ([1049, Google Cloud, n.d.](29_references.md#source-1049)), Trainium2 ([1052, AWS, n.d.](29_references.md#source-1052)), Trainium3 ([1029, AWS, n.d.](29_references.md#source-1029)), Gaudi ([1055, Intel, 2025](29_references.md#source-1055)).*

Three observations follow from the table.

The doubling rule is a property of particular chips. FP8 runs at twice the BF16 rate on the H100, Blackwell, the MI355X and Ironwood. It runs at the BF16 rate in the TPU v5p and v6e tables, where Google states that FP8 is emulated on v4 and v5p and native only on Ironwood ([1051, Google, 2025](29_references.md#source-1051)), and on Gaudi 3, whose predecessor ran FP8 at twice BF16 ([1055, Intel, 2025](29_references.md#source-1055)). Trainium3 converts MXFP4 data to MXFP8 before the Tensor Engine computes, so 4-bit saves storage and bandwidth but not arithmetic ([1030, AWS, n.d.](29_references.md#source-1030)). AMD rates MXFP6 and MXFP4 equally, so 6-bit gains no compute over 4-bit on the MI355X ([1046, AMD, 2025](29_references.md#source-1046)), whereas NVIDIA runs 6-bit formats at the FP8 rate ([1013, NVIDIA et al., 2026](29_references.md#source-1013)).

A generation can also reallocate silicon. The B300 baseboard lists INT8 at 3 POPS against 72 for the B200 and FP64 at 10 TFLOPS against 296, while dense FP4 rises from 72 to 108 PFLOPS ([1027, NVIDIA, n.d.](29_references.md#source-1027)); reading that as a reallocation to FP4 is the book's. The A100 lists an INT4 matrix rate at twice INT8 ([1032, NVIDIA, 2020](29_references.md#source-1032)), and the H100, H200, Blackwell and Rubin tables read for this chapter list none ([1032, NVIDIA, 2020](29_references.md#source-1032)). The book's reading is that 4-bit integer inference there is a storage format that software dequantises, at a cost of a shift, a bitwise AND and a scaling multiply-add per weight ([1022, Lin et al., 2024](29_references.md#source-1022)). Block-scaled dequantisation can instead sit in the matrix unit, as on Trainium3, which applies MX scales in a single instruction ([1029, AWS, n.d.](29_references.md#source-1029)).

Headline figures across generations are not like with like, because datasheets state sparsity differently. The A100 datasheet prints dense and with-sparsity values side by side, 312 and 624 TFLOPS for BF16 ([1032, NVIDIA, 2020](29_references.md#source-1032)). The H100 page prints only with-sparsity values behind one footnote, 1,979 TFLOPS for BF16, and not the dense 989 ([1026, NVIDIA, n.d.](29_references.md#source-1026)). Set against the A100's 312, that reads as 6.3 times where the like-for-like ratio is 3.2 (derived). Blackwell rows are sparse unless marked, with dense at one-half ([1027, NVIDIA, n.d.](29_references.md#source-1027)). Rubin breaks the rule: NVFP4 inference at 50 PFLOPS is a sparse specification, NVFP4 training at 35 is dense, and the ratio is 1.43 ([1027, NVIDIA, n.d.](29_references.md#source-1027)). NVIDIA's "10x" generation comparison carries the footnote "HGX Rubin NVL8 with Sparse NVFP4, HGX B200 with Dense NVFP4" ([1027, NVIDIA, n.d.](29_references.md#source-1027)). It is a vendor-reported projection that pairs a sparse figure with a dense one. AMD states that volume deployments of the announced MI455X are *expected* in the second half of 2026 ([1048, AMD, 2026](29_references.md#source-1048)); the page read on 2026-12-04 does not state that it has shipped.

A peak is also not a result. Meta reports 38 to 43 per cent BF16 model FLOPs utilisation, against the dense peak, on a heavily tuned Llama 3 405B run on 16,384 H100 GPUs ([1060, Llama Team, 2024](29_references.md#source-1060)). The MLPerf chairs attribute a 5.58-fold rise in median per-accelerator Llama2-70b Server performance over six rounds to reduced precision, new accelerators and software together, without decomposing it ([1058, MLCommons, 2026](29_references.md#source-1058)).

## P2: In decode, precision pays mainly through bytes

The roofline model states that attainable performance is the lesser of the peak arithmetic rate and the product of memory bandwidth and operational intensity, the operations performed per byte of memory traffic ([1080, Williams et al., 2008](29_references.md#source-1080)). In decode at small batch every weight is read once per generated token and used for about one multiply-add, so operational intensity is low and bandwidth sets the speed. AWQ's authors put the arithmetic intensity of single-stream Llama-2-7B generation in FP16 at about 1, and at about 4 with 4-bit weights ([1022, Lin et al., 2024](29_references.md#source-1022)). The vLLM authors state that decoding is memory-bound and that serving throughput is limited by the memory capacity available to the KV cache ([1097, Kwon et al., 2023](29_references.md#source-1097)). Pope and colleagues give the boundary of the claim: at small batch sizes and sequence lengths the time to load weights dominates, and at 2,048 or more tokens with a batch of 512 or more the time to load the KV cache dominates ([1081, Pope et al., 2023](29_references.md#source-1081)). Chapter 9 develops KV-cache sizing. This chapter only follows how precision changes it.

### Worked example: Llama 3.1 70B at five precisions

The example sizes the weights of Llama 3.1 70B at five formats, checks whether they fit one GPU, and computes the batch-1 ceiling on decode tokens per second per stream: memory bandwidth divided by the bytes read per token.

*Inputs.* The model has 70 billion nominal parameters, 80 layers, 8 key-value heads and a model dimension of 8,192 over 64 heads, so a head dimension of 128 (derived) ([1060, Llama Team, 2024](29_references.md#source-1060)). The H100 SXM has 80 GB and 3.35 TB/s ([1026, NVIDIA, n.d.](29_references.md#source-1026)), and the H200 141 GB and 4.8 TB/s ([1036, NVIDIA, n.d.](29_references.md#source-1036)). The B200 figures are derived from the DGX B200 page, 1,440 GB and 64 TB/s for eight GPUs, so 180 GB and 8 TB/s per GPU ([1099, NVIDIA, n.d.](29_references.md#source-1099)). Bandwidths are vendors' peak figures in decimal TB/s, capacities are decimal GB, and an achievable streaming rate is lower. Bits per element are 16 for BF16, 8 for FP8 with scale storage ignored (an assumption), 4.125 for INT4 with one 16-bit scale per group of 128 (an assumption), 4.25 for MXFP4 and 4.5 for NVFP4 ([1005, OCP, 2026](29_references.md#source-1005)). Embeddings are taken at the stated precision, a simplification, since deployed recipes often keep embeddings and the output head higher ([1013, NVIDIA et al., 2026](29_references.md#source-1013)). The ceiling ignores the KV cache and activations.

*Method.* Weight bytes are parameters times bits per element over 8. The ceiling is bandwidth over weight bytes. Spare memory is capacity less weights.

| Format | Bits per element | Weights, GB | H100: ceiling tok/s (spare GB) | H200 | B200 |
|---|---|---|---|---|---|
| BF16 | 16 | 140.0 | does not fit | 34.3 (1.0) | 57.1 (40.0) |
| FP8 | 8 | 70.0 | 47.9 (10.0) | 68.6 (71.0) | 114.3 (110.0) |
| INT4, group 128 | 4.125 | 36.1 | 92.8 (43.9) | 133.0 (104.9) | 221.6 (143.9) |
| MXFP4 | 4.25 | 37.2 | not native | not native | 215.1 (142.8) |
| NVFP4 | 4.5 | 39.4 | not native | not native | 203.2 (140.6) |

*Table 10.3: Batch-1 decode ceilings for Llama 3.1 70B, weights only, per GPU. These are upper bounds from vendor peak bandwidth, not measurements.*

*Reading.* BF16 weights of 140 GB do not fit an H100 and leave 1 GB on an H200, which is no room for a KV cache. FP8 fits an H100 with 10 GB spare, about 30,500 tokens of one sequence at 320 KiB of BF16 cache per token (below). On the B200, moving from FP8 to NVFP4 raises the ceiling from 114.3 to 203.2 tokens per second, a factor of 1.78 that equals the ratio of bytes, 8 to 4.5. The H100 row shows the mechanism: it has no native 4-bit matrix rate, and a software-dequantised 4-bit weight format still lifts its ceiling from 47.9 to 92.8. The 4-bit rate ratio of Table 10.2 does not enter the decode ceiling. It enters W2 Prefill, where batches are large.

*KV cache.* The cache per token is 2 (key and value) times layers times key-value heads times head dimension times bytes per element. This is the structure of the vLLM paper's OPT-13B example, 800 KB per token ([1097, Kwon et al., 2023](29_references.md#source-1097)), adapted to grouped-query attention, which Llama uses to shrink the cache ([1060, Llama Team, 2024](29_references.md#source-1060)). For Llama 3.1 70B that is 2 × 80 × 8 × 128 × 2 = 327,680 bytes (320 KiB) at BF16 and half of that at FP8. Table 10.4 adds the cache on an H200 with FP8 weights.

| Context, tokens | KV cache at BF16, GB | Ceiling, tok/s | KV cache at FP8, GB | Ceiling, tok/s |
|---|---|---|---|---|
| 8,192 | 2.7 | 66.0 | 1.3 | 67.3 |
| 32,768 | 10.7 | 59.5 | 5.4 | 63.7 |
| 131,072 | 42.9 | 42.5 | 21.5 | 52.5 |

*Table 10.4: Effect of context length and KV-cache format on the batch-1 ceiling for Llama 3.1 70B with FP8 weights on an H200. The weights-only ceiling is 68.6 tokens per second. Context lengths are assumptions.*

At 131,072 tokens one BF16 sequence takes 42.9 GB of the 71.0 GB left after the weights, so one fits, and at FP8 three do. On a B200 with NVFP4 weights the cache outgrows the weights: 42.9 GB of BF16 cache against 39.4 GB of weights, and the ceiling falls from 203.2 to 97.2 tokens per second. Quantising the weights and leaving the cache at BF16 moves the limit from one memory term to the other.

*The ceiling is not a prediction.* A preprint reports Llama 3.1 8B with 8.5 GiB of FP8 weights decoding at 198 tokens per second at batch 1 on one H100 under vLLM, variant not stated ([1090, Qin, 2026](29_references.md#source-1090)). Taking the SXM part's 3.35 TB/s as an assumption, the ceiling is 3.35 × 10^12 / (8.5 × 1,073,741,824) = 367 tokens per second, so the measurement reaches 54 per cent of it (E5, a single-author preprint). The rest is KV reads, activations, kernel efficiency and a streaming rate below the peak. At batch 64 the same engine reports 8,556 tokens per second in aggregate ([1090, Qin, 2026](29_references.md#source-1090)), which is 43 times the batch-1 figure for 64 times the streams and 134 per stream. Weights are read once per step and shared across the batch, so the per-stream formula no longer holds. The ceiling sizes a system; it is not a ledger entry.

```python
def decode_ceiling(params, weight_bits, bandwidth_tbs, capacity_gb,
                   layers, kv_heads, head_dim, context=0, kv_bits=16):
    """Batch-1 upper bound on decode tokens/s per stream. Ceiling, not a prediction.
    Inputs: vendor peak bandwidth (TB/s, decimal), capacity (GB, decimal)."""
    weight_gb = params * weight_bits / 8 / 1e9
    kv_gb = 2 * layers * kv_heads * head_dim * (kv_bits / 8) * context / 1e9
    read_gb = weight_gb + kv_gb               # bytes streamed per generated token
    if read_gb > capacity_gb:
        return {"fits": False, "weight_gb": round(weight_gb, 1)}
    return {"fits": True,
            "weight_gb": round(weight_gb, 1),
            "kv_gb": round(kv_gb, 1),
            "spare_gb": round(capacity_gb - read_gb, 1),
            "ceiling_tok_s": round(bandwidth_tbs * 1e3 / read_gb, 1)}

LLAMA_31_70B = dict(params=70e9, layers=80, kv_heads=8, head_dim=128)

if __name__ == "__main__":
    for name, bits in [("BF16", 16), ("FP8", 8), ("NVFP4", 4.5)]:
        r = decode_ceiling(weight_bits=bits, bandwidth_tbs=8.0, capacity_gb=180,
                           context=131072, kv_bits=8, **LLAMA_31_70B)
        print(name, r)
```

*Listing 10.1: The sizing function behind Tables 10.3 and 10.4 (the long version, with the full table, is in Appendix A).*

## P3: What the energy evidence supports

The claim usually made is that halving the bits halves the energy of a token or better. The sourced evidence is narrower, as Table 10.5 shows.

| Source | Node and scope | What it reports | Grade |
|---|---|---|---|
| Horowitz ([1016, Horowitz, 2014](29_references.md#source-1016)) | 45 nm, 0.9 V, arithmetic unit only | Multiply: INT8 0.2 pJ, INT32 3.1, FP16 1.1, FP32 3.7. Rough values read from a figure. | E2 |
| Jouppi et al. ([1017, Jouppi et al., 2021](29_references.md#source-1017)) | 7 nm, Google's own estimates, arithmetic unit only | Multiply: INT8 0.070 pJ, BF16 0.210, FP16 0.340, FP32 1.310. Add: INT8 0.007, BF16 0.110. | E2 |
| Jouppi et al. ([1017, Jouppi et al., 2021](29_references.md#source-1017)) | 7 nm, DRAM figures are I/O only | 64-bit access: SRAM 7.5 to 14 pJ, HBM2 250 to 450, GDDR6 350 to 480, DDR3/4 1,300 | E2 |
| Dally et al. ([1018, Dally et al., 2020](29_references.md#source-1018)) | Estimate from 45 nm data, matrix multiply only | 77 per cent (HMMA, FP16) and 87 per cent (IMMA, INT8) of instruction energy is arithmetic | E2 |
| Qualcomm AI Research ([1020, van Baalen et al., 2023](29_references.md#source-1020)) | First-order gate counts, not synthesis | FP8 at least 50 per cent less efficient than INT8 in area and energy | E5 |
| NVIDIA ([1014, Alvarez et al., 2025](29_references.md#source-1014)) | Vendor-reported chart | Up to 25 times (Blackwell) and 50 times (Blackwell Ultra) energy per token against an H100 baseline at NVFP4 | E4 |

*Table 10.5: Sourced energy evidence for numerical formats. No row gives an independently measured energy per operation for FP8, FP6 or FP4.*

Three limits follow. First, sourced energy per operation exists for INT8, INT32, FP16, BF16 and FP32, from a 2014 paper at 45 nm and a 2021 paper whose 7 nm values are the authors' own estimates with no method stated beside the table. Neither has an FP8 or FP4 row ([1016, Horowitz, 2014](29_references.md#source-1016))([1017, Jouppi et al., 2021](29_references.md#source-1017)). Arithmetic energy falls steeply with width: at 45 nm an 8-bit multiply uses 18.5 times less energy than a 32-bit floating-point multiply ([1019, Sze et al., 2017](29_references.md#source-1019)), and at 7 nm INT8 is 3.0 times cheaper than BF16 (derived) ([1017, Jouppi et al., 2021](29_references.md#source-1017)). Qualcomm argues from gate counts that FP8 is worse than INT8 ([1020, van Baalen et al., 2023](29_references.md#source-1020)), and no independent measurement settles it.

Second, the only vendor energy claims bundle hardware generation, precision, interconnect and software. NVIDIA's 25 and 50 times figures state no method, batch, latency target or boundary in the text ([1014, Alvarez et al., 2025](29_references.md#source-1014)) and cannot measure what precision does.

Third, data movement dominates under these figures. A 64-bit HBM2 access costs 250 to 450 pJ at the I/O alone ([1017, Jouppi et al., 2021](29_references.md#source-1017)), so one BF16 weight, a quarter of that word, costs 62.5 to 112.5 pJ to fetch against 0.32 pJ for a BF16 multiply and add: about 195 to 350 times (derived, and mixing an I/O-only DRAM figure with an arithmetic-only one, so indicative only). On that reading, an inference and not a measurement, the energy benefit of a narrower weight at batch 1 follows the bytes, and the benefit of narrower arithmetic is second-order. At large batch the balance moves towards arithmetic (the book's reading). The energy-per-token benefit of precision is therefore an inference from bytes moved plus operation energy. It has to be measured at the wall, the boundary of Chapter 2's ledger, for the model, batch and latency target in question.

## P4: The quality evidence

### The methods and what each reports

Methods differ in what they quantise and what they report, as Table 10.6 shows.

| Method | What is quantised | What it reports | Limit |
|---|---|---|---|
| LLM.int8() ([1061, Dettmers et al., 2022](29_references.md#source-1061)) | 8-bit weights and activations, outlier dimensions kept in 16-bit | No measured loss up to 175B parameters on OPT | OPT only; C4 perplexity and zero-shot tasks; slows models below 6.7B |
| SmoothQuant ([1064, Xiao et al., 2023](29_references.md#source-1064)) | 8-bit weights and activations via per-channel scaling | OPT-175B zero-shot average 66.8 against 66.9 at FP16; up to 1.56 times speedup | Needs INT8 activation kernels; average hides task spread |
| GPTQ ([1062, Frantar et al., 2023](29_references.md#source-1062)) | 3 or 4-bit weights, one-shot, second-order | OPT-175B WikiText-2 perplexity 8.37 at 4-bit against 8.34 at FP16 | Perplexity; weight-only; small models lose clearly |
| AWQ ([1063, Lin et al., 2024](29_references.md#source-1063)) | 4-bit weights, scaling of about 1 per cent salient channels | Llama-2-7B group-128 INT4 perplexity 5.60 against 5.47 | Perplexity; a later study finds a GPTQ variant better on real tasks |
| QLoRA ([1065, Dettmers et al., 2023](29_references.md#source-1065)) | 4-bit frozen base for fine-tuning | 65B model fine-tuned on one 48 GB GPU | Fine-tuning, not inference quality; authors doubt chatbot benchmarks |
| Precision scaling laws ([1067, Kumar et al., 2025](29_references.md#source-1067)) | Fits on 465 or more runs | Post-training loss grows with pretraining tokens | At most 1.7B parameters and 26B tokens; loss only |

*Table 10.6: Quantisation methods in the evidence base. Perplexity is not a task-quality measure.*

Plain 8-bit schemes degrade as OPT models grow: at 13B parameters C4 perplexity is 12.45 at FP32, 19.08 for absmax Int8 and 12.45 for LLM.int8() ([1061, Dettmers et al., 2022](29_references.md#source-1061)). The outlier dimensions are about 0.1 per cent of features, and zeroing them degrades perplexity by 600 to 1,000 per cent, so they cannot be clipped ([1061, Dettmers et al., 2022](29_references.md#source-1061)). "8-bit" is not one quality level: naive per-tensor W8A8 on OPT-175B drops the seven-task average to 35.5 per cent against 66.9 ([1064, Xiao et al., 2023](29_references.md#source-1064)). Across more than 35,000 zero-shot experiments 4-bit was almost universally the best trade between total bits and accuracy, and 3-bit was unstable for the largest Pythia and OPT models ([1066, Dettmers & Zettlemoyer, 2023](29_references.md#source-1066)). For models trained far beyond the compute-optimal token count, post-training degradation becomes non-trivial around 5 bits and dominant below, in a fit the authors call suggestive and not prescriptive ([1067, Kumar et al., 2025](29_references.md#source-1067)).

### The aggregate picture

A study of more than 500,000 evaluations on Llama 3.1 at 8B, 70B and 405B finds FP8 W8A8 effectively lossless, well-tuned INT8 W8A8 losing 1 to 3 per cent per task and 4-bit weight-only competitive with 8-bit ([1068, Kurtic et al., 2025](29_references.md#source-1068)). Average recovery on seven benchmarks is 98.72 to 100.31 per cent of BF16 ([1068, Kurtic et al., 2025](29_references.md#source-1068)). On a harder suite the cells go lower: 96.1 per cent for the 8B model at 4-bit weight-only, and 97.3 and 97.4 per cent for 70B at INT8 and at 4-bit weight-only ([1068, Kurtic et al., 2025](29_references.md#source-1068)). A second study finds W8A8 and 4-bit weight-only near lossless on reasoning models, at about 1 per cent or less, and finds harder tasks losing up to four times more than easier ones ([1069, Liu et al., 2025](29_references.md#source-1069)).

For 4-bit weights and activations the recipe decides. On a 32B reasoning model plain MXFP4 with a 4-bit KV cache lost 11.8 per cent and the best method tried, FlatQuant, 2.9 per cent, with more than 10 per cent on the 1.5B and 7B models ([1069, Liu et al., 2025](29_references.md#source-1069)). The plain MXFP4 setup is the authors' own, not a tuned recipe. NVIDIA reports 1 per cent or less accuracy degradation from FP8 to NVFP4 by post-training quantisation of DeepSeek-R1-0528 on its chosen benchmarks (vendor-reported, one model) ([1014, Alvarez et al., 2025](29_references.md#source-1014)). In pretraining its NVFP4 recipe keeps validation loss within 1 per cent of FP8 in the stable phase, rising to slightly above 1.5 per cent as the learning rate decays, with MMLU-Pro at 62.58 against 62.62 ([1013, NVIDIA et al., 2026](29_references.md#source-1013)). That recipe is not plain FP4. It uses random Hadamard transforms, two-dimensional weight scaling, stochastic rounding and about 16 per cent of linear layers kept in BF16 ([1013, NVIDIA et al., 2026](29_references.md#source-1013)), and coding scores are consistently lower, a code average of 56.67 against 59.52 ([1013, NVIDIA et al., 2026](29_references.md#source-1013)). It is a single run of one 12B model by the format's proposer, and no independent replication was found. "FP4" is therefore not one quality level: it depends on block size, scale format, rounding and which layers stay in higher precision.

### The counter-position: low precision cheats the benchmark

The strongest form of the objection is not that anyone cheats but that the benchmark cannot see the damage, so a quantised model can win a throughput table at a quality nobody checked. The evidence for it is substantial.

- Meta reports that without an upper bound on scaling factors its FP8 Llama 3 405B "occasionally produces corrupted responses even though the benchmark performance is strong", and it checked reward-score distributions over 100,000 responses instead ([1060, Llama Team, 2024](29_references.md#source-1060)).
- Accuracy changes by 0 to 2 per cent while up to 13.6 per cent of individual answers flip between correct and incorrect ([1070, Dutta et al., 2024](29_references.md#source-1070)), and MT-Bench falls 5 per cent for Llama-2-70b under most methods ([1070, Dutta et al., 2024](29_references.md#source-1070)).
- A 1.7 per cent average drop in Japanese on automatic tasks corresponds to a 16.0 per cent drop under human evaluation, and non-Latin-script languages are harmed more on average ([1071, Marchisio et al., 2024](29_references.md#source-1071)).
- Long-input retrieval at 4-bit falls by up to 23 per cent at 128K tokens, and accuracy in other languages can fall up to five times more than in English ([1072, Mekala et al., 2025](29_references.md#source-1072)). Under one 4-bit scheme Qwen-2.5 72B is robust where Llama-3.1 70B loses 32 per cent ([1072, Mekala et al., 2025](29_references.md#source-1072)).
- 3-bit quantisation reduces trustworthiness significantly, a risk invisible in benign task performance ([1073, Hong et al., 2024](29_references.md#source-1073)).
- The audited benchmark is permissive. MLPerf Inference Closed lets submitters quantise to any format by reproducible mathematical methods if the accuracy target is met ([1059, MLCommons, n.d.](29_references.md#source-1059)). Targets are 99 or 99.9 per cent of a reference score on a fixed task metric ([1076, MLCommons, n.d.](29_references.md#source-1076)), per-operation mixed precision and KV-cache quantisation are allowed ([1076, MLCommons, n.d.](29_references.md#source-1076)), at most two submissions are audited each round ([1076, MLCommons, n.d.](29_references.md#source-1076)), and the Open division has no accuracy floor ([1076, MLCommons, n.d.](29_references.md#source-1076)). The gate does not test long context, safety or multilingual behaviour ([1059, MLCommons, n.d.](29_references.md#source-1059)).

The answer is partly a concession. The ledger supports "the average hides where it fails" more than "it cheats". No row reports a submission that gamed a gate. The MLPerf rules are public and require the method to be described ([1076, MLCommons, n.d.](29_references.md#source-1076)), and the chairs state that, given the accuracy requirements, the FP4 gains "did not come at the cost of accuracy loss", which the book reads as meeting the thresholds ([1058, MLCommons, 2026](29_references.md#source-1058)). The failures listed come from what the tests omit: individual answers, languages, long context, hard tasks and open-ended output. Sampled generation also has run-to-run spread, about plus or minus 3 per cent on one MLPerf workload, which is large against a 1 per cent tolerance ([1076, MLCommons, n.d.](29_references.md#source-1076)), and the QLoRA authors call current chatbot benchmarks not trustworthy ([1065, Dettmers et al., 2023](29_references.md#source-1065)). The remedy is a test on the user's own workload at the deployed precision, which the practical guide below sets out.

### Low-precision training in brief

Chapter 13 owns training, and two results bear on this chapter. DeepSeek reports FP8 training with 1 by 128 tile scaling for activations, 128 by 128 block scaling for weights and E4M3 on all tensors, with relative loss error against BF16 below 0.25 per cent on two smaller validation models and not on the final 671B model ([1021, DeepSeek-AI, 2025](29_references.md#source-1021)). It also reports that FP8 accumulation on the H800 retains about 14 bits, with a maximum relative error near 2 per cent at an inner dimension of 4,096, so partial sums are promoted to FP32 every 128 products ([1021, DeepSeek-AI, 2025](29_references.md#source-1021)). NVIDIA's 12B NVFP4 run is the one above, and an academic MXFP4 recipe with stochastic rounding and a random Hadamard transform gave minimal degradation up to 6.7B parameters, its speedup estimated and not measured ([1024, Tseng et al., 2025](29_references.md#source-1024)).

## P5: Structured sparsity is a smaller lever than the datasheet suggests

NVIDIA's Sparse Tensor Cores exploit a 2:4 pattern, at most two non-zeros in each group of four values, and the vendor's engineers state that this gives twice the math throughput of dense units ([1086, Mishra et al., 2021](29_references.md#source-1086)). The "2" is a bound on the matrix instruction by construction, and it enters the datasheet as the with-sparsity column ([1012, NVIDIA, 2020](29_references.md#source-1012)). Other vendors use no common factor: Trainium2's single sparse figure of 2,563 TFLOPS is 1.97 times its FP8 dense value but 3.84 times its BF16 dense value ([1052, AWS, n.d.](29_references.md#source-1052)), and NVIDIA's Rubin pair of 50 and 35 PFLOPS has a ratio of 1.43 ([1027, NVIDIA, n.d.](29_references.md#source-1027)).

Measured gains are lower. The vendor engineers' GEMM measurements on A100 reach nearly 2 times for large matrices and less for small ones ([1086, Mishra et al., 2021](29_references.md#source-1086)), and decode, with its small matrix dimension, gains least (the inference is the book's) ([1086, Mishra et al., 2021](29_references.md#source-1086)). The peer-reviewed Wanda paper measured a 1.24 times end-to-end latency gain for LLaMA-7B at 2:4 on an A6000, which is not a data-centre GPU, and about 1.6 times for linear layers in a CUTLASS simulation ([1089, Sun et al., 2024](29_references.md#source-1089)). A single-author October 2026 preprint on one H100 under vLLM reports, for Llama 3.1 8B with FP8 values and a retrained 2:4 model, 27 per cent higher prefill throughput and about 18 per cent higher decode throughput at batch 1, and 16 per cent at batch 64, while weights fall by 28 per cent in bytes, from 8.5 to 6.1 GiB ([1090, Qin, 2026](29_references.md#source-1090)). With BF16 values the 2:4 path decoded at 115 tokens per second against 136 for dense at batch 1 and was no faster at batch 64 ([1090, Qin, 2026](29_references.md#source-1090)). The preprint concludes that where a lower precision is available, adding 2:4 is the worse step, less accurate and slower, and that quality has to be recovered by retraining ([1090, Qin, 2026](29_references.md#source-1090)). It is graded E5, and its sparse model is a different checkpoint from its baseline.

Quality is the second cost. SparseGPT prunes OPT-175B to 2:4 with a perplexity rise of 0.39 and says accuracy drops are typically higher for 2:4 than for unstructured 50 per cent ([1088, Frantar & Alistarh, 2023](29_references.md#source-1088)). Adoption evidence is thin and relayed. The vLLM project merged a change in March 2026 removing its 2:4 kernels as not widely used ([1091, vLLM maintainers, 2026](29_references.md#source-1091)). The wording is relayed by a fetch tool because the page could not be downloaded directly, and it is a maintainer statement about one engine, not a census of production use. No audited (E1) measurement of 2:4 serving on current data-centre GPUs was found. The sparse column of a datasheet is therefore not a planning figure, and the dense column at the lowest precision the chip supports is the safer basis until a measurement on the actual model says otherwise (the book's conclusion).

## P6: Precision in the record and in law

### What the AI Act says and does not say

The AI Act (Regulation (EU) 2024/1689) does not mention numerical precision. The research for this chapter searched the consolidated text of 27 July 2026 for quantisation terms, bfloat, FP8, INT8 and bit-width and found no hits. The only occurrence of "precision" is inside the definition of a floating-point operation in Article 3(67) ([1092, European Union, 2026](29_references.md#source-1092)). That is the book's reading, and the search is to be repeated against the live text before publication. The Act therefore requires nothing about the format of the hardware or of the served model.

Its hooks are indirect. Article 15(1) requires high-risk AI systems to achieve an appropriate level of accuracy, robustness and cybersecurity and to perform consistently in those respects throughout their lifecycle ([1092, European Union, 2026](29_references.md#source-1092)). Article 15(3) and Article 13(3)(b)(ii) require the levels of accuracy and the relevant metrics to be declared in the instructions for use ([1092, European Union, 2026](29_references.md#source-1092)). Article 13(3)(e) requires those instructions to state the computational and hardware resources needed ([1092, European Union, 2026](29_references.md#source-1092)). Annex IV 1(e) requires the technical documentation to describe the hardware on which the system is intended to run, and points 2(b) and 2(g) cover design trade-offs and the accuracy metrics ([1092, European Union, 2026](29_references.md#source-1092)). Article 15(2) asks the Commission to encourage benchmarks and measurement methods and sets no threshold ([1092, European Union, 2026](29_references.md#source-1092)). For general-purpose AI models, Article 53(1)(a) and Annex XI concern training compute and energy, not serving precision ([1092, European Union, 2026](29_references.md#source-1092)).

Meta's report that the quality of Llama 3 405B "is sensitive to certain types of quantization", with benchmark metrics understating the effect, is the supporting observation ([1060, Llama Team, 2024](29_references.md#source-1060)). It is not a legal source. The inference is the book's own: a quantised model is a different artefact from the one whose accuracy was evaluated. If a deployer or provider changes the serving precision or adds 2:4 sparsity after validation, the declared metrics were measured on something else, the change belongs in the documented design trade-offs, and the metrics need re-measuring at the deployed precision. This is an organisational and architectural implication drawn from Articles 11, 13 and 15 and Annex IV. It is not legal advice, and the Act does not state it.

### Dates and standards, as of 2026-12-04

Regulation (EU) 2026/1744 of 8 July 2026, the Digital Omnibus on AI, entered into force on 27 July 2026 and sets the application of Chapter III Sections 1 to 3, which include Articles 11, 13 and 15, to 2 December 2027 for high-risk systems under Article 6(2) and Annex III and to 2 August 2028 for those under Article 6(1) and Annex I ([1093, European Union, 2026](29_references.md#source-1093)). Those dates are *expected*, on the basis of a decided instrument. Its recital gives the delayed availability of standards, common specifications and guidance as the reason ([1093, European Union, 2026](29_references.md#source-1093)), and it does not amend the wording of Article 15 or Annex IV ([1093, European Union, 2026](29_references.md#source-1093)). Implementing Decision (EU) 2026/2274 of 12 October 2026 published the reference of one harmonised standard, EN 18286:2026, on quality management systems, and none on accuracy or robustness ([1094, European Commission, 2026](29_references.md#source-1094)); that is *observable*. The CEN/CENELEC draft prEN 18229-2:2026 on accuracy and robustness is listed by DIN Media with planned publication in January 2027 ([1095, DIN Media, 2026](29_references.md#source-1095)). It is a draft and a national publisher's listing, and its adoption is *expected* but not decided. Until an accuracy standard exists, the organisation defines the metrics it declares and the test that produced them, and the precision acceptance test below is one way to do that.

### Practical guide: a precision acceptance test

*Purpose.* Establish, before a model is served at a stated precision on stated hardware, that its quality on the organisation's own workload is within a tolerance agreed in advance, and keep the evidence under version control.

*Roles.* The model owner proposes the precision and owns the record. The platform engineer states hardware, driver, runtime and engine. A validation function, separate from the owner where one exists, holds the held-out set and runs the test. The service owner agrees the tolerance. The compliance officer checks that the declared accuracy metrics (Article 15(3)) are those measured.

*Steps.* The defaults are the book's proposals and are to be adapted to the organisation's risk appetite and contracts.

1. **State the reference.** Name the model, the reference precision (normally the one the provider evaluated, often BF16) and the candidate precision per tensor: weights, activations and KV cache, with effective bits per element including scales.
2. **Fix the workload set.** Draw a held-out set from real traffic or representative tasks, kept out of calibration. Default: 1,000 items for the headline score and at least 200 per slice.
3. **Define slices.** At least one per language in production, long-context inputs at the longest context served, the hardest task class, and any task for which the organisation declares an accuracy metric. The studies above concentrate losses in these slices ([1071, Marchisio et al., 2024](29_references.md#source-1071))([1072, Mekala et al., 2025](29_references.md#source-1072))([1069, Liu et al., 2025](29_references.md#source-1069)).
4. **Choose measures.** Report the task score per slice and not only the average, and the flip rate, the share of items whose correctness differs between reference and candidate ([1070, Dutta et al., 2024](29_references.md#source-1070)). Run generation tests at the deployed sampling settings with repeats and report the spread. For free-form output add a distributional check of reward or judge scores ([1060, Llama Team, 2024](29_references.md#source-1060)).
5. **Fix the tolerance in advance.** Write the maximum score delta per slice and the maximum flip rate before running. With 200 items in a slice and a 5 per cent flip rate the standard error is 1.5 points, so a slice of that size cannot resolve differences smaller than about 3 points (derived, binomial); set tolerances accordingly or enlarge the slice.
6. **Run at the deployed configuration.** Use the production hardware, driver, kernels, engine and calibration. A result on another chip or kernel is evidence for that chip or kernel.
7. **Decide and record.** The validation function states pass or fail against the tolerance and the owner signs the record.
8. **Re-test on change.** Re-run on every change of driver, kernel, engine, model version, calibration set, precision or hardware generation, and at least every 6 months (a default).

*Definition of done.* A `precision-record` is in version control with every field filled, the tolerance predates the results, every slice is reported, the validation function has signed, and the ledger entry it supports names the record.

```yaml
precision_record:
  ledger_entry: TKL-NR-1001        # the token-ledger target the record supports
  as_of: 2026-12-04
  owner: model-owner               # roles, not persons
  validator: validation-function   # separate from the owner where one exists
  model:
    name: "<model and version>"
    reference_precision: bf16
  hardware:
    accelerator: "<product and memory size>"
    driver_runtime: "<versions>"
    inference_engine: "<name and version>"
  formats:
    weights:     {format: fp8_e4m3, scale: per_channel, effective_bits: 8.0}
    activations: {format: fp8_e4m3, scale: dynamic_per_token}
    kv_cache:    {format: fp8_e4m3}
    kept_higher: [embeddings, output_head, attention_scores]
    sparsity: none                 # or "2:4" with the kernel named
  calibration:
    data: "<set name and hash>"
    method: "<named method>"
  tests:
    workload_set: {name: "<held-out set>", items: 1000, sha256: "<hash>"}
    slices: [language_primary, language_secondary, long_context_max,
             hard_task_class, declared_accuracy_metric]
    measures: [score_per_slice, flip_rate, score_spread_over_repeats]
    repeats: 3
  tolerance:                       # fixed before the run; values illustrative
    score_delta_max: 0.01
    slice_score_delta_max: 0.03
    flip_rate_max: 0.05
  results_ref: "<path to results in version control>"
  retest_on: [driver, kernel, inference_engine, model, calibration,
              precision, hardware_generation]
  retest_interval_months: 6
  decision: {status: pending, date: null, approved_by: service-owner}
```

*Listing 10.2: The precision-record artefact. Every value in angle brackets is to be filled; the tolerances are illustrative defaults.*

## What this means for the token ledger

This section draws the chapter's conclusion, which the sources above do not state. Chapter 2 defined the token ledger as tokens per second per user, accelerator and rack, joules per token and euro per million tokens, each at a stated model, precision, context and latency. The evidence supports a more exact precision term. Weight, activation and KV-cache formats are three terms, because each acts on a different limit: weights and the KV cache on bytes in W3 Decode, weights and activations on native rate in W2 Prefill. Each carries its effective bits including scales. A sparsity pattern is a further term, with the convention (dense or sparse) of any peak figure. The last term is the quality test run at that precision, stated as a delta against the reference with the slices covered.

The reason is T2. The 5.58-fold MLPerf gain cannot be allocated among precision, hardware and software ([1058, MLCommons, 2026](29_references.md#source-1058)), and two entries at different precisions without a stated quality delta trade an unstated amount of quality for speed. It is also T1. The same chip is a different candidate at BF16, FP8 and NVFP4, and a chip with no native 4-bit rate still gains decode bytes, so a ranking by peak at one precision does not carry to the workload.

### Across the usage modes

The usage modes are the demand side of the hardware (*AI Governance*, Chapter 2). The last column is the book's reading.

| Mode | Dominant work and precision effect | What to ask or test |
|---|---|---|
| **Mode 0 Ambient AI** | Features inside products; the provider chooses the serving precision | Ask the provider for the precision and the quality evidence behind it; the deployer cannot run the test |
| **Mode 1 Conversational assistants** | W2 and W3 at interactive latency; decode-bound at small batch, so weight bytes dominate | Per-language and flip-rate slices; hosted-service precision changes announced or not |
| **Mode 2 Embedded workplace assistants** | Retrieval plus W2 Prefill on long documents | Long-context slice at the longest context served; KV-cache format |
| **Mode 3 Agentic work tools** | Many sequential calls, long context, reasoning tokens | Long-context and hard-task slices, where the 4-bit losses concentrate ([1072, Mekala et al., 2025](29_references.md#source-1072)) |
| **Mode 4 Built AI applications** | The organisation chooses model, engine and precision | The full acceptance test and a `precision-record` per release |
| **Mode 5 Autonomous production agents** | Unattended W2 and W3 at volume | The acceptance test with the tightest flip-rate tolerance and re-test on every change |

*Table 10.7: Precision across the usage modes.*

### Nordvik Region and Hansa Mutual

Both organisations are illustrative and agree with `docs/EXAMPLE_ORGANISATIONS.md`. Figures in the records are illustrative tolerances, not findings, and no prices are stated.

**Nordvik Region** has no data centre of its own and serves a citizen-facing assistant and case-handling assistants (W2 and W3 at interactive latency) from a regional shared-services platform and a public cloud contract, with sovereignty and public procurement as constraints. Demand is modest and mixed, so the platform operator and not Nordvik chooses the accelerator. Nordvik's lever is the record. It asks the operator to state the weight, activation and KV-cache formats for each assistant and runs the acceptance test on a held-out set of its own Swedish-language case text, which stays inside its boundary because health and social-care records are sensitive. No study in the ledger reports a Swedish result, so the language slice is mandatory and not inferred from studies of other languages. A fragment, with its ledger target TKL-NR-1001:

```yaml
precision_record:
  ledger_entry: TKL-NR-1001
  model: {name: "case-handling assistant, supplier model", reference_precision: bf16}
  hardware: {accelerator: "stated by the platform operator", inference_engine: "stated by the operator"}
  formats:
    weights: {format: int4_group128, effective_bits: 4.125}
    activations: {format: bf16}
    kv_cache: {format: fp8_e4m3}
  tests:
    slices: [swedish_case_text, swedish_citizen_questions, long_context_32k]
    measures: [score_per_slice, flip_rate]
  tolerance: {slice_score_delta_max: 0.03, flip_rate_max: 0.05}
  retest_on: [operator_engine_change, model_version, kv_cache_format]
  decision: {status: pending, approved_by: service-owner}
```

**Hansa Mutual** runs claims and underwriting assistants (W2 and W3 at volume) on a commercial cloud inside the Union and a fixed-size inference estate for regulated workloads in German colocation. Its constraints are DORA third-party risk, the AI Act obligations of Chapter 22 and cost per claim handled. Its model validation function is organisationally separate from engineers and runs the test. The trigger is concrete: a supplier proposes moving the colocation estate from FP8 to NVFP4 on a newer accelerator to raise tokens per second. Hansa treats that as a new artefact and writes into its supplier terms a duty to give notice of any change of format, engine or kernel, which is where third-party risk meets this chapter, and runs the German-language and long-context slices before accepting the change. The record is pending until the validation function reports. A fragment, with its ledger target TKL-HM-1001:

```yaml
precision_record:
  ledger_entry: TKL-HM-1001
  model: {name: "claims-handling assistant", reference_precision: fp8_e4m3}
  hardware: {accelerator: "newer accelerator proposed by supplier", inference_engine: "stated by supplier"}
  formats:
    weights: {format: nvfp4, effective_bits: 4.5}
    activations: {format: nvfp4}
    kv_cache: {format: fp8_e4m3}
  tests:
    slices: [german_claims_text, german_policy_questions, long_context_max, declared_accuracy_metric]
    measures: [score_per_slice, flip_rate, score_spread_over_repeats]
  tolerance: {slice_score_delta_max: 0.02, flip_rate_max: 0.03}
  decision: {status: pending, approved_by: head-of-model-validation}
```

## Summary

The chapter tested T2 and T1 and bore on T0. T2, that the token ledger is the unit and precision a stated term of every entry, is supported. A chip's native formats and rates are fixed in silicon and differ by chip: FP8 runs at twice BF16 on the H100, Blackwell, the MI355X and Ironwood, at BF16 speed in the TPU v5p and v6e tables and on Gaudi 3, and Trainium3 converts MXFP4 to MXFP8. Datasheet peaks across generations mix dense and sparse conventions, and the audited MLPerf gain of 5.58 times cannot be allocated between precision, hardware and software.

T1, that fit beats rank, is supported with a qualification. In W3 Decode at small batch the ceiling follows bytes: for Llama 3.1 70B on one H100, FP8 weights give 47.9 tokens per second per stream and a software-dequantised 4-bit format 92.8, with no native 4-bit rate. In W2 Prefill the native rate matters. The ceiling overstates what an engine delivers, 54 per cent in the one measurement found, and at 131,072 tokens the KV cache outgrows 4-bit weights. The energy benefit of lower precision stays open, because no independent figure exists for FP8 or FP4 and vendor claims bundle several causes. T0 is touched and not tested here, and Chapters 9 and 15 carry that case.

The quality evidence is graded. 8-bit weights and activations are near lossless in most tested settings, 4-bit weight-only is usually a small loss, and 4-bit weights and activations depend on the recipe, from an 11.8 per cent loss for plain MXFP4 on one reasoning model to about 1 per cent in NVIDIA's own, vendor-reported recipe. The counter-position that low precision cheats the benchmark is weakened and not refuted: the evidence supports "the average hides where it fails" in individual answers, languages, long context and hard tasks. Structured sparsity is weakened as a lever, since the E2 evidence is a 1.24-fold latency gain on a non-data-centre GPU and no E1 measurement was found. The AI Act does not mention precision, and a quantised model is a different artefact from the evaluated one, an inference that is the book's. Its accuracy provisions are *expected* to apply from 2 December 2027 and 2 August 2028 under Regulation (EU) 2026/1744, and the accuracy standard is a draft.

The consequence for the ledger is that every entry states weight, activation and KV-cache formats, the sparsity convention and the quality test run at that precision, kept as a `precision-record` in version control. Chapter 11 turns from the chip and its memory to the fabric that joins chips.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **IEEE (2019).** *IEEE 754-2019: IEEE Standard for Floating-Point Arithmetic.* IEEE Standards Association (standard page; the standard text is paywalled and was not opened). ([1001, IEEE, 2019](29_references.md#source-1001))
3. **IEEE (n.d.).** *IEEE P3109: IEEE Draft Standard for Arithmetic Formats for Machine Learning.* IEEE Standards Association (project page). ([1002, IEEE, n.d.](29_references.md#source-1002))
4. **IEEE P3109 WG (2026).** *IEEE Working Group P3109 Interim Report on Binary Floating-point Formats for Machine Learning, version 4.0 (26 June 2026, draft document).* IEEE P3109 Working Group (copy hosted by the University of Pisa). ([1003, IEEE P3109 WG, 2026](29_references.md#source-1003))
5. **Lemieux & Overton (2026).** *The Rise of Low Precision Floating Point.* arXiv:2611.00301 (v2, 9 November 2026; preprint). ([1004, Lemieux & Overton, 2026](29_references.md#source-1004))
6. **OCP (2026).** *OCP MicroXcaling (MX) Specification, Version 1.1 (9 October 2026; version 1.0, September 2023, was titled OCP Microscaling Formats (MX) Specification).* Open Compute Project Foundation. ([1005, OCP, 2026](29_references.md#source-1005))
7. **OCP (2026).** *OCP 8-bit Floating Point Specification (OFP8), Revision 1.1 (dated 29 January 2026, effective 22 June 2026).* Open Compute Project Foundation. ([1007, OCP, 2026](29_references.md#source-1007))
8. **Micikevicius et al. (2022).** *FP8 Formats for Deep Learning.* arXiv:2209.05433 (v2, 29 September 2022; preprint, no peer-reviewed venue listed). ([1008, Micikevicius et al., 2022](29_references.md#source-1008))
9. **Kalamkar et al. (2019).** *A Study of BFLOAT16 for Deep Learning Training.* arXiv:1905.12322 (v3, 13 June 2019; preprint marked "Under review"). ([1009, Kalamkar et al., 2019](29_references.md#source-1009))
10. **Wang & Kanwar (2019).** *BFloat16: The secret to high performance on Cloud TPUs.* Google Cloud Blog, 23 August 2019. ([1011, Wang & Kanwar, 2019](29_references.md#source-1011))
11. **NVIDIA (2020).** *NVIDIA A100 Tensor Core GPU Architecture: Unprecedented Acceleration at Every Scale (white paper, V1.0).* NVIDIA Corporation. ([1012, NVIDIA, 2020](29_references.md#source-1012))
12. **NVIDIA et al. (2026).** *Pretraining Large Language Models with NVFP4.* arXiv:2509.25149 (v2, 4 March 2026; vendor technical report, preprint). ([1013, NVIDIA et al., 2026](29_references.md#source-1013))
13. **Alvarez et al. (2025).** *Introducing NVFP4 for Efficient and Accurate Low-Precision Inference.* NVIDIA Technical Blog, 24 June 2025. ([1014, Alvarez et al., 2025](29_references.md#source-1014))
14. **Horowitz (2014).** *1.1 Computing's energy problem (and what we can do about it).* 2014 IEEE International Solid-State Circuits Conference Digest of Technical Papers, pp. 10 to 14, doi:10.1109/ISSCC.2014.6757323 (copy of the digest pages read; see open issues). ([1016, Horowitz, 2014](29_references.md#source-1016))
15. **Jouppi et al. (2021).** *Ten Lessons From Three Generations Shaped Google's TPUv4i.* 2021 ACM/IEEE 48th Annual International Symposium on Computer Architecture (ISCA), doi:10.1109/ISCA52012.2021.00010. ([1017, Jouppi et al., 2021](29_references.md#source-1017))
16. **Dally et al. (2020).** *Domain-Specific Hardware Accelerators.* Communications of the ACM 63(7), pp. 48 to 57, doi:10.1145/3361682. ([1018, Dally et al., 2020](29_references.md#source-1018))
17. **Sze et al. (2017).** *Efficient Processing of Deep Neural Networks: A Tutorial and Survey.* Proceedings of the IEEE 105(12), pp. 2295 to 2329 (venue confirmed through Crossref, doi:10.1109/JPROC.2017.2761740); arXiv:1703.09039 read. ([1019, Sze et al., 2017](29_references.md#source-1019))
18. **van Baalen et al. (2023).** *FP8 versus INT8 for efficient deep learning inference.* Qualcomm AI Research, arXiv:2303.17951 (v2, 15 June 2023; white paper, preprint). ([1020, van Baalen et al., 2023](29_references.md#source-1020))
19. **DeepSeek-AI (2025).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437 (v2, 18 February 2025; technical report of the model's builder, preprint). ([1021, DeepSeek-AI, 2025](29_references.md#source-1021))
20. **Lin et al. (2024).** *AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration.* Proceedings of the 7th MLSys Conference (MLSys 2024, Best Paper Award); arXiv:2306.00978 (v6) read. ([1022, Lin et al., 2024](29_references.md#source-1022))
21. **Tseng et al. (2025).** *Training LLMs with MXFP4.* Proceedings of the 28th International Conference on Artificial Intelligence and Statistics (AISTATS 2025), PMLR 258, pp. 1630 to 1638; arXiv:2502.20586 (v3) read. ([1024, Tseng et al., 2025](29_references.md#source-1024))
22. **NVIDIA (n.d.).** *NVIDIA H100 Tensor Core GPU (product page, specification table).* NVIDIA Corporation. ([1026, NVIDIA, n.d.](29_references.md#source-1026))
23. **NVIDIA (n.d.).** *NVIDIA HGX Platform (product page, specification table).* NVIDIA Corporation. ([1027, NVIDIA, n.d.](29_references.md#source-1027))
24. **AWS (n.d.).** *Trainium3 Architecture Guide for NKI.* AWS Neuron documentation (latest). ([1029, AWS, n.d.](29_references.md#source-1029))
25. **AWS (n.d.).** *NeuronCore-v4 (Trainium3 hardware description, Neuron documentation v2.28.0).* AWS Neuron documentation. ([1030, AWS, n.d.](29_references.md#source-1030))
26. **NVIDIA (2018).** *NVIDIA Tesla V100 GPU accelerator (datasheet).* NVIDIA. ([1031, NVIDIA, 2018](29_references.md#source-1031))
27. **NVIDIA (2020).** *NVIDIA A100 Tensor Core GPU datasheet (A100 80GB update).* NVIDIA. ([1032, NVIDIA, 2020](29_references.md#source-1032))
28. **NVIDIA (2022).** *NVIDIA Hopper in Full Production (20 September 2022).* NVIDIA Newsroom. ([1034, NVIDIA, 2022](29_references.md#source-1034))
29. **NVIDIA (n.d.).** *NVIDIA H200 GPU (product page and specification table).* NVIDIA. ([1036, NVIDIA, n.d.](29_references.md#source-1036))
30. **NVIDIA (2025).** *NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025 (26 February 2025).* NVIDIA Newsroom. ([1037, NVIDIA, 2025](29_references.md#source-1037))
31. **NVIDIA (n.d.).** *NVIDIA GB300 NVL72 (product page and specification table).* NVIDIA. ([1040, NVIDIA, n.d.](29_references.md#source-1040))
32. **NVIDIA (n.d.).** *NVIDIA Vera Rubin NVL72 (product page and specification table).* NVIDIA. ([1041, NVIDIA, n.d.](29_references.md#source-1041))
33. **NVIDIA (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027 (17 November 2026).* NVIDIA Newsroom. ([1042, NVIDIA, 2026](29_references.md#source-1042))
34. **AMD (2025).** *AMD Instinct MI355X GPU (datasheet).* AMD. ([1046, AMD, 2025](29_references.md#source-1046))
35. **AMD (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025 (12 June 2025).* AMD Newsroom. ([1047, AMD, 2025](29_references.md#source-1047))
36. **AMD (2026).** *AMD Instinct MI400 Series and AMD Helios rackscale solution (product page).* AMD. ([1048, AMD, 2026](29_references.md#source-1048))
37. **Google Cloud (n.d.).** *TPU7x (Ironwood) (Cloud TPU documentation, including the comparison table with TPU v5p and v6e).* Google Cloud. ([1049, Google Cloud, n.d.](29_references.md#source-1049))
38. **Google Cloud (n.d.).** *Cloud TPU release notes.* Google Cloud. ([1050, Google Cloud, n.d.](29_references.md#source-1050))
39. **Google (2025).** *Ironwood: The first Google TPU for the age of inference (9 April 2025).* Google Blog. ([1051, Google, 2025](29_references.md#source-1051))
40. **AWS (n.d.).** *Trainium2 Architecture (AWS Neuron documentation).* Amazon Web Services. ([1052, AWS, n.d.](29_references.md#source-1052))
41. **AWS (n.d.).** *Trainium3 Architecture (AWS Neuron documentation).* Amazon Web Services. ([1053, AWS, n.d.](29_references.md#source-1053))
42. **AWS (n.d.).** *Neuron Data-Types (AWS Neuron documentation).* Amazon Web Services. ([1054, AWS, n.d.](29_references.md#source-1054))
43. **Intel (2025).** *Intel Gaudi 3 AI Accelerator White Paper.* Intel. ([1055, Intel, 2025](29_references.md#source-1055))
44. **MLCommons (2026).** *Where the Industry Is Investing: A Look at MLPerf Inference v6.1 (17 September 2026).* MLCommons. ([1058, MLCommons, 2026](29_references.md#source-1058))
45. **MLCommons (n.d.).** *MLPerf Inference Rules (inference_policies, inference_rules.adoc, master branch).* MLCommons, GitHub. ([1059, MLCommons, n.d.](29_references.md#source-1059))
46. **Llama Team (2024).** *The Llama 3 Herd of Models (arXiv:2407.21783v3, 23 November 2024; preprint).* arXiv. ([1060, Llama Team, 2024](29_references.md#source-1060))
47. **Dettmers et al. (2022).** *LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale.* Advances in Neural Information Processing Systems 35 (NeurIPS 2022; the conference listing uses the title "GPT3.int8()"). ([1061, Dettmers et al., 2022](29_references.md#source-1061))
48. **Frantar et al. (2023).** *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers.* International Conference on Learning Representations (ICLR 2023). ([1062, Frantar et al., 2023](29_references.md#source-1062))
49. **Lin et al. (2024).** *AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration.* Proceedings of Machine Learning and Systems 6 (MLSys 2024). ([1063, Lin et al., 2024](29_references.md#source-1063))
50. **Xiao et al. (2023).** *SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models.* Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202. ([1064, Xiao et al., 2023](29_references.md#source-1064))
51. **Dettmers et al. (2023).** *QLoRA: Efficient Finetuning of Quantized LLMs.* Advances in Neural Information Processing Systems 36 (NeurIPS 2023). ([1065, Dettmers et al., 2023](29_references.md#source-1065))
52. **Dettmers & Zettlemoyer (2023).** *The case for 4-bit precision: k-bit Inference Scaling Laws.* Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202, pp. 7750-7774. ([1066, Dettmers & Zettlemoyer, 2023](29_references.md#source-1066))
53. **Kumar et al. (2025).** *Scaling Laws for Precision.* International Conference on Learning Representations (ICLR 2025, oral). ([1067, Kumar et al., 2025](29_references.md#source-1067))
54. **Kurtic et al. (2025).** *"Give Me BF16 or Give Me Death"? Accuracy-Performance Trade-Offs in LLM Quantization.* Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025), Volume 1: Long Papers, pp. 26872-26886. ([1068, Kurtic et al., 2025](29_references.md#source-1068))
55. **Liu et al. (2025).** *Quantization Hurts Reasoning? An Empirical Study on Quantized Reasoning Models.* Conference on Language Modeling (COLM 2025). ([1069, Liu et al., 2025](29_references.md#source-1069))
56. **Dutta et al. (2024).** *Accuracy is Not All You Need.* Advances in Neural Information Processing Systems 37 (NeurIPS 2024). ([1070, Dutta et al., 2024](29_references.md#source-1070))
57. **Marchisio et al. (2024).** *How Does Quantization Affect Multilingual LLMs?* Findings of the Association for Computational Linguistics: EMNLP 2024, pp. 15928-15947. ([1071, Marchisio et al., 2024](29_references.md#source-1071))
58. **Mekala et al. (2025).** *Does quantization affect models' performance on long-context tasks?* Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025), pp. 9422-9470. ([1072, Mekala et al., 2025](29_references.md#source-1072))
59. **Hong et al. (2024).** *Decoding Compressed Trust: Scrutinizing the Trustworthiness of Efficient LLMs Under Compression.* Proceedings of the 41st International Conference on Machine Learning (ICML 2024), PMLR 235, pp. 18611-18633. ([1073, Hong et al., 2024](29_references.md#source-1073))
60. **MLCommons (n.d.).** *MLPerf Inference Rules.* MLCommons inference_policies repository, master branch (document carries no version number; it refers to MLPerf 6.1 submissions). ([1076, MLCommons, n.d.](29_references.md#source-1076))
61. **Williams et al. (2008).** *Roofline: An Insightful Visual Performance Model for Floating-Point Programs and Multicore Architectures.* UC Berkeley EECS Technical Report UCB/EECS-2008-134. ([1080, Williams et al., 2008](29_references.md#source-1080))
62. **Pope et al. (2023).** *Efficiently Scaling Transformer Inference.* Proceedings of Machine Learning and Systems 5 (MLSys 2023). ([1081, Pope et al., 2023](29_references.md#source-1081))
63. **Mishra et al. (2021).** *Accelerating Sparse Deep Neural Networks.* arXiv:2104.08378 [cs.LG], v1, 16 April 2021 (NVIDIA; preprint). ([1086, Mishra et al., 2021](29_references.md#source-1086))
64. **Frantar & Alistarh (2023).** *SparseGPT: Massive language models can be accurately pruned in one-shot.* Proceedings of the 40th International Conference on Machine Learning, PMLR 202, pp. 10323-10337. ([1088, Frantar & Alistarh, 2023](29_references.md#source-1088))
65. **Sun et al. (2024).** *A simple and effective pruning approach for large language models.* International Conference on Learning Representations (ICLR 2024); arXiv:2306.11695. ([1089, Sun et al., 2024](29_references.md#source-1089))
66. **Qin (2026).** *Is 2:4 Sparsity Still Worth It? Semi-Structured Sparsity versus Quantization in LLM Inference.* arXiv:2610.28947v1 [cs.LG], 20 October 2026 (preprint, not peer reviewed). ([1090, Qin, 2026](29_references.md#source-1090))
67. **vLLM maintainers (2026).** *[Sparse24] [Deprecation] Remove Sparse24 CT integration and kernels* (pull request 36799). vLLM project, GitHub. ([1091, vLLM maintainers, 2026](29_references.md#source-1091))
68. **European Union (2026).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated text of 27.07.2026* (CELEX 02024R1689-20260727). Publications Office of the European Union. ([1092, European Union, 2026](29_references.md#source-1092))
69. **European Union (2026).** *Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI).* Official Journal of the European Union, L, 24.7.2026. ([1093, European Union, 2026](29_references.md#source-1093))
70. **European Commission (2026).** *Commission Implementing Decision (EU) 2026/2274 of 12 October 2026 on the harmonised standards for high-risk AI systems drafted in support of Regulation (EU) 2024/1689.* Official Journal of the European Union, L, 14.10.2026. ([1094, European Commission, 2026](29_references.md#source-1094))
71. **DIN Media (2026).** *AI trustworthiness framework - Part 2: Accuracy and robustness; English version prEN 18229-2:2026* (draft standard DIN EN 18229-2:2027-01, CEN/CENELEC JTC 21). DIN Media GmbH. ([1095, DIN Media, 2026](29_references.md#source-1095))
72. **Kwon et al. (2023).** *Efficient memory management for large language model serving with PagedAttention.* Proceedings of the 29th ACM Symposium on Operating Systems Principles (SOSP '23); arXiv:2309.06180. ([1097, Kwon et al., 2023](29_references.md#source-1097))
73. **NVIDIA (n.d.).** *NVIDIA DGX B200* (product page with specification table). NVIDIA Corporation. ([1099, NVIDIA, n.d.](29_references.md#source-1099))
