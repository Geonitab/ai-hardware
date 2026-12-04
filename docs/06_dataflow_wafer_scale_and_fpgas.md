# Dataflow, wafer-scale and reconfigurable chips {#dataflow-wafer-scale-and-reconfigurable-chips}

This chapter concerns **L1 Silicon** and **L2 Memory**, and **L3 Interconnect** wherever a model is larger than one chip, for the workload classes **W3 Decode** and, at its edges, **W2 Prefill**. It asks what happens to the **binding constraint** of decode when the weights of a model move from off-chip memory into on-chip SRAM, or when the compute is rebuilt from reconfigurable logic. The term is used only in the sense of Chapter 2: the layer that limits the speed of a given system now; capacity, the number of chips needed to hold a model, limits deployable size and cost and is not called the binding constraint. The chapter tests two parts of the thesis: T1 (fit beats rank) and T0 (the binding constraint moves). Every figure carries its evidence grade, **E1 Independently measured** to **E5 Estimate**. The **token ledger** (Chapter 2) is only partly fillable: joules per token at the wall and euro per million tokens cannot be derived from any source opened. Numbers the chapter derives itself are graded E5.

*Research question: What does the evidence of December 2026 show about the speed of single-stream decode and the time to finish a task on architectures that keep model weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic, what do they cost in capacity and price, and does it support the view that SRAM-centric designs are the end state for decode?*

*Answer in brief: Partly, and one half stays open. SRAM-centric designs lift the off-chip bandwidth ceiling of single-stream decode by orders of magnitude (the book's arithmetic and the vendors' statements), and one provider of the class finished a reasoning task 3.7 to 37 times faster than 13 others on one independent snapshot (E1). That snapshot measures providers, not chips, and two other providers of the class sit close to GPU-based ones, so it cannot show that the architecture is the cause. No independent tokens per second per user for one model against a like-for-like GPU baseline was found, so the first half of the question is not answered. The price is capacity: 2 to 4 wafers or 140 to 600 SRAM chips for the weights of a 70B model. The commercial record points both ways; FPGAs hold niches at batch 1 and trail per card on bandwidth. T1 is supported by argument and open on evidence; T0 is supported in part.*

![Diagram of how the limit on single-stream decode moves when weights move from off-chip memory into on-chip SRAM, as the book reads the evidence](images/diagram_06_dataflow_memory_wall.png)

*Figure 6.1: How the limit on single-stream decode moves as weights move on chip. Every box after the first two is the book's reading of this chapter, not a measured result.*

## Propositions and scope

The chapter argues six propositions and carries one open question. Each is developed in the section named and graded as the evidence allows.

1. SRAM-centric and wafer-scale designs lift the off-chip bandwidth ceiling for decode at small batch, and vendors report single-user speeds far above GPU-class ceilings (next two sections).
2. The price is capacity: the number of chips or wafers needed to hold a stated model at stated precision (worked example).
3. Independent evidence is thin, so most figures in the class are E3 or E4 (evidence section).
4. The commercial record points both ways, with hybrids prominent; it is weak evidence on its own (commercial record).
5. FPGAs win at batch 1 and in low-latency niches and, per card, trail on bandwidth, at the cost of a heavy toolchain (FPGA section).
6. Europe is mainly a buyer, host and funder in this class, with Graphcore in the United Kingdom and a funded in-memory chiplet as the European supply side (Europe section).

The open question: whether a physical limit or an operating choice explains why reported speeds sit far below the bandwidth ceiling (end of Proposition 1).

Not covered: Chinese designs (insufficient evidence), in-memory, analogue and photonic compute (Chapter 8), edge parts (Chapter 7), and the GPUs and ASICs of Chapters 4 and 5, which appear only as the baseline. Training is touched only where the architecture differs (Chapter 13).

## The architectures in outline

The designs share one thesis: put the memory next to the arithmetic so that the arithmetic does not wait. They differ in how far they take it and in what they accept in return.

