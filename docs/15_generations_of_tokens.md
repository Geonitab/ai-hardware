# Generations of tokens: throughput, energy and cost per token {#generations-of-tokens}

Each new accelerator generation arrives with a ratio. This chapter keeps the ratios that survive a check and says what each one leaves out. It is the numeric record of the **token ledger** of Chapter 2: tokens per second per user, per accelerator and per rack, joules per token at the wall and at the meter, and euro per million tokens, each at a stated model, precision, context length and latency target, and each graded **E1** to **E5**. It concerns **W2 Prefill** and **W3 Decode** as served (Chapter 14 gives the mechanisms), the layers **L1 Silicon** to **L5 Energy** as they show in a measured figure, and the **binding constraint** only indirectly. It tests T2, the claim that the token ledger and not the peak figure or the list price is the unit of comparison, and the part of T0 which says that each generation lowers the energy and cost of a token at constant quality while total demand grows faster.

> *Research question: How far have throughput, energy and cost per token changed from one generation of AI hardware to the next, how much of that change can be assigned to which factor, and how much of the evidence is independent of the vendors, as of 4 December 2026?*
>
> *Answer in brief: Audited measurement on one model at a fixed accuracy target puts the B200 at about 3.2 times the H100 per accelerator in the same round, with FP4 weights against FP8 inside that ratio. Software moved one fixed chip, the H100, by tens of per cent and two others by a few per cent. No source separates the gain into silicon, memory, precision, interconnect, software and batching, so the book gives no split. A joule per token means something only with its boundary and workload. Derived euro per million tokens at December 2026 list prices is set by the hourly price and by utilisation, not by electricity; the B200 comes out 24 per cent below the H100 at AWS list, 41 per cent below at Nebius list, 16 per cent below against an index price for the H100 and 77 per cent above against its three-year reserved price, so sign and size depend on the channel. Reported tokens and modelled electricity grew meanwhile. T2 is supported in the size of the step and its dependence on utilisation and price basis, not in direction, since a peak ranking at the precision used also gets the sign; it rests on one pair of products and one model. The unit-cost part of T0 is supported in direction and open in magnitude.*

![Boundaries around one token, from the accelerator to the grid meter, and the measurement in this chapter that sits at each](images/diagram_15_token_ledger.png)

*Figure 15.1: Nested measurement boundaries of a joule per token, from the accelerator to the grid meter, and the figures of this chapter that sit at each. Source: the boundary statements of the sources in Table 15.6; the arrangement is the book's own.*

## What the chapter claims and what it does not

Each section reports evidence and then states what follows. The seven propositions are the book's own conclusions, not findings of any source, and each stands at the end of the section that supports it.

