# Foundations: what AI computes, and how to measure it {#foundations}

Every later chapter of this book compares hardware, and every comparison needs a shared vocabulary and a shared rule for deciding what a number means. This chapter supplies both. It defines the **binding constraint**, the layer among **L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility** and **L5 Energy** (the five layers of Chapter 1) that limits a given system at a given operating point. It defines the workload classes **W1 Train**, **W2 Prefill**, **W3 Decode**, **W4 Retrieve and embed** and **W5 Perceive at the edge**, the **token ledger**, and the evidence grades **E1 Independently measured** to **E5 Estimate**. It then applies them to the benchmarks and claims a buyer is actually shown. For T1 (fit beats rank) and T2 (the token ledger is the unit) the chapter establishes the mechanism with specification bounds and evidence from the literature; whether the ranking of architectures follows is tested in Chapters 4, 14 and 15. It supplies the vocabulary for T0 (the binding constraint moves), which Parts II to V test.

*Research question: For which workload classes does the peak operation rate of an accelerator rank its delivered speed, for which does it not, and what must a comparison state so that two figures can be compared?*

*Answer in brief: Peak operations rank compute-bound work, prefill and large-batch training, tolerably and mislead for decode, where bytes moved and memory capacity set the rate; the two phases of inference have opposite ratios of operations to bytes. A comparison is meaningful only as a token-ledger line at a stated model, precision, context length and latency target, with a boundary for energy and cost and an evidence grade. The rival proxy of two datasheet numbers plus capacity is better than peak alone for decode; whether the ledger adds to it is for Chapters 4, 14 and 15.*

![Method of the book: four tests find the binding layer, then a graded token-ledger line](images/diagram_02_foundations.png)

*Figure 2.1: The method of this chapter. A workload at an operating point passes a fit test, a roofline test, a fabric test and a site test; the layer with the lowest attainable rate is the binding layer; the result is a token-ledger line with an evidence grade.*

## The argument in brief

Seven propositions carry the chapter. Each names the section that supports it, the ledger rows it rests on, and what would show it wrong.

1. **Operations and bytes set the rate.** A dense decoder-only model needs about 2N operations per token forward and 6N per training token, and the ratio of operations to bytes moved sets whether arithmetic or memory limits a kernel (sections on counting and the roofline; C2-A01 to A03, A11 to A13, C2-C01 to C13). *Wrong if* a measured kernel of a dense model exceeds min(peak, bandwidth × intensity) for its counted operations and bytes.
2. **The phases of inference have opposite ratios.** Prefill can be compute-bound; decode is memory-bound at interactive batch sizes (the transformer in service; A06, A42, A45). *Wrong if* an independent measurement of interactive decode reaches utilisation comparable to prefill on the same system.
3. **Utilisation is a result and peak is not.** Published utilisation runs from 8 to 76 per cent with phase, batch and scale (utilisation; A20 to A21, A40 to A44). *Wrong if* delivered-to-peak ratios proved constant across phases and batch sizes.
4. **The binding constraint is the layer with the lowest attainable rate at an operating point**, found by four tests in order: fit, roofline, fabric, site (the binding constraint; A42, A44, A45, B33). *Wrong if* relaxing the layer the tests name does not raise ledger output.
5. **The unit of comparison is a token-ledger line.** Its terms move against each other, tokens are not a fixed unit, price is not cost, and energy per token is undefined without a boundary (the token ledger; C2-C14 to C41). *Wrong if* a published figure proved invariant to tokeniser, latency target and boundary.
6. **Every figure carries a grade.** Specifications are E3, unaudited vendor-run tests E4, and independent evidence on decode at frontier scale is thin (grades and benchmarks; B16 to B18, B33 to B40). *Wrong if* unaudited and audited results were shown to agree as a rule.
7. **Peak FLOPS ranks compute-bound work and is a poor proxy for decode.** For decode the better cheap proxy is bandwidth plus capacity, itself a datasheet figure (the counter-position; A42, A45, A47, C13). *Wrong if* a measured decode ranking were predicted by peak FLOPS as well as by bandwidth plus capacity.

## What AI computes: matrices, operations and bytes

### Counting operations: 6ND and 2N

