# Dataflow, wafer-scale and reconfigurable chips {#dataflow-wafer-scale-and-reconfigurable-chips}

This chapter concerns **L1 Silicon** and **L2 Memory**, and **L3 Interconnect** wherever a model is larger than one chip, for the workload classes **W3 Decode** and, at its edges, **W2 Prefill**. It asks what happens to the **binding constraint** of decode when model weights move from off-chip memory into on-chip SRAM, or when the compute is rebuilt from reconfigurable logic. The term is used as in Chapter 2: the layer that limits a given system now. For decode speed that layer is memory bandwidth; for the size of model a system can hold, and so its cost, it is memory capacity, the bytes needed to hold the weights. Both are L2 Memory, and this chapter tests the speed sense. "Family" means a group of designs; "workload class" is kept for W1 to W5. The chapter tests T1 (fit beats rank) and T0 (the binding constraint moves), and touches T2 (price per task, Proposition 3) and T5 (where a service runs, Proposition 6). Figures carry their evidence grade, **E1 Independently measured** to **E5 Estimate**; numbers the chapter derives are E5. The **token ledger** (Chapter 2) is only partly fillable: no source gave joules per token at the wall or euro per million tokens.

*Research question: What does the evidence of December 2026 show about the speed of decode and the time to finish a task on designs that keep model weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic; what do they cost in memory capacity and, where a price was found, in price per task; and does it support the view that SRAM-centric designs are the end state for decode?*

