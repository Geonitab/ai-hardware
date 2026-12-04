# Generations of tokens: throughput, energy and cost per token {#generations-of-tokens}

Each new accelerator generation arrives with a ratio: more operations, more bandwidth, a multiple of the last part's tokens. This chapter keeps the ratios that survive a check and says what each leaves out. It is the numeric record of the **token ledger** of Chapter 2, each term at a stated model, precision, context length and latency target and graded **E1** to **E5**. It concerns **W2 Prefill** and **W3 Decode** as served (Chapter 14 gives the mechanisms), the layers **L1 Silicon** to **L5 Energy** as they show in a measured figure, and the **binding constraint** only indirectly. It tests T2 in the narrow form stated in the Summary, and the part of T0 which says each generation lowers the energy and cost of a token at constant quality while total demand grows faster.

> *Research question: How far have throughput, energy and cost per token changed from one generation of AI hardware to the next, how much of that change can be assigned to which factor, and how much of the evidence is independent of the vendors, as of 4 December 2026?*
>
> *Answer in brief: On one model at one accuracy target the B200 delivers about 3.2 times the H100's tokens per accelerator in the same round, with FP4 weights against FP8 inside the ratio. Software moved the H100 by up to 40 to 45 per cent in its first rounds, a precision change not excluded, and later chips by a few per cent. No source separates the gain into silicon, memory, precision, interconnect, software and batching, so the book gives none. A joule per token needs its boundary and workload. The derived list price per million tokens on rented capacity, a December 2026 market state, fell 24 to 41 per cent across NVIDIA's H100 to B200 step within one price channel and changes by minus 64 to plus 77 per cent across channel pairs; it is set by hourly price and utilisation, not electricity. Reported tokens and modelled data-centre electricity both grew; whether the energy of a token fell is open. T2 is not refuted by the one pair tested; the unit-cost part of T0 holds for NVIDIA's step within one price channel and is open in magnitude.*

![Boundaries around one token, from the accelerator to the grid meter, and the measurement in this chapter that sits at each](images/diagram_15_token_ledger.png)

*Figure 15.1: Nested measurement boundaries of a joule per token, from the accelerator to the grid meter, and the figures of this chapter that sit at each. Source: the boundary statements of the sources in Table 15.6; the arrangement is the book's own.*

## What the chapter claims and what it does not

The chapter advances seven numbered propositions, the book's own conclusions and not findings of any source, each stated where its evidence is given.

