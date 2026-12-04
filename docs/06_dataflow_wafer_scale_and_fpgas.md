# Dataflow, wafer-scale and reconfigurable chips {#dataflow-wafer-scale-and-reconfigurable-chips}

This chapter concerns **L1 Silicon** and **L2 Memory**, and **L3 Interconnect** wherever a model is larger than one chip, for the workload classes **W3 Decode** and, at its edges, **W2 Prefill**. It asks what happens to the **binding constraint** of decode when weights move into on-chip SRAM, or when the compute is rebuilt from reconfigurable logic. The term is used as in Chapter 2: the layer that limits a given system now. For decode speed that layer is memory bandwidth; for the size of model a system can hold, and so its cost, it is memory capacity. Both are L2 Memory, and this chapter tests the speed sense. "Family" means a group of designs. The chapter tests T1 (fit beats rank) and T0 (the binding constraint moves), and touches T2 (price per task, Proposition 3) and T5 (where a service runs, Proposition 6). Figures carry evidence grades, **E1 Independently measured** to **E5 Estimate**; derived numbers are E5. The **token ledger** (Chapter 2) is only partly fillable: no source gave joules per token at the wall or euro per million tokens.

*Research question: What does the evidence of December 2026 show about the speed of decode and the time to finish a task on designs that keep model weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic; what do they cost in memory capacity and, where a price was found, in price per task; and does it support the view that SRAM-centric designs are the end state for decode?*

