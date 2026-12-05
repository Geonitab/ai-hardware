# Foundations: what AI computes, and how to measure it {#foundations}

Every later chapter compares hardware, and every comparison needs a shared vocabulary and a shared rule for what a number means. This chapter supplies both. It defines the **binding constraint**, the layer among **L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility** and **L5 Energy** (the five layers of Chapter 1) that limits a given system at a given operating point. It defines the workload classes **W1 Train**, **W2 Prefill**, **W3 Decode**, **W4 Retrieve and embed** and **W5 Perceive at the edge**, the **token ledger**, and the evidence grades **E1 Independently measured** to **E5 Estimate**. It then applies them to the benchmarks and claims a buyer is shown. For T1 (fit beats rank) and T2 (the token ledger is the unit) the chapter establishes the mechanism; whether the ranking of architectures follows is tested in Chapters 4, 14 and 15. It supplies the vocabulary for T0 (the binding constraint moves), which Parts II to V test.

*Research question: For which workload classes does the peak operation rate of an accelerator rank its delivered speed, for which does it not, and what must a comparison state so that two figures can be compared?*

*Answer in brief: Peak operations give the wrong level for decode, where bytes moved and memory capacity set the rate, and are a screen of order of magnitude only for prefill and training; the two phases of inference have opposite ratios of operations to bytes. A comparison is meaningful only as a token-ledger line at a stated model, precision, context length and latency target, with a boundary for energy and cost and an evidence grade. The evidence shows a difference in level, not in ranking: in Case 1 a peak-based bound is about 25 times the bandwidth-and-capacity bound. Whether the bandwidth-and-capacity ratio predicts measured decode throughput between parts better than the peak ratio is tested in Chapters 4, 14 and 15.*

![Method of the book: four tests find the binding layer, then a graded token-ledger line](images/diagram_02_foundations.png)

*Figure 2.1: The method of this chapter. The fit test sets the batch; the roofline, fabric (only if the work spans several accelerators) and site tests are parallel bounds, and the lowest of them names the binding layer; the result is a token-ledger line with an evidence grade. Illustrative: the book's own arrangement of sources cited in the text.*

## The argument in brief

Seven propositions carry the chapter. Each is supported later and states a measurement that would show it wrong; thresholds that no source gives are assumptions of the book and are marked so. Propositions 1 and 2 are established results; the book adds their use at a stated operating point.

1. **Operations and bytes set the rate.** A dense decoder-only model needs about 2N operations per token forward and 6N per training token, and the ratio of operations to bytes moved sets whether arithmetic or memory limits a kernel. *Wrong if* a measured kernel of a dense model exceeds min(peak, bandwidth × intensity) for its counted operations and bytes by more than 20 per cent (a threshold assumed by the book).
2. **The phases of inference have opposite ratios.** Prefill can be compute-bound; decode is memory-bound at interactive batch sizes. *Wrong if* an independent measurement of dense-model decode at a TPOT of 80 ms or less reached MFU within 10 percentage points of prefill on the same system (assumed threshold).
3. **Utilisation is a result; peak is a specification.** Published utilisation runs from 8 to 76 per cent with phase, batch and scale. *Wrong if*, across at least ten published utilisation measurements on one part, the delivered-to-peak ratio varied by less than 20 per cent (assumed threshold).
4. **The binding constraint is the layer with the lowest attainable rate at an operating point**, found by comparing the bounds of up to four tests: fit, roofline, fabric, site. *Wrong if*, in at least three configurations with measured throughput, raising bandwidth or capacity by 25 per cent or more of the layer the tests name raised measured throughput by less than 5 per cent (assumed thresholds).
5. **The unit of comparison is a token-ledger line.** Its terms move against each other, tokens are not a fixed unit, price is not cost, and energy per token needs a boundary. *Wrong if*, across at least ten pairs of published figures for one model, changing the tokeniser, the latency target or the boundary moved the figure by less than 20 per cent (assumed threshold).
6. **Grades are conventions that follow the document type; the empirical claim behind them is that unaudited vendor-submitted results are less reliable than audited ones.** The convention needs no falsifier. *Wrong if*, for at least ten systems with an audited and an unaudited result of the same benchmark, the two differ by less than 5 per cent (an assumed threshold, borrowed from the run-to-run variance MLCommons states for MLPerf Training, not stated for this comparison).
7. **The roofline predicts which resource limits decode and by what ratio; whether that ratio predicts measured decode throughput better than the peak ratio is open.** *Wrong if*, across at least ten audited or independently measured decode results on different parts at one model, precision and latency target (pairs whose two predictors differ by less than the tolerance do not count), the peak-FLOPS ratio predicts the measured throughput ratio within 5 per cent (an assumed threshold, borrowed from the MLPerf Training variance) as well as the bandwidth-and-capacity ratio does.

## What AI computes: matrices, operations and bytes

### Counting operations: 6ND and 2N