The record is dated 4 December 2026. The chapter does not rank products, treat training (Chapter 13) or the serving mechanisms (Chapter 14), or serve as a price list. "Available" means the Availability field of the MLPerf results table or a vendor's statement that a product ships; announced is not available. A per-accelerator throughput is the book's division of system tokens per second by the accelerators, a derived metric that MLCommons says must not be presented as official ([1501, MLCommons, 2026](29_references.md#source-1501)). Constant quality is shown only by the 99.9 per cent ROUGE target on one OpenOrca task, not for FP4 against FP8 on reasoning or long context. The euro figures are for short-context output tokens (at most 1,024 tokens in and out) and leave prefill uncosted. The cost analysis covers one vendor's pair, NVIDIA's H100 and B200: no AMD or TPU price channel is used, and the ledger holds no list price per MI300X or MI355X hour.

Table 15.1 gives only the boundary this chapter holds each ledger term to (Chapter 2 defines them). A "token" in the audited benchmarks is an output token.

| Term | Boundary required in this chapter |
|---|---|
| Tokens per second per user | A stated time to first token (TTFT) and time per output token (TPOT) |
| Tokens per second per accelerator | System under test, counted by accelerators (derived); scale stated |
| Tokens per second per rack | Rack-scale submissions only (72 accelerators) |
| Joules per token at the wall | AC power of the system under test during the performance run, a data-centre system with host |
| Joules per token at the meter | Grid connection of the facility; no per-token figure found |
| Euro per million tokens | Price of an accelerator-hour, utilisation and throughput; price is not cost |

*Table 15.1: The boundary at which this chapter holds each term of the token ledger.*

## What the vendors specify: the generation record

A specification is E3: a peak figure for a stated precision, not a result. Table 15.2 gives the record for the products the audited tables cover. The dense FP8 figure is the vendor's sparse figure halved where the vendor lists only the sparse one ([1502, NVIDIA, 2026](29_references.md#source-1502)), and per-GPU values for rack and node products are the book's division of the vendor's totals.

| Product | Available | Memory, bandwidth | Peak dense FP8 (TFLOPS) | Grade, source | Limitation |
|---|---|---|---|---|---|
| NVIDIA H100 SXM | 2022 | 80 GB, 3.35 TB/s | 1,979 | E3 ([1502, NVIDIA, 2026](29_references.md#source-1502)) | Dense is the book's halving; up to 700 W. NVIDIA's statement of September 2022 says partners planned in October to roll out products and services ([1503, NVIDIA, 2022](29_references.md#source-1503)). |
| NVIDIA H200 SXM | 2024 | 141 GB, 4.8 TB/s | 1,979 | E3 ([1504, NVIDIA, 2026](29_references.md#source-1504)) | Same compute as H100; preliminary specifications. Shipping expected in the second quarter of 2024 ([1505, NVIDIA, 2023](29_references.md#source-1505)); one cloud listed it by August 2024 ([1506, NVIDIA, 2024](29_references.md#source-1506)). |
| NVIDIA B200, per GPU | 2025 | 180 GB, 8 TB/s | 4,500; FP4 dense 9,000 | E3 ([1507, NVIDIA, 2026](29_references.md#source-1507)), ([1508, NVIDIA, 2026](29_references.md#source-1508)) | Per-GPU values divide 8-GPU totals; the DGX B200 system draws about 14.3 kW ([1508, NVIDIA, 2026](29_references.md#source-1508)). Year from NVIDIA's report of Blackwell sales in its first quarter ([1509, NVIDIA, 2025](29_references.md#source-1509)). |
| NVIDIA GB200 NVL72, per GPU | 2025 | 186 GB, 8 TB/s | 5,000; FP4 dense 10,000 | E3 ([1510, NVIDIA, 2026](29_references.md#source-1510)) | Rack totals divided by 72. The DGX GB200 rack draws "approximately" 120 kW, a nominal value ([1511, NVIDIA, 2026](29_references.md#source-1511)). |
| NVIDIA B300 and GB300 NVL72 | 2025 | 2.1 TB per 8 GPUs; 20 TB per 72 GPUs | 4,500; 5,000 | E3 ([1507, NVIDIA, 2026](29_references.md#source-1507)), ([1512, NVIDIA, 2026](29_references.md#source-1512)) | FP4 dense 13,500 and 15,000 per GPU. Per-GPU memory not stated. Year from "production of Blackwell Ultra is ramping" ([1513, NVIDIA, 2025](29_references.md#source-1513)). |
| AMD Instinct MI300X | 2023 | 192 GB, 5.3 TB/s | 2,615 | E3 ([1514, Advanced Micro Devices, 2025](29_references.md#source-1514)) | Peak theoretical, dense; 750 W; no FP4. Availability announced 6 December 2023 ([1515, Advanced Micro Devices, 2023](29_references.md#source-1515)). |
| AMD Instinct MI325X | 2025 | 256 GB, 6.0 TB/s | 2,615 | E3 ([1516, Advanced Micro Devices, 2025](29_references.md#source-1516)) | Same compute as MI300X; 1,000 W. Year rests on an "on track" statement of October 2024 ([1517, Advanced Micro Devices, 2024](29_references.md#source-1517)). |
| AMD Instinct MI355X | 2025 | 288 GB, 8 TB/s | 5,033; MXFP4 10,066 | E3 ([1518, Advanced Micro Devices, 2026](29_references.md#source-1518)) | 1,400 W. "Rolling out" at hyperscalers in June 2025 ([1519, Advanced Micro Devices, 2025](29_references.md#source-1519)). |
| Google TPU v6e (Trillium) | 2024 | 32 GiB, 1.64 TB/s | No FP8 row; BF16 918, INT8 1,836 TOPS | E3 ([1520, Google Cloud, 2026](29_references.md#source-1520)) | Generally available 16 December 2024 ([1521, Google Cloud, 2026](29_references.md#source-1521)). No chip power stated. |
| Google TPU7x (Ironwood) | 2026 | 192 GiB, about 7.4 TB/s | 4,614 | E3 ([1520, Google Cloud, 2026](29_references.md#source-1520)) | Announced 9 April 2025 ([1522, Google, 2025](29_references.md#source-1522)); the Cloud TPU release notes list TPU7x in Preview on 24 November 2025 and generally available on 31 March 2026 ([1521, Google Cloud, 2026](29_references.md#source-1521)). No chip power stated. |
| NVIDIA Vera Rubin NVL72, per GPU | Not verified | 288 GB HBM4, 19.2 TB/s | Not entered; NVFP4 inference 50 PFLOPS, labelled sparse | E3 ([1523, NVIDIA, 2026](29_references.md#source-1523)) | The page reads "Available Now"; the first delivery date was not verified. The page's footnote labels the 50 PFLOPS as sparse (training NVFP4, 35 PFLOPS, as dense), which agrees with Chapter 14. |

*Table 15.2: Specification record (E3) of the accelerators with audited results, by year of availability, as read on 4 December 2026; peak definitions differ by vendor, see the Limitation column.*

Three things follow before any measurement. Compute and memory did not move together: the H200 has the H100's arithmetic with 1.43 times the bandwidth and 1.76 times the capacity, and the MI325X the MI300X's arithmetic with more memory. The B200's dense FP4 peak is 4.55 times the H100's FP8 figure, against 2.3 times at equal precision, so a ratio of peaks changes by a factor of two with the precision used. And the long-run trend is slower than the product steps: Epoch AI finds peak FP32 of ML accelerators doubling every 2.3 years, and peak FP32 per watt every 3.0 years, over 2010 to 2023 ([1524, Hobbhahn et al., 2023](29_references.md#source-1524)) (E2 fits that stop before the H200 and Blackwell).

## What audited measurement shows (E1)

### The benchmark and its rules

The series uses MLPerf Inference, closed division, data-centre suite, only results whose Availability field reads available, and one model: Llama 2 70B at the 99.9 per cent accuracy target, the one LLM benchmark with the same definition in every round from v4.0 (27 March 2024) to v6.1 (16 September 2026); v3.1 used GPT-J ([1525, MLCommons, 2023](29_references.md#source-1525)). The task is an OpenOrca subset with inputs and outputs of at most 1,024 tokens, scored against 99.9 per cent of the FP32 reference ROUGE ([1526, MLCommons, 2024](29_references.md#source-1526)). The conversational limits are a TTFT of 2,000 ms and a TPOT of 200 ms; the Interactive category added in v5.0 tightens them to 450 ms and 40 ms ([1527, MLCommons, 2026](29_references.md#source-1527)).

MLCommons allows comparison only between results of the same benchmark and scenario in compatible versions, with differences in version, division, category, verified status, scenario or chip count stated ([1501, MLCommons, 2026](29_references.md#source-1501)). Its compatibility table marks Llama 2 70B compatible for v4.0 to v6.0 and has no v6.1 column ([1528, MLCommons, 2026](29_references.md#source-1528)); same-round comparisons are unaffected, and cross-round comparisons that include v6.1 are marked below. The accuracy target, token limits and conversational latency limits did not change from v4.0 to v6.1 ([1527, MLCommons, 2026](29_references.md#source-1527)), but a harness option (LoadGen++, v6.0) and speculative decoding in interactive scenarios changed what submitters may do ([1529, MLCommons, 2026](29_references.md#source-1529)), ([1530, MLCommons, 2026](29_references.md#source-1530)). MLPerf Endpoints will replace Inference in data centres, so v6.1 may be the last round (*expected*, on the strength of the v6.1 announcement) ([1530, MLCommons, 2026](29_references.md#source-1530)).

### Per-accelerator throughput by generation

Figure 15.2 and Table 15.3 give the derived per-accelerator throughput, Offline and Server kept apart because Offline has no latency constraint and Server reports the highest Poisson arrival rate that meets the TTFT and TPOT limits ([1527, MLCommons, 2026](29_references.md#source-1527)).

![Llama 2 70B throughput per accelerator in audited MLPerf Inference rounds, by accelerator, scenario and weight precision](images/chart_llama2_70b_per_accelerator.png)

*Figure 15.2: Llama 2 70B (99.9 per cent) throughput per accelerator, derived as system tokens per second divided by accelerators, NVIDIA (upper) and AMD (lower), Offline (left) and Server (right). Markers only, and no trend is implied: points differ in submitter, software, weight precision (marker shape) and system scale (8-accelerator nodes, 72-accelerator racks; scale is not encoded, see Table 15.3), so no line joins them; the axis is in time. The shaded v6.1 round is outside the compatibility table. Source: MLCommons result repositories, v4.0 to v6.1, read 2026-12-04, derived by the book.*

| Product, system | Offline / Server, tokens/s per accelerator (derived), by round | Weights | Limitation |
|---|---|---|---|
| H100 SXM, 8x | 2,786 / 2,688 (v4.0); 3,066 / 2,963 (v4.1); 3,913 / 3,888 (v5.0) | Not stated (v4.x); FP8 (v5.0) | No 8-accelerator SXM Server result after v5.0 in the tables read. |
| H200 SXM, 8x | 4,358 / 4,099 (v4.1); 4,432 / 4,134 (v5.0); 4,415 / 4,254 (v5.1) | Not stated (v4.1); FP8 | The v4.1 system is NVIDIA's variant with a custom thermal solution. |
| MI300X, 8x | 2,939 / 2,629 (v4.1); 3,482 / 3,108 (v5.1); 3,450 / 3,183 (v6.0) | Not stated (v4.1); FP8 | Submitters and stacks differ by round (AMD, then MangoBoost). |
| MI325X, 8x | 4,241 / 3,841 (v5.0); 4,319 / 4,017 (v5.1); 4,235 / 3,986 (v6.0) | FP8 | The v6.0 entry is from MangoBoost. |
| B200 SXM, 8x | 12,357 / 12,305 (v5.0); 12,864 / 12,701 (v5.1); 13,072 / 12,953 (v6.0); 12,838 / 12,800 (v6.1) | FP4 | A single-GPU Preview result in v4.1 (11,264 Offline) is not in the series. |
| B300 SXM, 8x | 14,119 / 13,549 (v6.0); 14,441 / 14,354 (v6.1) | FP4 | Three submissions in v6.0, thirteen in v6.1 at 8 accelerators. |
| GB200 NVL72, 72 accelerators | 12,334 / 11,251 (v6.0); 12,417 / 12,648 (v6.1) | FP4 | Rack-scale; one submission per round. |
| GB300 NVL72, 72 accelerators | 15,651 / 12,059 (v6.0); 15,779 / 13,124 (v6.1) | FP4 | Rack-scale; one submission per round (v6.1: CoreWeave). v6.1 also holds 4- and 8-accelerator GB300 entries that score higher per accelerator (best 16,532 / 15,998). |
| MI355X, 8x | 12,935 / 12,535 (v6.0); 13,315 / 13,068 (v6.1) | FP4 | Six submissions in v6.1. |
| Intel Gaudi 2, 8x | 1,004 / 786 (v4.0) | Not stated | No later Gaudi LLM result in v5.0 to v6.1. |
| Google TPU | None | None | The only TPU entry in v5.0 to v6.1 is a tpu-v6e-4 on an image-generation benchmark. |

*Table 15.3: Audited Llama 2 70B (99.9 per cent) throughput per accelerator (E1; the per-accelerator division is a derived metric), best Available closed-division result per cell, read 2026-12-04. Sources: MLPerf Inference repositories, v4.0 ([1531, MLCommons, 2024](29_references.md#source-1531)), v4.1 ([1532, MLCommons, 2024](29_references.md#source-1532)), v5.0 ([1533, MLCommons, 2025](29_references.md#source-1533)), v5.1 ([1534, MLCommons, 2025](29_references.md#source-1534)), v6.0 ([1535, MLCommons, 2026](29_references.md#source-1535)), v6.1 ([1536, MLCommons, 2026](29_references.md#source-1536)).*

Five observations carry weight. First, in the same round (v5.0) the 8x B200 gives 12,305 tokens per second per accelerator in Server against 3,888 for the 8x H100 SXM, a ratio of 3.16 (Offline 12,357 against 3,913, also 3.16), and 2.79 against the H200 Offline. It is a system result, not a silicon one: the B200 submissions use FP4 weights and the Hopper submissions FP8, with the accuracy target held ([1533, MLCommons, 2025](29_references.md#source-1533)). Second, after launch the B200 moved little: +5.8 per cent Offline and +5.3 in Server from v5.0 to v6.0, the last compatible round; the v6.1 result, outside the table, is 1.8 and 1.2 per cent below v6.0. Against other families the sign depends on the round: in v6.0 the B300 is 8.0 and 4.6 per cent above the B200 and the MI355X 0.99 and 0.97 of it; in v6.1 the B300 is 12.5 and 12.1 per cent above and the MI355X 3.7 and 2.1 per cent above. All are FP4 best submissions from different submitters, software and systems, so the gaps are between submissions, not chips. Third, a rack did not consistently raise per-accelerator throughput: the GB200 NVL72 gave 0.87 (Server) and 0.94 (Offline) of the best 8x B200 in v6.0 and 0.99 and 0.97 in v6.1; the GB300 NVL72 gave 0.89 and 1.11 of the best 8x B300 in v6.0 and 0.91 and 1.09 in v6.1. MLCommons states no cause and the book attributes none ([1535, MLCommons, 2026](29_references.md#source-1535)), ([1536, MLCommons, 2026](29_references.md#source-1536)). Fourth, the latency target is a ledger term in itself: at the Interactive limits the v5.0 H100 SXM delivers 0.45 of its Offline figure, the H200 0.57, the B200 0.63 and the v6.1 MI355X 0.70 ([1533, MLCommons, 2025](29_references.md#source-1533)), ([1536, MLCommons, 2026](29_references.md#source-1536)). Fifth, category matters: an RDI-category submission of six B200 (NVFP4, open division) reached 21,821 per accelerator Offline in v6.1, 1.7 times the best Available closed 8-accelerator result, a gap between categories and not a hardware advance ([1536, MLCommons, 2026](29_references.md#source-1536)). Each cell is the best submission per family, round and scenario, often a single one, with no run-to-run spread.

On Llama 3.1 405B (v5.0, Offline) the 8x B200 gives 192.3 tokens per second per accelerator, the H200 71.7 and the H100 54.5, ratios of 2.7 and 3.5 that again mix FP4 with FP8 ([1533, MLCommons, 2025](29_references.md#source-1533)). The rack's position depends on the latency target: in v6.0 the GB300 NVL72 was 1.10 times the 8x B300 Offline, 1.39 times in Server and 2.67 times in Interactive, all single NVIDIA submissions ([1535, MLCommons, 2026](29_references.md#source-1535)). A larger NVLink domain mattering most for a large model under tight latency is consistent with this, but the racks also differ in memory and software, so the reading is the book's own (E5). The only audited Rubin-generation figure is a v6.1 Preview result: the Vera Rubin NVL72 reached 16,435 per accelerator on DeepSeek-R1 Offline at FP4, 2.2 times the GB200 NVL72 at FP4 on 72 accelerators in the same round ([1536, MLCommons, 2026](29_references.md#source-1536)).

### Independent continuous benchmarks

Two continuous benchmarks add model coverage with other boundaries. SemiAnalysis's InferenceMAX, now InferenceX, is open source and runs nightly; it reports tokens per second per GPU, cost per million tokens and tokens per provisioned megawatt, and its first version uses thermal design power, not measured power ([1537, Chen et al., 2025](29_references.md#source-1537)). AMD and NVIDIA supplied hardware and configurations and the funding is not stated, so "independent" and "vendor-supplied" both apply. For GPT-OSS 120B it gives 900,000 tokens per second per megawatt for the H100 and 2.8 million for the B200 ([1537, Chen et al., 2025](29_references.md#source-1537)). Artificial Analysis's AA-AgentPerf reports agents per megawatt on replayed coding-agent trajectories (mean input about 27,000 tokens) with accelerator power measured under load; NVIDIA submitted its own configurations and Artificial Analysis built the H200 and MI355X in-house ([1538, Artificial Analysis, 2026](29_references.md#source-1538)), ([1539, Artificial Analysis, 2026](29_references.md#source-1539)). Both are E1 for their published method only. Their ratio of about three for the H100 and B200 is not corroboration of the MLPerf 3.2: metric, model, power basis and conditions differ.

**Proposition 1** is supported at a fixed model and accuracy target: audited per-accelerator throughput in the same round is about 3.2 times higher for the B200 than for the H100 (E1, derived). It is a system result at a stated precision and holds for one model.

## Software on fixed hardware

A same-chip comparison removes silicon, memory and interconnect and, if the precision is held, the precision. The H100 SXM rose from 2,786 to 3,913 tokens per second per accelerator Offline between v4.0 and v5.0, +40 per cent, and from 2,688 to 3,888 in Server, +45 per cent. The v4.x files do not state the precision, so a numeric change cannot be excluded, and v4.0 was the benchmark's first LLM round, so the gain may follow the benchmark's age as well as the chip's ([1531, MLCommons, 2024](29_references.md#source-1531)), ([1533, MLCommons, 2025](29_references.md#source-1533)); NVIDIA reports "up to 1.5x in the last year" (E4) ([1540, NVIDIA, 2025](29_references.md#source-1540)). The H200 moved 1.3 per cent Offline and 3.8 in Server between v4.1 and v5.1, and the B200 5.8 and 5.3 per cent from v5.0 to v6.0, so those series are nearly flat from first entry. The MI300X rose 18 per cent Offline from v4.1 to v5.1, with a change of submitter and stack, then fell 0.9 per cent to v6.0 ([1532, MLCommons, 2024](29_references.md#source-1532)), ([1534, MLCommons, 2025](29_references.md#source-1534)), ([1535, MLCommons, 2026](29_references.md#source-1535)).

Vendor-reported cases hide changes of system. NVIDIA reports that the GB300 NVL72 on DeepSeek-R1 reached "up to 2.7x" its debut throughput in Server and 1.68 times Offline ([1541, NVIDIA, 2026](29_references.md#source-1541)). The audited entries show 5,842 tokens per second per accelerator Offline on 72 accelerators in v5.1 and 9,821 on 8 in v6.0, and Server 2,907 and 8,064 from different submitters: same accelerator, but system size, submitter and software changed, so the ratio is not a software factor ([1534, MLCommons, 2025](29_references.md#source-1534)), ([1535, MLCommons, 2026](29_references.md#source-1535)). NVIDIA's "nearly 1.5x" per GPU for disaggregated serving compares a 72-GPU GB200 NVL72 with an 8-GPU DGX B200 on in-flight batching ([1544, NVIDIA, 2025](29_references.md#source-1544)), so rack and serving method are confounded.

**Proposition 2** is supported with confounds. The H100 gain comes from a pair of rounds with a precision change not excluded and a new benchmark; the H200 and B200 series, and the MI300X after its first change, are nearly flat. A ledger entry for a chip is a time series with a software version, and a same-chip comparison measures software only if precision and system are held (E1 derived; E4 for vendor reports).

## The decomposition: what no source quantifies

The brief asks for the split of the generational gain into silicon, memory, precision, interconnect, software and batching. **No source read gives it.** Vendors give composite ratios, and the independent series give composite ratios at one precision pair. Table 15.4 collects what each factor is shown to contribute; the book fills no gap with an estimate.

| Factor | What a source shows | Grade | Limit |
|---|---|---|---|
| Silicon, L1 | Dense FP8 peak per GPU 1,979 (H100) to 4,500 (B200), 2.3 times; H200 equals H100, MI325X equals MI300X | E3 | Peak, not delivered |
| Memory, L2 | Bandwidth 3.35 to 8 TB/s (2.4 times), capacity 80 to 180 GB; H200 against H100 in v5.0 measured +13 per cent Offline and +6 per cent Server with 1.43 times the bandwidth | E3; E1 derived | Cause not isolated |
| Precision | FP4 dense peak is twice FP8 on Blackwell | E3 | Peak; no audited run varies precision with hardware fixed |
| Interconnect, L3 | NVLink 900 to 1,800 GB/s per GPU; NVL72 per accelerator 0.87 to 1.11 of 8x on Llama 2 70B, and 1.0 to 2.7 times on Llama 3.1 405B by scenario | E3; E1 derived | Model size dominates; one submission per cell |
| Software | +40 to +45 per cent (H100, v4.0 to v5.0, precision unstated, benchmark age confounded); +1 to +6 per cent (H200, B200). NVIDIA: 2.4 and 2.9 times on GPT-J between rounds, +12 and +5 per cent on the H100 in Llama 2 70B from v4.0 to v4.1 | E1 derived; E4 | Submitter, system and round confounded; GPT-J is a small model ([1542, NVIDIA, 2024](29_references.md#source-1542)), ([1543, NVIDIA, 2024](29_references.md#source-1543)) |
| Batching | NVIDIA's 1.9 times for H200 against H100 compares a batch of 32 with a batch of 8, which the larger memory permits | E4 | Part of that ratio is batching, not silicon |

*Table 15.4: What each factor of the generational improvement is shown to contribute, with its grade. No row is a share of a total. Sources: ([1502, NVIDIA, 2026](29_references.md#source-1502)), ([1504, NVIDIA, 2026](29_references.md#source-1504)), ([1507, NVIDIA, 2026](29_references.md#source-1507)), ([1533, MLCommons, 2025](29_references.md#source-1533)), ([1535, MLCommons, 2026](29_references.md#source-1535)), ([1542, NVIDIA, 2024](29_references.md#source-1542)), ([1543, NVIDIA, 2024](29_references.md#source-1543)).*

The vendor composites explain why no split can be taken from them. Table 15.5 sets six of them against what differs.

| Vendor claim | Baseline | Precision | Workload and latency | Scale and status |
|---|---|---|---|---|
| NVIDIA: 30 times LLM inference, 25 times energy efficiency, GB200 NVL72 ([1510, NVIDIA, 2026](29_references.md#source-1510)) | HGX H100 scaled over InfiniBand | FP8 not stated on the baseline | TTL 50 ms, first token 5 s, 32,768 in and 1,024 out; no model named | 72 GPUs against 8-GPU systems; projected |
| NVIDIA: 15 times per GPU, DGX B200 ([1508, NVIDIA, 2026](29_references.md#source-1508)) | DGX H100 | Not stated | TTL 50 ms, first token 5 s; no model named | 8-GPU systems; projected |
| NVIDIA: up to 50 times AI factory output, GB300 NVL72 ([1512, NVIDIA, 2026](29_references.md#source-1512)) | H100 | FP4 with disaggregation against FP8 with in-flight batching | DeepSeek-R1, 32K in, 8K out; product of 10 times per user and 5 times per megawatt | Rack against H100; projected |
| NVIDIA: up to 50 times throughput per megawatt, 35 times lower cost per token ([1545, NVIDIA, 2026](29_references.md#source-1545)) | Hopper | Not stated | Cites SemiAnalysis InferenceX, Q1 2026; limited by the page to low-latency agentic workloads; boundary not stated | Not stated |
| AMD: 35 times, MI355X ([1519, Advanced Micro Devices, 2025](29_references.md#source-1519)) | MI300X | FP4 against FP8 | Llama 3.1 405B, 32,768 in, 1,024 out; footnote prints different latencies for the two | 8 GPUs each; AMD internal test |
| NVIDIA: up to 10 times tokens per megawatt, one-tenth cost per million tokens, Vera Rubin NVL72 ([1523, NVIDIA, 2026](29_references.md#source-1523)) | GB200 NVL72 | Not stated in the claim | Kimi-K2-Thinking, 32K in, 8K out | Projected, subject to change |

*Table 15.5: Vendor-reported generational ratios (E4) and what differs between each ratio's two sides.*

None of the six shares a model, precision, latency target and system size with another, and several are projections; they are quoted as claims, not results. As in Chapter 14 the projections are not labelled *expected*; whether the multiples will be realised is *speculation*, as is whether a numerical step beyond FP4 follows. Fixed-model Server throughput per accelerator went from the first-round H100 (2,688, v4.0) to the first B200 round (12,305, v5.0), 4.6 times in about one year, and to the v6.0 B200 (12,953), 4.8 times in 2.0 years, or about 2.2 times a year (derived, E5). Both endpoints are rule-compatible (v4.0 to v6.0); with the v6.1 B200 the rate is 1.9 a year, but v6.1 is outside the compatibility table. The rate runs from 2.2 to 4.6 by endpoint because one step, Hopper to Blackwell, with the FP8 to FP4 change and an unstated v4.0 precision inside it, is divided by a period the endpoint sets. It is a step, not a stable trend, and supports no extrapolation.

**Proposition 3** is supported. The generational improvement at fixed model is real and measured (E1), its composition is not known, and vendor ratios cannot stand in for it. The ledger records the system result and the precision beside it, never a share attributed to silicon.

## Joules per token, and the boundary that makes them comparable

A joule per token is power divided by throughput, and the boundary of the power measurement decides the number as much as the chip does (Figure 15.1). MLPerf Power measures AC power at the wall of the whole system under test, host, accelerators, memory and fans included, with an external analyser, during the performance run only ([1546, MLCommons, 2026](29_references.md#source-1546)); cooling plant and storage are outside it, and measuring cooling "remains future work" ([1547, Tschand et al., 2024](29_references.md#source-1547)). Data-centre LLM power submissions exist in two rounds only, v5.0 (Fujitsu, eight H100 NVL) and v5.1 (Lenovo, eight B200 SXM); v6.0 and v6.1 contain none ([1533, MLCommons, 2025](29_references.md#source-1533)), ([1534, MLCommons, 2025](29_references.md#source-1534)). The joules per token below are the book's division of published watts by tokens per second (E1 inputs, derived output).

On Llama 2 70B the Fujitsu H100 NVL system drew 4,952 W for 18,085 tokens per second Offline, 0.274 J per token, and 4,994 W for 16,849 in Server, 0.296 J; the Lenovo B200 system drew 10,401 W for 102,909 Offline, 0.101 J, and 10,435 W for 99,204 in Server, 0.105 J. The ratio is 2.7 Offline and 2.8 in Server ([1533, MLCommons, 2025](29_references.md#source-1533)), ([1534, MLCommons, 2025](29_references.md#source-1534)). It is two systems, not a sample: H100 NVL against B200 SXM, FP8 against FP4, with different hosts, rounds and software, and no H100 SXM power run. The Lenovo Power_Result is about 8 per cent above its raw log average (9,650 W); the published value is used. On Lenovo 8x B200 submissions the model alone moves the result about 94 times: 0.064 J per token on Llama 3.1 8B, 0.101 on Llama 2 70B and 6.04 on Llama 3.1 405B (two Lenovo system types). On the Fujitsu system the Interactive limits raise Llama 2 70B from 0.296 to 0.449 J, 1.5 times ([1533, MLCommons, 2025](29_references.md#source-1533)). The eight B200 draw 10.4 kW, about 1.30 kW per accelerator (derived).

Studies that measure the accelerator alone give another kind of number. ML.ENERGY measures GPU energy in software and finds, for Qwen 3 32B on one B200 at batch 128, 0.209 J per token for conversation and 0.312 J for problem solving ([1548, Chung et al., 2026](29_references.md#source-1548)). Samsi and colleagues measured 3 to 4 J per output token for LLaMA 65B on sharded V100 and A100 GPUs in 2023, GPU only ([1549, Samsi et al., 2023](29_references.md#source-1549)). The two sit an order of magnitude apart, with model, hardware, batch and software all different. Both are university measurements under a stated method, graded E1 by one rule; both are arXiv preprints, not peer-reviewed.

Per-prompt figures at fleet scale are a third kind. Google reports a median Gemini Apps text prompt of 0.24 Wh in May 2025 on a full-stack boundary (58 per cent in active accelerators; fleet PUE 1.09), and 0.10 Wh on a narrower boundary and a sample of the most efficient sites, 2.4 times lower ([1550, Elsworth et al., 2025](29_references.md#source-1550)). It is vendor-reported (E4), a median, with no token count in the text read, so it cannot become joules per token. Inverting InferenceMAX's tokens per megawatt gives 1.1 J (H100) and 0.36 J (B200) of provisioned power per token (derived), on a TDP basis ([1537, Chen et al., 2025](29_references.md#source-1537)).

| Source | Figure | Boundary | Workload | Grade |
|---|---|---|---|---|
| MLPerf Power, Fujitsu 8x H100 NVL ([1533, MLCommons, 2025](29_references.md#source-1533)) | 0.296 J per token (Server) | AC at the wall of the system under test | Llama 2 70B, FP8 | E1, derived |
| MLPerf Power, Lenovo 8x B200 SXM ([1534, MLCommons, 2025](29_references.md#source-1534)) | 0.105 J per token (Server) | Same | Llama 2 70B, FP4 | E1, derived |
| ML.ENERGY, one B200 ([1548, Chung et al., 2026](29_references.md#source-1548)) | 0.209 J per token | GPU energy, software-measured | Qwen 3 32B, conversation, batch 128 | E1, preprint |
| Samsi et al., V100 and A100 ([1549, Samsi et al., 2023](29_references.md#source-1549)) | 3 to 4 J per output token | GPU only, nvidia-smi and DCGM | LLaMA 65B, 2023 | E1, preprint |
| InferenceMAX, inverted ([1537, Chen et al., 2025](29_references.md#source-1537)) | 1.1 J (H100), 0.36 J (B200), provisioned | TDP, scaled to utility MW | GPT-OSS 120B | E1 method; derived |
| AA-AgentPerf ([1539, Artificial Analysis, 2026](29_references.md#source-1539)) | Agents per megawatt | Accelerator die and HBM, measured under load | Coding-agent trajectories | E1 method |
| Google, full stack ([1550, Elsworth et al., 2025](29_references.md#source-1550)) | 0.24 Wh per median prompt | Accelerators, host, idle machines, overhead | Production Gemini Apps text | E4 |
| Google, narrow ([1550, Elsworth et al., 2025](29_references.md#source-1550)) | 0.10 Wh per median prompt | Active accelerators, efficient sites | Same measure, efficient sites | E4 |
| Epoch AI ([1551, You, 2025](29_references.md#source-1551)) | About 0.3 Wh per query | Assumed 1,500 W per GPU incl. server and overhead | GPT-4o, 500 output tokens assumed | E5 |

*Table 15.6: Energy figures for LLM inference, their boundaries and workloads, as read on 4 December 2026. The figures are not comparable with one another; Figure 15.1 nests the boundaries.*

**Proposition 4** is supported as stated and no further. A joule per token is a ledger entry only with its boundary, model, precision and latency limit. The audited ratio is 2.7, between two systems that differ in more than the chip, so it is not a generational factor; the other factors above (about 94 between models, 1.5 between latency categories, 2.4 between boundaries of one fleet) come from different comparisons and are not ranked against it. Only two audited power runs exist, none after v5.1, on different systems, so they show a ratio between those two systems and no trend across generations: the energy half of T0 is open in direction as well as size.

## Euro per million tokens: a derived estimate

No source in the ledger reports a cost per token that a reader can recompute. NVIDIA's H100 page cites SemiAnalysis for about USD 0.09 per million tokens on an H100 and 0.02 on a B200, "roughly 4.5x cheaper", with different software (vLLM, TensorRT-LLM), per-user rates (66, 55 tokens per second) and no stated cost basis (E4) ([1502, NVIDIA, 2026](29_references.md#source-1502)). The book derives an estimate from inputs a reader can replace: audited throughput divided into a price per accelerator-hour, every assumption marked (E5).

### Worked example: euro per million tokens on two accelerators (illustrative arithmetic)

The workload is MLPerf Llama 2 70B Server (TTFT 2,000 ms, TPOT 200 ms), output tokens only, inputs and outputs of at most 1,024 tokens, with prefill uncosted. The H100 row is the best 8x H100 SXM result of v5.0, 3,888.3 tokens per second per accelerator at FP8. The B200 row is the Lenovo v5.1 Server run, 99,203.9 over eight accelerators, 12,400.5 each at FP4, the one audited B200 run with a power measurement; it is not the best v5.1 result (12,701), and the best v5.0 result is 12,305.4. The ratio of the two rows, 3.19, is cross-round (same-round v5.0: 3.16). Prices are December 2026 list prices per accelerator-hour applied to 2025 submissions, so the hourly ratio measures a market state: AWS on-demand in Stockholm (an instance price divided by eight) ([1552, AWS, 2026](29_references.md#source-1552)), AWS Capacity Blocks ([1555, AWS, 2026](29_references.md#source-1555)) and Nebius on-demand ([1553, Nebius, 2026](29_references.md#source-1553)). Nothing in the file is a negotiated price.

```yaml
# Cost per million output tokens: assumptions (Chapter 15). Derived estimate, not a price.
# Each value is cited [source number] or marked ASSUMPTION.
workload: MLPerf Inference Llama 2 70B 99.9%, Server scenario (TTFT 2000 ms, TPOT 200 ms), closed, Available; output tokens only, inputs and outputs up to 1,024 tokens
fx_usd_per_eur: 1.0801            # ECB reference rate, 2026-12-04, confirmed on the ECB Data Portal [1554]
utilisation_base: 0.5             # ASSUMPTION: share of MLPerf Server capacity actually served, equal for both chips
utilisation_sweep: [1.0, 0.75, 0.5, 0.3, 0.1]
pue: 1.3                          # ASSUMPTION; Google reports 1.09 for its own fleet [1550]
electricity_eur_per_kwh:          # Eurostat nrg_pc_205, band IG, 2026-S1, excl. VAT [1559]
  SE: 0.0881
  DE: 0.1267
depreciation_years: 6             # Alphabet Form 10-K 2025 [1560]; Amazon 5 to 6, Meta 5.5
capex_eur_per_accelerator: null   # no purchase price in the ledger; the whole 8-GPU system / 8, the boundary of wall power; supply a quote
sweep_bases: [aws_stockholm_on_demand, nebius_on_demand]
accelerators:
  h100_sxm:
    label: H100 SXM 80GB, 8x, FP8 weights
    tokens_per_s: 3888.3          # v5.0 best 8x Server, 31,106.3 / 8 [1533]
    price_usd_per_hour:           # per accelerator-hour, list prices, USD
      aws_stockholm_on_demand: 7.3616   # p5.48xlarge 58.8928 / 8, eu-north-1 [1552]
      nebius_on_demand: 4.50            # [1553]
      aws_capacity_block: 5.9696        # p5.48xlarge 47.757 / 8 [1555]
      aws_reserved_3y_no_upfront: 3.1802  # p5.48xlarge 25.44169 / 8, 3-year standard [1552]
  b200_sxm:
    label: B200 SXM 180GB, 8x, FP4 weights
    tokens_per_s: 12400.5         # v5.1 Lenovo Server run, 99,203.9 / 8 [1534]
    wall_w_per_accelerator: 1304.3  # same run, 10,434.7 W / 8, AC at the wall [1534]
    price_usd_per_hour:
      aws_stockholm_on_demand: 17.9053  # p6-b200.48xlarge 143.24201 / 8 [1552]
      nebius_on_demand: 8.50            # [1553]
      aws_capacity_block: 14.2083       # p6-b200.48xlarge 113.666 / 8 [1555]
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


def energy_eur_per_mtok(j_per_token, country):
    """Electricity only, at the audited load: J per token at the wall x PUE x price."""
    return j_per_token * 1e6 / 3.6e6 * pue * a["electricity_eur_per_kwh"][country]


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
              f"{power_eur_per_hour(B200, c, 1.0):.4f}, {power_eur_per_hour(B200, c, 1.6):.4f}; break-even capex {breakeven_capex(B200, c):,.0f} EUR; "
              f"electricity at 0.1052 J per token {energy_eur_per_mtok(0.1052, c):.5f} EUR per Mtok")
    if a["capex_eur_per_accelerator"]:
        print("owned B200 SE:", round(owned_eur_per_mtok(B200, "SE", u0), 4))
```

*Run: `python3 charts/cost_model_15.py charts/cost_model_15.yaml`; files in `charts/`, printed output in the Appendix A material. The ECB rate of 1.0801 USD per EUR for 4 December 2026 was confirmed on the ECB Data Portal (series EXR.D.USD.EUR.SP00.A) ([1554, ECB, 2026](29_references.md#source-1554)); every euro figure scales inversely with it and no ratio changes.*

Table 15.7 gives the sweep over utilisation, the variable the model is most sensitive to.

| Utilisation | H100, AWS list | B200, AWS list | H100, Nebius list | B200, Nebius list |
|---|---|---|---|---|
| 100% | 0.487 | 0.371 | 0.298 | 0.176 |
| 75% | 0.649 | 0.495 | 0.397 | 0.235 |
| 50% | 0.974 | 0.743 | 0.595 | 0.353 |
| 30% | 1.623 | 1.238 | 0.992 | 0.588 |
| 10% | 4.869 | 3.713 | 2.976 | 1.763 |

*Table 15.7: Derived cost in EUR per million output tokens (E5) by utilisation, at list prices of 4 December 2026, for the two accelerators and two list-price bases, MLPerf Llama 2 70B Server throughput, short context. Utilisation is the share of the audited Server rate actually served, not model FLOPs utilisation.*

![Derived cost per million output tokens against utilisation for the H100 on three price bases and the B200 on two](images/chart_cost_per_mtok_utilisation.png)

*Figure 15.3: Derived cost per million output tokens against utilisation (a model output, E5). What is compared: an 8x H100 SXM at FP8 and an 8x B200 SXM at FP4 on MLPerf Llama 2 70B Server throughput at AWS Stockholm on-demand, Nebius on-demand and, for the H100, the AWS three-year reserved rate. What differs: precision, hourly price and price basis; the H100 reserved line lies below the B200 AWS line throughout. Source: MLCommons v5.0 and v5.1 results, AWS and Nebius price lists, ECB reference rate of 4 December 2026; arithmetic of the book, charts/cost_model_15.py.*

Five results follow, each with its limit.

**Utilisation sets the cost most.** Cost is inversely proportional to utilisation: the B200 at AWS list costs EUR 0.37 at full load and EUR 3.71 at 10 per cent.

**Within one channel the generation lowered the price per token by less than it raised throughput; across channels the sign is not stable.** The B200 serves 3.19 times the tokens of the H100 per accelerator-hour, but its hourly price is 2.43 times the H100's at AWS on-demand and 1.89 times at Nebius, so the derived cost falls by 24 per cent at AWS list (0.743 against 0.974 at 50 per cent) and 41 per cent at Nebius (0.353 against 0.595). Table 15.8 pairs every H100 channel in the file with every B200 channel. The H100 hour is USD 7.36 on demand in Stockholm, 6.88 in N. Virginia, 5.97 as a Capacity Block, 4.50 at Nebius and 3.18 on a three-year standard Reserved Instance, with 3.19 on Silicon Data's neocloud index on 4 December 2026 ([1555, AWS, 2026](29_references.md#source-1555)), ([1552, AWS, 2026](29_references.md#source-1552)), ([1553, Nebius, 2026](29_references.md#source-1553)), ([1556, Silicon Data, 2026](29_references.md#source-1556)); SemiAnalysis's composite GPU index stood between USD 2.79 and 2.90 from July 2025 to March 2026, while its one-year contract survey rose almost 40 per cent (E5) ([1557, SemiAnalysis, 2026](29_references.md#source-1557)), ([1558, SemiAnalysis, 2026](29_references.md#source-1558)). The 24 to 41 per cent compares a mature H100 price with a newer B200 price in December 2026: a market state, not the effect of the generation on cost.

| H100 channel, USD per accelerator-hour | B200 AWS on-demand (17.91) | B200 Nebius (8.50) | B200 Capacity Block (14.21) |
|---|---|---|---|
| AWS on-demand (7.36) | -24% | -64% | -39% |
| Nebius (4.50) | +25% | -41% | -1% |
| AWS Capacity Block (5.97) | -6% | -55% | -25% |
| AWS 3-year reserved (3.18) | +77% | -16% | +40% |

*Table 15.8: Change in derived cost per million output tokens from the H100 to the B200 at equal utilisation (50 per cent), for each pairing of list-price channels, list prices of 4 December 2026 (E5). Pairings across providers and commitments are not like with like; the table shows that the sign depends on the pairing.*

| Input varied | Range tried | Effect on the derived figures (E5) |
|---|---|---|
| Utilisation of the B200 relative to the H100 | 1.0, 0.8, 0.6 | B200 against H100 at AWS and Nebius list: -24% and -41%; -5% and -26%; +27% and -1%. The AWS step vanishes at a relative utilisation of 0.76, the Nebius step at 0.59 |
| Rate of exchange | Plus or minus 5% | Every euro figure moves by about 5% in the opposite direction; no ratio changes |
| PUE | 1.0, 1.3, 1.6 | Electricity EUR 0.115, 0.149, 0.184 per accelerator-hour (Sweden); no effect on rented cost |
| System capex per accelerator | Not in the ledger | Capital equals electricity at EUR 7,851 (Sweden) and 11,292 (Germany, provisional price) per accelerator |
| Context length | Short only | Not tested; prefill is outside the model. A larger model (Llama 3.1 405B, Offline, v5.0) gives a throughput ratio of 3.5, not 3.19 |

*Table 15.9: Sensitivity of the derived figures to the assumptions that Table 15.7 does not vary, from `charts/cost_model_15.py`, list prices of 4 December 2026.*

**Electricity is small in the renter's price; the chapter does not show it is small in an owner's cost.** A B200 accelerator draws 1.30 kW at the wall. At a PUE of 1.3 (assumed) and the Swedish large-consumer price of EUR 0.0881 per kWh (Eurostat, band IG, first half of 2026, excluding VAT), electricity costs EUR 0.149 per accelerator-hour, 0.9 per cent of the AWS list price and 1.9 per cent of the Nebius list price; at the German price of EUR 0.1267, which Eurostat flags as provisional for 2026-S1, it is EUR 0.215, 1.3 and 2.7 per cent. Per million tokens at the audited load it is EUR 0.0033 in Sweden and 0.0048 in Germany ([1559, Eurostat, 2026](29_references.md#source-1559)). These are shares of a renter's price, which carries the provider's capital and margin, not shares of cost. The Stockholm B200 instance list price is 26 per cent above N. Virginia, the H100 instance 7 per cent ([1552, AWS, 2026](29_references.md#source-1552)).

**The owner's case needs a price the ledger does not hold.** An owner replaces the hourly price with straight-line capital over a depreciation life plus electricity. Alphabet depreciates servers and network equipment over six years ([1560, Alphabet Inc, 2026](29_references.md#source-1560)), Microsoft over two to six ([1561, Microsoft, 2026](29_references.md#source-1561)), Amazon over five to six ([1562, Amazon, 2026](29_references.md#source-1562)), and Meta over 5.5 years for most ([1563, Meta, 2026](29_references.md#source-1563)); these are accounting lives, and six years spans two product generations in Table 15.2. The ledger holds no purchase price, so the chapter gives no owner's euro per million tokens. The model's power is the whole 8-GPU system at the wall, so capex must be the system price per accelerator on that boundary, without network, building or financing (Chapter 21). The price-free result is the break-even in Table 15.9: above about EUR 7,900 per accelerator capital exceeds electricity at the Swedish price, and above about EUR 11,300 at the provisional German price. This is a condition, not a finding: the ledger holds no sourced system price. The model also charges electricity at full wall draw whatever the utilisation; idle draw is not zero.

**A test of the disconfirmer of T2.** T2 fails if peak figures or list prices predict token cost as well as the ledger. For the one pair, peak dense FP8 per euro of list price predicts a B200-to-H100 cost ratio of 1.07 at AWS and 0.83 at Nebius, and peak FP4 per euro 0.53 and 0.42, against 0.76 and 0.59 from audited throughput (Table 15.2, same prices). The peaks err by about plus 40 or minus 30 per cent, with the sign set by which precision is chosen, and the audited ratio lies between them. The limits are one pair, FP4 against FP8, and a derived cost (E5). The test cannot fail in the direction tested, since the cost ratio is itself derived from audited throughput; it shows only that peak ratios do not reproduce measured throughput.

**Proposition 5** is supported. On rented capacity the derived cost of a million tokens in December 2026 is set by the hourly price and by utilisation; electricity is 0.9 to 2.7 per cent of the list price in the cases computed. Within one channel the derived price was lower by 24 to 41 per cent with the B200 while throughput rose 3.19 times; this is one vendor's pair, with no AMD or TPU channel; across channel pairs the change runs from minus 64 to plus 77 per cent.

## Hosted prices per token: a separate series

A public price per million tokens is what a provider charges, not what a token costs to produce. It is E3 as a list price and is not corrected for capability, tokenizer, caching, discounts, rate limits or reasoning tokens. Figure 15.4 plots list prices per million output tokens of named models at verified announcement dates.

![List price per million output tokens of named hosted models by announcement date, three providers](images/chart_hosted_model_output_price.png)

*Figure 15.4: List price per million output tokens, USD, of named hosted models by announcement date (E3; price is not cost). What is compared: provider list prices at announcement or at the date of a stated price change. What differs: model capability, context tier, tokenizer, billing of reasoning tokens and provider. The open diamond is Opus 5.5 priced per the same text as Opus 4.5, 20 USD times about 1.3 for the tokenizer change, an approximate adjustment (E5): in tokens the price fell from 25 to 20, per text it rose to about 26. Two points are derived from stated percentage changes (GPT-4o in May 2024; Gemini 1.5 Flash before the cut) and are not marked as derived on the chart. Source: provider announcement and pricing pages read 2026-12-04; USD, not converted.*

The flagship points are not monotone. OpenAI listed GPT-4 at USD 30 input and 60 output per million tokens on 14 March 2023 ([1564, OpenAI, 2023](29_references.md#source-1564)), GPT-4 Turbo at 10 and 30 ([1565, OpenAI, 2023](29_references.md#source-1565)), GPT-4o at a derived 5 and 15 in May 2024 and 2.50 and 10 from August ([1566, OpenAI, 2024](29_references.md#source-1566)), GPT-5 at 1.25 and 10 in August 2025 ([1567, OpenAI, 2025](29_references.md#source-1567)) and GPT-5.5 at 5 and 30 in April 2026 ([1568, OpenAI, 2026](29_references.md#source-1568)). Anthropic's Opus tier listed 15 and 75 for Claude 3 Opus in March 2024 ([1569, Anthropic, 2024](29_references.md#source-1569)), 5 and 25 for Opus 4.5 ([1570, Anthropic, 2025](29_references.md#source-1570)) and 4 and 20 for Opus 5.5 in September 2026 ([1571, Anthropic, 2026](29_references.md#source-1571)). The cheapest tier fell by an order of magnitude, to Gemini 1.5 Flash at 0.075 and 0.30 in August 2024 from a derived 0.34 and 1.03 ([1573, Google, 2024](29_references.md#source-1573)), GPT-4o mini at 0.15 and 0.60 ([1574, OpenAI, 2024](29_references.md#source-1574)) and GPT-5 nano at 0.05 and 0.40 ([1567, OpenAI, 2025](29_references.md#source-1567)). Prices also rose: Gemini 2.5 Flash raised input from 0.15 to 0.30 and cut output from 3.50 to 2.50 at general availability on 17 June 2025 ([1575, Google, 2025](29_references.md#source-1575)), and Google's page lists Gemini 3.6 Flash doubling on 1 January 2027, a decided change and so *expected* ([1576, Google, 2026](29_references.md#source-1576)).

Two properties of the unit break the series further. Anthropic states that its models from version 4.7 use a tokenizer that produces about 30 per cent more tokens for the same text, so an equal price per token is a higher price for the same text ([1572, Anthropic, 2026](29_references.md#source-1572)). Reasoning tokens are billed as output tokens at OpenAI and Anthropic, and Google's output prices include thinking tokens ([1577, OpenAI, 2026](29_references.md#source-1577)), ([1578, Anthropic, 2026](29_references.md#source-1578)), ([1576, Google, 2026](29_references.md#source-1576)). Artificial Analysis, as reported by a secondary source, found that seven benchmarks on o1 generated over 44 million tokens at USD 2,767, against about 5.5 million at USD 109 on GPT-4o (E5) ([1579, DeepLearning.AI, 2025](29_references.md#source-1579)).

The fitted declines in the literature measure a different object. Table 15.10 sets them beside the audited hardware rate.

| Source | What is fitted | Rate | Grade | Limit |
|---|---|---|---|---|
| a16z, November 2024 ([1580, Appenzeller, 2024](29_references.md#source-1580)) | Cost of an LLM of equivalent performance (MMLU 42, GPT-3 to Llama 3.2 3B) | 10 times a year | E5 | MMLU only; frontier did not follow the curve |
| Epoch AI, March 2025 ([1581, Cottier et al., 2025](29_references.md#source-1581)) | Price to reach GPT-4's performance on GPQA Diamond; range over thresholds | 40 times a year; 9 to 900 times | E5 | Cheapest listed model at the threshold, not a fixed model |
| Epoch AI, September 2026 ([1582, Epoch AI, 2026](29_references.md#source-1582)) | Cost of a given level of performance | 47 per cent a quarter, 13 times a year | E5 | Five benchmarks; the authors call the data incomplete and noisy |
| Gundlach et al. ([1583, Gundlach et al., 2025](29_references.md#source-1583)) | Price of fixed performance; algorithmic efficiency; price of running the most advanced models | 5 to 10 times a year; about 3 times a year; rose 3 to 18 times a year | E5, preprint | Abstract only read |
| Not a price or a trend: MLPerf Server throughput per accelerator, H100 v4.0 to B200 v5.0 and v6.0 | Tokens per second at fixed model | 4.6 times in about one year (v5.0); 2.2 times a year over 2.0 years (v6.0) | E1 derived | One product step, rate set by the endpoint; one model; includes the FP8 to FP4 step and an unstated v4.0 precision |

*Table 15.10: Fitted rates of decline (E5) and, in the last row, the audited hardware throughput step, which is neither a price nor a trend. The first three rows carry the month of the source, read 2026-12-04. They fit different quantities and are not merged.*

**Proposition 6** is supported as an indicative comparison, for the fits of about 10 to 40 times a year. The audited H100 to B200 step at a fixed model is 4.6 to 4.8 times and includes a one-off precision change; annualised, 2.2 to 4.6 times a year by endpoint, it has no inferential weight, since one step has no rate. That is below 10 to 40 times a year, so the hardware step cannot by itself account for those fits; against Gundlach's 5 to 10 it does not separate them, and no conclusion is drawn. Cost per token across the same step fell by less than throughput did (Table 15.8). The sources do not say how the declines divide between model efficiency, serving software, competition and pricing below cost. The list price of the flagship tier did not fall steadily.

## The rebound: tokens and electricity

When unit cost falls, total use can rise by more than the saving, so that total energy rises while energy per unit falls. *AI Environment*, Chapter 10 treats this rebound; this chapter supplies only the hardware-side figures and does not use that chapter as evidence ([14, Nordqvist, 2026](29_references.md#source-14)). The claim in T0 is that total demand has so far grown faster than unit cost fell. Two kinds of evidence bear on it and must not be merged.

Table 15.11 gives the token statements: all vendor-reported (E4), unaudited, lower bounds where the source says "over", with different scopes.

| Entity | Statement | Date | Scope as worded in that source |
|---|---|---|---|
| Google | 9.7 trillion tokens a month ([1584, Pichai, 2025](29_references.md#source-1584)) | About May 2024 | "across our products and APIs" (I/O 2025); "across our surfaces" (I/O 2026, ([1587, Pichai, 2026](29_references.md#source-1587))) |
| Google | Over 480 trillion a month ([1584, Pichai, 2025](29_references.md#source-1584)) | 20 May 2025 | No scope phrase at I/O 2025; "across our surfaces" in the Q2 2025 post ([1585, Pichai, 2025](29_references.md#source-1585)) |
| Google | Over 980 trillion a month ([1585, Pichai, 2025](29_references.md#source-1585)) | 23 July 2025 | "monthly tokens"; no scope phrase |
| Google | Over 1.3 quadrillion a month ([1586, Pichai, 2025](29_references.md#source-1586)) | 29 October 2025 | "monthly tokens"; no scope phrase |
| Google | Over 3.2 quadrillion a month ([1587, Pichai, 2026](29_references.md#source-1587)) | 19 May 2026 | No scope phrase |
| Google, direct API use | 7 billion tokens a minute ([1586, Pichai, 2025](29_references.md#source-1586)); about 19 billion ([1587, Pichai, 2026](29_references.md#source-1587)); nearly 32 billion ([1588, Pichai, 2026](29_references.md#source-1588)) | October 2025; May 2026; 28 October 2026 | First-party models by customers; "model APIs" |
| Microsoft | Over 500 trillion in fiscal 2025, Foundry APIs only ([1589, Microsoft, 2025](29_references.md#source-1589)) | 30 July 2025 | Annual total, deliberately narrow |
| OpenAI | 6 billion tokens a minute on the API platform ([1590, OpenAI, 2025](29_references.md#source-1590)) | About October 2025 | Excludes ChatGPT |
| OpenRouter | Over 100 trillion tokens analysed ([1591, Aubakirova et al., 2026](29_references.md#source-1591)) | Window to November 2025 | One routing platform |

*Table 15.11: Vendor-reported token volumes (E4) with the scope wording of each statement as worded in the source cited.*

Google's monthly figure rose from 9.7 trillion to over 3.2 quadrillion in two years, about 330 times (derived, E5), and about seven times in the twelve months to May 2026 on the vendor's account. The scope phrase on the 9.7 trillion changed between I/O 2025 and I/O 2026 without a statement on the definition, and the October 2025 statement of "more than 20x growth in a year" does not match its other figures, since the base is not stated ([1586, Pichai, 2025](29_references.md#source-1586)), ([1587, Pichai, 2026](29_references.md#source-1587)).

![Left: Google's reported tokens per month. Right: modelled data-centre electricity, observed estimates and 2030 scenarios](images/chart_rebound_tokens_electricity.png)

*Figure 15.5: Left, Google's reported tokens per month (vendor-reported, lower bounds, logarithmic axis), unconnected because the scope wording differs; each point carries its source's wording, the 480 trillion point as of I/O 2025. Right, data-centre electricity (model estimates, linear axis), estimates filled and 2030 scenarios (central cases: IEA Base Case, LBNL Reference Case) open, annual totals placed at mid-year; LBNL 2018 and 2023 are from the 2024 report and 2024 from the 2025 update, which revises earlier years slightly down. The panels must not be read against each other. Source: Google I/O and earnings remarks 2025 and 2026; IEA, Energy and AI (2025); LBNL data-centre reports (2024, 2026); read 2026-12-04.*

The energy side is E2 and modelled. The IEA estimates that data centres used about 415 TWh in 2024, 1.5 per cent of world electricity, with Europe (IEA's regional sense, not the EU-27) about 70 TWh and accelerated servers 15 per cent of demand ([1592, IEA, 2025](29_references.md#source-1592)). An IEA presentation of 11 June 2026 gives 2025 growth as +17 per cent in a chart label and "almost 20 per cent" in the caption, and says its central outlook to 2030 "remains close" to the 2025 report ([1593, IEA, 2026](29_references.md#source-1593)). For the United States, LBNL's models give 76 TWh in 2018, 176 in 2023 and, in the 2025 update, 192 TWh in 2024, 4.7 per cent of US electricity ([1594, Shehabi et al., 2024](29_references.md#source-1594)), ([1595, Smith et al., 2026](29_references.md#source-1595)). All are model estimates, not meter readings, and no measured EU-27 total was found.

The projections are scenarios and labelled so. The IEA Base Case, *expected* as the agency's central case from a stated model, has data-centre electricity more than doubling to about 945 TWh by 2030, just under 3 per cent of world electricity; its Lift-Off, High Efficiency and Headwinds cases give over 1,260, about 800 and about 670 TWh, bounds whose realisation is *speculation* ([1592, IEA, 2025](29_references.md#source-1592)). LBNL's US Reference Case is 649 TWh in 2030 (range 521 to 843), above the IEA's US figure of about 430 TWh on LBNL's reading ([1595, Smith et al., 2026](29_references.md#source-1595)).

The two kinds of evidence show that both grew and no more. Reported tokens of the entities in Table 15.11 rose, Google's about seven times in the year to May 2026, while the IEA's estimate of global data-centre electricity rose 17 to almost 20 per cent in 2025. The series share no entity, scope or window: no source read gives the electricity of the reporting entities or their share of global load, so their own electricity could have risen by any factor, and a ratio of their tokens to global electricity bounds nothing. No source read allows a trend in the energy of a token to be inferred; the direction is open, and an entity's own reported electricity for the same period would settle it for that entity. The only measured energy per token are two audited runs on different systems (Proposition 4). Tokens are also not useful work, since tokens per task rose with reasoning and agents. No source read documents a fall in total demand after a fall in unit cost, which would weaken T0; this is a bounded reading, not a proof.

**Proposition 7** is supported for the growth of both series and open for the energy of a token. Reported tokens and modelled data-centre electricity have grown; the cost of a token fell for one vendor's pair within one price channel (Proposition 5), but no source read shows the energy of a token falling. The elasticity is not measured, no source links the two series causally, and the token series cannot be audited.

## The counter-position: unit-cost declines are misjudged, and the cost-first unit is not the only one

The strongest form of the first objection has two halves. The first says the declines are overstated as hardware progress: a decline in "the price of a capability" compares the cheapest model that clears a threshold at two dates, so a smaller or distilled model replaces a larger one. Epoch states that its series follows the cheapest model on the frontier, not a fixed one, and calls its data "incomplete and noisy" ([1582, Epoch AI, 2026](29_references.md#source-1582)). Ho and colleagues find that the compute needed for a set language-model performance halved about every eight months over 2012 to 2023, but they study pre-training and not serving ([1596, Ho et al., 2024](29_references.md#source-1596)). The second half says that per task the picture reverses: reasoning models multiply the tokens per task (o1 used eight times the tokens of GPT-4o on one suite), and Gundlach and colleagues report that the price of running the most advanced models rose 3 to 18 times a year while the price of fixed performance fell ([1579, DeepLearning.AI, 2025](29_references.md#source-1579)), ([1583, Gundlach et al., 2025](29_references.md#source-1583)). Anthropic's account of a new model is a per-task figure, about 40 per cent lower cost on typical workloads, while the per-token price fell 20 per cent (E4) ([1571, Anthropic, 2026](29_references.md#source-1571)). Each half is right about a different unit: the hardware-attributable change is measured at a fixed model and accuracy target, and for the buyer's bill the unit is the task.

The second objection comes from the operator of a facility whose grid connection is the limit. For that operator the binding unit is tokens per provisioned megawatt, the vendors' own unit (Table 15.5), and "electricity is a few per cent of the price" says nothing about it, since an unconnected megawatt cannot be bought at any price. This is right, and the ledger answers it with the boundary, not the price. At the audited wall boundary the Lenovo B200 system gives about 9.5 million tokens per second per megawatt of wall power (1 MW divided by 0.105 J per token) and the Fujitsu H100 NVL system about 3.4 million, before PUE (derived, Llama 2 70B), a ratio of 2.8 that is the joule ratio inverted. The vendors' megawatt figures rest on TDP and other models and cannot be set beside these. For a power-limited site the unit that counts is tokens per megawatt of the system chosen, as the 2.8 between these two systems shows (not a generational trend), not the 24 to 41 per cent of the price.

## What cannot be compared

Table 15.12 lists the pairs that readers most often set side by side and what differs. The verdict is the book's.

| Pair | What differs | Verdict |
|---|---|---|
| B200 against H100 in MLPerf | FP4 against FP8 weights, software, same accuracy target | A system result; not a silicon ratio |
| Offline, Server and Interactive | Latency limits; Interactive is 0.45 to 0.70 of Offline for four products | Not interchangeable |
| 8-accelerator node, 72-accelerator rack, 512 accelerators | System scale; per-accelerator is derived | Not comparable per accelerator without saying so |
| Rounds v4.0 to v6.0, and v6.1 | Compatibility table has no v6.1 column; harness options changed | Across rounds compatible v4.0 to v6.0 only |
| Joules at the wall, per accelerator, per fleet prompt | Boundary, workload, unit | Not comparable |
| Tokens per MW of InferenceMAX and of Artificial Analysis | TDP against measured power; output tokens against input plus output with cache hits | Not comparable ([1597, Artificial Analysis, 2026](29_references.md#source-1597)) |
| Vendor ratios of 10 to 50 times | Baseline, precision, latency, scale, projection | Not comparable even among themselves |
| List price per token across vendors and years | Tokenizer, reasoning tokens, context tier, capability | Not a price of the same work |
| Derived euro per million tokens and a vendor's dollars per million | Cost basis, model, price basis | Not comparable |
| Token counts of different vendors | Scope: surfaces, API, platform; lower bounds | Not additive |

*Table 15.12: Comparisons the evidence does not support.*

### Practical guide: reading a token claim

*Purpose:* decide whether a claimed gain per token can enter a ledger. *Roles:* the architect, procurement and the platform owner.

1. Name the model and the accuracy or quality target. A claim with no model is not a ledger entry.
2. Name the precision of each side. FP4 against FP8 is a system result, not a chip ratio.
3. Name the scenario and the latency limits (TTFT, TPOT), and the batch where it is stated.
4. Name the scale of each side: one node, a rack, several hundred accelerators.
5. Name the baseline product, the software version and the date. A software gain on the same chip is a different claim from a hardware gain.
6. Name the boundary of any energy figure and the basis of any cost figure (price, owned cost, TDP).
7. Check the status: audited, vendor-reported, projected, preview or available.

*Definition of done:* each of the seven fields is filled in, or the claim is recorded as unusable with the missing field named.

## Europe: what the reporting rule asks for

The AI Act's duty on providers of general-purpose AI models to keep technical documentation (Article 53(1), point (a)) points to Annex XI, whose Section 1, point 2(e) lists "known or estimated energy consumption of the model" and adds that where it is unknown it "may be based on information about computational resources used" (Regulation (EU) 2024/1689, consolidated version of 27 July 2026) ([1598, European Union, 2024](29_references.md#source-1598)). The text names the energy of the model, not inference, a token or a boundary, so a provider's figure is only as comparable as its stated boundary, and a deployer should ask for boundary, precision and workload in the terms of Table 15.6. This is an organisational reading and not legal advice; Chapter 22 treats the reporting instruments.

## Consequences for the ledger and for the two organisations

### Conclusions for the token ledger

The ledger of Chapter 2 needs six additions to carry the evidence of this chapter, and these are the book's own conclusions. A throughput line carries the software version, the system scale and the date, because it is a time series. A precision field sits beside every ratio between generations. Every joule carries its boundary from Figure 15.1. Every euro per million tokens carries the utilisation, the price channel and the workload (short or long context). A tokens-per-task line sits beside the euro per million tokens for reasoning and agentic work. And a site limited by its grid connection records tokens per second per provisioned megawatt at a stated boundary, which is the joule entry inverted.

### Across the usage modes

The table gives the book's reading of which ledger terms govern each usage mode.

| Usage mode | Dominant ledger terms | Workload and evidence in this chapter |
|---|---|---|
| **Mode 0 Ambient AI** | Joules per event; small models | Short, frequent calls. The only audited small-model figure, 0.064 J per token for Llama 3.1 8B, is at the wall of an 8-GPU data-centre system, a boundary an ambient device does not have; no on-device figure is held |
| **Mode 1 Conversational assistants** | Tokens per second per user at a stated TTFT and TPOT; cost at utilisation | Conversational (2,000 ms, 200 ms) and Interactive (450 ms, 40 ms) limits; Interactive is 0.45 to 0.70 of Offline for four products |
| **Mode 2 Embedded workplace assistants** | Prefill cost on long inputs; cache hits | 8,192-token inputs in the summarisation workload of InferenceMAX ([1537, Chen et al., 2025](29_references.md#source-1537)); input tokens are billed separately |
| **Mode 3 Agentic work tools** | Tokens per task; context length | AA-AgentPerf mean input about 27,000 tokens; reasoning billed as output |
| **Mode 4 Built AI applications** | Utilisation the organisation can control | Cost per million tokens varies tenfold between 100 and 10 per cent utilisation |
| **Mode 5 Autonomous production agents** | Total tokens and energy; budget per task | The rebound (Table 15.11); tokens per task rise with reasoning |

*Table 15.13: Ledger terms by usage mode (the book's reading; the figures are cited above).*

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`, with no new fact about either organisation.* Nordvik Region has no data centre of its own, runs on a shared-services platform and a public cloud contract, has modest mixed demand and a data-residency constraint on health and social-care records. For it the swing variable is utilisation (Table 15.7 and Figure 15.3): a modest demand on dedicated capacity sits at the left of the curve, and pooling demand on the regional platform or buying tokens by the million are the two ways to move right.

```yaml
# Illustrative. TKL-NR-1501: token ledger target, Nordvik Region citizen-facing assistant.
id: TKL-NR-1501
workload: [W2 Prefill, W3 Decode]
usage_mode: Mode 1 Conversational assistants
residency: EU region of the public cloud contract
model: record the model and its accuracy target
weights_precision: record FP8 or FP4 as offered
latency: {ttft_ms_max: 2000, tpot_ms_max: 200}   # MLPerf conversational limits as reference
utilisation_assumed: 0.3                         # illustrative
context_tokens_assumed: record input and output tokens   # the 1.5 ceiling is for short context, output tokens only; prefill is uncosted
cost_basis: list price per accelerator-hour in the contract region
eur_per_mtok_ceiling: 1.5                        # illustrative; the model gives 1.24 at 0.3 for B200 at AWS list
tokens_per_task: record per assistant task
```

Hansa Mutual runs a fixed-size inference estate in colocation in Germany for regulated workloads, and commercial cloud inside the Union for claims and underwriting agents. For the estate the owner's case applies: capital, life and utilisation set the cost. Capital cost exceeds electricity at the provisional German price for any system price above about EUR 11,300 per accelerator (Table 15.9), a condition the estate can check against its own quote; this chapter holds no sourced system price. The constraint is cost per claim handled, which makes tokens per task the line that matters.

```yaml
# Illustrative. TKL-HM-1501: token ledger target, Hansa Mutual colocation inference estate.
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

The numeric record of the token ledger is narrower than the claims made about it. On one audited benchmark at a fixed accuracy target a B200 gives about 3.2 times the tokens per accelerator of an H100 in the same round, with FP4 weights against FP8 inside the ratio. Software moved the H100 by up to 40 to 45 per cent, with a precision change not excluded, and later chips by a few per cent. No source splits the gain into silicon, memory, precision, interconnect, software and batching, and the vendor ratios of 10 to 50 times cannot be set beside one another or beside the audited ratio. A joule per token is an entry only with its boundary and workload.

Derived euro per million tokens on rented capacity is set by the price of an accelerator-hour and by utilisation. Within one channel the derived price was lower by 24 to 41 per cent with the B200, because the hourly price rose with the throughput; across channel pairs the change runs from minus 64 to plus 77 per cent, so the figure is a December 2026 market state, not an effect of the generation. For T2, the claim that the token ledger and not the peak figure or list price is the unit, the chapter finds it not refuted by the one pair tested: for FP4 against FP8, peak figures per euro misstate the derived cost ratio by about plus 40 or minus 30 per cent, and a list price per token is not evidence of cost. The test cannot fail in the direction tested, and the evidence is E1 for throughput and E5 for the cost model. For T0 the unit-cost part holds for NVIDIA's H100 to B200 step within one price channel and is open in magnitude and across channels; the energy part is open, since two audited systems that differ in more than the chip show no generational trend and no source gives the electricity of the entities that report tokens. Constant quality is shown for one task, cost depends on prices that moved, and demand growth rests on vendor-reported tokens and modelled electricity, with no causal link and no audit. The movement of the binding constraint is not tested here.

Two limits carry forward. The audited series may end, since MLPerf Endpoints will replace Inference in data centres (*expected*), and it covers one model with short contexts, so the record needs successor benchmarks and a tokens-per-task line. Every euro here is the book's derived estimate, not a price or a cost reported by any source. Chapter 16 turns from the token to the rack that produces it, with the power and cooling of the generation measured here; Chapter 21 develops the cost model with the items this one omits.

## Sources

1. **MLCommons (2026).** *MLPerf Results Messaging Guidelines (MLPerf_Results_Messaging_Guidelines.adoc), policies repository, master branch.* MLCommons, GitHub. ([1501, MLCommons, 2026](29_references.md#source-1501))
2. **NVIDIA (2026).** *H100 GPU (product page and specifications).* NVIDIA Corporation. ([1502, NVIDIA, 2026](29_references.md#source-1502))
3. **NVIDIA (2022).** *NVIDIA Hopper in Full Production (press release, 20 September 2022).* NVIDIA Corporation. ([1503, NVIDIA, 2022](29_references.md#source-1503))
4. **NVIDIA (2026).** *H200 GPU (product page and specifications).* NVIDIA Corporation. ([1504, NVIDIA, 2026](29_references.md#source-1504))
5. **NVIDIA (2023).** *NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform (press release, 13 November 2023).* NVIDIA Corporation. ([1505, NVIDIA, 2023](29_references.md#source-1505))
6. **NVIDIA (2024).** *NVIDIA Announces Financial Results for Second Quarter Fiscal 2025 (press release, August 2024).* NVIDIA Corporation. ([1506, NVIDIA, 2024](29_references.md#source-1506))
7. **NVIDIA (2026).** *NVIDIA HGX Platform (HGX B200 and HGX B300 specifications).* NVIDIA Corporation. ([1507, NVIDIA, 2026](29_references.md#source-1507))
8. **NVIDIA (2026).** *DGX B200: The Foundation for Your AI Factory (product page).* NVIDIA Corporation. ([1508, NVIDIA, 2026](29_references.md#source-1508))
9. **NVIDIA (2025).** *NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025 (press release, February 2025).* NVIDIA Corporation. ([1509, NVIDIA, 2025](29_references.md#source-1509))
10. **NVIDIA (2026).** *GB200 NVL72 (product page and specifications).* NVIDIA Corporation. ([1510, NVIDIA, 2026](29_references.md#source-1510))
11. **NVIDIA (2026).** *Hardware, NVIDIA DGX GB Rack Scale Systems User Guide.* NVIDIA Corporation. ([1511, NVIDIA, 2026](29_references.md#source-1511))
12. **NVIDIA (2026).** *NVIDIA GB300 NVL72 (product page and specifications).* NVIDIA Corporation. ([1512, NVIDIA, 2026](29_references.md#source-1512))
13. **NVIDIA (2025).** *NVIDIA Announces Financial Results for Second Quarter Fiscal 2026 (press release, August 2025).* NVIDIA Corporation. ([1513, NVIDIA, 2025](29_references.md#source-1513))
14. **Advanced Micro Devices (2025).** *AMD Instinct MI300X Accelerator (data sheet).* Advanced Micro Devices, Inc. ([1514, Advanced Micro Devices, 2025](29_references.md#source-1514))
15. **Advanced Micro Devices (2023).** *AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD Instinct MI300 Series (press release, 6 December 2023).* Advanced Micro Devices, Inc. ([1515, Advanced Micro Devices, 2023](29_references.md#source-1515))
16. **Advanced Micro Devices (2025).** *AMD Instinct MI325X Accelerator (data sheet).* Advanced Micro Devices, Inc. ([1516, Advanced Micro Devices, 2025](29_references.md#source-1516))
17. **Advanced Micro Devices (2024).** *AMD Delivers Leadership AI Performance with AMD Instinct MI325X Accelerators (press release, 10 October 2024).* Advanced Micro Devices, Inc. ([1517, Advanced Micro Devices, 2024](29_references.md#source-1517))
18. **Advanced Micro Devices (2026).** *AMD Instinct MI355X GPU (datasheet).* Advanced Micro Devices, Inc. ([1518, Advanced Micro Devices, 2026](29_references.md#source-1518))
19. **Advanced Micro Devices (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025 (press release, 12 June 2025).* Advanced Micro Devices, Inc. ([1519, Advanced Micro Devices, 2025](29_references.md#source-1519))
20. **Google Cloud (2026).** *TPU7x (Ironwood), Cloud TPU documentation.* Google LLC. ([1520, Google Cloud, 2026](29_references.md#source-1520))
21. **Google Cloud (2026).** *Cloud TPU release notes.* Google LLC. ([1521, Google Cloud, 2026](29_references.md#source-1521))
22. **Google (2025).** *Ironwood: The first Google TPU for the age of inference (blog post, 9 April 2025).* Google LLC. ([1522, Google, 2025](29_references.md#source-1522))
23. **NVIDIA (2026).** *Rack-Scale Agentic AI Supercomputer, NVIDIA Vera Rubin NVL72 (product page).* NVIDIA Corporation. ([1523, NVIDIA, 2026](29_references.md#source-1523))
24. **Hobbhahn, M., Heim, L. and Aydos, G. (2023).** *Trends in machine learning hardware.* Epoch AI. ([1524, Hobbhahn et al., 2023](29_references.md#source-1524))
25. **MLCommons (2023).** *MLPerf Results Highlight Growing Importance of Generative AI and Storage.* MLCommons, 11 September 2023. ([1525, MLCommons, 2023](29_references.md#source-1525))
26. **MLCommons (2024).** *Llama 2 70B: An MLPerf Inference Benchmark for Large Language Models.* MLCommons, 27 March 2024. ([1526, MLCommons, 2024](29_references.md#source-1526))
27. **MLCommons (2026).** *MLPerf Inference rules (inference_rules.adoc), inference_policies repository, master branch.* MLCommons, GitHub. ([1527, MLCommons, 2026](29_references.md#source-1527))
28. **MLCommons (2026).** *MLPerf Compatibility Table (MLPerf_Compatibility_Table.adoc), policies repository, master branch.* MLCommons, GitHub. ([1528, MLCommons, 2026](29_references.md#source-1528))
29. **MLCommons (2026).** *MLCommons Releases New MLPerf Inference v6.0 Benchmark Results.* MLCommons, 1 April 2026. ([1529, MLCommons, 2026](29_references.md#source-1529))
30. **MLCommons (2026).** *MLCommons Sets Participation Record with New MLPerf Inference v6.1 Benchmark Results.* MLCommons, 16 September 2026. ([1530, MLCommons, 2026](29_references.md#source-1530))
31. **MLCommons (2024).** *MLPerf Inference v4.0 results repository (inference_results_v4.0), closed and open divisions.* MLCommons, GitHub. ([1531, MLCommons, 2024](29_references.md#source-1531))
32. **MLCommons (2024).** *MLPerf Inference v4.1 results repository (inference_results_v4.1), closed and open divisions.* MLCommons, GitHub. ([1532, MLCommons, 2024](29_references.md#source-1532))
33. **MLCommons (2025).** *MLPerf Inference v5.0 results repository (inference_results_v5.0), including summary_results.json.* MLCommons, GitHub. ([1533, MLCommons, 2025](29_references.md#source-1533))
34. **MLCommons (2025).** *MLPerf Inference v5.1 results repository (inference_results_v5.1), including summary_results.json.* MLCommons, GitHub. ([1534, MLCommons, 2025](29_references.md#source-1534))
35. **MLCommons (2026).** *MLPerf Inference v6.0 results repository (inference_results_v6.0), including summary_results.json.* MLCommons, GitHub. ([1535, MLCommons, 2026](29_references.md#source-1535))
36. **MLCommons (2026).** *MLPerf Inference v6.1 results repository (inference_results_v6.1), including summary.csv, summary.json and summary.xlsx.* MLCommons, GitHub. ([1536, MLCommons, 2026](29_references.md#source-1536))
37. **Chen, K., Patel, D., Nishball, D. et al. (2025).** *InferenceMAX™: Open Source Inference Benchmarking.* SemiAnalysis (newsletter), 9 October 2025. ([1537, Chen et al., 2025](29_references.md#source-1537))
38. **Artificial Analysis (2026).** *First results from AA-AgentPerf: the hardware benchmark for the agent era.* Artificial Analysis, 12 June 2026. ([1538, Artificial Analysis, 2026](29_references.md#source-1538))
39. **Artificial Analysis (2026).** *AA-AgentPerf methodology.* Artificial Analysis. ([1539, Artificial Analysis, 2026](29_references.md#source-1539))
40. **NVIDIA (2025).** *NVIDIA Blackwell Delivers Massive Performance Leaps in MLPerf Inference v5.0 (technical blog, April 2025).* NVIDIA Corporation. ([1540, NVIDIA, 2025](29_references.md#source-1540))
41. **NVIDIA (2026).** *NVIDIA Platform Delivers Lowest Token Cost Enabled by Extreme Co-Design (technical blog, 1 April 2026).* NVIDIA Corporation. ([1541, NVIDIA, 2026](29_references.md#source-1541))
42. **NVIDIA (2024).** *NVIDIA H200 Tensor Core GPUs and NVIDIA TensorRT-LLM Set MLPerf LLM Inference Records (technical blog, MLPerf Inference v4.0).* NVIDIA Corporation. ([1542, NVIDIA, 2024](29_references.md#source-1542))
43. **NVIDIA (2024).** *NVIDIA Blackwell Platform Sets New LLM Inference Records in MLPerf Inference v4.1 (technical blog, August 2024).* NVIDIA Corporation. ([1543, NVIDIA, 2024](29_references.md#source-1543))
44. **NVIDIA (2025).** *NVIDIA Blackwell Ultra Sets New Inference Records in MLPerf Debut (technical blog, September 2025).* NVIDIA Corporation. ([1544, NVIDIA, 2025](29_references.md#source-1544))
45. **NVIDIA (2026).** *An AI Factory for AI Reasoning, NVIDIA DGX B300 (product page).* NVIDIA Corporation. ([1545, NVIDIA, 2026](29_references.md#source-1545))
46. **MLCommons (2026).** *MLPerf Inference Power Measurement Rules (power_measurement.adoc), inference_policies repository, master branch.* MLCommons, GitHub. ([1546, MLCommons, 2026](29_references.md#source-1546))
47. **Tschand, A., Rajan, A. T. R., Idgunji, S. et al. (2024).** *MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning Systems from Microwatts to Megawatts for Sustainable AI.* arXiv:2410.12032 (v1 15 October 2024, v2 6 February 2025). ([1547, Tschand et al., 2024](29_references.md#source-1547))
48. **Chung, J.-W., Wu, R., Ma, J. J. and Chowdhury, M. (2026).** *Where Do the Joules Go? Diagnosing Inference Energy Consumption.* arXiv:2601.22076. ([1548, Chung et al., 2026](29_references.md#source-1548))
49. **Samsi, S., Zhao, D., McDonald, J., Li, B., Michaleas, A., Jones, M., Bergeron, W., Kepner, J., Tiwari, D. and Gadepally, V. (2023).** *From Words to Watts: Benchmarking the Energy Costs of Large Language Model Inference.* arXiv:2310.03003. ([1549, Samsi et al., 2023](29_references.md#source-1549))
50. **Elsworth, C., Huang, K., Patterson, D., Schneider, I., Sedivy, R., Goodman, S., Townsend, B., Ranganathan, P., Dean, J., Vahdat, A., Gomes, B. and Manyika, J. (2025).** *Measuring the environmental impact of delivering AI at Google Scale.* arXiv:2508.15734. ([1550, Elsworth et al., 2025](29_references.md#source-1550))
51. **You, J. (2025).** *How much energy does ChatGPT use?* Epoch AI, Gradient Updates, 7 February 2025. ([1551, You, 2025](29_references.md#source-1551))
52. **Amazon Web Services (2026).** *Amazon EC2 public price list (offer file AmazonEC2, version 20261203190139, regions eu-north-1 and us-east-1).* Amazon Web Services. ([1552, AWS, 2026](29_references.md#source-1552))
53. **Nebius (2026).** *NVIDIA GPU pricing, Nebius AI Cloud.* Nebius. ([1553, Nebius, 2026](29_references.md#source-1553))
54. **European Central Bank (2026).** *Euro foreign exchange reference rates: US dollar*. European Central Bank. ([1554, ECB, 2026](29_references.md#source-1554))
55. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML: reservation prices.* Amazon Web Services. ([1555, AWS, 2026](29_references.md#source-1555))
56. **Silicon Data (2026).** *Silicon Index: H100 rental price.* Silicon Data. ([1556, Silicon Data, 2026](29_references.md#source-1556))
57. **SemiAnalysis (2026).** *GPU Spot-Contract Composite Index methodology.* SemiAnalysis. ([1557, SemiAnalysis, 2026](29_references.md#source-1557))
58. **SemiAnalysis (2026).** *The Great GPU Shortage: rental capacity and the H100 1 year rental price index.* SemiAnalysis newsletter. ([1558, SemiAnalysis, 2026](29_references.md#source-1558))
59. **Eurostat (2026).** *Electricity prices for non-household consumers, bi-annual data (nrg_pc_205).* Luxembourg: Eurostat. ([1559, Eurostat, 2026](29_references.md#source-1559))
60. **Alphabet Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025* (filed 5 February 2026). U.S. Securities and Exchange Commission. ([1560, Alphabet Inc, 2026](29_references.md#source-1560))
61. **Microsoft Corporation (2026).** *Form 10-K for the fiscal year ended June 30, 2026* (filed 29 July 2026). U.S. Securities and Exchange Commission. ([1561, Microsoft, 2026](29_references.md#source-1561))
62. **Amazon.com, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025* (filed 6 February 2026). U.S. Securities and Exchange Commission. ([1562, Amazon, 2026](29_references.md#source-1562))
63. **Meta Platforms, Inc. (2026).** *Form 10-K for the fiscal year ended December 31, 2025* (filed 29 January 2026). U.S. Securities and Exchange Commission. ([1563, Meta, 2026](29_references.md#source-1563))
64. **OpenAI (2023).** *GPT-4* (research page, dated 14 March 2023). OpenAI. ([1564, OpenAI, 2023](29_references.md#source-1564))
65. **OpenAI (2023).** *New models and developer products announced at DevDay* (6 November 2023). OpenAI. ([1565, OpenAI, 2023](29_references.md#source-1565))
66. **OpenAI (2024).** *Introducing Structured Outputs in the API* (6 August 2024). OpenAI. ([1566, OpenAI, 2024](29_references.md#source-1566))
67. **OpenAI (2025).** *Introducing GPT-5 for developers* (7 August 2025). OpenAI. ([1567, OpenAI, 2025](29_references.md#source-1567))
68. **OpenAI (2026).** *Introducing GPT-5.5* (23 April 2026). OpenAI. ([1568, OpenAI, 2026](29_references.md#source-1568))
69. **Anthropic (2024).** *Introducing the next generation of Claude* (4 March 2024). Anthropic. ([1569, Anthropic, 2024](29_references.md#source-1569))
70. **Anthropic (2025).** *Introducing Claude Opus 4.5* (24 November 2025). Anthropic. ([1570, Anthropic, 2025](29_references.md#source-1570))
71. **Anthropic (2026).** *Claude Opus 5.5* (22 September 2026). Anthropic. ([1571, Anthropic, 2026](29_references.md#source-1571))
72. **Anthropic (2026).** *Pricing* (Claude Developer Platform documentation, as read 2026-12-04). Anthropic. ([1572, Anthropic, 2026](29_references.md#source-1572))
73. **Google (2024).** *Gemini 1.5 Flash price drop with tuning rollout complete, and more* (Google for Developers blog, 8 August 2024). Google. ([1573, Google, 2024](29_references.md#source-1573))
74. **OpenAI (2024).** *GPT-4o mini: advancing cost-efficient intelligence* (18 July 2024). OpenAI. ([1574, OpenAI, 2024](29_references.md#source-1574))
75. **Google (2025).** *Gemini 2.5: Updates to our family of thinking models* (Google for Developers blog, 17 June 2025). Google. ([1575, Google, 2025](29_references.md#source-1575))
76. **Google (2026).** *Gemini Developer API pricing* (as read 2026-12-04). Google. ([1576, Google, 2026](29_references.md#source-1576))
77. **OpenAI (2026).** *Reasoning models* (OpenAI developer documentation guide, as read 2026-12-04). OpenAI. ([1577, OpenAI, 2026](29_references.md#source-1577))
78. **Anthropic (2026).** *Steering thinking* (Claude Developer Platform documentation, as read 2026-12-04). Anthropic. ([1578, Anthropic, 2026](29_references.md#source-1578))
79. **DeepLearning.AI (2025).** *Benchmarking costs climb: reasoning LLMs are pricey to test* (The Batch, 11 June 2025). DeepLearning.AI. ([1579, DeepLearning.AI, 2025](29_references.md#source-1579))
80. **Appenzeller, G. (2024).** *Welcome to LLMflation: LLM inference cost is going down fast* (12 November 2024). Andreessen Horowitz. ([1580, Appenzeller, 2024](29_references.md#source-1580))
81. **Cottier, B., Snodin, B., Owen, D. and Adamczewski, T. (2025).** *LLM inference prices have fallen rapidly but unequally across tasks* (Data Insight, 12 March 2025). Epoch AI. ([1581, Cottier et al., 2025](29_references.md#source-1581))
82. **Epoch AI (2026).** *The plunging price of thought* (Emberson, L. and Roodman, D.; 22 September 2026, updated 23 September 2026). Epoch AI. ([1582, Epoch AI, 2026](29_references.md#source-1582))
83. **Gundlach, H., Lynch, J., Mertens, M. and Thompson, N. (2025).** *The Price of Progress: Price Performance and the Future of AI* (arXiv:2511.23455, v1 28 November 2025, v2 23 March 2026). arXiv. ([1583, Gundlach et al., 2025](29_references.md#source-1583))
84. **Pichai, S. (2025).** *Google I/O 2025: From research to reality.* Google (The Keyword). ([1584, Pichai, 2025](29_references.md#source-1584))
85. **Pichai, S. (2025).** *Q2 earnings call: CEO's remarks.* Google (Alphabet). ([1585, Pichai, 2025](29_references.md#source-1585))
86. **Pichai, S. (2025).** *Q3 earnings call: Remarks from our CEO.* Google (Alphabet). ([1586, Pichai, 2025](29_references.md#source-1586))
87. **Pichai, S. (2026).** *I/O 2026: Welcome to the agentic Gemini era.* Google (The Keyword). ([1587, Pichai, 2026](29_references.md#source-1587))
88. **Pichai, S. (2026).** *Q3 2026 earnings call: Remarks from our CEO.* Google (Alphabet). ([1588, Pichai, 2026](29_references.md#source-1588))
89. **Microsoft Corporation (2025).** *Microsoft FY25 Fourth Quarter Earnings Conference Call* (transcript, 30 July 2025). Microsoft Investor Relations. ([1589, Microsoft, 2025](29_references.md#source-1589))
90. **OpenAI (2025).** *OpenAI DevDay 2025.* OpenAI. ([1590, OpenAI, 2025](29_references.md#source-1590))
91. **Aubakirova, M., Atallah, A., Clark, C., Summerville, J. and Midha, A. (2026).** *State of AI: An empirical 100 trillion token study with OpenRouter.* arXiv:2601.10088. ([1591, Aubakirova et al., 2026](29_references.md#source-1591))
92. **International Energy Agency (2025).** *Energy and AI.* World Energy Outlook Special Report. Paris: IEA. ([1592, IEA, 2025](29_references.md#source-1592))
93. **International Energy Agency (2026).** *Key questions on energy and AI* (presentation by N. Kauf, 11 June 2026). Paris: IEA. ([1593, IEA, 2026](29_references.md#source-1593))
94. **Shehabi, A., Newkirk, A., Smith, S.J. et al. (2024).** *2024 United States Data Center Energy Usage Report.* LBNL-2001637. Berkeley, CA: Lawrence Berkeley National Laboratory. ([1594, Shehabi et al., 2024](29_references.md#source-1594))
95. **Smith, S.J., Hubbard, A., Newkirk, A., Ganeshalingam, M., Holecek, B., Sartor, D., Mills, M. and Shehabi, A. (2026).** *United States Data Center Energy Usage Report: 2025 Update.* Berkeley, CA: Lawrence Berkeley National Laboratory. ([1595, Smith et al., 2026](29_references.md#source-1595))
96. **Ho, A., Besiroglu, T., Erdil, E., Owen, D., Rahman, R., Guo, Z. C., Atkinson, D., Thompson, N. and Sevilla, J. (2024).** *Algorithmic progress in language models.* arXiv:2403.05812. ([1596, Ho et al., 2024](29_references.md#source-1596))
97. **Artificial Analysis (2026).** *AA-AgentPerf: The Hardware Benchmark for the Agent Era (datacenter systems).* Artificial Analysis. ([1597, Artificial Analysis, 2026](29_references.md#source-1597))
98. **European Union (2024).** *Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), consolidated version of 27 July 2026.* Official Journal of the European Union, L, 2024/1689. ([1598, European Union, 2024](29_references.md#source-1598))