The record is dated 4 December 2026. "Constant quality" in T0 is shown here only as the 99.9 per cent ROUGE target of one OpenOrca task; FP4 against FP8 on reasoning or long context is not tested. The chapter does not rank products or serve as a price list. "Available" means the Availability field of the MLPerf results table or a vendor's statement that a product ships; announced is not available. A per-accelerator throughput is the book's division of system tokens per second by the accelerator count, a derived metric that MLCommons says must not be presented as official ([181, MLCommons, 2026](29_references.md#source-181)).

## The terms of the ledger and their boundaries

Table 15.1 restates the terms of the ledger of Chapter 2 with the unit and boundary this chapter holds them to. A "token" in the audited benchmarks is an output token; hosted models bill input and output tokens at different prices.

| Term | Unit | Boundary the chapter requires | What the term hides |
|---|---|---|---|
| Tokens per second per user | tokens/s per stream | At a stated time to first token (TTFT) and time per output token (TPOT) | Tail latency, context length |
| Tokens per second per accelerator | tokens/s divided by accelerators in the system (derived) | System under test, counted by accelerators | System scale, host, interconnect |
| Tokens per second per rack | tokens/s per rack | Only rack-scale submissions (72 accelerators) exist in the audited tables | Rack power, cooling |
| Joules per token at the wall | J per token, power in watts divided by tokens per second | AC power of the system under test during the performance run | Cooling plant, storage, idle time |
| Joules per token at the meter | J per token | Grid connection of the facility | No per-token figure found |
| Euro per million tokens | EUR per 10^6 output tokens, derived | Price of an accelerator-hour, utilisation, throughput, electricity | Price is not cost; items outside the model |

*Table 15.1: The terms of the token ledger with the unit and boundary used in this chapter. Source: the book's own arrangement of the ledger of Chapter 2.*

## What the vendors specify: the generation record

A specification is E3: a peak figure for a stated precision, not a result. Table 15.2 gives the record for the products the audited tables cover, with the year of first availability or sale reported. The dense FP8 figure is the vendor's sparse figure halved where the vendor lists only the sparse one ([43, NVIDIA, n.d.](29_references.md#source-43)), and per-GPU values for rack and node products are the book's division of the vendor's totals.

| Product | Year of first availability or sale reported | Memory, bandwidth | Peak dense FP8 (TFLOPS) | Grade, source | Limitation |
|---|---|---|---|---|---|
| NVIDIA H100 SXM | 2022 | 80 GB, 3.35 TB/s | 1,979 | E3 ([43, NVIDIA, n.d.](29_references.md#source-43)) | Dense is the book's halving; up to 700 W. The year rests on NVIDIA's statement of September 2022 that partners planned to roll out products and services in October ([541, NVIDIA, 2022](29_references.md#source-541)). |
| NVIDIA H200 SXM | 2024 | 141 GB, 4.8 TB/s | 1,979 | E3 ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148)) | Same compute as H100; the page calls its specifications preliminary. Shipping was expected in the second quarter of 2024 ([119, NVIDIA, 2023](29_references.md#source-119)) and one cloud listed it by August 2024 ([124, NVIDIA, 2024](29_references.md#source-124)). |
| NVIDIA B200, per GPU | 2025 | 180 GB, 8 TB/s | 4,500; FP4 dense 9,000 | E3 ([44, NVIDIA, n.d.](29_references.md#source-44)) | Per-GPU values divide 8-GPU totals; no per-GPU power stated, the 8-GPU DGX system about 14.3 kW ([45, NVIDIA, n.d.](29_references.md#source-45)). Year from NVIDIA's report of Blackwell sales in its first quarter ([152, NVIDIA Corporation, 2025](29_references.md#source-152)). |
| NVIDIA GB200 NVL72, per GPU | 2024 | 186 GB, 8 TB/s | 5,000; FP4 dense 10,000 | E3 ([47, NVIDIA, n.d.](29_references.md#source-47)) | NVIDIA states that it shipped the first racks in 2024 ([842, Bhargava et al., 2026](29_references.md#source-842)); its quarterly release naming Blackwell sales, the basis for the B200 above, does not name the rack. Rack totals divided by 72. The DGX guide gives the GB200 rack as "approximately" 120 kW, a nominal value ([149, NVIDIA Corporation, 2026](29_references.md#source-149)); the rack power of the GB200, GB300 and Vera Rubin racks is held in Chapter 16. |
| NVIDIA B300 and GB300 NVL72 | 2025 | 2.1 TB per 8 GPUs; 20 TB per 72 GPUs | 4,500; 5,000 | E3 ([44, NVIDIA, n.d.](29_references.md#source-44)), ([151, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-151)) | FP4 dense 13,500 and 15,000 per GPU. Per-GPU memory not stated. Year from "production of Blackwell Ultra is ramping" ([633, NVIDIA, 2025](29_references.md#source-633)). |
| AMD Instinct MI300X | 2023 | 192 GB, 5.3 TB/s | 2,615 | E3 ([49, AMD, 2025](29_references.md#source-49)) | Peak theoretical, dense; 750 W; no FP4. Availability announced on 6 December 2023 ([778, Advanced Micro Devices, 2023](29_references.md#source-778)). |
| AMD Instinct MI325X | 2025 | 256 GB, 6.0 TB/s | 2,615 | E3 ([160, AMD, 2025](29_references.md#source-160)) | Same compute as MI300X; 1,000 W. The year rests on an "on track" statement of October 2024 ([779, Advanced Micro Devices, 2024](29_references.md#source-779)). |
| AMD Instinct MI355X | 2025 | 288 GB, 8 TB/s | 5,033; MXFP4 10,066 | E3 ([48, AMD, 2026](29_references.md#source-48)) | 1,400 W. "Rolling out" at hyperscalers in June 2025 ([137, AMD, 2025](29_references.md#source-137)). |
| Google TPU v6e (Trillium) | 2024 | 32 GiB, 1.64 TB/s | No FP8 row; BF16 918, INT8 1,836 TOPS | E3 ([544, Google Cloud, n.d.](29_references.md#source-544)) ([217, Google Cloud, 2026](29_references.md#source-217)) | Generally available 16 December 2024 ([545, Google Cloud, n.d.](29_references.md#source-545)). No chip power stated. |
| Google TPU7x (Ironwood) | 2026 | 192 GiB, 7.38 TB/s | 4,614 | E3 ([544, Google Cloud, n.d.](29_references.md#source-544)) | Announced 9 April 2025 ([546, Google, 2025](29_references.md#source-546)); preview 24 November 2025; generally available 31 March 2026 ([545, Google Cloud, n.d.](29_references.md#source-545)). No chip power stated. |
| NVIDIA Vera Rubin NVL72, per GPU | 2026 | 288 GB HBM4, 19.2 TB/s | Not entered | E3 ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) | NVIDIA states that it has shipped; no delivery count is public ([125, NVIDIA, 2026](29_references.md#source-125)) (statement of 17 November 2026). The page reads "Available Now"; its 50 PFLOPS NVFP4 inference figure carries the footnote "Sparse specification" and the 35 PFLOPS training figure "Dense specification". |

*Table 15.2: Specification record (E3) of the accelerators with audited results, by year of first availability or sale reported, as read on 4 December 2026.*

Three things follow from the specifications before any measurement. Compute and memory did not move together: the H200 has the H100's arithmetic with 1.43 times the bandwidth and 1.76 times the capacity, and the MI325X has the MI300X's arithmetic with more memory. The B200 more than doubles the H100's dense FP8 peak and its bandwidth and adds an FP4 path at 4.55 times the H100's FP8 peak, so a ratio of peaks changes by a factor of two with the precision it uses. And the long-run trend is slower than the product steps: Epoch AI finds the peak FP32 of ML accelerators doubling every 2.3 years and their peak FP32 per watt every 3.0 years over 2010 to 2023 ([780, Hobbhahn et al., 2023](29_references.md#source-780)), E2 fits on specifications that stop before the H200 and Blackwell.

## What audited measurement shows (E1)

### The benchmark and its rules

The series in this section uses MLPerf Inference, closed division, datacentre suite, only results whose Availability field reads available, and one model: Llama 2 70B at the 99.9 per cent accuracy target. It is the one LLM benchmark with the same definition in every round from v4.0 (27 March 2024) to v6.1 (16 September 2026); v3.1 used GPT-J ([781, MLCommons, 2023](29_references.md#source-781)). The task is an OpenOrca subset with inputs and outputs of at most 1,024 tokens, scored against 99.9 per cent of the FP32 reference ROUGE ([782, MLCommons, 2024](29_references.md#source-782)). The conversational limits are a TTFT of 2,000 ms and a TPOT of 200 ms; the Interactive category added in v5.0 tightens them to 450 ms and 40 ms ([29, MLCommons, 2026](29_references.md#source-29)).

MLCommons allows comparison only between results of the same benchmark and scenario in compatible versions, with differences in version, division, category, verified status, scenario or chip count stated ([181, MLCommons, 2026](29_references.md#source-181)). Its compatibility table marks Llama 2 70B compatible for v4.0 to v6.0 and has no v6.1 column ([783, MLCommons, 2026](29_references.md#source-783)). The accuracy target, token limits and conversational latency limits did not change from v4.0 to v6.1 ([29, MLCommons, 2026](29_references.md#source-29)), but a harness option (LoadGen++, v6.0) and speculative decoding in interactive scenarios changed what submitters may do ([179, MLCommons, 2026](29_references.md#source-179)), ([34, MLCommons, 2026](29_references.md#source-34)). Two selection effects follow. The book takes the best submission per accelerator family, round and scenario, so every cell is a maximum and not a typical result. And the v6.1 announcement states that MLPerf Endpoints will replace Inference for the datacentre, so v6.1 may be the last round of this series (*expected*, on the strength of an announcement and not of a recorded rule) ([34, MLCommons, 2026](29_references.md#source-34)). Every figure below that uses v6.1 lies outside the compatibility table and is flagged where it is used.

### Per-accelerator throughput by generation

Figure 15.2 and Table 15.3 give the derived per-accelerator throughput, Offline and Server kept apart because their latency constraints differ: Offline has none, and Server reports the highest Poisson arrival rate that meets the TTFT and TPOT limits ([29, MLCommons, 2026](29_references.md#source-29)).

![Llama 2 70B throughput per accelerator in audited MLPerf Inference rounds, by accelerator, scenario and weight precision](images/chart_llama2_70b_per_accelerator.png)

*Figure 15.2: Llama 2 70B (99.9 per cent accuracy target) throughput per accelerator, derived as system tokens per second divided by accelerators, for NVIDIA (upper panels) and AMD (lower panels) systems, Offline (left) and Server (right), by MLPerf Inference round. What is compared: the best Available closed-division submission per accelerator and round, 8-accelerator nodes and 72-accelerator racks. What differs: weight precision (marker shape), software stack, submitter and system scale. v6.1 lies outside the compatibility table (Table 15.10). Source: MLCommons result repositories, v4.0 to v6.1, read 2026-12-04, derived by the book.*

| Product, system | Offline / Server, tokens/s per accelerator (derived), by round | Weights | Limitation |
|---|---|---|---|
| H100 SXM, 8x | 2,786 / 2,688 (v4.0); 3,066 / 2,963 (v4.1); 3,913 / 3,888 (v5.0) | FP8 (filed as FP16 with quantisation in v4.x; see "Software on fixed hardware") | No 8-accelerator SXM Server result after v5.0 in the tables read. |
| H200 SXM, 8x | 4,358 / 4,099 (v4.1); 4,432 / 4,134 (v5.0); 4,415 / 4,254 (v5.1) | FP8 (filed as FP16 with quantisation in v4.1) | The v4.1 system is NVIDIA's variant with a custom thermal solution, at 1,000 W against 700 W for the later entries; the best 700 W results of v4.1 are 4,016 / 3,805. |
| MI300X, 8x | 2,939 / 2,629 (v4.1); 3,482 / 3,108 (v5.1); 3,450 / 3,183 (v6.0) | FP8 | Submitters and software stacks differ by round (AMD, then MangoBoost). |
| MI325X, 8x | 4,241 / 3,841 (v5.0); 4,319 / 4,017 (v5.1); 4,235 / 3,986 (v6.0) | FP8 | The v6.0 entry is from MangoBoost. |
| B200 SXM, 8x | 12,357 / 12,305 (v5.0); 12,864 / 12,701 (v5.1); 13,072 / 12,953 (v6.0); 12,838 / 12,800 (v6.1) | FP4 | A single-GPU Preview result in v4.1 (11,264 Offline) is not in the series. |
| B300 SXM, 8x | 14,119 / 13,549 (v6.0); 14,441 / 14,354 (v6.1) | FP4 | Three submissions in v6.0, thirteen in v6.1 at 8 accelerators. |
| GB200 NVL72, 72 accelerators | 12,334 / 11,251 (v6.0); 12,417 / 12,648 (v6.1) | FP4 | Rack-scale; one submission per round. |
| GB300 NVL72, 72 accelerators | 15,651 / 12,059 (v6.0); 15,779 / 13,124 (v6.1, CoreWeave) | FP4 | One rack submission per round. v6.1 also holds 4- and 8-accelerator GB300 entries with higher per-accelerator values (up to 16,532 / 15,998). |
| MI355X, 8x | 12,935 / 12,535 (v6.0); 13,315 / 13,068 (v6.1) | FP4 | Six submissions in v6.1. |
| Intel Gaudi 2, 8x | 1,004 / 786 (v4.0) | FP8 (E4M3) | No later Gaudi LLM result in v5.0 to v6.1. |
| Google TPU | None | None | The only TPU entry in v5.0 to v6.1 is a tpu-v6e-4 on an image-generation benchmark. |

*Table 15.3: Audited Llama 2 70B (99.9 per cent) throughput per accelerator (E1; the per-accelerator division is a derived metric), best Available closed-division result per cell. Sources: MLPerf Inference repositories, v4.0 ([784, MLCommons, 2024](29_references.md#source-784)), v4.1 ([785, MLCommons, 2024](29_references.md#source-785)), v5.0 ([776, MLCommons, 2025](29_references.md#source-776)), v5.1 ([786, MLCommons, 2025](29_references.md#source-786)), v6.0 ([787, MLCommons, 2026](29_references.md#source-787)), v6.1 ([353, MLCommons, 2026](29_references.md#source-353)).*

Six observations carry weight. First, in the same round (v5.0) the 8x B200 gives 12,305 tokens per second per accelerator in Server against 3,888 for the 8x H100 SXM, a ratio of 3.16 (Offline 12,357 against 3,913, 3.16), and 2.79 against the H200 Offline. It is a system result, not a silicon one: the B200 submissions use FP4 weights and the Hopper submissions FP8, with the accuracy target held ([776, MLCommons, 2025](29_references.md#source-776)). Second, the B200 moved little after launch (+3.9 and +4.0 per cent, Offline and Server, v5.0 to v6.1), while the B300 is 12.5 and 12.1 per cent above it in v6.1. Third, the MI355X, also at FP4, is 3.7 and 2.1 per cent above the B200 and 7.8 and 9.0 per cent below the B300 in v6.1 (Offline, Server); AMD's own comparisons are E4 and are not used ([137, AMD, 2025](29_references.md#source-137)). Fourth, on this benchmark a rack did not raise per-accelerator throughput in Server (at the v6.0 Interactive limits it did, by 1.37 times for the GB200 NVL72 and 1.28 for the GB300 NVL72): the GB200 NVL72 gave 0.87 of the best 8x B200 in Server and 0.94 Offline in v6.0, and 0.99 and 0.97 in v6.1; the GB300 NVL72 gave 0.89 of the 8x B300 in Server and 1.11 Offline in v6.0, and 0.91 and 1.09 in v6.1. MLCommons states no cause and the book attributes none ([787, MLCommons, 2026](29_references.md#source-787)). Fifth, the latency target is a ledger term: at the Interactive limits the v5.0 B200 delivers 0.63 of its Offline figure (7,783), the H200 0.57 (2,529) and the v6.1 MI355X 0.70 (9,298), in the three cells read. Sixth, the category matters: an RDI-category submission of six B200 in the open division reached 21,821 per accelerator Offline in v6.1, 1.7 times the best Available closed-division eight-accelerator B200 result, a gap between categories and divisions and not a hardware advance ([353, MLCommons, 2026](29_references.md#source-353)).

Other benchmarks carry the same cautions. On Llama 3.1 405B (v5.0, Offline) the 8x B200 gives 192.3 tokens per second per accelerator, the H200 71.7 and the H100 54.5, ratios of 2.7 and 3.5 that again mix FP4 with FP8 ([776, MLCommons, 2025](29_references.md#source-776)). On that model the rack's position depends on the latency target: the GB200 NVL72 equalled the 8x B200 Offline in v5.0 (192.9 against 192.3) and the GB300 NVL72 was 1.10 times the 8x B300 in v6.0 (271.0 against 246.4), 1.39 times in Server (258.7 against 185.6) and 2.67 times in Interactive (255.1 against 95.6), the rack values all from single NVIDIA submissions ([776, MLCommons, 2025](29_references.md#source-776)), ([787, MLCommons, 2026](29_references.md#source-787)). This is consistent with a larger NVLink domain mattering most for a large model under tight latency, but MLCommons states no cause and memory and software also differ, so the reading is the book's own (E5). The only audited figures for the Rubin generation are Preview results in v6.1. The highest per accelerator on DeepSeek-R1 Offline is the Vera Rubin NVL72's 16,435, 2.2 times the GB200 NVL72 and 1.8 times the 8x B300 node of the same round (a rack against a node; FP4 weights in all three) ([353, MLCommons, 2026](29_references.md#source-353)). NVIDIA's claim of up to ten times more tokens per megawatt than the GB200 NVL72 is a vendor statement (E4) on a Kimi-K2-Thinking workload ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)); the audited result carries no power measurement, so the claim cannot be checked against it.

### Independent continuous benchmarks

Two continuous benchmarks add model coverage and run more often than MLPerf, with different boundaries. SemiAnalysis's InferenceMAX, now InferenceX, is open source and runs nightly on public runners; it reports tokens per second per GPU against per user, cost per million tokens and tokens per provisioned megawatt, and its first version uses thermal design power and not measured power ([36, Chen et al., 2025](29_references.md#source-36)). AMD and NVIDIA supplied hardware and configurations and the funding is not stated, so "independent" and "vendor-supplied" both apply. Its GPT-OSS 120B figures are 900,000 tokens per second per megawatt for the H100 and 2.8 million for the B200 (interactivity not captured), and about 750,000 for the MI300X and 2.55 million for the MI355X at 90 tokens per second per user ([36, Chen et al., 2025](29_references.md#source-36)). Artificial Analysis's AA-AgentPerf reports agents per megawatt on replayed coding-agent trajectories (mean input about 27,000 tokens), with accelerator power measured under load; NVIDIA submitted its own configurations while Artificial Analysis built the H200 and MI355X in-house ([788, Artificial Analysis, 2026](29_references.md#source-788)), ([789, Artificial Analysis, 2026](29_references.md#source-789)). Both are E1 for their published method only; their ratios of about three do not corroborate the MLPerf 3.2, since metric, model and TDP basis differ.

**Proposition 1** follows. At a fixed model and accuracy target, audited per-accelerator throughput in the same round is about 3.2 times higher for the B200 than for the H100 (E1, derived). The figure is a system result at a stated precision and not a property of the silicon, and it holds for one model, so it cannot be carried to another without a measurement; a rack's effect on it depends on the model and the latency target (observation four).

## Software on fixed hardware

A same-chip comparison at fixed precision leaves software and configuration, batching included. The best H100 SXM result rose from 2,786 to 3,913 tokens per second per accelerator Offline between v4.0 and v5.0, +40 per cent, and from 2,688 to 3,888 in Server, +45 per cent. The precision did not change. The v4.x files record FP16 as the weight data type with quantisation as a transformation, and the v5.0 files FP8, but the submitted code shows one setting throughout: in v4.0 and v4.1 it loads a checkpoint whose weights are quantised to FP8, stops with an error if FP8 is not selected, and is prepared with an FP8 key-value cache; the v5.0 code sets FP8 for both ([784, MLCommons, 2024](29_references.md#source-784)), ([785, MLCommons, 2024](29_references.md#source-785)), ([776, MLCommons, 2025](29_references.md#source-776)). NVIDIA's account of v4.0 also lists FP8 quantisation among the features behind its results ([792, NVIDIA, 2024](29_references.md#source-792)).

The best results come from different submitters, but NVIDIA's own DGX H100 is in all three rounds with the same processors, accelerators and air cooling. It gave 2,726, 3,066 and 3,913 Offline, +44 per cent, and 2,570, 2,701 and 3,888 in Server, +51 per cent. As far as the files show, then, the whole of the 40 to 45 per cent is software and configuration: the inference library and its base (TensorRT 9.3.0 to 10.8, CUDA 12.2 to 12.8), the driver, and settings such as the batch limit and how the model is split between accelerators. The files are the submitters' own record of a run, and no run varies one of these at a time, so the shares within the gain are not known ([784, MLCommons, 2024](29_references.md#source-784)), ([785, MLCommons, 2024](29_references.md#source-785)), ([776, MLCommons, 2025](29_references.md#source-776)). NVIDIA reports "up to 1.5x in the last year" (E4) ([790, NVIDIA, 2025](29_references.md#source-790)). The H200 looks flat in Table 15.3 (+1.3 per cent Offline and +3.8 in Server between v4.1 and v5.1) only because its v4.1 entry is a 1,000 W system: at 700 W in both rounds the best results rose 9.9 and 11.8 per cent ([785, MLCommons, 2024](29_references.md#source-785)), ([786, MLCommons, 2025](29_references.md#source-786)). The B200 moved 4 per cent over four rounds. The MI300X rose 18 per cent Offline between v4.1 and v5.1, with a change of submitter and stack, then fell 0.9 per cent to v6.0 ([785, MLCommons, 2024](29_references.md#source-785)), ([786, MLCommons, 2025](29_references.md#source-786)), ([787, MLCommons, 2026](29_references.md#source-787)).

The vendor-reported cases give the same shape. NVIDIA reports that the GB300 NVL72 on DeepSeek-R1 reached "up to 2.7x" the throughput of its debut submissions six months earlier in Server, and 1.68 times Offline (E4) ([791, NVIDIA, 2026](29_references.md#source-791)). The Offline values equal the book's data for a 72-accelerator entry in v5.1 and an 8-accelerator entry in v6.0, so system size changed too and the ratio is not a software effect alone. On Llama 2 70B it reported +12 per cent Offline and +5 per cent Server for the H100 from v4.0 to v4.1 ([793, NVIDIA, 2024](29_references.md#source-793)). For serving method it reports "nearly 1.5x" per GPU for a disaggregated 72-GPU GB200 NVL72 against in-flight batching on an 8-GPU DGX B200 on Llama 3.1 405B Interactive, so rack and serving method are mixed ([777, NVIDIA, 2025](29_references.md#source-777)).

**Proposition 2** follows. On hardware held fixed, software and configuration raised the audited H100 result by 40 to 45 per cent between v4.0, the first round with Llama 2 70B, and v5.0, with FP8 weights throughout; they raised the 700 W H200 by 10 to 12 per cent from v4.1 to v5.1 and the B200 by 4 per cent over its four rounds (E1, derived). The vendors' own reports show large gains (E4). A ledger entry for a chip is a time series with a software version.

## The decomposition: what no source quantifies

The split of the generational gain into silicon, memory, precision, interconnect, software and batching is not given by any source read. The vendors give composite ratios, and the independent series give composite ratios at one precision pair. Table 15.4 collects what each factor is shown to contribute, with its grade and limit.

| Factor | What a source shows | Grade | Limit |
|---|---|---|---|
| Silicon, L1 | Dense FP8 peak per GPU 1,979 (H100) to 4,500 (B200), 2.3 times; H200 equals H100, MI325X equals MI300X | E3 | Peak, not delivered |
| Memory, L2 | Bandwidth 3.35 to 8 TB/s (2.4 times), capacity 80 to 180 GB; H200 against H100 in v5.0 measured +13 per cent Offline and +6 per cent Server with 1.43 times the bandwidth | E3; E1 derived | Cause not isolated; the sources give none |
| Precision | FP4 dense peak is twice FP8 on Blackwell; on one GPU Epoch's peak ratios over FP32 are 5, 8, 13 and 18 times for TF32, tensor-FP16, tensor-INT8 and tensor-INT4 | E3; E2 | Peaks, 2023 data; no audited run varies precision with hardware fixed |
| Interconnect, L3 | NVLink 900 to 1,800 GB/s per GPU; NVL72 per accelerator 0.87 to 1.11 of 8x on Llama 2 70B (Offline and Server), and 0.9 to 2.7 times on Llama 3.1 405B by scenario | E3; E1 derived | Model and latency limit act together: the GB300 rack gains the same Offline on both models (1.11 and 1.10) and differs in Server (0.89 against 1.39); one submission per cell |
| Software and configuration | +40 to +45 per cent (H100, FP8 throughout), +10 to +12 per cent (H200 at 700 W), +4 per cent (B200); about 1.5 times for a disaggregated 72-GPU rack against an 8-GPU node | E1 derived; E4 | Submitter and round differ in the best results; library, driver, batch limit and model split not separated; the rack figure mixes scale and serving method |
| Batching | NVIDIA's 1.9 times for H200 against H100 compares a batch of 32 with a batch of 8, which the larger memory permits | E4 | Part of that ratio is batching, not silicon |

*Table 15.4: What each factor of the generational improvement is shown to contribute, with its grade. No row is a share of a total. Sources: ([43, NVIDIA, n.d.](29_references.md#source-43)), ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148)), ([44, NVIDIA, n.d.](29_references.md#source-44)), ([780, Hobbhahn et al., 2023](29_references.md#source-780)), ([776, MLCommons, 2025](29_references.md#source-776)), ([787, MLCommons, 2026](29_references.md#source-787)), ([777, NVIDIA, 2025](29_references.md#source-777)), ([785, MLCommons, 2024](29_references.md#source-785)), ([786, MLCommons, 2025](29_references.md#source-786)).*

The vendor composites explain why no split can be taken from them. Table 15.5 sets six of them against what differs.

| Vendor claim | Baseline | Precision | Workload and latency | Scale and status |
|---|---|---|---|---|
| NVIDIA: 30 times LLM inference, 25 times energy efficiency, GB200 NVL72 ([47, NVIDIA, n.d.](29_references.md#source-47)) | HGX H100 scaled over InfiniBand | FP8 not stated on the baseline | TTL 50 ms, first token 5 s, 32,768 in and 1,024 out; no model named | 72 GPUs against 8-GPU systems; projected |
| NVIDIA: 15 times per GPU, DGX B200 ([45, NVIDIA, n.d.](29_references.md#source-45)) | DGX H100 | Not stated | TTL 50 ms, first token 5 s; no model named | 8-GPU systems; projected |
| NVIDIA: up to 50 times AI factory output, GB300 NVL72 ([151, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-151)) | H100 | FP4 with disaggregation against FP8 with in-flight batching | DeepSeek-R1, 32K in, 8K out; product of 10 times per user and 5 times per megawatt | Rack against H100; projected |
| NVIDIA: up to 50 times throughput per megawatt, 35 times lower cost per token ([624, NVIDIA, n.d.](29_references.md#source-624)) | Hopper | Not stated | Cites SemiAnalysis InferenceX, Q1 2026; model and boundary not stated | Not stated |
| AMD: 35 times, MI355X ([137, AMD, 2025](29_references.md#source-137)) | MI300X | FP4 against FP8 | Llama 3.1 405B, 32,768 in, 1,024 out; footnote prints different latencies for the two | 8 GPUs each; AMD internal test |
| NVIDIA: up to 10 times tokens per megawatt, one-tenth cost per million tokens, Vera Rubin NVL72 ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) | GB200 NVL72 | Not stated in the claim | Kimi-K2-Thinking, 32K in, 8K out | Vendor statement, not checkable against a power measurement; the NVL8 comparison is projected, sparse against dense NVFP4 ([44, NVIDIA, n.d.](29_references.md#source-44)) |

*Table 15.5: Vendor-reported generational ratios (E4) and what differs between each ratio's two sides. Sources: as cited in the rows.*

None of the six shares a model, a precision, a latency target and a system size with another, and several are projections; they are claims and not results. The measured B200-to-H100 ratio of 3.2 lies between the equal-precision peak ratio of 2.3 and the FP4-to-FP8 peak ratio of 4.5, but a peak is neither a floor nor a ceiling on a delivered ratio, and the coincidence of three numbers has no inferential weight (E5). The precision step is one-off: the products read stop at FP4 in the vendors' tables, and whether a further numerical step follows is *speculation*. The roughly 1.9 times a year of fixed-model throughput between the first-round H100 (2,688 in Server) and the v6.1 B200 (12,800), 4.8 times over 2.47 years (derived, E5; 2.2 times a year to the v6.0 round, which is inside the compatibility table), includes the one-off FP8 to FP4 step, is an upper bound for the hardware part and must not be extrapolated.

**Proposition 3** follows. The generational improvement at fixed model is real and measured (E1), its composition is not known, and vendor ratios cannot stand in for it. The ledger therefore records the system result and the precision beside it, never a share attributed to silicon.

## Joules per token, and the boundary that makes them comparable

A joule per token is power divided by throughput, and the boundary of the power measurement changes the number more than the chip does. Figure 15.1 nests the boundaries. The audited tables hold the only energy figures at a defined boundary and a stated workload. MLPerf Power measures AC power at the wall of the whole system under test, host processor, accelerators, memory and fans included, with an external analyser, during the performance run only ([794, MLCommons, 2026](29_references.md#source-794)). Cooling plant and storage are outside it ("remains future work" for the working group) ([28, Tschand et al., 2025](29_references.md#source-28)). In the rounds from v5.0 on, datacentre LLM power submissions exist in only two, v5.0 (Fujitsu, eight H100 NVL) and v5.1 (Lenovo, eight B200 SXM); v6.0 and v6.1 have none, while v4.0 (eight H100 SXM) and v4.1 (eight H200 SXM) also have them ([784, MLCommons, 2024](29_references.md#source-784)) ([785, MLCommons, 2024](29_references.md#source-785)) ([776, MLCommons, 2025](29_references.md#source-776)), ([786, MLCommons, 2025](29_references.md#source-786)). MLCommons publishes watts; the joules per token below are the book's division of watts by tokens per second (E1 inputs, derived output).

On Llama 2 70B the Fujitsu H100 NVL system drew 4,994 W for 16,849 tokens per second in Server, 0.296 J per token (Offline 4,952 W, 18,085, 0.274 J). The Lenovo B200 system drew 10,435 W for 99,204 in Server, 0.105 J (Offline 10,401 W, 102,909, 0.101 J). The ratio is 2.8 in Server and 2.7 Offline ([776, MLCommons, 2025](29_references.md#source-776)), ([786, MLCommons, 2025](29_references.md#source-786)). It is two systems and not a sample: the accelerators are different products (H100 NVL against B200 SXM), the weights FP8 against FP4, and the hosts, rounds and software differ; the v4.0 round holds H100 SXM power runs (Dell and NVIDIA), which are not used here ([784, MLCommons, 2024](29_references.md#source-784)). On two Lenovo 8x B200 systems the model alone moves the result by about ninety times: 0.064 J per token on Llama 3.1 8B, 0.101 on Llama 2 70B and 6.04 on Llama 3.1 405B, all Offline. On the Fujitsu system the Interactive limits raise Llama 2 70B from 0.296 to 0.449 J per token, 1.5 times ([776, MLCommons, 2025](29_references.md#source-776)). The eight B200 draw 10.4 kW at the wall, about 1.30 kW per accelerator (derived).

Studies that measure the accelerator alone give a different kind of number. ML.ENERGY measures GPU energy in software and finds, for Qwen 3 32B on one B200, 0.209 J per token for text conversation (95 J per response) and 0.312 J per token for problem solving (2,192 J per response): energy per response differs 23 times while energy per token differs 1.5 times ([795, Chung et al., 2026](29_references.md#source-795)). Samsi and colleagues measured 3 to 4 J per output token for LLaMA 65B, mainly on V100 GPUs, in 2023, GPU only ([796, Samsi et al., 2023](29_references.md#source-796)); the two sit an order of magnitude apart and the difference cannot be assigned.

Per-prompt figures at fleet scale are a third kind. Google reports that the median Gemini Apps text prompt consumed 0.24 Wh in May 2025 on a full-stack boundary (58 per cent in active accelerators; fleet PUE 1.09) and 0.10 Wh, 2.4 times lower, on a narrower approach, active accelerators only in the most efficient sites ([50, Elsworth et al., 2025](29_references.md#source-50)). The figure is vendor-reported (E4), a median, and gives no token count, so it cannot be converted into joules per token. Epoch AI's estimate of about 0.3 Wh per GPT-4o query rests on assumed 500 output tokens and an H100 at 10 per cent utilisation (E5) ([51, You, 2025](29_references.md#source-51)); inverting InferenceMAX's tokens per megawatt gives 1.1 J (H100) and 0.36 J (B200) of provisioned power per token (derived, TDP basis) ([36, Chen et al., 2025](29_references.md#source-36)).

| Source | Figure | Boundary | Workload | Grade |
|---|---|---|---|---|
| MLPerf Power, Fujitsu 8x H100 NVL ([776, MLCommons, 2025](29_references.md#source-776)) | 0.296 J per token (Server) | AC at the wall of the system under test | Llama 2 70B, FP8 | E1, derived |
| MLPerf Power, Lenovo 8x B200 SXM ([786, MLCommons, 2025](29_references.md#source-786)) | 0.105 J per token (Server) | Same | Llama 2 70B, FP4 | E1, derived |
| ML.ENERGY, one B200 ([795, Chung et al., 2026](29_references.md#source-795)) | 0.209 J per token | GPU energy, software-measured | Qwen 3 32B, conversation, batch 128 | E2 (preprint) |
| Samsi et al., mainly V100 ([796, Samsi et al., 2023](29_references.md#source-796)) | 3 to 4 J per output token | GPU only, nvidia-smi and DCGM | LLaMA 65B, 2023 | E2 (preprint) |
| InferenceMAX, inverted ([36, Chen et al., 2025](29_references.md#source-36)) | 1.1 J (H100), 0.36 J (B200), provisioned | TDP, scaled to utility MW | GPT-OSS 120B | E1 method; derived |
| AA-AgentPerf ([789, Artificial Analysis, 2026](29_references.md#source-789)) | Agents per megawatt | Accelerator die and HBM, measured under load | Coding-agent trajectories | E1 method |
| Google, full stack ([50, Elsworth et al., 2025](29_references.md#source-50)) | 0.24 Wh per median prompt | Accelerators, host, idle machines, overhead | Production Gemini Apps text | E4 |
| Google, narrow ([50, Elsworth et al., 2025](29_references.md#source-50)) | 0.10 Wh per median prompt | Active accelerators, efficient sites | Same | E4 |
| Epoch AI ([51, You, 2025](29_references.md#source-51)) | About 0.3 Wh per query | Assumed 1,500 W per GPU incl. server and overhead | GPT-4o, 500 output tokens assumed | E5 |

*Table 15.6: Energy figures for LLM inference, their boundaries and workloads. The figures are not comparable with one another; Figure 15.1 nests the boundaries. Sources: as cited in the rows.*

**Proposition 4** follows. Joules per token differ by 2.7 between the two audited systems, by about 90 between models on two Lenovo B200 systems, by 1.5 between latency categories and by 2.4 between two boundaries of one vendor's fleet; independent studies sit an order of magnitude apart. The factors are not like with like. A joule per token is an entry in the ledger only with its boundary, model, precision and latency limit. Only two audited systems with power runs were used, none after v5.1, so the energy half of T0 rests on a thin base: the direction is supported only as a derivation from two points (E5; the watts and tokens are E1), and the size is not established.

## Euro per million tokens: a derived estimate

No source in the ledger reports a cost per token that a reader can recompute from the ledger's inputs. The vendors' figures (Table 15.5) are claims, and one example shows how far bases differ: NVIDIA's H100 page cites SemiAnalysis for about USD 0.09 per million tokens on an H100 and USD 0.02 on a B200, "roughly 4.5x cheaper", with different software stacks (vLLM against TensorRT-LLM) and different per-user rates (66 against 55 tokens per second), and without a stated cost basis (E4) ([43, NVIDIA, n.d.](29_references.md#source-43)). The book therefore derives an estimate (E5) from inputs that a reader can replace: a price per accelerator-hour divided by audited throughput, every assumption marked.

### Worked example: euro per million tokens on two accelerators (illustrative arithmetic)

The workload is MLPerf Llama 2 70B in the Server scenario (TTFT 2,000 ms, TPOT 200 ms). The H100 row is the best 8x H100 SXM result of v5.0, 3,888.3 tokens per second per accelerator at FP8. The B200 row is the Lenovo v5.1 Server run, 99,203.9 tokens per second over eight accelerators, 12,400.5 each at FP4, the one audited B200 run with a power measurement (the best v5.0 B200 result, 12,305.4, differs by under one per cent). Prices are list prices per accelerator-hour: AWS on-demand in Stockholm (eu-north-1), where an instance price is divided by eight ([797, AWS, 2026](29_references.md#source-797)), and Nebius on-demand, a neocloud ([798, Nebius, 2026](29_references.md#source-798)). No price in the file is negotiated. The estimate is for short-context output tokens (at most 1,024 in and out); prefill is not costed and real contexts, such as AA-AgentPerf's 27,000 tokens, are far longer.

```yaml
# Cost per million output tokens: assumptions (Chapter 15). Derived estimate, not a price.
# Each value is cited [source number] or marked ASSUMPTION.
workload: MLPerf Inference Llama 2 70B 99.9%, Server scenario (TTFT 2000 ms, TPOT 200 ms), closed, Available; output tokens only, inputs and outputs up to 1,024 tokens
fx_usd_per_eur: 1.0801            # ECB euro reference rate, 2026-12-04, read from the ECB XML file [799]
utilisation_base: 0.5             # ASSUMPTION: share of MLPerf Server capacity actually served, equal for both chips
utilisation_sweep: [1.0, 0.75, 0.5, 0.3, 0.1]
pue: 1.3                          # ASSUMPTION; Google reports 1.09 for its own fleet [50]
electricity_eur_per_kwh:          # Eurostat nrg_pc_205, band IG, 2026-S1, excl. VAT [803]
  SE: 0.0881
  DE: 0.1267
depreciation_years: 6             # Alphabet Form 10-K 2025 [141]; Amazon 5 to 6 [1144]
capex_eur_per_accelerator: null   # no purchase price in the ledger: supply a quote (whole 8-GPU system / 8); the text's EUR 10,000 is a unit step, not a price
sweep_bases: [aws_stockholm_on_demand, nebius_on_demand]
accelerators:
  h100_sxm:
    label: H100 SXM 80GB, 8x, FP8 weights
    tokens_per_s: 3888.3          # v5.0 best 8x Server, 31,106.3 / 8 [776]
    price_usd_per_hour:           # per accelerator-hour, list prices, USD
      aws_stockholm_on_demand: 7.3616   # p5.48xlarge 58.8928 / 8, eu-north-1 [797]
      nebius_on_demand: 4.50            # [798]
      aws_capacity_block: 5.9696        # p5.48xlarge 47.757 / 8 [234]
      aws_reserved_3y_no_upfront: 3.1802  # p5.48xlarge 25.44169 / 8, 3-year standard [797]
  b200_sxm:
    label: B200 SXM 180GB, 8x, FP4 weights
    tokens_per_s: 12400.5         # v5.1 Lenovo Server run, 99,203.9 / 8 [786]
    wall_w_per_accelerator: 1304.3  # same run, 10,434.7 W / 8, AC at the wall [786]
    price_usd_per_hour:
      aws_stockholm_on_demand: 17.9053  # p6-b200.48xlarge 143.24201 / 8 [797]
      nebius_on_demand: 8.50            # [798]
      aws_capacity_block: 14.2083       # p6-b200.48xlarge 113.666 / 8 [234]
```

The arithmetic for the B200 on AWS at 50 per cent utilisation:

1. Price per accelerator-hour: 143.24201 / 8 = USD 17.9053; divided by 1.0801 USD per EUR, EUR 16.577.
2. Tokens served per accelerator-hour: 12,400.5 tokens/s × 3,600 s × 0.5 = 22,320,900.
3. Cost: 16.577 / 22,320,900 × 10^6 = EUR 0.743 per million output tokens.

```python
"""Cost per million output tokens from the assumptions file (Chapter 15). Derived estimate."""
import sys
import yaml

a = yaml.safe_load(open(sys.argv[1] if len(sys.argv) > 1 else "cost_model_15.yaml"))
fx, pue, life, u0 = a["fx_usd_per_eur"], a["pue"], a["depreciation_years"], a["utilisation_base"]
HOURS_PER_YEAR = 8760
H100, B200 = a["accelerators"]["h100_sxm"], a["accelerators"]["b200_sxm"]


def tokens_per_hour(acc, u):
    """Tokens served per accelerator-hour at utilisation u (share of the MLPerf Server rate)."""
    return acc["tokens_per_s"] * 3600 * u


def rented_eur_per_mtok(acc, basis, u):
    """List price per accelerator-hour (USD) / tokens per hour, in EUR per million tokens."""
    return acc["price_usd_per_hour"][basis] / fx / tokens_per_hour(acc, u) * 1e6


def power_eur_per_hour(acc, country, pue_=None):
    """Electricity at the wall of the system under test per accelerator-hour, constant draw."""
    return acc["wall_w_per_accelerator"] / 1000 * (pue_ or pue) * a["electricity_eur_per_kwh"][country]


def breakeven_capex(acc, country):
    """System capex per accelerator at which straight-line capital per hour equals electricity per hour."""
    return power_eur_per_hour(acc, country) * life * HOURS_PER_YEAR


def owned_eur_per_mtok(acc, country, u):
    """Straight-line capex plus electricity; needs a quote in capex_eur_per_accelerator."""
    capex_h = a["capex_eur_per_accelerator"] / (life * HOURS_PER_YEAR)
    return (capex_h + power_eur_per_hour(acc, country)) / tokens_per_hour(acc, u) * 1e6


if __name__ == "__main__":
    for u in a["utilisation_sweep"]:
        row = [f"{u:4.0%}"]
        for name, acc in a["accelerators"].items():
            row += [f"{name}/{b}: {rented_eur_per_mtok(acc, b, u):.3f}" for b in a["sweep_bases"]]
        print("  ".join(row))
    print("B200 cost against H100 cost, equal utilisation (rows: H100 basis, columns: B200 basis)")
    for hb in H100["price_usd_per_hour"]:
        print(f"{hb:28s}", *[f"{bb}: {rented_eur_per_mtok(B200, bb, u0) / rented_eur_per_mtok(H100, hb, u0):.2f}" for bb in B200["price_usd_per_hour"]])
    for c in a["electricity_eur_per_kwh"]:
        print(f"{c}: electricity per accelerator-hour {power_eur_per_hour(B200, c):.4f} EUR; at PUE 1.0 and 1.6: "
              f"{power_eur_per_hour(B200, c, 1.0):.4f}, {power_eur_per_hour(B200, c, 1.6):.4f}; break-even capex {breakeven_capex(B200, c):,.0f} EUR")
    if a["capex_eur_per_accelerator"]:
        print("owned B200 SE:", round(owned_eur_per_mtok(B200, "SE", u0), 4))
```

*Run: `python3 charts/cost_model_15.py charts/cost_model_15.yaml`. The files are in `charts/`. The ECB reference rate of 4 December 2026 (1.0801 USD per EUR) was read from the ECB's published XML file ([799, ECB, 2026](29_references.md#source-799)).*

Table 15.7 gives the sweep over utilisation, the variable the model is most sensitive to.

| Utilisation | H100, AWS list | B200, AWS list | H100, Nebius list | B200, Nebius list |
|---|---|---|---|---|
| 100% | 0.487 | 0.371 | 0.298 | 0.176 |
| 75% | 0.649 | 0.495 | 0.397 | 0.235 |
| 50% | 0.974 | 0.743 | 0.595 | 0.353 |
| 30% | 1.623 | 1.238 | 0.992 | 0.588 |
| 10% | 4.869 | 3.713 | 2.976 | 1.763 |

*Table 15.7: Derived cost in EUR per million output tokens (E5) by utilisation, for the two accelerators and two list-price bases, MLPerf Llama 2 70B Server throughput. Utilisation is the share of the audited Server rate actually served, not model FLOPs utilisation.*

![Derived cost per million output tokens against utilisation for the H100 and the B200 at list-price bases](images/chart_cost_per_mtok_utilisation.png)

*Figure 15.3: Derived cost per million output tokens against utilisation (a model output, E5). What is compared: an 8x H100 SXM at FP8 and an 8x B200 SXM at FP4 on MLPerf Llama 2 70B Server throughput, priced at AWS Stockholm on-demand and Nebius list prices and, for the H100, the AWS Stockholm three-year reserved price. What differs: precision, hourly price and price basis. Source: MLCommons v5.0 and v5.1 results, AWS and Nebius price lists, ECB reference rate of 4 December 2026; arithmetic of the book, charts/cost_model_15.py.*

Five results follow, each with its limit.

**Utilisation dominates.** Cost is inversely proportional to utilisation: the B200 at AWS list costs EUR 0.37 at full load and EUR 3.71 at 10 per cent. A cost per million tokens with no utilisation is not a ledger entry.

**The generation lowered cost by less than it raised throughput.** The B200 serves 3.19 times the tokens of the H100 per accelerator-hour, but its hourly price is 2.43 times the H100's at AWS and 1.89 times at Nebius. The derived cost per token falls by 24 per cent at AWS list (0.743 against 0.974 at 50 per cent) and by 41 per cent at Nebius list (0.353 against 0.595). A renter captures part of the throughput gain, and how much depends on the provider.

**Price is not cost, and the same chip has several prices.** For the H100 the file holds, per accelerator-hour, USD 7.36 on demand in Stockholm, 6.88 in N. Virginia, 5.97 as an AWS Capacity Block, 3.18 for a three-year standard Reserved Instance with no upfront payment, 4.50 at Nebius and 3.19 on Silicon Data's neocloud index on 4 December 2026 ([234, AWS, 2026](29_references.md#source-234)), ([797, AWS, 2026](29_references.md#source-797)), ([798, Nebius, 2026](29_references.md#source-798)), ([800, Silicon Data, 2026](29_references.md#source-800)). SemiAnalysis's rental index stayed at 2.79 to 2.90 from July 2025 to March 2026 while its one-year contract survey rose almost 40 per cent, from 1.70 to 2.35 (both E5) ([801, SemiAnalysis, 2026](29_references.md#source-801)), ([802, SemiAnalysis, 2026](29_references.md#source-802)). The hourly price of one chip spans a factor of about three across channels and commitments, and so does the cost of a token on it. The sign of the generational step therefore depends on the channel: an H100 on the three-year reserved price (USD 3.18) costs EUR 0.421 per million tokens at 50 per cent utilisation, so the B200 on demand at EUR 0.743 is 77 per cent dearer. The 24 and 41 per cent hold within one channel and date each, and 16 per cent is the B200 at Nebius list against the H100 at the index price (the book's arithmetic across two sources).

**Electricity is small in the rental price.** At the wall a B200 accelerator draws 1.30 kW. At a PUE of 1.3 (an assumption) and the Swedish large-consumer price of EUR 0.0881 per kWh (Eurostat, band IG, first half of 2026, excluding VAT), electricity costs EUR 0.149 per accelerator-hour: 0.9 per cent of the AWS list price and 1.9 per cent of the Nebius list price. At the German price of EUR 0.1267 it costs EUR 0.215; per million tokens at the audited load EUR 0.0033 in Sweden and 0.0048 in Germany ([803, Eurostat, 2026](29_references.md#source-803)). The Swedish price rose 55 per cent in a year, from 0.0567; for a renter the effect is below one per cent, and region matters more than electricity: the Stockholm list price of the B200 instance is 26 per cent above N. Virginia in the file, and of the H100 instance 7 per cent ([797, AWS, 2026](29_references.md#source-797)).

**The owner's case needs a price the ledger does not hold.** The owner's model replaces the hourly price with straight-line capex over a depreciation life plus electricity. The filings give the life: Alphabet depreciates servers and network equipment over six years ([141, Alphabet, 2026](29_references.md#source-141)), Microsoft over two to six ([142, Microsoft, 2026](29_references.md#source-142)) and Amazon over five to six, having shortened a subset from six to five from 1 January 2025 because of "an increased pace of technology development" ([1144, Amazon, 2025](29_references.md#source-1144)). These are accounting lives, not economic ones, and say nothing about buildings; a six-year life spans two generations in Table 15.2, and Amazon's shortening points to a faster pace. The chip half of T3 (buildings are slower than the vendor cadence of chips) is that cadence: NVIDIA's first-sale years in Table 15.2 run 2022, 2024, 2025 and 2026, about a year apart from 2024 (*observable*, NVIDIA only; the AMD and Google rows are slower or irregular), and the next generations are *expected* to follow at about that rate. The building half, and the claim that the site and the power are decided before the chip, belong to Chapter 16. The file's capex entry is empty, since the ledger holds no purchase price. As arithmetic, a step of EUR 10,000 of capex per accelerator adds EUR 0.190 per accelerator-hour over six years, against EUR 0.149 for electricity in Sweden, and the two are equal at about EUR 7,850 in Sweden and EUR 11,300 in Germany (script output). The EUR 10,000 is a unit step, not a price, and is not comparable with the about EUR 43,500 per accelerator of Chapter 21 (USD 400,000 for an 8x B200 server, divided by eight, at that chapter's 1.15 USD per EUR). This chapter uses 1.0801 USD per EUR (ECB, 4 December 2026), a six-year life and the Eurostat band IG price for the first half of 2026; Chapter 21 uses an illustrative 1.15 USD per EUR (not an ECB rate), a five-year life and band IF for the second half of 2025, because it models a purchased server with staff, network, building and financing. The two answer different questions and are not recomputed here.

**A test of T2 against the peak figure.** Rank the pair by hourly price per peak operation. On dense FP8 peaks (ratio 2.27) and the hourly price ratios of Table 15.7 (2.43 at AWS, 1.89 at Nebius) the B200 would cost 1.07 times (AWS) and 0.83 times (Nebius) the H100; on the FP4 peak (ratio 4.55) 0.53 and 0.42 times. The derived ledger ratios are 0.76 and 0.59. The FP8 ranking is a straw comparison, because the B200 result was submitted at FP4 and a buyer would rank at the precision the result uses; at FP4 the peak ranking gets the sign right and overstates the fall (47 and 58 per cent against the ledger's 24 and 41). What the peak does not give is the size of the step or its dependence on utilisation and price basis, which the ledger records. This is one pair of products, one model and one latency target, with equal utilisation assumed and FP4 against FP8 under one accuracy target (E5).

**Proposition 5** follows. At December 2026 list prices the derived cost of a million tokens is set by the hourly price and by utilisation. Electricity at the wall is below two per cent of a renter's list price (a share of a price, not of cost), and the B200 costs 24 and 41 per cent less per token than the H100 at the two list prices (AWS and Nebius) while throughput rose 3.2 times, 16 per cent less against the index price of the H100 and 77 per cent more against its three-year reserved price: the data span 41 per cent lower to 77 per cent higher, and across channels the sign is not fixed. The estimate is E5 and moves with every input, which is why the inputs are in a file.

## Hosted prices per token: a separate series

A public price per million tokens is what a provider charges, not what a token costs to produce. It is E3 and not corrected for capability, tokenizer, caching, batch discounts, rate limits or the reasoning tokens a model generates. Figure 15.4 plots the list price per million output tokens of named models at their announcement dates, for rows whose date was verified; the cheapest-at-threshold series of Epoch and a16z are not named models.

![List price per million output tokens of named hosted models by announcement date, three providers](images/chart_hosted_model_output_price.png)

*Figure 15.4: List price per million output tokens, USD, of named hosted models by announcement date (E3; price is not cost). What is compared: provider list prices at announcement or at the date of a stated price change. What differs: model capability, context tier, tokenizer, billing of reasoning tokens and provider. Source: provider announcement and pricing pages read 2026-12-04, listed in the Sources section; USD, not converted. Rows are those with a verified day-precise date and a cited source; the unlabelled point at the date of Claude 3 Opus is Claude 3 Sonnet; the marked Opus 5.5 point applies the approximate 30 per cent tokenizer factor stated in the text.*

The flagship points are not monotone. OpenAI's GPT-4 listed at USD 30 input and 60 output per million tokens on 14 March 2023 ([804, OpenAI, 2023](29_references.md#source-804)), GPT-4 Turbo at 10 and 30 in November 2023 ([805, OpenAI, 2023](29_references.md#source-805)), GPT-4o at a derived 5 and 15 in May 2024 and 2.50 and 10 from August ([806, OpenAI, 2024](29_references.md#source-806)), GPT-5 at 1.25 and 10 on 7 August 2025 ([807, OpenAI, 2025](29_references.md#source-807)) and GPT-5.5 at 5 and 30 on 23 April 2026 ([808, OpenAI, 2026](29_references.md#source-808)). Anthropic's top tier listed at 15 and 75 for Claude 3 Opus in March 2024 ([809, Anthropic, 2024](29_references.md#source-809)), 5 and 25 for Opus 4.5 in November 2025 ([810, Anthropic, 2025](29_references.md#source-810)) and 4 and 20 for Opus 5.5 in September 2026 ([811, Anthropic, 2026](29_references.md#source-811)); its pricing page of 4 December 2026 also lists Fable 5 and 5.1 at 10 and 50 and Fable 5.2 at 8 and 40, undated ([59, Anthropic, n.d.](29_references.md#source-59)). Opus 5.5 uses the newer tokenizer, so its 20 per million output tokens is about 26 for the same text as Opus 4.5 (derived, approximate), a rise from 25 and not a fall; Figure 15.4 marks this point. The cheapest tier fell by an order of magnitude: Gemini 1.5 Flash was cut to USD 0.075 and 0.30 in August 2024 from a derived 0.34 and 1.03 ([812, Google, 2024](29_references.md#source-812)), GPT-4o mini at 0.15 and 0.60 in July 2024 ([813, OpenAI, 2024](29_references.md#source-813)) and GPT-5 nano at 0.05 and 0.40 ([807, OpenAI, 2025](29_references.md#source-807)). Prices also rose: Gemini 2.5 Flash raised input from 0.15 to 0.30 at general availability ([814, Google, 2025](29_references.md#source-814)), and two Flash models double on 1 January 2027, *expected* on the strength of Google's pricing page ([815, Google, 2026](29_references.md#source-815)).

Two properties of the unit break the series further. Anthropic states that Claude 4.7 and later models use a tokenizer that produces approximately 30 per cent more tokens for the same text, so an equal price per token is a higher price for the same text ([59, Anthropic, n.d.](29_references.md#source-59)). Reasoning tokens are billed as output at OpenAI and Anthropic, and Google's output prices include thinking tokens ([56, OpenAI, n.d.](29_references.md#source-56)), ([57, Anthropic, n.d.](29_references.md#source-57)), ([815, Google, 2026](29_references.md#source-815)). Artificial Analysis, as reported in a secondary source, found seven benchmarks on o1 generating over 44 million tokens at USD 2,767 against about 5.5 million at USD 109 on GPT-4o, eight times the tokens and 25 times the bill (E5) ([816, DeepLearning.AI, 2025](29_references.md#source-816)).

The fitted declines in the literature measure a different object from either series. Table 15.8 sets them beside the audited hardware rate.

| Source | What is fitted | Rate | Grade | Limit |
|---|---|---|---|---|
| a16z, Nov 2024 ([817, Appenzeller, 2024](29_references.md#source-817)) | Cost of an LLM of equivalent performance (MMLU 42, GPT-3 to Llama 3.2 3B) | 10 times a year | E5 | MMLU only; frontier did not follow the curve |
| Epoch AI, Mar 2025 ([818, Cottier et al., 2025](29_references.md#source-818)) | Price to reach GPT-4's performance on GPQA Diamond; range over thresholds | 40 times a year; 9 to 900 times | E5 | Cheapest listed model at the threshold, not a fixed model |
| Epoch AI, Sep 2026 ([819, Epoch AI, 2026](29_references.md#source-819)) | Cost of a given level of performance | 47 per cent a quarter, 13 times a year | E5 | Five benchmarks; the authors call the data incomplete and noisy |
| Gundlach et al. ([820, Gundlach et al., 2025](29_references.md#source-820)) | Price of fixed performance; algorithmic efficiency; cost of running the most advanced models | 5 to 10 times a year; about 3 times a year; rose 3 to 18 times a year | E5, preprint | Abstract only read |
| MLPerf, this chapter | Per-accelerator throughput, Llama 2 70B Server, first-round H100 to v6.1 B200 | About 1.9 times a year | E1 derived | Throughput, not cost; one model; includes a FP8 to FP4 step, so an upper bound for hardware |

*Table 15.8: Fitted rates of decline (E5) beside the audited hardware rate. They fit different quantities and are not merged. Sources: as cited in the rows.*

**Proposition 6** follows. The price of reaching a fixed capability fell by roughly an order of magnitude a year, the audited throughput of an accelerator at a fixed model by about 1.9 times a year including a one-off precision step, and the list price of the flagship tier did not fall steadily. Throughput is not cost per token, and hourly prices rose with it, so the comparison is indicative. Hardware throughput cannot account for more than about 1.9 times a year of a decline of 10 or more times a year; the remainder is not apportioned, and the sources do not say how it divides between model efficiency, serving software, competition and pricing below cost.

## The rebound: tokens and electricity

When unit cost falls, total use can rise by more than the saving, so that total energy rises while energy per unit falls. *AI Environment*, Chapter 10 treats this rebound; this chapter supplies only the hardware-side figures and does not use that chapter as evidence ([7, Nordqvist, 2026](29_references.md#source-7)). T0 claims that total demand has so far grown faster than unit cost fell. Two kinds of evidence bear on it, and they must not be merged.

Table 15.9 gives the token statements. All are vendor-reported (E4), unaudited, lower bounds where the source says "over", and they use different scopes.

| Entity | Statement | Date | Scope as worded |
|---|---|---|---|
| Google | 9.7 trillion tokens a month ([821, Pichai, 2025](29_references.md#source-821)) | About May 2024 | "across our products and APIs" (I/O 2025); "across our surfaces" (I/O 2026) |
| Google | Over 480 trillion a month ([821, Pichai, 2025](29_references.md#source-821)) | 20 May 2025 | No phrase at I/O 2025; "across our surfaces" in the Q2 2025 post |
| Google | Over 980 trillion a month ([822, Pichai, 2025](29_references.md#source-822)) | 23 July 2025 | "monthly tokens", no scope phrase |
| Google | Over 1.3 quadrillion a month ([823, Pichai, 2025](29_references.md#source-823)) | 29 October 2025 | "monthly tokens" |
| Google | Over 3.2 quadrillion a month ([824, Pichai, 2026](29_references.md#source-824)) | 19 May 2026 | No scope phrase |
| Google, direct API use | 7 billion tokens a minute ([823, Pichai, 2025](29_references.md#source-823)); about 19 billion ([824, Pichai, 2026](29_references.md#source-824)); nearly 32 billion ([825, Pichai, 2026](29_references.md#source-825)) | October 2025; May 2026; 28 October 2026 | First-party models by customers; "model APIs" |
| Microsoft | Over 500 trillion in fiscal 2025, Foundry APIs only ([826, Microsoft, 2025](29_references.md#source-826)) | 30 July 2025 | Annual total, deliberately narrow |
| OpenAI | 6 billion tokens a minute on the API platform ([827, OpenAI, 2025](29_references.md#source-827)) | About October 2025 | Excludes ChatGPT |
| OpenRouter | Over 100 trillion tokens analysed; reasoning-optimised models over half of tokens ([828, Aubakirova et al., 2026](29_references.md#source-828)) | Window to November 2025 | One routing platform |

*Table 15.9: Vendor-reported token volumes (E4) with the scope wording of each statement. Sources: as cited in the rows.*

Google's monthly figure rose from 9.7 trillion to over 3.2 quadrillion in two years, a factor of about 330 (derived, E5), and by about seven times in the twelve months to May 2026 on the vendor's own account. The scope wording moved from "products and APIs" to "surfaces" for the same 9.7 trillion without a stated change of definition, and the October 2025 statement of "more than 20x growth in a year" does not match the other figures, the base not being stated ([823, Pichai, 2025](29_references.md#source-823)), ([824, Pichai, 2026](29_references.md#source-824)).

![Left: Google's reported tokens per month. Right: modelled data-centre electricity, observed estimates and 2030 scenarios](images/chart_rebound_tokens_electricity.png)

*Figure 15.5: Left, Google's reported tokens per month (vendor-reported, lower bounds, logarithmic axis). Right, estimates of data-centre electricity (agency and laboratory models, linear axis), observed estimates as filled marks and 2030 scenarios as open marks. What differs: unit, scope, definition, source type and axis, so the panels must not be read against each other. Source: Google I/O and earnings remarks 2025 and 2026; IEA, Energy and AI (2025); LBNL data-centre reports (2024, 2026); read 2026-12-04.*

The energy side is E2 and modelled. The IEA estimates that data centres used about 415 TWh in 2024, 1.5 per cent of world electricity (Europe, in the IEA's regional sense and not the EU-27, about 70 TWh), and that accelerated servers were 15 per cent of the demand ([829, IEA, 2025](29_references.md#source-829)). An IEA presentation of 11 June 2026 gives 2025 growth as +17 per cent in a chart and "almost 20 per cent" in text ([830, IEA, 2026](29_references.md#source-830)). For the United States, Lawrence Berkeley National Laboratory's models give 76 TWh in 2018, 176 TWh in 2023 and, in the 2025 update, 192 TWh in 2024, 4.7 per cent of US electricity ([831, Shehabi et al., 2024](29_references.md#source-831)), ([832, Smith et al., 2026](29_references.md#source-832)). All are model estimates, not meter readings, and no measured EU-27 total was found.

The projections are scenarios. The IEA's Base Case, *expected* as the agency's central case, has data-centre electricity more than doubling to about 945 TWh by 2030, just under 3 per cent of world electricity, with accelerated servers growing 30 per cent a year; its Lift-Off, High Efficiency and Headwinds cases give over 1,260, about 800 and about 670 TWh (*speculation*) ([829, IEA, 2025](29_references.md#source-829)). LBNL's Reference Case for the United States is 649 TWh in 2030 (range 521 to 843), and LBNL places the IEA's figure for the United States at about 430 TWh, so the level depends on GPU shipment assumptions ([832, Smith et al., 2026](29_references.md#source-832)).

Together the two kinds of evidence support a direction and no more. The vendor figure rose about seven times in the year to May 2026 and the agency estimate of data-centre electricity rose 17 to 20 per cent in calendar 2025, so the figures are consistent with a fall in energy per token while the total rose (the book's inference, E5: scopes, windows and definitions differ, the token figure is a lower bound, and tokens per task rose with reasoning and agents, so a token count is not useful work). No source read documents a fall in total use after a fall in unit cost, the observation that would weaken T0; that is a bounded reading and not a proof.

**Proposition 7** follows. The tokens reported in Table 15.9 and modelled data-centre electricity have grown while the derived cost per token on rented capacity and the audited energy per token (two systems) were lower for the newer generation. The direction is supported for tokens and open for work done, the elasticity is not measured, and the disconfirming observation (a fall in total use after a fall in unit cost) was not found because the series is not audited; no source links the two series causally, and the token series cannot be audited.

## The counter-position: unit-cost declines are misjudged in both directions

The strongest form of the objection has two halves. The first says the declines are overstated as hardware progress. A decline in "the price of a capability" compares the cheapest model that clears a threshold at two dates, so a smaller or distilled model replaces a larger one. Epoch states that its series follows the cheapest model on the frontier and not a fixed one, and calls its data "incomplete and noisy" ([819, Epoch AI, 2026](29_references.md#source-819)). Ho and colleagues find that the compute needed for a set language-model performance halved about every eight months over 2012 to 2023, but they study pre-training and not serving ([73, Ho et al., 2024](29_references.md#source-73)). The second half says that read per task the picture reverses. Prices fall per token, but reasoning models multiply the tokens per task: one used eight times the tokens of GPT-4o on one suite, and reasoning-optimised models carry over half of the tokens on OpenRouter. Gundlach and colleagues report that the cost of running the most advanced models rose 3 to 18 times a year while the price of fixed performance fell ([816, DeepLearning.AI, 2025](29_references.md#source-816)), ([828, Aubakirova et al., 2026](29_references.md#source-828)), ([820, Gundlach et al., 2025](29_references.md#source-820)). Anthropic puts Opus 5.5 at about 40 per cent lower cost per task on typical workloads, against a 20 per cent lower token price (E4) ([811, Anthropic, 2026](29_references.md#source-811)).

The answer is that each half is right about a different unit, and the ledger separates them. At a fixed model and accuracy target the audited throughput rose about 1.9 times a year, including the one-off precision step; that is throughput and not cost, and it bounds from above what hardware can account for in fitted declines of an order of magnitude a year in the price of a capability. The remainder is not apportioned among models, software, competition and pricing. For the buyer's bill the unit is the task, so the ledger needs a line the plan of Chapter 2 does not list, tokens per task at a stated workload (the conclusion drawn below); without it a falling unit price and a rising bill are both true. A third objection comes from the operator whose binding limit is the grid connection: its unit is tokens per provisioned megawatt, the vendors' own unit in Table 15.5, and the small share of electricity in a renter's price says nothing about it. It is right about a different constraint; the ledger carries it as joules per token at the boundary of the facility, which this chapter could not fill (Table 15.1), and Chapter 16 turns to the power limit.

## What cannot be compared

Table 15.10 lists pairs that readers often set side by side and what differs; the verdicts are the book's.

| Pair | What differs | Verdict |
|---|---|---|
| B200 against H100 in MLPerf | FP4 against FP8 weights, software, same accuracy target | A system result; not a silicon ratio |
| Offline, Server and Interactive | Latency limits; Interactive is 0.57 to 0.70 of Offline in the three cells read | Not interchangeable |
| 8-accelerator node, 72-accelerator rack, 512 accelerators | System scale; per-accelerator is derived | Not comparable per accelerator without saying so |
| Rounds v4.0 to v6.0, and v6.1 | Compatibility table has no v6.1 column; harness options changed | Compatible v4.0 to v6.0 only; v6.1 figures flagged |
| Joules at the wall, per accelerator, per fleet prompt | Boundary, workload, unit | Not comparable |
| Tokens per MW of InferenceMAX and of Artificial Analysis | TDP against measured power; output tokens against input plus output with cache hits | Not comparable ([833, Artificial Analysis, 2026](29_references.md#source-833)) |
| Vendor ratios of 10 to 50 times | Baseline, precision, latency, scale, projection | Not comparable even among themselves |
| List price per token across vendors and years | Tokenizer, reasoning tokens, context tier, capability | Not a price of the same work |
| Derived euro per million tokens and a vendor's dollars per million | Cost basis, model, price basis | Not comparable |
| Token counts of different vendors | Scope: surfaces, API, platform; lower bounds | Not additive |

*Table 15.10: Comparisons the evidence does not support. Source: the book's own reading of the evidence above.*

### Practical guide: reading a token claim

*Purpose:* decide whether a claimed gain per token can enter a ledger. *Roles:* the architect, procurement and the platform owner.

1. Name the model and the accuracy or quality target; a claim with no model is not a ledger entry.
2. Name the precision of each side; FP4 against FP8 is a system result, not a chip ratio.
3. Name the scenario, the latency limits (TTFT, TPOT) and the batch where stated.
4. Name the scale of each side: one node, a rack, several hundred accelerators.
5. Name the baseline product, the software version and the date; a software gain is not a hardware gain.
6. Name the boundary of any energy figure and the basis of any cost figure (price, owned cost, TDP).
7. Check the status: audited, vendor-reported, projected, preview or available.

*Definition of done:* each of the seven fields is filled in, or the claim is recorded as unusable with the missing field named.

## Europe: what the reporting rule asks for

The AI Act's duty on providers of general-purpose AI models to keep technical documentation (Article 53(1), point (a)) points to Annex XI, whose Section 1, point 2(e) lists "known or estimated energy consumption of the model" and adds that where it is unknown it "may be based on information about computational resources used" (Regulation (EU) 2024/1689, consolidated version of 27 July 2026) ([140, European Union, 2024](29_references.md#source-140)). The text names the energy of the model, not inference, a token or a boundary. A provider's figure is only as comparable as the boundary it states; a deployer should ask for boundary, precision and workload in the terms of Table 15.6. This is an organisational reading and not legal advice; Chapter 22 treats the reporting instruments.

Where tokens are served also enters the ledger as a price. In the file the Stockholm list price of the B200 instance is 26 per cent above N. Virginia, so a residency requirement that excludes the cheaper region raises euro per million tokens by that margin at equal utilisation. The choice between a Union region, a sovereign provider and own colocation is the sovereignty question of Chapter 14 and is costed in Chapter 21; this chapter holds no price for those routes.

## Consequences for the ledger and for the two organisations

### Conclusions for the token ledger

The ledger of Chapter 2 needs five additions, the book's own conclusions. A throughput line carries the software version and the date, because it is a time series. A precision field sits beside every ratio between generations. Every joule carries its boundary from Figure 15.1. Every euro per million tokens carries the utilisation and the price basis. And a tokens-per-task line sits beside the euro per million tokens for reasoning and agentic work.

### Across the usage modes

The table gives the book's reading of which ledger terms govern each usage mode, the demand side of the hardware.

| Usage mode | Dominant ledger terms | Workload and evidence in this chapter |
|---|---|---|
| **Mode 0 Ambient AI** | Joules per event; small models | Short, frequent calls; the audited Llama 3.1 8B run on an 8-GPU data-centre system draws 0.064 J per token at the wall |
| **Mode 1 Conversational assistants** | Tokens per second per user at a stated TTFT and TPOT; cost at utilisation | Conversational (2,000 ms, 200 ms) and Interactive (450 ms, 40 ms) limits; Interactive is 0.57 to 0.70 of Offline in the three cells read |
| **Mode 2 Embedded workplace assistants** | Prefill cost on long inputs; cache hits | 8,192-token inputs in the summarisation workload of InferenceMAX; input tokens are billed separately |
| **Mode 3 Agentic work tools** | Tokens per task; context length | AA-AgentPerf mean input about 27,000 tokens; reasoning billed as output |
| **Mode 4 Built AI applications** | Utilisation the organisation can control | Cost per million tokens varies tenfold between 100 and 10 per cent utilisation |
| **Mode 5 Autonomous production agents** | Total tokens and energy; budget per task | Reasoning-optimised models carry over half of the tokens routed through OpenRouter; the rebound |

*Table 15.11: Ledger terms by usage mode (the book's reading; the figures are cited above). Source: the book's own arrangement.*

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`, with no new fact about either organisation.* Nordvik Region has no data centre today and runs on a shared-services platform and a public cloud contract, with a modest demand and a data-residency constraint on health and social-care records. For it the swing variable is utilisation (Table 15.7 and Figure 15.3): a modest demand on dedicated capacity sits at the left of the curve, and pooling demand or buying tokens moves it right. Its one ledger target for the citizen-facing assistant is TKL-NR-2501 in Chapter 25 (usage mode Mode 1 Conversational assistants); the record below is an illustrative record, superseded for the worked case by TKL-NR-2501 in Chapter 25, kept to show the fields.

```yaml
# Illustrative record, superseded for the worked case by TKL-NR-2501 in Chapter 25.
# TKL-NR-1501: token ledger target, Nordvik Region citizen-facing assistant.
id: TKL-NR-1501
workload: [W2 Prefill, W3 Decode]
usage_mode: Mode 1 Conversational assistants
residency: EU region of the public cloud contract
model: record the model and its accuracy target
weights_precision: record FP8 or FP4 as offered
latency: {ttft_ms_max: 2000, tpot_ms_max: 200}   # MLPerf conversational limits as reference
utilisation_assumed: 0.3                         # illustrative
cost_basis: list price per accelerator-hour in the contract region
eur_per_mtok_ceiling: 1.5                        # illustrative; the model gives 1.24 at 0.3 for B200 at AWS list
tokens_per_task: record per assistant task
```

Hansa Mutual runs a fixed-size inference estate in colocation in Germany for regulated workloads, and commercial cloud inside the Union for claims and underwriting agents. For the estate the owner's case applies: capex, life and utilisation set the cost, electricity at the German price equals the capital charge at about EUR 11,300 of capex per accelerator (a step, not a price), and the constraint is cost per claim handled, which makes tokens per task the line that matters.

```yaml
# Illustrative record, superseded for the worked case by TKL-HM-2501 in Chapter 25.
# TKL-HM-1501: token ledger target, Hansa Mutual colocation inference estate (the estate that Chapter 14 sizes as TKL-HM-1401).
id: TKL-HM-1501
workload: [W2 Prefill, W3 Decode]
usage_mode: Mode 4 Built AI applications
site: colocation, Germany
utilisation_target: 0.6                          # illustrative
energy_boundary: wall power per MLPerf Power method, times facility PUE
depreciation_years: 6                            # accounting life; review at each hardware generation
tokens_per_claim_handled: record per claims workflow
eur_per_claim_ceiling: record in the cost-per-claim target
```

## Summary

The record of the token ledger is narrower than the claims made about it. At a fixed model and accuracy target a B200 gives about 3.2 times the tokens per accelerator of an H100, with FP4 weights against FP8 inside the ratio; software and configuration, with FP8 weights throughout, moved the H100 by 40 to 45 per cent, the H200 by 10 to 12 and the B200 by 4. No source splits the gain, and the vendor ratios of 10 to 50 times cannot be set beside one another or the audited ratio. A joule per token needs its boundary and workload. Derived euro per million tokens is set by the hourly price and by utilisation: the generational step cut it by 24 and 41 per cent at the two list prices, by 16 per cent against an index price and raised it by 77 per cent against a three-year reserved price, because the hourly price rose with the throughput.

For T2, the claim that the token ledger and not the peak figure or list price is the unit, the chapter finds support in size and channel dependence, not in direction. Peak ratios do not predict the measured ratio (2.3 at equal precision, 4.5 across FP4 and FP8, 3.2 measured), a ranking by peak per euro at FP8 gets the sign wrong at AWS list prices (a straw comparison) while at FP4 it gets the sign and overstates the fall, and every vendor ratio read lost its comparability once its model, precision, latency, scale and boundary were written beside it. The support rests on one pair of products, one model and one latency target (E1 for the throughput series, E5 for the cost model). For T0 the direction is supported and the magnitude open: throughput at a fixed model is measured, energy rests on the two audited systems used here (direction E5, inputs E1), a rack's effect on throughput depends on the model and the latency target (none on Llama 2 70B in Server but up to 1.37 times at Interactive limits, and up to 2.67 times on Llama 3.1 405B at Interactive limits), cost depends on prices that moved, and the growth of demand rests on vendor-reported token counts and modelled electricity with no causal link and no audit. The movement of the binding constraint is not tested here.

Two limits carry forward. The audited series may end, since MLCommons announces that MLPerf Endpoints will replace Inference for the datacentre (*expected*), and it covers one model, so the record needs successor benchmarks and a tokens-per-task line; and every euro here is the book's derived estimate from list prices and an assumed utilisation. Chapter 16 turns from the token to the rack that produces it; Chapter 21 develops the cost model with the items this one omits.

## Sources

1. **MLCommons (2026).** *MLPerf Results Messaging Guidelines (MLPerf_Results_Messaging_Guidelines.adoc), policies repository, master branch.* MLCommons, GitHub. ([181, MLCommons, 2026](29_references.md#source-181))
2. **NVIDIA (2026).** *H100 GPU (product page and specifications).* NVIDIA Corporation. ([43, NVIDIA, n.d.](29_references.md#source-43))
3. **NVIDIA (2022).** *NVIDIA Hopper in Full Production (press release, 20 September 2022).* NVIDIA Corporation. ([541, NVIDIA, 2022](29_references.md#source-541))
4. **NVIDIA (2026).** *H200 GPU (product page and specifications).* NVIDIA Corporation. ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148))
5. **NVIDIA (2023).** *NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform (press release, 13 November 2023).* NVIDIA Corporation. ([119, NVIDIA, 2023](29_references.md#source-119))
6. **NVIDIA (2024).** *NVIDIA Announces Financial Results for Second Quarter Fiscal 2025 (press release, August 2024).* NVIDIA Corporation. ([124, NVIDIA, 2024](29_references.md#source-124))
7. **NVIDIA (2026).** *NVIDIA HGX Platform (HGX B200 and HGX B300 specifications).* NVIDIA Corporation. ([44, NVIDIA, n.d.](29_references.md#source-44))
8. **NVIDIA (2026).** *DGX B200: The Foundation for Your AI Factory (product page).* NVIDIA Corporation. ([45, NVIDIA, n.d.](29_references.md#source-45))
9. **NVIDIA (2025).** *NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025 (press release, February 2025).* NVIDIA Corporation. ([152, NVIDIA Corporation, 2025](29_references.md#source-152))
10. **NVIDIA (2026).** *GB200 NVL72 (product page and specifications).* NVIDIA Corporation. ([47, NVIDIA, n.d.](29_references.md#source-47))
11. **NVIDIA (2026).** *Hardware, NVIDIA DGX GB Rack Scale Systems User Guide.* NVIDIA Corporation. ([149, NVIDIA Corporation, 2026](29_references.md#source-149))
12. **NVIDIA (2026).** *NVIDIA GB300 NVL72 (product page and specifications).* NVIDIA Corporation. ([151, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-151))
13. **NVIDIA (2025).** *NVIDIA Announces Financial Results for Second Quarter Fiscal 2026 (press release, August 2025).* NVIDIA Corporation. ([633, NVIDIA, 2025](29_references.md#source-633))
14. **Advanced Micro Devices (2025).** *AMD Instinct MI300X Accelerator (data sheet).* Advanced Micro Devices, Inc. ([49, AMD, 2025](29_references.md#source-49))
15. **Advanced Micro Devices (2023).** *AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD Instinct MI300 Series (press release, 6 December 2023).* Advanced Micro Devices, Inc. ([778, Advanced Micro Devices, 2023](29_references.md#source-778))
16. **Advanced Micro Devices (2025).** *AMD Instinct MI325X Accelerator (data sheet).* Advanced Micro Devices, Inc. ([160, AMD, 2025](29_references.md#source-160))
17. **Advanced Micro Devices (2024).** *AMD Delivers Leadership AI Performance with AMD Instinct MI325X Accelerators (press release, 10 October 2024).* Advanced Micro Devices, Inc. ([779, Advanced Micro Devices, 2024](29_references.md#source-779))
18. **Advanced Micro Devices (2026).** *AMD Instinct MI355X GPU (datasheet).* Advanced Micro Devices, Inc. ([48, AMD, 2026](29_references.md#source-48))
19. **Advanced Micro Devices (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025 (press release, 12 June 2025).* Advanced Micro Devices, Inc. ([137, AMD, 2025](29_references.md#source-137))
20. **Google Cloud (2026).** *TPU7x (Ironwood), Cloud TPU documentation.* Google LLC. ([544, Google Cloud, n.d.](29_references.md#source-544))
21. **Google Cloud (2026).** *Cloud TPU release notes.* Google LLC. ([545, Google Cloud, n.d.](29_references.md#source-545))
22. **Google (2025).** *Ironwood: The first Google TPU for the age of inference (blog post, 9 April 2025).* Google LLC. ([546, Google, 2025](29_references.md#source-546))
23. **NVIDIA (2026).** *Rack-Scale Agentic AI Supercomputer, NVIDIA Vera Rubin NVL72 (product page).* NVIDIA Corporation. ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153))
24. **NVIDIA (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027.* NVIDIA Newsroom, press release, 17 November 2026. ([125, NVIDIA, 2026](29_references.md#source-125))
25. **Hobbhahn, M., Heim, L. and Aydos, G. (2023).** *Trends in machine learning hardware.* Epoch AI. ([780, Hobbhahn et al., 2023](29_references.md#source-780))
26. **MLCommons (2023).** *MLPerf Results Highlight Growing Importance of Generative AI and Storage.* MLCommons, 11 September 2023. ([781, MLCommons, 2023](29_references.md#source-781))
27. **MLCommons (2024).** *Llama 2 70B: An MLPerf Inference Benchmark for Large Language Models.* MLCommons, 27 March 2024. ([782, MLCommons, 2024](29_references.md#source-782))
28. **MLCommons (2026).** *MLPerf Inference rules (inference_rules.adoc), inference_policies repository, master branch.* MLCommons, GitHub. ([29, MLCommons, 2026](29_references.md#source-29))
29. **MLCommons (2026).** *MLPerf Compatibility Table (MLPerf_Compatibility_Table.adoc), policies repository, master branch.* MLCommons, GitHub. ([783, MLCommons, 2026](29_references.md#source-783))
30. **MLCommons (2026).** *MLCommons Releases New MLPerf Inference v6.0 Benchmark Results.* MLCommons, 1 April 2026. ([179, MLCommons, 2026](29_references.md#source-179))
31. **MLCommons (2026).** *MLCommons Sets Participation Record with New MLPerf Inference v6.1 Benchmark Results.* MLCommons, 16 September 2026. ([34, MLCommons, 2026](29_references.md#source-34))
32. **MLCommons (2024).** *MLPerf Inference v4.0 results repository (inference_results_v4.0), closed and open divisions.* MLCommons, GitHub. ([784, MLCommons, 2024](29_references.md#source-784))
33. **MLCommons (2024).** *MLPerf Inference v4.1 results repository (inference_results_v4.1), closed and open divisions.* MLCommons, GitHub. ([785, MLCommons, 2024](29_references.md#source-785))
34. **MLCommons (2025).** *MLPerf Inference v5.0 results repository (inference_results_v5.0), including summary_results.json.* MLCommons, GitHub. ([776, MLCommons, 2025](29_references.md#source-776))
35. **MLCommons (2025).** *MLPerf Inference v5.1 results repository (inference_results_v5.1), including summary_results.json.* MLCommons, GitHub. ([786, MLCommons, 2025](29_references.md#source-786))
36. **MLCommons (2026).** *MLPerf Inference v6.0 results repository (inference_results_v6.0), including summary_results.json.* MLCommons, GitHub. ([787, MLCommons, 2026](29_references.md#source-787))
37. **MLCommons (2026).** *MLPerf Inference v6.1 results repository (inference_results_v6.1), including summary.csv, summary.json and summary.xlsx.* MLCommons, GitHub. ([353, MLCommons, 2026](29_references.md#source-353))
38. **Chen, K., Patel, D., Nishball, D. et al. (2025).** *InferenceMAX™: Open Source Inference Benchmarking.* SemiAnalysis (newsletter), 9 October 2025. ([36, Chen et al., 2025](29_references.md#source-36))
39. **Artificial Analysis (2026).** *First results from AA-AgentPerf: the hardware benchmark for the agent era.* Artificial Analysis, 12 June 2026. ([788, Artificial Analysis, 2026](29_references.md#source-788))
40. **Artificial Analysis (2026).** *AA-AgentPerf methodology.* Artificial Analysis. ([789, Artificial Analysis, 2026](29_references.md#source-789))
41. **NVIDIA (2025).** *NVIDIA Blackwell Delivers Massive Performance Leaps in MLPerf Inference v5.0 (technical blog, April 2025).* NVIDIA Corporation. ([790, NVIDIA, 2025](29_references.md#source-790))
42. **NVIDIA (2026).** *NVIDIA Platform Delivers Lowest Token Cost Enabled by Extreme Co-Design (technical blog, 1 April 2026).* NVIDIA Corporation. ([791, NVIDIA, 2026](29_references.md#source-791))
43. **NVIDIA (2024).** *NVIDIA H200 Tensor Core GPUs and NVIDIA TensorRT-LLM Set MLPerf LLM Inference Records (technical blog, MLPerf Inference v4.0).* NVIDIA Corporation. ([792, NVIDIA, 2024](29_references.md#source-792))
44. **NVIDIA (2024).** *NVIDIA Blackwell Platform Sets New LLM Inference Records in MLPerf Inference v4.1 (technical blog, August 2024).* NVIDIA Corporation. ([793, NVIDIA, 2024](29_references.md#source-793))
45. **NVIDIA (2025).** *NVIDIA Blackwell Ultra Sets New Inference Records in MLPerf Debut (technical blog, September 2025).* NVIDIA Corporation. ([777, NVIDIA, 2025](29_references.md#source-777))
46. **NVIDIA (2026).** *An AI Factory for AI Reasoning, NVIDIA DGX B300 (product page).* NVIDIA Corporation. ([624, NVIDIA, n.d.](29_references.md#source-624))
47. **MLCommons (2026).** *MLPerf Inference Power Measurement Rules (power_measurement.adoc), inference_policies repository, master branch.* MLCommons, GitHub. ([794, MLCommons, 2026](29_references.md#source-794))
48. **Tschand, A., Rajan, A. T. R., Idgunji, S. et al. (2024).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from Microwatts to Megawatts for Sustainable AI.* arXiv:2410.12032 (v1 15 October 2024, v2 6 February 2025). ([28, Tschand et al., 2025](29_references.md#source-28))
49. **Chung, J.-W., Wu, R., Ma, J. J. and Chowdhury, M. (2026).** *Where Do the Joules Go? Diagnosing Inference Energy Consumption.* arXiv:2601.22076. ([795, Chung et al., 2026](29_references.md#source-795))
50. **Samsi, S., Zhao, D., McDonald, J., Li, B., Michaleas, A., Jones, M., Bergeron, W., Kepner, J., Tiwari, D. and Gadepally, V. (2023).** *From Words to Watts: Benchmarking the Energy Costs of Large Language Model Inference.* arXiv:2310.03003. ([796, Samsi et al., 2023](29_references.md#source-796))
51. **Elsworth, C., Huang, K., Patterson, D., Schneider, I., Sedivy, R., Goodman, S., Townsend, B., Ranganathan, P., Dean, J., Vahdat, A., Gomes, B. and Manyika, J. (2025).** *Measuring the environmental impact of delivering AI at Google Scale.* arXiv:2508.15734. ([50, Elsworth et al., 2025](29_references.md#source-50))
52. **You, J. (2025).** *How much energy does ChatGPT use?* Epoch AI, Gradient Updates, 7 February 2025. ([51, You, 2025](29_references.md#source-51))
53. **Amazon Web Services (2026).** *Amazon EC2 public price list (offer file AmazonEC2, version 20261203190139, regions eu-north-1 and us-east-1).* Amazon Web Services. ([797, AWS, 2026](29_references.md#source-797))
54. **Nebius (2026).** *NVIDIA GPU pricing, Nebius AI Cloud.* Nebius. ([798, Nebius, 2026](29_references.md#source-798))
55. **European Central Bank (2026).** *Euro foreign exchange reference rates: US dollar*. European Central Bank. ([799, ECB, 2026](29_references.md#source-799))
56. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML: reservation prices.* Amazon Web Services. ([234, AWS, 2026](29_references.md#source-234))
57. **Silicon Data (2026).** *Silicon Index: H100 rental price.* Silicon Data. ([800, Silicon Data, 2026](29_references.md#source-800))
58. **SemiAnalysis (2026).** *GPU Spot-Contract Composite Index methodology.* SemiAnalysis. ([801, SemiAnalysis, 2026](29_references.md#source-801))
59. **SemiAnalysis (2026).** *The Great GPU Shortage: rental capacity and the H100 1 year rental price index.* SemiAnalysis newsletter. ([802, SemiAnalysis, 2026](29_references.md#source-802))
60. **Eurostat (2026).** *Electricity prices for non-household consumers, bi-annual data (nrg_pc_205).* Luxembourg: Eurostat. ([803, Eurostat, 2026](29_references.md#source-803))
61. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025* (filed 5 February 2026). U.S. Securities and Exchange Commission. ([141, Alphabet, 2026](29_references.md#source-141))
62. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended June 30, 2026* (filed 29 July 2026). U.S. Securities and Exchange Commission. ([142, Microsoft, 2026](29_references.md#source-142))
63. **Amazon.com, Inc. (2025).** *Annual Report on Form 10-K for the fiscal year ended December 31, 2024.* U.S. Securities and Exchange Commission. ([1144, Amazon, 2025](29_references.md#source-1144))
64. **OpenAI (2023).** *GPT-4* (research page, dated 14 March 2023). OpenAI. ([804, OpenAI, 2023](29_references.md#source-804))
65. **OpenAI (2023).** *New models and developer products announced at DevDay* (6 November 2023). OpenAI. ([805, OpenAI, 2023](29_references.md#source-805))
66. **OpenAI (2024).** *Introducing Structured Outputs in the API* (6 August 2024). OpenAI. ([806, OpenAI, 2024](29_references.md#source-806))
67. **OpenAI (2025).** *Introducing GPT-5 for developers* (7 August 2025). OpenAI. ([807, OpenAI, 2025](29_references.md#source-807))
68. **OpenAI (2026).** *Introducing GPT-5.5* (23 April 2026). OpenAI. ([808, OpenAI, 2026](29_references.md#source-808))
69. **Anthropic (2024).** *Introducing the next generation of Claude* (4 March 2024). Anthropic. ([809, Anthropic, 2024](29_references.md#source-809))
70. **Anthropic (2025).** *Introducing Claude Opus 4.5* (24 November 2025). Anthropic. ([810, Anthropic, 2025](29_references.md#source-810))
71. **Anthropic (2026).** *Claude Opus 5.5* (22 September 2026). Anthropic. ([811, Anthropic, 2026](29_references.md#source-811))
72. **Anthropic (2026).** *Pricing* (Claude Developer Platform documentation, as read 2026-12-04). Anthropic. ([59, Anthropic, n.d.](29_references.md#source-59))
73. **Google (2024).** *Gemini 1.5 Flash price drop with tuning rollout complete, and more* (Google for Developers blog, 8 August 2024). Google. ([812, Google, 2024](29_references.md#source-812))
74. **OpenAI (2024).** *GPT-4o mini: advancing cost-efficient intelligence* (18 July 2024). OpenAI. ([813, OpenAI, 2024](29_references.md#source-813))
75. **Google (2025).** *Gemini 2.5: Updates to our family of thinking models* (Google for Developers blog, 17 June 2025). Google. ([814, Google, 2025](29_references.md#source-814))
76. **Google (2026).** *Gemini Developer API pricing* (as read 2026-12-04). Google. ([815, Google, 2026](29_references.md#source-815))
77. **OpenAI (2026).** *Reasoning models* (OpenAI developer documentation guide, as read 2026-12-04). OpenAI. ([56, OpenAI, n.d.](29_references.md#source-56))
78. **Anthropic (2026).** *Thinking pricing* (Claude Developer Platform documentation, as read 2026-12-31). Anthropic. ([57, Anthropic, n.d.](29_references.md#source-57))
79. **DeepLearning.AI (2025).** *Benchmarking costs climb: reasoning LLMs are pricey to test* (The Batch, 11 June 2025). DeepLearning.AI. ([816, DeepLearning.AI, 2025](29_references.md#source-816))
80. **Appenzeller, G. (2024).** *Welcome to LLMflation: LLM inference cost is going down fast* (12 November 2024). Andreessen Horowitz. ([817, Appenzeller, 2024](29_references.md#source-817))
81. **Cottier, B., Snodin, B., Owen, D. and Adamczewski, T. (2025).** *LLM inference prices have fallen rapidly but unequally across tasks* (Data Insight, 12 March 2025). Epoch AI. ([818, Cottier et al., 2025](29_references.md#source-818))
82. **Epoch AI (2026).** *The plunging price of thought* (Emberson, L. and Roodman, D.; 22 September 2026, updated 23 September 2026). Epoch AI. ([819, Epoch AI, 2026](29_references.md#source-819))
83. **Gundlach, H., Lynch, J., Mertens, M. and Thompson, N. (2025).** *The Price of Progress: Price Performance and the Future of AI* (arXiv:2511.23455, v1 28 November 2025, v2 23 March 2026). arXiv. ([820, Gundlach et al., 2025](29_references.md#source-820))
84. **Pichai, S. (2025).** *Google I/O 2025: From research to reality.* Google (The Keyword). ([821, Pichai, 2025](29_references.md#source-821))
85. **Pichai, S. (2025).** *Q2 earnings call: CEO's remarks.* Google (Alphabet). ([822, Pichai, 2025](29_references.md#source-822))
86. **Pichai, S. (2025).** *Q3 earnings call: Remarks from our CEO.* Google (Alphabet). ([823, Pichai, 2025](29_references.md#source-823))
87. **Pichai, S. (2026).** *I/O 2026: Welcome to the agentic Gemini era.* Google (The Keyword). ([824, Pichai, 2026](29_references.md#source-824))
88. **Pichai, S. (2026).** *Q3 2026 earnings call: Remarks from our CEO.* Google (Alphabet). ([825, Pichai, 2026](29_references.md#source-825))
89. **Microsoft Corporation (2025).** *Microsoft FY25 Fourth Quarter Earnings Conference Call* (transcript, 30 July 2025). Microsoft Investor Relations. ([826, Microsoft, 2025](29_references.md#source-826))
90. **OpenAI (2025).** *OpenAI DevDay 2025.* OpenAI. ([827, OpenAI, 2025](29_references.md#source-827))
91. **Aubakirova, M., Atallah, A., Clark, C., Summerville, J. and Midha, A. (2026).** *State of AI: An empirical 100 trillion token study with OpenRouter.* arXiv:2601.10088. ([828, Aubakirova et al., 2026](29_references.md#source-828))
92. **International Energy Agency (2025).** *Energy and AI.* World Energy Outlook Special Report. Paris: IEA. ([829, IEA, 2025](29_references.md#source-829))
93. **International Energy Agency (2026).** *Key questions on energy and AI* (presentation by N. Kauf, 11 June 2026). Paris: IEA. ([830, IEA, 2026](29_references.md#source-830))
94. **Shehabi, A., Newkirk, A., Smith, S.J. et al. (2024).** *2024 United States Data Center Energy Usage Report.* LBNL-2001637. Berkeley, CA: Lawrence Berkeley National Laboratory. ([831, Shehabi et al., 2024](29_references.md#source-831))
95. **Smith, S.J., Hubbard, A., Newkirk, A., Ganeshalingam, M., Holecek, B., Sartor, D., Mills, M. and Shehabi, A. (2026).** *United States Data Center Energy Usage Report: 2025 Update.* Berkeley, CA: Lawrence Berkeley National Laboratory. ([832, Smith et al., 2026](29_references.md#source-832))
96. **Ho, A., Besiroglu, T., Erdil, E., Owen, D., Rahman, R., Guo, Z. C., Atkinson, D., Thompson, N. and Sevilla, J. (2024).** *Algorithmic progress in language models.* arXiv:2403.05812. ([73, Ho et al., 2024](29_references.md#source-73))
97. **Artificial Analysis (2026).** *AA-AgentPerf: The Hardware Benchmark for the Agent Era (datacenter systems).* Artificial Analysis. ([833, Artificial Analysis, 2026](29_references.md#source-833))
98. **European Union (2024).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated version of 27 July 2026.* Official Journal of the European Union, L, 2024/1689. ([140, European Union, 2024](29_references.md#source-140))
99. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([7, Nordqvist, 2026](29_references.md#source-7))
100. **Google Cloud (2026).** *TPU v6e (Trillium).* Google LLC. ([217, Google Cloud, 2026](29_references.md#source-217))
101. **Bhargava, R., Allison, T. and Petty, H. (2026).** *NVIDIA Vera Rubin POD: Seven Chips, Five Rack-Scale Systems, One AI Supercomputer.* NVIDIA Technical Blog, 16 March 2026. ([842, Bhargava et al., 2026](29_references.md#source-842))
