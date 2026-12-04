# Foundations: what AI computes, and how to measure it {#foundations}

Every later chapter of this book compares hardware, and every comparison needs a shared vocabulary and a shared rule for deciding what a number means. This chapter supplies both. It defines the **binding constraint**, the layer among **L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility** and **L5 Energy** (the five layers of Chapter 1) that limits a given system or generation now. It defines the workload classes **W1 Train**, **W2 Prefill**, **W3 Decode**, **W4 Retrieve and embed** and **W5 Perceive at the edge**, the **token ledger**, and the evidence grades **E1 Independently measured** to **E5 Estimate**. It then applies them to the benchmarks and claims a buyer is actually shown. The chapter tests T1 (fit beats rank) and T2 (the token ledger is the unit) most directly, and supplies the vocabulary for T0 (the binding constraint moves), which Parts II to V test with evidence.

*Research question: What must a buyer or an architect count, and state, before a statement about the speed, energy or cost of AI hardware can be compared with another?*

*Answer in brief: Two counts, operations and bytes, and their ratio decide which resource limits a workload, and the two phases of inference have opposite ratios, so no single figure per chip describes both. A comparison is meaningful only as a token-ledger line at a stated model, precision, context length and latency target, with a boundary for energy and cost and an evidence grade. Peak operations per second rank compute-bound work tolerably and mislead for decode.*

![Method of the book: from workload class to binding constraint to a graded token-ledger line](images/diagram_02_foundations.png)

*Figure 2.1: The method of this chapter. A workload class has an arithmetic intensity that, set against the ridge point of the machine, names the first binding layer; the later tests widen the scope to the fabric and the site; the result is a token-ledger line with an evidence grade.*

## The argument in brief

Seven propositions carry the chapter, each supported in the section named and traceable to the claims ledger (`research/claims_02.md`).

1. **Two counts decide the rate.** A dense decoder-only model needs about 2N operations per token forward and about 6N per training token, and the ratio of operations to bytes moved, the arithmetic intensity, decides whether arithmetic or memory limits a kernel.
2. **The phases of inference have opposite ratios.** Prefill reuses each weight across many tokens and can be compute-bound; decode reads the weights and the KV cache once per token and is memory-bound at interactive batch sizes.
3. **Utilisation is a result and peak is not.** Published utilisation runs from 8 to 76 per cent with phase, batch and scale, against a vendor peak.
4. **The binding constraint belongs to a system, a workload class and an operating point**, and three tests in order find it: roofline, fabric, site.
5. **The unit of comparison is a token-ledger line.** Its terms move against each other, tokens are not a fixed unit, price is not cost, and energy per token is undefined without a boundary.
6. **Every figure carries a grade.** Specifications are E3, vendor-run tests are E4 unless audited, and independent evidence on decode at frontier scale is thin.
7. **Peak FLOPS is a fair proxy for compute-bound work and a poor one for decode.**

## What AI computes: matrices, operations and bytes

### Counting operations: 6ND and 2N