A transformer layer is mostly matrix multiplication. Attention is implemented with "highly optimized matrix multiplication code" ([203, Vaswani et al., 2017](29_references.md#source-203)), and the feed-forward and projection layers are matrix products with the weights. Pope et al. add that attention matmuls cost far fewer FLOPs per token than the weight matmuls for large models, yet can still account for a significant share of memory capacity and bandwidth cost, because the key-value cache is unique to each sequence ([202, Pope et al., 2022](29_references.md#source-202)).

The counting rules have a lineage that is often blurred. Kaplan et al. give the forward cost per token as about 2N + 2 n_layer n_ctx d_model, with N the non-embedding parameters, and, with the backward pass at about twice the forward pass, about 6N operations per training token ([208, Kaplan et al., 2020](29_references.md#source-208)). Hoffmann et al. call C = 6ND, with D training tokens, "the common approximation" ([209, Hoffmann et al., 2022](29_references.md#source-209)). The shorthand of 2N matmul FLOPs per token for inference is quoted by Pope et al., who cite Kaplan et al. ([202, Pope et al., 2022](29_references.md#source-202)); Kaplan et al. state the forward cost, not the shorthand. PaLM adds the attention term: 6N per training token plus 12LHQT, for L layers, H heads, head dimension Q and sequence length T ([207, Chowdhery et al., 2022](29_references.md#source-207)).

A consistency check uses a published figure. The Llama 3 authors report a 405B-parameter model trained on 15.6T tokens with 3.8 × 10^25 operations ([205, Llama Team, 2024](29_references.md#source-205)); 6 × 405 × 10^9 × 15.6 × 10^12 is 3.79 × 10^25 (the multiplication is the book's, E5; the paper does not say it used 6ND). Applying PaLM's attention term to the Llama 3 405B configuration (126 layers, 128 heads, head dimension 128, derived below) gives an attention share of about 7.7 per cent of training operations per token at a sequence length of 8,192 and about 57 per cent at 131,072; that is an upper bound with full attention and no causal discount, and Kaplan's term gives about 4.0 and 40 per cent (E5). The context term therefore decides when 6ND stops holding. For a mixture-of-experts model, N in 2N is the active parameter count.

### Arithmetic intensity and the roofline

Williams, Waterman and Patterson bound the attainable performance of a kernel by the lesser of the machine's peak floating-point performance and its peak memory bandwidth times the kernel's intensity ([201, Williams et al., 2009](29_references.md#source-201)):

attainable performance = min(peak performance, peak bandwidth × intensity)

The authors call the intensity "operational intensity", operations per byte of DRAM traffic after the cache hierarchy has filtered it, and deliberately distinguish it from "arithmetic intensity" ([201, Williams et al., 2009](29_references.md#source-201)). The machine learning literature uses arithmetic intensity for operations per byte of memory access, citing the same paper ([216, Dao et al., 2022](29_references.md#source-216)), and this book follows that usage, counting bytes moved to and from HBM. The **ridge point** is where the bandwidth roof meets the compute roof; its x-coordinate is the minimum intensity needed for peak performance ([201, Williams et al., 2009](29_references.md#source-201)). A kernel left of it is memory-bound, right of it compute-bound.

**A dense layer at two batch sizes.** Take a weight matrix of d × d applied to B tokens at once. It costs about 2Bd² operations. In 2-byte precision with the weights read once from HBM it moves about 2d² bytes, so the intensity is about B operations per byte: about 1 at batch 1 and about 256 at batch 256 (E5; activation traffic, on-chip reuse and sparsity ignored). Set against the ridge points of four data-centre accelerators, with inputs that are vendor specifications (E3) as of 2026-12-04 and quotients that are the book's arithmetic (E5):

| Accelerator (per module or GPU) | Dense BF16 peak, TFLOP/s | HBM bandwidth, TB/s | Ridge point, FLOP/byte | Share of peak reachable at batch 1 | At batch 256 | Source |
|---|---|---|---|---|---|---|
| AMD Instinct MI300X | 1,307.4 | 5.3 | 247 | 0.4% | 100% (above ridge) | [267, AMD, 2025](29_references.md#source-267) |
| NVIDIA H100 SXM | 989.5 | 3.35 | 295 | 0.3% | 86.7% | [261, NVIDIA, n.d.](29_references.md#source-261) |
| NVIDIA B200 (HGX B200, per GPU) | 2,250 | 8 | 281 | 0.4% | 91.0% | [262, NVIDIA, n.d.](29_references.md#source-262), [263, NVIDIA, n.d.](29_references.md#source-263) |
| AMD Instinct MI355X | 2,516.6 | 8 | 315 | 0.3% | 81.4% | [266, AMD, 2026](29_references.md#source-266) |

Four reading rules keep the table honest. NVIDIA prints its Tensor Core figures "with sparsity" (structured 2:4 sparsity), and the dense figure is half; NVIDIA says so in footnotes of its HGX B200, DGX B200 and GB200 pages ([262, NVIDIA, n.d.](29_references.md#source-262)), ([263, NVIDIA, n.d.](29_references.md#source-263)) and ([265, NVIDIA, n.d.](29_references.md#source-265)). The H100 page carries only the footnote "With sparsity" ([261, NVIDIA, n.d.](29_references.md#source-261)); the halving to 989.5 teraFLOPS is the book's arithmetic and agrees with the 989 trillion operations per second Epoch AI writes for the H100 ([269, You, 2025](29_references.md#source-269)). The HGX B200 figure of 36 PFLOPS is for a baseboard of eight GPUs ([262, NVIDIA, n.d.](29_references.md#source-262)), so the per-GPU 2.25 PFLOPS and the 8 TB/s (64 TB/s for the DGX B200 divided by eight) ([263, NVIDIA, n.d.](29_references.md#source-263)) are divisions by the book; NVIDIA's carbon footprint summary gives 62 TB/s instead ([264, NVIDIA, n.d.](29_references.md#source-264)), which would move the ridge point from 281 to 290. "B200" is not one number across form factors: the GB200 Superchip lists 2.5 PFLOPS dense per GPU ([265, NVIDIA, n.d.](29_references.md#source-265)), about 11 per cent above the HGX figure. The AMD figures are as recorded in the ledger from the AMD datasheets, which print dense and with-sparsity columns separately ([266, AMD, 2026](29_references.md#source-266)) and ([267, AMD, 2025](29_references.md#source-267)); no halving is assumed.

Three observations follow. At batch 1 every part reaches under half of one per cent of its dense peak: the layer is memory-bound by two orders of magnitude. At batch 256 three of the four parts remain below the ridge, so the batch that makes a dense layer compute-bound is about 250 to 315 tokens in one weight read; Erdil's model of inference economics gives the same threshold in batch terms (a preprint, E5) ([280, Erdil, 2025](29_references.md#source-280)). And the ridge point moved in opposite directions within the two vendors: from the H100 to the B200 dense BF16 peak rose by 2.27 times and bandwidth by 2.39, so the ridge fell by about 5 per cent; from the MI300X to the MI355X peak rose by 1.92 times and bandwidth by 1.51, so the ridge rose by about 27 per cent. This is BF16 only. At 1 byte per weight the intensity per token doubles, and the printed FP8 peaks of the H100 and the MI355X are twice their BF16 peaks ([261, NVIDIA, n.d.](29_references.md#source-261)) and ([266, AMD, 2026](29_references.md#source-266)), so the batch threshold is unchanged; FP4 is not examined. These are observations about peaks, not about delivered performance.

## The transformer in service: prefill, decode and the KV cache

A generative request has two phases that Pope et al. analyse separately because "the two phases have different performance characteristics" ([202, Pope et al., 2022](29_references.md#source-202)). In **prefill**, all input tokens are processed in one parallel forward pass. In **decode**, output tokens are generated one per sequential step, each depending on the one before. Self-attention needs O(1) sequential operations per layer where a recurrent layer needs O(n) ([203, Vaswani et al., 2017](29_references.md#source-203)); that holds across the input tokens of a prompt and not across output tokens, which must be produced in order. W2 Prefill therefore reuses every weight across many tokens at once, and W3 Decode only across the requests that happen to be batched together. Serving research names the latencies per phase: time to first token (TTFT) for prefill and time per output token (TPOT) for decode ([213, Zhong et al., 2024](29_references.md#source-213)), which Splitwise calls time between tokens, and it states that "despite state-of-the-art batching and scheduling, the token generation phase underutilizes compute resources" ([214, Patel et al., 2024](29_references.md#source-214)). Chapter 14 takes up the serving designs built on this split.

**The KV cache.** The keys and values of every layer must be held in memory throughout decoding, and the footprint "gives rise to a large amount of memory traffic to load the parameters and KV cache from high-bandwidth memory (HBM) into the compute cores for each step" ([202, Pope et al., 2022](29_references.md#source-202)). For a 500B-plus model with multihead attention at batch 512 and context 2,048, the cache is 3 TB, three times the parameters; at small batch the weight load dominates, and at 2,048 tokens or more with batch 512 or more the cache load dominates ([202, Pope et al., 2022](29_references.md#source-202)).

**Sizing it.** The cache per token is 2 (keys and values) × KV heads × head dimension × layers × bytes per element, the form the vLLM paper uses for OPT-13B ([204, Kwon et al., 2023](29_references.md#source-204)). The Llama 3 paper gives 32, 80 and 126 layers for the 8B, 70B and 405B models, each with 8 key-value heads, and model dimensions of 4,096, 8,192 and 16,384 with 32, 64 and 128 attention heads ([205, Llama Team, 2024](29_references.md#source-205)). The paper does not print the head dimension; 128 follows from dividing model dimension by heads and is the book's derivation. In 16-bit precision the per-token cache is 131,072 bytes (128 KiB), 327,680 bytes (320 KiB) and 516,096 bytes (504 KiB), and at the 131,072-token window the 405B cache is about 63 GiB per sequence (E5, excluding memory-management overhead and weights).

**Grouped-query attention.** The Llama 3 authors use grouped-query attention (GQA) with 8 key-value heads "to improve inference speed and to reduce the size of key-value caches during decoding" ([205, Llama Team, 2024](29_references.md#source-205)). GQA lets groups of query heads share one key head and one value head; the paper that introduced it states the saving of a factor H for multi-query attention ([206, Ainslie et al., 2023](29_references.md#source-206)), and H/G for G groups is the book's generalisation. With 128 key-value heads, which the 405B model does not have, its cache would be 16 times larger, about 1,008 GiB per 131,072-token sequence (hypothetical, E5). Even with GQA the cache is not small beside the weights: the 405B weights occupy 810 GB in BF16, and at 131,072 tokens the KV read of one sequence equals the weight read when about 12 sequences are batched (E5). Beyond that batch the cache, not the weights, sets the bytes moved per step.

**Scope of this arithmetic.** The figures cover multi-head and grouped-query attention with full-length 16-bit caches. DeepSeek-V3 uses Multi-head Latent Attention to make inference efficient ([212, DeepSeek-AI, 2024](29_references.md#source-212)); sliding-window attention, KV quantisation, prefix caching, offload and speculative decoding also change the bytes per step. No ledger row quantifies them, so they are outside the evidence of this chapter, and its sizes and break-even batches should not be carried to them.

**Mixture of experts.** In a sparsely-gated mixture-of-experts layer a trainable gating network selects a sparse combination of feed-forward sub-networks per input ([210, Shazeer et al., 2017](29_references.md#source-210)). Mixtral 8x7B routes each token to two of eight experts per layer, so a token has access to 47B parameters but uses 13B active (about 28 per cent) ([211, Jiang et al., 2024](29_references.md#source-211)); DeepSeek-V3 activates 37B of 671B (about 5.5 per cent) ([212, DeepSeek-AI, 2024](29_references.md#source-212)). The Mixtral authors state the consequence for hardware: active parameters set inference compute, serving memory is proportional to the total, and such models "are more suitable for batched workloads where one can reach a good degree of arithmetic intensity" ([211, Jiang et al., 2024](29_references.md#source-211)). In ledger terms N in 2N is the active count and the capacity requirement is the total.

### Worked example: roofline, KV-cache and the four tests

The script reproduces the ridge-point table, the KV sizes and the single decode case. Peaks are vendor specifications (E3), sizes follow the Llama 3 paper, and every result is a derived bound (E5).

```python
# Chapter 2 worked example. Peaks and sizes are vendor specifications (E3)
# or paper values; every result is a derived bound (E5), not a measurement.
parts = {  # name: (dense BF16 TFLOP/s, HBM TB/s)
    "MI300X":   (1307.4, 5.3),
    "H100 SXM": (1979 / 2, 3.35),       # printed 1,979 is "with sparsity"
    "B200":     (36000 / 2 / 8, 8.0),   # 36 PFLOPS sparse per 8-GPU board
    "MI355X":   (2516.6, 8.0),
}
for name, (peak, bw) in parts.items():
    # intensity of a dense layer in BF16 is about the batch size (FLOP/byte)
    print(f"{name:9s} ridge {peak / bw:4.0f}; share of peak at batch 1 "
          f"{min(peak, bw) / peak:.2%}, at batch 256 "
          f"{min(peak, 256 * bw) / peak:.1%}")

# KV cache per token = 2 (K, V) x kv_heads x head_dim x layers x bytes
def kv(layers, kv_heads=8, head_dim=128, nbytes=2):
    return 2 * kv_heads * head_dim * layers * nbytes
for name, layers in (("8B", 32), ("70B", 80), ("405B", 126)):
    print(name, kv(layers), "B/token;", kv(layers) * 131072 / 2**30, "GiB")
print("405B: batch where KV read = weight read:",
      2 * 405e9 / (kv(126) * 131072))

# One case through the four tests: Llama 3 8B, BF16, one H100 SXM,
# 8,192-token context, HBM fully usable (no overhead assumed).
peak, bw, hbm, n = 989.5e12, 3.35e12, 80e9, 8e9
w_bytes, kv_seq = 2 * n, kv(32) * 8192            # 16 GB; 1.07 GB per sequence
b_fit = int((hbm - w_bytes) // kv_seq)            # 1. fit: 59 sequences
t_mem = (w_bytes + b_fit * kv_seq) / bw           # 2. roofline: bytes per step
t_cmp = b_fit * 2 * n / peak                      #    arithmetic per step
rate = b_fit / t_mem                              # tokens/s per accelerator
print(b_fit, f"{t_mem*1e3:.1f} ms vs {t_cmp*1e3:.2f} ms;",
      f"{rate:,.0f} tok/s per GPU; {1/t_mem:.1f} tok/s per user")
# 3. fabric: one accelerator, no collectives. 4. site: 700 W chip TDP only
print(f"{700 / rate:.2f} J/token; {rate / 700 * 1e6:,.0f} tok/s per MW")
```

The output reproduces the table above, KV sizes of 128, 320 and 504 KiB per token (16, 40 and 63 GiB per 131,072-token sequence), a break-even batch of about 12 for the 405B model, and the case results used in the next section: 59 sequences by capacity, 23.7 ms of memory time against 0.95 ms of arithmetic, 2,491 tokens per second per accelerator, 42.2 per user, and 0.28 J per token at chip TDP. The bound ignores kernel overhead and activations, so a real system sits below it.

## Latency, throughput, utilisation and MFU

**Latency** is time per request, in two parts for generation, TTFT and TPOT, whose inverse is the decode speed one user sees. **Throughput** is output tokens per second summed over concurrent requests. **Utilisation** is the fraction of a named resource that is busy; this book uses it for floating-point throughput.

Model FLOPs utilisation (MFU), introduced in the PaLM paper, is observed throughput in tokens per second divided by the theoretical maximum of a system at peak FLOPs, where that maximum counts only the forward and backward operations the model needs, not rematerialisation ([207, Chowdhery et al., 2022](29_references.md#source-207)). Hardware FLOPs utilisation (HFU) counts what the hardware executes, recomputation included; the PaLM authors reject it as a cross-system metric because the count depends on system and compiler, and report 57.8 per cent HFU against 46.2 per cent MFU for PaLM 540B ([207, Chowdhery et al., 2022](29_references.md#source-207)). HFU is a different metric and is never quoted as MFU. Both divide by a vendor peak, so both inherit its precision and sparsity convention (E3).

The published training values are modest. PaLM 540B on 6,144 TPU v4 chips reached 46.2 per cent with the attention term and 45.7 per cent without it; the book reproduces the second from the paper's inputs, 238.3 thousand tokens per second × 6 × 540 × 10^9 over 275 × 10^12 × 6,144, which is 0.457. The same paper places GPT-3 at 21.3 per cent, Gopher at 32.5 and Megatron-Turing NLG 530B at 30.2, computed from other groups' reports ([207, Chowdhery et al., 2022](29_references.md#source-207)). Llama 3 405B on H100s is reported at 43 per cent on 8,192 GPUs, 41 on 16,384 and 38 at a sequence length of 131,072 on 16,384 ([205, Llama Team, 2024](29_references.md#source-205)); 430 teraFLOPs per GPU at 43 per cent implies a peak near 1,000, consistent with the 989.5 derived above. The highest training MFU in these sources is 46.2 per cent. These are published in papers (E2 as papers) but are the builders' own measurements of tuned runs on their own systems; they are a selection of best cases, and what fleet utilisation is in production is not in this chapter's evidence.

For inference the pattern is sharper. In Pope et al.'s Table 2 (PaLM 540B, 64 TPU v4 chips, 2,048-token context) prefill reaches 43 per cent at batch 1 and 76 per cent at batch 512, while decode reaches 14 per cent at batch 64 and 33 per cent at batch 512; "the MFU for decode is typically much lower than for prefill" ([202, Pope et al., 2022](29_references.md#source-202)). The low-latency columns use int8 weights and the high-throughput columns bfloat16, on Google's implementation. For PaLM 62B decode is at 8 per cent (batch 32) and 37 per cent (batch 512) and prefill at 36 and 73 ([202, Pope et al., 2022](29_references.md#source-202)). Smaller batches, needed for the lowest latency, "result in worse MFU, resulting in a higher total cost (in terms of chip-seconds or dollars) per token" ([202, Pope et al., 2022](29_references.md#source-202)). Against FasterTransformer on A100s, a 32-way tensor-parallel configuration reached at most 33 per cent MFU against 46 per cent for 16-way, attributed by the authors, hedged as "likely", to communication ([202, Pope et al., 2022](29_references.md#source-202)). None of this carries to GPUs without measurement.

## The binding constraint and the workload classes

For a system, a workload class and a stated operating point (model, precision, batch, context length, latency target), the **binding constraint** is the layer with the lowest attainable rate: the layer whose relaxation, with the others held constant, would raise token-ledger output at that point. It is never a property of a chip alone. Two senses must be kept apart. The roofline gives a kernel-level bound: a computed ceiling from compute or bandwidth. The deployment-level limits are capacity (does the model fit), fabric and site. A kernel can be compute-bound inside a fleet that the site limits. The four tests below are applied in this order of diagnosis; each returns an attainable rate, and the binding layer is the lowest.

| Test | Observable and unit | Returns |
|---|---|---|
| 1. Fit (capacity) | Bytes of weights plus KV cache at the operating batch and context (GB) against the HBM of the accelerators in one replica (GB) | L2 Memory (capacity) if it does not fit; otherwise the largest batch that fits |
| 2. Roofline | Arithmetic intensity at that batch (FLOP/byte) against the ridge point; attainable rate in tokens per second per accelerator | L1 Silicon above the ridge point; L2 Memory (bandwidth) below it |
| 3. Fabric | Time in collective communication per step against the larger of compute time and memory time (ms); fall of utilisation with scale | L3 Interconnect if communication time is the largest term; otherwise not binding. Not applicable to one accelerator |
| 4. Site | Tokens per second the provisioned power can sustain, which is power in watts divided by joules per token (tokens/s per MW is 10^6 divided by J per token), against the rate the accelerators can deliver | L4 Facility or L5 Energy if the power ceiling is the lowest rate |

The site test uses energy per token against provisioned power, because power is what a site is built and contracted in. A buyer on a public cloud or in colocation does not see the meter and reads the provisioned power, the PUE and any connection or capacity limit from the provider's or operator's disclosures, and marks the term as provider-reported (E4) or not stated. SemiAnalysis's continuous benchmark reports tokens per provisioned megawatt on a sum of thermal design power ([242, Chen et al., 2025](29_references.md#source-242)), a provisioned-power basis and not a metered one. Chapters 16 to 19 give the evidence for the site test; this chapter defines it and does not claim that L4 and L5 bind today.

**The method applied to one case.** Take Llama 3 8B in BF16 on one H100 SXM at a context of 8,192 tokens, decode (W3). All inputs are the specifications and sizes above; the results are bounds (E5) from the script in the worked example.

1. *Fit.* The weights take 16 GB of the 80 GB, and each sequence's cache is 1.07 GB (131,072 bytes per token × 8,192). With no overhead, 59 sequences fit. The batch of 256 of the earlier table cannot be held at this context on one H100: capacity binds before the roofline is reached.
2. *Roofline.* At batch 59 the step reads about 79 GB (weights plus caches), which takes 23.7 ms at 3.35 TB/s, against 0.95 ms of arithmetic. The intensity is far below the ridge point of 295: memory bandwidth (L2) sets the step. The bound is about 2,490 tokens per second per accelerator and 42 per user, above an 80 ms TPOT target (12.5 per second).
3. *Fabric.* One accelerator, no collectives: not applicable.
4. *Site.* At the 700 W maximum thermal design power of the module, which bounds chip power only ([261, NVIDIA, n.d.](29_references.md#source-261)), the chip-only energy is 0.28 J per token, or about 3.6 × 10^6 tokens per second per megawatt. A site conclusion needs the measured energy at the wall and the provisioned power, which this case does not have, so the test is left open.

The binding layer at this operating point is L2 Memory, capacity first and then bandwidth; the same chip at prefill would sit near the compute roof. The result is a table row, not a word.

| Class | Unit of work | What limits it (the book's working classification) | Latency sensitivity | Evidence in this chapter |
|---|---|---|---|---|
| W1 Train | One training step; a run of 6ND operations | L1 per chip at large batch. MFU of 21.3% to 46.2% leaves most of peak unattributed here; Llama 3 explains its fall from 43% to 41% by a smaller batch per data-parallel group, not by the fabric. L3 is not evidenced here | Time to train, hours to weeks; no per-token target | [207, Chowdhery et al., 2022](29_references.md#source-207), [205, Llama Team, 2024](29_references.md#source-205) |
| W2 Prefill | A forward pass over the input tokens | L1 at large batch (76% MFU, PaLM 540B); lower at batch 1 (43%) | TTFT, seconds | [202, Pope et al., 2022](29_references.md#source-202) |
| W3 Decode | One sequential step per output token | L2 by the roofline; observed on an H100 for 1.3B to 13B models (E1); PaLM 540B decode MFU of 14% to 33% is consistent with a memory limit and does not prove one | TPOT, tens of milliseconds (80 ms and 15 ms in the MLPerf DeepSeek-R1 tiers) | [202, Pope et al., 2022](29_references.md#source-202), [217, Recasens et al., 2025](29_references.md#source-217), [234, MLCommons, 2026](29_references.md#source-234) |
| W4 Retrieve and embed | Embedding of documents and queries, then vector search | Embedding has the character of W2; search is a memory-access workload (the book's classification, not evidenced here) | Bulk for indexing, interactive for query | Chapters 7 and 9 |
| W5 Perceive at the edge | Inference of a perception model at or near the sensor | Power and latency envelope at the site of use (the book's classification, not evidenced here) | Real time at the device | Chapter 7 |

Recasens et al. profiled an H100 serving models of 1.3B to 13B parameters under vLLM and found that "large-batch inference remains memory-bound, with most GPU compute capabilities underutilized due to DRAM bandwidth saturation as the primary bottleneck" ([217, Recasens et al., 2025](29_references.md#source-217)). The grade is E1, with limits: one GPU type, small models, an arXiv version without verified peer review. No independent study of decode utilisation for models of 70B or larger, or on non-NVIDIA hardware, was found for this chapter.

## The token ledger

### The terms

The **token ledger** is the set of quantities in which this book compares architectures. A ledger line is valid only when it states the model, the numerical precision, the context length (input and output) and the latency target at which it was obtained, together with an evidence grade and an as-of date. Chapter 15 holds the record; this section fixes the terms.

| Term | Unit | Boundary | Must be stated with it |
|---|---|---|---|
| Tokens per second per user | tokens/s for one request stream, the inverse of TPOT | One request, after the first token | Context length, concurrency at which it was measured |
| Tokens per second per accelerator | output tokens/s summed over users, divided by accelerators in the system under test | The accelerators counted (a GPU, a module, a package); host and fabric excluded | Whether prompt tokens are counted; the TTFT and TPOT limits met |
| Tokens per second per rack | the same, for the accelerators in one rack | The rack, including its fabric; not per-accelerator times count unless scaling is shown to be linear | The rack configuration and the parallelism used |
| Joules per token at the wall | J per generated token | AC power of the system under test at its wall input over a performance run | What the system contains (node, rack); measured or estimated |
| Joules per token at the meter | J per generated token | The utility meter of a facility: IT equipment plus cooling and power conversion | The PUE or overhead method and the year; for cloud or colocation, provider-reported or not stated |
| Euro per million tokens | € per 10^6 tokens, input and output separately | Cost to the operator: capital, energy, facility, staff; not the list price | The input-to-output mix, cost components, utilisation assumed, currency date |

**Scope of the unit.** Output tokens per second is the unit of W3. W2 is measured in input tokens per second and TTFT; W1 in training tokens per second per accelerator and time to train; W4 in documents or embeddings per second; W5 in inferences per second and joules per inference. This is the book's scope: the token ledger is the unit for generative W1 to W3, and W4 and W5 keep units of their own, set in Chapter 7. Workloads outside W1 to W5, such as HPC simulation, are outside the ledger.

"At the wall" follows the boundary of MLPerf Power, which measures the average AC power of the entire system at the wall and states that thermal design power or power-supply ratings "are not measured or validated by MLCommons" ([237, MLCommons, 2026](29_references.md#source-237)). "At the meter" follows the PUE boundary of the Green Grid white paper (E5): total facility energy, "measured at the utility meter" of a dedicated facility ([273, Avelar et al., 2012](29_references.md#source-273)).

The terms move against each other. NVIDIA's AIPerf documentation illustrates the trade-off between throughput per GPU and tokens per second per user for a 0.6B-parameter model and states that "you cannot optimize both metrics simultaneously" ([279, NVIDIA, 2026](29_references.md#source-279)). It is a vendor documentation example (E4); how it counts tokens is not defined in the ledger, so its numbers are not used here. Erdil's model derives the same trade-off for frontier models by theory (a preprint, E5) ([280, Erdil, 2025](29_references.md#source-280)).

### Tokens are not a fixed unit

A token count depends on the tokeniser and the language. Petrov et al. measured the same sentences, from the FLORES-200 corpus translated into 200 languages, and found tokenisation lengths that differ by up to 15 times, even for tokenisers trained for multilingual support ([274, Petrov et al., 2023](29_references.md#source-274)). Under the ChatGPT and GPT-4 tokeniser the premium over English was 1.60 for French, 1.58 for German, 1.58 for Swedish, 1.64 for Italian, 1.88 for Romanian and 2.64 for Bulgarian, and 15.05 for the extreme case of Shan; under the GPT-2 and RoBERTa tokenisers Swedish was 1.95 ([274, Petrov et al., 2023](29_references.md#source-274)), Appendix C. These are peer-reviewed measurements (E2) of 2023 tokenisers, so they show the effect and are not current values. For a European buyer the arithmetic is direct: a Swedish document that needs 1.58 times the tokens of its English equivalent costs 1.58 times as much under a per-token price. The ratio for the buyer's own corpus and the tokeniser of the model considered is a field of the records below.

Reasoning models add tokens that the user does not see. OpenAI documents that reasoning tokens are not visible through the API, occupy context-window space and "are billed as output tokens" ([275, OpenAI, n.d.](29_references.md#source-275)); Anthropic documents that thinking tokens are billed as output tokens and that the billed count does not match the visible count ([276, Anthropic, n.d.](29_references.md#source-276)); and Google documents that for Gemini thinking models "response pricing is the sum of output tokens and thinking tokens" ([277, Google, n.d.](29_references.md#source-277)). These are vendor documentation (E3), undated, for the named models. In Anthropic's own illustrative usage object 312 of 348 output tokens are thinking tokens; if the remaining 36 are the visible answer, the billed output is 9.7 times the visible output (E5; a documentation example, not an average).

### Price is not cost

A price list states what a provider charges. Anthropic's public list, in US dollars per million tokens as of 2026-12-04, gives for Claude Sonnet 5.5 $2 for base input, $10 for output and $0.10 for cache hits, and for Claude Opus 5.5 $4, $20 and $0.20; cache writes cost 1.25 or 2 times base input depending on duration ([278, Anthropic, n.d.](29_references.md#source-278)). The list says nothing of the provider's cost of serving, margin or subsidy. The price of an input token depends on whether it hits a cache, a property of the workload and not of the model; input and output are priced differently; and a blended price rests on an assumed mix, as Artificial Analysis's 7:2:1 ratio of cache-hit, input and output tokens ([245, Artificial Analysis, 2026](29_references.md#source-245)). That mix applied to the Sonnet 5.5 list gives $1.47 per million tokens, and an uncached 1:1 mix gives $6.00 (E5, the book's arithmetic): a fourfold difference from the mix alone. The ledger term is euro per million tokens as a cost, built in Chapter 21 from capital, energy, facility and utilisation; list prices appear in Chapter 15 only as a separately labelled series.

### Energy per token needs a boundary

Five published figures for the energy of AI computing look comparable and are not.

| Source | What was measured or estimated | Boundary | Figure | Grade |
|---|---|---|---|---|
| Google ([268, Elsworth et al., 2025](29_references.md#source-268)) | Median Gemini Apps text prompt, May 2025 | Comprehensive: active accelerators 0.14 Wh, host CPU and DRAM 0.06, idle capacity 0.02, data-centre overhead 0.02 | 0.24 Wh per prompt (864 J) | E4 (provider-reported; preprint) |
| Google ([268, Elsworth et al., 2025](29_references.md#source-268)), narrower method | The same prompt | Active accelerators only, sampled from the 10% most efficient data centres | 0.10 Wh | E4 |
| Epoch AI ([269, You, 2025](29_references.md#source-269)) | A typical GPT-4o query in ChatGPT, from public information | Node plus facility uplift: 1,500 W per H100 at 70% of peak power on average, 10% utilisation, 500 output tokens, 100B active parameters, all assumed | About 0.3 Wh per query; 2.16 J per output token (derived) | E5 |
| Luccioni et al. ([270, Luccioni et al., 2024](29_references.md#source-270)) | Text generation, 1,000 inferences per model, no batching | Node of 8 A100 GPUs measured with CodeCarbon, idle GPUs of the node included, no facility overhead | Median 0.042 kWh per 1,000 inferences (151 J each) | E2 (per ledger) |
| Patterson et al. ([271, Patterson et al., 2021](29_references.md#source-271)) | Training of GPT-3, arXiv version | The authors' estimate from reported processor power and PUE and an assumed system size | 1,287 MWh | E2 (per ledger; the authors' estimate) |

The Google paper states a fleetwide average PUE of 1.09, which agrees with its overhead term (9 per cent of the 0.22 Wh inside the IT boundary is 0.02 Wh, the book's check); it excludes external networking, end-user devices and training, and gives no token count for the median prompt, so no joules-per-token figure can be derived from it ([268, Elsworth et al., 2025](29_references.md#source-268)). The factor of 2.4 between 0.24 and 0.10 Wh differs in boundary (host, idle capacity and overhead add 0.10 Wh) and in sample (0.14 Wh for the accelerators in the comprehensive row against 0.10 Wh for the sampled efficient sites). Epoch's authors give a range of about 0.1 to 4 Wh per query under other assumptions ([269, You, 2025](29_references.md#source-269)). Luccioni et al. used no batching on A100 GPUs, which the book reads as understating the efficiency of production serving. The boundaries (accelerator only, node with idle devices, node with a facility uplift, comprehensive fleet) are the book's classification (E5) and must not be mixed.

PUE is the ratio of total facility energy to IT equipment energy, with an ideal approaching 1.0, and "is not a data center productivity metric" ([273, Avelar et al., 2012](29_references.md#source-273)); an accelerator running at low utilisation therefore leaves PUE unchanged (the book's inference). ISO/IEC 30134-2:2026 is the current standard that defines how PUE is measured, calculated and reported ([272, ISO/IEC, 2026](29_references.md#source-272)); its text is not open, and the formula here is taken from the white paper. *AI Environment*, Chapter 6, treats the footprint of a use and discusses the same Google figures, and its Chapters 5 and 10 treat the footprint of a model and the rebound of demand ([14, Nordqvist, 2026](29_references.md#source-14)). How European law treats compute and energy reporting is the subject of Chapter 22.

## Evidence grades

Every quantitative claim about a product carries one of five grades, and a chapter never states a figure at a higher grade than its source supports. The grade follows the type of document.

| Grade | Definition | Examples in this chapter |
|---|---|---|
| **E1 Independently measured** | A measurement by a party independent of the vendor under a published method (for example an audited MLPerf result, or a measurement by a customer or university with the method stated) | Recasens et al. on H100 decode; throughput measurements of continuous third-party benchmarks, with limits |
| **E2 Standard or peer-reviewed** | A standard, a regulator's text, a peer-reviewed paper | Williams et al.; MLPerf rules; Pope, PaLM and Llama 3 as papers, with the builder-reported limitation |
| **E3 Vendor specification** | A vendor's published specification or datasheet; peak figures are specifications, not results | The peak and bandwidth figures of the ridge-point table; price lists; vendor billing documentation |
| **E4 Vendor-reported result** | A vendor-reported performance, cost or efficiency claim, including a benchmark run by the vendor | Google's 0.24 Wh; the AIPerf example; vendor comparisons below; a vendor blog or technical post |
| **E5 Estimate** | An analyst, press or the book's own estimate | Epoch's 0.3 Wh; the Green Grid white paper; every quotient in this chapter |

Four rules of application. A peak is E3 whatever it is called, so MFU and a ridge point, which divide by it, rest on E3 inputs and the quotient is E5. A derived number takes the lowest grade of its inputs and E5 for the derivation. A builder's own measurement published in a peer-reviewed paper is E2 as a paper, with the builder-reported limitation stated, as for PaLM, Pope et al. and Llama 3; a preprint whose peer review is not confirmed is marked as a preprint and takes the ledger's grade. And where a measurement is independent and published in a reviewed venue, E1 describes the measurement and E2 the paper; the text states which it means. For MLPerf this book grades an audited result E1, an unaudited submission by the vendor of the system E4 (a benchmark run by the vendor), and MLCommons's description of its own method E2. Where a source says "vendor-reported" or "specification", so does the text.

## The benchmark landscape

### MLPerf

MLPerf is the benchmark suite of MLCommons and has a published method, rules and an audit step. The rules documents cited here are the master branches as retrieved on 2026-12-04; they carry no version tag, and the Inference rules already contain the v6.1 benchmarks. **Training** measures the time to train to a defined quality target ([231, Mattson et al., 2020](29_references.md#source-231)). The clock starts before the system touches the dataset and may not be paused, and the result is the mean of a benchmark-specific number of runs after dropping the highest and the lowest ([235, MLCommons, 2026](29_references.md#source-235)). MLCommons states that even this does not eliminate variance, which is very roughly ±2.5 per cent for imaging and ±5 per cent for other benchmarks ([238, MLCommons, 2026](29_references.md#source-238)). The quality targets of the LLM pretraining benchmarks are log-perplexity thresholds on C4, not production runs ([238, MLCommons, 2026](29_references.md#source-238)).

**Inference** has divisions, availability categories and scenarios. The Closed division "requires using pre-processing, post-processing, and model that is equivalent to the reference", allows calibration for quantisation and no retraining; the Open division allows arbitrary models, retraining included ([234, MLCommons, 2026](29_references.md#source-234)). The founding paper describes two divisions; the rules now list three, adding a Network division that inherits the Closed constraints and tests over a fabric, for the Datacenter suite only ([234, MLCommons, 2026](29_references.md#source-234)). MLCommons calls the Closed division the "apples-to-apples" comparison, so Open results are not comparable across submitters ([237, MLCommons, 2026](29_references.md#source-237)). The Closed accuracy requirement is typically 99 per cent of a reference score, for DeepSeek-R1 "99% of FP16 (exact match 81.9132%)" ([234, MLCommons, 2026](29_references.md#source-234)), which leaves a one per cent slack on the reference.

The **availability category** says whether a system could be bought. An *Available* system has available pricing, has shipped to at least one third party, has public evidence of availability and is "reasonably available" to further third parties by the submission date ([236, MLCommons, 2026](29_references.md#source-236)). A *Preview* system did not qualify at the previous submission but will in the next one after 140 days or by the next MLPerf submission date, whichever is later, and its results are invalidated if the Available follow-up is not published with equal or better performance, up to 2 per cent degradation accepted ([236, MLCommons, 2026](29_references.md#source-236)); *RDI* (research, development or internal) is the residual category. A Preview number is a commitment, not a result on shipped silicon.

The **scenario** says how load arrives. In *Server*, queries arrive by a Poisson process with a benchmark-specific latency constraint at the 99th percentile, and the metric is the maximum Poisson throughput supported; *Offline* sends all samples at once with no latency constraint, a best-case figure; *Single stream* and *Multistream* complete the set ([234, MLCommons, 2026](29_references.md#source-234)). The rules table has a row "Server/Interactive", and for DeepSeek-R1 Server is TTFT/TPOT of 2,000 ms and 80 ms and Interactive 1,500 ms and 15 ms ([234, MLCommons, 2026](29_references.md#source-234)); reading Interactive as the stricter variant of Server is the book's inference, since the rules do not define it in words. TPOT is an average interval, not a tail, and the limits are set by the working group per model, not by any buyer's service-level agreement ([234, MLCommons, 2026](29_references.md#source-234)).

**Audit, review and their limits.** Only Available submissions in the Closed division are auditable, and each round audits up to two: one at random and zero or one chosen by the review committee ([234, MLCommons, 2026](29_references.md#source-234)). Most results are therefore not audited, and Preview, RDI and Open results never are. Submissions also undergo a confidential review among the submitters before publication (the composition of the review committee was not verified for this chapter); that review is not an audit, which is why this book grades an unaudited submission E4. MLCommons acknowledges that "cherry-picking or unfairly advantaged submissions cannot always be conclusively proven" ([235, MLCommons, 2026](29_references.md#source-235)), that published results "are sometimes modified or invalidated" and that the rules, not its summary tables, are the source of truth ([237, MLCommons, 2026](29_references.md#source-237)). The founders gave no single score because "no weighting scheme is universally representative" and submitters may omit benchmarks ([231, Mattson et al., 2020](29_references.md#source-231)). Each row is one submitter on one software stack and platform ([238, MLCommons, 2026](29_references.md#source-238)), who may optimise the reference models through their own toolchain ([232, Reddi et al., 2020](29_references.md#source-232)): a result describes one configuration.

**The latest rounds, as of 2026-12-04.** *Observable.* MLPerf Inference v6.1, published on 16 September 2026, had a record 30 submitting organisations, added End-to-End RAG and Edge Agentic Inference tests, and MLCommons states that for DeepSeek-R1 the best per-accelerator Server result was 5.7 times better than in v5.1 a year earlier ([239, MLCommons, 2026](29_references.md#source-239)). That compares the best results of two rounds that mix hardware, software and categories; it is not the improvement of one system (E4). The release lists NVIDIA Rubin and Vera Rubin NVL72 in the Preview category and AMD Instinct MI350P among Available systems ([239, MLCommons, 2026](29_references.md#source-239)). The previous round, v6.0, was published on 1 April 2026 ([241, MLCommons, 2026](29_references.md#source-241)). MLPerf Training v6.1, published on 16 November 2026, had 24 organisations, 153 systems and 250 results, a largest system of 10,240 accelerators and 37 per cent of systems cloud-based ([240, MLCommons, 2026](29_references.md#source-240)); the release states that accelerators included, for the first time, NVIDIA Rubin-generation GPUs and the Google TPUv7 (Ironwood), without stating their availability category ([240, MLCommons, 2026](29_references.md#source-240)).

*Expected.* MLCommons states that "MLPerf Endpoints will replace Inference in our family of benchmarks for the datacenter" and that more than half of v6.1 submitters used the new API-centric harness ([239, MLCommons, 2026](29_references.md#source-239)); the form and date of Endpoints results were not found. *Expected, from the rules:* the Preview systems of v6.1 must qualify as Available by the next qualifying submission ([236, MLCommons, 2026](29_references.md#source-236)), which is observable only when those results appear. Whether continuous benchmarks take over the role of audited rounds is *speculation*; no source here addresses it.

### Power

MLPerf Power is optional. For Inference Datacenter it measures the average AC power of the whole system at the wall over the performance run ([237, MLCommons, 2026](29_references.md#source-237)). The inference method requires a SPEC-certified power meter, whereas for large training systems the method uses "a combination of hardware counters for compute and estimation for switching subsystems" ([233, Tschand et al., 2025](29_references.md#source-233)). The boundary is the system under test, not the data centre, and training-scale energy rests on telemetry and estimation, not on a wall meter.

### Independent continuous benchmarks

InferenceMAX, from SemiAnalysis, launched on 9 October 2025 as an open-source continuous benchmark. It uses random token sequences to avoid prefix caching, sweeps concurrency to trace the throughput-versus-interactivity frontier, takes configurations submitted by vendors, and reports throughput per GPU, cost per million tokens and tokens per provisioned megawatt ([242, Chen et al., 2025](29_references.md#source-242)). Its authors state its limits: "far from perfect", prefix caching and real datasets excluded, and wide expert parallelism with disaggregated prefill covered only for NVIDIA's rack-scale DeepSeek-R1 runs and not yet on multi-node 8-way systems; its cost rests on SemiAnalysis's own total-cost assumptions and its power on a sum of TDP, for which the authors note that "TDP is not the same as expected average power" ([242, Chen et al., 2025](29_references.md#source-242)). It is now named InferenceX, is Apache-2.0, runs continuously and argues that fixed-date benchmarks "quickly go stale"; the README is a project description, not a method specification, and the hardware is supplied by named vendors and cloud providers, a possible conflict of interest ([243, SemiAnalysis, 2026](29_references.md#source-243)). This book grades its throughput measurements E1, for the October 2025 method and with these limits, and its cost figures E5.

Artificial Analysis measures API endpoints rather than chips: time to first token, output speed and end-to-end latency, benchmarked every 6 hours from Google Cloud us-central1, as the mean of run medians over 5 days (methodology version 3.0.0, 3 November 2026) ([244, Artificial Analysis, 2026](29_references.md#source-244)). The hardware, batch and quantisation of a provider are the provider's choice and not always disclosed, and the times include network latency, so they depend on server location ([244, Artificial Analysis, 2026](29_references.md#source-244)). Epoch AI's database of over 500 GPU clusters is a compiled dataset that includes estimated cost and power draw, not a benchmark (E5) ([246, Epoch AI, 2026](29_references.md#source-246)).

### Vendor-run claims

Vendor comparisons are E4, and two documented conditions explain why they cannot be read on their headline. The first is a different software stack. On 14 December 2023 NVIDIA published H100 measurements with TensorRT-LLM and FP8 kernels (Llama 2 70B, 2,048 input and 128 output tokens) and stated that AMD's launch comparison had used vLLM and "did not use optimized software"; the MI300X bar in NVIDIA's chart was "inferred data based on AMD's claimed speedup" ([247, Salvator & Eassa, 2023](29_references.md#source-247)). This is one party's document in a two-sided dispute: AMD's reply could not be opened for this chapter, the ledger holds no AMD-originated claim to treat the same way, and the document does not give the precision AMD used; the software has also changed since.

The second is a headline ratio that rests on a different configuration. NVIDIA's Hot Chips 2024 slide claims "30x real-time MoE inference" for GB200 against H100 on a 1.8T-parameter mixture-of-experts model at a 50 ms token latency per GPU; the footnote states 8 air-cooled HGX H100 against 18 liquid-cooled GB200 Superchips in an NVL36, an input of 32,768 and an output of 1,024 tokens, a first-token latency of 5 s, and "Projected performance subject to change" ([248, Tirumala & Wong, 2024](29_references.md#source-248)). The conditions are disclosed, so this is a documented case and not an undisclosed one. The slide with the claim does not name the H100 precision; a later slide of the deck labels GB200 as FP4 and B200 and H200 as FP8, without stating that its series is the one of the 30x bar. It is not possible from the slide alone to say whether the ratio is like for like, and the book makes no claim about it.

### What each hides

| Source | Answers | Hides | Grade |
|---|---|---|---|
| MLPerf Training | Time to a quality target on a stated system | Production jobs; cost; most results unaudited; omitted benchmarks | E2 method; E1 audited or E4 result |
| MLPerf Inference | Throughput under a latency constraint at a stated accuracy | Real traffic mix, context mix, multi-turn state; Preview is not purchasable; one stack per row | E2 method; E1 audited or E4 result |
| MLPerf Power | Wall power of the system under test | Facility overhead; training power is estimated | E2 method |
| InferenceMAX and InferenceX | Throughput against interactivity on open workloads | Prefix caching, real data; costs on the author's assumptions; vendor-supplied hardware | E1 throughput, E5 cost |
| Artificial Analysis | Latency and speed of API endpoints | Which chip, batch and precision; network effects | E1 for endpoints |
| Vendor-run comparison | What the vendor chose to show | Baseline stack, precision, scope, availability | E4 |
| Peak specification | What the silicon could do at best | Everything that decides delivered rate | E3 |

### Practical guide: reading a vendor claim or benchmark result

*Purpose.* Convert a claim into a ledger line, or record why it cannot be converted. *Roles.* The architect who owns the evaluation, a procurement lead, and a second reader who was not involved in the first reading. The default below is to be adapted to a tender's rules.

1. **Classify the object.** Peak specification (E3), vendor-reported result (E4), audited or independent measurement (E1), published method or paper (E2), estimate (E5). Write the grade first.
2. **Fix the scope.** Chip, module, baseboard, node, rack or facility; NVIDIA's 36 PFLOPS for HGX B200 is per eight-GPU baseboard.
3. **Fix precision and sparsity.** Name the format and whether the figure is dense or with sparsity; halve only where the vendor's convention says so, and record it.
4. **Fix the workload.** Model, input and output lengths, batch or concurrency, TTFT and TPOT limits; map it to W1 to W5.
5. **Check the baseline.** Same stack, precision and scope on both sides? Available, Preview or RDI? Audited, and in which division?
6. **Check the boundary.** Energy at the wall or the meter, with or without cooling and idle devices; cost or price, at which utilisation and currency date.
7. **Reproduce the bound.** Compute the intensity and the roofline bound as in the worked example; a claim above the bound for its stated batch is an error or an unstated condition (mixture of experts and speculative decoding legitimately raise the bound).
8. **Record it.** Fill the claim card; a second reader repeats steps 2 to 7 from the card alone.

*Definition of done.* The card has no field empty (a field the source does not state is marked `not stated`, never guessed); the grade is assigned; the roofline bound has been recomputed by the second reader; and the result is either a ledger line or the reason it cannot be one. As an assumed default, a claim with two or more required fields marked `not stated` is not used in a decision.

The card below is filled in for the 30x claim discussed above. It illustrates the method on a documented claim and takes its values from the cited slide; it is not an assessment of the product.

```yaml
# Claim card (illustrative). Every value is taken from the cited source.
card:
  source: "NVIDIA, Hot Chips 2024 (source 248)"
  as_of: 2026-12-04
  claim: "30x real-time MoE inference, GB200 versus H100, per GPU"
  object: vendor-reported projection      # grade E4
  grade: E4
  status: "Projected performance subject to change"
scope:
  baseline: "8 HGX H100, air-cooled, 400 GB IB network"
  candidate: "18 GB200 Superchips, liquid-cooled, NVL36"
  compared_per: GPU
workload:
  model: "GPT-MoE-1.8T"
  workload_class: [W2, W3]                 # 32,768-token input, 50 ms token target
  input_tokens: 32768
  output_tokens: 1024
  first_token_latency_s: 5
  token_latency_ms: 50
precision:
  baseline: not stated                     # not named on the claim slide
  candidate: not stated                    # labels FP4/FP8 sit on another slide
  sparsity: not stated
software_stack:
  baseline: not stated
  candidate: not stated
availability:
  category: "projected, not a submitted result"
boundary:
  energy: not stated
  cost: not stated
tokeniser_ratio_measured: not applicable   # measure on own corpus for a purchase
roofline_bound_recomputed: false           # needs precision and active parameters, not on the slide
decision:
  convertible_to_ledger_line: false
  reason: "precision, stack, energy boundary not stated on the claim"
  fields_not_stated: 7                     # at or above the assumed threshold of 2
```

## The counter-position: peak FLOPS is a fair first-order proxy

The proxy deserves its best statement. For compute-bound work, delivered throughput is utilisation times peak, and utilisation is high on a well-tuned stack: Pope et al. reach 76 per cent MFU in large-batch prefill, and PaLM 46.2 per cent in training ([202, Pope et al., 2022](29_references.md#source-202)) and ([207, Chowdhery et al., 2022](29_references.md#source-207)). Published training utilisation spans a factor of about two (21.3 to 46.2 per cent) over four systems ([207, Chowdhery et al., 2022](29_references.md#source-207)). If utilisation varies little between systems, the ranking by peak is the ranking by delivered rate, and a peak is free to read from a datasheet while a benchmark is expensive. For prefill and large-batch training the evidence supports the proxy as a first screen.

It fails where bytes per second, not operations per second, set the rate. The evidence: decode MFU of 14 to 33 per cent for PaLM 540B against 76 per cent for prefill on the same chips ([202, Pope et al., 2022](29_references.md#source-202)); the independent H100 measurement of a memory-bound plateau ([217, Recasens et al., 2025](29_references.md#source-217)); and the statement that the smaller batch needed for latency lowers MFU and raises cost per token, so delivered throughput depends on the latency target and not on peak alone ([202, Pope et al., 2022](29_references.md#source-202)).

The rival proxy at its best is a two-number roofline plus capacity. Bandwidth is also a datasheet figure, and it is the better cheap predictor for decode: between the H100 and the MI300X dense BF16 peak differs by 1.32 times and HBM bandwidth by 1.58 times (E5, from the specifications), so a bandwidth-bound decode step ranks them 1.58 to 1 and peak says 1.32 to 1. Capacity adds a third number: 70B parameters in BF16 are about 140 GB, which one MI300X (192 GB) holds and one H100 (80 GB) does not (E5), from ([267, AMD, 2025](29_references.md#source-267)) and ([261, NVIDIA, n.d.](29_references.md#source-261)), and a replica that spans two chips pays for a fabric. The ledger holds no H200 specification, so the pairing is H100 and MI300X; a same-generation pairing is for Chapter 4. Between the H100 and the B200 the ratios are 2.27 and 2.39, close enough that a peak ranking gets nearly the same answer for the wrong reason. All three rankings are bounds, not measurements. What the ledger adds beyond the two numbers and capacity is the operating point: the latency target and batch at which the bound is reached, the precision, the software and the boundary. Whether the bound ranking matches measured token rankings, and whether the ledger improves on it, is tested in Chapters 4, 14 and 15; the proposition fails if a measured decode ranking is predicted by peak FLOPS as well as by bandwidth plus capacity.

## What this means

These conclusions are the book's own, drawn from the evidence above.

- Ask for the operating point before the number. A figure without model, precision, context length and TTFT and TPOT limits is not a ledger line, and cost per token and energy per token are comparable only for the same model, tokeniser, language and reasoning setting.
- Use peak operations to screen compute-bound work, bandwidth and capacity to screen decode, and neither to decide. The decision uses a ledger line graded E1 where one exists and the buyer's own measurement on its own workload where it does not.
- Demand a boundary for every energy and cost figure, and a currency date for every price.
- Grade before comparing. MLPerf has a published method, rules and an audit step, and most of its results are unaudited; continuous third-party benchmarks are open and also depend on vendor-supplied hardware. The grade says what the number is, not whether it is good.
- For the four parts compared, a decode step below the ridge point cannot go faster than bandwidth and capacity allow at that batch; this is arithmetic on specifications and says nothing of later parts.
- Treat T1 and T2 as supported in mechanism and open in ranking: the architecture-level evidence comes in Part II and Chapters 14 and 15.

### Across the usage modes

The usage modes of *AI Governance*, Chapter 2 ([2, Nordqvist, 2026](29_references.md#source-2)), describe how a model is used: **Mode 0 Ambient AI**, **Mode 1 Conversational assistants**, **Mode 2 Embedded workplace assistants**, **Mode 3 Agentic work tools**, **Mode 4 Built AI applications** and **Mode 5 Autonomous production agents**. The table is the book's reasoning about which workload classes and ledger terms each mode exposes. It is not measured demand, and "per call", "per task" and "per claim" are derived terms (tokens per unit of work times euro per token).

| Mode | Likely dominant classes | Ledger term most exposed | Reasoning (the book's) |
|---|---|---|---|
| Mode 0 Ambient AI | W2, W3 in short calls; W5 on devices | Euro per call, as a price | The organisation buys the capability inside a product and sees price, not the ledger |
| Mode 1 Conversational assistants | W3 at interactive latency | Tokens per second per user | A person reads as tokens arrive, so TPOT sets the experience |
| Mode 2 Embedded workplace assistants | W2 with long context, W4 | TTFT and euro per million tokens | Documents are long and retrieval-fed, so prefill and context dominate |
| Mode 3 Agentic work tools | W3, long context | Joules and euro per task | Multi-step runs, reasoning tokens billed as output, KV cache grows with the run |
| Mode 4 Built AI applications | W1 (small), W2 to W4 | The full ledger line | The organisation chooses model, precision, context and latency, and so the line |
| Mode 5 Autonomous production agents | W2 and W3 at volume | Euro per task and tokens per second per accelerator | Per-token latency matters less than per-step latency, which compounds across an agent loop; throughput and utilisation matter more |

### Nordvik Region and Hansa Mutual

*Illustrative, consistent with `docs/EXAMPLE_ORGANISATIONS.md`.* The table maps each organisation's work to the classes of this chapter. The classes cover AI compute; simulation and other workloads fall outside W1 to W5 and the token ledger.

| Organisation | Work | Class | Where it runs (per the profile) |
|---|---|---|---|
| Nordvik Region | Document and case-handling assistants; citizen-facing assistant | W2 and W3 at interactive latency | Regional shared-services platform and a public cloud contract |
| Nordvik Region | Retrieval over the authority's records | W4 | Same platforms |
| Nordvik Region | Imaging analysis in the regional hospitals | W5 at the modality | At the modality |
| Nordvik Region | Occasional fine-tuning of small models | W1, small | Same platforms |
| Nordvik Region | Simulation and model development of the Analytics and Optimisation Unit | Model development is W1; simulation is outside W1 to W5 | National or EuroHPC allocation |
| Hansa Mutual | Agents and assistants of claims and underwriting | W2 and W3 at volume | Commercial cloud inside the Union |
| Hansa Mutual | Regulated workloads on a fixed-size inference estate | W2 and W3 | Colocation space in Germany |
| Hansa Mutual | Training and fine-tuning for actuarial research and Group Quantitative Research | W1 | Research cluster |
| Hansa Mutual | Catastrophe-model workloads | Outside W1 to W5 | Research cluster |

The Hansa Mutual profile states no W4 or W5 work, and the table adds none. The records below are token-ledger targets in the book's TKL record type. Every value is an assumption set to show the fields, not a requirement from a user study and not a result; Chapter 15 supplies measured values and Chapter 24 uses the records in a decision. TKL-HM-0201 covers the claims agents on the commercial cloud, where the profile places them and where cost per claim handled is the constraint; the colocation estate for regulated workloads would take its own record, not shown.

```yaml
# TKL-NR-0201 (illustrative). Targets, not results. All values assumed.
id: TKL-NR-0201
organisation: Nordvik Region
status: illustrative
as_of: 2026-12-04
workload:
  class: [W2, W3]
  use: citizen-facing assistant at interactive latency
model: "open-weight dense decoder-only, about 70B parameters (assumption)"
precision: FP8 weights, BF16 activations (assumption)
context:
  input_tokens_p95: 6000
  output_tokens_p95: 400          # reasoning tokens: none, non-reasoning model
  input_to_output_mix: "15:1"     # tokens, per request
latency_targets:
  ttft_ms_p95: 2000               # assumed
  tpot_ms_p95: 80                 # assumed; MLPerf TPOT is an average interval
throughput_targets:
  tokens_per_s_per_user_min: 12.5     # 1000 / 80 ms
  tokens_per_s_per_accelerator: to_be_measured
energy_targets:
  joules_per_token_wall: to_be_measured
  joules_per_token_meter: "provider-reported if available, else not stated"
  boundary: "cloud service; facility not observable by the buyer"
cost_target:                          # placeholders, a cost target not a price
  euro_per_million_tokens_input: 1.00
  euro_per_million_tokens_output: 4.00
  currency_date: 2026-12-04
tokeniser:
  language: Swedish
  tokens_per_1000_words: to_be_measured_on_own_corpus
required_evidence: "E1, or E4 plus a test on the region's own prompts"
review_when: "model or provider changes, or one generation after as_of"
```

```yaml
# TKL-HM-0201 (illustrative). Targets, not results. All values assumed.
id: TKL-HM-0201
organisation: Hansa Mutual
status: illustrative
as_of: 2026-12-04
workload:
  class: [W2, W3]
  use: claims-handling agents
  site: commercial cloud inside the Union   # colocation estate: separate record
model: "open-weight mixture of experts, 100B total, 20B active (assumption)"
precision: FP8 (assumption)
context:
  input_tokens_p95: 30000          # per call
  output_tokens_p95: 1500          # per call, reasoning tokens included
  calls_per_claim: 5               # assumption
  input_to_output_mix: "20:1"      # tokens, per call
latency_targets:
  ttft_ms_p95: 5000
  tpot_ms_p95: 150                 # assumed; MLPerf TPOT is an average interval
throughput_targets:
  tokens_per_s_per_user_min: 6.7
energy_targets:
  joules_per_token_wall: not_stated    # provider-reported if available
  joules_per_token_meter: not_stated
  boundary: "cloud service; facility not observable by the group"
cost_target:                           # placeholders, a cost target not a price
  euro_per_million_tokens_input: 1.00
  euro_per_million_tokens_output: 5.00
  tokens_per_claim_input: 150000       # 5 calls x 30,000
  tokens_per_claim_output: 7500        # 5 calls x 1,500
  euro_per_claim_ceiling: 0.20         # 0.15 x 1.00 + 0.0075 x 5.00 = 0.1875
  currency_date: 2026-12-04
required_evidence: "E1 or an audited result for the chosen service; own test"
review_when: "model, tariff, or provider changes"
```

Tokens per claim convert euro per million tokens into euro per claim, the commercial constraint of the Hansa Mutual profile; its regulatory constraints are the subject of Chapter 22.

## Summary

This chapter fixed the vocabulary and the method of the book. The work of a dense model is counted in operations (about 2N per token forward, 6N per training token) and in bytes, and the arithmetic intensity, set against the ridge point of the machine, names the kernel-level bound. The binding constraint was defined once, as the layer with the lowest attainable rate at a stated operating point, and found by four tests in order, fit, roofline, fabric and site, shown end to end on one decode case that ends at L2 Memory, capacity first and then bandwidth. The two phases of inference have opposite ratios, so W2 Prefill and W3 Decode are different workloads on the same chip, and published MFU (8 to 76 per cent across phases, 21.3 to 46.2 per cent in training) shows how far delivered work lies from peak.

The token ledger was set out term by term with units and boundaries. A line is meaningful only at a stated model, precision, context length and latency target; its terms move against each other; tokens are not a fixed unit across tokenisers, languages or reasoning settings; price is not cost; and the 2.4 times between two published energy figures of one paper differs in boundary and in sample. Five grades attach to every figure, with peak always E3 and the book's quotients E5. Most MLPerf results are not audited, Preview results are not purchasable products, continuous benchmarks depend on vendor-supplied hardware, and a vendor comparison needs a stated baseline, precision and scope before it can be read.

For the tests of the thesis, the position is the same for T1 and T2: the mechanism is supported and the ranking is open. For **T1 (fit beats rank)** the mechanism is that the same chip is compute-bound in prefill and memory-bound in decode and the fit depends on batch, context, latency and precision; whether architectures rank differently by workload class is for Chapters 4 to 8 and 14. For **T2 (the token ledger is the unit)** the mechanism is shown with specification bounds: peak ranks compute-bound work tolerably, and for decode a bandwidth-and-capacity bound ranks the MI300X and the H100 differently from peak (1.58 against 1.32). Whether bound rankings match measured token rankings, and whether the ledger improves on the two-number proxy, is tested in Chapters 4, 14 and 15; T2 would be shown wrong by a measured decode ranking that peak FLOPS predicts as well as bandwidth and capacity do. **T0 (the binding constraint moves)** gains its vocabulary and an observation about BF16 peaks: the ridge point fell about 5 per cent within NVIDIA and rose about 27 per cent within AMD while peak rose by 1.9 to 2.3 times, which neither confirms nor refutes movement; whether the constraint moves to L3, L4 and L5 is open for Parts III and V.

Chapter 3 turns from method to history and asks how the hardware came to be what it is: the end of free speedup, the move to accelerators, and the generations that later chapters use without repeating.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
3. **Williams, S., Waterman, A. and Patterson, D. (2009).** *Roofline: An insightful visual performance model for multicore architectures.* Communications of the ACM, 52(4), April 2009, doi:10.1145/1498765.1498785. ([201, Williams et al., 2009](29_references.md#source-201))
4. **Pope, R., Douglas, S., Chowdhery, A., Devlin, J., Bradbury, J., Levskaya, A., Heek, J., Xiao, K., Agrawal, S. and Dean, J. (2022).** *Efficiently Scaling Transformer Inference.* arXiv:2211.05102 (v1, 9 November 2022). ([202, Pope et al., 2022](29_references.md#source-202))
5. **Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. and Polosukhin, I. (2017).** *Attention Is All You Need.* 31st Conference on Neural Information Processing Systems (NIPS 2017); arXiv:1706.03762 (v7, 2 August 2023). ([203, Vaswani et al., 2017](29_references.md#source-203))
6. **Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J. E., Zhang, H. and Stoica, I. (2023).** *Efficient Memory Management for Large Language Model Serving with PagedAttention.* Proceedings of SOSP '23, Koblenz, Germany, 23-26 October 2023; arXiv:2309.06180. ([204, Kwon et al., 2023](29_references.md#source-204))
7. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783 (v3, 23 November 2024). ([205, Llama Team, 2024](29_references.md#source-205))
8. **Ainslie, J., Lee-Thorp, J., de Jong, M., Zemlyanskiy, Y., Lebrón, F. and Sanghai, S. (2023).** *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints.* arXiv:2305.13245 (v3, 23 December 2023). ([206, Ainslie et al., 2023](29_references.md#source-206))
9. **Chowdhery, A., Narang, S., Devlin, J. et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* arXiv:2204.02311 (v5, 5 October 2022). ([207, Chowdhery et al., 2022](29_references.md#source-207))
10. **Kaplan, J., McCandlish, S. et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361 (v1, 23 January 2020). ([208, Kaplan et al., 2020](29_references.md#source-208))
11. **Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556 (v1, 29 March 2022). ([209, Hoffmann et al., 2022](29_references.md#source-209))
12. **Shazeer, N., Mirhoseini, A., Maziarz, K., Davis, A., Le, Q., Hinton, G. and Dean, J. (2017).** *Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.* arXiv:1701.06538 (v1, 23 January 2017; ICLR 2017 submission). ([210, Shazeer et al., 2017](29_references.md#source-210))
13. **Jiang, A. Q., Sablayrolles, A., Roux, A., Mensch, A. et al. (2024).** *Mixtral of Experts.* arXiv:2401.04088 (v1, 8 January 2024). ([211, Jiang et al., 2024](29_references.md#source-211))
14. **DeepSeek-AI (2024).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437 (v2, 18 February 2025). ([212, DeepSeek-AI, 2024](29_references.md#source-212))
15. **Zhong, Y., Liu, S., Chen, J., Hu, J., Zhu, Y., Liu, X., Jin, X. and Zhang, H. (2024).** *DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving.* 18th USENIX Symposium on Operating Systems Design and Implementation (OSDI '24), Santa Clara, CA; arXiv:2401.09670 (v3, 6 June 2024). ([213, Zhong et al., 2024](29_references.md#source-213))
16. **Patel, P., Choukse, E., Zhang, C., Shah, A., Goiri, I., Maleki, S. and Bianchini, R. (2024).** *Splitwise: Efficient Generative LLM Inference Using Phase Splitting.* ISCA 2024; arXiv:2311.18677 (v2, 20 May 2024). ([214, Patel et al., 2024](29_references.md#source-214))
17. **Dao, T., Fu, D. Y., Ermon, S., Rudra, A. and Re, C. (2022).** *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.* arXiv:2205.14135 (v2, 23 June 2022). ([216, Dao et al., 2022](29_references.md#source-216))
18. **Recasens, P. G., Agullo, F., Zhu, Y., Wang, C., Lee, E. K., Tardieu, O., Torres, J. and Berral, J. Ll. (2025).** *Mind the Memory Gap: Unveiling GPU Bottlenecks in Large-Batch LLM Inference.* arXiv:2503.08311 (v2, 11 July 2025). ([217, Recasens et al., 2025](29_references.md#source-217))
19. **Mattson, P., Cheng, C., Coleman, C., et al. (2020).** *MLPerf Training Benchmark.* Proceedings of the 3rd MLSys Conference, Austin, TX (arXiv:1910.01500v3). ([231, Mattson et al., 2020](29_references.md#source-231))
20. **Reddi, V. J., Cheng, C., Kanter, D., Mattson, P., et al. (2020).** *MLPerf Inference Benchmark.* ISCA 2020 (arXiv:1911.02549v2). ([232, Reddi et al., 2020](29_references.md#source-232))
21. **Tschand, A., Rajan, A. T. R., Idgunji, S., et al. (2025).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from Microwatts to Megawatts for Sustainable AI.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA) (arXiv:2410.12032v2). ([233, Tschand et al., 2025](29_references.md#source-233))
22. **MLCommons (2026).** *MLPerf Inference Rules* (inference_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/inference_policies. ([234, MLCommons, 2026](29_references.md#source-234))
23. **MLCommons (2026).** *MLPerf Training Rules* (training_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/training_policies. ([235, MLCommons, 2026](29_references.md#source-235))
24. **MLCommons (2026).** *MLPerf Submission Rules* (submission_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/policies. ([236, MLCommons, 2026](29_references.md#source-236))
25. **MLCommons (2026).** *Benchmark MLPerf Inference: Datacenter, MLCommons V6.1.* MLCommons. ([237, MLCommons, 2026](29_references.md#source-237))
26. **MLCommons (2026).** *MLPerf Training Benchmark Suite Results.* MLCommons. ([238, MLCommons, 2026](29_references.md#source-238))
27. **MLCommons (2026).** *MLCommons Sets Participation Record with New MLPerf Inference v6.1 Benchmark Results* (16 September 2026). MLCommons. ([239, MLCommons, 2026](29_references.md#source-239))
28. **MLCommons (2026).** *MLCommons Releases MLPerf Training v6.1 Results, Spotlighting Recent Advances in AI Training* (16 November 2026). MLCommons. ([240, MLCommons, 2026](29_references.md#source-240))
29. **MLCommons (2026).** *MLPerf Inference v6.0 Results* (1 April 2026). MLCommons. ([241, MLCommons, 2026](29_references.md#source-241))
30. **Chen, K., Patel, D., Nishball, D., et al. (2025).** *InferenceMAX open source inference benchmarking* (9 October 2025; paywalled newsletter, excerpt read). SemiAnalysis. ([242, Chen et al., 2025](29_references.md#source-242))
31. **SemiAnalysis (2026).** *InferenceX (formerly InferenceMAX): README, repository SemiAnalysisAI/InferenceX* (main branch, as retrieved). GitHub. ([243, SemiAnalysis, 2026](29_references.md#source-243))
32. **Artificial Analysis (2026).** *Artificial Analysis Language Model API Performance Benchmarking Methodology* (version 3.0.0, 3 November 2026). Artificial Analysis. ([244, Artificial Analysis, 2026](29_references.md#source-244))
33. **Artificial Analysis (2026).** *Artificial Analysis Benchmarking Methodology.* Artificial Analysis. ([245, Artificial Analysis, 2026](29_references.md#source-245))
34. **Epoch AI (2026).** *GPU clusters documentation.* Epoch AI. ([246, Epoch AI, 2026](29_references.md#source-246))
35. **Salvator, D. and Eassa, A. (2023).** *Achieving Top Inference Performance with the NVIDIA H100 Tensor Core GPU and NVIDIA TensorRT-LLM* (14 December 2023). NVIDIA Technical Blog. ([247, Salvator & Eassa, 2023](29_references.md#source-247))
36. **Tirumala, A. and Wong, R. (2024).** *NVIDIA Blackwell Platform: Advancing Generative AI and Accelerated Computing* (presentation slides). Hot Chips 2024 (Hot Chips 36), Day 1. ([248, Tirumala & Wong, 2024](29_references.md#source-248))
37. **NVIDIA (n.d.).** *NVIDIA H100 Tensor Core GPU* (product page with the specifications table for H100 SXM and H100 NVL). NVIDIA Corporation. ([261, NVIDIA, n.d.](29_references.md#source-261))
38. **NVIDIA (n.d.).** *NVIDIA HGX Platform* (product page with the specifications tables for HGX B200, HGX B300 and HGX Rubin NVL8). NVIDIA Corporation. ([262, NVIDIA, n.d.](29_references.md#source-262))
39. **NVIDIA (n.d.).** *NVIDIA DGX B200* (product page with the system specifications). NVIDIA Corporation. ([263, NVIDIA, n.d.](29_references.md#source-263))
40. **NVIDIA (n.d.).** *Product Carbon Footprint (PCF) Summary for NVIDIA HGX B200* (datasheet). NVIDIA Corporation. ([264, NVIDIA, n.d.](29_references.md#source-264))
41. **NVIDIA (n.d.).** *NVIDIA GB200 NVL72* (product page with the specifications table for GB200 NVL72 and the GB200 Grace Blackwell Superchip). NVIDIA Corporation. ([265, NVIDIA, n.d.](29_references.md#source-265))
42. **AMD (2026).** *AMD Instinct MI355X GPU* (datasheet, document LE-92703-00-A, 9/26). Advanced Micro Devices, Inc. ([266, AMD, 2026](29_references.md#source-266))
43. **AMD (2025).** *AMD Instinct MI300X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([267, AMD, 2025](29_references.md#source-267))
44. **Elsworth, C., Huang, K., Patterson, D., Schneider, I., Sedivy, R., Goodman, S., Townsend, B., Ranganathan, P., Dean, J., Vahdat, A., Gomes, B. and Manyika, J. (2025).** *Measuring the environmental impact of delivering AI at Google Scale.* arXiv:2508.15734, submitted 21 August 2025. ([268, Elsworth et al., 2025](29_references.md#source-268))
45. **You, J. (2025).** *How much energy does ChatGPT use?* Epoch AI, Gradient Updates, 7 February 2025. ([269, You, 2025](29_references.md#source-269))
46. **Luccioni, A.S., Jernite, Y. and Strubell, E. (2024).** *Power Hungry Processing: Watts Driving the Cost of AI Deployment?* In: Proceedings of the ACM Conference on Fairness, Accountability, and Transparency (FAccT '24), Rio de Janeiro, 3 to 6 June 2024 (arXiv:2311.16863, v3 of 15 October 2024). ([270, Luccioni et al., 2024](29_references.md#source-270))
47. **Patterson, D., Gonzalez, J., Le, Q., Liang, C., Munguia, L.-M., Rothchild, D., So, D., Texier, M. and Dean, J. (2021).** *Carbon Emissions and Large Neural Network Training.* arXiv:2104.10350, submitted 21 April 2021. ([271, Patterson et al., 2021](29_references.md#source-271))
48. **ISO/IEC (2026).** *ISO/IEC 30134-2:2026 Information technology, Data centres key performance indicators, Part 2: Power usage effectiveness (PUE)*, edition 2, January 2026. International Organization for Standardization. ([272, ISO/IEC, 2026](29_references.md#source-272))
49. **Avelar, V., Azevedo, D. and French, A. (eds) (2012).** *PUE: A Comprehensive Examination of the Metric.* The Green Grid, White Paper #49. ([273, Avelar et al., 2012](29_references.md#source-273))
50. **Petrov, A., La Malfa, E., Torr, P.H.S. and Bibi, A. (2023).** *Language Model Tokenizers Introduce Unfairness Between Languages.* Advances in Neural Information Processing Systems 36 (NeurIPS 2023), arXiv:2305.15425. ([274, Petrov et al., 2023](29_references.md#source-274))
51. **OpenAI (n.d.).** *Reasoning models* (API guide). OpenAI. ([275, OpenAI, n.d.](29_references.md#source-275))
52. **Anthropic (n.d.).** *Steering thinking* (Claude API documentation, section Pricing). Anthropic. ([276, Anthropic, n.d.](29_references.md#source-276))
53. **Google (n.d.).** *Gemini thinking* (Gemini API documentation, section Pricing). Google. ([277, Google, n.d.](29_references.md#source-277))
54. **Anthropic (n.d.).** *Pricing* (Claude API documentation). Anthropic. ([278, Anthropic, n.d.](29_references.md#source-278))
55. **NVIDIA (2026).** *AIPerf: Comprehensive LLM Benchmarking* (documentation page, presentation of 13 November 2025, updated 2 February 2026). NVIDIA Corporation. ([279, NVIDIA, 2026](29_references.md#source-279))
56. **Erdil, E. (2025).** *Inference economics of language models.* Epoch AI, arXiv:2506.04645 (v1), submitted 5 June 2025. ([280, Erdil, 2025](29_references.md#source-280))
