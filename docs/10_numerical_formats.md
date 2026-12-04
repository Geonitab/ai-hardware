# Numerical formats, quantisation and sparsity {#numerical-formats-quantisation-and-sparsity}

Every number an accelerator multiplies has a format, and the formats a chip handles quickly are fixed in silicon before software chooses among them. This chapter concerns **L1 Silicon** and **L2 Memory**: which formats each accelerator's matrix units support natively and at what rate, and what the choice does to bytes moved, energy spent and the quality of the output. It bears on **W2 Prefill** and **W3 Decode** and on the precision term of the token ledger (Chapter 2). It tests T2 (the token ledger is the unit, so precision is a stated term of every entry) and T1 (fit beats rank; the premise, that a chip's standing depends on the precision it runs at, is supported and the rank claim is open), and bears on T0 only in that rates and bytes change together, which it does not test. Low-precision training (**W1 Train**) belongs to Chapter 13; quantisation-aware training is not treated, because no source on it was read, and neither are accumulator widths. Evidence grades E1 to E5 are those of Chapter 2, statements about the future carry the labels *observable*, *expected* or *speculation* of *AI Governance*, Chapter 22 ([2, Nordqvist, 2026](29_references.md#source-2)), and facts are as of 2026-12-04.

*Research question: How far does the numerical format of weights, activations and the KV cache change the tokens a chip produces, the energy they cost and the quality they carry, and what must a token-ledger entry state so that entries at different precisions can be compared?*

*Answer in brief: Precision acts on the ledger through the bytes read in W3 Decode, reported here from one 8B model on one H100 (E5): FP8 was 1.46 times BF16 at batch 1 and 1.33 times at batch 64, where that preprint's weight bytes differ by 1.76. The native-rate effect in W2 Prefill is a datasheet property that the chapter did not measure, and rates differ by chip: doubling is a rule of some chips, not a law. No independent energy figure per operation for FP8, FP6 or FP4 was found in the sources read. Quality loss is small at 8 bits (within about 3 per cent per task) and usually small at 4-bit weight-only, within one model family under tuned recipes, but averages hide where models fail, and 4-bit weights and activations depend on the recipe, the best one tried losing more than 10 points on two of four model sizes. Structured sparsity realised less than its datasheet factor of two in most kernel measurements and in the prefill measurement found, the exception being INT8 on the H100; decode gains do not test it. A ledger entry must state the weight, activation and KV-cache formats and the quality test run at that precision.*

![The route from workload and quality tolerance to a ledger entry for a precision choice, with the evidence each step needs.](images/diagram_10_numerical_formats.png)

*Figure 10.1: The route from a workload to a ledger entry for one precision choice. Each step names its evidence: a datasheet rate (E3, a peak), derived bytes, speed measured on the organisation's own engine, and a quality test on its own workload. A format that fails the test returns to the candidate step. The order is by type of evidence, not by cost; a format without a native rate still acts through bytes.*

## Seven propositions


1. **P1, precision is a hardware feature.** Native formats and rates relative to BF16 differ by chip; doubling is a rule of some chips, with exceptions below and above two, and headline peaks across generations are not like with like.
2. **P2, in decode, precision pays through bytes, less than the byte ratio at batch.** The batch-1 ceiling is a ceiling, not a prediction; for one 8B model (E5) the measured FP8 gain over BF16 is 1.46 times at batch 1 and 1.33 at batch 64, against a weight-byte ratio of 1.76 in the same preprint.
3. **P3, the energy evidence stops short of the usual claim.** The sources read give energy per operation for INT8, INT32, FP16, BF16 and FP32 only; none was found for FP8, FP6 or FP4.
4. **P4, the quality evidence is graded.** Within the families tested, 8-bit loses little (within about 3 per cent per task), 4-bit weight-only a small amount, and 4-bit weights and activations depend on the recipe; the average hides where a model fails.
5. **P5, structured sparsity realised less than its datasheet factor.** Kernel gains of 1.3 to 1.7 times at the FP8 and NVFP4 floors and a prefill gain of 27 per cent sit below two, the INT8 kernel on the H100 at 2.39 being the exception; decode gains are not a test of it, because decode is bound by bytes.
6. **P6, law reaches precision only indirectly.** The AI Act has no requirement expressed in terms of numerical format and does not say whether a precision change is a substantial modification.
7. **P7, the ledger must carry precision and quality.** This is the chapter's own conclusion, drawn in the closing section and the Summary.

## The formats

### Bit layouts

A floating-point format divides its bits into a sign, an exponent that sets the range and a mantissa that sets the resolution, written sign.exponent.mantissa. FP32 is 1.8.23, FP16 is 1.5.10 and BF16 is 1.8.7 ([1009, Kalamkar et al., 2019](29_references.md#source-1009)).

FP8 has two encodings: E4M3 (1.4.3, maximum normal value 448) and E5M2 (1.5.2, maximum 57,344) ([1007, OCP, 2026](29_references.md#source-1007)). Their proposers recommend E4M3 for weights and activations and E5M2 for gradients, and report that casting to FP8 without a scaling factor "resulted in a significant accuracy loss" in a post-training quantisation experiment ([1008, Micikevicius et al., 2022](29_references.md#source-1008)), so a scaling rule is part of the format's practical definition. OCP MX defines FP6 as E2M3 or E3M2 and FP4 as E2M1 ([1005, OCP, 2026](29_references.md#source-1005)), which represents only eight magnitudes up to 6 ([1013, NVIDIA et al., 2026](29_references.md#source-1013)), so nearly all of its range comes from a shared scale.

### Block scaling and the true size of a four-bit weight

A block-scaled format stores one scale per block of elements. In OCP MX the block has 32 elements and the scale is UE8M0, an unsigned 8-bit power of two ([1005, OCP, 2026](29_references.md#source-1005)). NVIDIA's NVFP4 is different: E2M1 elements in blocks of 16, an E4M3 scale per block and one FP32 scale per tensor, and OCP MX does not define it ([1013, NVIDIA et al., 2026](29_references.md#source-1013)).

The scales cost storage: d + 0.25 bits per element for an MX format with element width d ([1005, OCP, 2026](29_references.md#source-1005)), and 4 + 8/16 = 4.5 bits for NVFP4 ([1013, NVIDIA et al., 2026](29_references.md#source-1013)). A "4-bit" weight therefore occupies 4.25 bits in MXFP4 and 4.5 in NVFP4, 6.25 and 12.5 per cent more than the name suggests, and NVIDIA's footprint ratios of about 3.5 times against FP16 and 1.8 times against FP8 agree with 16/4.5 = 3.6 and 8/4.5 = 1.8 ([1014, Alvarez et al., 2025](29_references.md#source-1014)).

### Standards and their status

OCP MX version 1.1 of 9 October 2026 renamed the scale from E8M0 to UE8M0 ([1005, OCP, 2026](29_references.md#source-1005)), and the OCP 8-bit floating point specification, revision 1.1, is effective 22 June 2026 ([1007, OCP, 2026](29_references.md#source-1007)); neither comes from a standards body (the book's classification). IEEE P3109, a parameterised family of binary formats for machine learning, is a draft with no published standard on 2026-12-04 ([1002, IEEE, n.d.](29_references.md#source-1002)); two working-group members expect the format names to be standardised in 2027 ([1004, Lemieux & Overton, 2026](29_references.md#source-1004)), which is *expected*, on an author statement and not an IEEE schedule.

| Format | Bits stored | Layout (s.e.m) | Scale | Defined by | Status on 2026-12-04 |
|---|---|---|---|---|---|
| FP32 | 32 | 1.8.23 | none | IEEE 754 | Active standard ([1001, IEEE, 2019](29_references.md#source-1001)) |
| TF32 | 19 | 1.8.10 | none | NVIDIA | Vendor format ([1012, NVIDIA, 2020](29_references.md#source-1012)) |
| FP16 | 16 | 1.5.10 | none (loss scaling in training) | IEEE 754 | Active standard ([1001, IEEE, 2019](29_references.md#source-1001)) |
| BF16 | 16 | 1.8.7 | none | Google Brain, in wide use | Conceived at Google Brain ([1011, Wang & Kanwar, 2019](29_references.md#source-1011)) |
| FP8 E4M3, E5M2 | 8 | 1.4.3, 1.5.2 | per tensor, or finer in software | OCP OFP8 | Revision 1.1, effective 2026-06-22 ([1007, OCP, 2026](29_references.md#source-1007)) |
| MXFP8, MXINT8 | 8.25 | element 8 bits | 32 elements, UE8M0 | OCP MX | Version 1.1, 2026-10-09 ([1005, OCP, 2026](29_references.md#source-1005)) |
| MXFP6 | 6.25 | 1.3.2 or 1.2.3 | 32 elements, UE8M0 | OCP MX | As above ([1005, OCP, 2026](29_references.md#source-1005)) |
| MXFP4 | 4.25 | 1.2.1 | 32 elements, UE8M0 | OCP MX | As above ([1005, OCP, 2026](29_references.md#source-1005)) |
| NVFP4 | 4.5 | 1.2.1 | 16 elements, E4M3, plus FP32 per tensor | NVIDIA | Not in OCP MX ([1013, NVIDIA et al., 2026](29_references.md#source-1013)) |
| INT4, group-wise | about 4.1 | integer codes | per group of weights, 128 in the AWQ and GPTQ tests | method authors | Software convention ([1063, Lin et al., 2024](29_references.md#source-1063)) |
| P3109 family | parameterised | parameterised | by format | IEEE working group | Draft, approval *expected* 2027 ([1002, IEEE, n.d.](29_references.md#source-1002))([1004, Lemieux & Overton, 2026](29_references.md#source-1004)) |

*Table 10.1: The formats of the chapter. Bits stored include the scale for block-scaled formats (derived). The INT4 figure assumes one 16-bit scale per group of 128 weights and no zero-point or other metadata, an assumption of the book, so 4.125 is a lower bound.*

## P1: Precision is a hardware feature

A format is fast only if the matrix unit consumes it directly. Table 10.2 sets out what each chip's documentation lists below BF16, the rate relative to BF16 and the sparsity convention. Chapters 4 to 6 hold the per-chip tables and availability dates.

| Chip | Formats below BF16 in the source | FP8 : BF16 | 4-bit : FP8 | Convention in the source |
|---|---|---|---|---|
| NVIDIA A100 | TF32 ([1012, NVIDIA, 2020](29_references.md#source-1012)), INT8, INT4; no FP8 ([1032, NVIDIA, 2020](29_references.md#source-1032)) | n/a (INT8 is 2.0) | n/a | Dense and sparse printed side by side |
| NVIDIA H100 | FP8, INT8; no INT4 row ([1026, NVIDIA, n.d.](29_references.md#source-1026)) | 2.0 | n/a | Only with-sparsity values printed; dense derived as half |
| NVIDIA H200 (page marked preliminary) | As H100 ([1036, NVIDIA, n.d.](29_references.md#source-1036)) | 2.0 | n/a | As H100 |
| NVIDIA B200 | FP8, FP6, FP4, INT8 ([1027, NVIDIA, n.d.](29_references.md#source-1027)) | 2.0 | 2.0 | Rows sparse; "dense is one-half" |
| NVIDIA B300, GB300 | As B200; INT8 and FP64 cut ([1027, NVIDIA, n.d.](29_references.md#source-1027)) | 2.0 | 3.0 | FP4 row carries a dense value |
| NVIDIA Vera Rubin NVL72 | NVFP4, FP8/FP6 ([1041, NVIDIA, n.d.](29_references.md#source-1041)); INT8 on the HGX NVL8 page ([1027, NVIDIA, n.d.](29_references.md#source-1027)) | not comparable: the FP8 row is a training row | 2.0 (both training rows) | NVFP4 inference row "sparse specification"; training rows dense |
| AMD MI355X | MXFP8, MXFP6, MXFP4 ([1046, AMD, 2025](29_references.md#source-1046)) | 2.0 | 2.0 | Dense and sparse columns; MX formats have none |
| Google TPU v5p | "FP8" listed, emulated ([1051, Google, 2025](29_references.md#source-1051)) | emulated (1.0 as listed) | none | Not stated |
| Google TPU v6e | "FP8" row equals the BF16 row ([1049, Google Cloud, n.d.](29_references.md#source-1049)) | not stated whether native (1.0 as listed) | none | Not stated |
| Google TPU7x Ironwood | FP8, native ([1051, Google, 2025](29_references.md#source-1051)) | 2.0 | none listed | Not stated |
| AWS Trainium2 | cFP8 ([1054, AWS, n.d.](29_references.md#source-1054)) | 1.95 | none | One "sparse" figure for four formats ([1052, AWS, n.d.](29_references.md#source-1052)) |
| AWS Trainium3 | MXFP8, MXFP4 ([1030, AWS, n.d.](29_references.md#source-1030)) | 3.75 per chip ([1053, AWS, n.d.](29_references.md#source-1053)); AWS states 4 per NeuronCore ([1029, AWS, n.d.](29_references.md#source-1029)) | 1.0 | One "sparse" figure for three formats, equal to the MX rate ([1053, AWS, n.d.](29_references.md#source-1053)) |
| Intel Gaudi 3 | FP8 E4M3, E5M2 ([1055, Intel, 2025](29_references.md#source-1055)) | 1.0 (Gaudi 2: 2.0) | none | Not stated |

*Table 10.2: Precision support and rate ratios by chip, per chip, peak specification (E3, vendor documentation), as of 2026-12-04. NVIDIA marks its H200 table "Preliminary specifications". Ratios are the book's arithmetic on the cited tables, except the Trainium3 per-NeuronCore ratio, which AWS states. Rubin and B300 ratios use the rows of the product pages, and the input figures are listed in Appendix A.*

Three observations follow from the table.

The doubling rule is a property of particular chips. FP8 runs at twice the BF16 rate on the H100, Blackwell, the MI355X and Ironwood, and at 1.95 times on Trainium2. The exceptions run three ways. Below two, Gaudi 3 lists FP8 at the BF16 rate, whereas its predecessor ran it at twice ([1055, Intel, 2025](29_references.md#source-1055)), and Trainium3 gains nothing from 4-bit, which is converted to MXFP8 before the Tensor Engine computes, ([1030, AWS, n.d.](29_references.md#source-1030)); the book infers that 4-bit then saves storage and bandwidth but not arithmetic, though AWS's other page words it as one dequantising instruction at the same 4 times rate for either format ([1029, AWS, n.d.](29_references.md#source-1029)). Above two, Trainium3 lists MXFP8 at 3.75 times BF16 per chip, the largest departure in the table; its 2,517 TFLOPS equals the page's "sparse" BF16 figure, and the page does not say whether the 3.75 mixes sparsity conventions ([1053, AWS, n.d.](29_references.md#source-1053)); the per-NeuronCore rates of 79 and 315 on the other page give eight cores 632 for BF16, not 671, so the ratio may be a discrepancy between two AWS pages ([1029, AWS, n.d.](29_references.md#source-1029)). Google states that FP8 is emulated on v4 and v5p and native on Ironwood ([1051, Google, 2025](29_references.md#source-1051)), so the TPU v5p has no native FP8; the v6e table lists FP8 at the BF16 rate without saying whether it is emulated. AMD rates MXFP6 and MXFP4 equally on the MI355X ([1046, AMD, 2025](29_references.md#source-1046)), whereas NVIDIA runs 6-bit formats at the FP8 rate ([1013, NVIDIA et al., 2026](29_references.md#source-1013)).

A generation can also reallocate silicon. The A100 lists an INT4 matrix rate at twice INT8 ([1032, NVIDIA, 2020](29_references.md#source-1032)), and the H100, H200, HGX Blackwell and Rubin product-page tables read list none ([1026, NVIDIA, n.d.](29_references.md#source-1026))([1036, NVIDIA, n.d.](29_references.md#source-1036))([1027, NVIDIA, n.d.](29_references.md#source-1027))([1041, NVIDIA, n.d.](29_references.md#source-1041)); the architecture white papers were not opened for INT4. The book's reading is that 4-bit integer inference there is a storage format that software dequantises, at a cost of a shift, a bitwise AND and a scaling multiply-add per weight ([1022, Lin et al., 2024](29_references.md#source-1022)). The B300 lists dense FP4 at 108 PFLOPS against 72 for the B200 while cutting INT8 and FP64 ([1027, NVIDIA, n.d.](29_references.md#source-1027)); reading that as a reallocation is the book's.

Headline figures across generations are not like with like, because datasheets state sparsity differently. The A100 datasheet prints dense and with-sparsity values side by side, 312 and 624 TFLOPS for BF16 ([1032, NVIDIA, 2020](29_references.md#source-1032)). The H100 page prints only with-sparsity values behind one footnote, 1,979 TFLOPS for BF16 ([1026, NVIDIA, n.d.](29_references.md#source-1026)); the dense 989 is the book's arithmetic from NVIDIA's dense-is-half convention. Against the A100's 312 the printed figure reads as 6.3 times, the like-for-like ratio being 3.2 (derived). Blackwell rows are sparse unless marked, with dense at one-half ([1027, NVIDIA, n.d.](29_references.md#source-1027)). Rubin does not follow the rule: NVFP4 inference at 50 PFLOPS per GPU is a sparse specification and NVFP4 training at 35 is dense, a ratio of 1.43 ([1041, NVIDIA, n.d.](29_references.md#source-1041)), against 1.48 on the HGX NVL8 system figures of 400 and 270 PFLOPS ([1027, NVIDIA, n.d.](29_references.md#source-1027)). One eighth of 270 is 33.75, not 35, and neither page explains the gap or says that the rows differ only in sparsity. NVIDIA reports Vera Rubin as shipped in its fiscal third quarter of 2027 ([1042, NVIDIA, 2026](29_references.md#source-1042)); AMD expects volume deployments of the Helios rack, which carries the announced MI455X, in the second half of 2026 ([1048, AMD, 2026](29_references.md#source-1048)), *expected* on AMD's statement, and the page read on 2026-12-04 does not state that it has shipped.

A peak is also not a result. Meta reports 38 to 43 per cent BF16 model FLOPs utilisation for Llama 3 405B training on 8,192 and 16,384 H100 GPUs, the 43 per cent being the 8,192-GPU run ([1060, Llama Team, 2024](29_references.md#source-1060)). The MLPerf chairs attribute a 5.58-fold rise in the median per-accelerator Llama2-70b Server score over six rounds to precision, accelerators and software together, without decomposing it ([1058, MLCommons, 2026](29_references.md#source-1058)) (a consortium summary, E2, not stated to be audited).

## P2: In decode, precision pays through bytes

The roofline model (Chapter 2) bounds performance by the lesser of the peak arithmetic rate and bandwidth times operational intensity ([1080, Williams et al., 2008](29_references.md#source-1080)). In decode at small batch every weight is read once per token, so bandwidth sets the speed ([1097, Kwon et al., 2023](29_references.md#source-1097)); for a 540B-parameter model on TPU v4, the KV cache dominates the load time at larger batch and sequence lengths, for example 2,048 tokens at batch 512 ([1081, Pope et al., 2023](29_references.md#source-1081)).

### Worked example: Llama 3.1 70B at five precisions

The example sizes the weights of Llama 3.1 70B at five formats, checks whether they fit one GPU, and computes the batch-1 ceiling on decode tokens per second per stream: memory bandwidth divided by the bytes read per token.

*Inputs.* The model has 70 billion nominal parameters, 80 layers, 8 key-value heads and a model dimension of 8,192 over 64 heads, so a head dimension of 128 (derived) ([1060, Llama Team, 2024](29_references.md#source-1060)). One per cent of the parameter count moves the BF16 weights by 1.4 GB. The H100 SXM has 80 GB and 3.35 TB/s ([1026, NVIDIA, n.d.](29_references.md#source-1026)) and the H200 141 GB and 4.8 TB/s ([1036, NVIDIA, n.d.](29_references.md#source-1036)). The B200 figures are derived from the DGX B200 page, 1,440 GB and 64 TB/s for eight GPUs, so 180 GB and 8 TB/s per GPU ([1099, NVIDIA, n.d.](29_references.md#source-1099)). Bits per element are those of Table 10.1, FP8 scale storage is ignored and INT4 is 4.125 (assumptions); embeddings are taken at the stated precision, and the ceiling ignores the KV cache and activations.

*Method.* Weight bytes are parameters times bits per element over 8. The ceiling is bandwidth over weight bytes. Spare memory is capacity less weights.

| Format | Bits per element | Weights, GB | H100: ceiling tok/s (spare GB) | H200 | B200 |
|---|---|---|---|---|---|
| BF16 | 16 | 140.0 | does not fit | 34.3 (about 1, no practical room) | 57.1 (40.0) |
| FP8 | 8 | 70.0 | 47.9 (10.0) | 68.6 (71.0) | 114.3 (110.0) |
| INT4, group 128 | 4.125 | 36.1 | 92.8 (43.9) | 133.0 (104.9) | 221.6 (143.9) |
| MXFP4 | 4.25 | 37.2 | not sized (no native rate) | not sized (no native rate) | 215.1 (142.8) |
| NVFP4 | 4.5 | 39.4 | not sized (no native rate) | not sized (no native rate) | 203.2 (140.6) |

*Table 10.3: Batch-1 decode ceilings for Llama 3.1 70B, weights only, per GPU. Derived (the book's arithmetic, grade E5 by the book's rule): inputs are E3 vendor peak bandwidths and capacities and an assumed bit-width convention. They are upper bounds, not measurements.*

*Reading.* BF16 weights of 140 GB do not fit an H100, and on the nominal count they fill all but about 1 GB of an H200's 141 GB, with usable memory assumed below nameplate, so the book treats BF16 as leaving no room for a KV cache on one H200. FP8 fits an H100 with 10 GB spare. On the B200, moving from FP8 to NVFP4 raises the ceiling from 114.3 to 203.2 tokens per second, a factor of 1.78 that equals the ratio of bytes, 8 to 4.5. The H100 has no native 4-bit matrix rate, yet a software-dequantised 4-bit format lifts its ceiling from 47.9 to 92.8, so the 4-bit rate ratio of Table 10.2 does not enter it. Table 10.3 sizes INT4 on the H100 and H200 as such a software-dequantised format, whereas no MXFP4 or NVFP4 kernel is assumed on chips without a native rate. Across precisions an older chip at a narrower format passes a newer chip at a wider one: an H200 at INT4 (133.0) is above a B200 at FP8 (114.3), and an H100 at INT4 (92.8) above an H200 at FP8 (68.6). Each pair compares formats of unequal and unmeasured quality, so a chip's ceiling depends on the format it runs, which is not the same as fit beating rank. The 4-bit ceilings have no measured counterpart in the evidence and ignore dequantisation cost.

*KV cache.* Chapter 9 sizes the cache; at 327,680 bytes per token at BF16 for this model (derived from ([1060, Llama Team, 2024](29_references.md#source-1060))), a 131,072-token context on an H200 with FP8 weights lowers the ceiling from 68.6 to 42.5 tokens per second, and an FP8 cache limits the fall to 52.5 (derived). On a B200 with NVFP4 weights a BF16 cache outgrows the 39.4 GB of weights and the ceiling falls from 203.2 to 97.2. The FP8 cache figures are capacity arithmetic, with no quality evidence read (P4).

*The ceiling is not a prediction.* A preprint reports Llama 3.1 8B decoding at 198 tokens per second at batch 1 with 8.5 GiB of FP8 weights on one H100 under vLLM, variant not stated ([1090, Qin, 2026](29_references.md#source-1090)). Taking the SXM part's 3.35 TB/s as an assumption, the ceiling is 3.35 × 10^12 / (8.5 × 1,073,741,824) = 367 tokens per second, so the measurement reaches 54 per cent of it (E5, a single-author preprint). The error runs both ways: a lower-bandwidth variant would raise the fraction, and the reported weight memory includes the input embedding table, which a decode step indexes and does not stream, so the ceiling is understated and the fraction overstated; the book did not read the layer shapes to settle the net. The same preprint measured the BF16 model on that GPU and engine at 136 tokens per second at batch 1 and 6,424 at batch 64, against 198 and 8,556 for FP8, with 15.0 GiB of BF16 weights ([1090, Qin, 2026](29_references.md#source-1090)). FP8 is therefore 1.46 times BF16 at batch 1 and 1.33 times at batch 64 (derived). The weight bytes differ by 15.0 / 8.5 = 1.76, not 2.0, because the reported weight memory includes embeddings and output head kept in BF16, so batch 1 delivers about 83 per cent of the reported weight-byte ratio (less of the read-byte ratio, for the reason above). At batch 64 a smaller gain does not contradict the ceiling, since each weight read is shared across streams (8,556 tokens per second is 43 times the batch-1 figure for 64 times the streams). The scope is one 8B model on one H100 and engine (E5), not carried to Table 10.3.

*Prefill.* In W2 Prefill batches are large and the matrix rate matters, so the ratios of Table 10.2 apply to matrix work only. The one FP8 against BF16 prefill measurement read is Meta's: FP8 for the feed-forward layers, about half of inference compute time, raised Llama 3 405B prefill throughput by up to 50 per cent against a two-machine BF16 set-up ([1060, Llama Team, 2024](29_references.md#source-1060)), a builder's report (E4) against a different baseline; the book states no chip-level prefill ratio.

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
    # B200 (180 GB, 8 TB/s): the cells quoted in the text.
    for label, bits, ctx in [("FP8, weights only", 8, 0),
                             ("NVFP4, weights only", 4.5, 0),
                             ("NVFP4, 131,072 tokens, BF16 cache", 4.5, 131072)]:
        r = decode_ceiling(weight_bits=bits, bandwidth_tbs=8.0, capacity_gb=180,
                           context=ctx, kv_bits=16, **LLAMA_31_70B)
        print(label, r["ceiling_tok_s"])      # 114.3, 203.2, 97.2
```

*Listing 10.1: The sizing function behind Table 10.3, with the B200 cells that the text quotes; its output is 114.3, 203.2 and 97.2 tokens per second. The long version, with the H200 context cases, is in Appendix A.*

## P3: What the energy evidence supports

The usual claim, in the book's paraphrase, is that halving the bits halves the energy of a token or better; the vendor's own form is NVIDIA's energy-efficiency gain per token of up to 25 times (Blackwell) and 50 times (Blackwell Ultra) against an H100 baseline at NVFP4, vendor-reported (E4) ([1014, Alvarez et al., 2025](29_references.md#source-1014)). The case at its best is physical: multiplier energy falls steeply with width, and bytes moved fall in proportion to bits. Table 10.4 shows the sourced evidence.

| Source | Node and scope | What it reports (Qualcomm: relative, not measured) | Grade |
|---|---|---|---|
| Horowitz ([1016, Horowitz, 2014](29_references.md#source-1016)) | 45 nm, 0.9 V, arithmetic unit only | Multiply: INT8 0.2 pJ, INT32 3.1, FP16 1.1, FP32 3.7. Rough values read from a figure. | E2 |
| Jouppi et al. ([1017, Jouppi et al., 2021](29_references.md#source-1017)) | 7 nm, Google's own estimates, arithmetic unit only | Multiply: INT8 0.070 pJ, BF16 0.210, FP16 0.340, FP32 1.310. Add: INT8 0.007, BF16 0.110. | E2 |
| Jouppi et al. ([1017, Jouppi et al., 2021](29_references.md#source-1017)) | 7 nm, DRAM figures are I/O only | 64-bit access: SRAM 7.5 to 14 pJ, HBM2 250 to 450, GDDR6 350 to 480, DDR3/4 1,300 | E2 |
| Dally et al. ([1018, Dally et al., 2020](29_references.md#source-1018)) | Estimate from 45 nm data, matrix multiply only | 77 per cent (HMMA, FP16) and 87 per cent (IMMA, INT8) of instruction energy is arithmetic | E2 |
| Qualcomm AI Research ([1020, van Baalen et al., 2023](29_references.md#source-1020)) | First-order gate counts, not synthesis | FP8 at least 50 per cent less efficient than INT8 in area and energy | E5 |
| NVIDIA ([1014, Alvarez et al., 2025](29_references.md#source-1014)) | Vendor-reported chart | Energy-efficiency gain per token, up to 25 times (Blackwell) and 50 times (Blackwell Ultra) against an H100 baseline at NVFP4 | E4 |

*Table 10.4: Sourced energy evidence for numerical formats. No row gives an independently measured energy per operation for FP8, FP6 or FP4.*

Three limits follow. First, the sources read give energy per operation for INT8, INT32, FP16, BF16 and FP32, from a 2014 paper at 45 nm and a 2021 paper whose 7 nm values are the authors' own estimates; neither has an FP8 or FP4 row ([1016, Horowitz, 2014](29_references.md#source-1016))([1017, Jouppi et al., 2021](29_references.md#source-1017)). The physical case holds for the formats that have rows: an 8-bit fixed-point multiply uses 18.5 times less energy than a 32-bit floating-point multiply ([1019, Sze et al., 2017](29_references.md#source-1019)), the Horowitz 45 nm evidence reproduced and not a second source, and INT8 is 3.0 times cheaper than BF16 at 7 nm (derived) ([1017, Jouppi et al., 2021](29_references.md#source-1017)). Qualcomm argues from gate counts that FP8 is worse than INT8 ([1020, van Baalen et al., 2023](29_references.md#source-1020)), and no independent measurement settles it.

Second, NVIDIA's figures bundle hardware generation, precision, interconnect and software and state no method, batch or boundary in the text ([1014, Alvarez et al., 2025](29_references.md#source-1014)).

Third, whether bytes or arithmetic dominate depends on reuse. A 64-bit HBM2 access costs 250 to 450 pJ at the I/O alone ([1017, Jouppi et al., 2021](29_references.md#source-1017)), so fetching one BF16 weight, a quarter of that word, costs 62.5 to 112.5 pJ against 0.32 pJ for a BF16 multiply and add: about 195 to 352 times (derived, no reuse, I/O-only figure, so indicative). Dally and colleagues estimate, excluding off-chip memory, that 77 and 87 per cent of tensor-instruction energy is arithmetic ([1018, Dally et al., 2020](29_references.md#source-1018)). The two sit on either side of the answer for different boundaries, and no source read measures where a real decode lies. The book's reading is that at batch 1 bytes dominate and at large batch arithmetic matters more; the benefit is to be measured at the wall, the boundary of Chapter 2's ledger.

## P4: The quality evidence

### The methods and what each reports

Methods differ in what they quantise and what they report, as Table 10.5 shows.

| Method | What is quantised | What it reports | Limit |
|---|---|---|---|
| LLM.int8() ([1061, Dettmers et al., 2022](29_references.md#source-1061)) | 8-bit weights and activations, outlier dimensions kept in 16-bit | No measured loss up to 175B parameters on OPT | OPT only; C4 perplexity and zero-shot tasks; slows models below 6.7B |
| SmoothQuant ([1064, Xiao et al., 2023](29_references.md#source-1064)) | 8-bit weights and activations via per-channel scaling | OPT-175B zero-shot average 66.8 against 66.9 at FP16; up to 1.56 times speedup | Needs INT8 activation kernels; average hides task spread |
| GPTQ ([1062, Frantar et al., 2023](29_references.md#source-1062)) | 3 or 4-bit weights, one-shot, second-order | OPT-175B WikiText-2 perplexity 8.37 at 4-bit against 8.34 at FP16 | Perplexity; weight-only; small models lose clearly |
| AWQ ([1063, Lin et al., 2024](29_references.md#source-1063)) | 4-bit weights, scaling of about 1 per cent salient channels | Llama-2-7B group-128 INT4 perplexity 5.60 against 5.47 | Perplexity; a simple GPTQ variant is better on real tasks in a later study ([1068, Kurtic et al., 2025](29_references.md#source-1068)) |
| QLoRA ([1065, Dettmers et al., 2023](29_references.md#source-1065)) | 4-bit frozen base for fine-tuning | 65B model fine-tuned on one 48 GB GPU | Fine-tuning, not inference quality; authors doubt chatbot benchmarks |
| Precision scaling laws ([1067, Kumar et al., 2025](29_references.md#source-1067)) | Fits on 465 or more runs | Post-training loss grows with pretraining tokens | At most 1.7B parameters and 26B tokens; loss only |

*Table 10.5: Quantisation methods in the evidence base. Perplexity is not a task-quality measure.*

For models trained far beyond the compute-optimal token count, post-training degradation becomes non-trivial around 5 bits and dominant below, in a fit the authors call suggestive that covers at most 1.7B parameters and 26B tokens ([1067, Kumar et al., 2025](29_references.md#source-1067)); Llama 3 405B was pre-trained on 15.6 trillion tokens ([1060, Llama Team, 2024](29_references.md#source-1060)), so the direction is a warning, not a result for such models. For 4-bit weight-only on Llama 3.1, which Kurtic and colleagues measured directly, the book's reading is that the measurement governs over the extrapolation.

### The aggregate picture

A study of more than 500,000 evaluations on Llama 3.1 at 8B, 70B and 405B finds FP8 W8A8 effectively lossless, well-tuned INT8 W8A8 losing 1 to 3 per cent per task and 4-bit weight-only competitive with 8-bit, with average recovery on seven benchmarks of 98.72 to 100.31 per cent of BF16 ([1068, Kurtic et al., 2025](29_references.md#source-1068)). Its limits: one model family, instruct models only, tuned recipes, authors at Red Hat AI and ISTA, no KV-cache quantisation and no multilingual use. On a harder suite cells fall to 96.1 per cent for the 8B model at 4-bit weight-only and 97.3 and 97.4 per cent for 70B at INT8 and 4-bit weight-only, and the paper notes that smaller models show higher variance, GPQA and MuSR scores of full-precision models being near random; on DeepSeek-R1-Distill-Llama-8B, 4-bit weight-only recovers 97.2 per cent, but the AIME24 intervals of about plus or minus 6 to 7 points exceed the 3-point gap. A second study finds W8A8 and 4-bit weight-only losing about 1 per cent or less on reasoning models, with harder tasks losing up to four times more ([1069, Liu et al., 2025](29_references.md#source-1069)). "Small loss" therefore means within the tested family, under tuned recipes, on the benchmarks named, and within about 3 per cent per task for 8 bits; the 97.2 and the 1 per cent are different measurements.

No quality study of KV-cache quantisation alone was read: Kurtic and colleagues did not quantise the cache, and the 4-bit cache results of Liu and colleagues are bundled with weights and activations ([1069, Liu et al., 2025](29_references.md#source-1069)). The FP8 cache figures in this chapter are capacity arithmetic with untested quality.

For 4-bit weights and activations the recipe determines the result, and the best recipe tried did not solve it. On a 32B reasoning model with a 4-bit KV cache, plain MXFP4 lost 11.8 points of the average score and the best method tried, FlatQuant, 2.9 points (71.9 against 74.8 for BF16); the same method lost 10.9 and 11.8 points on the 1.5B and 7B models and 3.0 on the 14B, and plain MXFP4 took the 1.5B model from 49.0 to 4.0 ([1069, Liu et al., 2025](29_references.md#source-1069)). Plain MXFP4 is the authors' own setup, not a tuned recipe. NVIDIA reports 1 per cent or less accuracy degradation from FP8 to NVFP4 by post-training quantisation of DeepSeek-R1-0528 on its chosen benchmarks (vendor-reported, one model) ([1014, Alvarez et al., 2025](29_references.md#source-1014)). The two differ in model, benchmarks, unit and cache format, and are not one range. NVIDIA's NVFP4 pretraining recipe keeps validation loss within 1 per cent of FP8 in the stable phase, but it is not plain FP4: it uses random Hadamard transforms, stochastic rounding and about 16 per cent of linear layers kept in BF16, coding scores are consistently lower, and its headline run is one 12B model, by the format's proposer ([1013, NVIDIA et al., 2026](29_references.md#source-1013)).

### The counter-position: low precision cheats the benchmark

The strongest form of the objection is not that anyone cheats but that the benchmark cannot see the damage, so a quantised model can win a throughput table at a quality nobody checked. The evidence for it is substantial.

- Meta reports that without an upper bound on scaling factors its FP8 Llama 3 405B "occasionally produces corrupted responses even though the benchmark performance is strong" ([1060, Llama Team, 2024](29_references.md#source-1060)).
- Accuracy changes by 0 to 2 per cent while up to 13.6 per cent of individual answers flip between correct and incorrect, and MT-Bench falls 5 per cent for Llama-2-70b under most methods ([1070, Dutta et al., 2024](29_references.md#source-1070)).
- A 1.7 per cent average drop in Japanese on automatic tasks corresponds to a 16.0 per cent drop under human evaluation ([1071, Marchisio et al., 2024](29_references.md#source-1071)), and long-input retrieval at 4-bit falls by up to 23 per cent at 128K tokens ([1072, Mekala et al., 2025](29_references.md#source-1072)), and 3-bit quantisation reduces trustworthiness in ways benign tasks do not show ([1073, Hong et al., 2024](29_references.md#source-1073)).
- The audited benchmark is permissive. MLPerf Inference Closed lets submitters quantise to any format by reproducible mathematical methods if the accuracy target is met ([1059, MLCommons, n.d.](29_references.md#source-1059)). Targets are mostly 99 or 99.9 per cent of a reference score and 97 per cent for some workloads, per-operation mixed precision and KV-cache quantisation are allowed, at most two submissions are audited each round, and the Open division has no accuracy floor ([1076, MLCommons, n.d.](29_references.md#source-1076)). Apart from a long-input set for Llama3.1-405B, the rules read describe no long-context, safety or multilingual test ([1076, MLCommons, n.d.](29_references.md#source-1076)).

The answer is partly a concession. The evidence supports "the average hides where it fails" more than "it cheats". No report of a submission that gamed a gate was found, but audits cover two submissions a round and the audit guidelines were not read, so the chapter makes no claim about gaming. The chairs state that the performance gains, which they attribute to precision, accelerators and software together, "did not come at the cost of accuracy loss", which the book reads as meeting the thresholds ([1058, MLCommons, 2026](29_references.md#source-1058)). Sampled generation also varies between runs: the rules' FAQ reports a score of about 35 per cent varying by about plus or minus 3 points on the retrieval-augmented workload (GPT-OSS-120B, temperature 1.0), where the threshold is 97 per cent ([1076, MLCommons, n.d.](29_references.md#source-1076)); that is a warning about method, not a measurement of the 99 per cent gates. The remedy is a test on the user's own workload at the deployed precision (practical guide below).



## P5: Structured sparsity realised less than its datasheet factor

NVIDIA's Sparse Tensor Cores exploit a 2:4 pattern, at most two non-zeros in each group of four values, and the vendor's engineers state that this gives twice the math throughput of dense units ([1086, Mishra et al., 2021](29_references.md#source-1086)). The "2" is a bound on the matrix instruction, and it enters the datasheet as the with-sparsity column ([1012, NVIDIA, 2020](29_references.md#source-1012)). Only kernel and compute-bound measurements test it. Decode is bound by bytes, and 2:4 cuts bytes by 28 per cent in the preprint below, so a decode gain near two was never promised.

The kernel evidence sits mostly below two. The vendor engineers measured nearly 2 times for large matrices on A100 (E4) ([1086, Mishra et al., 2021](29_references.md#source-1086)). The peer-reviewed Wanda paper reports per-layer speed-ups of 1.54 to 1.63 times for LLaMA-65B at batch 1 on an A6000, from a CUTLASS simulation analysis and not a production serving stack (E2) ([1089, Sun et al., 2024](29_references.md#source-1089)). A single-author preprint (E5) reports 1.3 to 1.7 times for linear layers depending on GPU once quantisation has reached the lowest precision the hardware supports, but 2.39 times for 2:4 INT8 against dense INT8 on the H100 (weights, kernel) and 2.03 with activations and preprocessing ([1090, Qin, 2026](29_references.md#source-1090)). Wanda's 1.24 times end-to-end latency gain for LLaMA-7B on the A6000 is not a test of the factor ([1089, Sun et al., 2024](29_references.md#source-1089)). No audited (E1) measurement of 2:4 serving on current data-centre GPUs was found.

The case for sparsity at its best is capacity and prefill. In the preprint, on one H100 under vLLM for Llama 3.1 8B with FP8 values and a retrained 2:4 model, weights fall by 28 per cent in bytes and prefill, which is compute-bound, rises 27 per cent, against a factor of two ([1090, Qin, 2026](29_references.md#source-1090)); decode rose about 18 per cent at batch 1 and 16 at batch 64. SparseGPT prunes OPT-175B to 2:4 with a perplexity rise of 0.39 ([1088, Frantar & Alistarh, 2023](29_references.md#source-1088)). The answer is in the same sources. The sparse model is a different checkpoint, so quality is not like for like; with BF16 values the 2:4 path was slower in decode, 115 against 136 tokens per second at batch 1; and the preprint concludes that adding 2:4 is the worse step where a lower precision is available.

## P6: Precision in the record and in law

### What the AI Act says and does not say

A full-text search of the articles and Annexes I to XIV of the consolidated AI Act of 27 July 2026 (English text, case-insensitive substring search), repeated on the as-adopted Regulation (EU) 2024/1689 with the same result, found no provision that uses "quantisation", "quantization", "bfloat", "FP4", "FP8", "FP16", "FP32", "INT4", "INT8", "4-bit", "8-bit", "16-bit", "mixed-precision", "numerical" or "number format". "Precision" occurs once, in Article 3(67), in the definition of a floating-point operation ([1092, European Union, 2026](29_references.md#source-1092)). Delegated acts, guidelines, standards and codes of practice were not searched. The Act therefore contains no requirement expressed in terms of numerical format, and its accuracy and robustness requirements apply whatever the format.

### Scope, roles and the hooks

The hooks are indirect and attach to high-risk AI systems, not to every deployment. Article 15(1) requires an appropriate level of accuracy and robustness throughout the lifecycle, Article 15(3) and Article 13(3)(b)(ii) require the levels of accuracy and the metrics to be declared in the instructions of use, and Article 13(3)(e) the computational and hardware resources needed. Annex IV 1(e) requires the documentation to describe the intended hardware, and points 2(b) and 2(g) the design trade-offs and the accuracy metrics ([1092, European Union, 2026](29_references.md#source-1092)). For general-purpose AI models, Annex XI lists the computational resources used to train the model and its known or estimated energy consumption in points 2(d) and 2(e); neither it nor Article 53(1)(a) mentions serving precision ([1092, European Union, 2026](29_references.md#source-1092)).

The roles differ. The provider declares the accuracy levels and metrics and carries the Article 16 obligations, among them the conformity assessment; the deployer uses the system in accordance with the instructions for use and monitors its operation (Article 26(1) and (5)) ([1092, European Union, 2026](29_references.md#source-1092)). The inference is the book's: a quantised model is a different artefact from the one whose accuracy was evaluated, so if the serving precision changes after validation, the declared metrics were measured on something else.

Article 3(23) defines a substantial modification as a change after placing on the market that is not foreseen or planned in the initial conformity assessment and that affects compliance with the Chapter III Section 2 requirements or modifies the intended purpose. Article 43(4) requires a new conformity assessment after one, and Article 25(1)(b) makes a deployer or distributor that makes one to a high-risk system, which remains high-risk, a provider ([1092, European Union, 2026](29_references.md#source-1092)). The Act does not say whether a change of numerical precision is a substantial modification. That is the book's reading, for counsel and the provider: it turns on whether the change was planned in the initial assessment and whether it affects compliance with the Section 2 requirements, accuracy and robustness among them. The book's implication is that a provider planning precision changes should record them as planned, and that a deployer should ask its provider before changing the precision of a purchased high-risk system, since Article 25(1)(b) may make it the provider. For a use that is not high-risk, the test below is practice. These are organisational and architectural implications, not legal advice.

### Dates and standards, as of 2026-12-04

Regulation (EU) 2026/1744 of 8 July 2026, the Digital Omnibus on AI, entered into force on 27 July 2026 and sets the application of Chapter III Sections 1 to 3, which include Articles 11, 13, 15, 16, 25 and 26, to 2 December 2027 for high-risk systems under Article 6(2) and Annex III and to 2 August 2028 for those under Article 6(1) and Annex I ([1093, European Union, 2026](29_references.md#source-1093)). Those dates are *expected*, on the basis of a decided instrument. The Omnibus gives delayed standards and authorities as its reasons and does not amend the wording of Article 15 or Annex IV ([1093, European Union, 2026](29_references.md#source-1093)). Implementing Decision (EU) 2026/2274 published the reference of one harmonised standard, EN 18286:2026, on quality management, and none on accuracy or robustness ([1094, European Commission, 2026](29_references.md#source-1094)); that is *observable*. The draft prEN 18229-2:2026 on accuracy and robustness is listed by DIN Media for publication in January 2027 ([1095, DIN Media, 2026](29_references.md#source-1095)), a publisher's sales listing and not a CEN schedule, so its adoption is *speculation*.

### Practical guide: a precision acceptance test

*Purpose.* Establish, before a model is served at a stated precision, that its quality on the organisation's own workload is within a tolerance agreed in advance, with the evidence under version control.

*Roles.* The model owner proposes the precision and owns the record. The platform engineer states hardware, driver, runtime and engine. A validation function, separate from the owner where one exists, holds the held-out set and runs the test. The service owner agrees the tolerance. The compliance function checks that, for a high-risk system, the declared accuracy metrics (Article 15(3)) are those measured; where the organisation buys the system, the provider's evidence is requested under contract.

*Steps.* The defaults are the book's proposals and are to be adapted to the organisation's risk appetite and contracts.

1. **State the reference.** Name the model, the reference precision (normally the one the provider evaluated) and the candidate precision per tensor (weights, activations, KV cache) with effective bits including scales, and the tensors kept higher.
2. **Fix the workload set.** Draw a held-out set from real traffic or representative tasks, kept out of calibration: 1,000 items for the headline score by default, slice sizes from step 5.
3. **Define slices.** At least one per language in production, long-context inputs at the longest context served, the hardest task class, and any task with a declared accuracy metric; slices may overlap, and items are counted per slice. The studies above concentrate losses in these slices ([1071, Marchisio et al., 2024](29_references.md#source-1071))([1072, Mekala et al., 2025](29_references.md#source-1072))([1069, Liu et al., 2025](29_references.md#source-1069)).
4. **Choose measures.** Report the task score per slice and the flip rate, the share of items whose correctness differs between reference and candidate ([1070, Dutta et al., 2024](29_references.md#source-1070)). Run generation tests at the deployed sampling settings with repeats and report the spread, and for free-form output add a distributional check of reward or judge scores ([1060, Llama Team, 2024](29_references.md#source-1060)).
5. **Fix the tolerance and the decision rule in advance.** Write the maximum score delta (reference minus candidate) for the headline and each slice, and the maximum flip rate, before running. A score passes if the observed delta plus z × sqrt(f / n) is within the tolerance, where f is the flip rate observed in the test (an assumed rate only sizes the slice) and n the items in the slice. The term approximates the standard error of a paired score difference when flips run in both directions (an assumption of the book); z is 1.645 for one test and 2.33 for up to five slices, 2.39 for six (one-sided, normal approximation). With f of 5 per cent and 200 items one standard error is 1.6 points and the term at z of 2.33 is 3.7, so such a slice cannot show a degradation inside 3.7 points even when none is observed. The minimum slice size is z² f / T² for a tolerance T, and the default is twice that: for z of 2.33, f of 0.05 and T of 0.05, 2.33² × 0.05 / 0.05² = 108.6, so 109 items minimum and 217 by default (twice the unrounded minimum). The 5 per cent flip-rate cap is the book's default, below the up to 13.6 per cent of answers that flip in Dutta et al.; set it from the flip rate between two runs of the reference itself, and expect a 4-bit candidate to fail a cap below that floor. Three repeats estimate spread poorly; where it is near the tolerance, use deterministic decoding or more repeats.
6. **Run at the deployed configuration.** Use the production hardware, driver, kernels, engine and calibration; a result on another chip or kernel is evidence for that chip or kernel.
7. **Decide and record.** The validation function states pass or fail against the tolerance, and it and the model owner sign the record.
8. **Re-test on change.** Re-run on every change of driver, kernel, engine, model version, calibration set, precision or hardware generation, and at least every 6 months (a default).

*Definition of done.* A `precision-record` is in version control with every field filled, the tolerance and rule predate the results, every slice is reported, the validation function and the model owner have signed, and the ledger entry it supports names the record.

```yaml
precision_record:
  ledger_entry: "TKL-<NR|HM>-10SS" # the token-ledger target the record supports
  as_of: 2026-12-04
  owner: model-owner               # roles, not persons
  validator: validation-function   # separate from the owner where one exists
  model: {name: "<model and version>", reference_precision: bf16}
  hardware: {accelerator: "<product and memory size>", driver_runtime: "<versions>", inference_engine: "<name and version>"}
  formats:
    weights:     {format: fp8_e4m3, scale: per_channel, effective_bits: 8.0}
    activations: {format: fp8_e4m3, scale: dynamic_per_token, effective_bits: 8.0}
    kv_cache:    {format: fp8_e4m3, effective_bits: 8.0}
    average_bits_all_parameters: "<model bytes x 8 / parameters>"
    kept_higher: [embeddings, output_head, attention_scores]
    sparsity: none                 # or "2:4" with the kernel named
  calibration: {data: "<set name and hash>", method: "<named method>"}
  tests:
    workload_set: {name: "<held-out set>", items: 1000, sha256: "<hash>"}
    slices:                        # items counted per slice; slices may overlap
      - {name: language_primary, items: 250}
      - {name: language_secondary, items: 250}
      - {name: long_context_max, items: 250}
      - {name: hard_task_class, items: 250}
      - {name: declared_accuracy_metric, items: 250}
    measures: [score_per_slice, flip_rate, score_spread_over_repeats]
    repeats: 3
  tolerance:                       # fixed before the run; values illustrative
    fixed_on: "<date, before the first run>"
    rule: "observed_delta + z * sqrt(flip_rate / items) <= max"
    z_headline: 1.645
    z_slice: 2.33
    assumed_flip_rate: 0.05
    score_delta_max: 0.02
    slice_score_delta_max: 0.05
    flip_rate_max: 0.05
    agreed_by: service-owner
  results_ref: "<path to results in version control>"
  retest_on: [driver, kernel, inference_engine, model, calibration,
              precision, hardware_generation]
  retest_interval_months: 6
  decision: {status: pending, date: null, signed_by: [validation-function, model-owner]}
```

*Listing 10.2: The precision-record artefact. Every value in angle brackets is to be filled; the tolerances and sizes are illustrative and consistent with the rule of step 5 (headline bound 1.645 × sqrt(0.05 / 1,000) = 1.2 points; slice bound 2.33 × sqrt(0.05 / 250) = 3.3 points).*

## What this means for the token ledger

This section draws the chapter's conclusion, which the sources above do not state. Chapter 2 defined the token ledger, whose entries state a model, precision, context and latency; the book extends the precision term here, and Chapter 2's ledger should be read with these terms. Weight, activation and KV-cache formats are three terms, because each acts on a different limit: weights and the KV cache on bytes in W3 Decode, weights and activations on native rate in W2 Prefill. Each carries its effective bits including scales, and the entry states the model-level average bits over all parameters and the tensors kept higher, since two entries with the same tensor-level bits can differ widely in bytes and quality. A datasheet sparse figure is not a planning basis until a measurement on the actual model supports it, so the entry carries the dense figure (on the P1 and P5 evidence: conventions differ, and realised kernel and prefill gains are below two). The last term is the quality test at that precision: a delta against the reference, with the slices covered and the decision rule.

The reason is T2. The 5.58-fold MLPerf gain cannot be allocated among precision, hardware and software ([1058, MLCommons, 2026](29_references.md#source-1058)), and two entries at different precisions without a stated quality delta trade an unstated amount of quality for speed. T1 is a different case. The same chip is a different candidate at BF16, FP8 and NVFP4, but within each precision the chapter's tables rank the B200 above the H200 above the H100, and the reversals across precisions compare unequal and untested quality. A test of T1 needs two chips whose order changes at equal measured quality, and this chapter does not supply one.

### Across the usage modes

The last column is the book's reading.

| Mode | Dominant work and precision effect | What to ask or test |
|---|---|---|
| **Mode 0 Ambient AI** | Features inside products; the provider chooses the serving precision | Ask the provider for the precision and the quality evidence behind it; the deployer cannot run the test on the model's internals, though it can test outputs |
| **Mode 1 Conversational assistants** | W2 and W3 at interactive latency; decode-bound at small batch (a self-hosted, lightly loaded service), so weight bytes dominate; at production batch see P2 | Per-language and flip-rate slices; a contract term requiring notice of any change of serving precision |
| **Mode 2 Embedded workplace assistants** | Retrieval plus W2 Prefill on long documents | Long-context slice at the longest context served; KV-cache format |
| **Mode 3 Agentic work tools** | Many sequential calls, long context, reasoning tokens | Long-context and hard-task slices, where the 4-bit losses concentrate ([1072, Mekala et al., 2025](29_references.md#source-1072)) |
| **Mode 4 Built AI applications** | The organisation chooses model, engine and precision | The full acceptance test and a `precision-record` per release |
| **Mode 5 Autonomous production agents** | Unattended W2 and W3 at volume | The acceptance test with the tightest flip-rate tolerance and re-test on every change |

*Table 10.6: Precision across the usage modes.*

### Nordvik Region and Hansa Mutual

Both organisations are illustrative and agree with `docs/EXAMPLE_ORGANISATIONS.md`, except where a scenario fact is marked as this chapter's. Each fragment omits fields that equal Listing 10.2.

**Nordvik Region** has no data centre of its own and serves a citizen-facing assistant and case-handling assistants (W2 and W3 at interactive latency) from a regional shared-services platform and a public cloud contract. Its profile makes it a deployer of vendor high-risk systems with Article 26 duties; the book does not decide whether any assistant here is high-risk. In this scenario the platform operator chooses the accelerator, so Nordvik's lever is the record: it asks the operator to state the formats and tests on a held-out set of its own Swedish case text, kept inside its boundary (a scenario fact of this chapter). No study in the evidence base reports a Swedish result, so the language slice is mandatory and not inferred. A fragment, with its ledger target TKL-NR-1001:

```yaml
precision_record:
  ledger_entry: TKL-NR-1001
  model: {name: "case-handling assistant, supplier model", reference_precision: bf16}
  hardware: {accelerator: "stated by the platform operator", inference_engine: "stated by the operator"}
  formats:
    weights: {format: int4_group128, effective_bits: 4.125}
    activations: {format: bf16, effective_bits: 16}
    kv_cache: {format: fp8_e4m3, effective_bits: 8}
    average_bits_all_parameters: "<stated by the operator>"
    kept_higher: "<stated by the operator>"
  tests:
    workload_set: {items: 1000}
    slices:
      - {name: swedish_case_text, items: 400}
      - {name: swedish_citizen_questions, items: 400}
      - {name: long_context_32k, items: 400}
      - {name: hard_task_class, items: 400}
      - {name: declared_accuracy_metric, items: 400}   # only if the provider declares one
    measures: [score_per_slice, flip_rate]
  tolerance: {rule: "observed_delta + z * sqrt(flip_rate / items) <= max", z_headline: 1.645, z_slice: 2.33, assumed_flip_rate: 0.05, score_delta_max: 0.02, slice_score_delta_max: 0.04, flip_rate_max: 0.05, agreed_by: service-owner}
  retest_on: [driver, kernel, inference_engine, model, calibration, precision, hardware_generation]   # the operator must give notice of each
  decision: {status: pending, date: null, signed_by: [validation-function, model-owner]}
```

**Hansa Mutual** runs claims and underwriting assistants (W2 and W3 at volume) on a commercial cloud inside the Union and a fixed-size inference estate for regulated workloads in German colocation; its constraints are DORA third-party risk, the AI Act obligations of Chapter 22 and cost per claim handled, and its model validation function, separate from engineers, runs the test. The profile places life and health pricing under Annex III point 5(c) and does not place the claims assistant there, so for that assistant the record is practice. The trigger is a scenario fact of this chapter: a supplier proposes moving the colocation estate from FP8 to NVFP4 on a newer accelerator. Hansa treats that as a new artefact, writes a duty to give notice of any change of format, engine or kernel into its supplier terms (also this chapter's scenario), and tests before accepting. At a flip rate of 3 per cent and a tolerance of 2 points the minimum slice is 407 items and the default 814. The fragment holds five slices (z of 2.33); a sixth raises z to 2.39. A fragment, with its ledger target TKL-HM-1001:

```yaml
precision_record:
  ledger_entry: TKL-HM-1001
  model: {name: "claims-handling assistant", reference_precision: fp8_e4m3}
  hardware: {accelerator: "newer accelerator proposed by supplier", inference_engine: "stated by supplier"}
  formats:
    weights: {format: nvfp4, effective_bits: 4.5}
    activations: {format: nvfp4, effective_bits: 4.5}
    kv_cache: {format: fp8_e4m3, effective_bits: 8}
    average_bits_all_parameters: "<stated by supplier>"
    kept_higher: "<stated by supplier>"
  tests:
    workload_set: {items: 2000}
    slices:
      - {name: german_claims_text, items: 800}
      - {name: german_policy_questions, items: 800}
      - {name: long_context_max, items: 800}
      - {name: hard_task_class, items: 800}
      - {name: declared_accuracy_metric, items: 800}
      - "<one slice per other production language, items 800>"
    measures: [score_per_slice, flip_rate, score_spread_over_repeats]
  tolerance: {rule: "observed_delta + z * sqrt(flip_rate / items) <= max", z_headline: 1.645, z_slice: 2.33, assumed_flip_rate: 0.03, score_delta_max: 0.01, slice_score_delta_max: 0.02, flip_rate_max: 0.03, agreed_by: service-owner}
  retest_on: [driver, kernel, inference_engine, model, calibration, precision, hardware_generation]
  decision: {status: pending, date: null, signed_by: [validation-function, model-owner]}
```

## Summary

The chapter tested T2 and T1 and bore on T0 only in that rates and bytes change together. T2, that the token ledger is the unit and precision a stated term of every entry, is open: no test that could refute it was run; its premise, that precision is a confounding term of any rate, is supported. Native rates differ by chip (FP8 at twice BF16 on the H100, Blackwell, the MI355X and Ironwood, below two on Gaudi 3 and above two on Trainium3), bytes follow bits, quality differs by format and recipe, and the published MLPerf gain of 5.58 times cannot be allocated between precision, hardware and software.

T1, that fit beats rank, is open here. In W3 Decode at small batch the ceiling follows bytes: for Llama 3.1 70B on one H100, FP8 weights give 47.9 tokens per second per stream and a software-dequantised 4-bit format 92.8. But within each precision the tables rank the chips in the same order, and across precisions an older chip at a narrower format passes a newer chip at a wider one (an H200 at INT4 above a B200 at FP8), always at unequal and untested quality; a test needs two chips whose order changes at equal measured quality. The ceiling also overstates delivery: about 54 per cent in the one batch-1 measurement, uncertain in both directions. The energy benefit stays open, no figure per operation for FP8 to FP4 having been found in the sources read.

The quality evidence is graded. Within the families tested and under tuned recipes, 8-bit weights and activations lose within about 3 per cent per task and 4-bit weight-only is usually a small loss, while 4-bit weights and activations depend on the recipe, the best one tried losing more than 10 points on two of four model sizes; no KV-cache-only study was read. The counter-position that low precision cheats the benchmark is weakened and not refuted: the evidence supports "the average hides where it fails", and the chapter makes no claim about gaming. Structured sparsity is weakened as a lever: kernel gains of 1.54 to 1.63 times (E2, A6000, a CUTLASS simulation) and 1.3 to 1.7 times at the floor formats (E5) and a prefill gain of 27 per cent (E5) are below the datasheet factor of two, whereas 2:4 INT8 on the H100 reached 2.39 times in the kernel (E5), and decode gains do not test it. The AI Act has no requirement expressed in terms of numerical format; its accuracy requirements attach to high-risk systems (*expected* to apply from 2 December 2027 and 2 August 2028), and whether a precision change is a substantial modification is for counsel and the provider.

Every ledger entry therefore states weight, activation and KV-cache formats, the model-level average bits and tensors kept higher, the sparsity convention, and the quality test run at that precision, kept as a `precision-record` in version control. Chapter 11 turns from the chip and its memory to the fabric that joins chips.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **IEEE (2019).** *IEEE 754-2019: IEEE Standard for Floating-Point Arithmetic.* IEEE Standards Association (standard page; the standard text is paywalled and was not opened). ([1001, IEEE, 2019](29_references.md#source-1001))
3. **IEEE (n.d.).** *IEEE P3109: IEEE Draft Standard for Arithmetic Formats for Machine Learning.* IEEE Standards Association (project page). ([1002, IEEE, n.d.](29_references.md#source-1002))
4. **Lemieux & Overton (2026).** *The Rise of Low Precision Floating Point.* arXiv:2611.00301 (v2, 9 November 2026; preprint). ([1004, Lemieux & Overton, 2026](29_references.md#source-1004))
5. **OCP (2026).** *OCP MicroXcaling (MX) Specification, Version 1.1 (9 October 2026; version 1.0, September 2023, was titled OCP Microscaling Formats (MX) Specification).* Open Compute Project Foundation. ([1005, OCP, 2026](29_references.md#source-1005))
6. **OCP (2026).** *OCP 8-bit Floating Point Specification (OFP8), Revision 1.1 (dated 29 January 2026, effective 22 June 2026).* Open Compute Project Foundation. ([1007, OCP, 2026](29_references.md#source-1007))
7. **Micikevicius et al. (2022).** *FP8 Formats for Deep Learning.* arXiv:2209.05433 (v2, 29 September 2022; preprint, no peer-reviewed venue listed). ([1008, Micikevicius et al., 2022](29_references.md#source-1008))
8. **Kalamkar et al. (2019).** *A Study of BFLOAT16 for Deep Learning Training.* arXiv:1905.12322 (v3, 13 June 2019; preprint marked "Under review"). ([1009, Kalamkar et al., 2019](29_references.md#source-1009))
9. **Wang & Kanwar (2019).** *BFloat16: The secret to high performance on Cloud TPUs.* Google Cloud Blog, 23 August 2019. ([1011, Wang & Kanwar, 2019](29_references.md#source-1011))
10. **NVIDIA (2020).** *NVIDIA A100 Tensor Core GPU Architecture: Unprecedented Acceleration at Every Scale (white paper, V1.0).* NVIDIA Corporation. ([1012, NVIDIA, 2020](29_references.md#source-1012))
11. **NVIDIA et al. (2026).** *Pretraining Large Language Models with NVFP4.* arXiv:2509.25149 (v2, 4 March 2026; vendor technical report, preprint). ([1013, NVIDIA et al., 2026](29_references.md#source-1013))
12. **Alvarez et al. (2025).** *Introducing NVFP4 for Efficient and Accurate Low-Precision Inference.* NVIDIA Technical Blog, 24 June 2025. ([1014, Alvarez et al., 2025](29_references.md#source-1014))
13. **Horowitz (2014).** *1.1 Computing's energy problem (and what we can do about it).* 2014 IEEE International Solid-State Circuits Conference Digest of Technical Papers, pp. 10 to 14, doi:10.1109/ISSCC.2014.6757323 (copy of the digest pages read; see open issues). ([1016, Horowitz, 2014](29_references.md#source-1016))
14. **Jouppi et al. (2021).** *Ten Lessons From Three Generations Shaped Google's TPUv4i.* 2021 ACM/IEEE 48th Annual International Symposium on Computer Architecture (ISCA), doi:10.1109/ISCA52012.2021.00010. ([1017, Jouppi et al., 2021](29_references.md#source-1017))
15. **Dally et al. (2020).** *Domain-Specific Hardware Accelerators.* Communications of the ACM 63(7), pp. 48 to 57, doi:10.1145/3361682. ([1018, Dally et al., 2020](29_references.md#source-1018))
16. **Sze et al. (2017).** *Efficient Processing of Deep Neural Networks: A Tutorial and Survey.* Proceedings of the IEEE 105(12), pp. 2295 to 2329 (venue confirmed through Crossref, doi:10.1109/JPROC.2017.2761740); arXiv:1703.09039 read. ([1019, Sze et al., 2017](29_references.md#source-1019))
17. **van Baalen et al. (2023).** *FP8 versus INT8 for efficient deep learning inference.* Qualcomm AI Research, arXiv:2303.17951 (v2, 15 June 2023; white paper, preprint). ([1020, van Baalen et al., 2023](29_references.md#source-1020))
18. **Lin et al. (2024).** *AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration.* Proceedings of the 7th MLSys Conference (MLSys 2024, Best Paper Award); arXiv:2306.00978 (v6) read. ([1022, Lin et al., 2024](29_references.md#source-1022))
19. **NVIDIA (n.d.).** *NVIDIA H100 Tensor Core GPU (product page, specification table).* NVIDIA Corporation. ([1026, NVIDIA, n.d.](29_references.md#source-1026))
20. **NVIDIA (n.d.).** *NVIDIA HGX Platform (product page, specification table).* NVIDIA Corporation. ([1027, NVIDIA, n.d.](29_references.md#source-1027))
21. **AWS (n.d.).** *Trainium3 Architecture Guide for NKI.* AWS Neuron documentation (latest). ([1029, AWS, n.d.](29_references.md#source-1029))
22. **AWS (n.d.).** *NeuronCore-v4 (Trainium3 hardware description, Neuron documentation v2.28.0).* AWS Neuron documentation. ([1030, AWS, n.d.](29_references.md#source-1030))
23. **NVIDIA (2020).** *NVIDIA A100 Tensor Core GPU datasheet (A100 80GB update).* NVIDIA. ([1032, NVIDIA, 2020](29_references.md#source-1032))
24. **NVIDIA (n.d.).** *NVIDIA H200 GPU (product page and specification table).* NVIDIA. ([1036, NVIDIA, n.d.](29_references.md#source-1036))
25. **NVIDIA (n.d.).** *NVIDIA Vera Rubin NVL72 (product page and specification table).* NVIDIA. ([1041, NVIDIA, n.d.](29_references.md#source-1041))
26. **NVIDIA (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027 (17 November 2026).* NVIDIA Newsroom. ([1042, NVIDIA, 2026](29_references.md#source-1042))
27. **AMD (2025).** *AMD Instinct MI355X GPU (datasheet).* AMD. ([1046, AMD, 2025](29_references.md#source-1046))
28. **AMD (2026).** *AMD Instinct MI400 Series and AMD Helios rackscale solution (product page).* AMD. ([1048, AMD, 2026](29_references.md#source-1048))
29. **Google Cloud (n.d.).** *TPU7x (Ironwood) (Cloud TPU documentation, including the comparison table with TPU v5p and v6e).* Google Cloud. ([1049, Google Cloud, n.d.](29_references.md#source-1049))
30. **Google (2025).** *Ironwood: The first Google TPU for the age of inference (9 April 2025).* Google Blog. ([1051, Google, 2025](29_references.md#source-1051))
31. **AWS (n.d.).** *Trainium2 Architecture (AWS Neuron documentation).* Amazon Web Services. ([1052, AWS, n.d.](29_references.md#source-1052))
32. **AWS (n.d.).** *Trainium3 Architecture (AWS Neuron documentation).* Amazon Web Services. ([1053, AWS, n.d.](29_references.md#source-1053))
33. **AWS (n.d.).** *Neuron Data-Types (AWS Neuron documentation).* Amazon Web Services. ([1054, AWS, n.d.](29_references.md#source-1054))
34. **Intel (2025).** *Intel Gaudi 3 AI Accelerator White Paper.* Intel. ([1055, Intel, 2025](29_references.md#source-1055))
35. **MLCommons (2026).** *Where the Industry Is Investing: A Look at MLPerf Inference v6.1 (17 September 2026).* MLCommons. ([1058, MLCommons, 2026](29_references.md#source-1058))
36. **MLCommons (n.d.).** *MLPerf Inference Rules (inference_policies, inference_rules.adoc, master branch).* MLCommons, GitHub. ([1059, MLCommons, n.d.](29_references.md#source-1059))
37. **Llama Team (2024).** *The Llama 3 Herd of Models (arXiv:2407.21783v3, 23 November 2024; preprint).* arXiv. ([1060, Llama Team, 2024](29_references.md#source-1060))
38. **Dettmers et al. (2022).** *LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale.* Advances in Neural Information Processing Systems 35 (NeurIPS 2022; the conference listing uses the title "GPT3.int8()"). ([1061, Dettmers et al., 2022](29_references.md#source-1061))
39. **Frantar et al. (2023).** *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers.* International Conference on Learning Representations (ICLR 2023). ([1062, Frantar et al., 2023](29_references.md#source-1062))
40. **Lin et al. (2024).** *AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration.* Proceedings of Machine Learning and Systems 6 (MLSys 2024). ([1063, Lin et al., 2024](29_references.md#source-1063))
41. **Xiao et al. (2023).** *SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models.* Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202. ([1064, Xiao et al., 2023](29_references.md#source-1064))
42. **Dettmers et al. (2023).** *QLoRA: Efficient Finetuning of Quantized LLMs.* Advances in Neural Information Processing Systems 36 (NeurIPS 2023). ([1065, Dettmers et al., 2023](29_references.md#source-1065))
43. **Kumar et al. (2025).** *Scaling Laws for Precision.* International Conference on Learning Representations (ICLR 2025, oral). ([1067, Kumar et al., 2025](29_references.md#source-1067))
44. **Kurtic et al. (2025).** *"Give Me BF16 or Give Me Death"? Accuracy-Performance Trade-Offs in LLM Quantization.* Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025), Volume 1: Long Papers, pp. 26872-26886. ([1068, Kurtic et al., 2025](29_references.md#source-1068))
45. **Liu et al. (2025).** *Quantization Hurts Reasoning? An Empirical Study on Quantized Reasoning Models.* Conference on Language Modeling (COLM 2025). ([1069, Liu et al., 2025](29_references.md#source-1069))
46. **Dutta et al. (2024).** *Accuracy is Not All You Need.* Advances in Neural Information Processing Systems 37 (NeurIPS 2024). ([1070, Dutta et al., 2024](29_references.md#source-1070))
47. **Marchisio et al. (2024).** *How Does Quantization Affect Multilingual LLMs?* Findings of the Association for Computational Linguistics: EMNLP 2024, pp. 15928-15947. ([1071, Marchisio et al., 2024](29_references.md#source-1071))
48. **Mekala et al. (2025).** *Does quantization affect models' performance on long-context tasks?* Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025), pp. 9422-9470. ([1072, Mekala et al., 2025](29_references.md#source-1072))
49. **Hong et al. (2024).** *Decoding Compressed Trust: Scrutinizing the Trustworthiness of Efficient LLMs Under Compression.* Proceedings of the 41st International Conference on Machine Learning (ICML 2024), PMLR 235, pp. 18611-18633. ([1073, Hong et al., 2024](29_references.md#source-1073))
50. **MLCommons (n.d.).** *MLPerf Inference Rules.* MLCommons inference_policies repository, master branch (document carries no version number; it refers to MLPerf 6.1 submissions). ([1076, MLCommons, n.d.](29_references.md#source-1076))
51. **Williams et al. (2008).** *Roofline: An Insightful Visual Performance Model for Floating-Point Programs and Multicore Architectures.* UC Berkeley EECS Technical Report UCB/EECS-2008-134. ([1080, Williams et al., 2008](29_references.md#source-1080))
52. **Pope et al. (2023).** *Efficiently Scaling Transformer Inference.* arXiv:2211.05102 (preprint; the arXiv page read shows no venue, and the bibliography fragment gives Proceedings of Machine Learning and Systems 5, MLSys 2023). ([1081, Pope et al., 2023](29_references.md#source-1081))
53. **Mishra et al. (2021).** *Accelerating Sparse Deep Neural Networks.* arXiv:2104.08378 [cs.LG], v1, 16 April 2021 (NVIDIA; preprint). ([1086, Mishra et al., 2021](29_references.md#source-1086))
54. **Frantar & Alistarh (2023).** *SparseGPT: Massive language models can be accurately pruned in one-shot.* Proceedings of the 40th International Conference on Machine Learning, PMLR 202, pp. 10323-10337. ([1088, Frantar & Alistarh, 2023](29_references.md#source-1088))
55. **Sun et al. (2024).** *A simple and effective pruning approach for large language models.* International Conference on Learning Representations (ICLR 2024); arXiv:2306.11695. ([1089, Sun et al., 2024](29_references.md#source-1089))
56. **Qin (2026).** *Is 2:4 Sparsity Still Worth It? Semi-Structured Sparsity versus Quantization in LLM Inference.* arXiv:2610.28947v1 [cs.LG], 20 October 2026 (preprint, not peer reviewed). ([1090, Qin, 2026](29_references.md#source-1090))
57. **European Union (2026).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated text of 27.07.2026* (CELEX 02024R1689-20260727). Publications Office of the European Union. ([1092, European Union, 2026](29_references.md#source-1092))
58. **European Union (2026).** *Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI).* Official Journal of the European Union, L, 24.7.2026. ([1093, European Union, 2026](29_references.md#source-1093))
59. **European Commission (2026).** *Commission Implementing Decision (EU) 2026/2274 of 12 October 2026 on the harmonised standards for high-risk AI systems drafted in support of Regulation (EU) 2024/1689.* Official Journal of the European Union, L, 14.10.2026. ([1094, European Commission, 2026](29_references.md#source-1094))
60. **DIN Media (2026).** *AI trustworthiness framework - Part 2: Accuracy and robustness; English version prEN 18229-2:2026* (draft standard DIN EN 18229-2:2027-01). DIN Media GmbH. ([1095, DIN Media, 2026](29_references.md#source-1095))
61. **Kwon et al. (2023).** *Efficient memory management for large language model serving with PagedAttention.* Proceedings of the 29th ACM Symposium on Operating Systems Principles (SOSP '23); arXiv:2309.06180. ([1097, Kwon et al., 2023](29_references.md#source-1097))
62. **NVIDIA (n.d.).** *NVIDIA DGX B200* (product page with specification table). NVIDIA Corporation. ([1099, NVIDIA, n.d.](29_references.md#source-1099))
