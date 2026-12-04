# Dataflow, wafer-scale and reconfigurable chips {#dataflow-wafer-scale-and-reconfigurable-chips}

This chapter concerns **L1 Silicon** and **L2 Memory**, and **L3 Interconnect** wherever a model is larger than one chip, for the workload classes **W3 Decode** and, at its edges, **W2 Prefill**. It asks what happens to the **binding constraint** of decode when the weights of a model move from off-chip memory into on-chip SRAM, or when the compute is rebuilt from reconfigurable logic. The chapter tests two parts of the thesis: T1 (fit beats rank) and T0 (the binding constraint moves). Every figure carries its evidence grade, **E1 Independently measured** to **E5 Estimate**, and the **token ledger** (Chapter 2) is only partly fillable for this class: tokens per second per user can be stated for a few models, while joules per token at the wall and euro per million tokens cannot be derived from any source opened for this chapter. Where the chapter derives a number itself, it says so and grades it E5.

*Research question: Do architectures that keep model weights in on-chip SRAM, stream them across a fabric, or implement them in reconfigurable logic give a buyer lower decode latency per user than HBM-based accelerators at a price in capacity and cost that the buyer can accept, and does the evidence of December 2026 support the view that SRAM-centric designs are the end state for decode?*

*Answer in brief: Only in part. SRAM-centric and wafer-scale designs remove the off-chip bandwidth limit for decode at small batch, and the one independent, provider-level measurement available shows it for one reasoning model (E1). The price is capacity: by the book's own arithmetic a 70-billion-parameter model needs 2 to 4 wafers or about 140 to 600 chips for its weights alone, and the same measurement shows the fastest provider to be the most expensive per task of those compared. Independent evidence is thin, the commercial record points to hybrids of SRAM and larger memory, and FPGAs hold niches at batch 1 but trail on bandwidth. Fit beats rank (T1 supported); the constraint moves from bandwidth to capacity and the fabric (T0 supported in part, open on what binds next).*

![Diagram of how the binding constraint of decode moves when weights move from off-chip memory into on-chip SRAM and then into a hybrid design](images/diagram_06_dataflow_memory_wall.png)

*Figure 6.1: How the binding constraint of decode moves as weights move on chip. The sequence is the book's reading of the evidence in this chapter, not a measured result.*

## Propositions and scope

The chapter argues seven propositions. Each is developed in the section named and graded as the evidence allows.

1. SRAM-centric and wafer-scale designs remove the off-chip memory wall for decode at small batch and buy single-user latency (next two sections).
2. The price is capacity: the number of chips or wafers needed to hold a stated model at stated precision (worked example).
3. Independent evidence is thin, so most figures in the class are E3 or E4 (evidence section).
4. The commercial record shows consolidation and hybridisation, which is evidence against SRAM-only as the end state, though weak evidence on its own (commercial record).
5. FPGAs win at batch 1 and in low-latency niches, and lose on bandwidth at batch, at the cost of a heavy toolchain (FPGA section).
6. Europe is mainly a buyer, host and funder in this class, not a supplier of wafer-scale or SRAM-first accelerators (Europe section).
7. Once weights sit in SRAM, memory bandwidth no longer explains the reported speeds, so another limit binds, and the sources do not say which (next section).

Not covered: Chinese designs (the evidence collected is insufficient), in-memory, analogue and photonic compute (Chapter 8), edge parts (Chapter 7), and the HBM-based GPUs and ASICs of Chapters 4 and 5, which appear only as the baseline. Training is touched only where the architecture differs (Chapter 13).

## The architectures in outline

The designs have one thesis in common: put the memory next to the arithmetic so that the arithmetic does not wait. They differ in how far they take it and in what they accept in return.