**Wafer-scale.** Cerebras builds one processor from a whole 5 nm wafer. Its datasheet specifies 46,225 mm² of silicon, 900,000 cores, 44 GB of on-chip SRAM and an aggregate memory bandwidth of 21 PB/s ([601, Cerebras Systems, n.d.](29_references.md#source-601)). The bandwidth is the sum over the memories of 900,000 cores, not a single bus, and is available only to data already resident in SRAM. The peak AI figure of 125 PFLOPS at FP16 is a sparse figure, so it cannot be set against dense GPU figures without saying so. A CS-3 system is rated at 27 kW maximum. The company's white paper argues that GPU data paths can consume about 100 times what DRAM supplies, so that GPUs depend on operand reuse, and names the price of its own choice: the most significant trade-off of SRAM against DRAM is capacity ([602, Lie, 2025](29_references.md#source-602)). For training, weights are held outside the wafer and streamed to it layer by layer. Cerebras's documents do not describe how the hosted inference service spreads a model across wafers; an analyst report (E5) describes layer-wise pipeline sharding with activations passed between wafers ([609, Xie et al., 2026](29_references.md#source-609)).

**Tensor streaming.** Groq's first-generation processor is deterministic by design: the 2020 paper states that it eliminates reactive elements such as arbiters and caches, so that the compiler schedules every operation ([623, Abts et al., 2020](29_references.md#source-623)). The 2022 system paper gives 220 MiB of SRAM per chip, pooled into a global memory across a network of up to 10,440 chips with more than 2 TB reachable in under 3 microseconds ([622, Abts et al., 2022](29_references.md#source-622)); that is a design maximum, not a deployment. The successor, marketed by NVIDIA as Groq 3 LPX after the licence in Table 6.5, has 500 MB of SRAM and 150 TB/s of on-chip bandwidth per chip, and a rack of 256 chips holds 128 GB of SRAM (vendor specifications, E3) ([624, NVIDIA, 2026](29_references.md#source-624)). NVIDIA pairs the LPX with GPUs: the LPX takes the feed-forward and expert layers of the decode loop, Rubin GPUs prefill and decode attention, and "because on-chip SRAM capacity is finite, larger models are scaled across many interconnected LPU accelerators".

**Reconfigurable dataflow, with tiers.** SambaNova's SN40L is described in a peer-reviewed paper by its own engineers. Each socket has three memory tiers: 520 MiB of SRAM, 64 GiB of co-packaged HBM and up to 1.5 TiB of DDR, and a peak of 638 BF16 TFLOPS ([656, Prabhakar et al., 2024](29_references.md#source-656)). Graphcore's second-generation IPU (GC200) held 900 MB of SRAM and 1,472 cores on the processor ([637, Graphcore, 2020](29_references.md#source-637)); the company's later history is in Table 6.5.

**Many-core RISC-V and capacity-memory cards.** Tenstorrent's Blackhole cards combine 120 Tensix cores with 16 RISC-V cores, 32 GB of GDDR6 at 512 GB/s, 300 W and 664 TFLOPS peak at an 8-bit block floating-point format ([641, Tenstorrent, 2026](29_references.md#source-641)); the card's weights sit in GDDR6, so it is not an SRAM-first design, and its Galaxy server pairs 6.2 GB of SRAM with 1 TB of DRAM across 32 chips ([643, Tenstorrent, 2026](29_references.md#source-643)). d-Matrix's Corsair card pairs 2 GB of what the vendor calls performance memory with up to 256 GB of off-chip capacity memory and specifies 2,400 TFLOPS at 8 bits (peak) ([647, d-Matrix, 2024](29_references.md#source-647)); the sources do not state that the 2 GB is SRAM.

Etched's undated banner claims racks shipping "this summer" and more than USD 1 billion in contracts ([650, Etched, 2026](29_references.md#source-650)); it is treated as announced (Table 6.4).

## Proposition 1: SRAM lifts the bandwidth ceiling for decode at small batch

Decode at small batch reads every weight once per token and does about two operations per weight; its arithmetic intensity is low, so the roofline model (proposed by Williams, Waterman and Patterson in 2008; Chapter 2 develops it) ([687, Williams et al., 2008](29_references.md#source-687)) places it under the bandwidth slope. Over 20 years peak server FLOPS grew about 3.0 times every two years, DRAM bandwidth about 1.6 times and interconnect bandwidth about 1.4 times, and the authors conclude that memory bandwidth can become the dominant bottleneck for decoder models ([659, Gholami et al., 2024](29_references.md#source-659)). A preprint survey reads the mechanism the same way ([686, Yuan et al., 2024](29_references.md#source-686)); neither source tests any one chip.

Two kinds of evidence say that SRAM changes the outcome, and a third, the independent snapshot, is discussed under Proposition 3.

First, a peer-reviewed system on wafer-scale hardware. WaferLLM, from the University of Edinburgh and Microsoft Research, ran LLM inference on a Cerebras WSE-2 and reports 10 to 20 times speedups over A100 GPU clusters running SGLang and vLLM ([610, He et al., 2025](29_references.md#source-610)). The result is E2, with limits: the previous wafer generation, an older GPU, and baselines built by the authors.

Second, vendor-reported speeds, all E4. At the launch of its hosted service on 27 August 2024 Cerebras reported 450 output tokens per second for Llama 3.1 70B at 16-bit weights and 1,800 for the 8B model ([605, Cerebras Systems, 2024](29_references.md#source-605)). NVIDIA reports 3,431 output tokens per second at a 100K context for Gemma 4 31B on an LPX system it stood up in its own data centres, measured by Artificial Analysis, and describes the speed as per user ([625, Weidman et al., 2026](29_references.md#source-625)); the measurement is third-party but the system and the report are the vendor's, so it stays at E4. The Cerebras source does not say whether its figures are per user, and neither it nor the SambaNova slide states batch or concurrency. They are not throughput per chip, rack or watt.

SambaNova's Hot Chips 2024 figure of 114 tokens per second for Llama 3.1 405B at BF16 weights on 16 SN40L chips ([632, Prabhakar, 2024](29_references.md#source-632)) is not evidence for the SRAM claim. The weights are 810 GB and the 16 sockets hold about 8.7 GB of SRAM and 1,100 GB of HBM, so the weights sit in HBM (the book's inference). It is an HBM-tier result and is examined below.

### The bandwidth ceiling, and what it does and does not bound

The derivation is the book's own (E5) and uses cited specifications as inputs. For non-speculative decoding of one stream of a dense model, with the weights as the only traffic and read once per token, tokens per second cannot exceed aggregate memory bandwidth divided by the bytes of weights. The bound does not hold for a mixture-of-experts model, which reads only its active parameters, nor under speculative decoding or multi-token prediction, which yield more than one token per read of the weights (Chapter 14); under batching it bounds each stream, not the total. A vendor speed may include such techniques. Table 6.1 applies the bound to a 70-billion-parameter dense model, with an H100 SXM at a stated 3.35 TB/s and 80 GB ([677, NVIDIA, n.d.](29_references.md#source-677)), and to the SambaNova case.

| Configuration | Weights | Aggregate bandwidth | Single-stream ceiling (tokens/s) |
|---|---|---|---|
| 1 H100 SXM, 8-bit | 70 GB (10 GB spare) | 3.35 TB/s | 47.9 |
| 2 H100, 16-bit | 140 GB (20 GB spare) | 6.7 TB/s | 47.9 |
| 4 H100, 16-bit | 140 GB | 13.4 TB/s | 95.7 |
| 8 H100, 16-bit | 140 GB | 26.8 TB/s | 191.4 |
| 4 WSE-3, 16-bit, wafers read in parallel | 140 GB (35 GB per wafer) | 84 PB/s | 600,000 |
| 4 WSE-3, 16-bit, token passes wafer by wafer | 140 GB | 21 PB/s per stage | 150,000 |
| 16 SN40L, 405B at BF16 (HBM) | 810 GB | 28.8 TB/s at 1.8 TB/s per socket (32 TB/s at about 2 TB/s) | 35.6 (39.5 at about 2 TB/s) |

*Table 6.1: Single-stream decode ceilings, bandwidth divided by weight bytes (derived, E5). Perfect parallel reads and no communication are assumed, so real GPU speeds are lower. Reported for comparison: Cerebras 450 tokens/s for the 70B model at 16 bits (E4) and SambaNova 114 for 405B (E4).*

Three readings follow. First, the like-for-like GPU baseline for a 16-bit 70B model is not 48 tokens per second. A tensor-parallel deployment of four or eight H100 has a ceiling of 96 to 191, so the reported 450 is 2.4 to 4.7 times above that ceiling (and above any GPU speed that stays below it). The 330 to 1,300 times by which the reported speed falls below the wafer ceilings (150,000 and 600,000 divided by 450) is a gap between a report and a specification, not an advantage over GPUs. Against a like-for-like baseline the table supports an advantage of a few times, and only if speculative decoding does not lift the GPU figure.

Second, the SambaNova figure fails the bound. At 16 sockets and 1.8 to 2 TB/s each, the ceiling for 810 GB is 35.6 to 39.5 tokens per second, and the reported 114 is 2.9 to 3.2 times above it. The SambaNova release of September 2024 itself advertises 132 tokens per second for the same model ([633, SambaNova Systems, 2024](29_references.md#source-633)). The slide does not state whether speculative decoding, another batch or another configuration produced the figure, and a vendor figure that cannot be reproduced from the specification should be treated as such.

Third, compute does not explain the wafer gap: 140 GFLOP per token at 450 tokens per second is about 63 TFLOP/s, 0.013 per cent of the sparse peak of four wafers (500 PFLOPS).

### Open question: what limits the reported speeds on the wafer?

On the figures of Table 6.1, the reported 450 tokens per second sits 330 to 1,300 times below the wafer ceilings. The sources cannot separate two readings.

The first is a physical limit. The SemiAnalysis report states that Cerebras "shards Llama3 70B across 4x WSE-3" and describes pipeline parallelism that "slices the model layer-wise across wafers and only transfers activations between stages". It argues that the fixed I/O latency of each wafer hop adds to the time per output token, that N stages need N microbatches in flight, each with its own KV cache, and that the KV cache competes for the same 44 GB (E5) ([609, Xie et al., 2026](29_references.md#source-609)). On this reading pipeline depth, per-hop latency or cache pressure sets the speed. The reading rests on two premises that the sources do not establish: that the hosted service keeps the 70B weights in SRAM across four wafers (a 2026 analyst statement set against a vendor speed of August 2024, which may describe a different deployment), and that 450 tokens per second is what one stream receives at the service's limit.

The second is an operating choice. A provider serving many concurrent streams per wafer shows per-stream speeds far below a batch-1 ceiling by design, and the pipeline needs several microbatches in flight. The Cerebras source does not state concurrency, so the gap may be an operating point and not a limit.

Neither reading can be excluded. On either, the reported speeds are far below the bandwidth ceiling; for T0 this means that off-chip bandwidth is not the layer the reported speeds approach, and the chapter cannot name the layer that is.

## Proposition 2: the price is capacity

SRAM is dense in bandwidth and thin in bytes. The SemiAnalysis report states that one WSE-3 holds 44 GB of SRAM, and that a 288 GB GPU or TPU package holds about 6.5 times as much (E5) ([609, Xie et al., 2026](29_references.md#source-609)). SRAM growth is unsettled: the analyst infers that SRAM scaling beyond 5 nm has stalled (the analyst's inference), while IEEE Spectrum reports that chipmakers' scaling has slowed but "it's been particularly difficult to shrink SRAM" and records an SRAM block density of 38.1 Mb/mm² for TSMC N2 and Intel 18A (E5) ([660, Moore, 2025](29_references.md#source-660)). That source gives no baseline density, so the chapter draws no conclusion about the rate of change.

### Worked example: chips and wafers needed to hold a 70B-class model

The aim is to count the units of each design that hold the weights of a stated model in the memory where the design keeps them. Inputs: 70 billion parameters (assumption, standing for a 70B-class dense model); 1 byte per weight at 8-bit precision, giving 70 GB, and 2 bytes at 16-bit, giving 140 GB (decimal gigabytes); weights only, with no KV cache, activations or overhead, so every count is a minimum. Units needed are the weight bytes divided by the memory per unit, rounded up; 220 MiB is 230.7 MB and 64 GiB is 68.7 GB. All counts are derived (E5) from E2 to E4 inputs. Table 6.2 separates designs whose documents place the weights in on-chip SRAM from tiered designs whose weights sit in a larger tier.

| Design | Where the weights sit | Source | Units for 70 GB (8-bit) | Units for 140 GB (16-bit) |
|---|---|---|---|---|
| Cerebras WSE-3 | SRAM, 44 GB per wafer | ([601, Cerebras Systems, n.d.](29_references.md#source-601)) | 2 wafers | 4 wafers |
| NVIDIA Groq 3 LP30 | SRAM, 500 MB per chip (256 chips, 128 GB per rack) | ([624, NVIDIA, 2026](29_references.md#source-624)) | 140 chips, one rack | 280 chips, two racks |
| Groq first-generation chip | SRAM, 220 MiB per chip | ([622, Abts et al., 2022](29_references.md#source-622)) | 304 chips | 607 chips |
| Graphcore GC200 | SRAM-first, 900 MB per chip | ([637, Graphcore, 2020](29_references.md#source-637)) | 78 chips | 156 chips |
| SambaNova SN40L | HBM tier, 64 GiB per socket | ([656, Prabhakar et al., 2024](29_references.md#source-656)) | 2 sockets | 3 sockets |
| Tenstorrent Blackhole p150 | GDDR6, 32 GB per card | ([641, Tenstorrent, 2026](29_references.md#source-641)) | 3 cards | 5 cards |
| d-Matrix Corsair | Capacity memory, up to 256 GB per card | ([647, d-Matrix, 2024](29_references.md#source-647)) | 1 card | 1 card |
| H100 SXM, for comparison | HBM, 80 GB | ([677, NVIDIA, n.d.](29_references.md#source-677)) | 1 GPU | 2 GPUs |

*Table 6.2: Minimum units whose weight-holding memory holds a 70-billion-parameter model (derived, E5; weights only).*

Four readings follow. The 16-bit wafer count of 4 matches the analyst's statement for Llama 3 70B, a consistency check only, since the analyst excludes the KV cache. At 405 billion parameters and 16 bits the arithmetic gives 810 GB and at least 19 wafers (810 divided by 44 is 18.4); no vendor or independent figure was found. The 8-bit counts are half the 16-bit counts because the arithmetic is linear; quality at 8 bits is a matter for Chapter 10, and NVIDIA states that testing confirmed no loss of precision or model quality for its own measurement ([625, Weidman et al., 2026](29_references.md#source-625)). The cost shows in racks: four CS-3 systems at the datasheet's 27 kW maximum make 108 kW, and the rack rated at 55 kW for two systems means two racks (the multiplication is the book's; rated maxima, not measured power, so joules per token cannot be stated).

For the tiered designs the table counts the tier that holds the weights. NVIDIA's LPX tray lists DRAM reachable through fabric expansion logic and the host CPU beside the SRAM ([624, NVIDIA, 2026](29_references.md#source-624)), and the SN40L paper is titled *Scaling the AI Memory Wall with Dataflow and Composition of Experts*. For Tenstorrent and d-Matrix the sources document the tiers but state no design intent.

The artefact below keeps the assumptions and the derived ceilings in one place, so that a buyer can change the model size, precision or target and re-run the screening. It is illustrative.

```yaml
# Illustrative screening record (HWD-NR-0602), Chapter 6. Inputs cited; derived values are E5.
screening_record:
  id: HWD-NR-0602              # screening record under hardware demand profile HWD-NR-0601
  as_of: 2026-12-04
  workload: {class: "W3 Decode", model_parameters: 70000000000, bytes_per_weight: 1, kv_cache_included: false}
  target: {tokens_per_second_per_user: 20}         # Nordvik's TKL-NR-0601 (assumption)
  candidates:
    - {name: hbm_gpu_h100_sxm, memory_gb_per_unit: 80, bandwidth_gb_s_per_unit: 3350, source: 677}
    - {name: wafer_scale_wse3, memory_gb_per_unit: 44, bandwidth_gb_s_per_unit: 21000000, source: 601}
    - {name: sram_rack_lpx, memory_gb_per_unit: 128, bandwidth_gb_s_per_unit: 40000000, source: 624}
    - {name: fpga_hbm_v80, memory_gb_per_unit: 32, bandwidth_gb_s_per_unit: 820, source: 665}
  derived:                       # units = ceil(70 GB / memory); ceiling = units * bandwidth / 70 GB
    hbm_gpu_h100_sxm:  {units: 1, ceiling_tokens_s: 47.9, margin_over_target: 2.4}
    wafer_scale_wse3:  {units: 2, ceiling_tokens_s: 600000, margin_over_target: 30000}
    sram_rack_lpx:     {units: 1, ceiling_tokens_s: 571429, margin_over_target: 28571}
    fpga_hbm_v80:      {units: 3, ceiling_tokens_s: 35.1, margin_over_target: 1.8}
  decision_rule:
    - "A candidate whose ceiling is below the target is rejected for that target at the stated unit count."
    - "A ceiling above the target is an upper bound, not a prediction; ask for a measured result at stated model, precision, context and concurrency."
    - "If the model grows or precision doubles, recompute units; if units exceed one rack, ask what the fabric limits."
  grade: E5
  review_point: "at the next generation of any candidate, or when a result is published under a stated method"
```

The ceilings assume a single stream, bandwidth fully used by the weights and a perfectly parallel read. They reject candidates at a stated unit count and do not rank the survivors: adding GPUs beyond the capacity minimum raises the ceiling (Table 6.1). The long version, with a script that recomputes the table, is in Appendix A.

## Proposition 3: independent evidence is thin

What an outsider can check falls in five groups.

**Provider-level benchmarks (E1).** Artificial Analysis measures the speed and latency of API endpoints every 6 hours, under concurrent load, from a Google Cloud region in the United States, averaging run medians over 5 days; its workloads are of about 1,000, 10,000 and 100,000 input tokens and a multi-turn agentic case ([681, Artificial Analysis, 2026](29_references.md#source-681)). Its output speed counts reasoning tokens over the request's full duration, so it is not decode-only speed. It measures providers, not chips: the pages opened do not say which hardware a provider uses, and the attribution to Cerebras, Groq and SambaNova hardware is the vendors' (E5). It measures from the United States, so it says nothing about latency to a European user.

On the page for gpt-oss-120b (high), captured on 4 December 2026, 14 providers are listed ([682, Artificial Analysis, 2026](29_references.md#source-682)). Speed and latency are 5-day averages to the capture date; the cache-hit rate that enters cost per task was updated on 26 November 2026. Table 6.3 shows eight providers.

| Provider | Time per task (minutes) | Cost per task (USD) | Time to first answer token (s) |
|---|---|---|---|
| Cerebras | 0.9 | 0.76 | 1.55 |
| Groq | 3.3 | 0.58 | 5.81 |
| SambaNova | 3.3 | 0.49 | 4.56 |
| Azure | 4.2 | 0.35 | 4.83 |
| Baseten | 5.3 | 0.24 | 5.78 |
| Crusoe | 5.9 | 0.12 | 6.88 |
| CoreWeave | 14.3 | 0.0727 | 22.12 |
| DeepInfra | 32.9 | 0.0868 | 62.31 |

*Table 6.3: Artificial Analysis provider snapshot, gpt-oss-120b (high), captured 2026-12-04 (E1) ([682, Artificial Analysis, 2026](29_references.md#source-682)). Time per task and cost per task refer to one Intelligence Index task; time to first answer token includes reasoning time. The eight rows are those for which all three columns were read. The other six providers have times per task of 5.4 (Google Vertex), 8.6 (Nebius), 9.5 (Parasail), 9.6 (Scaleway), 13.3 (Amazon Bedrock) and 16.0 minutes (Together); they leave every ratio below unchanged.*

The reading has four parts. Time per task on Cerebras is 3.7 times shorter than on Groq and SambaNova, 4.7 to 36.6 times shorter than on the other eleven, and 15.9 times shorter than on CoreWeave (book's arithmetic). The cost per task moves the other way: 0.76 against 0.0727 dollars is 10.5 times higher, and the three fastest providers are the three most expensive per task; this is a price-based figure, not the provider's cost (T2). Second, the snapshot separates one provider and not a class: Groq and SambaNova, the other two providers whose vendors sell SRAM-based hardware, finish a task in 3.3 minutes against 4.2 for Azure and 5.3 for Baseten, within 1.3 to 1.6 times of providers that are not described as SRAM-based. Third, Groq's time to first answer token of 5.81 s is worse than Azure's 4.83 s and Baseten's 5.78 s, and SambaNova's 4.56 s only marginally better than Azure's, although the class is sold on latency; the metric includes reasoning time, so it reflects reasoning length as much as hardware. Fourth, provider, serving stack, quantisation, speculative decoding, capacity and network path cannot be separated from architecture in this snapshot. It is consistent with the architecture lowering time per task for one provider; it does not show that the architecture is the cause, and it covers one reasoning model in one rolling average. Tokens per second per provider could not be read.

**Audited benchmarks (E1).** MLPerf Inference had 27 submitting organisations in v5.1 (9 September 2025) ([683, MLCommons, 2025](29_references.md#source-683)), 24 in v6.0 (1 April 2026) ([684, MLCommons, 2026](29_references.md#source-684)) and 30 in v6.1 (16 September 2026, one an individual) ([685, MLCommons, 2026](29_references.md#source-685)). None of the three press lists of submitters names Cerebras, Groq, SambaNova, Tenstorrent or d-Matrix, or any vendor whose business is wafer-scale, SRAM-first or FPGA inference; AMD and Intel appear on all three, with GPU and CPU systems, and no FPGA submission is named. The check covered the lists, not the results tables, the Open division or the Edge, Mobile and Tiny suites, and no source says why a vendor does not submit. The chapter claims only that no submitter list of three rounds names these vendors, and that it found no audited comparison of the class with GPUs there.

**Peer-reviewed measurements (E2).** WaferLLM (above) and the vendor-authored papers on Groq's chips ([622, Abts et al., 2022](29_references.md#source-622)), ([623, Abts et al., 2020](29_references.md#source-623)) and SambaNova's SN40L ([656, Prabhakar et al., 2024](29_references.md#source-656)). The last three are not independent of the vendor.

**Press tests (E5).** The Register reviewed Tenstorrent's QuietBox in November 2025. On one P150 card, Llama 3.1 8B reached about half of the theoretical memory-bandwidth performance in batch-1 decode; Llama 3.3 70B, which does not fit one or two cards at 8-bit block floating point, reached about 41 per cent on four cards (a QuietBox), and four cards served 1.78 times the requests of one. The reviewer suspected kernels tuned for the earlier generation and called the software stack unpolished ([646, The Register, 2025](29_references.md#source-646)). One reviewer, one date, no repeatable script: it shows only that the gap between a specification and a result can be large for a young software stack.

**Everything else (E3 and E4).** Specifications, announcements and vendor claims, including comparisons whose baselines are not named: "up to 30 times faster inference than GPU systems" for the CS-4 ([612, Cerebras Systems, 2026](29_references.md#source-612)), "5X faster" and "3X lower total cost of ownership" for the SN50 ([634, SambaNova Systems, 2026](29_references.md#source-634)) and "10x faster than leading GPU systems" for video generation on Tenstorrent's Galaxy ([643, Tenstorrent, 2026](29_references.md#source-643)). They are not repeated as results.

## The dated record

Table 6.4 lists the products of the class with the figure, the grade, the source and what limits the figure. Only some rows document availability; the others are marked as announced or give the earliest documented date. Forward statements are labelled *expected* with the company as basis.

| Product | Year (available, or status) | Figure | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Graphcore Colossus MK2 (GC200) | 2020 announced; shipments planned from Q4 2020 | 900 MB SRAM, 1,472 cores | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) | Shipped volume not verified |
| Groq first-generation chip | 2024 (GroqCloud, earliest documented, February); papers of 2020 and 2022 | 220 MiB SRAM per chip; design maximum 10,440 chips | E2 | ([622, Abts et al., 2022](29_references.md#source-622)), ([629, Groq, 2024](29_references.md#source-629)) | Authors from Groq; maximum is a design, not a deployment |
| Cerebras CS-3 (WSE-3) | 2024 (vendor: shipping from 12 March to select customers) | 44 GB SRAM, 21 PB/s, 125 PFLOPS FP16 sparse peak, 27 kW max per system | E3 | ([601, Cerebras Systems, n.d.](29_references.md#source-601)), ([604, Cerebras Systems, 2024](29_references.md#source-604)) | Peak with sparsity; shipping is the vendor's statement |
| Cerebras Inference, Llama 3.1 70B, 16-bit | 2024 (service opened 27 August) | 450 output tokens/s | E4 | ([605, Cerebras Systems, 2024](29_references.md#source-605)) | Vendor settings; no batch or concurrency; "per user" not stated |
| Cerebras on gpt-oss-120b (high) | Snapshot captured 2026-12-04 | 0.9 min per task against 3.3 to 32.9 for 13 other providers | E1 | ([682, Artificial Analysis, 2026](29_references.md#source-682)), ([681, Artificial Analysis, 2026](29_references.md#source-681)) | One reasoning model; provider level; hardware not stated by the benchmarker |
| SambaNova SN40L | 2024 (SambaNova Cloud opened 10 September) | 520 MiB SRAM, 64 GiB HBM, 1.5 TiB DDR; 638 BF16 TFLOPS peak; 405B at 114 tokens/s on 16 chips | E2 (paper), E4 (speed) | ([656, Prabhakar et al., 2024](29_references.md#source-656)), ([632, Prabhakar, 2024](29_references.md#source-632)), ([633, SambaNova Systems, 2024](29_references.md#source-633)) | Vendor-run; weights in HBM; speed above the bound of Table 6.1; HBM bandwidth 1.8 TB/s in the paper's table, about 2 TB/s in its text |
| NVIDIA Groq 3 LPX | Announced "in full production" 2026-08-24 | 500 MB SRAM, 150 TB/s per chip; rack of 256 chips, 128 GB; 3,431 tokens/s on Gemma 4 31B at 100K context | E3 (spec), E4 (speed) | ([624, NVIDIA, 2026](29_references.md#source-624)), ([625, Weidman et al., 2026](29_references.md#source-625)), ([626, NVIDIA, 2026](29_references.md#source-626)) | Rack 315 PFLOPS against 16 trays of 19.2 PFLOPS (307), and 40 PB/s against 256 x 150 TB/s (38.4), in the same page; customer service not shown |
| SambaNova SN50 | Announced 2026-02-24; shipping "later this year" is *expected* on SambaNova's statement | "5X faster", "3X lower total cost of ownership" (vendor) | E4 | ([634, SambaNova Systems, 2026](29_references.md#source-634)) | Baselines named only as "competitive chips" and "GPUs"; not shown as shipped |
| Cerebras CS-4 | Announced 2026-08-18; first shipments "this quarter" and "full production" soon are *expected* on Cerebras's statements | Up to 10 times throughput per watt of CS-3 (vendor) | E4 | ([612, Cerebras Systems, 2026](29_references.md#source-612)), ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) | No wattage or SRAM stated; shipment unconfirmed |
| Tenstorrent Blackhole p150a | On sale 2026-12-04 | 32 GB GDDR6, 664 TFLOPS BLOCKFP8 peak, 300 W, USD 1,399 list | E3 | ([641, Tenstorrent, 2026](29_references.md#source-641)), ([642, Tenstorrent, 2026](29_references.md#source-642)) | Shop list price at one date; a press test on four cards (Llama 3.3 70B) reached 41 per cent of theoretical bandwidth performance (E5) ([646, The Register, 2025](29_references.md#source-646)) |
| d-Matrix Corsair | Sampling from 2024; broad availability planned for Q2 2025; "full production" announced 2026-06-09 | 2,400 TFLOPS 8-bit peak; 2 GB performance memory, up to 256 GB capacity memory | E3, E4 | ([647, d-Matrix, 2024](29_references.md#source-647)), ([648, d-Matrix, 2026](29_references.md#source-648)) | General availability not established; planned date missed. The release cites a Gimlet Labs study that mixes measured and modelled data, in which Corsair runs the speculative-decoding draft step beside GPUs and a request time of about 25 seconds falls to about 2 seconds (vendor-cited, E4) |
| Etched (rack-scale product) | "First racks ship this summer" (undated) is *expected* on Etched's statement | None verified | E4 | ([650, Etched, 2026](29_references.md#source-650)) | No dated delivery, no independent figure |

*Table 6.4: Dated record of SRAM-centric, wafer-scale and dataflow products (as of 2026-12-04). The links in the source column are to the bibliography entries listed under Sources.*

## Proposition 4: the commercial record points both ways, with hybrids prominent

A company can fail with a sound design, but the record is evidence about what buyers and investors did with the architecture. Table 6.5 sets it out; products are in Table 6.4.

| Date | Event | Grade | Source |
|---|---|---|---|
| 2020-07-15 | Graphcore announces the GC200 IPU and M2000 | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) |
| 2023-10-19 | Press reports Graphcore's 2022 accounts: revenue USD 2.7 million, pre-tax loss USD 204.6 million, a "material uncertainty" over going concern | E5 | ([640, Ganguly, 2023](29_references.md#source-640)) |
| 2024-07-11 | Graphcore announces its acquisition by SoftBank Group; it becomes a wholly owned subsidiary; price undisclosed | E4 | ([638, Toon, 2024](29_references.md#source-638)) |
| 2025-09-12 | Intel closes the sale of 51 per cent of Altera to Silver Lake (equity value of the 51 per cent about USD 3.3 billion) | E2 | ([669, Intel Corporation, 2025](29_references.md#source-669)) |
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

*Table 6.5: Dated commercial record of the class (as of 2026-12-04). Funding and valuation figures are company statements. Rule for filings: a regulated filing by a third party to a transaction (the Intel Form 8-K) and a public body's text are E2; a company's own results release, even when filed as an exhibit, is vendor-reported (E4).*

Four observations follow, each limited by its source.

**Cerebras is the strongest commercial case, and its record is contracted, not delivered.** The company reports USD 26.1 billion of contracted backlog and 700 gross megawatts of data-centre capacity secured for delivery by the end of 2027 (*expected*, on the company's results release), with signed contracts for additional capacity in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)). The filing for the quarter ended 30 September 2026 reports USD 72.4 million of revenue from OpenAI in the quarter, net of warrant amortisation, and 750 MW of inference capacity that OpenAI is contractually committed to purchase ([615, Cerebras Systems Inc, 2026](29_references.md#source-615)). Backlog is not delivered capacity, the 750 MW is one customer's commitment, and the filings opened do not say how much has been delivered or how much of the backlog rests on that one agreement; OpenAI's own page on a research-preview model served on Cerebras hardware notes limited access and queuing while capacity ramps ([618, OpenAI, 2026](29_references.md#source-618)).

**The incumbent licensed the SRAM design and kept HBM beside it.** The Groq transaction is a licence plus hiring, not a purchase of the company, on Groq's own wording ([621, Groq, 2025](29_references.md#source-621)). Groq's release of August 2026 speaks of the prior company having exited to NVIDIA "for $17 billion" ([627, Groq, 2026](29_references.md#source-627)); the figure is Groq's characterisation, and no primary statement from NVIDIA was found. The product pairs the SRAM chip with HBM-based GPUs ([624, NVIDIA, 2026](29_references.md#source-624)). Groq's chief executive wrote on 2 December 2026 that the company, with about 54 MW of live capacity by its own count, will expand with LPX and Vera Rubin systems in 2027 ([628, Gupta, 2026](29_references.md#source-628)); that is *expected*, on the letter, and "live capacity" is not defined.

**The independent companies have raised capital, and the record reads two ways.** One reading is dependence: Graphcore, after a reported going-concern warning, became a subsidiary of SoftBank and announced in October 2025 up to GBP 1 billion over ten years for a Bengaluru campus, naming no product ([639, Graphcore, 2025](29_references.md#source-639)); SambaNova's acquisition by Intel was reported, not confirmed by either company, and did not happen, while Intel joined the Series E. The other reading is confidence: valuations of USD 11 billion (SambaNova) and USD 6.2 billion (Tenstorrent), a USD 1 billion raise by Groq and a USD 26.1 billion backlog are not what failing companies show. Raising capital is normal for chip companies, and the chapter holds no baseline of incumbents' or earlier entrants' records against which to call this class weaker or stronger.

Read together, the record shows capital and demand flowing to the class, the SRAM design absorbed into a GPU vendor's system, and hybrids throughout (LPX, SambaNova's tiers, Corsair beside GPUs). It does not show that SRAM-only is unsound, since a licence can be taken because a design is valuable. Its weight against SRAM-only as the end state rests on Proposition 2.

## Proposition 5: FPGAs win at batch 1 and in niches, and trail per card on bandwidth

A field-programmable gate array is reconfigurable logic: the arithmetic and memory paths are wired to fit one model and can be changed after delivery. This gives low, predictable latency at batch 1 and freedom of numerical format, and gives up clock rate, area efficiency and, in current devices, memory bandwidth per card.

**What the peer-reviewed evidence shows.** Microsoft's Brainwave NPU on a Stratix 10 FPGA reported more than an order of magnitude lower latency than a Titan Xp GPU on large recurrent networks at batch 1, the largest GRU at 74.8 per cent of peak against 3.3 ([661, Fowers et al., 2018](29_references.md#source-661)). It is peer-reviewed (E2), by the vendor, on pre-production silicon, on RNN layers and not transformers, with the FPGA in block floating point and the GPU in float32: not equal precision. FlightLLM (2024) is the nearest peer-reviewed study of LLM decode: on an Alveo U280 it reports 6.7, 4.6, 6.0 and 4.2 times the tokens per joule of V100S-naive, A100-naive, V100S-optimised and A100-optimised for OPT-6.7B at batch 1 (E2) ([675, Zeng et al., 2024](29_references.md#source-675)). The FPGA ran a compressed model with 3.5-bit average weights, power came from a board utility against a GPU profiler so the boundaries differ, and the GPUs are of 2020 and earlier. The paper states that the advantage shrinks as batch grows; its Versal result is simulated. A preprint reports 727 tokens per second at 46 W for a ternary 2.7B model on an FPGA design (E4) ([676, Yin et al., 2025](29_references.md#source-676)); the model differs from the baseline's, so it is not a like-for-like energy per token.

**What the specifications say.** The book's arithmetic from vendor specifications (E5) puts the gap in bandwidth per card. In the 75 W class the discontinued Alveo V70 has 76.8 GB/s of external memory bandwidth against 300 GB/s for the NVIDIA L4, a ratio of 3.9, at a peak of 404 against 485 INT8 TOPS, a ratio of 1.2, both with sparsity ([664, AMD, n.d.](29_references.md#source-664)) and ([678, NVIDIA, n.d.](29_references.md#source-678)). In the HBM class the Alveo V80 has 820 GB/s against 3,350 GB/s for the H100 SXM, a ratio of 4.1, at 190 W against 700 W ([665, AMD, n.d.](29_references.md#source-665)) and ([677, NVIDIA, n.d.](29_references.md#source-677)). Per watt the two are close: 4.3 against 4.8 GB/s per watt. For bandwidth-bound decode at rated power that suggests near parity in energy per token, so the claim that FPGAs lose holds per card and not per watt, and it is not shown in euros, since no verified list price was found for any of these cards. The V80 page positions it as a compute and networking card and gives no AI figure, so it is not an inference-tested part.

**The strongest case for the FPGA, and the answer.** A buyer can scale cards, a batch-1 latency market may be larger than this chapter allows, and near parity per watt makes energy per token competitive. The answer is that matching one H100's bandwidth needs about four V80 cards and the fabric between them, that no measured LLM result on the V80 was found, and that the FPGA evidence for LLMs compares compressed models with GPUs of 2020 and earlier. The case is open, not refuted.

**Where FPGAs are the right part.** Latency in nanoseconds is a different market. Small neural networks built with hls4ml for particle-physics triggers reach latencies on the scale of 100 ns ([673, Duarte et al., 2018](29_references.md#source-673)), and a CMS anomaly-detection model was tested in the FPGAs of the Global Trigger test crate during Run 3, where the decision has a 50 ns budget ([679, Gandrakota, 2024](29_references.md#source-679)). In MLPerf Tiny-era work, FPGA designs reached latencies as low as 20 microseconds and energy as low as 30 microjoules per inference on microcontroller-class tasks ([674, Borras et al., 2022](29_references.md#source-674)). These niches are not the market of Chapter 14.

**The toolchain and the vendor record.** No quantitative source on development effort was found. AMD's Vitis AI 6.1 documentation states that its NPU "replaces the deprecated" earlier DPU architecture ([667, AMD, n.d.](29_references.md#source-667)). The vendor record (Table 6.5) is a retreat from the data-centre accelerator card: AMD's notice XCN26004 sets last-time-buy at 30 October 2026 and last deliveries on 2 April 2027 (*expected*, on the notice) ([663, AMD, 2026](29_references.md#source-663)); the V70 page says it is discontinued, without a date ([664, AMD, n.d.](29_references.md#source-664)); Microsoft recommends GPU families in place of its retiring FPGA virtual machines and gives no reason ([662, Microsoft, 2026](29_references.md#source-662)). No source opened says that Brainwave as a service was retired. These facts say that large buyers and vendors chose GPUs for data-centre inference, not that the FPGA lacks a future in the niches above.

## Proposition 6: Europe in this class

**IT4LIA at Cineca (Italy).** On 22 April 2026 EuroHPC JU signed a procurement contract, within a co-funded total budget of EUR 290 million, with E4 Computer Engineering and Dell for an AI Factory system: an NVIDIA GB200 NVL4 system and a dedicated European inference partition with SiPearl CPUs and Axelera AI inference accelerators; EuroHPC funds 50 per cent (E2) ([695, EuroHPC JU, 2026](29_references.md#source-695)). It is a public procurement of a non-GPU European accelerator in a minority role beside a GPU system, not a wafer-scale or SRAM-dataflow one; the release gives no number of accelerators, and a signature is not delivery.

**EPCC and LRZ.** The University of Edinburgh's EPCC runs four Cerebras CS-3 systems, in service from 8 April 2025, which it offers as a regional AI service for academia, public-sector bodies and companies and which the vendor says runs Cerebras Inference; the United Kingdom is in Europe but not in the European Union (E4) ([696, Cerebras Systems, 2025](29_references.md#source-696)). The Leibniz Supercomputing Centre in Garching, Germany, took a CS-2 in 2022 and made it available to researchers on 15 December 2022 by case-by-case assessment (E2) ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697)); its present status was not verified. Neither is stated to be a production service for a named public authority.

**Hosted capacity in Europe.** Groq announced in July 2025 a European footprint in Helsinki hosted by Equinix, without stating capacity (E4) ([698, Groq, 2025](29_references.md#source-698)). Cerebras announced in March 2025 an unnamed European site for the fourth quarter of 2025 ([619, Cerebras Systems, 2025](29_references.md#source-619)) and in November 2026 signed contracts for capacity in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)); whether European capacity operates was not verified. SambaNova's European capacity was not examined. For a European buyer these items concern where a service runs and who controls it (T5), not chip architecture.

**European silicon.** The European supplier of an SRAM-first accelerator in the evidence is Graphcore, a United Kingdom company whose GC200 held 900 MB of SRAM per chip; it is now a subsidiary of SoftBank, and its present product status is not stated in the sources opened (Table 6.5). In the Union, DARE (Digital Autonomy with RISC-V in Europe) runs from 1 March 2025 to 28 February 2030 with a budget of EUR 240 million, is coordinated by the Barcelona Supercomputing Centre with 38 partners from 13 countries, and develops three chiplets, among them an AI processing unit for inference (E2) ([691, EuroHPC JU, 2025](29_references.md#source-691)). Axelera AI announced a grant of up to EUR 61.6 million under DARE for its Titania inference chiplet ([692, Axelera AI, 2025](29_references.md#source-692)); in November 2026 it described Titania as a digital in-memory computing architecture with 128 GB of LPDDR6 per package, production start in Q3 2027 and customer commitments into early 2028 (E4) ([693, Axelera AI, 2026](29_references.md#source-693)). Both dates are *expected* on the company's statements; the product is announced, not shipping, and is an in-memory design of the kind Chapter 8 treats.

The search covered EuroHPC, the AI Factory procurements opened, DARE and vendor announcements, not Jülich, BSC, CSC, Swedish centres or Openchip. Within that scope Europe hosts and funds, Graphcore is the one European SRAM-first design found, and no European wafer-scale accelerator was found. For dependency (Chapter 20): a buyer who wants this class today buys it from non-European suppliers, and the sovereignty question is where the service runs, who operates it and what the exit is.

## The counter-position at its best, and what this book concludes

The strongest case for the view that SRAM-centric designs are the end state for decode runs as follows. Decode is where the tokens of reasoning and agentic workloads are spent, so per-user speed determines how long a task takes. The memory wall is a ratio that has widened for 20 years ([659, Gholami et al., 2024](29_references.md#source-659)), and SRAM removes it at its source. One independent snapshot shows the Cerebras-served model finishing a task 3.7 to 37 times faster than 13 others ([682, Artificial Analysis, 2026](29_references.md#source-682)). Cerebras is the strongest commercial case of the class, with a USD 26.1 billion backlog, an agreement for 750 MW with OpenAI and a public offering ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) and ([617, Cerebras Systems, 2026](29_references.md#source-617)). NVIDIA has licensed Groq's inference technology and built a product from it ([621, Groq, 2025](29_references.md#source-621)) and ([626, NVIDIA, 2026](29_references.md#source-626)). Capacity, the argument continues, is met by adding chips, which the designs of Table 6.2 already do.

The case is strong on speed and weaker as a statement about an end state, for three reasons that the evidence of this chapter supports. First, capacity is the vendors' own stated limit, from Cerebras's trade-off statement ([602, Lie, 2025](29_references.md#source-602)) to NVIDIA's "capacity is finite" ([624, NVIDIA, 2026](29_references.md#source-624)); the arithmetic of Table 6.2 puts a 70B-class model at 2 to 4 wafers or several hundred chips at 16 bits, before a KV cache that grows with context and users. Second, Table 6.3 shows speed bought at a higher price per task, so the choice depends on what a second of latency is worth; for bulk work the case is not made. Third, the one independent measurement separates one provider and not the class, and the Cerebras backlog is contracted, not delivered, and rests partly on one agreement. On the other side, the commercial evidence points both ways (Proposition 4), and whether SRAM capacity will grow enough to change the capacity argument is unsettled (Proposition 2). What the evidence supports is that SRAM has become the fast tier of decode for latency-sensitive work. The book's conclusion, drawn here and in the Summary, is that the end state for decode is more likely a hierarchy, with the proportion of SRAM set by the latency target and the model, and that for a given buyer fit determines the choice. That is the book's reading, held open until audited results exist.

### Across the usage modes

The demand side of this class is the series' usage modes (*AI Governance*, Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)). The right-hand column is the book's reading, not a finding of a source.

| Usage mode | Relevance of this class (the book's reading) |
|---|---|
| Mode 0 Ambient AI | None. Small embedded models run on the parts of Chapter 7. |
| Mode 1 Conversational assistants | Possible, where interactive latency is a differentiator. Where a person reads the answer, speed beyond the reader's has bounded value. |
| Mode 2 Embedded workplace assistants | Low. Calls are short and the assistant is usually a service of a larger suite whose hardware the buyer does not choose. |
| Mode 3 Agentic work tools | Strong fit in principle: sequential calls and reasoning tokens make time per task the metric, which is the metric of Table 6.3. |
| Mode 4 Built AI applications | Depends on the application's latency target; screen with the record above, then test. |
| Mode 5 Autonomous production agents | Strong fit in principle for long chains with latency budgets, with the caution that a faster loop is also a faster failure and the stop path must still run outside the system it stops (*AI Governance*, Chapter 13). |

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions, and nothing below adds a fact to the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region** has no data centre of its own, and its citizen-facing and case-handling assistants are W2 Prefill and W3 Decode at interactive latency. In its hardware demand profile HWD-NR-0601 it sets the 70B-class model of the worked example as the stretch case and records the token-ledger target TKL-NR-0601 as 20 tokens per second per user at the 95th percentile (an assumption). The screening record HWD-NR-0602 rejects nothing on speed at that target: the ceilings of the H100 (47.9) and the FPGA cards (35.1) are 2.4 and 1.8 times the target, a thin margin for upper bounds that a real stack will not reach, and the SRAM ceilings are more than four orders of magnitude above it. The decisive constraints are data residency and sovereignty rules for health and social-care records, and public procurement. European hosting is only announced or signed capacity (Helsinki, Norway, Finland), so Nordvik does not use it for records under residency rules until a European operating site, a procurement contract and an exit condition exist. It sets a review point at the next MLPerf Inference round whose submitter list includes a vendor of the class (none did in three rounds) and keeps the class as a candidate for latency-critical work only.

**Hansa Mutual** runs agents and assistants for claims and underwriting at volume in a commercial cloud inside the Union (W2 and W3), and a fixed-size inference estate in German colocation. Its hardware demand profile HWD-HM-0601 takes time per task, not tokens per second, as the metric for its agentic claims workloads, so its token-ledger target TKL-HM-0601 is stated as time per task and cost per task at stated model, precision and concurrency (targets to be set by the claims function). Table 6.2 shows what a wafer-scale or SRAM-rack design would demand of the colocation estate: two to four wafers, or one to two racks of 256 chips, per 70B-class replica before a KV cache, and rated power of the order of 100 kW for the wafers. On those inputs the class is a candidate for a latency tier bought as a service inside the Union, not for the fixed estate, and cost per claim handled, against the price per task of Table 6.3, settles whether it pays. The decision would be an AI Decision Record in Hansa's reserved range. The exit condition is this book's, not a quotation of the series: no workload may depend on a single hosted provider without a second route.

## Summary

This chapter tested T1 and T0 on the architectures that keep weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic. On **L2 Memory**, the evidence is consistent with SRAM-centric and wafer-scale designs lifting the off-chip bandwidth ceiling of **W3 Decode** at small batch: a peer-reviewed system on the previous wafer generation reports 10 to 20 times speedups over A100 clusters (E2), vendors report hundreds to thousands of tokens per second (E4), and one independent snapshot shows a Cerebras-served model finishing a task 3.7 to 37 times faster than 13 others, at the highest cost (E1). Against a like-for-like 16-bit GPU baseline the reported Cerebras speed is 2.4 to 4.7 times the four- to eight-H100 ceiling, and the SambaNova 405B figure exceeds the bound set by its own HBM specification. The snapshot measures providers, not architectures.

The price is capacity: weights alone of a 70-billion-parameter model need 2 to 4 wafers, 140 to 280 chips of the newest SRAM design or 300 to 600 of the first, and the designs of the class that sell today pair SRAM with a larger tier. Independent evidence is thin: no dedicated vendor is on the press lists of submitters of three MLPerf Inference rounds, and the rest of the record is E3 and E4. The commercial record points both ways: large contracted demand and a licence to NVIDIA on one side, continuing capital needs and discontinued FPGA cards on the other. FPGAs hold niches measured in nanoseconds and microseconds and trail per card on bandwidth, with near parity per watt on the specifications. Europe hosts, buys and funds; Graphcore in the United Kingdom is the European SRAM-first design found, with its status unknown.

For T1 the chapter's support is by argument and not by observation: fit in this class depends on batch, latency target and capacity, but no source states batch for any SRAM result, and the observation that would test T1, a batch sweep for one model on one system at stated latency, is missing. For T0 the chapter supports the thesis in part: in the Chapter 2 sense, off-chip bandwidth is no longer the layer that the reported speeds of this class approach, and what limits them is open, a physical limit of the wafer pipeline or an operating choice. Capacity limits deployable size and cost, and fabric or software may limit speed next (the book's reading). The *expected* developments, each on a company's statement, are LPX capacity for Groq's customers in 2027, CS-4 shipments and the Titania production start in Q3 2027; the *observable* test is a published, audited result from a vendor of the class. Chapter 7 turns to CPUs, NPUs and the edge, where the constraint is power and not capacity.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Cerebras Systems (n.d.).** *CS-3 and WSE-3 datasheet.* ([601, Cerebras Systems, n.d.](29_references.md#source-601))
3. **Lie, S. (2025).** *The Cerebras Wafer-Scale Architecture for Deep Learning.* Cerebras Systems. ([602, Lie, 2025](29_references.md#source-602))
4. **Cerebras Systems (2024).** *Cerebras CS-3.* ([604, Cerebras Systems, 2024](29_references.md#source-604))
5. **Cerebras Systems (2024).** *Cerebras Launches the World's Fastest AI Inference.* ([605, Cerebras Systems, 2024](29_references.md#source-605))
6. **Xie, M. et al. (2026).** *Cerebras: Faster Tokens Please.* SemiAnalysis. ([609, Xie et al., 2026](29_references.md#source-609))
7. **He, C. et al. (2025).** *WaferLLM: Large Language Model Inference at Wafer Scale.* OSDI 25. ([610, He et al., 2025](29_references.md#source-610))
8. **Cerebras Systems (2026).** *Introducing Cerebras CS-4.* ([612, Cerebras Systems, 2026](29_references.md#source-612))
9. **Cerebras Systems (2026).** *Cerebras Systems Announces Pricing of Initial Public Offering.* ([613, Cerebras Systems, 2026](29_references.md#source-613))
10. **CNBC (2026).** *AI chipmaker Cerebras files to go public after scrapping IPO plans last year.* ([614, CNBC, 2026](29_references.md#source-614))
11. **Cerebras Systems Inc. (2026).** *Form 10-Q for the quarterly period ended 30 September 2026.* SEC. ([615, Cerebras Systems Inc, 2026](29_references.md#source-615))
12. **Cerebras Systems Inc. (2026).** *Third quarter 2026 results.* SEC exhibit. ([616, Cerebras Systems Inc, 2026](29_references.md#source-616))
13. **Cerebras Systems (2026).** *OpenAI partners with Cerebras.* ([617, Cerebras Systems, 2026](29_references.md#source-617))
14. **OpenAI (2026).** *Introducing GPT-5.3-Codex-Spark.* ([618, OpenAI, 2026](29_references.md#source-618))
15. **Cerebras Systems (2025).** *Cerebras Announces Six New AI Datacenters.* ([619, Cerebras Systems, 2025](29_references.md#source-619))
16. **Groq (2025).** *Groq and Nvidia enter non-exclusive inference technology licensing agreement.* ([621, Groq, 2025](29_references.md#source-621))
17. **Abts, D. et al. (2022).** *A software-defined tensor streaming multiprocessor for large-scale machine learning.* ISCA 2022. ([622, Abts et al., 2022](29_references.md#source-622))
18. **Abts, D. et al. (2020).** *Think Fast: A Tensor Streaming Processor (TSP).* ISCA 2020. ([623, Abts et al., 2020](29_references.md#source-623))
19. **NVIDIA (2026).** *Inside NVIDIA Groq 3 LPX.* ([624, NVIDIA, 2026](29_references.md#source-624))
20. **Weidman, S. et al. (2026).** *How NVIDIA Groq 3 LPX Unlocks Ultrafast Interactivity at Long Context.* ([625, Weidman et al., 2026](29_references.md#source-625))
21. **NVIDIA (2026).** *NVIDIA Groq 3 LPX Now in Full Production.* ([626, NVIDIA, 2026](29_references.md#source-626))
22. **Groq (2026).** *Groq raises $1 billion.* ([627, Groq, 2026](29_references.md#source-627))
23. **Gupta, S. (2026).** *Letter from the CEO.* Groq. ([628, Gupta, 2026](29_references.md#source-628))
24. **Groq (2024).** *Groq LPU tops latency and throughput in benchmark.* ([629, Groq, 2024](29_references.md#source-629))
25. **Prabhakar, R. (2024).** *SN40L: SambaNova's New Language-Optimized RDU.* Hot Chips 2024. ([632, Prabhakar, 2024](29_references.md#source-632))
26. **SambaNova Systems (2024).** *SambaNova Launches The World's Fastest AI Platform.* ([633, SambaNova Systems, 2024](29_references.md#source-633))
27. **SambaNova Systems (2026).** *SambaNova Unveils Fastest Chip for Agentic AI.* ([634, SambaNova Systems, 2026](29_references.md#source-634))
28. **SambaNova Systems (2026).** *SambaNova Completes First Close of $1B Financing.* ([635, SambaNova Systems, 2026](29_references.md#source-635))
29. **Graphcore (2020).** *Introducing second generation IPU systems.* ([637, Graphcore, 2020](29_references.md#source-637))
30. **Toon, N. (2024).** *Graphcore joins SoftBank Group.* ([638, Toon, 2024](29_references.md#source-638))
31. **Graphcore (2025).** *Graphcore to invest £1bn in India.* ([639, Graphcore, 2025](29_references.md#source-639))
32. **Ganguly, A. (2023).** *Graphcore's Losses Put Its Quest To Rival Nvidia To The Test.* ([640, Ganguly, 2023](29_references.md#source-640))
33. **Tenstorrent (2026).** *Blackhole PCIe cards: specifications.* ([641, Tenstorrent, 2026](29_references.md#source-641))
34. **Tenstorrent (2026).** *Blackhole and Wormhole product listing.* ([642, Tenstorrent, 2026](29_references.md#source-642))
35. **Tenstorrent (2026).** *Tenstorrent Enables AI at Scale.* ([643, Tenstorrent, 2026](29_references.md#source-643))
36. **Tenstorrent (2026).** *Tenstorrent Announces a $1.5B Series E.* ([644, Tenstorrent, 2026](29_references.md#source-644))
37. **The Register (2025).** *Tenstorrent QuietBox tested.* ([646, The Register, 2025](29_references.md#source-646))
38. **d-Matrix (2024).** *d-Matrix Unveils Corsair.* ([647, d-Matrix, 2024](29_references.md#source-647))
39. **d-Matrix (2026).** *Corsair Enters Full Production.* ([648, d-Matrix, 2026](29_references.md#source-648))
40. **Etched (2026).** *Etched home page.* ([650, Etched, 2026](29_references.md#source-650))
41. **CNBC (2026).** *Intel partners with SambaNova after acquisition talks reportedly failed.* ([655, CNBC, 2026](29_references.md#source-655))
42. **Prabhakar, R. et al. (2024).** *SambaNova SN40L: Scaling the AI Memory Wall.* MICRO 2024. ([656, Prabhakar et al., 2024](29_references.md#source-656))
43. **Gholami, A. et al. (2024).** *AI and Memory Wall.* IEEE Micro. ([659, Gholami et al., 2024](29_references.md#source-659))
44. **Moore, S. K. (2025).** *Intel, Synopsys, TSMC All Unveil Record Memory Densities.* IEEE Spectrum. ([660, Moore, 2025](29_references.md#source-660))
45. **Fowers, J. et al. (2018).** *A Configurable Cloud-Scale DNN Processor for Real-Time AI.* ISCA 2018. ([661, Fowers et al., 2018](29_references.md#source-661))
46. **Microsoft (2026).** *NP size series retirement.* ([662, Microsoft, 2026](29_references.md#source-662))
47. **AMD (2026).** *Product Discontinuation Notice XCN26004.* ([663, AMD, 2026](29_references.md#source-663))
48. **AMD (n.d.).** *Alveo V70 product page.* ([664, AMD, n.d.](29_references.md#source-664))
49. **AMD (n.d.).** *Alveo V80 product page.* ([665, AMD, n.d.](29_references.md#source-665))
50. **AMD (n.d.).** *Vitis AI 6.1 documentation.* ([667, AMD, n.d.](29_references.md#source-667))
51. **Intel Corporation (2025).** *Form 8-K, completion of the Altera transaction.* ([669, Intel Corporation, 2025](29_references.md#source-669))
52. **Duarte, J. et al. (2018).** *Fast inference of deep neural networks in FPGAs for particle physics.* ([673, Duarte et al., 2018](29_references.md#source-673))
53. **Borras, H. et al. (2022).** *Open-source FPGA-ML codesign for the MLPerf Tiny Benchmark.* ([674, Borras et al., 2022](29_references.md#source-674))
54. **Zeng, S. et al. (2024).** *FlightLLM.* FPGA '24. ([675, Zeng et al., 2024](29_references.md#source-675))
55. **Yin, C. et al. (2025).** *TerEffic.* ([676, Yin et al., 2025](29_references.md#source-676))
56. **NVIDIA (n.d.).** *H100 Tensor Core GPU.* ([677, NVIDIA, n.d.](29_references.md#source-677))
57. **NVIDIA (n.d.).** *L4 Tensor Core GPU.* ([678, NVIDIA, n.d.](29_references.md#source-678))
58. **Gandrakota, A. (2024).** *Real-time Anomaly Detection at the L1 Trigger of CMS.* ([679, Gandrakota, 2024](29_references.md#source-679))
59. **Artificial Analysis (2026).** *Performance benchmarking methodology.* ([681, Artificial Analysis, 2026](29_references.md#source-681))
60. **Artificial Analysis (2026).** *gpt-oss-120B (high): API provider performance.* ([682, Artificial Analysis, 2026](29_references.md#source-682))
61. **MLCommons (2025).** *MLPerf Inference v5.1 results.* ([683, MLCommons, 2025](29_references.md#source-683))
62. **MLCommons (2026).** *MLPerf Inference v6.0 results.* ([684, MLCommons, 2026](29_references.md#source-684))
63. **MLCommons (2026).** *MLPerf Inference v6.1 results.* ([685, MLCommons, 2026](29_references.md#source-685))
64. **Yuan, Z. et al. (2024).** *LLM Inference Unveiled: Survey and Roofline Model Insights.* ([686, Yuan et al., 2024](29_references.md#source-686))
65. **Williams, S., Waterman, A. and Patterson, D. (2008).** *Roofline.* UCB/EECS-2008-134. ([687, Williams et al., 2008](29_references.md#source-687))
66. **EuroHPC Joint Undertaking (2025).** *DARE.* ([691, EuroHPC JU, 2025](29_references.md#source-691))
67. **Axelera AI (2025).** *Grant of up to EUR 61.6 Million.* ([692, Axelera AI, 2025](29_references.md#source-692))
68. **Axelera AI (2026).** *Axelera AI Unveils Titania Architecture.* ([693, Axelera AI, 2026](29_references.md#source-693))
69. **EuroHPC Joint Undertaking (2026).** *IT4LIA AI Factory contract.* ([695, EuroHPC JU, 2026](29_references.md#source-695))
70. **Cerebras Systems (2025).** *Cerebras Expands Cluster at the University of Edinburgh.* ([696, Cerebras Systems, 2025](29_references.md#source-696))
71. **Leibniz-Rechenzentrum (2022).** *Cerebras system at LRZ.* ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697))
72. **Groq (2025).** *Groq launches European data center footprint in Helsinki.* ([698, Groq, 2025](29_references.md#source-698))