*Answer in brief: Partly, and one half stays open. SRAM-centric designs lift the off-chip bandwidth ceiling of single-stream decode by orders of magnitude (the book's arithmetic), yet every reported speed sits far below it. On one independent snapshot of one reasoning model, the Cerebras endpoint delivered 1,399 output tokens per second, 3.7 to 38 times the speed of 13 other providers, at the highest price per task (E1); time per task is the same measurement restated. Groq, the one other provider documented as SRAM-resident, was 1.3 to 10 times faster than 11 providers whose hardware the page does not state. The snapshot measures providers, not chips, so it cannot show that the architecture is the cause. The cost is memory capacity: 2 to 4 wafers for the weights of a 70B dense model, or from 140 (an upper bound) to 600 SRAM chips, and a long-context KV cache adds about three-quarters of a wafer per user; no system price or cost per token was found. The vendor-reported 450 tokens per second of August 2024 is at least 1.6 times the ceiling of eight H200 and no more than level with that of eight MI355X; no measured GPU speed was read. FPGAs show low batch-1 latency in niches and trail per card on bandwidth, with near parity per watt on specification. The evidence does not support SRAM-only as the end state: the LPX and SN40L pair SRAM with larger tiers, and a hierarchy is *expected*. T1 is supported by argument and open on evidence; T0 is open.*

![Diagram of how the limit on single-stream decode moves when weights move from off-chip memory into on-chip SRAM, as the book reads the evidence](images/diagram_06_dataflow_memory_wall.png)

*Figure 6.1: How the limit on single-stream decode moves as weights move on chip. Every box after the first two is the book's reading of this chapter's evidence, not a measured result.*

## Propositions and scope

The chapter argues six propositions and carries one open question: (1) SRAM-centric and wafer-scale designs lift the off-chip bandwidth ceiling for decode at small batch; (2) the cost is memory capacity; (3) independent evidence is thin; (4) the commercial record points both ways; (5) FPGAs show low batch-1 latency in niches, and the LLM case is open; (6) Europe is mainly a buyer, host and funder. The open question, at the end of Proposition 1, is whether a physical limit or an operating choice explains why reported speeds sit far below the bandwidth ceiling.

Not covered: Chinese designs (insufficient evidence), in-memory, analogue and photonic compute (Chapter 8), edge parts (Chapter 7), the GPUs and ASICs of Chapters 4 and 5 (the baseline only), training (Chapter 13), RISC-V many-core and in-package memory designs beyond the rows of Tables 6.2 and 6.4, and the software ecosystems of these designs (compilers, kernel libraries, model support), on which only the FPGA toolchain of Proposition 5 was read.

## The architectures in outline

The designs share one thesis: put the memory next to the arithmetic so that the arithmetic does not wait. They differ in how far they take it and in what they accept in return.

**Wafer-scale.** Cerebras builds one processor from a whole 5 nm wafer. Its datasheet specifies 46,225 mm² of silicon, 900,000 cores, 44 GB of on-chip SRAM, an aggregate memory bandwidth of 21 PB/s and a maximum of 27 kW per CS-3 system ([601, Cerebras Systems, n.d.](29_references.md#source-601)). The bandwidth is a sum over 900,000 core memories, available only to data already resident in SRAM; the peak of 125 PFLOPS at FP16 is a sparse figure. The company's white paper names the cost of its own choice: the most significant trade-off of SRAM against DRAM is capacity ([602, Lie, n.d.](29_references.md#source-602)). Cerebras's documents do not describe how the hosted service spreads a model across wafers; an analyst report (E5) does ([609, Xie et al., 2026](29_references.md#source-609)); see the open question of Proposition 1.

**Tensor streaming.** Groq's first-generation processor is deterministic by design: the 2020 paper states that it eliminates reactive elements such as arbiters and caches, so that the compiler schedules every operation ([623, Abts et al., 2020](29_references.md#source-623)). The 2022 system paper gives 220 MiB of SRAM per chip across a network of up to 10,440 chips ([622, Abts et al., 2022](29_references.md#source-622)). The successor, marketed by NVIDIA after the licence of Table 6.5, is the LPX, a rack of 256 LP30 chips, each with 500 MB of SRAM and 150 TB/s of on-chip bandwidth, 128 GB of SRAM per rack (vendor specifications, E3) ([624, NVIDIA, 2026](29_references.md#source-624)). NVIDIA pairs the LPX with GPUs: it takes the feed-forward and expert layers of the decode loop, and Rubin GPUs take prefill and decode attention. In NVIDIA's words, "because on-chip SRAM capacity is finite, larger models are scaled across many interconnected LPU accelerators" ([624, NVIDIA, 2026](29_references.md#source-624)).

**Reconfigurable dataflow, with tiers.** SambaNova's SN40L is described in a peer-reviewed paper by its own engineers: each socket has 520 MiB of SRAM, 64 GiB of co-packaged HBM and up to 1.5 TiB of DDR, and a peak of 638 BF16 TFLOPS ([656, Prabhakar et al., 2024](29_references.md#source-656)). Graphcore's second-generation IPU (GC200) held 900 MB of SRAM and 1,472 cores ([637, Graphcore, 2020](29_references.md#source-637)); its later history is in Table 6.5.

## Proposition 1: SRAM lifts the bandwidth ceiling for decode at small batch

Decode at small batch reads every weight once per token and does about two operations per weight, so the roofline model (Chapter 2) ([687, Williams et al., 2008](29_references.md#source-687)) places it under the bandwidth slope (low arithmetic intensity). Over 20 years peak server FLOPS grew about 3.0 times every two years, DRAM bandwidth about 1.6 times and interconnect bandwidth about 1.4 times ([659, Gholami et al., 2024](29_references.md#source-659)); a preprint survey ([686, Yuan et al., 2024](29_references.md#source-686)) agrees.

Three kinds of evidence say that SRAM changes the outcome; the third, the independent snapshot, is under Proposition 3. First, a peer-reviewed system: WaferLLM (University of Edinburgh and Microsoft Research) ran LLM inference on a Cerebras WSE-2 and reports 10 to 20 times speedups over A100 GPU clusters running SGLang and vLLM ([610, He et al., 2025](29_references.md#source-610)). It is E2, on the previous wafer generation, against an older GPU and the authors' own baselines. Second, vendor-reported speeds, all E4: at the launch of its hosted service on 27 August 2024 Cerebras reported 450 output tokens per second for Llama 3.1 70B at 16-bit weights and 1,800 for the 8B model ([605, Cerebras Systems, 2024](29_references.md#source-605)); NVIDIA reports 3,431 output tokens per second per user at a 100K context for Gemma 4 31B on an LPX system in its own data centres, measured by Artificial Analysis ([625, Weidman et al., 2026](29_references.md#source-625)). Neither the Cerebras source nor the SambaNova slide states batch or concurrency, and the Cerebras source does not say whether its figures are per user.

### The bandwidth ceiling, and what it does and does not bound

The derivation is the book's own (E5). For non-speculative decoding of one stream of a dense model, with the weights as the only traffic and read once per token, tokens per second cannot exceed aggregate memory bandwidth divided by the bytes of weights. The bound does not hold for a mixture-of-experts model, which reads only its active parameters, nor under speculative decoding or multi-token prediction (Chapter 14); under batching it bounds each stream, not the total. Table 6.1 applies it to a 70-billion-parameter dense model on an H100 SXM at a stated 3.35 TB/s and 80 GB ([677, NVIDIA, n.d.](29_references.md#source-677)), on two newer GPU specifications, and to the SambaNova and NVIDIA cases.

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

First, the GPU baseline. The four- and eight-H100 ceilings of 96 and 191 are 2.4 to 4.7 times below the reported 450. Newer specifications lift the ceiling with bandwidth, by 1.4 times for the H200 and 2.4 times for the MI355X, to 274 and 457 at eight GPUs; their availability dates were not established. A ceiling bounds a GPU's speed from above, so 450 over a ceiling is a lower bound on the advantage over a real GPU without speculative decoding: at least 1.6 times against eight H200, and none that can be shown against eight MI355X (0.98). No measured GPU speed for this model at batch 1 was read. AMD's table lists the NVIDIA B200 at 7.7 TB/s ([651, AMD, n.d.](29_references.md#source-651)), a competitor's statement; no NVIDIA datasheet was obtained. The 330 to 1,300 times by which 450 falls below the wafer ceilings is a gap between a report and a specification, not an advantage.

Second, SambaNova, a tiered design. At 16 sockets and 1.8 to 2 TB/s each, the ceiling for the 810 GB of Llama 3.1 405B is 35.6 to 39.5 tokens per second. The Hot Chips slide reports 114 for Llama 3.1 405B at BF16 on 16 SN40L chips ([632, Prabhakar, 2024](29_references.md#source-632)), the release of September 2024 reports 132 ([633, SambaNova Systems, 2024](29_references.md#source-633)), and the peer-reviewed paper reports 129 per user and states that speculative decoding is employed on the 70B and 405B models ([656, Prabhakar et al., 2024](29_references.md#source-656)), Table IV. The 16 sockets hold about 8.7 GB of SRAM and 1,100 GB of HBM, so the 810 GB sit in HBM (the book's inference). Figures 2.9 to 3.7 times above the non-speculative bound are what speculative decoding permits; they are not evidence about SRAM.

Third, NVIDIA. NVIDIA describes Gemma 4 31B as a 31-billion-parameter dense model; its precision is not stated. At 8 bits (31 GB, an assumption) the ceiling at the tray table's 38.4 PB/s would be about 1.2 million tokens per second, over 300 times the reported 3,431. Because NVIDIA places only the feed-forward and expert layers on LPX, this is an upper bound. The gap between report and ceiling is not specific to the wafer; the source gives no cause.

### Batch, cost per token and ecosystem

Where the family does not win is partly a matter of batch. With weights at one byte, a batch of B streams does about 2B operations per byte of weights read. The H100 page gives 3,958 TOPS at INT8 with sparsity and 3.35 TB/s ([677, NVIDIA, n.d.](29_references.md#source-677)), about 1,180 operations per byte, or about 590 if dense is half (the usual convention, not stated there); decode on that part stays under the bandwidth slope up to a batch of about 300 to 600, before KV-cache traffic. The WSE-3 specification gives 125 PFLOPS (FP16, sparse) at 21 PB/s ([601, Cerebras Systems, n.d.](29_references.md#source-601)), about 6 operations per byte, so on those figures, whose precisions differ, it reaches the compute limit at a batch of a few (book's arithmetic, E5). Bandwidth is worth most at small batch; at high batch the comparison is throughput per accelerator and per euro, and no source gave either for the family. Software ecosystems were not examined. The T1 verdict is therefore by argument.

### Open question: what limits the reported speeds on the wafer?

The 450 tokens per second of August 2024 is the only Cerebras speed read for a dense model and is 27 months old; the 2026 speed of Proposition 3 is for a different model. The sources cannot separate two readings of why it sits 330 to 1,300 times below the wafer ceilings.

The first is a physical limit. The SemiAnalysis report states that Cerebras "shards Llama3 70B across 4x WSE-3" by pipeline parallelism that "slices the model layer-wise across wafers and only transfers activations between stages", and argues that each wafer hop adds fixed latency per output token and that N stages need N microbatches in flight, each with its own KV cache in the same 44 GB (E5) ([609, Xie et al., 2026](29_references.md#source-609)). Two premises are not established: that the hosted service keeps the 70B weights in SRAM across four wafers (a May 2026 analyst statement against a vendor speed of August 2024), and that 450 is what one stream receives at the service's limit.

The second is an operating choice: a provider serving many concurrent streams per wafer shows per-stream speeds far below a batch-1 ceiling by design. The Cerebras source does not state concurrency.

Neither reading can be excluded. On either, the off-chip ceiling does not set the per-stream speeds; that does not show that another layer binds, since under batching per-stream speed says nothing about how fully aggregate on-chip bandwidth is used. For T0 the finding is open.

## Proposition 2: the cost is memory capacity

SRAM is dense in bandwidth and thin in bytes. The SemiAnalysis report states that one WSE-3 holds 44 GB of SRAM and that a 288 GB GPU or TPU package holds about 6.5 times as much (E5) ([609, Xie et al., 2026](29_references.md#source-609)). Whether this narrows is unsettled. The analyst infers that SRAM scaling beyond 5 nm has stalled. IEEE Spectrum reports that scaling has slowed but "it's been particularly difficult to shrink SRAM", gives one density, 38.1 Mb/mm², for the densest SRAM block of TSMC N2 and Intel 18A, gains of up to 23 per cent (Intel) and 12 per cent (TSMC), and a Synopsys match of the density on the previous transistor generation at less than half the speed (E5) ([660, Moore, 2025](29_references.md#source-660)). It gives no baseline and the papers were not opened, so the chapter does not extrapolate.

### Worked example: chips and wafers needed to hold a 70B-class model

Count the units of each design that hold a stated model's weights in the memory where the design keeps them. Inputs: 70 billion parameters (assumption: a 70B-class dense model); 1 byte per weight at 8 bits, giving 70 GB, and 2 bytes at 16 bits, giving 140 GB (decimal); weights only, so every count is a minimum. Units are weight bytes divided by memory per unit, rounded up (220 MiB is 230.7 MB; 64 GiB is 68.7 GB). Counts are derived (E5) from E2 to E4 inputs. Table 6.2 separates designs whose documents place the weights in on-chip SRAM from tiered designs whose weights sit in a larger tier.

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

Four readings follow. The 16-bit wafer count of 4 matches the analyst's statement for Llama 3 70B (a consistency check, since the analyst excludes the KV cache). At 405 billion parameters and 16 bits the arithmetic gives 810 GB and at least 19 wafers (18.4); no vendor figure was found. The 8-bit counts are half the 16-bit counts (quality at 8 bits: Chapter 10). The LP30 counts are upper bounds: NVIDIA places only the feed-forward and expert layers on the LPX, the fraction of parameters that covers is not stated, and the tray lists DRAM reachable through fabric expansion logic beside the SRAM ([624, NVIDIA, 2026](29_references.md#source-624)). Four CS-3 systems at 27 kW make 108 kW, and a rack rated at 55 kW for two systems means two racks ([601, Cerebras Systems, n.d.](29_references.md#source-601)); these are rated maxima, so joules per token cannot be stated.

The artefact below keeps the assumptions and the derived ceilings in one place, so that a buyer can change the model size, precision or target and re-run the screening. It is illustrative.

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
    # weights spread over the 256 chips; NVIDIA places attention on GPUs, so this is an upper bound.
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
    - "If the model grows or precision doubles, recompute units; if units exceed one rack, ask what the fabric limits."
  grade: E5
  review_point: "at the next generation of any candidate, or when a result is published under a stated method"
```

The ceilings assume a single stream and a perfectly parallel read. They reject candidates at a stated unit count and do not rank the survivors: adding GPUs beyond the memory-capacity minimum raises the ceiling (Table 6.1). Appendix A has a script that recomputes the table.

## Proposition 3: independent evidence is thin

What an outsider can check falls in five groups.

**Provider-level benchmarks (E1).** Artificial Analysis measures API endpoints every 6 hours, under concurrent load, from a Google Cloud region in the United States, averaging run medians over 5 days, on workloads of about 1,000, 10,000 and 100,000 input tokens and a multi-turn agentic case ([681, Artificial Analysis, 2026](29_references.md#source-681)). Its output speed counts output tokens, reasoning tokens included, received per second over a request's full duration: an end-to-end rate, not decode-only, since time to first token, queueing and the network path sit inside it. A decode-only metric is not on the page. The page does not say which hardware a provider uses, so the attribution to Cerebras, Groq and SambaNova hardware is the vendors' (E4).

On the page for gpt-oss-120b (high), read on 4 December 2026, 14 providers are listed ([682, Artificial Analysis, 2026](29_references.md#source-682)). Its charts are images; the output speed of Table 6.3 is the headline value in the data embedded in the page, which the methodology page defines as the equal-weight average of a provider's workloads over the past 5 days. It is not the plain mean of the four workload values on the page (SambaNova 374 against a mean of 418), and the page does not say why. For all 14 providers speed multiplied by time per task is 73,460 tokens (book's arithmetic, E5): time per task is a fixed token count divided by speed, the same measurement restated and no second evidence. The E1 grade is for the provider-level speed. The model is a mixture-of-experts model with 116.8 billion total and 5.1 billion active parameters, whose expert weights OpenAI quantises to 4.25 bits so that it fits one 80 GB GPU ([645, OpenAI, 2025](29_references.md#source-645)). Tables 6.1 and 6.2 do not describe it and the dense bound does not apply; at 4.25 bits it would need about 62 GB, 2 wafers or about 125 LP30 chips by the method of Table 6.2 (book's arithmetic).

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

Three readings follow, with ratios from the unrounded page data. First, Cerebras's output speed is 3.7 times Groq's and SambaNova's, 4.8 times Azure's and 38 times DeepInfra's; a time per task shorter by the same ratios is the same finding. Its price per task is the highest of the 14 (0.76 dollars against 0.0727 at CoreWeave, about 10 times), and the three fastest providers are the three most expensive; a price is not the provider's cost (T2).

Second, the snapshot separates one provider and not a family. Groq's 374 tokens per second is 1.3 times Azure's 290, 1.6 times Baseten's 229 and 10 times DeepInfra's 37; the page does not state the hardware of these three. Groq is the one other provider whose first-generation design is documented as SRAM-resident, though the sources do not document that it serves this model from SRAM. SambaNova matches Groq at 374, but its tiered design holds the 405B weights in HBM (Proposition 1) and the hardware it serves this model on is not documented. The snapshot therefore holds one or no SRAM-resident comparator, depending on what Groq and SambaNova serve it on. At 100,000 input tokens Cerebras falls to 618, 2.6 times Groq's 241.

Third, provider, serving stack, quantisation, speculative decoding and network path cannot be separated from architecture. The page's accuracy index puts Cerebras at 91.8 and Groq at 90.3 per cent of its reference endpoint, flags both as below it and attributes lower scores to quantisation, sampling defaults or other endpoint configuration; two others score lower still (Google Vertex 78.2, Together 81.1) and most score 96.6 to 104. The decode-isolating metric was not read. The snapshot is consistent with the architecture raising output speed for one provider; it does not show cause.

**Audited benchmarks (E1).** MLPerf Inference had 27 submitting organisations in v5.1 (9 September 2025) ([683, MLCommons, 2025](29_references.md#source-683)), 24 in v6.0 (1 April 2026) ([684, MLCommons, 2026](29_references.md#source-684)) and 30 in v6.1 (16 September 2026) ([685, MLCommons, 2026](29_references.md#source-685)); v5.1 and v6.1 each include one individual submitter. None of the three press lists names Cerebras, Groq, SambaNova, Tenstorrent, d-Matrix or any other submitter I could identify as a vendor of wafer-scale, SRAM-first or FPGA inference; AMD and Intel appear on all three, with GPU and CPU systems. The check covered the press lists only, not the results tables, the Open division or the Edge, Mobile and Tiny suites, and no source says why a vendor does not submit.

**Peer-reviewed measurements (E2).** WaferLLM (above), and vendor-authored papers on Groq's chips ([622, Abts et al., 2022](29_references.md#source-622)), ([623, Abts et al., 2020](29_references.md#source-623)) and SambaNova's SN40L ([656, Prabhakar et al., 2024](29_references.md#source-656)), which are not independent.

**Press tests (E5).** The Register reviewed Tenstorrent's QuietBox in November 2025: on one P150 card Llama 3.1 8B reached about half of theoretical batch-1 decode performance, and Llama 3.3 70B about 41 per cent on four cards, with a software stack the reviewer called unpolished ([646, The Register, 2025](29_references.md#source-646)). One reviewer, one date, no repeatable script. Vendor claims whose baselines are not named, such as "up to 30 times faster inference than GPU systems" for the CS-4 ([612, Cerebras Systems, 2026](29_references.md#source-612)) and "5X faster" for the SN50 ([634, SambaNova Systems, 2026](29_references.md#source-634)), are E4 and are not repeated as results.

## The dated record

Table 6.4 lists the products of the family with the figure, the grade, the source and what limits the figure. Only some rows document availability; the others are marked as announced or give the earliest documented date. Forward statements are labelled *expected* with the company as basis.

| Product | Year (available, or status) | Figure | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Graphcore Colossus MK2 (GC200) | 2020 announced; shipments planned from Q4 2020 | 900 MB SRAM, 1,472 cores | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) | Shipped volume not verified |
| Groq first-generation chip | 2024 (GroqCloud, earliest documented, February); papers of 2020 and 2022 | 220 MiB SRAM per chip; design maximum 10,440 chips | E2 | ([622, Abts et al., 2022](29_references.md#source-622)), ([629, Groq, 2024](29_references.md#source-629)) | Authors from Groq; maximum is a design, not a deployment; the papers were read at abstract level only |
| Cerebras CS-3 (WSE-3) | 2024 (vendor: shipping from 12 March to select customers) | 44 GB SRAM, 21 PB/s, 125 PFLOPS FP16 sparse peak, 27 kW max per system | E3 | ([601, Cerebras Systems, n.d.](29_references.md#source-601)), ([604, Cerebras Systems, 2024](29_references.md#source-604)) | Peak with sparsity; shipping is the vendor's statement |
| Cerebras Inference, Llama 3.1 70B, 16-bit | 2024 (service opened 27 August) | 450 output tokens/s | E4 | ([605, Cerebras Systems, 2024](29_references.md#source-605)) | August 2024; vendor settings; no batch or concurrency; "per user" not stated |
| Cerebras on gpt-oss-120b (high) | Snapshot read 2026-12-04 | 1,399 output tokens/s, 3.7 to 38 times the speeds of 13 other providers | E1 | ([682, Artificial Analysis, 2026](29_references.md#source-682)), ([681, Artificial Analysis, 2026](29_references.md#source-681)) | One mixture-of-experts model; provider level; end-to-end speed; hardware not stated by the benchmarker |
| SambaNova SN40L | 2024 (SambaNova Cloud opened 10 September) | 520 MiB SRAM, 64 GiB HBM, 1.5 TiB DDR; 638 BF16 TFLOPS peak; 405B at 114 tokens/s (slide), 129 per user (paper) on 16 chips | E2 (paper), E4 (speed) | ([656, Prabhakar et al., 2024](29_references.md#source-656)), ([632, Prabhakar, 2024](29_references.md#source-632)), ([633, SambaNova Systems, 2024](29_references.md#source-633)) | Vendor-run; 405B weights in HBM; speculative decoding employed per the paper, so above the non-speculative bound; HBM bandwidth 1.8 TB/s in the paper's table, about 2 TB/s in its text |
| NVIDIA Groq 3 LPX | Announced "in full production" 2026-08-24 | 500 MB SRAM, 150 TB/s per LP30 chip; rack of 256 chips, 128 GB; 3,431 tokens/s on Gemma 4 31B at 100K context | E3 (spec), E4 (speed) | ([624, NVIDIA, 2026](29_references.md#source-624)), ([625, Weidman et al., 2026](29_references.md#source-625)), ([626, NVIDIA, 2026](29_references.md#source-626)) | Only feed-forward and expert layers sit on LPX; rack table 315 PFLOPS against 16 trays of 19.2 (307), and 40 PB/s against 16 x 2.4 PB/s (38.4); customer service not shown |
| SambaNova SN50 | Announced 2026-02-24; shipping "later this year" is *expected* on SambaNova's statement, not confirmed in the sources opened | "5X faster", "3X lower total cost of ownership" (vendor) | E4 | ([634, SambaNova Systems, 2026](29_references.md#source-634)) | Baselines named only as "competitive chips" and "GPUs"; not shown as shipped |
| Cerebras CS-4 | Announced 2026-08-18; the blog said first shipments "this quarter" (Q3); the release of 2026-11-12 says CS-4 "will soon be in full production" and states no shipment | Up to 10 times throughput per watt of CS-3 (vendor) | E4 | ([612, Cerebras Systems, 2026](29_references.md#source-612)), ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) | No wattage or SRAM stated; shipment not confirmed in the sources opened |
| Tenstorrent Blackhole p150a | On sale 2026-12-04 | 32 GB GDDR6, 664 TFLOPS BLOCKFP8 peak, 300 W, USD 1,399 list | E3 | ([641, Tenstorrent, 2026](29_references.md#source-641)), ([642, Tenstorrent, 2026](29_references.md#source-642)) | Shop list price at one date; a press test on four cards reached 41 per cent of theoretical bandwidth performance (E5) ([646, The Register, 2025](29_references.md#source-646)) |
| d-Matrix Corsair | Sampling from 2024; broad availability planned for Q2 2025; "full production" announced 2026-06-09 | 2,400 TFLOPS 8-bit peak; 2 GB performance memory, up to 256 GB capacity memory | E3, E4 | ([647, d-Matrix, 2024](29_references.md#source-647)), ([648, d-Matrix, 2026](29_references.md#source-648)), ([603, Bartlett et al., 2026](29_references.md#source-603)) | General availability not established; planned date missed. The release cites a Gimlet Labs study of 11 March 2026, which does not state its authors' affiliations and mixes measured and modelled data (8K input, 1K output tokens): the draft step of speculative decoding runs on Corsair beside GPUs; request time of 25 s falls by "more than 5X" with GPU-only speculative decoding and "another 2.6X" with Corsair; no final time is stated, and 25 / 5 / 2.6 is 1.9 s or less (book's arithmetic) (E4, as cited by the vendor) |

*Table 6.4: Dated record of SRAM-centric, wafer-scale and dataflow products (as of 2026-12-04). The links in the source column are to the bibliography entries listed under Sources.*

## Proposition 4: the commercial record points both ways, with hybrids prominent

Table 6.5 sets out what buyers and investors did, which is not evidence that a design is sound; products are in Table 6.4.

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

Four observations follow, each limited by its source.

**Cerebras reports contracted demand, not delivered service.** The company reports remaining performance obligations of USD 26.1 billion (its contracted backlog) and 700 gross megawatts of installed power secured for delivery by the end of 2027 (*expected*, on the results release), with contracts for hosting in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)). Its filing for the quarter ended 30 September 2026 reports USD 72.4 million of revenue from OpenAI in the quarter, net of warrant amortisation, and 750 MW that OpenAI is contractually committed to purchase (E4, a filing about itself) ([615, Cerebras Systems Inc, 2026](29_references.md#source-615)); the filings do not say how much has been delivered, and at 27 kW per system 750 MW is at most about 27,800 systems before cooling and conversion losses (book's arithmetic). OpenAI's page on a research-preview model served on Cerebras hardware notes limited access and queuing while service capacity ramps ([618, OpenAI, 2026](29_references.md#source-618)).

**The incumbent licensed the SRAM design and kept HBM beside it.** On Groq's wording the transaction is a licence plus hiring, not a purchase of the company ([621, Groq, 2025](29_references.md#source-621)); Groq's release of August 2026 speaks of the prior company having "exited to NVIDIA for $17 billion" ([627, Groq, 2026](29_references.md#source-627)). The wordings differ in kind and no primary NVIDIA statement was opened. The product pairs the SRAM chip with HBM-based GPUs ([624, NVIDIA, 2026](29_references.md#source-624)). Groq's chief executive wrote on 2 December 2026 that the company, with about 54 MW of live installed power by its own count, will expand with LPX and Vera Rubin systems in 2027 (*expected*, on the letter) ([628, Gupta, 2026](29_references.md#source-628)).

**The independent companies have raised capital, and the record reads two ways.** One reading is dependence: Graphcore, after a reported going-concern warning, became a SoftBank subsidiary and announced up to GBP 1 billion over ten years for a Bengaluru campus, naming no product ([639, Graphcore, 2025](29_references.md#source-639)); SambaNova's acquisition by Intel was reported, not confirmed, and had not happened by its Series F. The other is confidence: valuations of USD 11 billion (SambaNova) and USD 6.2 billion (Tenstorrent) and a USD 1 billion raise by Groq. Every independent company in Table 6.5 has raised capital; the chapter holds no baseline of other chip companies against which to read that.

Read together, the record shows capital and demand flowing to the family, an SRAM design licensed by a GPU vendor, and tiers in the newer products (LPX beside GPUs, the SN40L's three tiers), while Cerebras's deployment is documented as SRAM-resident only by an analyst and Groq's first chip is SRAM-only. It does not show that SRAM-only is unsound, since a licence can be taken because a design is valuable; its weight against SRAM-only as the end state rests on Proposition 2.

## Proposition 5: FPGAs show low batch-1 latency in niches; the LLM case is open

A field-programmable gate array is reconfigurable logic: the arithmetic and memory paths are wired to fit one model and can be changed after delivery. This gives low, predictable latency at batch 1 and freedom of numerical format, and gives up clock rate, area efficiency and, in current devices, memory bandwidth per card. The literature was not searched systematically, and multi-FPGA text-generation systems and commercial FPGA inference services were not examined.

**What the peer-reviewed evidence shows.** Microsoft's Brainwave NPU on a Stratix 10 FPGA reported more than an order of magnitude lower latency than a Titan Xp GPU on large recurrent networks at batch 1, the largest GRU at 74.8 per cent of peak against 3.3 ([661, Fowers et al., 2018](29_references.md#source-661)): E2, by the vendor, on pre-production silicon, on RNN layers and not transformers, with unequal precision. FlightLLM (2024) is the LLM-decode study this chapter uses: on an Alveo U280 it reports 6.7, 4.6, 6.0 and 4.2 times the tokens per joule of V100S-naive, A100-naive, V100S-optimised and A100-optimised for OPT-6.7B at batch 1 (E2) ([675, Zeng et al., 2024](29_references.md#source-675)). The FPGA ran a compressed model with 3.5-bit average weights, the power boundaries differ, the GPUs are of 2020 and earlier, and the advantage shrinks as batch grows. A preprint reports 727 tokens per second at 46 W for a ternary 2.7B model (E4) ([676, Yin et al., 2025](29_references.md#source-676)); its baseline model differs, so it is not a like-for-like energy per token.

**What the specifications say.** The book's arithmetic from vendor specifications (E5) puts the gap in bandwidth per card. In the 75 W group the discontinued Alveo V70 has 76.8 GB/s of external memory bandwidth against 300 GB/s for the NVIDIA L4, a ratio of 3.9, at a peak of 404 against 485 INT8 TOPS, a ratio of 1.2, both with sparsity ([664, AMD, n.d.](29_references.md#source-664)), ([678, NVIDIA, n.d.](29_references.md#source-678)). In the HBM group the Alveo V80 has 820 GB/s against 3,350 GB/s for the H100 SXM, a ratio of 4.1, at 190 W against 700 W ([665, AMD, n.d.](29_references.md#source-665)), ([677, NVIDIA, n.d.](29_references.md#source-677)); per watt the two are close, 4.3 against 4.8 GB/s per watt. For bandwidth-bound decode at rated power that suggests near parity in energy per token, so the claim that FPGAs lose holds per card and not per watt, and no verified list price was found to express it in euros.

**The case for the FPGA, and the answer.** A buyer can scale cards, and near parity per watt makes energy per token competitive. But matching one H100's bandwidth needs about four V80 cards and the fabric between them, that no measured LLM result on the V80 was found (its page gives no AI figure), and that the two LLM results opened compare compressed models with GPUs of 2020 and earlier or with a different model. The case is open, not refuted.

**Where FPGAs are the right part.** Latency in nanoseconds is a different market: hls4ml networks for particle-physics triggers reach latencies on the scale of 100 ns ([673, Duarte et al., 2018](29_references.md#source-673)), a CMS anomaly-detection model was tested in the Run 3 Global Trigger test crate against a 50 ns budget ([679, Gandrakota, 2024](29_references.md#source-679)), and FPGA designs for MLPerf Tiny tasks reached 20 microseconds and 30 microjoules per inference ([674, Borras et al., 2022](29_references.md#source-674)). These niches are not the market of Chapter 14.

**The toolchain and the vendor record.** No quantitative source on development effort was found; AMD's Vitis AI 6.1 documentation says its NPU "replaces the deprecated" earlier DPU architecture ([667, AMD, n.d.](29_references.md#source-667)). AMD's notice XCN26004 set last-time-buy at 30 October 2026, which has passed, and last deliveries on 2 April 2027 (*expected*, on the notice) ([663, AMD, 2026](29_references.md#source-663)); Microsoft recommends GPU families in place of its retiring FPGA virtual machines and gives no reason ([662, Microsoft, 2026](29_references.md#source-662)). The Altera sale (Table 6.5) concerns the ownership of a maker, not demand. These facts fit buyers and vendors favouring GPUs for data-centre inference, and equally product-line consolidation, supply decisions or a move to other FPGA families; the sources give no reason.

## Proposition 6: Europe in this family

**IT4LIA at Cineca (Italy).** On 22 April 2026 EuroHPC JU signed a procurement contract, within a co-funded total budget of EUR 290 million, with E4 Computer Engineering and Dell for an AI Factory system: an NVIDIA GB200 NVL4 system and a European inference partition with SiPearl CPUs and Axelera AI accelerators; EuroHPC funds 50 per cent (E4, the programme's own release) ([695, EuroHPC JU, 2026](29_references.md#source-695)). It procures a non-GPU European accelerator in a minority role beside a GPU system, not a wafer-scale or SRAM-dataflow one; the release gives no accelerator count, and a signature is not delivery.

**EPCC and LRZ.** The University of Edinburgh's EPCC runs four Cerebras CS-3 systems, in service from 8 April 2025, which it offers as a regional AI service for academia, public-sector bodies and companies and which the vendor says runs Cerebras Inference ([696, Cerebras Systems, 2025](29_references.md#source-696)); the United Kingdom is in Europe but not in the Union (E4). The Leibniz Supercomputing Centre in Garching, Germany, made a CS-2 available to researchers on 15 December 2022 by case-by-case assessment (E4) ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697)); its present status was not verified. Neither is stated to be a production service for a named public authority.

**Hosting in Europe.** Groq announced in July 2025 a footprint in Helsinki hosted by Equinix, without stating its size (E4) ([698, Groq, 2025](29_references.md#source-698)). Cerebras announced in March 2025 an unnamed European site for the fourth quarter of 2025 ([619, Cerebras Systems, 2025](29_references.md#source-619)) and signed contracts in November 2026 for hosting in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)); whether those operate was not verified, nor was SambaNova's European hosting. These items concern where a service runs and who controls it (T5), not chip architecture.

**European silicon.** The European supplier of an SRAM-first accelerator in the evidence is Graphcore, now a subsidiary of SoftBank, whose present product status is not stated in the sources opened. In the Union, DARE (Digital Autonomy with RISC-V in Europe) runs from 1 March 2025 to 28 February 2030 with a budget of EUR 240 million, is coordinated by the Barcelona Supercomputing Centre with 38 partners from 13 countries, and develops three chiplets, among them an AI processing unit for inference (E4) ([691, EuroHPC JU, 2025](29_references.md#source-691)). Axelera AI announced up to EUR 61.6 million under DARE for its Titania chiplet ([692, Axelera AI, 2025](29_references.md#source-692)) and in November 2026 described a digital in-memory design (Chapter 8's kind) with production start in Q3 2027 (*expected*, on the company's statement) ([693, Axelera AI, 2026](29_references.md#source-693)).

The search covered EuroHPC, the AI Factory procurements opened, DARE and vendor announcements, not Jülich, BSC, CSC, Swedish centres or Openchip. Within that scope Europe hosts and funds, Graphcore is the one European SRAM-first design found, and no European wafer-scale accelerator was found. For dependency (Chapter 20): a buyer buys this family from non-European suppliers, and the sovereignty question is where the service runs, who operates it and what the exit is.

## The counter-position at its best, and what this book concludes

The strongest case that SRAM-centric designs are the end state for decode, as the book constructs it: decode is where reasoning and agentic tokens are spent, so per-user speed sets how long a task takes; the memory wall has widened for 20 years ([659, Gholami et al., 2024](29_references.md#source-659)); and SRAM removes it at its source. One independent snapshot shows the Cerebras-served model at 3.7 to 38 times the output speed of 13 others ([682, Artificial Analysis, 2026](29_references.md#source-682)). Cerebras reports a USD 26.1 billion backlog and a 750 MW agreement with OpenAI ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)), ([617, Cerebras Systems, 2026](29_references.md#source-617)), and NVIDIA has licensed Groq's inference technology and built a product from it ([621, Groq, 2025](29_references.md#source-621)), ([626, NVIDIA, 2026](29_references.md#source-626)). Memory capacity, it continues, is met by adding chips.

The case is strong on speed and weaker as a statement about an end state, for three reasons. First, memory capacity is the vendors' own stated limit ([602, Lie, n.d.](29_references.md#source-602)), ([624, NVIDIA, 2026](29_references.md#source-624)), and the KV cache is what makes adding chips costly. Llama 3.1 70B has 80 layers, 64 attention heads at model dimension 8,192 (head dimension 128) and 8 key-value heads ([606, Llama Team, 2024](29_references.md#source-606)). A 16-bit cache (an assumption) holds 2 x 80 x 8 x 128 x 2 bytes, 0.33 MB per token, so 33 GB for one user at 100,000 tokens: three-quarters of a 44 GB wafer, or 66 LP30 chips. Four wafers hold the 140 GB of weights and 36 GB more, one such user. For gpt-oss-120b, with 8 key-value heads of dimension 64 and a 128-token window on alternate layers ([645, OpenAI, 2025](29_references.md#source-645)), the arithmetic gives about 3.7 GB per user if half of the 36 layers are dense. Adding chips does meet the need, at a rate that depends on the model, and no price was found to set against it (book's arithmetic, E5). Second, Table 6.3 shows speed bought at a higher price per task, so the choice depends on what a second of latency is worth. Third, the one independent measurement separates one provider and not the family, and the commercial evidence points both ways (Proposition 4). Whether SRAM capacity will grow enough is unsettled (Proposition 2).

What the evidence supports today is that SRAM is the fast tier of decode for latency-sensitive work in two documented products: the LPX sits beside HBM-based GPUs, and the SN40L has SRAM, HBM and DDR tiers. That the end state is a hierarchy, with the proportion of SRAM set by the latency target and the model, is *expected*, on the basis of those two pairings and the vendors' own statements of the capacity limit. Blackhole and Corsair are not shown to have an SRAM tier in the sources opened, so they are not part of that basis. The expectation would be wrong if SRAM capacity grew faster than models, which is unsettled.

### Across the usage modes

The demand side of this family is the series' usage modes (*AI Governance*, Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)). The right-hand column is the book's reading, not a finding of a source.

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

**Nordvik Region** has no data centre of its own, and its citizen-facing and case-handling assistants are W2 Prefill and W3 Decode at interactive latency. Its hardware demand profile HWD-NR-0601 sets the 70B-class model of the worked example as the stretch case and carries this chapter's screening section, with a target of 20 tokens per second per user at the 95th percentile (an assumption). The screening rejects nothing on speed: the ceilings of the H100 (47.9), the FPGA cards (35.1) and the MI355X (114.3) are 2.4, 1.8 and 5.7 times the target, a thin margin for upper bounds, and the SRAM ceilings are more than four orders of magnitude above it. The decisive constraints are residency rules for health and social-care records and public procurement. Within the Union, hosting in the evidence is only announced or signed (Helsinki, Finland); Norway is in the European Economic Area but not the Union, and EPCC's CS-3 systems are in service in the United Kingdom, outside both, so for records under residency rules where the data may go comes before speed. Nordvik keeps the family as a candidate for latency-critical work only, with a review point at the next MLPerf Inference round whose press list includes a vendor of the family (none did in three rounds).

**Hansa Mutual** runs agents and assistants for claims and underwriting at volume in a commercial cloud inside the Union (W2 and W3), and a fixed-size inference estate in German colocation. Its hardware demand profile HWD-HM-0601 takes time per task, not tokens per second, as the metric for agentic claims workloads, with targets to be set by the claims function at stated model, precision and concurrency. Table 6.2 shows what a wafer-scale or SRAM-rack design would demand of the colocation estate per 70B-class replica before a KV cache: two to four wafers at 54 to 108 kW rated (2 to 4 systems at 27 kW), or up to one or two racks of 256 LP30 chips (fewer in the product as sold, since attention sits on GPUs; LPX rack power was not found, so the comparison is illustrative). On those inputs the family is not a candidate for the fixed estate. It could be one for a latency tier bought as a service, but no operating in-Union service of the family was found, so that candidacy is conditional on one. The price per task of Table 6.3 is for an Intelligence Index task, not a claim handled, so it is no comparator for cost per claim. The decision would be an AI Decision Record in Hansa's reserved range, with this book's exit condition: no workload may depend on a single hosted provider without a second route.

## Summary

This chapter tested T1 and T0 on designs that keep weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic. On **L2 Memory** the evidence is consistent with SRAM-centric and wafer-scale designs lifting the off-chip bandwidth ceiling of **W3 Decode** at small batch: a peer-reviewed system reports 10 to 20 times speedups over A100 clusters (E2), vendors report hundreds to thousands of tokens per second (E4), and one independent snapshot shows a Cerebras-served model at 1,399 output tokens per second, 3.7 to 38 times the speed of 13 others, at the highest price per task (E1). The vendor-reported 450 tokens per second of August 2024 is 2.4 to 4.7 times the four- to eight-H100 ceilings, at least 1.6 times the ceiling of eight H200 and no more than level with that of eight MI355X; as ceilings bound real GPU speeds from above, these are lower bounds on the advantage, and no measured GPU speed was read. Groq is 1.3 to 10 times faster than the 11 providers other than Cerebras and SambaNova, whose hardware the page does not state. Cerebras and Groq score 91.8 and 90.3 per cent on the page's accuracy index, flagged below its reference. The snapshot measures providers, not architectures, and its speed is end-to-end.

The cost is memory capacity: for the weights of a 70-billion-parameter model, 2 to 4 wafers, up to 140 to 280 LP30 chips (fewer if attention stays on GPUs) or 300 to 600 first-generation Groq chips, and for a dense 70B model at 100,000 tokens of context the KV cache adds about three-quarters of a wafer per user; no system price or cost per token was found. Independent evidence is thin: no dedicated vendor is on the press lists of three MLPerf rounds. The commercial record points both ways: large contracted demand and a licence to NVIDIA, against capital raised by every independent company. FPGAs show low batch-1 latency in niches and trail per card on bandwidth, with near parity per watt. Europe hosts, buys and funds; Graphcore is the European SRAM-first design found, its status unknown.

For T1 the support is by argument, not observation: by the roofline the bandwidth advantage matters at small batch and gives way to compute at high batch, but no source states batch for any SRAM result or a cost per token at high batch, and the test, a batch sweep for one model on one system, is missing. For T0 the finding is open on this evidence, with the off-chip bandwidth ceiling moved by specification: reported per-stream speeds are far below it, which shows that it does not set them, not which layer, if any, binds the system. That the end state is a hierarchy is *expected*, on the pairing of SRAM with larger tiers in the LPX and the SN40L. Other *expected* developments, each on a company's statement, are LPX expansion for Groq's customers in 2027 and the Titania production start in Q3 2027; SN50 and CS-4 shipments are not confirmed. The *observable* test is a published, audited result from a vendor of the family. Chapter 7 turns to CPUs, NPUs and the edge, where memory fit decides what runs on a device and energy is reported at a stated boundary.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Cerebras Systems (n.d.).** *CS-3 and WSE-3 datasheet.* ([601, Cerebras Systems, n.d.](29_references.md#source-601))
3. **Lie, S. (n.d.).** *The Cerebras Wafer-Scale Architecture for Deep Learning.* Cerebras Systems. ([602, Lie, n.d.](29_references.md#source-602))
4. **Bartlett, J. et al. (2026).** *Low-Latency Inference with Speculative Decoding on d-Matrix Corsair and GPU.* Gimlet Labs. ([603, Bartlett et al., 2026](29_references.md#source-603))
5. **Cerebras Systems (2024).** *Cerebras CS-3.* ([604, Cerebras Systems, 2024](29_references.md#source-604))
6. **Cerebras Systems (2024).** *Cerebras Launches the World's Fastest AI Inference.* ([605, Cerebras Systems, 2024](29_references.md#source-605))
7. **Xie, M. et al. (2026).** *Cerebras: Faster Tokens Please.* SemiAnalysis. ([609, Xie et al., 2026](29_references.md#source-609))
8. **He, C. et al. (2025).** *WaferLLM: Large Language Model Inference at Wafer Scale.* OSDI 25. ([610, He et al., 2025](29_references.md#source-610))
9. **Cerebras Systems (2026).** *Introducing Cerebras CS-4.* ([612, Cerebras Systems, 2026](29_references.md#source-612))
10. **Cerebras Systems (2026).** *Cerebras Systems Announces Pricing of Initial Public Offering.* ([613, Cerebras Systems, 2026](29_references.md#source-613))
11. **CNBC (2026).** *AI chipmaker Cerebras files to go public after scrapping IPO plans last year.* ([614, CNBC, 2026](29_references.md#source-614))
12. **Cerebras Systems Inc. (2026).** *Form 10-Q for the quarterly period ended 30 September 2026.* SEC. ([615, Cerebras Systems Inc, 2026](29_references.md#source-615))
13. **Cerebras Systems Inc. (2026).** *Third quarter 2026 results.* SEC exhibit. ([616, Cerebras Systems Inc, 2026](29_references.md#source-616))
14. **Cerebras Systems (2026).** *OpenAI partners with Cerebras.* ([617, Cerebras Systems, 2026](29_references.md#source-617))
15. **OpenAI (2026).** *Introducing GPT-5.3-Codex-Spark.* ([618, OpenAI, 2026](29_references.md#source-618))
16. **Cerebras Systems (2025).** *Cerebras Announces Six New AI Datacenters.* ([619, Cerebras Systems, 2025](29_references.md#source-619))
17. **Groq (2025).** *Groq and Nvidia enter non-exclusive inference technology licensing agreement.* ([621, Groq, 2025](29_references.md#source-621))
18. **Abts, D. et al. (2022).** *A software-defined tensor streaming multiprocessor for large-scale machine learning.* ISCA 2022. ([622, Abts et al., 2022](29_references.md#source-622))
19. **Abts, D. et al. (2020).** *Think Fast: A Tensor Streaming Processor (TSP).* ISCA 2020. ([623, Abts et al., 2020](29_references.md#source-623))
20. **NVIDIA (2026).** *Inside NVIDIA Groq 3 LPX.* ([624, NVIDIA, 2026](29_references.md#source-624))
21. **Weidman, S. et al. (2026).** *How NVIDIA Groq 3 LPX Unlocks Ultrafast Interactivity at Long Context.* ([625, Weidman et al., 2026](29_references.md#source-625))
22. **NVIDIA (2026).** *NVIDIA Groq 3 LPX Now in Full Production.* ([626, NVIDIA, 2026](29_references.md#source-626))
23. **Groq (2026).** *Groq raises $1 billion.* ([627, Groq, 2026](29_references.md#source-627))
24. **Gupta, S. (2026).** *Letter from the CEO.* Groq. ([628, Gupta, 2026](29_references.md#source-628))
25. **Groq (2024).** *Groq LPU tops latency and throughput in benchmark.* ([629, Groq, 2024](29_references.md#source-629))
26. **Prabhakar, R. (2024).** *SN40L: SambaNova's New Language-Optimized RDU.* Hot Chips 2024. ([632, Prabhakar, 2024](29_references.md#source-632))
27. **SambaNova Systems (2024).** *SambaNova Launches The World's Fastest AI Platform.* ([633, SambaNova Systems, 2024](29_references.md#source-633))
28. **SambaNova Systems (2026).** *SambaNova Unveils Fastest Chip for Agentic AI.* ([634, SambaNova Systems, 2026](29_references.md#source-634))
29. **SambaNova Systems (2026).** *SambaNova Completes First Close of $1B Financing.* ([635, SambaNova Systems, 2026](29_references.md#source-635))
30. **Graphcore (2020).** *Introducing second generation IPU systems.* ([637, Graphcore, 2020](29_references.md#source-637))
31. **Toon, N. (2024).** *Graphcore joins SoftBank Group.* ([638, Toon, 2024](29_references.md#source-638))
32. **Graphcore (2025).** *Graphcore to invest £1bn in India.* ([639, Graphcore, 2025](29_references.md#source-639))
33. **Ganguly, A. (2023).** *Graphcore's Losses Put Its Quest To Rival Nvidia To The Test.* ([640, Ganguly, 2023](29_references.md#source-640))
34. **Tenstorrent (2026).** *Blackhole PCIe cards: specifications.* ([641, Tenstorrent, 2026](29_references.md#source-641))
35. **Tenstorrent (2026).** *Blackhole and Wormhole product listing.* ([642, Tenstorrent, 2026](29_references.md#source-642))
36. **Tenstorrent (2026).** *Tenstorrent Announces a $1.5B Series E.* ([644, Tenstorrent, 2026](29_references.md#source-644))
37. **OpenAI (2025).** *gpt-oss-120b & gpt-oss-20b Model Card.* arXiv:2508.10925. ([645, OpenAI, 2025](29_references.md#source-645))
38. **The Register (2025).** *Tenstorrent QuietBox tested.* ([646, The Register, 2025](29_references.md#source-646))
39. **d-Matrix (2024).** *d-Matrix Unveils Corsair.* ([647, d-Matrix, 2024](29_references.md#source-647))
40. **d-Matrix (2026).** *Corsair Enters Full Production.* ([648, d-Matrix, 2026](29_references.md#source-648))
41. **AMD (n.d.).** *AMD Instinct MI355X GPUs.* ([651, AMD, n.d.](29_references.md#source-651))
42. **CNBC (2026).** *Intel partners with SambaNova after acquisition talks reportedly failed.* ([655, CNBC, 2026](29_references.md#source-655))
43. **Prabhakar, R. et al. (2024).** *SambaNova SN40L: Scaling the AI Memory Wall.* MICRO 2024. ([656, Prabhakar et al., 2024](29_references.md#source-656))
44. **Gholami, A. et al. (2024).** *AI and Memory Wall.* IEEE Micro. ([659, Gholami et al., 2024](29_references.md#source-659))
45. **Moore, S. K. (2025).** *Intel, Synopsys, TSMC All Unveil Record Memory Densities.* IEEE Spectrum. ([660, Moore, 2025](29_references.md#source-660))
46. **Fowers, J. et al. (2018).** *A Configurable Cloud-Scale DNN Processor for Real-Time AI.* ISCA 2018. ([661, Fowers et al., 2018](29_references.md#source-661))
47. **Microsoft (2026).** *NP size series retirement.* ([662, Microsoft, 2026](29_references.md#source-662))
48. **AMD (2026).** *Product Discontinuation Notice XCN26004.* ([663, AMD, 2026](29_references.md#source-663))
49. **AMD (n.d.).** *Alveo V70 product page.* ([664, AMD, n.d.](29_references.md#source-664))
50. **AMD (n.d.).** *Alveo V80 product page.* ([665, AMD, n.d.](29_references.md#source-665))
51. **AMD (n.d.).** *Vitis AI 6.1 documentation.* ([667, AMD, n.d.](29_references.md#source-667))
52. **Intel Corporation (2025).** *Form 8-K, completion of the Altera transaction.* ([669, Intel Corporation, 2025](29_references.md#source-669))
53. **Duarte, J. et al. (2018).** *Fast inference of deep neural networks in FPGAs for particle physics.* ([673, Duarte et al., 2018](29_references.md#source-673))
54. **Borras, H. et al. (2022).** *Open-source FPGA-ML codesign for the MLPerf Tiny Benchmark.* ([674, Borras et al., 2022](29_references.md#source-674))
55. **Zeng, S. et al. (2024).** *FlightLLM.* FPGA '24. ([675, Zeng et al., 2024](29_references.md#source-675))
56. **Yin, C. et al. (2025).** *TerEffic.* ([676, Yin et al., 2025](29_references.md#source-676))
57. **NVIDIA (n.d.).** *H100 Tensor Core GPU.* ([677, NVIDIA, n.d.](29_references.md#source-677))
58. **NVIDIA (n.d.).** *L4 Tensor Core GPU.* ([678, NVIDIA, n.d.](29_references.md#source-678))
59. **Gandrakota, A. (2024).** *Real-time Anomaly Detection at the L1 Trigger of CMS.* ([679, Gandrakota, 2024](29_references.md#source-679))
60. **Artificial Analysis (2026).** *Performance benchmarking methodology.* ([681, Artificial Analysis, 2026](29_references.md#source-681))
61. **Artificial Analysis (2026).** *gpt-oss-120B (high): API provider performance.* ([682, Artificial Analysis, 2026](29_references.md#source-682))
62. **MLCommons (2025).** *MLPerf Inference v5.1 results.* ([683, MLCommons, 2025](29_references.md#source-683))
63. **MLCommons (2026).** *MLPerf Inference v6.0 results.* ([684, MLCommons, 2026](29_references.md#source-684))
64. **MLCommons (2026).** *MLPerf Inference v6.1 results.* ([685, MLCommons, 2026](29_references.md#source-685))
65. **Yuan, Z. et al. (2024).** *LLM Inference Unveiled: Survey and Roofline Model Insights.* ([686, Yuan et al., 2024](29_references.md#source-686))
66. **Williams, S., Waterman, A. and Patterson, D. (2008).** *Roofline.* UCB/EECS-2008-134. ([687, Williams et al., 2008](29_references.md#source-687))
67. **EuroHPC Joint Undertaking (2025).** *DARE.* ([691, EuroHPC JU, 2025](29_references.md#source-691))
68. **Axelera AI (2025).** *Grant of up to EUR 61.6 Million.* ([692, Axelera AI, 2025](29_references.md#source-692))
69. **Axelera AI (2026).** *Axelera AI Unveils Titania Architecture.* ([693, Axelera AI, 2026](29_references.md#source-693))
70. **EuroHPC Joint Undertaking (2026).** *IT4LIA AI Factory contract.* ([695, EuroHPC JU, 2026](29_references.md#source-695))
71. **Cerebras Systems (2025).** *Cerebras Expands Cluster at the University of Edinburgh.* ([696, Cerebras Systems, 2025](29_references.md#source-696))
72. **Leibniz-Rechenzentrum (2022).** *Cerebras system at LRZ.* ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697))
73. **Groq (2025).** *Groq launches European data center footprint in Helsinki.* ([698, Groq, 2025](29_references.md#source-698))
75. **NVIDIA (2026).** *NVIDIA H200 Tensor Core GPU* (product page, specifications marked preliminary). ([716, NVIDIA, 2026](29_references.md#source-716))