**Wafer-scale.** Cerebras builds one processor from a whole 5 nm wafer. Its datasheet specifies 46,225 mm² of silicon, 900,000 cores, 44 GB of on-chip SRAM and an aggregate memory bandwidth of 21 PB/s ([601, Cerebras Systems, n.d.](29_references.md#source-601)). The bandwidth is the sum over the memories of 900,000 cores, not a single bus, and it is available only to data already resident in SRAM. The peak AI figure of 125 PFLOPS at FP16 is a sparse figure ([601, Cerebras Systems, n.d.](29_references.md#source-601)), so it is a specification that cannot be set against dense GPU figures without saying so. A CS-3 system is rated at 27 kW maximum and is liquid cooled ([601, Cerebras Systems, n.d.](29_references.md#source-601)). The company's white paper argues that GPU data paths can consume about 100 times what DRAM supplies, so that GPUs depend on operand reuse, and names the price of its own choice plainly: the most significant trade-off of SRAM against DRAM is capacity ([602, Lie, 2025](29_references.md#source-602)). For training, weights are held outside the wafer and streamed to it layer by layer ([602, Lie, 2025](29_references.md#source-602)); the documents opened do not describe how the hosted inference service spreads a model across wafers. Cerebras says it tolerates defects through spare cores and a rerouting fabric, and publishes no defect density or wafer yield ([603, Cerebras Systems, 2026](29_references.md#source-603)).

**Tensor streaming.** Groq's first-generation processor is deterministic by design: the 2020 paper states that it eliminates reactive elements such as arbiters and caches, so that the compiler schedules every operation ([623, Abts et al., 2020](29_references.md#source-623)). The 2022 system paper gives 220 MiB of SRAM per chip, pooled into a global memory across a network of up to 10,440 chips with more than 2 TB reachable in under 3 microseconds ([622, Abts et al., 2022](29_references.md#source-622)). That is a design maximum evaluated by Groq's authors, not a deployment. The successor, marketed by NVIDIA as Groq 3 LPX after the licence described under proposition 4, has 500 MB of SRAM and 150 TB/s of on-chip bandwidth per chip, and a rack of 256 chips holds 128 GB of SRAM ([624, NVIDIA, 2026](29_references.md#source-624)). These are vendor specifications (E3). NVIDIA's own description pairs the LPX with GPUs: the LPX takes the latency-sensitive part of the decode loop, the feed-forward and expert layers, while Rubin GPUs handle prefill and decode attention, and "because on-chip SRAM capacity is finite, larger models are scaled across many interconnected LPU accelerators" ([624, NVIDIA, 2026](29_references.md#source-624)).

**Reconfigurable dataflow, with tiers.** SambaNova's SN40L is described in a peer-reviewed paper by its own engineers. Each socket has three memory tiers: 520 MiB of SRAM, 64 GiB of co-packaged HBM and up to 1.5 TiB of DDR, and a peak of 638 BF16 TFLOPS ([656, Prabhakar et al., 2024](29_references.md#source-656)). The title of the paper, *Scaling the AI Memory Wall with Dataflow and Composition of Experts*, already carries the design position: SRAM is the fast tier of a hierarchy, not the whole memory. Graphcore's second-generation IPU (GC200) held 900 MB of SRAM and 1,472 cores on the processor ([637, Graphcore, 2020](29_references.md#source-637)); the company's later history is in the commercial record.

**Many-core RISC-V and in-memory chiplets.** Tenstorrent's Blackhole cards combine 120 Tensix cores with 16 RISC-V cores, 32 GB of GDDR6 at 512 GB/s, 300 W and 664 TFLOPS peak at an 8-bit block floating-point format ([641, Tenstorrent, 2026](29_references.md#source-641)); the software stack, TT-Metalium and TT-NN, is open source under Apache 2.0 ([645, Tenstorrent, 2026](29_references.md#source-645)). Its Galaxy server holds 32 Blackhole chips, 6.2 GB of SRAM and 1 TB of DRAM ([643, Tenstorrent, 2026](29_references.md#source-643)). d-Matrix's Corsair card pairs 2 GB of what the vendor calls performance memory with up to 256 GB of off-chip capacity memory, and specifies 2,400 TFLOPS at 8 bits (peak) ([647, d-Matrix, 2024](29_references.md#source-647)); a later release describes SRAM-based compute chiplets with LPDDR5 on organic substrates ([648, d-Matrix, 2026](29_references.md#source-648)). Both designs carry a capacity tier next to the SRAM, which is the same position as SambaNova's.

The Etched company states that its first racks ship "this summer" and that it holds more than USD 1 billion in customer contracts, in an undated banner ([650, Etched, 2026](29_references.md#source-650)). The ledger has no dated delivery and no independent figure, so the chapter treats the product as announced.

## Proposition 1: SRAM removes the bandwidth limit for decode at small batch

Decode at small batch reads every weight once for each token produced, while doing about two operations per weight. Its arithmetic intensity is low, so the roofline model (proposed by Williams, Waterman and Patterson in 2008; Chapter 2 develops it) ([687, Williams et al., 2008](29_references.md#source-687)) places it under the bandwidth slope. The empirical background is a long divergence: over 20 years peak server FLOPS grew about 3.0 times every two years, DRAM bandwidth about 1.6 times and interconnect bandwidth about 1.4 times, and the authors conclude that memory bandwidth can become the dominant bottleneck for decoder models ([659, Gholami et al., 2024](29_references.md#source-659)). A survey applying the roofline model to LLM inference reads the mechanism the same way ([686, Yuan et al., 2024](29_references.md#source-686)). These E2 sources do not test any one chip.

Three kinds of evidence say that SRAM changes the outcome.

First, a peer-reviewed system on wafer-scale hardware. WaferLLM, a research system from the University of Edinburgh and Microsoft Research, ran LLM inference on a Cerebras WSE-2 and reports 10 to 20 times speedups over A100 GPU clusters running SGLang and vLLM ([610, He et al., 2025](29_references.md#source-610)). The result is E2, with three limits: it is the previous wafer generation, the baseline is an older GPU, and the authors built the system and its baselines themselves.

Second, vendor-reported speeds, all E4. At the launch of its hosted service on 27 August 2024 Cerebras reported 450 output tokens per second for Llama 3.1 70B at 16-bit weights and 1,800 for the 8B model ([605, Cerebras Systems, 2024](29_references.md#source-605)). SambaNova reported, at Hot Chips 2024, 114 tokens per second for Llama 3.1 405B at BF16 weights on 16 SN40L chips ([632, Prabhakar, 2024](29_references.md#source-632)). NVIDIA reports 3,431 output tokens per second at a 100K context for Gemma 4 31B on an LPX system it stood up in its own data centres, measured by Artificial Analysis ([625, Weidman et al., 2026](29_references.md#source-625)); the measurement is third-party, but it is reported by the vendor on a vendor-hosted system, so it stays at E4. These speeds are per user stream. They are not throughput per chip, rack or watt, and the sources do not state batch or concurrency.

Third, one independent snapshot, discussed under proposition 3.

### What the memory ceiling says, and what it does not

The following derivation is the book's own (E5) and uses cited specifications as inputs. In decode at batch 1, with the weights as the only traffic, tokens per second cannot exceed memory bandwidth divided by the bytes of weights read per token. Take a 70-billion-parameter dense model at 8-bit weights, 70 GB. An H100 SXM has a stated 3.35 TB/s of memory bandwidth and 80 GB of memory ([677, NVIDIA, n.d.](29_references.md#source-677)). Its ceiling is 3,350 GB/s divided by 70 GB, about 48 tokens per second, and the weights then leave only 10 GB for the KV cache. Serving engines raise this ceiling by sharding the model over several GPUs, each adding bandwidth and a link.

Now take the 16-bit model of 140 GB, the precision Cerebras states for its 70B result ([605, Cerebras Systems, 2024](29_references.md#source-605)), held across four WSE-3 wafers, the number SemiAnalysis reports for Llama 3 70B (E5) ([609, Xie et al., 2026](29_references.md#source-609)). Each wafer holds 35 GB and reads it at 21 PB/s, which takes 1.7 microseconds. If the four wafers worked in parallel on each token, the ceiling would be about 600,000 tokens per second; if the token passes through them one after the other, as the layers of a model do, the ceiling is about 150,000. The reported 450 tokens per second is 330 to 1,300 times lower than either. Compute does not explain the gap either: two operations per parameter make 140 GFLOP per token, so 450 tokens per second need about 63 TFLOP/s, a small fraction of one per cent of the stated sparse peak of four wafers.

This is the argument of proposition 7. When the weights are in SRAM, the bandwidth ceiling stops being the limit that the reported speeds approach. Something else binds: the sequential dependency between layers, the links between wafers, scheduling, or the software. The sources opened do not identify which, and the vendors do not publish a breakdown. The comparison is also not like with like (8-bit weights on one GPU against 16-bit weights on four wafers, vendor settings against a bound), and the reader should take it as an argument about orders of magnitude and about where the limit has moved, not as a ranking. In terms of T0, the constraint in this class has moved out of off-chip bandwidth, and what replaced it is, first, capacity (next section) and, once a model spans many chips, L3 Interconnect and the compiler.

## Proposition 2: the price is capacity

SRAM is dense in bandwidth and thin in bytes. The SemiAnalysis report states that one WSE-3 holds 44 GB of SRAM, about 6.5 times less than a 288 GB GPU or TPU package, and infers that SRAM scaling beyond 5 nm has stalled (E5; the stalled-scaling statement is the analyst's inference) ([609, Xie et al., 2026](29_references.md#source-609)). A trade-press account of ISSCC 2025 reports record SRAM block densities of 38.1 Mb/mm² for TSMC N2 and Intel 18A and says that SRAM "has been particularly difficult to shrink" (E5) ([660, Moore, 2025](29_references.md#source-660)); the ISSCC papers were not opened, so the chapter makes no claim about price per bit.

### Worked example: chips and wafers needed to hold a 70B-class model

The aim is to count the units of each design whose SRAM, taken alone, can hold the weights of a stated model. Inputs: 70 billion parameters (assumption, standing for a 70B-class dense model); 1 byte per weight at 8-bit precision, giving 70 GB, and 2 bytes at 16-bit, giving 140 GB (decimal gigabytes, 10⁹ bytes); weights only, with no KV cache, activations or overhead, which makes every count a minimum. SRAM per unit is taken from the cited specifications; 220 MiB is 230.7 MB and 520 MiB is 545.3 MB. Units needed are the weight bytes divided by the SRAM per unit, rounded up. All counts are derived (E5) from E2 to E4 inputs.

| Design (SRAM per unit) | Source | Units for 70 GB (8-bit) | Units for 140 GB (16-bit) |
|---|---|---|---|
| Cerebras WSE-3 (44 GB per wafer) | ([601, Cerebras Systems, n.d.](29_references.md#source-601)) | 2 wafers (18 GB spare) | 4 wafers (36 GB spare) |
| NVIDIA Groq 3 LP30 (500 MB per chip; rack of 256 holds 128 GB) | ([624, NVIDIA, 2026](29_references.md#source-624)) | 140 chips, within one rack | 280 chips, which needs two racks |
| Groq first-generation chip (220 MiB) | ([622, Abts et al., 2022](29_references.md#source-622)) | 304 chips | 607 chips |
| Graphcore GC200 (900 MB) | ([637, Graphcore, 2020](29_references.md#source-637)) | 78 chips | 156 chips |
| SambaNova SN40L, SRAM tier only (520 MiB) | ([656, Prabhakar et al., 2024](29_references.md#source-656)) | 129 sockets | 257 sockets |
| SambaNova SN40L, HBM tier (64 GiB) | ([656, Prabhakar et al., 2024](29_references.md#source-656)) | 2 sockets | 3 sockets |
| Tenstorrent Galaxy Blackhole, SRAM only (6.2 GB per server) | ([643, Tenstorrent, 2026](29_references.md#source-643)) | 12 servers | 23 servers |
| H100 SXM, HBM (80 GB), for comparison | ([677, NVIDIA, n.d.](29_references.md#source-677)) | 1 GPU (10 GB spare) | 2 GPUs |

*Table 6.1: Minimum units whose on-chip memory holds the weights of a 70-billion-parameter model (derived, E5; weights only).*

Four readings follow. The wafer count of 4 at 16 bits matches the analyst's statement for Llama 3 70B ([609, Xie et al., 2026](29_references.md#source-609)), which is a consistency check and not an independent confirmation, since the analyst's wafer counts exclude the KV cache by their own statement. At 405 billion parameters and 16 bits the same arithmetic gives 810 GB and at least 19 wafers (810 divided by 44 is 18.4); no vendor or independent figure for that case was found. The 8-bit counts are half the 16-bit counts only because the arithmetic is linear; whether a given chip runs a model at 8 bits without quality loss is a matter for Chapter 10, and NVIDIA states for its own measurement that testing confirmed no loss of precision or model quality ([625, Weidman et al., 2026](29_references.md#source-625)). Last, the table sets the cost in racks and floor space: four CS-3 systems at the datasheet's 27 kW maximum make 108 kW, and the rack rated at 55 kW for two systems means two racks ([601, Cerebras Systems, n.d.](29_references.md#source-601)); the multiplication is the book's. Those are rated maxima, not measured power, so joules per token cannot be stated.

The tiers of SambaNova, Tenstorrent, d-Matrix and, in its own documentation, NVIDIA's LPX tray which lists DRAM reachable through fabric expansion logic and the host CPU alongside the SRAM ([624, NVIDIA, 2026](29_references.md#source-624)), are the vendors' own answer to this table. They accept that the SRAM tier cannot hold the model.

The artefact below keeps the assumptions and the derived counts in one place, so that a buyer can change the model size or precision and re-run the screening for a workload. It is illustrative.

```yaml
# Illustrative screening record (HWD-NR-0601), Chapter 6. Inputs cited; derived values are E5.
screening_record:
  id: HWD-NR-0601
  as_of: 2026-12-04
  workload: {class: "W3 Decode", model_parameters: 70000000000, bytes_per_weight: 1, kv_cache_included: false}
  target: {tokens_per_second_per_user: 100}        # assumption, set per use case
  candidates:
    - {name: hbm_gpu_h100_sxm, memory_gb_per_unit: 80, bandwidth_gb_s_per_unit: 3350, source: 677}
    - {name: wafer_scale_wse3, memory_gb_per_unit: 44, bandwidth_gb_s_per_unit: 21000000, source: 601}
    - {name: sram_rack_lpx, memory_gb_per_unit: 128, bandwidth_gb_s_per_unit: 40000000, source: 624}
    - {name: fpga_hbm_v80, memory_gb_per_unit: 32, bandwidth_gb_s_per_unit: 820, source: 665}
  derived:                       # units = ceil(70 GB / memory); ceiling = units * bandwidth / 70 GB
    hbm_gpu_h100_sxm:  {units: 1, ceiling_tokens_s: 47.9}
    wafer_scale_wse3:  {units: 2, ceiling_tokens_s: 600000}
    sram_rack_lpx:     {units: 1, ceiling_tokens_s: 571429}
    fpga_hbm_v80:      {units: 3, ceiling_tokens_s: 35.1}
  decision_rule:
    - "A candidate whose ceiling is below the target is rejected for that target."
    - "A ceiling above the target is not a prediction; ask for a measured result at stated model, precision, context and concurrency."
    - "If the model grows or precision doubles, recompute units; if units exceed one rack, ask what the fabric binds."
  grade: E5
  review_point: "at the next generation of any candidate, or when a result is published under a stated method"
```

The ceilings assume a single stream, bandwidth fully used by the weights and a perfectly parallel read. They reject candidates at a stated unit count and do not rank the survivors: adding GPUs beyond the capacity minimum raises the ceiling, so a rejected GPU candidate is rejected at that count, not as a class. The long version, with a script that recomputes the table, is in Appendix A.

## Proposition 3: independent evidence is thin

What an outsider can check falls in five groups.

**Provider-level benchmarks (E1).** Artificial Analysis measures the speed and latency of API endpoints every 6 hours, under concurrent load, from a Google Cloud region in the United States, averaging run medians over 5 days; its workloads are of about 1,000, 10,000 and 100,000 input tokens and a multi-turn agentic case ([681, Artificial Analysis, 2026](29_references.md#source-681)). Its output speed counts reasoning tokens over the request's full duration, so it is not decode-only speed. It measures providers, not chips: the pages opened do not say which hardware a provider uses, and the attribution below to Cerebras, Groq and SambaNova hardware comes from the vendors' own material (E5). The method also measures from the United States, so it says nothing about latency to a European user.

On the page for gpt-oss-120b (high), captured on 4 December 2026 with a page state of 26 November, 14 providers are listed ([682, Artificial Analysis, 2026](29_references.md#source-682)). Table 6.2 shows eight of them.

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

*Table 6.2: Artificial Analysis provider snapshot, gpt-oss-120b (high), page state 2026-11-26, captured 2026-12-04 (E1) ([682, Artificial Analysis, 2026](29_references.md#source-682)). Time per task and cost per task refer to one Intelligence Index task; time to first answer token includes reasoning time.*

The reading is a ratio and a trade. Time per task on Cerebras is 3.7 times shorter than on Groq and SambaNova and 15.9 times shorter than on CoreWeave (book's arithmetic from the table), and the cost per task moves the other way: 0.76 against 0.0727 dollars is 10.5 times higher. Of the rows shown, the three fastest providers are the three most expensive per task. Cost here is Artificial Analysis's price-based figure, not the provider's cost, so it says what a buyer pays at list price, not what the token costs the provider (T2: price is not cost). The result holds for one reasoning model, in one snapshot of a rolling average; tokens per second per provider could not be read from the pages opened.

**Audited benchmarks (E1).** MLPerf Inference had 27 submitting organisations in v5.1 (9 September 2025) ([683, MLCommons, 2025](29_references.md#source-683)), 24 in v6.0 (1 April 2026) ([684, MLCommons, 2026](29_references.md#source-684)) and 30 in v6.1 (16 September 2026) ([685, MLCommons, 2026](29_references.md#source-685)). None of the three submitter lists names Cerebras, Groq, SambaNova, Tenstorrent or d-Matrix, and none names an FPGA vendor. The check was made against the published lists of submitters, not the results tables, and no source opened says why a vendor does not submit. The absence is a dated fact for three rounds: there is no audited, like-with-like comparison of this class with GPUs on the benchmark that the field uses for that purpose.

**Peer-reviewed measurements (E2).** WaferLLM (WSE-2, above) and the vendor-authored papers on Groq's chips ([622, Abts et al., 2022](29_references.md#source-622)) and ([623, Abts et al., 2020](29_references.md#source-623)) and SambaNova's SN40L ([656, Prabhakar et al., 2024](29_references.md#source-656)). They are valuable and they are not independent of the vendor in the case of the last three.

**Informal independent tests (E1 as graded in the ledger, with limits).** The Register reviewed Tenstorrent's QuietBox in November 2025: on one P150 card, batch-1 decode of Llama 3.3 70B (8-bit block floating point) reached about 41 per cent of the theoretical memory-bandwidth performance, Llama 3.1 8B about half, and four cards served 1.78 times the requests of one; the reviewer suspected kernels tuned for the earlier generation and called the software stack unpolished ([646, The Register, 2025](29_references.md#source-646)). One reviewer, one date, no repeatable script: it shows that the gap between a specification and a result can be large for a young software stack, and nothing more.

**Everything else (E3 and E4).** Specifications, announcements and vendor claims. These include comparisons whose baselines are not named, such as "up to 30 times faster inference than GPU systems" for the CS-4 ([612, Cerebras Systems, 2026](29_references.md#source-612)), "5X faster" and "3X lower total cost of ownership" for the SN50 ([634, SambaNova Systems, 2026](29_references.md#source-634)) and "10x faster than leading GPU systems" for video generation on Tenstorrent's Galaxy ([643, Tenstorrent, 2026](29_references.md#source-643)). The chapter does not repeat them as results. The CS-4's shipping is also unconfirmed: the company said on 18 August 2026 that first shipments begin "this quarter" and on 12 November that the CS-4 "will soon be in full production" ([612, Cerebras Systems, 2026](29_references.md#source-612)) and ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)).

## The dated record

Table 6.3 lists the products of the class with the year they became available, the figure, the grade, the source and what limits the figure. Years are of availability where a source documents it and otherwise say so; announced products are marked.

| Product | Year (available, or status) | Figure | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Graphcore Colossus MK2 (GC200) | 2020 announced; shipments planned from Q4 2020 | 900 MB SRAM, 1,472 cores | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) | Page read through a summarising tool; shipped volume not verified |
| Groq first-generation chip | 2024 (GroqCloud, earliest documented, February) | 220 MiB SRAM per chip; design maximum 10,440 chips | E2 | ([622, Abts et al., 2022](29_references.md#source-622)), ([629, Groq, 2024](29_references.md#source-629)) | Authors from Groq; maximum is a design, not a deployment |
| Cerebras CS-3 (WSE-3) | 2024 (vendor: shipping from 12 March) | 44 GB SRAM, 21 PB/s, 125 PFLOPS FP16 sparse peak, 27 kW max per system | E3 | ([601, Cerebras Systems, n.d.](29_references.md#source-601)), ([604, Cerebras Systems, 2024](29_references.md#source-604)) | Peak with sparsity; shipping is the vendor's statement |
| Cerebras Inference, Llama 3.1 70B, 16-bit | 2024 (service opened 27 August) | 450 output tokens/s per user | E4 | ([605, Cerebras Systems, 2024](29_references.md#source-605)) | Vendor settings; no batch or concurrency |
| Cerebras on gpt-oss-120b (high) | Snapshot, page state 2026-11-26 | 0.9 min per task against 3.3 to 32.9 for 13 other providers | E1 | ([682, Artificial Analysis, 2026](29_references.md#source-682)), ([681, Artificial Analysis, 2026](29_references.md#source-681)) | One reasoning model; provider level; hardware not stated by the benchmarker |
| SambaNova SN40L | 2024 (SambaNova Cloud opened 10 September) | 520 MiB SRAM, 64 GiB HBM, 1.5 TiB DDR; 638 BF16 TFLOPS peak; 405B at 114 tokens/s on 16 chips | E2 (paper), E4 (speed) | ([656, Prabhakar et al., 2024](29_references.md#source-656)), ([632, Prabhakar, 2024](29_references.md#source-632)), ([633, SambaNova Systems, 2024](29_references.md#source-633)) | Vendor-run; HBM bandwidth given as 1.8 TB/s in the paper's table and about 2 TB/s in its text |
| NVIDIA Groq 3 LPX | Announced "in full production" 2026-08-24 | 500 MB SRAM, 150 TB/s per chip; rack of 256 chips, 128 GB; 3,431 tokens/s on Gemma 4 31B at 100K context | E3 (spec), E4 (speed) | ([624, NVIDIA, 2026](29_references.md#source-624)), ([625, Weidman et al., 2026](29_references.md#source-625)), ([626, NVIDIA, 2026](29_references.md#source-626)) | Rack 315 PFLOPS against 16 trays of 19.2 PFLOPS (307) in the same page; customer service not shown |
| SambaNova SN50 | Announced 2026-02-24, "later this year" | "5X faster", "3X lower total cost of ownership" (vendor) | E4 | ([634, SambaNova Systems, 2026](29_references.md#source-634)) | No named baseline; not shown as shipped |
| Cerebras CS-4 | Announced 2026-08-18 | Up to 10 times throughput per watt of CS-3 (vendor) | E4 | ([612, Cerebras Systems, 2026](29_references.md#source-612)), ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) | No wattage or SRAM stated; shipment unconfirmed |
| Tenstorrent Blackhole p150a | On sale 2026-12-04 | 32 GB GDDR6, 664 TFLOPS BLOCKFP8 peak, 300 W, USD 1,399 list | E3 | ([641, Tenstorrent, 2026](29_references.md#source-641)), ([642, Tenstorrent, 2026](29_references.md#source-642)) | Shop list price at one date; independent test reached 41 per cent of peak bandwidth performance (E1, informal) ([646, The Register, 2025](29_references.md#source-646)) |
| d-Matrix Corsair | Sampling from 2024; planned Q2 2025; "full production" announced 2026-06-09 | 2,400 TFLOPS 8-bit peak; 2 GB performance memory, up to 256 GB capacity memory | E3, E4 | ([647, d-Matrix, 2024](29_references.md#source-647)), ([648, d-Matrix, 2026](29_references.md#source-648)) | General availability not established; planned date missed |
| Etched (rack-scale product) | "First racks ship this summer", undated | None verified | E4 | ([650, Etched, 2026](29_references.md#source-650)) | No dated delivery, no independent figure |

*Table 6.3: Dated record of SRAM-centric, wafer-scale and dataflow products (as of 2026-12-04). The links in the source column are to the bibliography entries listed under Sources.*

## Proposition 4: the commercial record shows consolidation and hybridisation

Technical merit and commercial outcome are different things, and a company can fail with a sound design. The commercial record is nevertheless evidence about what buyers and investors did with the architecture, and it is dated. Table 6.4 sets it out.

| Date | Event | Grade | Source |
|---|---|---|---|
| 2020-07-15 | Graphcore announces the GC200 IPU and M2000 | E3 | ([637, Graphcore, 2020](29_references.md#source-637)) |
| 2023-10-19 | Press reports Graphcore's 2022 accounts: revenue USD 2.7 million, pre-tax loss USD 204.6 million, a "material uncertainty" over going concern | E5 | ([640, Ganguly, 2023](29_references.md#source-640)) |
| 2024-07-11 | Graphcore announces its acquisition by SoftBank Group; it becomes a wholly owned subsidiary; price undisclosed | E4 | ([638, Toon, 2024](29_references.md#source-638)) |
| 2025-09-12 | Intel closes the sale of 51 per cent of Altera to Silver Lake (equity value of the 51 per cent about USD 3.3 billion) | E2 | ([669, Intel Corporation, 2025](29_references.md#source-669)) |
| 2025-12-24 | Groq announces a non-exclusive licence of its inference technology to NVIDIA; its founder, president and other staff join NVIDIA; Groq continues with a new chief executive | E4 | ([621, Groq, 2025](29_references.md#source-621)) |
| 2026-01-14 | OpenAI and Cerebras announce a multi-year agreement for 750 MW of Cerebras systems | E4 | ([617, Cerebras Systems, 2026](29_references.md#source-617)) |
| 2026-02-24 | SambaNova announces the SN50, a Series E of USD 350 million or more and a collaboration with Intel; Intel's reported acquisition talks (about USD 1.6 billion) had not produced an acquisition | E4, E5 | ([634, SambaNova Systems, 2026](29_references.md#source-634)), ([655, CNBC, 2026](29_references.md#source-655)) |
| 2026-04-27 | AMD notice XCN26004 discontinues the Alveo U50, the VCK5000 and the Varium C1100 with no direct replacement | E3 | ([663, AMD, 2026](29_references.md#source-663)) |
| 2026-05-13 | Cerebras prices its initial public offering at USD 185 per share, after withdrawing an earlier filing in October 2025 | E4, E5 | ([613, Cerebras Systems, 2026](29_references.md#source-613)), ([614, CNBC, 2026](29_references.md#source-614)) |
| 2026-06-09 | d-Matrix announces Corsair "in full production" | E4 | ([648, d-Matrix, 2026](29_references.md#source-648)) |
| 2026-07-08 | SambaNova announces the first close of a USD 1 billion Series F at USD 11 billion post-money | E4 | ([635, SambaNova Systems, 2026](29_references.md#source-635)) |
| 2026-08-17 | Groq announces that the continuing company raised USD 1 billion in summer 2026 | E4 | ([627, Groq, 2026](29_references.md#source-627)) |
| 2026-08-24 | NVIDIA announces the Groq 3 LPX "now in full production" | E4 | ([626, NVIDIA, 2026](29_references.md#source-626)) |
| 2026-10-19 | Tenstorrent announces a USD 1.5 billion Series E at USD 6.2 billion | E4 | ([644, Tenstorrent, 2026](29_references.md#source-644)) |
| 2026-11-12 | Cerebras reports Q3 revenue of USD 210.8 million and USD 26.1 billion of remaining performance obligations | E2 | ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)) |
| 2027-05-31 | Microsoft retires the Azure NP-series FPGA virtual machines (scheduled) | E3 | ([662, Microsoft, 2026](29_references.md#source-662)) |

*Table 6.4: Dated commercial record of the class (as of 2026-12-04). Funding and valuation figures are company statements.*

Three observations follow from it, each limited by its source.

**Contracts are large, and mostly contracted or announced, not delivered.** Cerebras reports contracted backlog of USD 26.1 billion and 700 gross megawatts of data-centre capacity secured for delivery by the end of 2027, with signed contracts for additional capacity in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)); the filing for the quarter ended 30 September 2026 reports USD 72.4 million of revenue from OpenAI in the quarter and 750 MW of inference capacity that OpenAI is contractually committed to purchase ([615, Cerebras Systems Inc, 2026](29_references.md#source-615)). Backlog is not delivered capacity, and the filings opened do not say how much of the 750 MW has been delivered; OpenAI's own page on a research-preview model served on Cerebras hardware notes limited access and queuing while capacity ramps ([618, OpenAI, 2026](29_references.md#source-618)).

**The SRAM idea has been absorbed by the incumbent, with HBM kept beside it.** The Groq transaction is a licence plus hiring, not a purchase of the company, on Groq's own wording ([621, Groq, 2025](29_references.md#source-621)). In August 2026 Groq's release speaks of the prior company having exited to NVIDIA "for $17 billion" ([627, Groq, 2026](29_references.md#source-627)); the December 2025 announcement gives no terms, and no primary statement of the price from NVIDIA was found, so the figure is Groq's characterisation and not a verified price. The product that came out of it pairs the SRAM chip with HBM-based GPUs ([624, NVIDIA, 2026](29_references.md#source-624)), and Groq's chief executive wrote on 2 December 2026 that the company, a cloud operator of about 54 MW of live capacity by its own count, will expand with NVIDIA Groq 3 LPX and Vera Rubin systems in 2027 ([628, Gupta, 2026](29_references.md#source-628)). That plan is *expected*, with the company's letter as its basis; the boundary of "live capacity" is not defined.

**The independent start-ups have been financed, absorbed or have pivoted.** Graphcore, after the going-concern warning that the press reported, became a subsidiary of SoftBank ([638, Toon, 2024](29_references.md#source-638)) and announced in October 2025 up to GBP 1 billion over ten years for an engineering campus in Bengaluru, without naming a product ([639, Graphcore, 2025](29_references.md#source-639)); whether the IPU architecture continues is not stated in the sources opened. SambaNova's acquisition by Intel was reported, not confirmed by either company, and did not happen ([655, CNBC, 2026](29_references.md#source-655)); Intel instead joined the Series E. d-Matrix planned availability of Corsair for Q2 2025 ([647, d-Matrix, 2024](29_references.md#source-647)) and announced full production in June 2026 ([648, d-Matrix, 2026](29_references.md#source-648)). In its release d-Matrix cites a test by a third party in which Corsair on decode, paired with GPUs on prefill, cut a 24-second baseline to under two seconds ([648, d-Matrix, 2026](29_references.md#source-648)): vendor-reported (E4), and again a hybrid.

Read together, the record shows that NVIDIA has built a licensed SRAM-centric part into a system that keeps HBM-based GPUs, that several designs carry a larger memory tier, and that the independent companies of the class have needed continuing capital or a larger owner. It does not show that SRAM-only is technically unsound; a licence can be taken because the design is valuable. The commercial record supports proposition 4 as a statement of what happened, and its weight against SRAM-only as the end state rests on the technical argument of proposition 2 and on the vendors' own statements that capacity is finite.

## Proposition 5: FPGAs win at batch 1 and in niches, and lose on bandwidth at batch

A field-programmable gate array is reconfigurable logic: the buyer, or the vendor's toolchain, wires the arithmetic and the memory paths to fit one model, and can change them after delivery. This gives low and predictable latency at batch 1 and freedom of numerical format, and it gives up clock rate, area efficiency and, for the current devices, memory bandwidth.

**What the best evidence shows.** Microsoft's Brainwave NPU on a Stratix 10 FPGA reported more than an order of magnitude lower latency and higher throughput than a Titan Xp GPU on large recurrent networks at batch 1; the largest GRU ran at 74.8 per cent of peak on the FPGA and 3.3 per cent on the GPU ([661, Fowers et al., 2018](29_references.md#source-661)). It is a peer-reviewed paper (E2) by the system's vendor, on pre-production silicon, on RNN layers and not transformers, with the FPGA in block floating point (48.0 peak TFLOPS) and the GPU in float32 (12.1): not equal precision. FlightLLM (FPGA 2024) is the nearest peer-reviewed study of LLM decode: on an Alveo U280 it reports 6.7, 4.6, 6.0 and 4.2 times the tokens per joule of V100S-naive, A100-naive, V100S-optimised and A100-optimised for OPT-6.7B at batch 1 (E2) ([675, Zeng et al., 2024](29_references.md#source-675)). The method matters: the FPGA ran a compressed model with an average of 3.5-bit weights and a custom compiler, power came from the FPGA board utility against a GPU profiler so the boundaries differ, and the GPUs are parts of 2020 and earlier. The paper also states that the advantage shrinks as batch grows, attributing it to the GPUs' greater memory bandwidth and compute resources, and that a naive mapping on the U280 reached only 70 per cent of the V100S's performance ([675, Zeng et al., 2024](29_references.md#source-675)). Its result for a Versal part is simulated, not measured. A preprint reports 727 tokens per second at 46 W for a ternary-quantised 2.7B model on an FPGA design (E4) ([676, Yin et al., 2025](29_references.md#source-676)); the model differs from the baseline's, so it shows what is possible when a model is rebuilt for the device and not a like-for-like energy per token.

**What the specifications say about batch.** The book's arithmetic from vendor specifications (E5) puts the gap in bandwidth. In the 75 W inference-card class the discontinued Alveo V70 has 76.8 GB/s of external memory bandwidth against 300 GB/s for the NVIDIA L4, a ratio of 3.9, at a peak of 404 against 485 INT8 TOPS, a ratio of 1.2, both with sparsity ([664, AMD, n.d.](29_references.md#source-664)) and ([678, NVIDIA, n.d.](29_references.md#source-678)). In the HBM class the Alveo V80 has 820 GB/s against 3,350 GB/s for the H100 SXM, a ratio of 4.1, at 190 W against 700 W, which is 4.3 against 4.8 GB/s per watt ([665, AMD, n.d.](29_references.md#source-665)) and ([677, NVIDIA, n.d.](29_references.md#source-677)). The V70's 47.6 TB/s is internal memory and not comparable with GPU HBM. Decode at larger batch is bound by the bandwidth to the weights, so the gap in bandwidth, and not in peak operations, limits FPGA cards. No verified list price for any of these cards was found, so the claim that FPGAs trail on throughput per euro at batch rests on bandwidth alone and is not shown in euros.

**Where FPGAs are the right part.** Latency measured in nanoseconds is a different market. Small neural networks built with hls4ml for particle-physics triggers reach latencies on the scale of 100 ns ([673, Duarte et al., 2018](29_references.md#source-673)), and a CMS anomaly-detection model was tested in the FPGAs of the Global Trigger test crate during Run 3, where the decision has a 50 ns budget ([679, Gandrakota, 2024](29_references.md#source-679)). In MLPerf Tiny-era work, FPGA designs built with open-source workflows reached latencies as low as 20 microseconds and energy as low as 30 microjoules per inference on microcontroller-class tasks ([674, Borras et al., 2022](29_references.md#source-674)) (a workshop paper by the toolchain's developers, so E2 and not the audited table). AMD's Alveo UL3524 for electronic trading specifies under 3 ns of transceiver latency ([671, AMD, 2023](29_references.md#source-671)), a network-path figure and not a model result. These niches are real and are not the market of Chapter 14.

**The toolchain and the commercial record.** No quantitative source on development effort was found, and the chapter does not invent one. There is evidence of churn: AMD's Vitis AI 6.1 documentation states that its NPU "replaces the deprecated" earlier DPU architecture ([667, AMD, n.d.](29_references.md#source-667)). The vendor record is of retreat from the data-centre accelerator card: AMD's notice XCN26004 of 27 April 2026 discontinues three cards with no direct replacement, with last-time-buy on 30 October 2026 and last deliveries on 2 April 2027 ([663, AMD, 2026](29_references.md#source-663)); the V70 page says it is discontinued, without a date ([664, AMD, n.d.](29_references.md#source-664)); Microsoft will retire the Azure NP-series FPGA virtual machines on 31 May 2027 and recommends GPU families in their place ([662, Microsoft, 2026](29_references.md#source-662)) (the retirement is *expected* on Microsoft's schedule, and the page gives no reason). Intel sold 51 per cent of Altera to Silver Lake ([669, Intel Corporation, 2025](29_references.md#source-669)). No source opened says that Brainwave as a service was retired, and the chapter makes no such claim. These facts say that the large buyers and vendors chose GPUs for data-centre inference; they do not say that the FPGA is without a future in the niches above.

## Proposition 6: Europe in this class

The section says what each European item is and is not.

**IT4LIA at Cineca (Italy).** On 22 April 2026 EuroHPC JU signed a contract of EUR 290 million with E4 Computer Engineering and Dell for an AI Factory system: an NVIDIA GB200 NVL4 system and a dedicated European inference partition with SiPearl CPUs and Axelera AI inference accelerators; EuroHPC funds 50 per cent (E2) ([695, EuroHPC JU, 2026](29_references.md#source-695)). It is a public procurement of a non-GPU European accelerator, in a minority role beside a GPU system. It is not a wafer-scale or SRAM-dataflow procurement, the release gives no number of accelerators, and a signature is not delivery. No wafer-scale or SRAM-dataflow system was found in the AI Factory procurements opened.

**EPCC and LRZ.** The University of Edinburgh's EPCC runs four Cerebras CS-3 systems, in service from 8 April 2025, which double the capacity of two earlier CS-2 systems; the source is the vendor's release, and the United Kingdom is in Europe but not in the European Union (E4) ([696, Cerebras Systems, 2025](29_references.md#source-696)). The Leibniz Supercomputing Centre in Garching, Germany, took a CS-2 in 2022 and made it available to researchers on 15 December 2022 by case-by-case assessment (E2) ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697)); its present status was not verified. They are research systems, bought by public bodies for science; neither is a production inference service for a public authority.

**Hosted capacity in Europe.** Groq announced in July 2025 a European data-centre footprint in Helsinki hosted by Equinix, to serve GroqCloud with lower latency and data governance, without stating its capacity (E4) ([698, Groq, 2025](29_references.md#source-698)). Cerebras announced in March 2025 a European site for the fourth quarter of 2025 without naming it ([619, Cerebras Systems, 2025](29_references.md#source-619)), and reported in November 2026 signed contracts for capacity in Norway and Finland ([616, Cerebras Systems Inc, 2026](29_references.md#source-616)); whether European capacity is operating was not verified. The South Korean FuriosaAI began fielding its RNGD cards at an Equinix site in Lisbon in July 2026 (E5) ([652, The Register, 2026](29_references.md#source-652)); the RNGD carries 48 GB of HBM3 at 1.5 TB/s and 256 MB of SRAM at 180 W ([651, FuriosaAI, 2026](29_references.md#source-651)), so it is an HBM design and a counter-example to SRAM-only, not a dataflow-SRAM part. For a European buyer these items are about where a service runs and under whose control, which is a question of data residency and dependency (T5) and not of chip architecture.

**European silicon.** DARE (Digital Autonomy with RISC-V in Europe) runs from 1 March 2025 to 28 February 2030 with a budget of EUR 240 million, is coordinated by the Barcelona Supercomputing Centre with 38 partners from 13 countries, and develops three chiplets, among them an AI processing unit for inference (E2) ([691, EuroHPC JU, 2025](29_references.md#source-691)). Axelera AI announced a grant of up to EUR 61.6 million under DARE for its Titania inference chiplet, with deployment targeted for 2028 ([692, Axelera AI, 2025](29_references.md#source-692)); in November 2026 it described Titania as a digital in-memory computing architecture with 128 GB of LPDDR6 per package, production start in Q3 2027 and customer commitments into early 2028 (E4) ([693, Axelera AI, 2026](29_references.md#source-693)). Both dates are *expected* on the company's statements; the product is announced, not shipping. It is an in-memory design of the kind Chapter 8 treats, not wafer-scale or dataflow. SiPearl's Rhea1 is a CPU, not an accelerator, with first samples delivered to Bull on 22 September 2026 ([690, Bull, 2026](29_references.md#source-690)). VSORA's Jotunn8 reached tape-out in October 2025 with 288 GB of HBM3e ([694, VSORA, 2025](29_references.md#source-694)); no shipment or result was found, and it is not SRAM-centric. For FPGAs, the French NanoXplore announced in January 2026 that its NG-ULTRA, on STMicroelectronics 28 nm FD-SOI, is the first product qualified to ESCC 9030, a space-grade standard (E4) ([672, NanoXplore, 2026](29_references.md#source-672)); it is not an inference product. CERN's CMS experiment is the FPGA inference user cited above.

The pattern is plain. Europe hosts and funds, and Axelera is being funded to supply an in-memory inference chiplet for 2027 to 2028; no European wafer-scale or SRAM-first accelerator was found, and the European procurement opened for this chapter gives such a part a minor role. That serves the book's argument on dependency in Chapter 20: a buyer who wants this class today buys it from non-European suppliers, through a service or an installation, and the sovereignty question is where the service runs, who operates it and what the exit is.

## The counter-position at its best, and what this book concludes

The strongest case for the view that SRAM-centric designs are the end state for decode runs as follows. Decode is where the tokens of reasoning and agentic workloads are spent, and Artificial Analysis counts reasoning tokens in its speed ([681, Artificial Analysis, 2026](29_references.md#source-681)), so per-user speed decides how long a task takes. The memory wall is a ratio that has widened for 20 years ([659, Gholami et al., 2024](29_references.md#source-659)), and SRAM removes it at its source. The one independent measurement shows a provider on this hardware finishing an Intelligence Index task 3.7 to 37 times faster than 13 others ([682, Artificial Analysis, 2026](29_references.md#source-682)). OpenAI announced an agreement for 750 MW of Cerebras systems ([617, Cerebras Systems, 2026](29_references.md#source-617)). NVIDIA has licensed the SRAM design and built a product from it ([621, Groq, 2025](29_references.md#source-621)) and ([626, NVIDIA, 2026](29_references.md#source-626)). The argument continues that capacity is met by adding chips, which the designs of Table 6.1 already do.

The case is strong on speed and weaker as a statement about an end state, for four reasons that the evidence in this chapter supports. First, capacity is the vendors' own stated limit, from Cerebras's trade-off statement ([602, Lie, 2025](29_references.md#source-602)) to NVIDIA's "capacity is finite" ([624, NVIDIA, 2026](29_references.md#source-624)); the arithmetic of Table 6.1 puts a 70B-class model at 2 to 4 wafers or several hundred chips at 16 bits, before a KV cache that grows with context and users. Second, SRAM scaling is slow: the analyst's inference and the trade-press account of record densities both point to modest gains (both E5) ([609, Xie et al., 2026](29_references.md#source-609)) and ([660, Moore, 2025](29_references.md#source-660)), and the book makes no claim beyond that. Third, the price evidence in Table 6.2 shows speed purchased at a higher price per task, so the choice depends on what a second of latency is worth to the workload; at bulk or batch tiers the case is not made. Fourth, the designs that survive commercially keep a second tier: SambaNova's HBM and DDR, Tenstorrent's GDDR6 and DRAM, d-Matrix's off-chip capacity memory, NVIDIA's pairing of LPX with HBM GPUs. What the evidence supports is that SRAM has become the fast tier of decode for latency-sensitive work. The book's conclusion, drawn here and in the Summary, is that the end state for decode is a hierarchy, with the proportion of SRAM set by the latency target and the model, and that for a given buyer fit decides.

### Across the usage modes

The demand side of this class is the series' usage modes (*AI Governance*, Chapter 2) ([2, Nordqvist, 2026](29_references.md#source-2)). Per-user decode speed matters most where one request holds a person or a process waiting on a long chain of tokens.

| Usage mode | Relevance of this class |
|---|---|
| Mode 0 Ambient AI | None. Small embedded models run on the parts of Chapter 7. |
| Mode 1 Conversational assistants | Possible, where interactive latency is a differentiator. Where a person reads the answer, speed beyond the reader's has bounded value (the book's reading), so capacity and price decide. |
| Mode 2 Embedded workplace assistants | Low. Calls are short and the assistant is usually a service of a larger suite whose hardware the buyer does not choose. |
| Mode 3 Agentic work tools | Strong fit in principle: sequential calls and reasoning tokens make time per task the metric, which is the metric of Table 6.2. |
| Mode 4 Built AI applications | Depends on the application's latency target; screen with the record above, then test. |
| Mode 5 Autonomous production agents | Strong fit for long chains with latency budgets, with the caution that a faster loop is also a faster failure and the stop path must still run outside the system it stops (*AI Governance*, Chapter 13). |

### Nordvik Region and Hansa Mutual

*Illustrative; the figures are assumptions, and nothing below adds a fact to the profiles in `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region** has no data centre of its own, and its citizen-facing and case-handling assistants are W2 Prefill and W3 Decode at interactive latency. In its hardware demand profile HWD-NR-0601 it sets the 70B-class model of the worked example as the stretch case and records the token-ledger target TKL-NR-0601 as 20 tokens per second per user at the 95th percentile (an assumption). The screening record rejects nothing on speed, because the target is far below every ceiling. The decisive constraints are two: data residency and sovereignty rules for health and social-care records, and public procurement. The class offers European hosting only as announced or signed capacity (Helsinki, Norway and Finland), so Nordvik does not take this class for records subject to residency rules until a European operating site, a contract under public procurement and an exit condition exist. It sets a review point at the next published MLPerf Inference round that includes a vendor of the class (none did in three rounds), and keeps the class in the register as a candidate for latency-critical work only.

**Hansa Mutual** runs agents and assistants for claims and underwriting at volume in a commercial cloud inside the Union (W2 and W3), and a fixed-size inference estate in German colocation. Its hardware demand profile HWD-HM-0601 notes that time per task, not tokens per second, is the metric for its agentic claims workloads, and its token-ledger target TKL-HM-0601 is therefore stated as time per task and cost per task at stated model, precision and concurrency (targets to be set by the claims function). The capacity table shows what a wafer-scale or SRAM-rack design would demand of the colocation estate: two to four wafers, or one to two racks of 256 chips, per 70B-class replica before a KV cache, and rated power of the order of 100 kW for the wafers. On those inputs the class is a candidate for a latency tier bought as a service inside the Union, not for the fixed estate, and cost per claim handled, set against the price per task of Table 6.2, decides whether the faster tier pays. The decision would be recorded as an AI Decision Record in Hansa's reserved range, and the exit condition is the one of the series: no workload may depend on a single hosted provider without a second route.

## Summary

This chapter tested T1 and T0 on the architectures that keep weights in on-chip SRAM, stream them across a fabric or implement them in reconfigurable logic. On **L2 Memory**, SRAM-centric and wafer-scale designs remove the off-chip bandwidth limit of **W3 Decode** at small batch: a peer-reviewed system on the previous wafer generation reports 10 to 20 times speedups over A100 clusters (E2), vendors report hundreds to thousands of tokens per second per user (E4), and the one independent, provider-level snapshot shows a Cerebras-served model finishing a task 3.7 to 37 times faster than the others compared, at the highest cost per task of the rows shown (E1). The book's own arithmetic (E5) shows why that is not the whole story: with weights in SRAM the bandwidth ceiling lies two to three orders of magnitude above the reported speeds, so another limit binds, and the sources do not say which.

The price is capacity, and it is visible in the arithmetic: weights alone of a 70-billion-parameter model need 2 to 4 wafers, about 140 to 280 chips of the newest SRAM design or 300 to 600 of the first, and the designs that have lasted keep a second memory tier. Independent evidence is thin: none of the dedicated vendors appeared among the submitters of three consecutive MLPerf Inference rounds, and the rest of the record is E3 and E4. The commercial record, a licence to NVIDIA, absorptions, financing and discontinued FPGA cards, is consistent with hybridisation and weak as proof on its own. FPGAs hold niches measured in nanoseconds and microseconds and trail on bandwidth at batch. Europe hosts, buys and funds, and supplies no wafer-scale or SRAM-first accelerator on the evidence collected.

For T1 the chapter supports the thesis: the fit of this class depends on batch, latency target and capacity, and it fits latency-sensitive decode at small batch and fails on capacity and, in the price evidence available, on cost per task. For T0 the chapter supports the thesis in part: the binding constraint moves from off-chip bandwidth to capacity and then to the fabric and the compiler, and the last step is open for want of evidence. The *expected* developments that would change the picture, each dependent on a company's statement, are the delivery of the Groq 3 LPX capacity to customers in 2027, the CS-4 shipments and the Titania production start in the third quarter of 2027; the *observable* test is a published, audited result from a vendor of this class. Chapter 7 turns to CPUs, NPUs and the edge, where the constraint is power and not capacity.

## Sources

1. **Nordqvist, G. (2026).** *AI Governance: Governing Artificial Intelligence in European Enterprises and Public Authorities.* The Transformed Architecture, Book 2. ([2, Nordqvist, 2026](29_references.md#source-2))
2. **Cerebras Systems (n.d.).** *CS-3 and WSE-3 datasheet.* ([601, Cerebras Systems, n.d.](29_references.md#source-601))
3. **Lie, S. (2025).** *The Cerebras Wafer-Scale Architecture for Deep Learning.* Cerebras Systems. ([602, Lie, 2025](29_references.md#source-602))
4. **Cerebras Systems (2026).** *How Cerebras Solved the Wafer-Scale Yield Challenge.* ([603, Cerebras Systems, 2026](29_references.md#source-603))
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
36. **Tenstorrent (2026).** *Tenstorrent Enables AI at Scale.* ([643, Tenstorrent, 2026](29_references.md#source-643))
37. **Tenstorrent (2026).** *Tenstorrent Announces a $1.5B Series E.* ([644, Tenstorrent, 2026](29_references.md#source-644))
38. **Tenstorrent (2026).** *tt-metal: TT-Metalium and TT-NN.* ([645, Tenstorrent, 2026](29_references.md#source-645))
39. **The Register (2025).** *Tenstorrent QuietBox tested.* ([646, The Register, 2025](29_references.md#source-646))
40. **d-Matrix (2024).** *d-Matrix Unveils Corsair.* ([647, d-Matrix, 2024](29_references.md#source-647))
41. **d-Matrix (2026).** *Corsair Enters Full Production.* ([648, d-Matrix, 2026](29_references.md#source-648))
42. **Etched (2026).** *Etched home page.* ([650, Etched, 2026](29_references.md#source-650))
43. **FuriosaAI (2026).** *RNGD: product page.* ([651, FuriosaAI, 2026](29_references.md#source-651))
44. **The Register (2026).** *South Korean chip startup FuriosaAI invades European datacenters.* ([652, The Register, 2026](29_references.md#source-652))
45. **CNBC (2026).** *Intel partners with SambaNova after acquisition talks reportedly failed.* ([655, CNBC, 2026](29_references.md#source-655))
46. **Prabhakar, R. et al. (2024).** *SambaNova SN40L: Scaling the AI Memory Wall.* MICRO 2024. ([656, Prabhakar et al., 2024](29_references.md#source-656))
47. **Gholami, A. et al. (2024).** *AI and Memory Wall.* IEEE Micro. ([659, Gholami et al., 2024](29_references.md#source-659))
48. **Moore, S. K. (2025).** *Intel, Synopsys, TSMC All Unveil Record Memory Densities.* IEEE Spectrum. ([660, Moore, 2025](29_references.md#source-660))
49. **Fowers, J. et al. (2018).** *A Configurable Cloud-Scale DNN Processor for Real-Time AI.* ISCA 2018. ([661, Fowers et al., 2018](29_references.md#source-661))
50. **Microsoft (2026).** *NP size series retirement.* ([662, Microsoft, 2026](29_references.md#source-662))
51. **AMD (2026).** *Product Discontinuation Notice XCN26004.* ([663, AMD, 2026](29_references.md#source-663))
52. **AMD (n.d.).** *Alveo V70 product page.* ([664, AMD, n.d.](29_references.md#source-664))
53. **AMD (n.d.).** *Alveo V80 product page.* ([665, AMD, n.d.](29_references.md#source-665))
54. **AMD (n.d.).** *Vitis AI 6.1 documentation.* ([667, AMD, n.d.](29_references.md#source-667))
55. **Intel Corporation (2025).** *Form 8-K, completion of the Altera transaction.* ([669, Intel Corporation, 2025](29_references.md#source-669))
56. **AMD (2023).** *AMD Unveils Purpose-Built, FPGA-Based Accelerator for Electronic Trading.* ([671, AMD, 2023](29_references.md#source-671))
57. **NanoXplore (2026).** *NanoXplore and STMicroelectronics deliver European FPGA for space missions.* ([672, NanoXplore, 2026](29_references.md#source-672))
58. **Duarte, J. et al. (2018).** *Fast inference of deep neural networks in FPGAs for particle physics.* ([673, Duarte et al., 2018](29_references.md#source-673))
59. **Borras, H. et al. (2022).** *Open-source FPGA-ML codesign for the MLPerf Tiny Benchmark.* ([674, Borras et al., 2022](29_references.md#source-674))
60. **Zeng, S. et al. (2024).** *FlightLLM.* FPGA '24. ([675, Zeng et al., 2024](29_references.md#source-675))
61. **Yin, C. et al. (2025).** *TerEffic.* ([676, Yin et al., 2025](29_references.md#source-676))
62. **NVIDIA (n.d.).** *H100 Tensor Core GPU.* ([677, NVIDIA, n.d.](29_references.md#source-677))
63. **NVIDIA (n.d.).** *L4 Tensor Core GPU.* ([678, NVIDIA, n.d.](29_references.md#source-678))
64. **Gandrakota, A. (2024).** *Real-time Anomaly Detection at the L1 Trigger of CMS.* ([679, Gandrakota, 2024](29_references.md#source-679))
65. **Artificial Analysis (2026).** *Performance benchmarking methodology.* ([681, Artificial Analysis, 2026](29_references.md#source-681))
66. **Artificial Analysis (2026).** *gpt-oss-120B (high): API provider performance.* ([682, Artificial Analysis, 2026](29_references.md#source-682))
67. **MLCommons (2025).** *MLPerf Inference v5.1 results.* ([683, MLCommons, 2025](29_references.md#source-683))
68. **MLCommons (2026).** *MLPerf Inference v6.0 results.* ([684, MLCommons, 2026](29_references.md#source-684))
69. **MLCommons (2026).** *MLPerf Inference v6.1 results.* ([685, MLCommons, 2026](29_references.md#source-685))
70. **Yuan, Z. et al. (2024).** *LLM Inference Unveiled: Survey and Roofline Model Insights.* ([686, Yuan et al., 2024](29_references.md#source-686))
71. **Williams, S., Waterman, A. and Patterson, D. (2008).** *Roofline.* UCB/EECS-2008-134. ([687, Williams et al., 2008](29_references.md#source-687))
72. **Bull (2026).** *SiPearl delivers the first Rhea1 CPUs to Bull.* ([690, Bull, 2026](29_references.md#source-690))
73. **EuroHPC Joint Undertaking (2025).** *DARE.* ([691, EuroHPC JU, 2025](29_references.md#source-691))
74. **Axelera AI (2025).** *Grant of up to EUR 61.6 Million.* ([692, Axelera AI, 2025](29_references.md#source-692))
75. **Axelera AI (2026).** *Axelera AI Unveils Titania Architecture.* ([693, Axelera AI, 2026](29_references.md#source-693))
76. **VSORA (2025).** *Jotunn8 Tape-Out Complete.* ([694, VSORA, 2025](29_references.md#source-694))
77. **EuroHPC Joint Undertaking (2026).** *IT4LIA AI Factory contract.* ([695, EuroHPC JU, 2026](29_references.md#source-695))
78. **Cerebras Systems (2025).** *Cerebras Expands Cluster at the University of Edinburgh.* ([696, Cerebras Systems, 2025](29_references.md#source-696))
79. **Leibniz-Rechenzentrum (2022).** *Cerebras system at LRZ.* ([697, Leibniz-Rechenzentrum, 2022](29_references.md#source-697))
80. **Groq (2025).** *Groq launches European data center footprint in Helsinki.* ([698, Groq, 2025](29_references.md#source-698))