A transformer layer is mostly matrix multiplication. Attention is implemented with "highly optimized matrix multiplication code" ([203, Vaswani et al., 2017](29_references.md#source-203)), and the feed-forward and projection layers are matrix products with the weights. Pope et al. add that attention matmuls cost far fewer FLOPs per token than the weight matmuls for large models, yet can still account for a significant share of memory capacity and bandwidth cost, because the key-value cache is unique to each sequence ([202, Pope et al., 2022](29_references.md#source-202)).

The counting rules have a lineage that is often blurred. Kaplan et al. give the forward cost per token as about 2N + 2 n_layer n_ctx d_model, with N the non-embedding parameters, and, with the backward pass at about twice the forward pass, about 6N operations per training token; the context term is small when d_model exceeds n_ctx/12 ([208, Kaplan et al., 2020](29_references.md#source-208)). Hoffmann et al. call C = 6ND, with D training tokens, "the common approximation" and find their detailed count differs from it very little ([209, Hoffmann et al., 2022](29_references.md#source-209)). The shorthand of 2N matmul FLOPs per token for inference is quoted in that form by Pope et al., who cite Kaplan et al. ([202, Pope et al., 2022](29_references.md#source-202)); Kaplan et al. state the forward cost, not the shorthand. PaLM's appendix adds the attention term: 6N per training token plus 12LHQT, for L layers, H heads, head dimension Q and sequence length T ([207, Chowdhery et al., 2022](29_references.md#source-207)).

A consistency check uses a published figure. The Llama 3 authors report a 405B-parameter model trained on 15.6T tokens with 3.8 × 10^25 operations ([205, Llama Team & AI @ Meta, 2024](29_references.md#source-205)); 6 × 405 × 10^9 × 15.6 × 10^12 is 3.79 × 10^25 (the multiplication is the book's, E5; the paper does not say it used 6ND). Applying the PaLM attention term to the Llama 3 405B configuration (126 layers, 128 heads, head dimension 128, derived below) gives an attention share of about 7.7 per cent of training operations per token at a sequence length of 8,192 and about 57 per cent at 131,072, counting full attention with no causal discount (E5). The rule holds for dense transformers in the range studied ([209, Hoffmann et al., 2022](29_references.md#source-209)), and the context term decides when it stops holding. For a mixture-of-experts model, N in 2N is the active parameter count. Training costs three forward passes per token, so training and serving compute are equal when the tokens served reach 3D, 46.8 × 10^12 for the Llama 3 405B figures, ignoring attention (E5).

### Arithmetic intensity and the roofline

Williams, Waterman and Patterson bound the attainable performance of a kernel by the lesser of the machine's peak floating-point performance and its peak memory bandwidth times the kernel's intensity ([201, Williams et al., 2009](29_references.md#source-201)):

attainable performance = min(peak performance, peak bandwidth × intensity)

The authors call the intensity "operational intensity", operations per byte of DRAM traffic after the cache hierarchy has filtered it, and deliberately distinguish it from "arithmetic intensity" ([201, Williams et al., 2009](29_references.md#source-201)). The machine learning literature uses arithmetic intensity for operations per byte of memory access, citing the same paper ([216, Dao et al., 2022](29_references.md#source-216)), and this book follows that usage, counting bytes moved to and from HBM. The **ridge point** is where the bandwidth roof meets the compute roof; its x-coordinate is the minimum intensity needed for peak performance ([201, Williams et al., 2009](29_references.md#source-201)). A kernel left of it is memory-bound, right of it compute-bound.

Bytes matter in energy as well as time. Horowitz's 2014 survey, for a 45 nm process at 0.9 V, gives a 32-bit floating-point multiply at 3.7 pJ and a 64-bit DRAM access at 1.3 to 2.6 nJ, a ratio of about 350 to 700 (the book's division, E5) ([215, Horowitz, 2014](29_references.md#source-215)). Only the order of magnitude is used here. Software changes effective intensity: FlashAttention reports a 7.6 times speed-up of the attention computation on GPT-2 by not writing the full attention matrix to HBM, against an unfused baseline and not end to end ([216, Dao et al., 2022](29_references.md#source-216)).

**A dense layer at two batch sizes.** Take a weight matrix of d × d applied to B tokens at once. It costs about 2Bd² operations. In 2-byte precision with the weights read once from HBM it moves about 2d² bytes, so the intensity is about B operations per byte: about 1 at batch 1 and about 256 at batch 256 (E5; activation traffic, on-chip reuse and sparsity ignored). Set against the ridge points of four data-centre accelerators the picture is as follows. The inputs are vendor specifications (E3), as of 2026-12-04; the quotients are the book's arithmetic (E5).

| Accelerator (per module or GPU) | Dense BF16 peak, TFLOP/s | HBM bandwidth, TB/s | Ridge point, FLOP/byte | Bound at batch 1 | Bound at batch 256 | Source |
|---|---|---|---|---|---|---|
| AMD Instinct MI300X | 1,307.4 | 5.3 | 247 | 0.4% of peak | 100% (above ridge) | [267, AMD, 2025](29_references.md#source-267) |
| NVIDIA H100 SXM | 989.5 | 3.35 | 295 | 0.3% | 86.7% | [261, NVIDIA, n.d.](29_references.md#source-261) |
| NVIDIA B200 (HGX B200, per GPU) | 2,250 | 8 | 281 | 0.4% | 91.0% | [262, NVIDIA, n.d.](29_references.md#source-262), [263, NVIDIA, n.d.](29_references.md#source-263) |
| AMD Instinct MI355X | 2,516.6 | 8 | 315 | 0.3% | 81.4% | [266, AMD, 2026](29_references.md#source-266) |

Four reading rules keep the table honest. NVIDIA prints its Tensor Core figures "with sparsity" (structured 2:4 sparsity), and the dense figure is half; NVIDIA says so in footnotes of its HGX B200, DGX B200 and GB200 pages ([262, NVIDIA (n.d.), n.d.](29_references.md#source-262)), ([263, NVIDIA (n.d.), n.d.](29_references.md#source-263)) and ([265, NVIDIA (n.d.), n.d.](29_references.md#source-265)). The H100 page carries only the footnote "With sparsity" ([261, NVIDIA (n.d.), n.d.](29_references.md#source-261)); the halving to 989.5 teraFLOPS is the book's arithmetic and agrees with the 989 trillion operations per second Epoch AI writes for the H100 ([269, You, 2025](29_references.md#source-269)). The HGX B200 figure of 36 PFLOPS is for a baseboard of eight GPUs ([262, NVIDIA (n.d.), n.d.](29_references.md#source-262)), so the per-GPU 2.25 PFLOPS and the 8 TB/s (64 TB/s for the DGX B200 divided by eight) ([263, NVIDIA (n.d.), n.d.](29_references.md#source-263)) are divisions by the book; NVIDIA's carbon footprint summary gives 62 TB/s instead ([264, NVIDIA (n.d.), n.d.](29_references.md#source-264)), which would move the ridge point from 281 to 290. "B200" is not one number across form factors: the GB200 Superchip lists 10 PFLOPS sparse for two GPUs, 2.5 PFLOPS dense each ([265, NVIDIA (n.d.), n.d.](29_references.md#source-265)), about 11 per cent above the HGX figure. AMD prints dense and with-sparsity columns separately ([266, AMD, 2026](29_references.md#source-266)) and ([267, AMD, 2025](29_references.md#source-267)), so no halving is assumed.

Three observations follow. At batch 1 every part sits under half of one per cent of its dense peak: the layer is memory-bound by two orders of magnitude. At batch 256 three of the four parts still stand below the ridge, so the batch that makes a dense layer compute-bound is about 250 to 315 tokens in one weight read. Erdil's model of inference economics gives the same threshold in batch terms, b* = p·C/(B·2 FLOP), with p the bytes per parameter, C the compute rate and B the bandwidth ([280, Erdil, 2025](29_references.md#source-280)); with 2 bytes and the H100 figures it gives 295 (E5, a preprint of ideal conditions). Finally, the ridge points lie between 247 and 315 although dense BF16 peak rose by 2.3 (B200) to 2.5 (MI355X) times and HBM bandwidth by 2.4 times from the H100 to the 2025 parts. That is the book's own observation about peaks, not about delivered performance; Chapters 9 and 14 test it against decode.

## The transformer in service: prefill, decode and the KV cache

A generative request has two phases that Pope et al. analyse separately because "the two phases have different performance characteristics" ([202, Pope et al., 2022](29_references.md#source-202)). In **prefill**, all input tokens are processed in one parallel forward pass. In **decode**, output tokens are generated one per sequential step, each depending on the one before. Vaswani et al. note that self-attention needs O(1) sequential operations per layer where a recurrent layer needs O(n) ([203, Vaswani et al., 2017](29_references.md#source-203)); that property holds across the input tokens of a prompt, and it does not hold across output tokens, which must be produced in order. This gives the two workload classes of this book their opposite signatures: W2 Prefill reuses every weight across many tokens at once, and W3 Decode reuses it only across the requests that happen to be batched together.

**The KV cache.** The keys and values of every layer must be held in memory throughout decoding, and the footprint "gives rise to a large amount of memory traffic to load the parameters and KV cache from high-bandwidth memory (HBM) into the compute cores for each step" ([202, Pope et al., 2022](29_references.md#source-202)). For a 500B-plus model with multihead attention at batch 512 and context 2,048, the cache is 3 TB, three times the parameters; at small batch the weight load dominates, and at 2,048 tokens or more with batch 512 or more the cache load dominates ([202, Pope et al., 2022](29_references.md#source-202)). In the vLLM paper's profile of a 13B model on a 40 GB A100, about 65 per cent of memory held the 26 GB of weights and close to 30 per cent the request state ([204, Kwon et al., 2023](29_references.md#source-204)).

**Sizing it.** The cache per token is 2 (keys and values) × KV heads × head dimension × layers × bytes per element. The Llama 3 paper gives the layer counts and head counts: 32 layers for the 8B model, 80 for the 70B and 126 for the 405B, each with 8 key-value heads, and model dimensions of 4,096, 8,192 and 16,384 with 32, 64 and 128 attention heads ([205, Llama Team & AI @ Meta, 2024](29_references.md#source-205)). The paper does not print the head dimension; 128 follows from dividing model dimension by heads and is the book's derivation. In 16-bit precision the per-token cache is then 131,072 bytes (128 KiB) for the 8B model, 327,680 bytes (320 KiB) for the 70B and 516,096 bytes (504 KiB) for the 405B. At the 131,072-token window the 405B cache is about 63 GiB per sequence (E5, excluding memory-management overhead and weights). The vLLM paper's own example, OPT-13B with multihead attention, is 800 KiB per token ([204, Kwon et al., 2023](29_references.md#source-204)), more than six times the 128 KiB of the Llama 3 8B model.

**Grouped-query attention.** The Llama 3 authors use grouped-query attention (GQA) with 8 key-value heads "to improve inference speed and to reduce the size of key-value caches during decoding" ([205, Llama Team & AI @ Meta, 2024](29_references.md#source-205)). GQA lets groups of query heads share one key head and one value head, and cuts the cache and the data loaded per step by the ratio of heads to groups ([206, Ainslie et al., 2023](29_references.md#source-206)). With 128 key-value heads, which the 405B model does not have, its cache would be 16 times larger, about 1,008 GiB per 131,072-token sequence (hypothetical, E5). Even with GQA the cache is not small beside the weights: the 405B weights occupy 810 GB in BF16, and at 131,072 tokens the KV read of one sequence equals the weight read when about 12 sequences are batched (E5). Beyond that batch the cache, not the weights, sets the bytes moved per step.

**Mixture of experts.** In a sparsely-gated mixture-of-experts layer a trainable gating network selects a sparse combination of feed-forward sub-networks per input ([210, Shazeer et al., 2017](29_references.md#source-210)). Mixtral 8x7B routes each token to two of eight experts per layer, so a token has access to 47B parameters but uses 13B active (about 28 per cent, the book's division) ([211, Jiang et al., 2024](29_references.md#source-211)); DeepSeek-V3 activates 37B of 671B (about 5.5 per cent) ([212, DeepSeek-AI, 2024](29_references.md#source-212)). The Mixtral authors state the consequence for hardware: active parameters set inference compute, serving memory is proportional to the total, and such models "are more suitable for batched workloads where one can reach a good degree of arithmetic intensity" ([211, Jiang et al., 2024](29_references.md#source-211)). In ledger terms, N in 2N is the active count and the capacity requirement is the total.

**Phase interference and separation.** Serving research has adopted the per-phase vocabulary: time to first token (TTFT) for prefill and time per output token (TPOT) for decode ([213, Zhong et al., 2024](29_references.md#source-213)); Splitwise calls the latter time between tokens ([214, Patel et al., 2024](29_references.md#source-214)) and states that, "despite state-of-the-art batching and scheduling, the token generation phase underutilizes compute resources". DistServe, which assigns prefill and decode to different GPUs, reports up to 7.4 times more requests served or 12.6 times tighter latency targets than the systems it compared with ([213, Zhong et al., 2024](29_references.md#source-213)); Splitwise reports up to 1.4 times the throughput at 20 per cent lower cost ([214, Patel et al., 2024](29_references.md#source-214)). These are the authors' headline results for research systems and not deployments; Chapter 14 takes them up.

### Worked example: roofline and KV-cache arithmetic

The script below reproduces every derived number of the last two sections. Peaks are vendor specifications (E3), the results are bounds from the model of the roofline (E5), and the assumptions are in the comments.

```python
# Chapter 2 worked example. Peaks are vendor specifications (E3); every
# result below is a derived bound (E5), not a measurement.
parts = {  # name: (dense BF16 TFLOP/s, HBM TB/s)
    "MI300X":   (1307.4, 5.3),
    "H100 SXM": (1979 / 2, 3.35),    # printed 1,979 is "with sparsity": halved
    "B200":     (36000 / 2 / 8, 8.0),  # 36 PFLOPS sparse per 8-GPU board
    "MI355X":   (2516.6, 8.0),
}
BYTES = 2  # BF16 weights, read once per step; activations ignored
for name, (peak, bw) in parts.items():
    ridge = peak / bw                       # FLOP per byte
    for batch in (1, 256):
        intensity = batch                   # 2*B*d^2 FLOP / (2*d^2 B) = B
        attainable = min(peak, intensity * bw)
        print(f"{name:9s} ridge {ridge:5.0f} batch {batch:3d} "
              f"{attainable / peak:6.1%} of peak")

# Decode of an 8B dense model on one H100 at batch 1 (weights only, no KV).
n_params, bw = 8e9, 3.35e12
print("weight read ms:", 2 * n_params / bw * 1e3)        # 4.78
print("upper bound tokens/s:", bw / (2 * n_params))       # 209

# KV cache per token = 2 (K, V) x kv_heads x head_dim x layers x bytes
def kv(layers, kv_heads=8, head_dim=128, nbytes=2):
    return 2 * kv_heads * head_dim * layers * nbytes
for name, layers in (("8B", 32), ("70B", 80), ("405B", 126)):
    per_tok = kv(layers)
    print(name, per_tok, "B/token;",
          per_tok * 131072 / 2**30, "GiB at 131,072 tokens")
weights_405b = 2 * 405e9
print("batch where KV read = weight read:",
      weights_405b / (kv(126) * 131072))                  # about 12
```

The output reproduces the table above and the decode bound: an 8B-parameter model in BF16 holds 16 GB of weights, which one H100 reads in 4.78 ms at 3.35 TB/s, an upper bound of about 209 tokens per second for one user at batch 1, against 16 microseconds of arithmetic for the 16 GFLOP of the step (2N, with N nominally 8 × 10^9). The arithmetic is about 300 times shorter than the read, which is the ridge point at work. The bound ignores the KV cache and kernel overhead, so a real system sits below it. The KV lines reproduce 128, 320 and 504 KiB per token, 16, 40 and 63 GiB per 131,072-token sequence, and a break-even batch of about 12.

## Latency, throughput, utilisation and MFU

**Latency** is time per request, in two parts for generation, TTFT and TPOT, whose inverse is the decode speed one user sees. **Throughput** is output tokens per second summed over concurrent requests. **Utilisation** is the fraction of a named resource that is busy; this book uses it for floating-point throughput.

Model FLOPs utilisation (MFU), introduced in the PaLM paper, is observed throughput in tokens per second divided by the theoretical maximum of a system at peak FLOPs, where that maximum counts only the forward and backward operations the model needs, not rematerialisation ([207, Chowdhery et al., 2022](29_references.md#source-207)). Hardware FLOPs utilisation (HFU) counts what the hardware executes, recomputation included; the PaLM authors reject it as a cross-system metric because the count depends on system and compiler, and report 57.8 per cent HFU against 46.2 per cent MFU for PaLM 540B ([207, Chowdhery et al., 2022](29_references.md#source-207)). HFU is a different metric and is never quoted as MFU. Both divide by a vendor peak, so both inherit its precision and sparsity convention (E3).

Published MFU values are lower than folklore suggests. PaLM 540B on 6,144 TPU v4 chips reached 46.2 per cent (45.7 without attention); the book reproduces it from the paper's inputs, 238.3 thousand tokens per second × 6 × 540 × 10^9 over 275 × 10^12 × 6,144, which is 0.457. The same paper places GPT-3 at 21.3 per cent, Gopher at 32.5 and Megatron-Turing NLG 530B at 30.2, computed from other groups' reports ([207, Chowdhery et al., 2022](29_references.md#source-207)). Llama 3 405B on H100s is reported at 43 per cent on 8,192 GPUs, 41 on 16,384 and 38 at a sequence length of 131,072 ([205, Llama Team & AI @ Meta, 2024](29_references.md#source-205)); 430 teraFLOPs per GPU at 43 per cent implies a peak near 1,000, consistent with the 989.5 derived above. The highest MFU in these sources is 46.2 per cent. All are self-reported for tuned runs on different hardware, years and scales, and MFU falls as the cluster and the context grow (E2, with those limits).

For inference the pattern is sharper. In Pope et al.'s Table 2 (PaLM 540B, 64 TPU v4 chips, 2,048-token context) prefill reaches 43 per cent at batch 1 and 76 per cent at batch 512, while decode reaches 14 per cent at batch 64 and 33 per cent at batch 512; "the MFU for decode is typically much lower than for prefill" ([202, Pope et al., 2022](29_references.md#source-202)). The low-latency columns use int8 weights and the high-throughput columns bfloat16, on Google's implementation. For PaLM 62B decode is at 8 per cent (batch 32) and 37 per cent (batch 512), and prefill at 36 and 73 ([202, Pope et al., 2022](29_references.md#source-202)). Smaller batches, needed for the lowest latency, "result in worse MFU, resulting in a higher total cost (in terms of chip-seconds or dollars) per token" ([202, Pope et al., 2022](29_references.md#source-202)). Against FasterTransformer on A100s, a 32-way tensor-parallel configuration reached at most 33 per cent MFU against 46 per cent for 16-way, attributed by the authors, hedged as "likely", to communication ([202, Pope et al., 2022](29_references.md#source-202)). None of this carries to GPUs without measurement.

## The binding constraint and the workload classes

The **binding constraint** is the layer that limits a given system or generation now. It is a property of a system, a workload class and an operating point, never of a chip alone. The book finds it by three tests, in this order, and stops at the first that fails the system.

1. **Roofline test (L1 Silicon or L2 Memory).** Compute the arithmetic intensity at the operating batch and compare it with the ridge point. Below it the layer is L2 Memory (bandwidth, or capacity where weights and cache do not fit); above it, L1 Silicon.
2. **Fabric test (L3 Interconnect).** If the work spans several accelerators, check whether utilisation falls as the system scales out and whether collective communication is a visible share of step time. The evidence here is hedged: the FasterTransformer gap above is attributed to communication as "likely" ([202, Pope et al., 2022](29_references.md#source-202)); Chapter 11 develops the test.
3. **Site test (L4 Facility and L5 Energy).** If accelerators can be bought but not housed, powered or cooled, the limit is the site, and the useful metric becomes tokens per second per megawatt at the meter; SemiAnalysis's continuous benchmark already reports tokens per provisioned megawatt ([242, Chen et al., 2025](29_references.md#source-242)). This chapter defines the test and does not claim that L4 and L5 bind today; Chapters 16 to 19 do that, and Chapter 26 judges T0.

A system can therefore be compute-bound in prefill and memory-bound in decode on the same chip in the same minute, and the answer to "what limits it" is a table, not a word.

| Class | Unit of work | What limits it (the book's working classification) | Latency sensitivity | Evidence in this chapter |
|---|---|---|---|---|
| W1 Train | One training step over a batch; a run of 6ND operations | L1 per chip at large batch; L3 as the cluster grows; MFU 21.3% to 46.2% as reported | Time to train in hours to weeks; no per-token target | [207, Chowdhery et al., 2022](29_references.md#source-207), [205, Llama Team, 2024](29_references.md#source-205), [231, Mattson et al., 2020](29_references.md#source-231) |
| W2 Prefill | A forward pass over the input tokens | L1 at large batch (76% MFU in PaLM 540B); falls at batch 1 (43%) | TTFT, seconds | [202, Pope et al., 2022](29_references.md#source-202) |
| W3 Decode | One sequential step per output token | L2: weights and KV cache read per step; MFU 14% to 33% | TPOT, tens of milliseconds (80 ms and 15 ms in MLPerf tiers) | [202, Pope et al., 2022](29_references.md#source-202), [217, Recasens et al., 2025](29_references.md#source-217), [234, MLCommons, 2026](29_references.md#source-234) |
| W4 Retrieve and embed | Embedding of documents and queries, then vector search | Embedding has the character of W2; search is a memory-access workload (classification by the book, not evidenced here) | Bulk for indexing, interactive for query | Chapters 7 and 9 |
| W5 Perceive at the edge | Inference of a perception model at or near the sensor | Power and latency envelope of the site of use (classification by the book, not evidenced here) | Real-time at the device | Chapter 7 |

An independent measurement supports the W3 row beyond TPU. Recasens et al. profiled an H100 serving models of 1.3B to 13B parameters under vLLM and found that "large-batch inference remains memory-bound, with most GPU compute capabilities underutilized due to DRAM bandwidth saturation as the primary bottleneck" ([217, Recasens et al., 2025](29_references.md#source-217)). The grade is E1, with limits: one GPU type, small models, an arXiv version without verified peer review. No independent study of decode utilisation for models of 70B or larger, or on non-NVIDIA hardware, was found for this chapter.

## The token ledger

### The terms

The **token ledger** is the set of quantities in which this book compares architectures. A ledger line is valid only when it states the model, the numerical precision, the context length (input and output) and the latency target at which it was obtained, together with an evidence grade and an as-of date. Chapter 15 holds the record; this section fixes the terms.

| Term | Unit | Boundary | Must be stated with it |
|---|---|---|---|
| Tokens per second per user | tokens/s for one request stream, the inverse of TPOT | One request, after the first token | Context length, concurrency at which it was measured |
| Tokens per second per accelerator | output tokens/s summed over users, divided by accelerators in the system under test | The accelerators counted (a GPU, a module, a package); host and fabric excluded | Whether prompt tokens are counted; the TTFT and TPOT limits met |
| Tokens per second per rack | the same, for the accelerators in one rack | The rack, including its fabric; not per-accelerator times count unless scaling is shown to be linear | The rack configuration and the parallelism used |
| Joules per token at the wall | J per generated token | AC power of the system under test, measured at its wall input over a performance run | What the system contains (node, rack); measured or estimated |
| Joules per token at the meter | J per generated token | The utility meter of a dedicated facility: IT equipment plus cooling and power conversion | The PUE or the facility overhead method, and the year |
| Euro per million tokens | € per 10^6 tokens (input and output separately) | Cost to the operator: capital, energy, facility, staff; not the list price | The cost components, the utilisation assumed, the currency date |

"At the wall" follows the boundary of MLPerf Power, which measures the average AC power of the entire system at the wall and states that thermal design power or power-supply ratings "are not measured or validated by MLCommons" ([237, MLCommons, 2026](29_references.md#source-237)). "At the meter" follows the boundary of PUE in the Green Grid's definition: total facility energy is the energy dedicated solely to the data centre, "measured at the utility meter" ([273, Avelar et al., 2012](29_references.md#source-273)). Where a source gives only one of these, the chapter that quotes it says which.

The terms move against each other. NVIDIA's AIPerf documentation shows, for a 0.6B-parameter model on eight H200 GPUs under vLLM, throughput per GPU rising from 1,522 to 18,000 tokens per second as concurrency rises from 10 to 200 while tokens per second per user fall from 364.69 to 238.67, and states that "you cannot optimize both metrics simultaneously" ([279, NVIDIA, 2026](29_references.md#source-279)). This is a vendor-documented illustration (E4) of the shape of the curve on a very small model. Erdil's model derives the same trade-off for frontier models by theory (a preprint, E5) ([280, Erdil, 2025](29_references.md#source-280)). The book's inference is that a ledger line without a latency target is not a number at all.

### Tokens are not a fixed unit

A token count depends on the tokeniser and the language. Petrov et al. measured the same sentences, from the FLORES-200 corpus translated into 200 languages, and found tokenisation lengths that differ by up to 15 times, even for tokenisers trained for multilingual support ([274, Petrov et al., 2023](29_references.md#source-274)). Under the ChatGPT and GPT-4 tokeniser the premium over English was 1.60 for French, 1.58 for German, 1.64 for Italian, 1.88 for Romanian and 2.64 for Bulgarian, and 15.05 for the extreme case of Shan ([274, Petrov et al., 2023](29_references.md#source-274)). These are peer-reviewed measurements (E2) of 2023 tokenisers; current vocabularies differ, so the ratios show the effect and are not current values. For a European buyer the consequence is direct: the same document costs more tokens, and so more joules and euro under a per-token price, in some of the Union's languages than in English. The ratio for Swedish or German text must be measured on the buyer's own corpus with the tokeniser of the model considered, a field the records below include.

Reasoning models add tokens that the user does not see. OpenAI documents that reasoning tokens are not visible through the API, occupy context-window space and "are billed as output tokens" ([275, OpenAI, n.d.](29_references.md#source-275)). Anthropic documents that thinking tokens are billed as output tokens and that the billed count does not match the visible count ([276, Anthropic, n.d.](29_references.md#source-276)), and Google documents that for Gemini thinking models "response pricing is the sum of output tokens and thinking tokens" ([277, Google (n.d.), n.d.](29_references.md#source-277)). These are vendor documentation (E3), undated, and apply to the named models. The book's inference is that cost per token and energy per token are comparable only for the same model, tokeniser, language and reasoning setting. In Anthropic's own illustrative usage object, 312 of 348 output tokens are thinking tokens; if the remaining 36 are the visible answer, the billed output is 9.7 times the visible output (E5; a documentation example, not an average).

### Price is not cost

A price list states what a provider charges. Anthropic's public list, in US dollars per million tokens as of 2026-12-04, gives for Claude Sonnet 5.5 $2 for base input, $10 for output and $0.10 for cache hits, and for Claude Opus 5.5 $4, $20 and $0.20; cache writes cost 1.25 or 2 times base input depending on duration ([278, Anthropic, n.d.](29_references.md#source-278)). The list says nothing of the provider's cost of serving, margin or subsidy. The price of an input token depends on whether it hits a cache, a property of the workload and not of the model; input and output are priced differently; and a blended price rests on an assumed mix, as Artificial Analysis's 7:2:1 ratio of cache-hit, input and output tokens ([245, Artificial Analysis, 2026](29_references.md#source-245)). That mix applied to the Sonnet 5.5 list gives $1.47 per million tokens, an uncached 1:1 mix gives $6.00 (E5, the book's arithmetic): a fourfold difference from the mix alone. The ledger term is euro per million tokens as a cost, built in Chapter 21 from capital, energy, facility and utilisation; list prices appear in Chapter 15 only as a separately labelled series.

### Energy per token needs a boundary

Four published figures for the energy of AI inference look comparable and are not.

| Source | What was measured or estimated | Boundary | Figure | Grade |
|---|---|---|---|---|
| Google ([268, Elsworth et al., 2025](29_references.md#source-268)) | Median Gemini Apps text prompt, May 2025 | Comprehensive: active accelerators 0.14 Wh, host CPU and DRAM 0.06 Wh, idle capacity 0.02 Wh, data-centre overhead 0.02 Wh | 0.24 Wh per prompt (864 J) | E4 |
| Google ([268, Elsworth et al., 2025](29_references.md#source-268)), narrower approach | The same prompt | Active accelerators only, sampled from the 10% most efficient data centres | 0.10 Wh | E4 |
| Epoch AI ([269, You, 2025](29_references.md#source-269)) | A typical GPT-4o query in ChatGPT, from public information | Node plus facility uplift, 1,500 W per H100, 10% utilisation assumed, 500 output tokens, 100B active parameters assumed | About 0.3 Wh per query; 2.16 J per output token (derived) | E5 |
| Luccioni et al. ([270, Luccioni et al., 2024](29_references.md#source-270)) | Text generation, 1,000 inferences per model, batch of one | Node of 8 A100 GPUs measured with CodeCarbon, idle GPUs of the node included, no facility overhead | Median 0.042 kWh per 1,000 inferences (151 J each) | E2 |
| Patterson et al. ([271, Patterson et al., 2021](29_references.md#source-271)) | Training of GPT-3 | Measured average system power times datacentre PUE, 2020 | 1,287 MWh | E2 |

The Google paper states a fleetwide average PUE of 1.09 ([268, Elsworth et al., 2025](29_references.md#source-268)), which agrees with its overhead term (9 per cent of the 0.22 Wh inside the IT boundary is 0.02 Wh, the book's check); it excludes external networking, end-user devices and training, and gives no token count for the median prompt, so no joules-per-token figure can be derived from it. The factor of 2.4 between 0.24 and 0.10 Wh is a difference of boundary alone, within one paper. Epoch's estimate divides to about 2.2 J per output token under its assumptions, and its authors' range under other assumptions runs from about 0.1 to 4 Wh per query ([269, You, 2025](29_references.md#source-269)); Luccioni et al. used batch size one on 2020 hardware, which understates the efficiency of production serving ([270, Luccioni et al., 2024](29_references.md#source-270)). The four boundaries (accelerator only, node with idle devices, node with a facility uplift, comprehensive fleet) are the book's classification (E5) and must not be mixed.

PUE itself is the ratio of total facility energy to IT equipment energy, with an ideal approaching 1.0 ([273, Avelar et al., 2012](29_references.md#source-273)). The Green Grid paper states that it "is not a data center productivity metric" and gives no insight into the productivity of IT equipment ([273, Avelar et al., 2012](29_references.md#source-273)); the book draws the consequence that an accelerator running at low utilisation leaves PUE unchanged. ISO/IEC 30134-2:2026, edition 2, published January 2026, is the current standard that defines how PUE is measured, calculated and reported ([272, ISO/IEC, 2026](29_references.md#source-272)); its text is not open and the formula above is taken from the white paper that precedes it. *AI Environment*, Chapter 6, treats the footprint of a use and discusses the same Google figures, and Chapters 5 and 10 of that book treat the footprint of a model and the rebound of demand ([14, Nordqvist, 2026](29_references.md#source-14)). How European law treats compute and energy reporting is the subject of Chapter 22. This book takes the boundary question to the hardware, and Chapter 15 returns to the rebound with the ledger.

## Evidence grades

Every quantitative claim about a product carries one of five grades, and a chapter never states a figure at a higher grade than its source supports.

| Grade | Definition | Examples in this chapter |
|---|---|---|
| **E1 Independently measured** | A measurement by a party independent of the vendor under a published method (for example an audited MLPerf result, or a measurement by a customer or university with the method stated) | Recasens et al. on H100 decode ([217, Recasens et al., 2025](29_references.md#source-217)); continuous third-party benchmarks, with the limits below |
| **E2 Standard or peer-reviewed** | A standard, a regulator's text, a peer-reviewed paper | Williams et al.; Pope et al.; Luccioni et al.; MLPerf rules |
| **E3 Vendor specification** | A vendor's published specification or datasheet; peak figures are specifications, not results | The peak and bandwidth figures of the ridge-point table; price lists; vendor documentation of billing |
| **E4 Vendor-reported result** | A vendor-reported performance, cost or efficiency claim, including a benchmark run by the vendor | Google's 0.24 Wh; AIPerf's example; vendor comparisons in the section on benchmarks |
| **E5 Estimate** | An analyst, press or the book's own estimate | Epoch's 0.3 Wh; every quotient in this chapter |

Three rules of application. A peak is E3 whatever it is called, so MFU and a ridge point, which divide by it, rest on E3 inputs and the quotient is E5. A derived number takes the lowest grade of its inputs and E5 for the derivation. And a result takes its grade from who ran it and under what method, not from the venue: for MLPerf this book grades an audited result E1, an unaudited result submitted by the vendor of the system E4, and MLCommons's description of its own method E2. Where a source says "vendor-reported" or "specification", so does the text.

## The benchmark landscape

### MLPerf

MLPerf is the standards-based benchmark of the field, run by MLCommons. **Training** measures the time to train to a defined quality target ([231, Mattson et al., 2020](29_references.md#source-231)). The clock starts before the system touches the dataset and may not be paused, and the result is the mean of a benchmark-specific number of runs after dropping the highest and the lowest ([235, MLCommons, 2026](29_references.md#source-235)). MLCommons states that even this does not eliminate variance, which is very roughly ±2.5 per cent for imaging and ±5 per cent for other benchmarks ([238, MLCommons, 2026](29_references.md#source-238)). The quality targets are log-perplexity thresholds on C4, not production runs ([238, MLCommons, 2026](29_references.md#source-238)).

**Inference** has divisions, availability categories and scenarios. The Closed division "requires using pre-processing, post-processing, and model that is equivalent to the reference", allows calibration for quantisation and no retraining; the Open division allows arbitrary models, retraining included ([234, MLCommons, 2026](29_references.md#source-234)). The founding paper describes two divisions; the rules now list three, adding a Network division that inherits the Closed constraints and tests over a fabric, for the Datacenter suite only ([234, MLCommons, 2026](29_references.md#source-234)). MLCommons calls the Closed division the "apples-to-apples" comparison, so Open results are not comparable across submitters ([237, MLCommons, 2026](29_references.md#source-237)). The Closed accuracy requirement is typically 99 per cent of a reference score, for DeepSeek-R1 "99% of FP16 (exact match 81.9132%)" ([234, MLCommons, 2026](29_references.md#source-234)); the slack lets a quantised system pass while differing from the reference, and the test does not report how it was used.

The **availability category** says whether a system could be bought. An *Available* system has available pricing, has shipped to at least one third party, has public evidence of availability and is "reasonably available" to further third parties by the submission date ([236, MLCommons, 2026](29_references.md#source-236)). A *Preview* system did not qualify at the previous submission but will in the next one after 140 days or by the next MLPerf submission date, whichever is later, and its results are invalidated if the Available follow-up is not published with equal or better performance, up to 2 per cent degradation accepted ([236, MLCommons, 2026](29_references.md#source-236)). *RDI* (research, development or internal) is the residual category ([236, MLCommons, 2026](29_references.md#source-236)). A Preview number is a commitment, not a result on shipped silicon.

The **scenario** says how load arrives. In *Server*, queries arrive by a Poisson process with a benchmark-specific latency constraint at the 99th percentile, and the metric is the maximum Poisson throughput supported; *Offline* sends all samples at once with no latency constraint, a best-case figure; *Single stream* and *Multistream* complete the set ([234, MLCommons, 2026](29_references.md#source-234)). The rules table has a row "Server/Interactive", and for DeepSeek-R1 Server is TTFT/TPOT of 2,000 ms and 80 ms and Interactive 1,500 ms and 15 ms ([234, MLCommons, 2026](29_references.md#source-234)); reading Interactive as the stricter variant of Server is the book's inference, since the rules do not define it in words. TTFT and TPOT are the two latency metrics collected, TPOT being an average interval and not a tail ([234, MLCommons, 2026](29_references.md#source-234)), and the limits are set by the working group per model, not by any buyer's service-level agreement.

**Audit and its limits.** Only Available submissions in the Closed division are auditable, and each round audits up to two: one at random and zero or one chosen by the review committee ([234, MLCommons, 2026](29_references.md#source-234)). Most results are therefore not audited, and Preview, RDI and Open results never are. MLCommons acknowledges that "cherry-picking or unfairly advantaged submissions cannot always be conclusively proven" ([235, MLCommons, 2026](29_references.md#source-235)), that published results "are sometimes modified or invalidated" and that the rules, not its summary tables, are the source of truth ([237, MLCommons, 2026](29_references.md#source-237)). The founders gave no single score because "no weighting scheme is universally representative" and submitters may omit benchmarks ([231, Mattson et al., 2020](29_references.md#source-231)). Each row is one submitter on one software stack and platform ([238, MLCommons, 2026](29_references.md#source-238)), who may optimise the reference models through their own toolchain ([232, Reddi et al., 2020](29_references.md#source-232)): a result describes one configuration.

**The latest rounds, as of 2026-12-04.** *Observable.* MLPerf Inference v6.1, published on 16 September 2026, had a record 30 submitting organisations, added End-to-End RAG and Edge Agentic Inference tests, and MLCommons states that for DeepSeek-R1 the best per-accelerator Server result was 5.7 times better than in v5.1 a year earlier ([239, MLCommons, 2026](29_references.md#source-239)). That compares the best results of two rounds that mix hardware, software and categories; it is not the improvement of one system (E4). The release lists NVIDIA Rubin and Vera Rubin NVL72 in the Preview category and AMD Instinct MI350P among Available systems ([239, MLCommons, 2026](29_references.md#source-239)). The previous round, v6.0, was published on 1 April 2026 ([241, MLCommons, 2026](29_references.md#source-241)). MLPerf Training v6.1, published on 16 November 2026, had 24 organisations, 153 systems and 250 results, a largest system of 10,240 accelerators and 37 per cent of systems cloud-based ([240, MLCommons, 2026](29_references.md#source-240)); the release states that accelerators included, for the first time, NVIDIA Rubin-generation GPUs and the Google TPUv7 (Ironwood), without stating their availability category ([240, MLCommons, 2026](29_references.md#source-240)).

*Expected.* MLCommons states that "MLPerf Endpoints will replace Inference in our family of benchmarks for the datacenter" and that more than half of v6.1 submitters used the new API-centric harness ([239, MLCommons, 2026](29_references.md#source-239)); the form and date of Endpoints results were not found. *Expected, from the rules:* the Preview systems of v6.1 must qualify as Available by the next qualifying submission ([236, MLCommons, 2026](29_references.md#source-236)), which is observable only when those results appear. Whether continuous benchmarks take over the role of audited rounds is *speculation*; no source here addresses it.

### Power

MLPerf Power is optional. For Inference Datacenter it measures the average AC power of the whole system at the wall over the performance run, and the measured power is valid only for the accompanying benchmark ([237, MLCommons, 2026](29_references.md#source-237)). The inference method requires a SPEC-certified power meter, whereas for large training systems the method uses "a combination of hardware counters for compute and estimation for switching subsystems" ([233, Tschand et al., 2025](29_references.md#source-233)). The power boundary is therefore the system under test, not the data centre, and training-scale energy rests on telemetry and estimation, not on a wall meter.

### Independent continuous benchmarks

InferenceMAX, from SemiAnalysis, launched on 9 October 2025 as an open-source continuous benchmark. It uses random token sequences to avoid prefix caching, sweeps concurrency to trace the throughput-versus-interactivity frontier, takes configurations submitted by vendors, and reports throughput per GPU, cost per million tokens and tokens per provisioned megawatt ([242, Chen et al., 2025](29_references.md#source-242)). Its authors state its limits: "far from perfect", multi-node wide expert parallelism and disaggregated prefill not yet covered, prefix caching and real datasets excluded; its cost rests on SemiAnalysis's own total-cost assumptions (E5) and its power on a sum of TDP, for which the authors note that "TDP is not the same as expected average power" ([242, Chen et al., 2025](29_references.md#source-242)). It is now named InferenceX, is Apache-2.0, runs continuously and argues that fixed-date benchmarks "quickly go stale"; the README is a project description, not a method specification, and the hardware is supplied by named vendors and cloud providers, a possible conflict of interest ([243, SemiAnalysis, 2026](29_references.md#source-243)). Grade E1, with those limits, for the October 2025 method.

Artificial Analysis measures API endpoints rather than chips: time to first token, output speed and end-to-end latency, benchmarked every 6 hours from Google Cloud us-central1, as the mean of run medians over 5 days (methodology version 3.0.0, 3 November 2026) ([244, Artificial Analysis, 2026](29_references.md#source-244)). The hardware, batch and quantisation of a provider are the provider's choice and not always disclosed, and the times include network latency, so they depend on server location ([244, Artificial Analysis, 2026](29_references.md#source-244)). Epoch AI's database of over 500 GPU clusters is a compiled dataset of estimates, not a benchmark (E5) ([246, Epoch AI, 2026](29_references.md#source-246)).

### Vendor-run claims

Vendor comparisons are E4, and two documented conditions explain why they cannot be read on their headline. The first is a different software stack. On 14 December 2023 NVIDIA published H100 measurements with TensorRT-LLM and FP8 kernels (Llama 2 70B, 2,048 input and 128 output tokens) and stated that AMD's launch comparison had used vLLM and "did not use optimized software"; the MI300X bar in NVIDIA's chart was "inferred data based on AMD's claimed speedup" ([247, Salvator & D. and Eassa, 2023](29_references.md#source-247)). This is one party's document in a two-sided dispute: AMD's rebuttal was not read, the document does not give the precision AMD used, and the software has changed since.

The second is a headline ratio that rests on a different configuration. NVIDIA's Hot Chips 2024 slide claims "30x real-time MoE inference" for GB200 against H100 on a 1.8T-parameter mixture-of-experts model at a 50 ms token latency per GPU; the footnote states 8 air-cooled HGX H100 against 18 liquid-cooled GB200 Superchips in an NVL36, an input of 32,768 and an output of 1,024 tokens, a first-token latency of 5 s, and "Projected performance subject to change" ([248, Tirumala & A. and Wong, 2024](29_references.md#source-248)). The conditions are disclosed, so this is a documented case and not an undisclosed one. The slide with the claim does not name the H100 precision; a later slide of the deck labels GB200 as FP4 and B200 and H200 as FP8, without stating that its series is the one of the 30x bar. It is not possible from the slide alone to say whether the ratio is like for like, and the book makes no claim about it.

### What each hides

| Source | Answers | Hides | Grade |
|---|---|---|---|
| MLPerf Training | Time to a quality target on a stated system | Production jobs; cost; most results unaudited; omitted benchmarks | E2 method; E4 or E1 result |
| MLPerf Inference | Throughput under a latency constraint at a stated accuracy | Real traffic mix, context mix, multi-turn state; Preview is not purchasable; one stack per row | E2 method; E4 or E1 result |
| MLPerf Power | Wall power of the system under test | Facility overhead; training power is estimated | E2 method |
| InferenceMAX and InferenceX | Throughput against interactivity on open workloads | Prefix caching, real data; costs on the author's assumptions; vendor-supplied hardware | E1 with limits |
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
7. **Reproduce the bound.** Compute the intensity and the roofline bound as in the worked example; a claim above its own bound is an error or an unstated condition.
8. **Record it.** Fill the claim card; a second reader repeats steps 2 to 7 from the card alone.

*Definition of done.* The card has no field empty (a field the source does not state is marked `not stated`, never guessed); the grade is assigned; the roofline bound has been recomputed by the second reader; and the result is either a ledger line or the reason it cannot be one. As a default, a claim with two or more required fields marked `not stated` is not used in a decision.

The card below is filled in for the 30x claim discussed above. It is an illustration of the method on a documented claim and takes its values from the cited slide; it is not an assessment of the product.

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
  workload_class: W3                       # token latency target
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
roofline_bound_recomputed: false           # needs per-GPU peak and bandwidth
decision:
  convertible_to_ledger_line: false
  reason: "precision, stack, energy boundary not stated on the claim"
  fields_not_stated: 7                     # above the default limit of 2
```

## The counter-position: peak FLOPS is a fair first-order proxy

The proxy deserves its best statement. For compute-bound work, delivered throughput is utilisation times peak, and utilisation is high on a well-tuned stack: Pope et al. reach 76 per cent MFU in large-batch prefill, and PaLM 46.2 per cent in training ([202, Pope et al., 2022](29_references.md#source-202)) and ([207, Chowdhery et al., 2022](29_references.md#source-207)). Published training utilisation spans a factor of about two (21.3 to 46.2 per cent) over four systems ([207, Chowdhery et al., 2022](29_references.md#source-207)). If utilisation varies little between systems, the ranking by peak is the ranking by delivered rate, and a peak is free to read from a datasheet while a benchmark is expensive. For prefill and large-batch training the proxy is a reasonable first screen, and this book accepts that.

It fails where bytes per second, not operations per second, set the rate. The evidence: decode MFU of 14 to 33 per cent for PaLM 540B against 76 per cent for prefill on the same chips ([202, Pope et al., 2022](29_references.md#source-202)); the independent H100 measurement of a memory-bound plateau ([217, Recasens et al., 2025](29_references.md#source-217)); and the statement that the smaller batch needed for latency lowers MFU and raises cost per token, so delivered throughput depends on the latency target and not on peak alone ([202, Pope et al., 2022](29_references.md#source-202)). The ridge-point table adds a test that needs only peaks. Between the H100 and the MI300X, dense BF16 peak differs by a factor of 1.32 and HBM bandwidth by 1.58 (E5, from the specifications), so a bandwidth-bound decode step ranks them 1.58 to 1 and a ranking by peak says 1.32 to 1. Both are bounds, not measurements, but they predict different things. Between the H100 and the B200 the ratios are 2.27 and 2.39, close enough that a peak ranking gets nearly the same answer for the wrong reason. The proxy is least reliable where designs differ in the ratio of compute to bandwidth, which is where a buyer chooses between architectures.

The book's reading, labelled as its own: ranking by peak operations screens W1 and W2 and does not rank W3, and the stability of the ridge points of 247 to 315 across four parts of two vendors means that a decode workload at a given batch remains memory-bound across those generations, so that gains in decode come from bandwidth, capacity, batch and software, not from peak operations. The finding holds for the dense layer at the stated precision, and rests on peaks.

## What this means

These conclusions are the book's own, drawn from the evidence above.

- Ask for the operating point before the number. A figure without model, precision, context length and TTFT and TPOT limits is not a ledger line.
- Use peak operations to screen compute-bound work, bandwidth and capacity to screen decode, and neither to decide. The decision uses a ledger line graded E1 where one exists and the buyer's own measurement on its own workload where it does not.
- Demand a boundary for every energy and cost figure.
- Grade before comparing. MLPerf is the strongest standard in the field and most of its results are unaudited; continuous third-party benchmarks are open and also depend on vendor-supplied hardware. The grade says what the number is, not whether it is good.
- Treat T1 and T2 as supported in mechanism and open in extent: architecture-level evidence comes in Part II and Chapters 14 and 15.

### Across the usage modes

The usage modes of *AI Governance*, Chapter 2 ([2, Nordqvist, 2026](29_references.md#source-2)), describe how a model is used: **Mode 0 Ambient AI**, **Mode 1 Conversational assistants**, **Mode 2 Embedded workplace assistants**, **Mode 3 Agentic work tools**, **Mode 4 Built AI applications** and **Mode 5 Autonomous production agents**. The table below is the book's reasoning about which workload classes and which ledger terms each mode exposes. It is not measured demand, and the evidence for each row is in later chapters.

| Mode | Likely dominant classes | Ledger term most exposed | Reasoning (the book's) |
|---|---|---|---|
| Mode 0 Ambient AI | W2, W3 in short calls; W5 on devices | Euro per call, as a price | The organisation buys the capability inside a product and sees price, not the ledger |
| Mode 1 Conversational assistants | W3 at interactive latency | Tokens per second per user (TPOT) | A person reads as tokens arrive, so TPOT sets the experience |
| Mode 2 Embedded workplace assistants | W2 with long context, W4 | TTFT and euro per million tokens | Documents are long and retrieval-fed, so prefill and context dominate |
| Mode 3 Agentic work tools | W3, long context | Joules and euro per task | Multi-step runs, reasoning tokens billed as output, KV cache grows with the run |
| Mode 4 Built AI applications | W1 (small), W2 to W4 | The full ledger line | The organisation chooses model, precision, context and latency, and so chooses the line |
| Mode 5 Autonomous production agents | W2 and W3 at volume | Euro per task at a bulk latency tier | No person waits per token, so throughput per accelerator and utilisation dominate |

### Nordvik Region and Hansa Mutual

*Illustrative, consistent with `docs/EXAMPLE_ORGANISATIONS.md`.* The table maps each organisation's work to the classes of this chapter. Where the profile does not state a workload, the table says so.

| Organisation | Work | Class | Where it runs (per the profile) |
|---|---|---|---|
| Nordvik Region | Document and case-handling assistants; citizen-facing assistant | W2 and W3 at interactive latency | Regional shared-services platform and a public cloud contract |
| Nordvik Region | Retrieval over the authority's records | W4 | Same platforms |
| Nordvik Region | Imaging analysis in the regional hospitals | W5 at the modality | At the modality |
| Nordvik Region | Occasional fine-tuning of small models | W1, small | Same platforms |
| Nordvik Region | Simulation and model development of the Analytics and Optimisation Unit | W1 for the model development | National or EuroHPC allocation |
| Hansa Mutual | Agents and assistants of claims and underwriting | W2 and W3 at volume | Commercial cloud inside the Union |
| Hansa Mutual | Regulated workloads on a fixed-size inference estate | W2 and W3 | Colocation space in Germany |
| Hansa Mutual | Training and fine-tuning for actuarial research and Group Quantitative Research | W1 | Research cluster |
| Hansa Mutual | Catastrophe-model workloads | Outside W1 to W5 | Research cluster |

Neither profile states W4 or W5 work for Hansa Mutual, and the table does not add any. The following records are token-ledger targets in the format of the book's record type (TKL). Every value is an assumption set to show the fields, not a requirement derived from a user study and not a result; Chapter 15 supplies measured values and Chapter 24 uses the records in a decision.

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
  output_tokens_p95: 400
latency_targets:
  ttft_ms_p95: 2000        # assumed; matches the DeepSeek-R1 Server tier of
  tpot_ms_p95: 80          # MLPerf Inference (source 234) for comparability only
throughput_targets:
  tokens_per_s_per_user_min: 12.5     # 1000 / 80 ms
  tokens_per_s_per_accelerator: to_be_measured
energy_targets:
  joules_per_token_wall: to_be_measured
  joules_per_token_meter: "provider-reported if available, else not stated"
  boundary: "cloud service; facility not observable by the buyer"
cost_target:
  euro_per_million_tokens_output: 4.00   # placeholder, a cost target not a price
  basis: cost to the region at stated utilisation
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
  use: claims-handling agents on the fixed-size inference estate
  site: colocation, Germany
model: "open-weight mixture of experts, 100B total, 20B active (assumption)"
precision: FP8 (assumption)
context:
  input_tokens_p95: 30000
  output_tokens_p95: 1500
  reasoning_tokens_billed_as_output: counted
latency_targets:
  ttft_ms_p95: 5000
  tpot_ms_p95: 150           # bulk tier: no person waits per token (assumption)
throughput_targets:
  tokens_per_s_per_user_min: 6.7
  tokens_per_s_per_rack: to_be_measured
energy_targets:
  joules_per_token_wall: to_be_measured
  joules_per_token_meter: "wall x PUE of the colocation site (stated by the host)"
  boundary: "system at the wall; site PUE from the colocation contract"
cost_target:
  euro_per_million_tokens_blended: 3.00   # placeholder
  tokens_per_claim_handled: 150000        # assumption
  euro_per_claim_ceiling: 0.45            # 3.00 x 0.15, illustrative
  currency_date: 2026-12-04
required_evidence: "E1 or an audited result for the chosen system; own test"
review_when: "model, tariff, or hardware generation changes"
```

Tokens per claim convert euro per million tokens into euro per claim, the commercial constraint of the Hansa Mutual profile; its regulatory constraints are the subject of Chapter 22.

## Summary

This chapter fixed the vocabulary and the method of the book. The work of a dense model is counted in operations (about 2N per token forward, 6N per training token) and in bytes, and the arithmetic intensity, set against the ridge point of the machine, names the first binding layer: L1 Silicon above it, L2 Memory below it. The two phases of inference have opposite ratios, so W2 Prefill and W3 Decode are different workloads on the same chip, and published MFU (8 to 76 per cent across phases, 21.3 to 46.2 per cent in training) shows how far delivered work lies from peak. The binding constraint was defined by three tests in order, roofline, fabric and site, and W1 to W5 as classes with their limits.

The token ledger was set out term by term with units and boundaries. A line is meaningful only at a stated model, precision, context length and latency target; its terms move against each other; tokens are not a fixed unit across tokenisers, languages or reasoning settings; price is not cost; and the boundary changed a published energy figure by a factor of 2.4 within one paper. Five grades attach to every figure, with peak always E3 and the book's quotients E5. Most MLPerf results are not audited, Preview results are not purchasable products, continuous benchmarks depend on vendor-supplied hardware, and a vendor comparison needs a stated baseline, precision and scope before it can be read.

For the tests of the thesis: **T1 (fit beats rank)** is supported in mechanism, since the same chip is compute-bound in prefill and memory-bound in decode, and open across architectures, whose evidence belongs to Chapters 4 to 8 and 14. **T2 (the token ledger is the unit)** is supported where it matters most: peak ranks compute-bound work tolerably and misleads for decode, as the MI300X and H100 show (1.32 by peak, 1.58 by bandwidth, from specifications); the strong form, that peak and price predict token cost worse than the ledger, needs the measured ledgers of Chapter 15 and is open. **T0 (the binding constraint moves)** gains its vocabulary and one chip-level observation, ridge points of 247 to 315 across four parts while peaks rose 2.3 to 2.5 times, consistent with memory staying binding for low-intensity work; whether the constraint moves to L3, L4 and L5 is open for Parts III and V.

Chapter 3 turns from method to history and asks how the hardware came to be what it is: the end of free speedup, the move to accelerators, and the generations that later chapters use without repeating.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
3. **Williams, S., Waterman, A. and Patterson, D. (2009).** *Roofline: An insightful visual performance model for multicore architectures.* Communications of the ACM, 52(4), April 2009, doi:10.1145/1498765.1498785. ([201, Williams et al., 2009](29_references.md#source-201))
4. **Pope, R., Douglas, S., Chowdhery, A., Devlin, J., Bradbury, J., Levskaya, A., Heek, J., Xiao, K., Agrawal, S. and Dean, J. (2022).** *Efficiently Scaling Transformer Inference.* arXiv:2211.05102 (v1, 9 November 2022). ([202, Pope et al., 2022](29_references.md#source-202))
5. **Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. and Polosukhin, I. (2017).** *Attention Is All You Need.* 31st Conference on Neural Information Processing Systems (NIPS 2017); arXiv:1706.03762 (v7, 2 August 2023). ([203, Vaswani et al., 2017](29_references.md#source-203))
6. **Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J. E., Zhang, H. and Stoica, I. (2023).** *Efficient Memory Management for Large Language Model Serving with PagedAttention.* Proceedings of SOSP '23, Koblenz, Germany, 23-26 October 2023; arXiv:2309.06180. ([204, Kwon et al., 2023](29_references.md#source-204))
7. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783 (v3, 23 November 2024). ([205, Llama Team & AI @ Meta, 2024](29_references.md#source-205))
8. **Ainslie, J., Lee-Thorp, J., de Jong, M., Zemlyanskiy, Y., Lebrón, F. and Sanghai, S. (2023).** *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints.* arXiv:2305.13245 (v3, 23 December 2023). ([206, Ainslie et al., 2023](29_references.md#source-206))
9. **Chowdhery, A., Narang, S., Devlin, J. et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* arXiv:2204.02311 (v5, 5 October 2022). ([207, Chowdhery et al., 2022](29_references.md#source-207))
10. **Kaplan, J., McCandlish, S. et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361 (v1, 23 January 2020). ([208, Kaplan et al., 2020](29_references.md#source-208))
11. **Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556 (v1, 29 March 2022). ([209, Hoffmann et al., 2022](29_references.md#source-209))
12. **Shazeer, N., Mirhoseini, A., Maziarz, K., Davis, A., Le, Q., Hinton, G. and Dean, J. (2017).** *Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.* arXiv:1701.06538 (v1, 23 January 2017; ICLR 2017 submission). ([210, Shazeer et al., 2017](29_references.md#source-210))
13. **Jiang, A. Q., Sablayrolles, A., Roux, A., Mensch, A. et al. (2024).** *Mixtral of Experts.* arXiv:2401.04088 (v1, 8 January 2024). ([211, Jiang et al., 2024](29_references.md#source-211))
14. **DeepSeek-AI (2024).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437 (v2, 18 February 2025). ([212, DeepSeek-AI, 2024](29_references.md#source-212))
15. **Zhong, Y., Liu, S., Chen, J., Hu, J., Zhu, Y., Liu, X., Jin, X. and Zhang, H. (2024).** *DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving.* 18th USENIX Symposium on Operating Systems Design and Implementation (OSDI '24), Santa Clara, CA; arXiv:2401.09670 (v3, 6 June 2024). ([213, Zhong et al., 2024](29_references.md#source-213))
16. **Patel, P., Choukse, E., Zhang, C., Shah, A., Goiri, I., Maleki, S. and Bianchini, R. (2024).** *Splitwise: Efficient Generative LLM Inference Using Phase Splitting.* ISCA 2024; arXiv:2311.18677 (v2, 20 May 2024). ([214, Patel et al., 2024](29_references.md#source-214))
17. **Horowitz, M. (2014).** *Computing's Energy Problem (and what we can do about it).* ISSCC 2014, Session 1 (Plenary), paper 1.1, pp. 10-14, IEEE, doi:10.1109/ISSCC.2014.6757323. ([215, Horowitz, 2014](29_references.md#source-215))
18. **Dao, T., Fu, D. Y., Ermon, S., Rudra, A. and Re, C. (2022).** *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.* arXiv:2205.14135 (v2, 23 June 2022). ([216, Dao et al., 2022](29_references.md#source-216))
19. **Recasens, P. G., Agullo, F., Zhu, Y., Wang, C., Lee, E. K., Tardieu, O., Torres, J. and Berral, J. Ll. (2025).** *Mind the Memory Gap: Unveiling GPU Bottlenecks in Large-Batch LLM Inference.* arXiv:2503.08311 (v2, 11 July 2025). ([217, Recasens et al., 2025](29_references.md#source-217))
20. **Mattson, P., Cheng, C., Coleman, C., et al. (2020).** *MLPerf Training Benchmark.* Proceedings of the 3rd MLSys Conference, Austin, TX (arXiv:1910.01500v3). ([231, Mattson et al., 2020](29_references.md#source-231))
21. **Reddi, V. J., Cheng, C., Kanter, D., Mattson, P., et al. (2020).** *MLPerf Inference Benchmark.* ISCA 2020 (arXiv:1911.02549v2). ([232, Reddi et al., 2020](29_references.md#source-232))
22. **Tschand, A., Rajan, A. T. R., Idgunji, S., et al. (2025).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from Microwatts to Megawatts for Sustainable AI.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA) (arXiv:2410.12032v2). ([233, Tschand et al., 2025](29_references.md#source-233))
23. **MLCommons (2026).** *MLPerf Inference Rules* (inference_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/inference_policies. ([234, MLCommons, 2026](29_references.md#source-234))
24. **MLCommons (2026).** *MLPerf Training Rules* (training_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/training_policies. ([235, MLCommons, 2026](29_references.md#source-235))
25. **MLCommons (2026).** *MLPerf Submission Rules* (submission_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/policies. ([236, MLCommons, 2026](29_references.md#source-236))
26. **MLCommons (2026).** *Benchmark MLPerf Inference: Datacenter, MLCommons V6.1.* MLCommons. ([237, MLCommons, 2026](29_references.md#source-237))
27. **MLCommons (2026).** *MLPerf Training Benchmark Suite Results.* MLCommons. ([238, MLCommons, 2026](29_references.md#source-238))
28. **MLCommons (2026).** *MLCommons Sets Participation Record with New MLPerf Inference v6.1 Benchmark Results* (16 September 2026). MLCommons. ([239, MLCommons, 2026](29_references.md#source-239))
29. **MLCommons (2026).** *MLCommons Releases MLPerf Training v6.1 Results, Spotlighting Recent Advances in AI Training* (16 November 2026). MLCommons. ([240, MLCommons, 2026](29_references.md#source-240))
30. **MLCommons (2026).** *MLPerf Inference v6.0 Results* (1 April 2026). MLCommons. ([241, MLCommons, 2026](29_references.md#source-241))
31. **Chen, K., Patel, D., Nishball, D., et al. (2025).** *InferenceMAX open source inference benchmarking* (9 October 2025; paywalled newsletter, excerpt read). SemiAnalysis. ([242, Chen et al., 2025](29_references.md#source-242))
32. **SemiAnalysis (2026).** *InferenceX (formerly InferenceMAX): README, repository SemiAnalysisAI/InferenceX* (main branch, as retrieved). GitHub. ([243, SemiAnalysis, 2026](29_references.md#source-243))
33. **Artificial Analysis (2026).** *Artificial Analysis Language Model API Performance Benchmarking Methodology* (version 3.0.0, 3 November 2026). Artificial Analysis. ([244, Artificial Analysis, 2026](29_references.md#source-244))
34. **Artificial Analysis (2026).** *Artificial Analysis Benchmarking Methodology.* Artificial Analysis. ([245, Artificial Analysis, 2026](29_references.md#source-245))
35. **Epoch AI (2026).** *GPU clusters documentation.* Epoch AI. ([246, Epoch AI, 2026](29_references.md#source-246))
36. **Salvator, D. and Eassa, A. (2023).** *Achieving Top Inference Performance with the NVIDIA H100 Tensor Core GPU and NVIDIA TensorRT-LLM* (14 December 2023). NVIDIA Technical Blog. ([247, Salvator & D. and Eassa, 2023](29_references.md#source-247))
37. **Tirumala, A. and Wong, R. (2024).** *NVIDIA Blackwell Platform: Advancing Generative AI and Accelerated Computing* (presentation slides). Hot Chips 2024 (Hot Chips 36), Day 1. ([248, Tirumala & A. and Wong, 2024](29_references.md#source-248))
38. **NVIDIA (n.d.).** *NVIDIA H100 Tensor Core GPU* (product page with the specifications table for H100 SXM and H100 NVL). NVIDIA Corporation. ([261, NVIDIA (n.d.), n.d.](29_references.md#source-261))
39. **NVIDIA (n.d.).** *NVIDIA HGX Platform* (product page with the specifications tables for HGX B200, HGX B300 and HGX Rubin NVL8). NVIDIA Corporation. ([262, NVIDIA (n.d.), n.d.](29_references.md#source-262))
40. **NVIDIA (n.d.).** *NVIDIA DGX B200* (product page with the system specifications). NVIDIA Corporation. ([263, NVIDIA (n.d.), n.d.](29_references.md#source-263))
41. **NVIDIA (n.d.).** *Product Carbon Footprint (PCF) Summary for NVIDIA HGX B200* (datasheet). NVIDIA Corporation. ([264, NVIDIA (n.d.), n.d.](29_references.md#source-264))
42. **NVIDIA (n.d.).** *NVIDIA GB200 NVL72* (product page with the specifications table for GB200 NVL72 and the GB200 Grace Blackwell Superchip). NVIDIA Corporation. ([265, NVIDIA (n.d.), n.d.](29_references.md#source-265))
43. **AMD (2026).** *AMD Instinct MI355X GPU* (datasheet, document LE-92703-00-A, 9/26). Advanced Micro Devices, Inc. ([266, AMD, 2026](29_references.md#source-266))
44. **AMD (2025).** *AMD Instinct MI300X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([267, AMD, 2025](29_references.md#source-267))
45. **Elsworth, C., Huang, K., Patterson, D., Schneider, I., Sedivy, R., Goodman, S., Townsend, B., Ranganathan, P., Dean, J., Vahdat, A., Gomes, B. and Manyika, J. (2025).** *Measuring the environmental impact of delivering AI at Google Scale.* arXiv:2508.15734, submitted 21 August 2025. ([268, Elsworth et al., 2025](29_references.md#source-268))
46. **You, J. (2025).** *How much energy does ChatGPT use?* Epoch AI, Gradient Updates, 7 February 2025. ([269, You, 2025](29_references.md#source-269))
47. **Luccioni, A.S., Jernite, Y. and Strubell, E. (2024).** *Power Hungry Processing: Watts Driving the Cost of AI Deployment?* In: Proceedings of the ACM Conference on Fairness, Accountability, and Transparency (FAccT '24), Rio de Janeiro, 3 to 6 June 2024 (arXiv:2311.16863, v3 of 15 October 2024). ([270, Luccioni et al., 2024](29_references.md#source-270))
48. **Patterson, D., Gonzalez, J., Le, Q., Liang, C., Munguia, L.-M., Rothchild, D., So, D., Texier, M. and Dean, J. (2021).** *Carbon Emissions and Large Neural Network Training.* arXiv:2104.10350, submitted 21 April 2021. ([271, Patterson et al., 2021](29_references.md#source-271))
49. **ISO/IEC (2026).** *ISO/IEC 30134-2:2026 Information technology, Data centres key performance indicators, Part 2: Power usage effectiveness (PUE)*, edition 2, January 2026. International Organization for Standardization. ([272, ISO/IEC, 2026](29_references.md#source-272))
50. **Avelar, V., Azevedo, D. and French, A. (eds) (2012).** *PUE: A Comprehensive Examination of the Metric.* The Green Grid, White Paper #49. ([273, Avelar et al., 2012](29_references.md#source-273))
51. **Petrov, A., La Malfa, E., Torr, P.H.S. and Bibi, A. (2023).** *Language Model Tokenizers Introduce Unfairness Between Languages.* Advances in Neural Information Processing Systems 36 (NeurIPS 2023), arXiv:2305.15425. ([274, Petrov et al., 2023](29_references.md#source-274))
52. **OpenAI (n.d.).** *Reasoning models* (API guide). OpenAI. ([275, OpenAI, n.d.](29_references.md#source-275))
53. **Anthropic (n.d.).** *Steering thinking* (Claude API documentation, section Pricing). Anthropic. ([276, Anthropic, n.d.](29_references.md#source-276))
54. **Google (n.d.).** *Gemini thinking* (Gemini API documentation, section Pricing). Google. ([277, Google (n.d.), n.d.](29_references.md#source-277))
55. **Anthropic (n.d.).** *Pricing* (Claude API documentation). Anthropic. ([278, Anthropic, n.d.](29_references.md#source-278))
56. **NVIDIA (2026).** *AIPerf: Comprehensive LLM Benchmarking* (documentation page, presentation of 13 November 2025, updated 2 February 2026). NVIDIA Corporation. ([279, NVIDIA, 2026](29_references.md#source-279))
57. **Erdil, E. (2025).** *Inference economics of language models.* Epoch AI, arXiv:2506.04645 (v1), submitted 5 June 2025. ([280, Erdil, 2025](29_references.md#source-280))