*Answer in brief: Partly. T1 is supported by argument and open on evidence; T0 is open. SRAM-centric designs lift the off-chip bandwidth ceiling of single-stream decode by orders of magnitude (the book's arithmetic), yet every reported speed of an SRAM-resident design sits far below the on-chip SRAM ceiling that follows. On one independent snapshot of one reasoning model, the Cerebras endpoint delivered 1,399 output tokens per second (headline value), 3.7 to 38 times the speed of 13 other providers, at the highest price per task (E1). Groq, whose first-generation design is documented as SRAM-resident (the sources do not say it serves this model from SRAM), was 1.3 to 10 times faster than 11 providers whose hardware the page does not state. The snapshot measures providers, not chips. The cost is memory capacity: 2 to 4 wafers for the weights of a 70B dense model, or from 140 (an upper bound) to 600 SRAM chips, and a cache of 100,000 tokens (16-bit cache assumed) adds about three-quarters of a wafer per user; no system price was found. The vendor-reported 450 tokens per second of August 2024 is at least 1.6 times the ceiling of eight H200 and no more than level with that of eight MI355X, but only if it is a per-user speed, which the source does not state; if it is not, no advantage follows. FPGAs show low batch-1 latency in niches and trail per card on bandwidth, with near parity per watt at rated power (not measured). SRAM-only is not supported as the end state: the LPX and SN40L pair SRAM with larger tiers, and a hierarchy is *expected*.*

![Diagram of how the limit on single-stream decode moves when weights move from off-chip memory into on-chip SRAM, as the book reads the evidence](images/diagram_06_dataflow_memory_wall.png)

*Figure 6.1: How the limit on single-stream decode moves as weights move on chip. Every box after the first two is the book's reading of this chapter's evidence, not a measured result.*

## Propositions and scope

The chapter argues six propositions, stated in their headings, and carries one open question, in Proposition 1: whether a physical limit or an operating choice explains why reported speeds sit far below the bandwidth ceiling.

Not covered: Chinese designs (insufficient evidence), in-memory, analogue and photonic compute (Chapter 8), edge parts (Chapter 7), the GPUs and ASICs of Chapters 4 and 5 (the baseline only), training (Chapter 13), RISC-V many-core and in-package memory designs beyond Tables 6.2 and 6.4, and software ecosystems; only the FPGA toolchain of Proposition 5 was read.

## The architectures in outline

**Wafer-scale.** Cerebras builds one processor from a whole 5 nm wafer. Its datasheet specifies 46,225 mm² of silicon, 900,000 cores, 44 GB of on-chip SRAM, an aggregate memory bandwidth of 21 PB/s and a maximum of 27 kW per CS-3 system ([601, Cerebras Systems, n.d.](29_references.md#source-601)). The bandwidth is a sum over core memories and applies only to resident data; the 125 PFLOPS FP16 peak is sparse. The company's white paper names the cost: SRAM's most significant trade-off is capacity ([602, Lie, n.d.](29_references.md#source-602)). Cerebras's documents do not say how the hosted service spreads a model across wafers; an analyst report (E5) does ([609, Xie et al., 2026](29_references.md#source-609)).

**Tensor streaming.** Groq's first-generation processor is deterministic by design: the 2020 paper says the compiler schedules every operation ([623, Abts et al., 2020](29_references.md#source-623)). The 2022 system paper gives 220 MiB of SRAM per chip across a network of up to 10,440 chips ([622, Abts et al., 2022](29_references.md#source-622)). The successor, marketed by NVIDIA after the licence of Table 6.5, is the LPX, a rack of 256 LP30 chips, each with 500 MB of SRAM and 150 TB/s of on-chip bandwidth, 128 GB of SRAM per rack (vendor specification, E3) ([624, NVIDIA, 2026](29_references.md#source-624)). NVIDIA pairs the LPX with GPUs: it takes the feed-forward and expert layers of the decode loop, and Rubin GPUs take prefill and decode attention. In NVIDIA's words, "because on-chip SRAM capacity is finite, larger models are scaled across many interconnected LPU accelerators" ([624, NVIDIA, 2026](29_references.md#source-624)).

**Reconfigurable dataflow, with tiers.** SambaNova's SN40L is described in a peer-reviewed paper by its engineers: each socket has 520 MiB of SRAM, 64 GiB of co-packaged HBM and up to 1.5 TiB of DDR, and a peak of 638 BF16 TFLOPS ([656, Prabhakar et al., 2024](29_references.md#source-656)). Graphcore's second-generation IPU (GC200) held 900 MB of SRAM and 1,472 cores ([637, Graphcore, 2020](29_references.md#source-637)); its later history is in Table 6.5.

## Proposition 1: SRAM lifts the bandwidth ceiling for decode at small batch

Decode at small batch reads every weight once per token and does about two operations per weight, so the roofline model (Chapter 2) ([687, Williams et al., 2008](29_references.md#source-687)) places it under the bandwidth slope. Over 20 years peak server FLOPS grew about 3.0 times every two years, DRAM bandwidth 1.6 times and interconnect 1.4 times ([659, Gholami et al., 2024](29_references.md#source-659)); a preprint survey ([686, Yuan et al., 2024](29_references.md#source-686)) agrees.

Three kinds of evidence are consistent with SRAM changing the outcome; none isolates the cause, and the third, an independent snapshot, is under Proposition 3. First, a peer-reviewed system: WaferLLM (University of Edinburgh and Microsoft Research) on a Cerebras WSE-2 reports 10 to 20 times speedups over A100 GPU clusters running SGLang and vLLM ([610, He et al., 2025](29_references.md#source-610)). It is E2, on the previous wafer generation, against an older GPU. Second, vendor-reported speeds, all E4: at the launch of its hosted service on 27 August 2024 Cerebras reported 450 output tokens per second for Llama 3.1 70B at 16-bit weights and 1,800 for the 8B model ([605, Cerebras Systems, 2024](29_references.md#source-605)); NVIDIA reports 3,431 output tokens per second per user at a 100K context for Gemma 4 31B on an LPX system in its own data centres, measured by Artificial Analysis ([625, Weidman et al., 2026](29_references.md#source-625)). The SambaNova slide states no batch or concurrency; the Cerebras source gives no number and does not say whether its figures are per user.

### The bandwidth ceiling, and what it does and does not bound

The derivation is the book's own (E5). For non-speculative decoding of one stream of a dense model, with the weights as the only traffic and read once per token, tokens per second cannot exceed aggregate memory bandwidth divided by the bytes of weights. The bound does not hold for a mixture-of-experts model, which reads only its active parameters, nor under speculative decoding (Chapter 14); under batching it bounds each stream. Table 6.1 applies it to a 70-billion-parameter dense model on GPUs, the SambaNova case and the NVIDIA case, with the H100 SXM at a stated 3.35 TB/s and 80 GB ([677, NVIDIA, n.d.](29_references.md#source-677)).

| Configuration | Weights | Aggregate bandwidth | Single-stream ceiling (tokens/s) |
|---|---|---|---|
| 1 H100 SXM, 8-bit | 70 GB (10 GB spare) | 3.35 TB/s | 47.9 |
| 2 H100, 16-bit | 140 GB (20 GB spare) | 6.7 TB/s | 47.9 |
| 4 H100, 16-bit | 140 GB | 13.4 TB/s | 95.7 |
| 8 H100, 16-bit | 140 GB | 26.8 TB/s | 191.4 |
| 8 H200 (141 GB, 4.8 TB/s each), 16-bit | 140 GB | 38.4 TB/s | 274.3 |
| 8 Instinct MI355X (288 GB, 8 TB/s each), 16-bit | 140 GB | 64 TB/s | 457.1 |
| 4 WSE-3, 16-bit, wafers read in parallel | 140 GB (35 GB per wafer) | 84 PB/s | 600,000 (1.7 microseconds per token; specification arithmetic, not a plausible speed) |
| 4 WSE-3, 16-bit, token passes wafer by wafer | 140 GB | 21 PB/s per stage | 150,000 |
| 16 SN40L, 405B at BF16 (HBM) | 810 GB | 28.8 TB/s at 1.8 TB/s per socket (32 TB/s at about 2 TB/s) | 35.6 (39.5 at about 2 TB/s) |
| 1 LPX rack, Gemma 4 31B dense model, 8 bits (precision assumed) | 31 GB | 38.4 PB/s (tray table) | 1,238,710 |

*Table 6.1: Single-stream decode ceilings, bandwidth divided by weight bytes (derived, E5), assuming perfect parallel reads and no communication. H200 (page marks specifications preliminary): ([716, NVIDIA, 2026](29_references.md#source-716)); MI355X (peak bandwidth by specification): ([651, AMD, n.d.](29_references.md#source-651)).*

Three readings follow.

First, the GPU baseline. The four- and eight-H100 ceilings of 96 and 191 are 2.4 to 4.7 times below the reported 450. Newer specifications lift the ceiling by 1.4 times (H200) and 2.4 times (MI355X), to 274 and 457 at eight GPUs; their availability dates were not established. A ceiling bounds a GPU's speed from above, so, if 450 is a per-user speed (the source does not say), 450 over a ceiling is a lower bound on the advantage over a real GPU without speculative decoding: at least 1.6 times against eight H200, and none that can be shown against eight MI355X (0.98). If 450 is an aggregate over concurrent users, it is not comparable with a single-stream ceiling and no advantage follows. No measured GPU speed for this model at batch 1 was read. The 330 to 1,300 times by which 450 falls below the wafer ceilings is a gap between a report and a specification.

Second, SambaNova, a tiered design. At 16 sockets and 1.8 to 2 TB/s each, the ceiling for the 810 GB of Llama 3.1 405B is 35.6 to 39.5 tokens per second. The Hot Chips slide reports 114 on 16 SN40L chips ([632, Prabhakar, 2024](29_references.md#source-632)), the release of September 2024 132 ([633, SambaNova Systems, 2024](29_references.md#source-633)) and the paper 129 per user, with speculative decoding employed on the 70B and 405B models ([656, Prabhakar et al., 2024](29_references.md#source-656)), Table IV. The 16 sockets hold about 8.7 GB of SRAM and 1,100 GB of HBM, so the 810 GB sit in HBM (book's inference). The reports are 2.9 to 3.7 times above the non-speculative bound, which speculative decoding permits, and are not evidence about SRAM.

Third, NVIDIA. NVIDIA describes Gemma 4 31B as a 31-billion-parameter dense model; its precision is not stated. At 8 bits (31 GB, an assumption) the ceiling at the tray table's 38.4 PB/s would be about 1.2 million tokens per second, over 300 times the reported 3,431. This is an upper bound on the system, since the attention layers run on the GPUs, add time to every token and read the KV cache there; the LPX share alone would have a higher ceiling. The source gives no cause for the gap.

### Batch and cost per token

Weight reads amortise over the batch; KV-cache reads do not. With weights at one byte, a batch of B streams does about 2B operations per byte of weights read. The H100 page gives 3,958 TOPS at INT8 and 1,979 TFLOPS at FP16, both with sparsity, at 3.35 TB/s ([677, NVIDIA, n.d.](29_references.md#source-677)): a ridge of about 1,180 operations per byte at INT8 and 590 at FP16, or half if dense is half (the usual convention; not stated there). At short context decode on that part stays under the bandwidth slope up to a batch of about 300 to 600. The WSE-3 specification gives 125 PFLOPS (FP16, sparse) at 21 PB/s ([601, Cerebras Systems, n.d.](29_references.md#source-601)), about 6 operations per byte, so on those figures (precisions differ) it reaches the compute limit at a batch of a few (book's arithmetic, E5).

At long context the cache dominates. Take Llama 3.1 70B at 16 bits and 100,000 tokens (inputs in the counter-position below). Per step a batch of B does 2 x 70 x 10^9 x B = 1.4 x 10^11 B operations on weights and, in attention (two products, two operations each) 2 x 2 x 64 heads x 128 x 100,000 x 80 layers = 2.6 x 10^11 B. It reads 140 GB of weights once and 32.8 GB of cache per user, so intensity is 2.3 operations per byte at B = 1, 6.6 at B = 5, and tends to 12 as B grows (counting only the weight products, 0.81, 2.3 and 4.3). That is far below the H100 ridge, so on a GPU long-context decode stays bandwidth-bound at every batch that fits (eight H100 hold at most about 15 such users); on a wafer the limit is capacity first, since each user's cache takes three-quarters of a wafer. "The family wins less as batch grows" therefore holds at short context only. At high batch and short context the comparison is throughput per accelerator and per euro; no source gave either. The T1 verdict is by argument: fit depends on batch and on context length.

### Open question: what limits the reported speeds on the wafer?

The 450 tokens per second of August 2024 is the only Cerebras speed read for a 70B-class dense model and is 27 months old. The sources cannot separate two readings of why it sits 330 to 1,300 times below the wafer ceilings. The first is a physical limit: the SemiAnalysis report states that Cerebras "shards Llama3 70B across 4x WSE-3" by layer-wise pipeline parallelism, so that each wafer hop adds fixed latency per token and N stages need N microbatches in flight, each with its own KV cache in 44 GB (E5) ([609, Xie et al., 2026](29_references.md#source-609)). Two premises are not established: that the hosted service keeps the 70B weights in SRAM across four wafers, and that 450 is what one stream receives. The second is an operating choice: a provider serving many concurrent streams per wafer shows per-stream speeds far below a batch-1 ceiling by design; the Cerebras source states no concurrency level ([605, Cerebras Systems, 2024](29_references.md#source-605)). On the arithmetic above (book's arithmetic, E5) concurrency alone explains little. Four wafers at 62.5 PFLOPS each (dense, if half the sparse 125) make about 1.8 million tokens per second at 1.4 x 10^11 operations per token, so 450 per stream needs about 4,000 streams, whose caches at 1,000 tokens each take about 1.3 TB, against 36 GB spare. The spare holds about 110 users at 1,000 tokens, 27 at 4,000 and one at 100,000, and 450 each for 110 users is under 3 per cent of dense peak. The second reading therefore needs utilisation far below peak; the first, or a 450 that is not per user, remain. The on-chip SRAM ceiling does not set the per-stream speeds, which does not show which layer binds; T0 stays open.

## Proposition 2: the cost is memory capacity

SRAM is dense in bandwidth and thin in bytes. The SemiAnalysis report states that one WSE-3 holds 44 GB of SRAM and that a 288 GB GPU or TPU package holds about 6.5 times as much (E5) ([609, Xie et al., 2026](29_references.md#source-609)). Whether this narrows is unsettled; the analyst infers SRAM scaling beyond 5 nm has stalled. IEEE Spectrum reports that "it's been particularly difficult to shrink SRAM" and gives one density, 38.1 Mb/mm², for the densest SRAM block of TSMC N2 and Intel 18A, with gains of up to 23 per cent (Intel) and 12 per cent (TSMC) (E5) ([660, Moore, 2025](29_references.md#source-660)). It gives no baseline and the papers were not opened; no extrapolation is made.

### Worked example: chips and wafers needed to hold a 70B-class model

Count the units of each design that hold a stated model's weights where the design keeps them. Inputs: 70 billion parameters (assumption: a 70B-class dense model), 1 byte per weight at 8 bits (70 GB) and 2 bytes at 16 bits (140 GB); weights only, so every count is a minimum. Units are weight bytes divided by memory per unit, rounded up (220 MiB is 230.7 MB; 64 GiB is 68.7 GB); counts are derived (E5). Table 6.2 separates designs that hold the weights in on-chip SRAM from tiered designs that hold them in a larger tier.

| Design | Where the weights sit | Source | Units for 70 GB (8-bit) | Units for 140 GB (16-bit) |
|---|---|---|---|---|
| Cerebras WSE-3 | SRAM, 44 GB per wafer | ([601, Cerebras Systems, n.d.](29_references.md#source-601)) | 2 wafers | 4 wafers |
| NVIDIA Groq 3 LP30, upper bound (all weights in SRAM; NVIDIA places attention on GPUs) | SRAM, 500 MB per chip (256 chips, 128 GB per rack) | ([624, NVIDIA, 2026](29_references.md#source-624)) | up to 140 chips, one rack | up to 280 chips, two racks |
| Groq first-generation chip | SRAM, 220 MiB per chip | ([622, Abts et al., 2022](29_references.md#source-622)) | 304 chips | 607 chips |
| Graphcore GC200 | SRAM-first, 900 MB per chip | ([637, Graphcore, 2020](29_references.md#source-637)) | 78 chips | 156 chips |
| SambaNova SN40L | HBM tier, 64 GiB per socket | ([656, Prabhakar et al., 2024](29_references.md#source-656)) | 2 sockets | 3 sockets |
| Tenstorrent Blackhole p150 | GDDR6, 32 GB per card | ([641, Tenstorrent, 2026](29_references.md#source-641)) | 3 cards | 5 cards |
| d-Matrix Corsair | Capacity memory, up to 256 GB per card | ([647, d-Matrix, 2024](29_references.md#source-647)) | 1 card | 1 card |
| H100 SXM, for comparison | HBM, 80 GB | ([677, NVIDIA, n.d.](29_references.md#source-677)) | 1 GPU | 2 GPUs |

*Table 6.2: Minimum units whose weight-holding memory holds a 70-billion-parameter model (derived, E5; weights only).*

Four readings follow. The 16-bit wafer count of 4 matches the analyst's statement for Llama 3 70B (a consistency check; the analyst excludes the cache). At 405 billion parameters and 16 bits the arithmetic gives 810 GB and at least 19 wafers (18.4); no vendor figure was found. The LP30 counts are upper bounds: NVIDIA places only the feed-forward and expert layers on the LPX, and does not state what fraction of parameters that covers ([624, NVIDIA, 2026](29_references.md#source-624)). Four CS-3 systems at 27 kW make 108 kW, in two racks rated 55 kW for two systems each ([601, Cerebras Systems, n.d.](29_references.md#source-601)); rated maxima do not give joules per token.

The artefact below keeps the assumptions and derived ceilings in one place, so that a buyer can change the model, precision or target and re-run it. It is illustrative.

```yaml
# Illustrative screening section of hardware demand profile HWD-NR-0601, Chapter 6. Inputs cited; derived values are E5.
screening:
  profile: HWD-NR-0601
  as_of: 2026-12-04
  workload: {class: "W3 Decode", model_parameters: 70000000000, bytes_per_weight: 1, kv_cache_included: false}
  target: {tokens_per_second_per_user: 20}         # assumption, set in the profile
  candidates:
    - {name: hbm_gpu_h100_sxm, memory_gb_per_unit: 80, bandwidth_gb_s_per_unit: 3350, source: 677}
    - {name: hbm_gpu_mi355x, memory_gb_per_unit: 288, bandwidth_gb_s_per_unit: 8000, source: 651}
    - {name: wafer_scale_wse3, memory_gb_per_unit: 44, bandwidth_gb_s_per_unit: 21000000, source: 601}
    # LPX rack: 16 trays x 2.4 PB/s = 38.4 PB/s (tray table); the rack table states 40 PB/s. Assumes all
    # weights spread over the 256 chips; attention on GPUs adds time to every token, so an upper bound on the system.
    - {name: sram_rack_lpx, memory_gb_per_unit: 128, bandwidth_gb_s_per_unit: 38400000, source: 624}
    - {name: fpga_hbm_v80, memory_gb_per_unit: 32, bandwidth_gb_s_per_unit: 820, source: 665}
  derived:                       # units = ceil(70 GB / memory); ceiling = units * bandwidth / 70 GB
    hbm_gpu_h100_sxm:  {units: 1, ceiling_tokens_s: 47.9, margin_over_target: 2.4}
    hbm_gpu_mi355x:    {units: 1, ceiling_tokens_s: 114.3, margin_over_target: 5.7}
    wafer_scale_wse3:  {units: 2, ceiling_tokens_s: 600000, margin_over_target: 30000}
    sram_rack_lpx:     {units: 1, ceiling_tokens_s: 548571, margin_over_target: 27429}
    fpga_hbm_v80:      {units: 3, ceiling_tokens_s: 35.1, margin_over_target: 1.8}
  decision_rule:
    - "A candidate whose ceiling is below the target is rejected for that target at the stated unit count."
    - "A ceiling above the target is an upper bound, not a prediction; ask for a measured result at stated model, precision, context and concurrency."
    - "Ceilings are short-context: add the KV cache per user (about 33 GB at 100,000 tokens for the Llama 3.1 70B shape with a 16-bit cache) to the memory before counting units."
    - "If the model grows or precision doubles, recompute units; if units exceed one rack, ask what the fabric limits."
  grade: E5
  review_point: "at the next generation of any candidate, or when a result is published under a stated method"
```

The ceilings assume a single stream, a perfectly parallel read and short context. They reject candidates at a stated unit count and do not rank the survivors: adding GPUs beyond the memory-capacity minimum raises the ceiling (Table 6.1). Appendix A recomputes the table.

## Proposition 3: independent evidence is thin

What an outsider can check falls in four groups.

**Provider-level benchmarks (E1).** Artificial Analysis measures API endpoints every 6 hours under concurrent load from a Google Cloud region in the United States, averaging run medians over 5 days, on workloads of about 1,000, 10,000 and 100,000 input tokens and a multi-turn agentic case ([681, Artificial Analysis, 2026](29_references.md#source-681)). Its output speed counts output tokens, reasoning tokens included, per second over a request's full duration: an end-to-end rate, not decode-only, since time to first token, queuing and the network path sit inside it. The page states no provider's hardware, so the attribution to Cerebras, Groq and SambaNova hardware is the vendors' (E4).

On the page for gpt-oss-120b (high), read on 4 December 2026, 14 providers are listed ([682, Artificial Analysis, 2026](29_references.md#source-682)). Table 6.3 uses the headline value in the data embedded in the page, which the methodology page defines as the equal-weight average of a provider's workloads over the past 5 days. It is not the plain mean of the four workload values on the page (SambaNova 374 against a mean of 418), and the page does not say why; the ratios below use the headline. For all 14 providers speed multiplied by time per task is 73,460 tokens (book's arithmetic, E5): time per task is a fixed token count divided by speed, the same measurement restated and no second evidence. The E1 grade is for the speed. The model is a mixture-of-experts model with 116.8 billion total and 5.1 billion active parameters, whose mixture-of-experts weights OpenAI quantises to 4.25 bits (MXFP4), so that the model fits one 80 GB GPU ([645, OpenAI, 2025](29_references.md#source-645)). The dense bound does not apply; with all parameters at 4.25 bits (the book's arithmetic, a lower bound on the memory needed) it would need about 62 GB, 2 wafers or about 125 LP30 chips by the method of Table 6.2 (book's arithmetic).

| Provider | Output speed (tokens/s) | Time per task (min) | Cost per task (USD) | Time to first answer token (s) | Accuracy index (% of reference) |
|---|---|---|---|---|---|
| Cerebras | 1,399 | 0.9 | 0.76 | 1.55 | 91.8 |
| SambaNova | 374 | 3.3 | 0.49 | 4.56 | 98.5 |
| Groq | 374 | 3.3 | 0.58 | 5.81 | 90.3 |
| Azure | 290 | 4.2 | 0.35 | 4.83 | 96.6 |
| Baseten | 229 | 5.3 | 0.24 | 5.78 | 99.9 |
| Google Vertex | 228 | 5.4 | 0.21 | 6.71 | 78.2 |
| Crusoe | 207 | 5.9 | 0.12 | 6.88 | 99.6 |
| Nebius | 142 | 8.6 | 0.35 | 10.45 | 101.7 |
| Parasail | 129 | 9.5 | 0.17 | 24.26 | 97.2 |
| Scaleway | 127 | 9.6 | 0.39 | 13.70 | 97.6 |
| Amazon Bedrock | 92 | 13.3 | 0.35 | 32.53 | 104 |
| CoreWeave | 86 | 14.3 | 0.0727 | 22.12 | 99.7 |
| Together | 77 | 16.0 | 0.35 | 21.75 | 81.1 |
| DeepInfra | 37 | 32.9 | 0.0868 | 62.31 | 97.6 |

*Table 6.3: Artificial Analysis provider snapshot, gpt-oss-120b (high), read 2026-12-04, all 14 providers (E1) ([682, Artificial Analysis, 2026](29_references.md#source-682)). Time and cost refer to one Intelligence Index task; time per task is 73,460 tokens divided by the speed in every row; time to first answer token includes reasoning time; the accuracy index is the page's composite of three evaluations as a percentage of a reference endpoint.*

Three readings follow, with ratios from the unrounded page data. First, Cerebras's output speed is 3.7 times Groq's and SambaNova's (3.3 times SambaNova's plain mean of four workloads, 418), 4.8 times Azure's and 38 times DeepInfra's. Its price per task is the highest of the 14 (USD 0.76 against CoreWeave's USD 0.0727, about 10 times), and the three fastest providers are the three most expensive; a price is not a provider's cost (T2).

Second, the snapshot separates one provider and not a family. Groq's 374 tokens per second is 1.3 times Azure's 290, 1.6 times Baseten's 229 and 10 times DeepInfra's 37, all providers whose hardware the page does not state. Groq's first-generation design is documented as SRAM-resident, not as serving this model from SRAM. SambaNova matches Groq at 374, but its tiered design holds the 405B weights in HBM (Proposition 1) and the hardware it serves this model on is not documented, so the snapshot holds one or no SRAM-resident comparator. At 100,000 input tokens Cerebras falls to 618, 2.6 times Groq's 241.

Third, provider, serving stack, quantisation, speculative decoding and network path cannot be separated from architecture. The page's accuracy index puts Cerebras at 91.8 and Groq at 90.3 per cent of its reference endpoint, flags both as below it and attributes lower scores to quantisation, sampling defaults or other endpoint configuration; Google Vertex (78.2) and Together (81.1) score lower still and most others 96.6 to 104. The snapshot is consistent with the architecture raising speed for one provider; it does not show cause.

**Audited benchmarks (E1).** MLPerf Inference had 27 submitting organisations in v5.1 (9 September 2025) ([683, MLCommons, 2025](29_references.md#source-683)), 24 in v6.0 (1 April 2026) ([684, MLCommons, 2026](29_references.md#source-684)) and 30 in v6.1 (16 September 2026) ([685, MLCommons, 2026](29_references.md#source-685)); v5.1 and v6.1 each include one individual submitter. None of the three press lists names Cerebras, Groq, SambaNova, Tenstorrent, d-Matrix or any other submitter I could identify as a vendor of wafer-scale, SRAM-first or FPGA inference. The check covered the press lists only; no source says why a vendor does not submit.

**Peer-reviewed measurements (E2).** WaferLLM (above), and vendor-authored papers on Groq's chips ([622, Abts et al., 2022](29_references.md#source-622)), ([623, Abts et al., 2020](29_references.md#source-623)) and SambaNova's SN40L ([656, Prabhakar et al., 2024](29_references.md#source-656)), which are not independent.

**Press tests (E5).** The Register reviewed Tenstorrent's QuietBox in November 2025: on one P150 card Llama 3.1 8B reached about half of theoretical batch-1 decode performance, and Llama 3.3 70B about 41 per cent on four cards, with a software stack the reviewer called unpolished ([646, The Register, 2025](29_references.md#source-646)). One reviewer, one date. Vendor claims with unnamed baselines, such as the CS-4's "up to 30 times faster" ([612, Cerebras Systems, 2026](29_references.md#source-612)), are E4 and not repeated.

## The dated record

Table 6.4 lists the products with figure, grade, source and limit. Rows that do not document availability are marked as announced or give the earliest documented date; forward statements are *expected*, with the company as basis.

| Product | Year (available, or status) | Figure | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Graphcore Colossus MK2 (GC200) | 2020 announced; shipments planned from Q4 2020 | 900 MB SRAM, 1,472 cores | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) | Shipped volume not verified |
| Groq first-generation chip | 2024 (GroqCloud, earliest documented, February); papers of 2020 and 2022 | 220 MiB SRAM per chip; design maximum 10,440 chips | E2 | ([622, Abts et al., 2022](29_references.md#source-622)), ([629, Groq, 2024](29_references.md#source-629)) | Authors from Groq; maximum is a design, not a deployment; the papers were read at abstract level only |
| Cerebras CS-3 (WSE-3) | 2024 (vendor: shipping from 12 March to select customers) | 44 GB SRAM, 21 PB/s, 125 PFLOPS FP16 sparse peak, 27 kW max per system | E3 | ([601, Cerebras Systems, n.d.](29_references.md#source-601)), ([604, Cerebras Systems, 2024](29_references.md#source-604)) | Peak with sparsity; shipping is the vendor's statement |
| Cerebras Inference, Llama 3.1 70B, 16-bit | 2024 (service opened 27 August) | 450 output tokens/s | E4 | ([605, Cerebras Systems, 2024](29_references.md#source-605)) | August 2024; vendor settings; no batch or concurrency level ("many concurrent users"); "per user" not stated |
| Cerebras on gpt-oss-120b (high) | Snapshot read 2026-12-04 | 1,399 output tokens/s (headline), 3.7 to 38 times the speeds of 13 other providers | E1 | ([682, Artificial Analysis, 2026](29_references.md#source-682)), ([681, Artificial Analysis, 2026](29_references.md#source-681)) | One mixture-of-experts model; provider level; end-to-end speed; hardware not stated by the benchmarker |
| SambaNova SN40L | 2024 (SambaNova Cloud opened 10 September) | 520 MiB SRAM, 64 GiB HBM, 1.5 TiB DDR; 638 BF16 TFLOPS peak; 405B at 114 tokens/s (slide), 129 per user (paper) on 16 chips | E2 (paper), E4 (speed) | ([656, Prabhakar et al., 2024](29_references.md#source-656)), ([632, Prabhakar, 2024](29_references.md#source-632)), ([633, SambaNova Systems, 2024](29_references.md#source-633)) | Vendor-run; 405B weights in HBM; speculative decoding employed per the paper, so above the non-speculative bound; HBM bandwidth 1.8 TB/s in the paper's table, about 2 TB/s in its text |
| NVIDIA Groq 3 LPX | Announced "in full production" 2026-08-24 | 500 MB SRAM, 150 TB/s per LP30 chip; rack of 256 chips, 128 GB; 3,431 tokens/s on Gemma 4 31B at 100K context | E3 (spec), E4 (speed) | ([624, NVIDIA, 2026](29_references.md#source-624)), ([625, Weidman et al., 2026](29_references.md#source-625)), ([626, NVIDIA, 2026](29_references.md#source-626)) | Only feed-forward and expert layers sit on LPX; rack table 315 PFLOPS against 16 trays of 19.2 (307), and 40 PB/s against 16 x 2.4 PB/s (38.4); customer service not shown |
| SambaNova SN50 | Announced 2026-02-24; shipping "later this year" is *expected* on SambaNova's statement, not confirmed in the sources opened | "5X faster", "3X lower total cost of ownership" (vendor) | E4 | ([634, SambaNova Systems, 2026](29_references.md#source-634)) | Baselines named only as "competitive chips" and "GPUs"; not shown as shipped |
| Cerebras CS-4 | Announced 2026-08-18; the blog said first shipments "this quarter" (Q3); the release of 2026-11-12 says CS-4 "will soon be in full production" and states no shipment | Up to 10 times throughput per watt of CS-3 (vendor) | E4 | ([612, Cerebras Systems, 2026](29_references.md#source-612)), ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) | No wattage or SRAM stated; shipment not confirmed in the sources opened |
| Tenstorrent Blackhole p150a | On sale 2026-12-04 | 32 GB GDDR6, 664 TFLOPS BLOCKFP8 peak, 300 W, USD 1,399 list | E3 | ([641, Tenstorrent, 2026](29_references.md#source-641)), ([642, Tenstorrent, 2026](29_references.md#source-642)) | Shop list price at one date; a press test on four cards reached 41 per cent of theoretical bandwidth performance (E5) ([646, The Register, 2025](29_references.md#source-646)) |
| d-Matrix Corsair | Sampling from 2024; broad availability planned for Q2 2025; "full production" announced 2026-06-09 | 2,400 TFLOPS 8-bit peak; 2 GB performance memory, up to 256 GB capacity memory | E3, E4 | ([647, d-Matrix, 2024](29_references.md#source-647)), ([648, d-Matrix, 2026](29_references.md#source-648)), ([603, Bartlett et al., 2026](29_references.md#source-603)) | General availability not established; planned date missed. The release cites a Gimlet Labs study of 11 March 2026, which does not state its authors' affiliations and mixes measured and modelled data (8K input, 1K output tokens): the draft step of speculative decoding runs on Corsair beside GPUs; request time of 25 s falls by "more than 5X" with GPU-only speculative decoding and "another 2.6X" with Corsair; no final time is stated, and 25 / 5 / 2.6 is 1.9 s or less (book's arithmetic) (E4, as cited by the vendor) |

*Table 6.4: Dated record of SRAM-centric, wafer-scale and dataflow products (as of 2026-12-04). The links in the source column are to the bibliography entries listed under Sources.*

## Proposition 4: the commercial record points both ways, with hybrids prominent

Table 6.5 sets out what buyers and investors did, not evidence that a design is sound.

| Date | Event | Grade | Source |
|---|---|---|---|
| 2020-07-15 | Graphcore announces the GC200 IPU and M2000 | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) |
| 2023-10-19 | Press reports Graphcore's 2022 accounts: revenue USD 2.7 million, pre-tax loss USD 204.6 million, a "material uncertainty" over going concern | E5 | ([640, Ganguly, 2023](29_references.md#source-640)) |
| 2024-07-11 | Graphcore announces its acquisition by SoftBank Group; it becomes a wholly owned subsidiary; price undisclosed | E4 | ([638, Toon, 2024](29_references.md#source-638)) |
| 2025-09-12 | Intel closes the sale of 51 per cent of Altera to Silver Lake (equity value of the 51 per cent about USD 3.3 billion) | E4 | ([669, Intel Corporation, 2025](29_references.md#source-669)) |
| 2025-12-24 | Groq announces a non-exclusive licence of its inference technology to NVIDIA; its founder, president and other staff join NVIDIA; Groq continues with a new chief executive | E4 | ([621, Groq, 2025](29_references.md#source-621)) |
| 2026-01-14 | OpenAI and Cerebras announce a multi-year agreement for 750 MW of Cerebras systems, rolled out in stages from 2026 (*expected*, on the announcement) | E4 | ([617, Cerebras Systems, 2026](29_references.md#source-617)) |
| 2026-02-24 | SambaNova announces a Series E of more than USD 350 million with Intel as an investor; Intel's reported acquisition talks (about USD 1.6 billion) had not produced an acquisition | E4, E5 | ([634, SambaNova Systems, 2026](29_references.md#source-634)), ([655, CNBC, 2026](29_references.md#source-655)) |
| 2026-04-27 | AMD notice XCN26004 discontinues the Alveo U50, the VCK5000 and the Varium C1100 with no direct replacement | E3 | ([663, AMD, 2026](29_references.md#source-663)) |
| 2026-05-13 | Cerebras prices its initial public offering, after withdrawing an earlier filing in 2025 | E4, E5 | ([613, Cerebras Systems, 2026](29_references.md#source-613)), ([614, CNBC, 2026](29_references.md#source-614)) |
| 2026-07-08 | SambaNova announces the first close of a USD 1 billion Series F at USD 11 billion post-money | E4 | ([635, SambaNova Systems, 2026](29_references.md#source-635)) |
| 2026-08-17 | Groq announces that it raised USD 1 billion in summer 2026 (USD 650 million in June and a USD 350 million Series A subject to closing conditions) | E4 | ([627, Groq, 2026](29_references.md#source-627)) |
| 2026-10-19 | Tenstorrent announces a USD 1.5 billion Series E at USD 6.2 billion | E4 | ([644, Tenstorrent, 2026](29_references.md#source-644)) |
| 2026-11-12 | Cerebras reports Q3 revenue of USD 210.8 million and USD 26.1 billion of remaining performance obligations | E4 | ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) |
| 2027-05-31 | Microsoft retires the Azure NP-series FPGA virtual machines (*expected*, on Microsoft's schedule) | E3 | ([662, Microsoft, 2026](29_references.md#source-662)) |

*Table 6.5: Dated commercial record of the family (as of 2026-12-04). Funding, valuation and results figures, and filings by a company about itself, are company statements (E4); a press report of them is E5.*

**Cerebras reports contracted demand, not delivered service.** The company reports remaining performance obligations of USD 26.1 billion (its contracted backlog) and 700 gross megawatts of data-centre capacity secured for delivery by the end of 2027 (*expected*, on the results release), and says it signed contracts for additional capacity in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)). Its filing for the quarter ended 30 September 2026 reports USD 72.4 million of revenue from OpenAI and 750 MW of inference compute capacity that OpenAI is contractually committed to purchase (E4, a filing about itself) ([615, Cerebras Systems Inc, 2026](29_references.md#source-615)). The filings state neither what has been delivered nor whether "capacity" is system or facility power, so no count of systems follows. OpenAI's page on a model served on Cerebras hardware notes limited access and queuing while capacity ramps ([618, OpenAI, 2026](29_references.md#source-618)).

**The incumbent licensed the SRAM design and kept HBM beside it.** On Groq's wording the transaction is a licence plus hiring, not a purchase of the company ([621, Groq, 2025](29_references.md#source-621)); Groq's release of August 2026 speaks of the prior company having "exited to NVIDIA for $17 billion" ([627, Groq, 2026](29_references.md#source-627)), and no primary NVIDIA statement was opened. The product pairs the SRAM chip with HBM-based GPUs ([624, NVIDIA, 2026](29_references.md#source-624)). Groq's chief executive wrote on 2 December 2026 that the company, with about 54 MW of live capacity by its own count, will expand with LPX and Vera Rubin systems in 2027 (*expected*, on the letter) ([628, Gupta, 2026](29_references.md#source-628)).

**The independent companies have raised capital, and the record reads two ways.** One reading is dependence: Graphcore, after a reported going-concern warning, became a SoftBank subsidiary with up to GBP 1 billion announced for a Bengaluru campus ([639, Graphcore, 2025](29_references.md#source-639)); a reported Intel acquisition of SambaNova had not happened by its Series F. The other is confidence: valuations of USD 11 billion (SambaNova) and USD 6.2 billion (Tenstorrent) and a USD 1 billion raise by Groq.

Read together, the record shows capital and demand flowing to the family, an SRAM design licensed by a GPU vendor, and tiers in the newer products (LPX beside GPUs, the SN40L's three tiers); Cerebras's deployment is documented as SRAM-resident only by an analyst. It does not show that SRAM-only is unsound, since a licence can be taken because a design is valuable.

## Proposition 5: FPGAs show low batch-1 latency in niches; the LLM case is open

A field-programmable gate array is reconfigurable logic: the arithmetic and memory paths are wired to fit one model and can be changed after delivery. This gives low, predictable latency at batch 1 and freedom of numerical format, and gives up clock rate, area efficiency and, in current devices, memory bandwidth per card. The literature was not searched systematically; multi-FPGA systems and commercial services were not examined.

**What the peer-reviewed evidence shows.** Microsoft's Brainwave NPU on a Stratix 10 FPGA reported more than an order of magnitude lower latency than a Titan Xp GPU on large recurrent networks at batch 1 ([661, Fowers et al., 2018](29_references.md#source-661)): E2, by the vendor, on pre-production silicon, on RNN layers and not transformers, with unequal precision. FlightLLM (2024), the LLM-decode study used here, reports on an Alveo U280 6.7, 4.6, 6.0 and 4.2 times the tokens per joule of V100S-naive, A100-naive, V100S-optimised and A100-optimised for OPT-6.7B at batch 1 (E2) ([675, Zeng et al., 2024](29_references.md#source-675)). The FPGA ran a compressed model at 3.5-bit average weights, the power boundaries differ, the GPUs are of 2020 and earlier, and the advantage shrinks with batch. A preprint reports 727 tokens per second at 46 W for a ternary 2.7B model (E4) ([676, Yin et al., 2025](29_references.md#source-676)); its model differs, so it is not a like-for-like energy per token.

**What the specifications say.** The book's arithmetic from vendor specifications (E5) puts the gap in bandwidth per card. In the 75 W group the discontinued Alveo V70 has 76.8 GB/s of external memory bandwidth against the NVIDIA L4's 300 GB/s (a ratio of 3.9), at a peak of 404 against 485 INT8 TOPS (1.2), both with sparsity ([664, AMD, n.d.](29_references.md#source-664)), ([678, NVIDIA, n.d.](29_references.md#source-678)). In the HBM group the Alveo V80 has 820 GB/s against the H100 SXM's 3,350 GB/s (4.1), at 190 W against 700 W ([665, AMD, n.d.](29_references.md#source-665)), ([677, NVIDIA, n.d.](29_references.md#source-677)); per watt the two are close, 4.3 against 4.8 GB/s per watt. For bandwidth-bound decode at rated power that suggests near parity in energy per token: FPGAs lose per card, not per watt; no verified list price was found.

**The case for the FPGA, and the answer.** Cards can be scaled, and near parity per watt would make energy per token competitive. But matching one H100's bandwidth needs about four V80 cards and a fabric between them, no measured LLM result on the V80 was found, and the two LLM results opened compare compressed models with older GPUs or a different model. The case is open, not refuted.

**Where FPGAs are the right part.** Nanosecond latency is a different market: hls4ml networks for particle-physics triggers reach about 100 ns ([673, Duarte et al., 2018](29_references.md#source-673)), a CMS anomaly-detection model was tested against a 50 ns budget ([679, Gandrakota, 2024](29_references.md#source-679)), and MLPerf Tiny designs reached 20 microseconds and 30 microjoules per inference ([674, Borras et al., 2022](29_references.md#source-674)). These niches are not the market of Chapter 14.

**The toolchain and the vendor record.** No quantitative source on development effort was found; AMD's Vitis AI 6.1 documentation says its NPU "replaces the deprecated" earlier DPU architecture ([667, AMD, n.d.](29_references.md#source-667)). AMD's last-time-buy of 30 October 2026 has passed, and last deliveries on 2 April 2027 are *expected* on the notice ([663, AMD, 2026](29_references.md#source-663)); Microsoft recommends GPU families in place of its retiring FPGA virtual machines and gives no reason ([662, Microsoft, 2026](29_references.md#source-662)). These facts fit a preference for GPUs in data-centre inference, and equally consolidation or supply decisions.

## Proposition 6: Europe in this family

**IT4LIA at Cineca (Italy).** On 22 April 2026 EuroHPC JU signed a procurement contract, within a co-funded budget of EUR 290 million, with E4 Computer Engineering and Dell for an NVIDIA GB200 NVL4 system and a European inference partition with SiPearl CPUs and Axelera AI accelerators; EuroHPC funds 50 per cent (E4, the programme's own release) ([695, EuroHPC JU, 2026](29_references.md#source-695)). The non-GPU accelerator has a minority role beside a GPU system; the release gives no accelerator count, and a signature is not delivery.

**EPCC and LRZ.** The University of Edinburgh's EPCC runs four Cerebras CS-3 systems, in service from 8 April 2025, which it offers as a regional AI service for academia, public-sector bodies and companies and which the vendor says runs Cerebras Inference ([696, Cerebras Systems, 2025](29_references.md#source-696)); the cluster is in Edinburgh, in the United Kingdom (E4). The Leibniz Supercomputing Centre in Germany made a CS-2 available to researchers on 15 December 2022 (E4) ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697)); its present status was not verified.

**Capacity in Europe.** Groq announced in July 2025 a Helsinki footprint "in collaboration with Equinix", size not stated, whose director calls Finland "a standout choice for hosting this new capacity" (E4) ([698, Groq, 2025](29_references.md#source-698)). Cerebras announced in March 2025 an unnamed European site for Q4 2025 ([619, Cerebras Systems, 2025](29_references.md#source-619)) and announced on 12 November 2026 that it had signed contracts for additional capacity in Norway and Finland, which the release says "expands Cerebras' European capacity" ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)); no European customer is named, whether any of it operates was not verified, nor was SambaNova's European capacity. These items concern where a service runs and who controls it (T5).

**European silicon.** The one European SRAM-first accelerator in the evidence is Graphcore's, now a SoftBank subsidiary; its present product status is not stated in the sources opened. DARE (Digital Autonomy with RISC-V in Europe) runs from 1 March 2025 to 28 February 2030 with a budget of EUR 240 million, is coordinated by the Barcelona Supercomputing Centre with 38 partners from 13 countries, and develops three chiplets, one an AI processing unit for inference (E4) ([691, EuroHPC JU, 2025](29_references.md#source-691)). Axelera AI announced up to EUR 61.6 million under DARE for its Titania chiplet ([692, Axelera AI, 2025](29_references.md#source-692)).

The search covered EuroHPC, the AI Factory procurements opened, DARE and vendor announcements, not Jülich, BSC, CSC or Openchip. Within it Europe hosts and funds, and no European wafer-scale accelerator was found. For dependency (Chapter 20): a buyer procures this family from non-European suppliers, and the sovereignty question is where the service runs, who operates it and what the exit is.

## The counter-position at its best, and what this book concludes

The strongest case that SRAM-centric designs are the end state for decode, as the book constructs it: reasoning and agentic tokens are spent in decode, so per-user speed sets task time; the memory wall has widened for 20 years ([659, Gholami et al., 2024](29_references.md#source-659)); and SRAM removes it at its source. One independent snapshot shows a Cerebras-served model at 3.7 to 38 times the output speed of 13 others ([682, Artificial Analysis, 2026](29_references.md#source-682)). Cerebras reports a USD 26.1 billion backlog and a 750 MW agreement with OpenAI ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)), ([617, Cerebras Systems, 2026](29_references.md#source-617)), and NVIDIA licensed Groq's technology ([621, Groq, 2025](29_references.md#source-621)), ([626, NVIDIA, 2026](29_references.md#source-626)). Memory capacity, it continues, is met by adding chips.

The case is strong on speed, weaker as a statement about an end state, for three reasons. First, memory capacity is the vendors' own stated limit ([602, Lie, n.d.](29_references.md#source-602)), ([624, NVIDIA, 2026](29_references.md#source-624)), and the KV cache enlarges the footprint per user. Llama 3.1 70B has 80 layers, 64 attention heads at model dimension 8,192 (head dimension 128) and 8 key-value heads ([606, Llama Team, 2024](29_references.md#source-606)). A 16-bit cache (assumed) holds 2 x 80 x 8 x 128 x 2 bytes, 0.33 MB per token, so 33 GB for one user at 100,000 tokens: three-quarters of a 44 GB wafer. Four wafers hold the 140 GB of weights and 36 GB more, one such user. On the LPX the attention layers run on the GPUs ([624, NVIDIA, 2026](29_references.md#source-624)), so the cache there sits in GPU memory and this chapter does not size it. For gpt-oss-120b, with 8 key-value heads of dimension 64 and a 128-token window on alternate layers ([645, OpenAI, 2025](29_references.md#source-645)), it is about 3.7 GB per user at 100,000 tokens if half of the 36 layers are dense. Adding wafers does meet the need, at a model-dependent rate; the reason concerns footprint, and no price was found, so cost is unsettled (book's arithmetic, E5). Second, Table 6.3 shows speed bought at a higher price per task, so the choice turns on what a second of latency is worth. Third, the one independent measurement separates one provider, not the family, and the commercial evidence points both ways (Proposition 4).

What the evidence supports today is that SRAM is the fast tier of decode for latency-sensitive work in two documented products: the LPX beside HBM-based GPUs, and the SN40L with SRAM, HBM and DDR tiers. A hierarchy as the end state, with the SRAM proportion set by the latency target and the model, is *expected* on those two pairings and the vendors' statements of the capacity limit; Blackhole (180 MB of SRAM beside 32 GB of GDDR6) ([641, Tenstorrent, 2026](29_references.md#source-641)) and Corsair (2 GB of SRAM beside up to 256 GB of capacity memory) ([603, Bartlett et al., 2026](29_references.md#source-603)), ([647, d-Matrix, 2024](29_references.md#source-647)) also pair SRAM with a larger tier on their vendors' specifications, but the sources opened give no decode result for either that isolates the effect, so they are not part of the basis. Against the expectation stands Cerebras's contracted wafer-scale demand (Proposition 4), documented as SRAM-resident only by an analyst. The expectation would be wrong if SRAM capacity grew faster than models, which is unsettled.

### Across the usage modes

The demand side is the series' usage modes (*AI Governance*, Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)). The right-hand column is the book's reading, not a finding.

| Usage mode | Relevance of this family (the book's reading) |
|---|---|
| Mode 0 Ambient AI | None. Small embedded models run on the parts of Chapter 7. |
| Mode 1 Conversational assistants | Possible, where interactive latency is a differentiator. Where a person reads the answer, speed beyond the reader's has bounded value. |
| Mode 2 Embedded workplace assistants | Low. Calls are short and the assistant is usually a service of a larger suite whose hardware the buyer does not choose. |
| Mode 3 Agentic work tools | Strong fit in principle: sequential calls and reasoning tokens make time per task the metric, which Table 6.3 gives, derived from speed. |
| Mode 4 Built AI applications | Depends on the application's latency target; screen with the record above, then test. |
| Mode 5 Autonomous production agents | Strong fit in principle for long chains with latency budgets, with the caution that a faster loop is also a faster failure and the stop path must still run outside the system it stops (*AI Governance*, Chapter 13). |

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions, and nothing below adds a fact to the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region** has no data centre of its own, and its citizen-facing and case-handling assistants are W2 Prefill and W3 Decode at interactive latency. Its hardware demand profile HWD-NR-0601 sets the 70B-class model of the worked example as the stretch case and carries this chapter's screening section, with a target of 20 tokens per second per user at the 95th percentile (an assumption). The screening rejects nothing on speed at one stream and short context: the ceilings of the H100 (47.9), the FPGA cards (35.1) and the MI355X (114.3) are 2.4, 1.8 and 5.7 times the target. The decisive constraints are residency rules for health and social-care records and public procurement. The European capacity in the evidence is announced or signed (Helsinki; Norway and Finland) or, at EPCC, in service in the United Kingdom, and none is verified as serving records under such rules, so where the data may go comes before speed. Nordvik keeps the family as a candidate for latency-critical work only, with a review point at the next MLPerf Inference round whose press list includes a vendor of it.

**Hansa Mutual** runs agents and assistants for claims and underwriting at volume in a commercial cloud inside the Union (W2 and W3), and a fixed-size inference estate in German colocation. Its hardware demand profile HWD-HM-0601 takes time per task, not tokens per second, as the metric for agentic claims workloads, with targets set by the claims function at stated model, precision and concurrency. Table 6.2 shows what a wafer-scale or SRAM-rack design would demand per 70B-class replica before a KV cache: two to four wafers at 54 to 108 kW rated (2 to 4 systems at 27 kW), or up to one or two racks of 256 LP30 chips (LPX rack power was not found). The profile gives the estate no size, power budget or rack density, so no verdict follows. The condition to test is whether Hansa's colocation provider supports the rack density that 54 to 108 kW per replica implies, and whether it offers liquid cooling (Chapter 16), with that figure as the input. A latency tier bought as a service is the other route, conditional on an in-Union service; none was found operating. The decision would be an AI Decision Record in Hansa's reserved range, with this book's exit condition: no workload depends on a single hosted provider without a second route.

## Summary

This chapter tested T1 and T0 on designs that keep weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic. On **L2 Memory** the evidence is consistent with SRAM-centric and wafer-scale designs lifting the off-chip bandwidth ceiling of **W3 Decode** at small batch: a peer-reviewed system reports 10 to 20 times speedups over A100 clusters (E2), and one independent snapshot shows a Cerebras-served model at 1,399 output tokens per second, 3.7 to 38 times the speed of 13 others (headline values, E1), at the highest price per task. The vendor-reported 450 tokens per second of August 2024 is 2.4 to 4.7 times the four- to eight-H100 ceilings, at least 1.6 times the ceiling of eight H200 and no more than level with that of eight MI355X. These are lower bounds on the advantage over a real GPU only if 450 is a per-user speed, which the source does not state; if it is not, no advantage follows. Groq is 1.3 to 10 times faster than 11 providers whose hardware the page does not state.

The cost is memory capacity: for the weights of a 70-billion-parameter model, 2 to 4 wafers, from 140 to 280 LP30 chips (upper bounds, since attention runs on GPUs) or 304 to 607 first-generation Groq chips, and for a dense 70B model at 100,000 tokens (16-bit cache assumed) the KV cache adds about three-quarters of a wafer per user; no system price or price per million tokens was found. Independent evidence is thin: no vendor of the family is on three MLPerf press lists. The commercial record points both ways: large contracted demand and a licence to NVIDIA, against capital raised by every independent company. FPGAs show low batch-1 latency in niches and trail per card on bandwidth, with near parity per watt at rated power (not measured). Europe hosts, buys and funds; Graphcore is the one European SRAM-first design found.

T1 is supported by argument, not observation: the bandwidth advantage matters at small batch and gives way to compute at high batch at short context, while at 100,000 tokens the cache keeps decode bandwidth-bound at every batch; no source states batch for any SRAM result, and a batch sweep for one model on one system is missing. T0 is open: reported per-stream speeds are far below the on-chip SRAM ceiling (330 to 1,300 times, for the one dense 70B result), so the off-chip ceiling that SRAM lifts is not what sets them; this does not show which layer binds. That the end state is a hierarchy is *expected*, on the pairing of SRAM with larger tiers in the LPX and the SN40L; Groq's expansion with LPX and Vera Rubin systems in 2027 is *expected* on its chief executive's letter; SN50 and CS-4 shipments are not confirmed. What would settle it is a published, audited result from a vendor of the family, of which none was found; a buyer should ask for one at stated model, precision, context length and concurrency, and review then. Chapter 7 turns to CPUs, NPUs and the edge, where memory fit determines what runs on a device and energy is reported at a stated boundary.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Cerebras Systems (n.d.).** *CS-3 and WSE-3 datasheet.* ([601, Cerebras Systems, n.d.](29_references.md#source-601))
3. **Lie, S. (n.d.).** *The Cerebras Wafer-Scale Architecture for Deep Learning.* Cerebras Systems. ([602, Lie, n.d.](29_references.md#source-602))
4. **Bartlett, J. et al. (2026).** *Low-Latency Inference with Speculative Decoding on d-Matrix Corsair and GPU.* Gimlet Labs. ([603, Bartlett et al., 2026](29_references.md#source-603))
5. **Cerebras Systems (2024).** *Cerebras CS-3.* ([604, Cerebras Systems, 2024](29_references.md#source-604))
6. **Cerebras Systems (2024).** *Cerebras Launches the World's Fastest AI Inference.* ([605, Cerebras Systems, 2024](29_references.md#source-605))
7. **Llama Team (2024).** *The Llama 3 Herd of Models.* Meta AI. arXiv:2407.21783. ([606, Llama Team, 2024](29_references.md#source-606))
8. **Xie, M. et al. (2026).** *Cerebras: Faster Tokens Please.* SemiAnalysis. ([609, Xie et al., 2026](29_references.md#source-609))
9. **He, C. et al. (2025).** *WaferLLM: Large Language Model Inference at Wafer Scale.* OSDI 25. ([610, He et al., 2025](29_references.md#source-610))
10. **Cerebras Systems (2026).** *Introducing Cerebras CS-4.* ([612, Cerebras Systems, 2026](29_references.md#source-612))
11. **Cerebras Systems (2026).** *Cerebras Systems Announces Pricing of Initial Public Offering.* ([613, Cerebras Systems, 2026](29_references.md#source-613))
12. **CNBC (2026).** *AI chipmaker Cerebras files to go public after scrapping IPO plans last year.* ([614, CNBC, 2026](29_references.md#source-614))
13. **Cerebras Systems Inc. (2026).** *Form 10-Q for the quarterly period ended 30 September 2026.* SEC. ([615, Cerebras Systems Inc, 2026](29_references.md#source-615))
14. **Cerebras Systems Inc. (2026).** *Third quarter 2026 results.* SEC exhibit. ([616, Cerebras Systems Inc, 2026](29_references.md#source-616))
15. **Cerebras Systems (2026).** *OpenAI partners with Cerebras.* ([617, Cerebras Systems, 2026](29_references.md#source-617))
16. **OpenAI (2026).** *Introducing GPT-5.3-Codex-Spark.* ([618, OpenAI, 2026](29_references.md#source-618))
17. **Cerebras Systems (2025).** *Cerebras Announces Six New AI Datacenters.* ([619, Cerebras Systems, 2025](29_references.md#source-619))
18. **Groq (2025).** *Groq and Nvidia enter non-exclusive inference technology licensing agreement.* ([621, Groq, 2025](29_references.md#source-621))
19. **Abts, D. et al. (2022).** *A software-defined tensor streaming multiprocessor for large-scale machine learning.* ISCA 2022. ([622, Abts et al., 2022](29_references.md#source-622))
20. **Abts, D. et al. (2020).** *Think Fast: A Tensor Streaming Processor (TSP).* ISCA 2020. ([623, Abts et al., 2020](29_references.md#source-623))
21. **NVIDIA (2026).** *Inside NVIDIA Groq 3 LPX.* ([624, NVIDIA, 2026](29_references.md#source-624))
22. **Weidman, S. et al. (2026).** *How NVIDIA Groq 3 LPX Unlocks Ultrafast Interactivity at Long Context.* ([625, Weidman et al., 2026](29_references.md#source-625))
23. **NVIDIA (2026).** *NVIDIA Groq 3 LPX Now in Full Production.* ([626, NVIDIA, 2026](29_references.md#source-626))
24. **Groq (2026).** *Groq raises $1 billion.* ([627, Groq, 2026](29_references.md#source-627))
25. **Gupta, S. (2026).** *Letter from the CEO.* Groq. ([628, Gupta, 2026](29_references.md#source-628))
26. **Groq (2024).** *Groq LPU tops latency and throughput in benchmark.* ([629, Groq, 2024](29_references.md#source-629))
27. **Prabhakar, R. (2024).** *SN40L: SambaNova's New Language-Optimized RDU.* Hot Chips 2024. ([632, Prabhakar, 2024](29_references.md#source-632))
28. **SambaNova Systems (2024).** *SambaNova Launches The World's Fastest AI Platform.* ([633, SambaNova Systems, 2024](29_references.md#source-633))
29. **SambaNova Systems (2026).** *SambaNova Unveils Fastest Chip for Agentic AI.* ([634, SambaNova Systems, 2026](29_references.md#source-634))
30. **SambaNova Systems (2026).** *SambaNova Completes First Close of $1B Financing.* ([635, SambaNova Systems, 2026](29_references.md#source-635))
31. **Graphcore (2020).** *Introducing second generation IPU systems.* ([637, Graphcore, 2020](29_references.md#source-637))
32. **Toon, N. (2024).** *Graphcore joins SoftBank Group.* ([638, Toon, 2024](29_references.md#source-638))
33. **Graphcore (2025).** *Graphcore to invest £1bn in India.* ([639, Graphcore, 2025](29_references.md#source-639))
34. **Ganguly, A. (2023).** *Graphcore's Losses Put Its Quest To Rival Nvidia To The Test.* ([640, Ganguly, 2023](29_references.md#source-640))
35. **Tenstorrent (2026).** *Blackhole PCIe cards: specifications.* ([641, Tenstorrent, 2026](29_references.md#source-641))
36. **Tenstorrent (2026).** *Blackhole and Wormhole product listing.* ([642, Tenstorrent, 2026](29_references.md#source-642))
37. **Tenstorrent (2026).** *Tenstorrent Announces a $1.5B Series E.* ([644, Tenstorrent, 2026](29_references.md#source-644))
38. **OpenAI (2025).** *gpt-oss-120b & gpt-oss-20b Model Card.* arXiv:2508.10925. ([645, OpenAI, 2025](29_references.md#source-645))
39. **The Register (2025).** *Tenstorrent QuietBox tested.* ([646, The Register, 2025](29_references.md#source-646))
40. **d-Matrix (2024).** *d-Matrix Unveils Corsair.* ([647, d-Matrix, 2024](29_references.md#source-647))
41. **d-Matrix (2026).** *Corsair Enters Full Production.* ([648, d-Matrix, 2026](29_references.md#source-648))
42. **AMD (n.d.).** *AMD Instinct MI355X GPUs.* ([651, AMD, n.d.](29_references.md#source-651))
43. **CNBC (2026).** *Intel partners with SambaNova after acquisition talks reportedly failed.* ([655, CNBC, 2026](29_references.md#source-655))
44. **Prabhakar, R. et al. (2024).** *SambaNova SN40L: Scaling the AI Memory Wall.* MICRO 2024. ([656, Prabhakar et al., 2024](29_references.md#source-656))
45. **Gholami, A. et al. (2024).** *AI and Memory Wall.* IEEE Micro. ([659, Gholami et al., 2024](29_references.md#source-659))
46. **Moore, S. K. (2025).** *Intel, Synopsys, TSMC All Unveil Record Memory Densities.* IEEE Spectrum. ([660, Moore, 2025](29_references.md#source-660))
47. **Fowers, J. et al. (2018).** *A Configurable Cloud-Scale DNN Processor for Real-Time AI.* ISCA 2018. ([661, Fowers et al., 2018](29_references.md#source-661))
48. **Microsoft (2026).** *NP size series retirement.* ([662, Microsoft, 2026](29_references.md#source-662))
49. **AMD (2026).** *Product Discontinuation Notice XCN26004.* ([663, AMD, 2026](29_references.md#source-663))
50. **AMD (n.d.).** *Alveo V70 product page.* ([664, AMD, n.d.](29_references.md#source-664))
51. **AMD (n.d.).** *Alveo V80 product page.* ([665, AMD, n.d.](29_references.md#source-665))
52. **AMD (n.d.).** *Vitis AI 6.1 documentation.* ([667, AMD, n.d.](29_references.md#source-667))
53. **Intel Corporation (2025).** *Form 8-K, completion of the Altera transaction.* ([669, Intel Corporation, 2025](29_references.md#source-669))
54. **Duarte, J. et al. (2018).** *Fast inference of deep neural networks in FPGAs for particle physics.* ([673, Duarte et al., 2018](29_references.md#source-673))
55. **Borras, H. et al. (2022).** *Open-source FPGA-ML codesign for the MLPerf Tiny Benchmark.* ([674, Borras et al., 2022](29_references.md#source-674))
56. **Zeng, S. et al. (2024).** *FlightLLM.* FPGA '24. ([675, Zeng et al., 2024](29_references.md#source-675))
57. **Yin, C. et al. (2025).** *TerEffic.* ([676, Yin et al., 2025](29_references.md#source-676))
58. **NVIDIA (n.d.).** *H100 Tensor Core GPU.* ([677, NVIDIA, n.d.](29_references.md#source-677))
59. **NVIDIA (n.d.).** *L4 Tensor Core GPU.* ([678, NVIDIA, n.d.](29_references.md#source-678))
60. **Gandrakota, A. (2024).** *Real-time Anomaly Detection at the L1 Trigger of CMS.* ([679, Gandrakota, 2024](29_references.md#source-679))
61. **Artificial Analysis (2026).** *Performance benchmarking methodology.* ([681, Artificial Analysis, 2026](29_references.md#source-681))
62. **Artificial Analysis (2026).** *gpt-oss-120B (high): API provider performance.* ([682, Artificial Analysis, 2026](29_references.md#source-682))
63. **MLCommons (2025).** *MLPerf Inference v5.1 results.* ([683, MLCommons, 2025](29_references.md#source-683))
64. **MLCommons (2026).** *MLPerf Inference v6.0 results.* ([684, MLCommons, 2026](29_references.md#source-684))
65. **MLCommons (2026).** *MLPerf Inference v6.1 results.* ([685, MLCommons, 2026](29_references.md#source-685))
66. **Yuan, Z. et al. (2024).** *LLM Inference Unveiled: Survey and Roofline Model Insights.* ([686, Yuan et al., 2024](29_references.md#source-686))
67. **Williams, S., Waterman, A. and Patterson, D. (2008).** *Roofline.* UCB/EECS-2008-134. ([687, Williams et al., 2008](29_references.md#source-687))
68. **EuroHPC Joint Undertaking (2025).** *DARE.* ([691, EuroHPC JU, 2025](29_references.md#source-691))
69. **Axelera AI (2025).** *Grant of up to EUR 61.6 Million.* ([692, Axelera AI, 2025](29_references.md#source-692))
70. **EuroHPC Joint Undertaking (2026).** *IT4LIA AI Factory contract.* ([695, EuroHPC JU, 2026](29_references.md#source-695))
71. **Cerebras Systems (2025).** *Cerebras Expands Cluster at the University of Edinburgh.* ([696, Cerebras Systems, 2025](29_references.md#source-696))
72. **Leibniz-Rechenzentrum (2022).** *Cerebras system at LRZ.* ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697))
73. **Groq (2025).** *Groq launches European data center footprint in Helsinki.* ([698, Groq, 2025](29_references.md#source-698))
74. **NVIDIA (2026).** *NVIDIA H200 Tensor Core GPU* (product page, specifications, marked preliminary). ([716, NVIDIA, 2026](29_references.md#source-716))