A transformer layer is mostly matrix multiplication. Attention is implemented with "highly optimized matrix multiplication code" ([13, Vaswani et al., 2017](29_references.md#source-13)), and the feed-forward and projection layers are matrix products with the weights. Pope et al. add that for large models attention matmuls cost far fewer FLOPs per token than the weight matmuls ([12, Pope et al., 2022](29_references.md#source-12)).

The counting rules have a lineage that is often blurred. Kaplan et al. give the forward cost per token as about 2N + 2 n_layer n_ctx d_model, with N the non-embedding parameters, and, with the backward pass at about twice the forward pass, about 6N operations per training token ([18, Kaplan et al., 2020](29_references.md#source-18)). Hoffmann et al. call C = 6ND, with D training tokens, "the common approximation" ([19, Hoffmann et al., 2022](29_references.md#source-19)). Pope et al. quote the shorthand of 2N matmul FLOPs per token for inference, citing Kaplan et al., who state the forward cost and not the shorthand ([12, Pope et al., 2022](29_references.md#source-12)). PaLM adds an attention term of 12LHQT per training token, for L layers, H heads, head dimension Q and sequence length T ([17, Chowdhery et al., 2022](29_references.md#source-17)).

As a consistency check, the Llama 3 authors report a 405B-parameter model trained on 15.6T tokens with 3.8 × 10^25 operations ([15, Llama Team, 2024](29_references.md#source-15)); 6 × 405 × 10^9 × 15.6 × 10^12 is 3.79 × 10^25 (the multiplication is the book's, E5; the paper does not say it used 6ND). Applying PaLM's attention term to the Llama 3 405B configuration (126 layers, 128 heads, head dimension 128, derived below) gives an attention share of about 7.7 per cent of training operations per token at a sequence length of 8,192 and at most 57 per cent at 131,072, with no causal discount; Kaplan's term gives about 4.0 and 40 per cent (E5).

### Arithmetic intensity and the roofline

Williams, Waterman and Patterson bound the attainable performance of a kernel by the lesser of the machine's peak floating-point performance and its peak memory bandwidth times the kernel's intensity ([11, Williams et al., 2009](29_references.md#source-11)):

attainable performance = min(peak performance, peak bandwidth × intensity)

The authors call the intensity "operational intensity", operations per byte of DRAM traffic after the cache hierarchy has filtered it, and distinguish it deliberately from "arithmetic intensity" ([11, Williams et al., 2009](29_references.md#source-11)). The machine learning literature uses arithmetic intensity for operations per byte of memory access, citing the same paper ([25, Dao et al., 2022](29_references.md#source-25)), and this book follows that usage, counting bytes moved to and from HBM. The **ridge point** is where the bandwidth roof meets the compute roof; its x-coordinate is the minimum intensity needed for peak performance ([11, Williams et al., 2009](29_references.md#source-11)). A kernel left of it is memory-bound, right of it compute-bound.

**A dense layer at two batch sizes.** Take a weight matrix of d × d applied to B tokens at once. It costs about 2Bd² operations. In 2-byte precision with the weights read once from HBM it moves about 2d² bytes, so the intensity is about B operations per byte: about 1 at batch 1 and about 256 at batch 256 (E5; activation traffic, on-chip reuse and sparsity ignored). Set against the ridge points of four data-centre accelerators, with inputs that are vendor specifications (E3) as of 2026-12-04 and quotients that are the book's arithmetic (E5):

| Accelerator (per module or GPU) | Dense BF16 peak, TFLOP/s | HBM bandwidth, TB/s | Ridge point, FLOP/byte | Share of peak reachable at batch 1 | At batch 256 | Source |
|---|---|---|---|---|---|---|
| AMD Instinct MI300X | 1,307.4 | 5.3 | 247 | 0.4% | 100% (above ridge) | ([49, AMD, 2025](29_references.md#source-49)) |
| NVIDIA H100 SXM | 989.5 | 3.35 | 295 | 0.3% | 86.7% | ([43, NVIDIA, n.d.](29_references.md#source-43)) |
| NVIDIA B200 (HGX B200, per GPU) | 2,250 | 8 | 281 | 0.4% | 91.0% | ([44, NVIDIA, n.d.](29_references.md#source-44)), ([45, NVIDIA, n.d.](29_references.md#source-45)) |
| AMD Instinct MI355X | 2,516.6 | 8 | 315 | 0.3% | 81.4% | ([48, AMD, 2026](29_references.md#source-48)) |

Four reading rules apply. NVIDIA prints its Tensor Core figures "with sparsity" and says on its HGX B200, DGX B200 and GB200 pages that dense is half ([44, NVIDIA, n.d.](29_references.md#source-44)), ([45, NVIDIA, n.d.](29_references.md#source-45)) and ([47, NVIDIA, n.d.](29_references.md#source-47)); the H100 page carries only the footnote "With sparsity" ([43, NVIDIA, n.d.](29_references.md#source-43)), so the halving to 989.5 teraFLOPS is the book's arithmetic, which agrees with the 989 trillion operations per second Epoch AI writes for the H100 ([51, You, 2025](29_references.md#source-51)). The 36 PFLOPS of the HGX B200 is for a baseboard of eight GPUs ([44, NVIDIA, n.d.](29_references.md#source-44)), so the per-GPU 2.25 PFLOPS and the 8 TB/s (64 TB/s for the DGX B200 divided by eight) ([45, NVIDIA, n.d.](29_references.md#source-45)) are the book's divisions; another page gives 62 TB/s ([46, NVIDIA, n.d.](29_references.md#source-46)), a ridge point of 290. "B200" is not one number across form factors: the GB200 page lists 10 PFLOPS sparse per Superchip, and 2.5 PFLOPS dense per GPU is the book's division, about 11 per cent above the HGX figure ([47, NVIDIA, n.d.](29_references.md#source-47)). The AMD figures are as recorded from the AMD datasheets, which could not be re-opened for the final check; AMD's ROCm documentation gives the same BF16, FP8 and bandwidth values to the precision it prints ([62, AMD, 2026](29_references.md#source-62)).

Three observations follow. At batch 1 every part reaches under half of one per cent of its dense peak, so the layer is memory-bound by two orders of magnitude. At batch 256 three of the four parts remain below the ridge, so the batch that makes a dense layer compute-bound is about 250 to 315 tokens in one weight read. And the ridge point moved in opposite directions within the two vendors, in BF16: from the H100 to the B200 dense peak rose 2.27 times and bandwidth 2.39 times, so the ridge fell about 5 per cent; from the MI300X to the MI355X peak rose 1.92 times and bandwidth 1.51 times, so it rose about 28 per cent. At 1 byte per weight the intensity per token doubles, and the printed FP8 peaks are twice the BF16 peaks for all four parts, so the batch threshold is unchanged; FP4 is not examined.

## The transformer in service: prefill, decode and the KV cache

A generative request has two phases, which Pope et al. analyse separately because "the two phases have different performance characteristics" ([12, Pope et al., 2022](29_references.md#source-12)). In **prefill**, all input tokens are processed in one parallel forward pass. In **decode**, output tokens are generated one per sequential step, each depending on the one before. Self-attention needs O(1) sequential operations per layer where a recurrent layer needs O(n) ([13, Vaswani et al., 2017](29_references.md#source-13)); that holds across the input tokens of a prompt and not across output tokens, which are produced in order. W2 Prefill therefore reuses every weight across many tokens at once, and W3 Decode only across the requests that happen to be batched together. Serving research names the latencies per phase, time to first token (TTFT) for prefill and time per output token (TPOT) for decode ([23, Zhong et al., 2024](29_references.md#source-23)), and Splitwise states that "despite state-of-the-art batching and scheduling, the token generation phase underutilizes compute resources" ([24, Patel et al., 2024](29_references.md#source-24)). 

**The KV cache.** The keys and values of every layer must be held in memory throughout decoding, and the footprint "gives rise to a large amount of memory traffic to load the parameters and KV cache from high-bandwidth memory (HBM) into the compute cores for each step" ([12, Pope et al., 2022](29_references.md#source-12)). For a 500B-plus model with multihead attention at batch 512 and context 2,048, the cache is 3 TB, three times the parameters; at small batch the weight load dominates, and at 2,048 tokens or more with batch 512 or more the cache load dominates ([12, Pope et al., 2022](29_references.md#source-12)).

**Sizing it.** The cache per token is 2 (keys and values) × KV heads × head dimension × layers × bytes per element, the form the vLLM paper uses for OPT-13B ([14, Kwon et al., 2023](29_references.md#source-14)). The Llama 3 paper gives 32, 80 and 126 layers for the 8B, 70B and 405B models, each with 8 key-value heads, and model dimensions of 4,096, 8,192 and 16,384 with 32, 64 and 128 attention heads ([15, Llama Team, 2024](29_references.md#source-15)). The paper does not print the head dimension; 128 follows from dividing model dimension by heads and is the book's derivation. In 16-bit precision the per-token cache is 131,072 bytes (128 KiB), 327,680 bytes (320 KiB) and 516,096 bytes (504 KiB), and at the 131,072-token window the 405B cache is about 63 GiB per sequence (E5, excluding memory-management overhead and weights).

**Grouped-query attention.** The Llama 3 authors use grouped-query attention (GQA) with 8 key-value heads "to improve inference speed and to reduce the size of key-value caches during decoding" ([15, Llama Team, 2024](29_references.md#source-15)). GQA lets groups of query heads share one key head and one value head; the paper that introduced it states the saving of a factor H for multi-query attention ([16, Ainslie et al., 2023](29_references.md#source-16)), and H/G for G groups is the book's generalisation. Even with GQA the cache is not small beside the weights: the 405B weights occupy 810 GB in BF16, and at 131,072 tokens the KV read of one sequence equals the weight read when about 12 sequences are batched (E5). Beyond that batch the cache, not the weights, sets the bytes moved per step.

**Scope of this arithmetic.** The thresholds and sizes cover dense layers with multi-head or grouped-query attention and full-length 16-bit caches. Mixture-of-experts layers read between the active and the total parameter bytes (approaching the total once a batch has touched most experts) while operations follow the active parameters, so the dense threshold does not carry over (the book's reasoning, not quantified here). DeepSeek-V3 uses Multi-head Latent Attention to make inference efficient ([22, DeepSeek-AI, 2024](29_references.md#source-22)); sliding-window attention, KV quantisation, prefix caching, offload and speculative decoding also change the bytes per step. No source examined here quantifies these, so they are outside the evidence of this chapter.

**Mixture of experts.** In a sparsely-gated mixture-of-experts layer a trainable gating network selects a sparse combination of feed-forward sub-networks per input ([20, Shazeer et al., 2017](29_references.md#source-20)). Mixtral 8x7B routes each token to two of eight experts per layer, so a token has access to 47B parameters but uses 13B active (about 28 per cent) ([21, Jiang et al., 2024](29_references.md#source-21)); DeepSeek-V3 activates 37B of 671B (about 5.5 per cent) ([22, DeepSeek-AI, 2024](29_references.md#source-22)). Active parameters set inference compute and serving memory is proportional to the total ([21, Jiang et al., 2024](29_references.md#source-21)), so N in 2N is the active count and the capacity requirement is the total.

### Worked example: roofline, KV-cache and the four tests

The script reproduces the ridge-point table, the KV sizes and two decode cases through tests 1 and 2 of the binding-constraint section. Peaks are vendor specifications (E3), sizes follow the Llama 3 paper, and results are derived bounds (E5).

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

def kv(layers, kv_heads=8, head_dim=128, nbytes=2):
    """KV cache bytes per token: 2 (K, V) x heads x head_dim x layers x bytes"""
    return 2 * kv_heads * head_dim * layers * nbytes
for name, layers in (("8B", 32), ("70B", 80), ("405B", 126)):
    print(name, kv(layers), "B/token;", kv(layers) * 131072 / 2**30, "GiB")
print("405B: batch where KV read = weight read:",
      2 * 405e9 / (kv(126) * 131072))

def decode_bound(n, layers, hbm, bw, peak, accs=1, ctx=8192, tpot=0.050):
    """Tests 1 and 2 at a TPOT target (50 ms, assumed): the largest batch that
    fits AND whose step time meets the target, then tokens/s per accelerator.
    BF16, HBM fully usable, no overhead, no fabric time (test 3 not run)."""
    w, kv_seq = 2 * n, kv(layers) * ctx
    b_fit = int((hbm * accs - w) // kv_seq)              # 1. fit
    b_tpot = int((tpot * bw * accs - w) // kv_seq)       #    TPOT: step <= target
    b = min(b_fit, b_tpot)
    if b < 1:
        return "does not fit" if b_fit < 1 else "misses the TPOT target"
    t_mem = (w + b * kv_seq) / (bw * accs)               # 2. roofline
    t_cmp = b * 2 * n / (peak * accs)
    return (f"batch {b} (fit {b_fit}), {t_mem*1e3:.1f} ms vs {t_cmp*1e3:.2f} ms, "
            f"{b / max(t_mem, t_cmp) / accs:,.0f} tok/s per GPU, "
            f"{1 / max(t_mem, t_cmp):.1f} tok/s per user")
H100, MI300X = (80e9, 3.35e12, 989.5e12), (192e9, 5.3e12, 1307.4e12)
print("8B, 1 H100:     ", decode_bound(8e9, 32, *H100))
print("70B, 1 H100:    ", decode_bound(70e9, 80, *H100))
print("70B, 2 H100:    ", decode_bound(70e9, 80, *H100, accs=2))
print("70B, 1 MI300X:  ", decode_bound(70e9, 80, *MI300X))
# Test 4 for the 8B case: 700 W chip TDP bounds chip power only
rate = 59 / ((16e9 + 59 * kv(32) * 8192) / 3.35e12)   # 8B case, tokens/s
print(f"J/token {700 / rate:.2f}; tok/s per MW {rate / 700 * 1e6:,.0f}")
```

The output reproduces the table above, KV sizes of 128, 320 and 504 KiB per token (16, 40 and 63 GiB per 131,072-token sequence), a break-even batch of about 12 for the 405B model, and the case results used in the next section, at an assumed TPOT target of 50 ms. The bounds ignore kernel overhead, activations and any HBM reserve; reserving 10 per cent would cut the 8B batch to 52 and the bound by about 3 per cent.

## Latency, throughput, utilisation and MFU

**Latency** is time per request, in two parts for generation, TTFT and TPOT. **Throughput** is output tokens per second summed over concurrent requests. **Utilisation** is the fraction of a named resource that is busy; here, floating-point throughput. Each chapter defines the sense in which it uses the word (delivered over peak here, share of capacity served in Chapter 15, goodput in Chapter 23), and a figure is not compared across senses.

Model FLOPs utilisation (MFU), introduced in the PaLM paper, is observed throughput in tokens per second divided by the theoretical maximum of a system at peak FLOPs, where that maximum counts only the forward and backward operations the model needs, not rematerialisation ([17, Chowdhery et al., 2022](29_references.md#source-17)). Hardware FLOPs utilisation (HFU) counts what the hardware executes, recomputation included; the PaLM authors reject it as a cross-system metric because the count depends on system and compiler, and report 57.8 per cent HFU against 46.2 per cent MFU for PaLM 540B ([17, Chowdhery et al., 2022](29_references.md#source-17)). HFU is a different metric and is never quoted as MFU. Both divide by a vendor peak and inherit its precision and sparsity convention (E3).

Published training values are modest. PaLM 540B on 6,144 TPU v4 chips reached 46.2 per cent with the attention term and 45.7 per cent without it; the book reproduces the second from the paper's inputs, 238.3 thousand tokens per second × 6 × 540 × 10^9 over 275 × 10^12 × 6,144, which is 0.457. The same paper places GPT-3 at 21.3 per cent, Gopher at 32.5 and Megatron-Turing NLG at 30.2 ([17, Chowdhery et al., 2022](29_references.md#source-17)). Llama 3 405B on H100s is reported at 43 per cent on 8,192 GPUs, 41 on 16,384 and 38 at a sequence length of 131,072 ([15, Llama Team, 2024](29_references.md#source-15)); 430 teraFLOPs at 43 per cent implies a peak near 1,000, consistent with 989.5. The highest training MFU in these two sources is 46.2 per cent; Chapter 13 reports higher values for large runs (38 to 56 per cent). PaLM and Pope et al. are E2 (the arXiv versions are cited and the figures quoted agree with the published versions, JMLR 24(240), 2023 and MLSys 2023); for the Llama 3 technical report no peer-reviewed version was found (E4). All are the builders' own measurements of tuned runs on their own systems, a selection of best cases, and fleet utilisation in production is not in this chapter's evidence.

For inference the pattern is sharper. In Pope et al.'s Table 2 (PaLM 540B, 64 TPU v4 chips, 2,048-token context) prefill reaches 43 per cent at batch 1 and 76 per cent at batch 512, while decode reaches 14 per cent at batch 64 and 33 per cent at batch 512; "the MFU for decode is typically much lower than for prefill" ([12, Pope et al., 2022](29_references.md#source-12)). The low-latency columns use int8 weights and the high-throughput columns bfloat16. For PaLM 62B decode is at 8 per cent (batch 32) and 37 per cent (batch 512) and prefill at 36 and 73 ([12, Pope et al., 2022](29_references.md#source-12)). Smaller batches, needed for the lowest latency, "result in worse MFU, resulting in a higher total cost (in terms of chip-seconds or dollars) per token" ([12, Pope et al., 2022](29_references.md#source-12)). Against FasterTransformer on A100s, a 32-way tensor-parallel configuration reached at most 33 per cent MFU against 46 per cent for 16-way, which the authors attribute, as "likely", to communication ([12, Pope et al., 2022](29_references.md#source-12)). None of this carries to GPUs without measurement.

## The binding constraint and the workload classes

For a system, a workload class and a stated operating point (model, precision, context length, latency target), the **binding constraint** is the layer with the lowest attainable rate: the layer whose relaxation, with the others held constant, would raise token-ledger output at that point. It is never a property of a chip alone. Two senses are kept apart: the roofline gives a kernel-level ceiling from compute or bandwidth, while capacity, fabric and site are deployment-level limits.

Every test but the first returns one quantity, an upper bound on output tokens per second per accelerator at the operating point, and the binding layer is the test with the lowest bound. The first test returns a precondition. The batch is not free: it is the largest batch that fits and whose step time meets the TPOT target; if the target is missed even at batch 1, the part does not meet it at that operating point.

| Test | Observable and unit | Returns |
|---|---|---|
| 1. Fit (precondition) | Weights plus KV cache per sequence (GB) against the HBM of the accelerators in one replica (GB) | The largest batch that fits; below 1, the replica needs more accelerators (L2 Memory, capacity). Not a rate |
| 2. Roofline | Bytes read and operations per step at that batch (GB, FLOP) against bandwidth and peak | Batch divided by the larger of memory time and arithmetic time, then divided by the accelerators in the replica: L2 Memory (bandwidth) if memory time is larger, otherwise L1 Silicon |
| 3. Fabric (more than one accelerator only) | Communication time per step (ms): collectives per step × latency per collective, plus bytes divided by link bandwidth | Batch divided by step time plus communication time, or by the larger of the two where communication overlaps compute, per accelerator: L3 Interconnect if it lowers the bound. The latency term can bind in small-message decode. No measured communication time for the cases is in the sources opened (a link specification, such as NVLink 1.8 TB/s for the HGX B200 ([44, NVIDIA, n.d.](29_references.md#source-44)), is a specification and not a communication time), so the test is stated and not computed |
| 4. Site | Provisioned power per accelerator at the meter, P_cap (W), and joules per token at the meter attributed to one accelerator | P_cap divided by joules per token, assumed constant over the batch range: L4 Facility or L5 Energy if it is the lowest bound |

The site test separates L4 from L5 only with the operator's disclosure. For L4 the observables are provisioned power, cooling capacity and rack density (kW per rack) against the rack power at the operating point; for L5, contracted energy and its availability (MW, MWh) against the fleet's draw. A date, such as energisation or grid connection, is a gate and not a rate: the test returns pass or fail for it. A buyer on a cloud or in colocation reads these from the provider's or operator's disclosures; without them the test returns "site" and cannot say which layer. Tokens per second per megawatt is 10^6 divided by joules per token; SemiAnalysis's continuous benchmark reports tokens per provisioned megawatt on a sum of thermal design power ([36, Chen et al., 2025](29_references.md#source-36)), a provisioned and not a metered basis. Chapters 16 to 19 give the evidence; this chapter does not claim that L4 and L5 bind today.

**Case 1: Llama 3 8B decode on one H100.** BF16, 8,192-token context, W3, with a TPOT target of 50 ms (20 tokens per second per user), an assumption. *Fit:* the weights take 16 GB of the 80 GB and each sequence's cache is 1.07 GB (131,072 bytes per token × 8,192), so 59 sequences fit with no overhead; a batch of 256 cannot be held at this context. *Roofline:* at batch 59 the step reads about 79 GB, which takes 23.7 ms at 3.35 TB/s, meeting the target, against 0.95 ms of arithmetic; the intensity is about 12 FLOP/byte against a ridge point of 295, so bandwidth sets the step, at about 2,490 tokens per second per accelerator and 42 per user. That is a maximum at the largest batch that fits, not a recommendation; peak operations alone would give about 61,800 tokens per second, about 25 times higher (989.5 TFLOP/s divided by 16 GFLOP per token, E5). *Fabric:* one accelerator, not applicable. *Site:* the module's 700 W maximum thermal design power bounds chip power only ([43, NVIDIA, n.d.](29_references.md#source-43)); it gives 0.28 J per token and about 3.6 × 10^6 tokens per second per megawatt for scale. A site result needs P_cap and measured energy at the meter, so the test is not completed. The binding layer among the computed bounds is L2 Memory, capacity first and then bandwidth.

**Case 2: Llama 3 70B in BF16, where the fit test discriminates.** The weights are 140 GB (a nominal 70 × 10^9 parameters at 2 bytes), the cache is 327,680 bytes per token, 2.68 GB per 8,192-token sequence ([15, Llama Team, 2024](29_references.md#source-15)), and the TPOT target is again 50 ms. *Fit:* on one H100 the weights exceed the 80 GB, so the replica needs at least two H100; one MI300X, at 192 GB as recorded from its datasheet ([49, AMD, 2025](29_references.md#source-49)), passes. Two H100 hold 7 sequences and one MI300X 19; capacity, not the target, sets both batches. AMD's ROCm documentation prints the capacity in GiB ([62, AMD, 2026](29_references.md#source-62)); if that unit applies, the MI300X would hold 24 sequences, at about 622 tokens per second. *Roofline:* the MI300X step reads about 191 GB at batch 19 in 36.0 ms, meeting the target, against 2.0 ms of arithmetic, a bound of about 527 tokens per second on its single accelerator and 28 per user. The H100 pair, at batch 7, reads about 159 GB over twice the bandwidth, 23.7 ms per step, a bound of about 148 per accelerator and 42 per user; the batches differ (7 and 19), so the per-accelerator figures are maxima at unlike batches. *Fabric:* applies to the H100 pair and not to the MI300X and is not computed, so the H100 figure omits the term that applies to it. The parts differ first in the fit result and the accelerators a replica needs, which peak operations do not show.

| Class | Unit of work | What limits it (the book's working classification) | Latency sensitivity | Evidence in this chapter |
|---|---|---|---|---|
| W1 Train | One training step; a run of 6ND operations | L1 per chip at large batch is the book's classification and is not evidenced here: MFU of 21.3% to 46.2% (PaLM table and Llama 3 report; Chapter 13 reports higher) leaves most of peak unattributed, and Llama 3 explains its fall from 43% to 41% by a smaller batch per data-parallel group, not by the fabric | Time to train, hours to weeks; no per-token target | ([17, Chowdhery et al., 2022](29_references.md#source-17)), ([15, Llama Team, 2024](29_references.md#source-15)) |
| W2 Prefill | A forward pass over the input tokens | L1 at large batch (76% MFU, PaLM 540B); lower at batch 1 (43%) | TTFT, seconds | ([12, Pope et al., 2022](29_references.md#source-12)) |
| W3 Decode | One sequential step per output token | L2 by the roofline; observed on an H100 for 1.3B to 13B models (E1); PaLM 540B decode MFU of 14% to 33% is consistent with a memory limit and does not prove one | TPOT, tens of milliseconds (80 ms and 15 ms in the MLPerf DeepSeek-R1 tiers) | ([12, Pope et al., 2022](29_references.md#source-12)), ([26, Recasens et al., 2025](29_references.md#source-26)), ([29, MLCommons, 2026](29_references.md#source-29)) |
| W4 Retrieve and embed | Embedding of documents and queries, then vector search | Embedding has the character of W2; search is a memory-access workload (the book's classification) | Bulk for indexing, interactive for query | Chapters 7 and 9 |
| W5 Perceive at the edge | Inference of a perception model at or near the sensor | Power and latency envelope at the site of use (the book's classification) | Real time at the device | Chapter 7 |

Recasens et al. profiled an H100 serving models of 1.3B to 13B parameters under vLLM and found that "large-batch inference remains memory-bound, with most GPU compute capabilities underutilized due to DRAM bandwidth saturation as the primary bottleneck" ([26, Recasens et al., 2025](29_references.md#source-26)). The grade is E1, with limits: one GPU type, small models, an arXiv version without verified peer review. No independent study of decode for models of 70B or larger, or on non-NVIDIA hardware, was found.

## The token ledger

### The terms

The **token ledger** is the set of quantities in which this book compares architectures. A ledger line is valid only when it states the model, the numerical precision, the context length (input and output) and the latency target at which it was obtained, together with an evidence grade and an as-of date. Chapter 15 holds the record.

| Term | Unit | Boundary | Must be stated with it |
|---|---|---|---|
| Tokens per second per user | tokens/s for one request stream, the reciprocal of TPOT | One request, after the first token | Context length, concurrency at which it was measured |
| Tokens per second per accelerator | output tokens/s summed over users, divided by accelerators in the system under test | The accelerators counted (a GPU, a module, a package); host and fabric excluded | Whether prompt tokens are counted; the TTFT and TPOT limits met |
| Tokens per second per rack | the same, for the accelerators in one rack | The rack, including its fabric; not per-accelerator times count unless scaling is shown to be linear | The rack configuration and the parallelism used |
| Joules per token at the wall | J per generated token | AC power of the system under test at its wall input over a performance run | What the system contains (node, rack); measured or estimated |
| Joules per token at the meter | J per generated token | The utility meter of a facility: IT equipment plus cooling and power conversion | The PUE or overhead method and the year; for cloud or colocation, provider-reported or not stated |
| Euro per million tokens | € per 10^6 tokens, input and output separately | Cost to the operator: capital, energy, facility, staff; not the list price | The input-to-output mix, cost components, utilisation assumed, currency date |

**Scope of the unit.** Output tokens per second is the unit of W3. W2 is measured in input tokens per second and TTFT; W1 in training tokens per second per accelerator and time to train; W4 in documents or embeddings per second; W5 in inferences per second and joules per inference. The token ledger is the unit for generative W1 to W3; W4 and W5 keep units of their own (the book's scope, set in Chapter 7), and workloads outside W1 to W5, such as HPC simulation, are outside it.

"At the wall" follows the boundary of MLPerf Power, which measures the average AC power of the entire system at the wall and states that thermal design power or power-supply ratings "are not measured or validated by MLCommons" ([32, MLCommons, 2026](29_references.md#source-32)). "At the meter" follows the PUE boundary of the Green Grid white paper (E5): total facility energy, "measured at the utility meter" of a dedicated facility ([54, Avelar et al., 2012](29_references.md#source-54)).

The terms move against each other. NVIDIA's AIPerf documentation illustrates the trade-off between throughput per GPU and tokens per second per user for a 0.6B-parameter model and states that "you cannot optimize both metrics simultaneously" ([60, NVIDIA, 2026](29_references.md#source-60)). It is a vendor documentation example (E4) whose token counting the excerpt does not define, so its numbers are not used. Erdil's model derives the same trade-off for frontier models by theory (a preprint, E5) ([61, Erdil, 2025](29_references.md#source-61)).

### Tokens are not a fixed unit

A token count depends on the tokeniser and the language. Petrov et al. measured the same sentences, from the FLORES-200 corpus translated into 200 languages, and found tokenisation lengths that differ by up to 15 times, even for tokenisers trained for multilingual support ([55, Petrov et al., 2023](29_references.md#source-55)). Under the ChatGPT and GPT-4 tokeniser the premium over English was 1.60 for French, 1.58 for German and for Swedish, 1.64 for Italian and 2.64 for Bulgarian, and 15.05 for Shan; under the GPT-2 and RoBERTa tokenisers Swedish was 1.95 ([55, Petrov et al., 2023](29_references.md#source-55)), Appendix C. These are peer-reviewed measurements (E2) of 2023 tokenisers and show the effect, not current values. For a European buyer the arithmetic is direct: a Swedish document needing 1.58 times the tokens of its English equivalent costs 1.58 times as much under a per-token price. The ratio for the buyer's own corpus is a field of the records below.

Reasoning models add tokens that the user does not see. OpenAI documents that reasoning tokens are not visible through the API, occupy context-window space and "are billed as output tokens" ([56, OpenAI, n.d.](29_references.md#source-56)); Anthropic documents that thinking tokens are billed as output tokens and that the billed count does not match the visible count ([57, Anthropic, n.d.](29_references.md#source-57)); and Google documents that for Gemini thinking models "response pricing is the sum of output tokens and thinking tokens" ([58, Google, n.d.](29_references.md#source-58)). These are vendor documentation (E3), undated. In Anthropic's illustrative usage object 312 of 348 output tokens are thinking tokens; if the other 36 are the visible answer, billed output is 9.7 times visible output (E5; an example, not an average).

### Price is not cost

Anthropic's public list, in US dollars per million tokens as of 2026-12-04, gives for Claude Sonnet 5.5 $2 for base input, $10 for output and $0.10 for cache hits, and for Claude Opus 5.5 $4, $20 and $0.20; cache writes cost 1.25 or 2 times base input depending on duration ([59, Anthropic, n.d.](29_references.md#source-59)). The list says nothing of the provider's cost of serving, margin or subsidy. An input token's price depends on a cache hit, a property of the workload, and a blended price rests on an assumed mix, as Artificial Analysis's 7:2:1 ratio of cache-hit, input and output tokens ([39, Artificial Analysis, 2026](29_references.md#source-39)). That mix on the Sonnet 5.5 list gives $1.47 per million tokens, and an uncached 1:1 mix $6.00 (E5, the book's arithmetic): a fourfold difference from the mix alone. The ledger term is euro per million tokens as a cost, built in Chapter 21 from capital, energy, facility and utilisation; list prices appear in Chapter 15 only as a separately labelled series.

### Energy per token needs a boundary

Five published figures for the energy of AI computing look comparable and are not.

| Source | What was measured or estimated | Boundary | Figure | Grade |
|---|---|---|---|---|
| Google ([50, Elsworth et al., 2025](29_references.md#source-50)) | Median Gemini Apps text prompt, May 2025 | Comprehensive: active accelerators 0.14 Wh, host CPU and DRAM 0.06, idle capacity 0.02, data-centre overhead 0.02 | 0.24 Wh per prompt (864 J) | E4 (provider-reported; preprint) |
| Google ([50, Elsworth et al., 2025](29_references.md#source-50)), narrower method | The same prompt | Active accelerators only, sampled from the 10% most efficient data centres | 0.10 Wh | E4 |
| Epoch AI ([51, You, 2025](29_references.md#source-51)) | A typical GPT-4o query in ChatGPT, from public information | Node plus facility uplift: 1,500 W per H100 at 70% of peak power on average, 10% utilisation, 500 output tokens, 100B active parameters, all assumed | About 0.3 Wh per query; 2.16 J per output token (derived) | E5 |
| Luccioni et al. ([52, Luccioni et al., 2024](29_references.md#source-52)) | Text generation, 1,000 inferences per model, no batching | Node of 8 A100 GPUs measured with CodeCarbon, idle GPUs of the node included, no facility overhead | Median 0.042 kWh per 1,000 inferences (151 J each) | E2 (FAccT 2024; the measurement is also independent) |
| Patterson et al. ([53, Patterson et al., 2021](29_references.md#source-53)) | Training of GPT-3, arXiv version | The authors' estimate from reported processor power and PUE and an assumed system size | 1,287 MWh | E5 (the authors' estimate; arXiv version) |

The Google paper states a fleetwide average PUE of 1.09, which agrees with its overhead term (9 per cent of the 0.22 Wh inside the IT boundary is 0.02 Wh, the book's check); it excludes external networking, end-user devices and training, and gives no token count for the median prompt, so no joules-per-token figure can be derived from it ([50, Elsworth et al., 2025](29_references.md#source-50)). The factor of 2.4 between 0.24 and 0.10 Wh differs in boundary (host, idle capacity and overhead add 0.10 Wh) and in sample (0.14 Wh for the accelerators in the comprehensive row against 0.10 Wh for the sampled efficient sites). The boundaries (accelerator only, node with idle devices, node with a facility uplift, comprehensive fleet) are the book's classification (E5) and must not be mixed.

The meter boundary uses the PUE definition of the Green Grid white paper (E5): total facility energy, measured at the utility meter of a dedicated facility, divided by IT equipment energy ([54, Avelar et al., 2012](29_references.md#source-54)); the formal source is ISO/IEC 30134-2, which this chapter did not consult. The three boundaries nest: the system at the wall, the facility at the facility meter, the grid at the meter of the supply; a figure is stated at one of them and is not compared with a figure at another. PUE's definition and limits are treated in Chapter 19. *AI Environment*, Chapters 5, 6 and 10, treats the footprint of a model and of a use, including the same Google figures, and the rebound of demand ([7, Nordqvist, 2026](29_references.md#source-7)). How European law treats compute and energy reporting is the subject of Chapter 22.

## Evidence grades

Every quantitative claim about a product carries one of five grades, and a chapter never states a figure at a higher grade than its source supports. The grade follows the type of the version cited.

| Grade | Definition | Examples in this chapter |
|---|---|---|
| **E1 Independently measured** | A third party ran the measurement with a method it published (for example an audited MLPerf result, or a measurement by a customer or university with the method stated) | Recasens et al. on H100 decode; InferenceMAX measurements run with its open-source method, with limits; Artificial Analysis for endpoints |
| **E2 Standard or peer-reviewed** | A standard, a regulation, a document filed with a regulator (an annual report or a 10-K: filings are E2 as regulator-filed documents), or a peer-reviewed publication in the version cited or one confirmed for the same paper | Williams et al.; MLPerf rules; Pope et al. (MLSys 2023) and PaLM (JMLR 24(240), 2023), whose published versions carry the figures quoted; Luccioni et al. (FAccT 2024) |
| **E3 Vendor specification** | A vendor's datasheet or published specification; peak figures are specifications, not results | The peak and bandwidth figures of the ridge-point table; price lists; vendor billing documentation |
| **E4 Vendor-reported result** | What a vendor or builder reports about its own product, including technical reports and preprints with no peer-reviewed version found (a preprint is E4 until peer review), vendor blogs and posts, and unaudited vendor-submitted benchmark submissions | Google's 0.24 Wh (a preprint); the AIPerf example; the Llama 3, Mixtral and DeepSeek-V3 reports; vendor comparisons below |
| **E5 Estimate** | Estimates, derivations, and definitions taken from white papers | Patterson et al.'s GPT-3 energy (the authors' calculation); Epoch's 0.3 Wh; the Green Grid definition of PUE; every quotient in this chapter |

Three notes on application. A peak is E3 whatever it is called, so MFU and a ridge point, which divide by it, are E5 quotients of E3 inputs. A builder's measurement in a peer-reviewed paper is E2, with the builder-reported limitation stated beside it. Luccioni et al. is an independent measurement that also meets the E1 definition; the book grades it E2 because it cites the peer-reviewed paper.

## The benchmark landscape

### MLPerf

MLPerf is the benchmark suite of MLCommons and has a published method, rules and an audit step. The rules documents cited here are the master branches as retrieved on 2026-12-04; they carry no version tag, and the Inference rules already contain the v6.1 benchmarks. **Training** measures the time to train to a defined quality target ([27, Mattson et al., 2020](29_references.md#source-27)). The clock starts before the system touches the dataset and may not be paused, and the result is the mean of a benchmark-specific number of runs after dropping the highest and the lowest ([30, MLCommons, 2026](29_references.md#source-30)). MLCommons puts the remaining variance at very roughly ±2.5 per cent for imaging and ±5 per cent for other benchmarks ([33, MLCommons, 2026](29_references.md#source-33)). The quality targets of the LLM pretraining benchmarks are log-perplexity thresholds on C4, not production runs ([33, MLCommons, 2026](29_references.md#source-33)).

**Inference** has divisions, availability categories and scenarios. The Closed division "requires using pre-processing, post-processing, and model that is equivalent to the reference", allows calibration for quantisation and no retraining; the Open division allows arbitrary models, retraining included ([29, MLCommons, 2026](29_references.md#source-29)). The rules list a third, Network division for the Datacenter suite ([29, MLCommons, 2026](29_references.md#source-29)). MLCommons calls the Closed division the "apples-to-apples" comparison, so Open results are not comparable across submitters ([32, MLCommons, 2026](29_references.md#source-32)). The Closed accuracy requirement is typically 99 per cent of a reference score ([29, MLCommons, 2026](29_references.md#source-29)), a one per cent slack.

The **availability category** says whether a system could be bought. An *Available* system has available pricing, has shipped to at least one third party, has public evidence of availability and is "reasonably available" to further third parties by the submission date ([31, MLCommons, 2026](29_references.md#source-31)). A *Preview* system did not qualify at the previous submission but will in the next one after 140 days or by the next MLPerf submission date, whichever is later ([31, MLCommons, 2026](29_references.md#source-31)); *RDI* (research, development or internal) is the residual category. A Preview number is a commitment, not a result on shipped silicon.

The **scenario** says how load arrives. In *Server*, queries arrive by a Poisson process with a benchmark-specific latency constraint at the 99th percentile, and the metric is the maximum Poisson throughput supported; *Offline* has no latency constraint, a best-case figure ([29, MLCommons, 2026](29_references.md#source-29)). The rules table has a row "Server/Interactive", and for DeepSeek-R1 Server is TTFT/TPOT of 2,000 ms and 80 ms and Interactive 1,500 ms and 15 ms ([29, MLCommons, 2026](29_references.md#source-29)); reading Interactive as the stricter variant of Server is the book's inference, since the rules do not define it. TPOT is an average interval, not a tail, and the limits are set per model by the working group, not by a buyer's service-level agreement ([29, MLCommons, 2026](29_references.md#source-29)).

**Audit, review and their limits.** Only Available submissions in the Closed division are auditable, and each round audits up to two: one at random and zero or one chosen by the review committee ([29, MLCommons, 2026](29_references.md#source-29)). Most results are therefore not audited, and Preview, RDI and Open results never are. Submissions also undergo a confidential review by a committee that includes a representative of each submitter ([31, MLCommons, 2026](29_references.md#source-31)); that review is not the audit, and this book grades an unaudited submission E4. MLCommons acknowledges that "cherry-picking or unfairly advantaged submissions cannot always be conclusively proven" ([30, MLCommons, 2026](29_references.md#source-30)) and that published results "are sometimes modified or invalidated" ([32, MLCommons, 2026](29_references.md#source-32)). The founders gave no single score because "no weighting scheme is universally representative" and submitters may omit benchmarks ([27, Mattson et al., 2020](29_references.md#source-27)); each row is one submitter on one stack and platform ([33, MLCommons, 2026](29_references.md#source-33)), so a result describes one configuration.

**The latest rounds, as of 2026-12-04.** *Observable.* For MLPerf Inference v6.1, published on 16 September 2026, MLCommons states that for DeepSeek-R1 the best per-accelerator Server result was 5.7 times better than in v5.1 a year earlier ([34, MLCommons, 2026](29_references.md#source-34)). That compares best results across two rounds that mix hardware, software and categories, not one system (E4).

*Expected.* MLCommons states that "MLPerf Endpoints will replace Inference in our family of benchmarks for the datacenter" and that more than half of v6.1 submitters used the new API-centric harness ([34, MLCommons, 2026](29_references.md#source-34)); the form and date of Endpoints results were not found. *Expected, from the rules:* Preview systems must qualify as Available by the next qualifying submission ([31, MLCommons, 2026](29_references.md#source-31)); whether they do is observable only when those results appear. Whether continuous benchmarks take over the role of audited rounds is *speculation*.

### Power

MLPerf Power is optional. For Inference Datacenter it measures the average AC power of the whole system at the wall over the performance run ([32, MLCommons, 2026](29_references.md#source-32)). The inference method requires a SPEC-certified power meter, whereas for large training systems the method uses "a combination of hardware counters for compute and estimation for switching subsystems" ([28, Tschand et al., 2025](29_references.md#source-28)). The boundary is the system under test, not the data centre (the facility boundary of the ledger is above).

### Independent continuous benchmarks

InferenceMAX, from SemiAnalysis, launched on 9 October 2025 as an open-source continuous benchmark. It uses random token sequences to avoid prefix caching, sweeps concurrency to trace the throughput-versus-interactivity frontier, takes configurations submitted by vendors, and reports throughput per GPU, cost per million tokens and tokens per provisioned megawatt ([36, Chen et al., 2025](29_references.md#source-36)). Its authors state its limits: "far from perfect", prefix caching and real datasets excluded, and wide expert parallelism with disaggregated prefill covered only for NVIDIA's rack-scale DeepSeek-R1 runs and not yet on multi-node 8-way systems; cost rests on their own total-cost assumptions and power on a sum of TDP, which "is not the same as expected average power" ([36, Chen et al., 2025](29_references.md#source-36)). As retrieved on 2026-12-04 it is named InferenceX, is Apache-2.0, runs continuously and argues that fixed-date benchmarks "quickly go stale"; the README is a project description, not a method specification, and the hardware is supplied by named vendors and cloud providers, a possible conflict of interest ([37, SemiAnalysis, 2026](29_references.md#source-37)). This book grades its throughput measurements E1, for the October 2025 method and with these limits (independently run, but vendors tune the recipes), and its cost figures E5.

Artificial Analysis measures API endpoints rather than chips: time to first token, output speed and end-to-end latency, benchmarked every 6 hours from Google Cloud us-central1, as the mean of run medians over 5 days (methodology version 3.0.0, 3 November 2026) ([38, Artificial Analysis, 2026](29_references.md#source-38)). The provider's hardware, batch and quantisation are not always disclosed, and the times include network latency ([38, Artificial Analysis, 2026](29_references.md#source-38)). Epoch AI's database of over 500 GPU clusters is a compiled dataset with estimated cost and power draw, not a benchmark (E5) ([40, Epoch AI, 2026](29_references.md#source-40)).

### Vendor-run claims

Vendor comparisons are E4, and two documented conditions explain why they cannot be read on their headline. The first is a different software stack. On 14 December 2023 NVIDIA published H100 measurements with TensorRT-LLM and FP8 kernels (Llama 2 70B, 2,048 input and 128 output tokens) and stated that AMD's launch comparison had used vLLM and "did not use optimized software"; the MI300X bar in NVIDIA's chart was "inferred data based on AMD's claimed speedup" ([41, Salvator & Eassa, 2023](29_references.md#source-41)). This is one party's document in a two-sided dispute: no AMD-originated claim was examined, the document does not give the precision AMD used, and the software has changed since.

The second is a headline ratio that rests on a different configuration. NVIDIA's Hot Chips 2024 slide claims "30x real-time MoE inference" for GB200 against H100 on a 1.8T-parameter mixture-of-experts model at a 50 ms token latency per GPU; the footnote states 8 air-cooled HGX H100 against 18 liquid-cooled GB200 Superchips in an NVL36, an input of 32,768 and an output of 1,024 tokens, a first-token latency of 5 s, and "Projected performance subject to change" ([42, Tirumala & Wong, 2024](29_references.md#source-42)). The slide does not name the H100 precision, and the deck does not show whether the ratio is like for like; the book makes no claim about it.

### What each hides

| Source | Answers | Hides | Grade |
|---|---|---|---|
| MLPerf Training | Time to a quality target on a stated system | Production jobs; cost; most results unaudited; omitted benchmarks | E2 method; E1 audited or E4 result |
| MLPerf Inference | Throughput under a latency constraint at a stated accuracy | Real traffic mix, context mix, multi-turn state; Preview is not purchasable; one stack per row | E2 method; E1 audited or E4 result |
| MLPerf Power | Wall power of the system under test | Facility overhead; training power is estimated | E2 method |
| InferenceMAX and InferenceX | Throughput against interactivity on open workloads | Prefix caching, real data; costs on the author's assumptions; vendor-supplied hardware | E1 throughput, E5 cost |
| Artificial Analysis | Latency and speed of API endpoints | Which chip, batch and precision; network effects | E1 for endpoints |
| Vendor-run comparison | What the vendor chose to show | Baseline stack, precision, scope, availability | E4 |
| Peak specification | What the silicon could do at best | Everything that sets delivered rate | E3 |

### Practical guide: reading a vendor claim or benchmark result

*Purpose.* Convert a claim into a ledger line, or record why it cannot be converted. *Roles.* The architect who owns the evaluation, a procurement lead and a second reader. Adapt the defaults to the tender's rules.

1. **Classify the object** and write its grade first: specification E3, vendor-reported result E4, independent measurement E1, standard or peer-reviewed paper E2, estimate E5.
2. **Fix the scope.** Chip, module, baseboard, node, rack or facility; NVIDIA's 36 PFLOPS for HGX B200 is per eight-GPU baseboard.
3. **Fix precision and sparsity.** Name the format and whether the figure is dense or sparse; halve only where the vendor's convention says so.
4. **Fix the workload.** Model, input and output lengths, batch or concurrency, TTFT and TPOT limits; map it to W1 to W5.
5. **Check the baseline.** Confirm the same stack, precision and scope on both sides, the availability category (Available, Preview or RDI) and whether the result was audited.
6. **Check the boundary.** Energy at the wall or the meter; cost or price, at which utilisation and currency date.
7. **Reproduce the bound.** Compute the intensity and the roofline bound as in the worked example; a claim above the bound for its stated batch is an error or an unstated condition (mixture of experts and speculative decoding legitimately raise the bound).
8. **Record it.** Fill the claim card; a second reader repeats steps 2 to 7 from the card alone.

*Definition of done.* No field is empty (a field the source does not state is marked `not stated`, never guessed), the grade is assigned, the second reader has recomputed the roofline bound, and the result is a ledger line or the reason it cannot be one. As an assumed default, a claim with two or more required fields `not stated` is not used in a decision.

The card below applies the method to the 30x claim above, with values from the cited slide; it is not an assessment of the product.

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

For compute-bound work, delivered throughput is utilisation times peak, and utilisation is high on a well-tuned stack: Pope et al. reach 76 per cent MFU in large-batch prefill, and PaLM 46.2 per cent in training ([12, Pope et al., 2022](29_references.md#source-12)) and ([17, Chowdhery et al., 2022](29_references.md#source-17)). If utilisation varied little between systems, the ranking by peak would be the ranking by delivered rate, and a peak is free to read. The evidence limits this to a screen of order of magnitude. Reported training utilisation spans 21.3 to 46.2 per cent, a factor of 2.17 ([17, Chowdhery et al., 2022](29_references.md#source-17)), as large as most peak ratios between parts in this chapter's table (1.1 to 2.5), so a peak ranking can invert on utilisation alone.

For decode the proxy gives the wrong level: MFU of 14 to 33 per cent for PaLM 540B against 76 per cent for prefill on the same chips ([12, Pope et al., 2022](29_references.md#source-12)), an independent H100 measurement of a memory-bound plateau ([26, Recasens et al., 2025](29_references.md#source-26)), and the statement that the smaller batch needed for latency lowers MFU and raises cost per token, so delivered throughput depends on the latency target and not on peak alone ([12, Pope et al., 2022](29_references.md#source-12)).

The rival proxy at its best is a two-number roofline plus capacity, also made of datasheet figures. It changes the ratio: between the H100 and the MI300X dense BF16 peak differs by 1.32 times and HBM bandwidth by 1.58 times (E5, from the specifications), and the 70B case adds capacity, where one MI300X holds the weights and one H100 does not. For five of the six pairs of the four parts the bandwidth bound and the peak give the same order. The B200 and the MI355X tie on bandwidth at 8 TB/s, (the book's division of the DGX B200 figure by eight) while peak differs by 1.12 times and capacity differs, 288 GB against 180 GB per GPU ([48, AMD, 2026](29_references.md#source-48)) and ([46, NVIDIA, n.d.](29_references.md#source-46)), and the ROCm unit of GiB ([62, AMD, 2026](29_references.md#source-62)) would make it about 309 GB, which leaves the point unchanged. The bandwidth bound, a ceiling and not a prediction of delivered throughput, gives a tie, peak gives 1.12, and capacity favours the MI355X; with 7.75 TB/s per GPU (the 62 TB/s of the carbon footprint summary) the MI355X leads by about 3 per cent and there is no tie. No pair inverts, and no measured result in the sources opened decides this pair, which is the first for Chapters 4, 14 and 15 to test; the mirror image, equal peak and unequal bandwidth, would be an H100 against an H200, and the sources opened hold no H200 figure. Sustained bandwidth as a fraction of the datasheet figure is not in the evidence, and the 20 per cent difference between the two ratios is below the utilisation spread, so how well either predicts decode is unknown. The token ledger adds the operating point: the latency target and batch at which a bound is reached, the precision, the software and the boundary.

## What this means

These conclusions are the book's own, drawn from the evidence above.

- Ask for the operating point before the number. A figure without model, precision, context length and TTFT and TPOT limits is not a ledger line, and cost per token and energy per token are comparable only for the same model, tokeniser, language and reasoning setting.
- Use peak operations to screen compute-bound work by order of magnitude, bandwidth and capacity to screen decode, and neither to decide. The decision uses a ledger line graded E1 where one exists and the buyer's own measurement on its own workload where it does not.
- Demand a boundary for every energy and cost figure and a currency date for every price.
- Grade before comparing. MLPerf has a published method, rules and an audit step, and most of its results are unaudited; continuous third-party benchmarks are open and also depend on vendor-supplied hardware.
- *Expected, from the roofline:* bandwidth and capacity predict the level of decode throughput, which peak overstates by about 25 times in Case 1. Whether either predicts the ratio between parts is open (proposition 7), and the evidence here shows a difference in level and not in ranking.
- Treat T1 and T2 as supported in mechanism and open in ranking: the architecture-level evidence comes in Part II and Chapters 14 and 15.

### Across the usage modes

The usage modes of *AI Governance*, Chapter 2 ([2, Nordqvist, 2026](29_references.md#source-2)), describe how a model is used: **Mode 0 Ambient AI**, **Mode 1 Conversational assistants**, **Mode 2 Embedded workplace assistants**, **Mode 3 Agentic work tools**, **Mode 4 Built AI applications** and **Mode 5 Autonomous production agents**. The table is the book's reasoning, not measured demand; "per call", "per task" and "per claim" are derived terms (tokens per unit of work times euro per token).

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

The Hansa Mutual profile states no W4 or W5 work, and the table adds none. The records below are token-ledger targets in the book's TKL record type. Every value is an assumption set to show the fields, not a requirement and not a result; Chapter 15 supplies measured values. TKL-NR-0201 is an illustrative record, superseded for the worked case by TKL-NR-2501 in Chapter 25; the citizen-facing assistant is usage mode Mode 1 Conversational assistants. TKL-HM-0201 covers the claims agents on the commercial cloud, where the profile places them; the colocation estate for regulated workloads would take its own record, not shown.

```yaml
# TKL-NR-0201 (illustrative; superseded for the worked case by TKL-NR-2501, Chapter 25). Targets, not results.
id: TKL-NR-0201
organisation: Nordvik Region
status: illustrative
as_of: 2026-12-04
workload:
  class: [W2, W3]
  use: citizen-facing assistant at interactive latency
  usage_mode: "Mode 1 Conversational assistants"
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
  cost_components: provider price (assumption)
  utilisation: not applicable to a service price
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
precision: FP8 (assumption)   # dense roofline thresholds do not carry over
context:
  input_tokens_p95: 30000          # per call
  output_tokens_p95: 1500          # per call, reasoning tokens included
  calls_per_claim: 5               # assumption
  input_to_output_mix: "20:1"      # tokens, per call
latency_targets:
  ttft_ms_p95: 5000
  tpot_ms_p95: 150                 # assumed; MLPerf TPOT is an average interval
throughput_targets:
  tokens_per_s_per_user_min: 6.67     # 1000 / 150 ms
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
  cost_components: provider price (assumption)
  utilisation: not applicable to a service price
  currency_date: 2026-12-04
required_evidence: "E1 or an audited result for the chosen service; own test"
review_when: "model, tariff, or provider changes"
```

Tokens per claim convert euro per million tokens into euro per claim, the commercial constraint of the Hansa Mutual profile; its regulatory constraints are the subject of Chapter 22. This record is the cloud claims agents (5 calls, 7,500 output tokens a claim). It is not the fixed-size estate workload of Chapter 21, which is costed at 200,000 output tokens a claim on a reasoning model, and Chapter 25 treats the two as separate workloads; euro per claim is therefore not comparable between the two chapters.

## Summary

This chapter fixed the vocabulary and the method of the book. Operations and bytes name the kernel-level bound; the binding constraint is the layer with the lowest attainable rate at a stated operating point, found by four tests, of which fit and roofline are computed in the two decode cases and fabric and site are stated and not computed. The two phases of inference have opposite ratios, so W2 Prefill and W3 Decode are different workloads on the same chip, and published MFU (8 to 76 per cent across phases, 21.3 to 46.2 per cent in training in the PaLM table and the Llama 3 report; Chapter 13 reports higher) shows how far delivered work lies from peak.

A token-ledger line is meaningful only at a stated model, precision, context length and latency target; tokens are not a fixed unit, price is not cost, and the 2.4 times between two energy figures of one paper differs in boundary and in sample. Most MLPerf results are not audited, Preview results are not purchasable, and a vendor comparison needs a stated baseline, precision and scope.

For the tests of the thesis, the mechanism is supported and the ranking is open. **T1 (fit beats rank):** the same chip is compute-bound in prefill and memory-bound in decode, and the fit depends on batch, context, latency and precision, as the two worked cases show; whether architectures rank differently by workload class is for Chapters 4 to 8 and 14. **T2 (the token ledger is the unit):** the roofline predicts which resource limits decode and by what ratio, 1.58 by bandwidth against 1.32 by peak between the MI300X and the H100, with no pair among the four parts inverting; whether that ratio predicts measured throughput better than the peak ratio is open for Chapters 4, 14 and 15, and proposition 7 states the measurement that would show T2 wrong. **T0 (the binding constraint moves)** gains its vocabulary and one observation: the BF16 ridge point fell about 5 per cent within NVIDIA and rose about 28 per cent within AMD, which neither confirms nor refutes movement; whether the constraint moves to L3, L4 and L5 is open for Parts III and V.

Chapter 3 turns from method to history.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2, published at aig.geon.se. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([7, Nordqvist, 2026](29_references.md#source-7))
3. **Williams, S., Waterman, A. & Patterson, D. (2009).** *Roofline: An insightful visual performance model for multicore architectures.* Communications of the ACM, 52(4), April 2009, doi:10.1145/1498765.1498785. ([11, Williams et al., 2009](29_references.md#source-11))
4. **Pope, R., Douglas, S., Chowdhery, A., Devlin, J., Bradbury, J., Levskaya, A., Heek, J., Xiao, K., Agrawal, S. & Dean, J. (2022).** *Efficiently Scaling Transformer Inference.* arXiv:2211.05102 (v1, 9 November 2022). Published as: Proceedings of Machine Learning and Systems 5 (MLSys 2023). ([12, Pope et al., 2022](29_references.md#source-12))
5. **Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. & Polosukhin, I. (2017).** *Attention Is All You Need.* 31st Conference on Neural Information Processing Systems (NIPS 2017); arXiv:1706.03762 (v7, 2 August 2023). ([13, Vaswani et al., 2017](29_references.md#source-13))
6. **Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J. E., Zhang, H. & Stoica, I. (2023).** *Efficient Memory Management for Large Language Model Serving with PagedAttention.* Proceedings of SOSP '23, Koblenz, Germany, 23-26 October 2023; arXiv:2309.06180. ([14, Kwon et al., 2023](29_references.md#source-14))
7. **Llama Team (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783 (v3, 23 November 2024). ([15, Llama Team, 2024](29_references.md#source-15))
8. **Ainslie, J., Lee-Thorp, J., de Jong, M., Zemlyanskiy, Y., Lebrón, F. & Sanghai, S. (2023).** *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints.* arXiv:2305.13245 (v3, 23 December 2023). ([16, Ainslie et al., 2023](29_references.md#source-16))
9. **Chowdhery, A., Narang, S., Devlin, J. et al. (2022).** *PaLM: Scaling Language Modeling with Pathways.* arXiv:2204.02311 (v5, 5 October 2022). Published as: Journal of Machine Learning Research 24(240), 1-113, 2023. ([17, Chowdhery et al., 2022](29_references.md#source-17))
10. **Kaplan, J., McCandlish, S. et al. (2020).** *Scaling Laws for Neural Language Models.* arXiv:2001.08361 (v1, 23 January 2020). ([18, Kaplan et al., 2020](29_references.md#source-18))
11. **Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022).** *Training Compute-Optimal Large Language Models.* arXiv:2203.15556 (v1, 29 March 2022). ([19, Hoffmann et al., 2022](29_references.md#source-19))
12. **Shazeer, N., Mirhoseini, A., Maziarz, K., Davis, A., Le, Q., Hinton, G. & Dean, J. (2017).** *Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.* arXiv:1701.06538 (v1, 23 January 2017; ICLR 2017 submission). ([20, Shazeer et al., 2017](29_references.md#source-20))
13. **Jiang, A. Q., Sablayrolles, A., Roux, A., Mensch, A. et al. (2024).** *Mixtral of Experts.* arXiv:2401.04088 (v1, 8 January 2024). ([21, Jiang et al., 2024](29_references.md#source-21))
14. **DeepSeek-AI (2024).** *DeepSeek-V3 Technical Report.* arXiv:2412.19437 (v2, 18 February 2025). ([22, DeepSeek-AI, 2024](29_references.md#source-22))
15. **Zhong, Y., Liu, S., Chen, J., Hu, J., Zhu, Y., Liu, X., Jin, X. & Zhang, H. (2024).** *DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving.* 18th USENIX Symposium on Operating Systems Design and Implementation (OSDI '24), Santa Clara, CA; arXiv:2401.09670 (v3, 6 June 2024). ([23, Zhong et al., 2024](29_references.md#source-23))
16. **Patel, P., Choukse, E., Zhang, C., Shah, A., Goiri, I., Maleki, S. & Bianchini, R. (2024).** *Splitwise: Efficient Generative LLM Inference Using Phase Splitting.* ISCA 2024; arXiv:2311.18677 (v2, 20 May 2024). ([24, Patel et al., 2024](29_references.md#source-24))
17. **Dao, T., Fu, D. Y., Ermon, S., Rudra, A. & Re, C. (2022).** *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.* arXiv:2205.14135 (v2, 23 June 2022). ([25, Dao et al., 2022](29_references.md#source-25))
18. **Recasens, P. G., Agullo, F., Zhu, Y., Wang, C., Lee, E. K., Tardieu, O., Torres, J. & Berral, J. Ll. (2025).** *Mind the Memory Gap: Unveiling GPU Bottlenecks in Large-Batch LLM Inference.* arXiv:2503.08311 (v2, 11 July 2025). ([26, Recasens et al., 2025](29_references.md#source-26))
19. **Mattson, P., Cheng, C., Coleman, C., et al. (2020).** *MLPerf Training Benchmark.* Proceedings of the 3rd MLSys Conference, Austin, TX (arXiv:1910.01500v3). ([27, Mattson et al., 2020](29_references.md#source-27))
20. **Tschand, A., Rajan, A. T. R., Idgunji, S., et al. (2025).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from Microwatts to Megawatts for Sustainable AI.* 2025 IEEE International Symposium on High-Performance Computer Architecture (HPCA) (arXiv:2410.12032v2). ([28, Tschand et al., 2025](29_references.md#source-28))
21. **MLCommons (2026).** *MLPerf Inference Rules* (inference_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/inference_policies. ([29, MLCommons, 2026](29_references.md#source-29))
22. **MLCommons (2026).** *MLPerf Training Rules* (training_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/training_policies. ([30, MLCommons, 2026](29_references.md#source-30))
23. **MLCommons (2026).** *MLPerf Submission Rules* (submission_rules.adoc, master branch, as retrieved). MLCommons, GitHub repository mlcommons/policies. ([31, MLCommons, 2026](29_references.md#source-31))
24. **MLCommons (2026).** *Benchmark MLPerf Inference: Datacenter, MLCommons V6.1.* MLCommons. ([32, MLCommons, 2026](29_references.md#source-32))
25. **MLCommons (2026).** *MLPerf Training Benchmark Suite Results.* MLCommons. ([33, MLCommons, 2026](29_references.md#source-33))
26. **MLCommons (2026).** *MLCommons Sets Participation Record with New MLPerf Inference v6.1 Benchmark Results* (16 September 2026). MLCommons. ([34, MLCommons, 2026](29_references.md#source-34))
27. **Chen, K., Patel, D., Nishball, D., et al. (2025).** *InferenceMAX open source inference benchmarking* (9 October 2025; paywalled newsletter, excerpt read). SemiAnalysis. ([36, Chen et al., 2025](29_references.md#source-36))
28. **SemiAnalysis (2026).** *InferenceX (formerly InferenceMAX): README, repository SemiAnalysisAI/InferenceX* (main branch, as retrieved). GitHub. ([37, SemiAnalysis, 2026](29_references.md#source-37))
29. **Artificial Analysis (2026).** *Artificial Analysis Language Model API Performance Benchmarking Methodology* (version 3.0.0, 3 November 2026). Artificial Analysis. ([38, Artificial Analysis, 2026](29_references.md#source-38))
30. **Artificial Analysis (2026).** *Artificial Analysis Benchmarking Methodology.* Artificial Analysis. ([39, Artificial Analysis, 2026](29_references.md#source-39))
31. **Epoch AI (2026).** *GPU clusters documentation.* Epoch AI. ([40, Epoch AI, 2026](29_references.md#source-40))
32. **Salvator, D. & Eassa, A. (2023).** *Achieving Top Inference Performance with the NVIDIA H100 Tensor Core GPU and NVIDIA TensorRT-LLM* (14 December 2023). NVIDIA Technical Blog. ([41, Salvator & Eassa, 2023](29_references.md#source-41))
33. **Tirumala, A. & Wong, R. (2024).** *NVIDIA Blackwell Platform: Advancing Generative AI and Accelerated Computing* (presentation slides). Hot Chips 2024 (Hot Chips 36), Day 1. ([42, Tirumala & Wong, 2024](29_references.md#source-42))
34. **NVIDIA.** *NVIDIA H100 Tensor Core GPU* (product page with the specifications table for H100 SXM and H100 NVL). NVIDIA Corporation. ([43, NVIDIA, n.d.](29_references.md#source-43))
35. **NVIDIA.** *NVIDIA HGX Platform* (product page with the specifications tables for HGX B200, HGX B300 and HGX Rubin NVL8). NVIDIA Corporation. ([44, NVIDIA, n.d.](29_references.md#source-44))
36. **NVIDIA.** *NVIDIA DGX B200* (product page with the system specifications). NVIDIA Corporation. ([45, NVIDIA, n.d.](29_references.md#source-45))
37. **NVIDIA.** *Product Carbon Footprint (PCF) Summary for NVIDIA HGX B200* (datasheet). NVIDIA Corporation. ([46, NVIDIA, n.d.](29_references.md#source-46))
38. **NVIDIA.** *NVIDIA GB200 NVL72* (product page with the specifications table for GB200 NVL72 and the GB200 Grace Blackwell Superchip). NVIDIA Corporation. ([47, NVIDIA, n.d.](29_references.md#source-47))
39. **AMD (2026).** *AMD Instinct MI355X GPU* (datasheet, document LE-92703-00-A, 9/26). Advanced Micro Devices, Inc. ([48, AMD, 2026](29_references.md#source-48))
40. **AMD (2025).** *AMD Instinct MI300X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([49, AMD, 2025](29_references.md#source-49))
41. **AMD (2026).** *GPU architecture specifications.* ROCm documentation, AMD. ([62, AMD, 2026](29_references.md#source-62))
42. **Elsworth, C., Huang, K., Patterson, D., Schneider, I., Sedivy, R., Goodman, S., Townsend, B., Ranganathan, P., Dean, J., Vahdat, A., Gomes, B. & Manyika, J. (2025).** *Measuring the environmental impact of delivering AI at Google Scale.* arXiv:2508.15734, submitted 21 August 2025. ([50, Elsworth et al., 2025](29_references.md#source-50))
43. **You, J. (2025).** *How much energy does ChatGPT use?* Epoch AI, Gradient Updates, 7 February 2025. ([51, You, 2025](29_references.md#source-51))
44. **Luccioni, A.S., Jernite, Y. & Strubell, E. (2024).** *Power Hungry Processing: Watts Driving the Cost of AI Deployment?* In: Proceedings of the ACM Conference on Fairness, Accountability, and Transparency (FAccT '24), Rio de Janeiro, 3 to 6 June 2024 (arXiv:2311.16863, v3 of 15 October 2024). ([52, Luccioni et al., 2024](29_references.md#source-52))
45. **Patterson, D., Gonzalez, J., Le, Q., Liang, C., Munguia, L.-M., Rothchild, D., So, D., Texier, M. & Dean, J. (2021).** *Carbon Emissions and Large Neural Network Training.* arXiv:2104.10350, submitted 21 April 2021. ([53, Patterson et al., 2021](29_references.md#source-53))
46. **Avelar, V., Azevedo, D. & French, A. (eds) (2012).** *PUE: A Comprehensive Examination of the Metric.* The Green Grid, White Paper #49. ([54, Avelar et al., 2012](29_references.md#source-54))
47. **Petrov, A., La Malfa, E., Torr, P.H.S. & Bibi, A. (2023).** *Language Model Tokenizers Introduce Unfairness Between Languages.* Advances in Neural Information Processing Systems 36 (NeurIPS 2023), arXiv:2305.15425. ([55, Petrov et al., 2023](29_references.md#source-55))
48. **OpenAI.** *Reasoning models* (API guide). OpenAI. ([56, OpenAI, n.d.](29_references.md#source-56))
49. **Anthropic.** *Steering thinking* (Claude API documentation, section Pricing). Anthropic. ([57, Anthropic, n.d.](29_references.md#source-57))
50. **Google.** *Gemini thinking* (Gemini API documentation, section Pricing). Google. ([58, Google, n.d.](29_references.md#source-58))
51. **Anthropic.** *Pricing* (Claude API documentation). Anthropic. ([59, Anthropic, n.d.](29_references.md#source-59))
52. **NVIDIA (2026).** *AIPerf: Comprehensive LLM Benchmarking* (documentation page, presentation of 13 November 2025, updated 2 February 2026). NVIDIA Corporation. ([60, NVIDIA, 2026](29_references.md#source-60))
53. **Erdil, E. (2025).** *Inference economics of language models.* Epoch AI, arXiv:2506.04645 (v1), submitted 5 June 2025. ([61, Erdil, 2025](29_references.md#source-61))
