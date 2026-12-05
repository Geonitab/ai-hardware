# GPUs: the general-purpose parallel engine {#gpus}

The graphics processing unit (GPU) is the accelerator on which most AI work runs today and the one against which every other architecture in Part II is measured. This chapter concerns three of the book's five layers: **L1 Silicon** (the streaming multiprocessor and its tensor cores), **L2 Memory** (the high-bandwidth memory on the package) and **L3 Interconnect** (the scale-up links that make eight or seventy-two GPUs behave as one device). It concerns the workload classes **W1 Train**, **W2 Prefill** and **W3 Decode**, and it keeps the token ledger in view without filling it, because Chapter 15 holds the record. Every product figure carries an evidence grade, and the chapter says early that nearly all of them are **E3 Vendor specification** or **E4 Vendor-reported result**. It tests **T0** (the binding constraint moves) and **T1** (fit beats rank) most directly, and **T2** (the token ledger is the unit) and **T5** (dependency is an architectural risk) in part. Every fact is as of 2026-12-04.

*Research question: Across the generations from Volta to Rubin, which part of the GPU's lead is architecture (L1 to L3) and which is software and ecosystem, and what do the available evidence grades allow a buyer to conclude about either?*

*Answer in brief: Both, and the evidence does not yet separate them. Architecture explains what a GPU is good at: dense matrix work at high batch (W1, W2) and, once the batch amortises a read of the weights, W3. Inside the GPU the limit has moved from arithmetic to memory bandwidth and capacity, and the unit of delivery from a board of eight GPUs to a rack of seventy-two whose power Chapter 16 reports. Peak figures differ with sparsity, SKU, scope and date, and independent measurements deliver about 40 to 75 per cent of them. Whether software or architecture explains the lead is open: the E1 evidence is a set of dated snapshots from sources that each have a stake.*

![GPU generations from Volta to Rubin and the constraint that binds each step](images/diagram_04_gpu_generations_and_constraint.png)

*Figure 4.1: Data-centre GPU generations and, on the chapter's reading of the specifications, the layer that limits each step: arithmetic (L1) up to Ampere, memory (L2) at Hopper and Blackwell Ultra, the scale-up domain (L3) at the 72-GPU rack and the facility (L4) beyond it, as Chapter 16 reads it and not as measured. Illustrative: the book's own arrangement of sources cited in the text.*

## The argument in seven propositions

Each proposition is supported in the section named and traced to the claims ledger in `research/trace_04.md`.

1. **The architecture (section 1).** A GPU fits W1 Train and W2 Prefill, fits W3 Decode only at large batch, and is poor at divergent control flow, small-batch decode and, in the latest parts, double precision.
2. **The binding constraint (sections 2 and 4).** At constant precision, peak arithmetic rose faster than memory bandwidth up to Hopper, and the arithmetic intensity needed to reach the peak has not fallen since; recent steps are memory-led or precision-led.
3. **The unit (section 5).** The unit of delivery moved from an eight-GPU board to a 72-GPU rack (L3), and the power question from the board to the facility; rack power is specified by NVIDIA at about 120 kW (GB200 NVL72), 135 kW (GB300 NVL72) and 156 to 227 kW by profile (Vera Rubin NVL72), figures that Chapter 16 holds and this chapter does not repeat in full.
4. **Peak is a specification (section 3).** Peak figures differ with sparsity, SKU, scope and date, independent measurements deliver a fraction of them, and the audited rules forbid the rankings that peaks invite.
5. **Software and architecture (section 6).** The counter-position, that the lead is mainly software and ecosystem, has E1 evidence on both sides and no study that holds software constant. It is left open.
6. **Specialisation (section 2).** FP64 throughput fell sharply in the latest parts of both major vendors, which name separate parts for it.
7. **Europe (section 7).** European public GPU capacity runs on NVIDIA and AMD parts of earlier generations; the next generation is expected in 2027, and the export-control position of a European buyer is not established here.

Scope: no cross-vendor ranking, no cost per token and no comparison with TPUs or other custom silicon (Chapter 5). The ledger holds no GPU-specific evidence for W4 Retrieve and embed or W5 Perceive at the edge (Chapters 7 and 14).

## 1. The architecture: threads, warps and tensor cores

### The execution model

NVIDIA's programming guide (version 13.5, 31 October 2026) describes a GPU as a collection of streaming multiprocessors (SMs). Threads are organised in thread blocks, all threads of a block run on one SM, and the hardware schedules them in groups of 32 called warps. A warp executes the kernel code under the single-instruction, multiple-threads (SIMT) paradigm ([156, NVIDIA Corporation, 2026](29_references.md#source-156)). The group of 32 is not new: the 2008 paper describing NVIDIA's Tesla unified graphics and computing architecture says the SM "creates, manages, schedules, and executes threads in groups of 32 parallel threads called warps" ([80, Lindholm et al., 2008](29_references.md#source-80)), and the 2026 guide restates the same size ([212, NVIDIA, 2026](29_references.md#source-212)). The warp has been 32 threads for eighteen years.

SIMT differs from SIMD in that one instruction controls independent threads, each able to branch, and not a vector width exposed to the programmer ([80, Lindholm et al., 2008](29_references.md#source-80)). The cost is stated in both the 2008 paper and the 2026 guide: a warp reaches full efficiency only when all 32 threads take the same path, and on a data-dependent branch it executes each path in turn with the other threads disabled ([80, Lindholm et al., 2008](29_references.md#source-80)) ([212, NVIDIA, 2026](29_references.md#source-212)). Before Volta the threads of a warp shared one program counter and an active mask, and Volta introduced independent thread scheduling ([87, NVIDIA, 2017](29_references.md#source-87)). The design asks for regular work: dense matrix algebra branches little and suits it, while data-dependent control flow uses a fraction of the hardware.

### The memory hierarchy on the die

Each SM has registers, an L1 cache within a unified data cache and on-chip shared memory that a thread block or cluster can address; a larger L2 is shared by all SMs, and global memory is the DRAM attached to the GPU ([156, NVIDIA Corporation, 2026](29_references.md#source-156)). The combined L1 and shared memory per SM is 128 KB on Volta ([87, NVIDIA, 2017](29_references.md#source-87)), 192 KB on the A100 ([94, NVIDIA, 2020](29_references.md#source-94)) and 256 KB on the H100 ([146, Andersch et al., 2022](29_references.md#source-146)), and the L2 grew from 6 MB to 40 MB to 50 MB ([87, NVIDIA, 2017](29_references.md#source-87)) ([94, NVIDIA, 2020](29_references.md#source-94)) ([146, Andersch et al., 2022](29_references.md#source-146)). The CUDA guide caps shared memory per SM at 164 KB for compute capability 8.0 and 228 KB for 9.0, and gives 328 KB for the Blackwell data-centre capability 10.0, a value read from a flattened table by column order and so probable rather than certain ([157, NVIDIA Corporation, 2026](29_references.md#source-157)). Hopper added the thread block cluster and a Tensor Memory Accelerator for bulk copies from global to shared memory ([146, Andersch et al., 2022](29_references.md#source-146)). The HBM stacks are the subject of Chapter 9.

### Tensor cores

The V100 has 640 tensor cores, eight per SM; each operates on 4 by 4 matrices and computes D = A × B + C with FP16 inputs and FP16 or FP32 accumulation ([87, NVIDIA, 2017](29_references.md#source-87)). The A100 has 432, four per SM, and added TF32, BF16, FP64 and INT8 and INT4 tensor operations and 2:4 structured sparsity ([94, NVIDIA, 2020](29_references.md#source-94)); the H100 has 528 and added FP8 with a Transformer Engine ([146, Andersch et al., 2022](29_references.md#source-146)). The core count fell from Volta to Ampere while the FP16 dense peak rose from 125 to 312 TFLOPS (derived, E5) ([87, NVIDIA, 2017](29_references.md#source-87)) ([94, NVIDIA, 2020](29_references.md#source-94)), so the count is not a measure of throughput. Blackwell adds FP4: 10 PFLOPS of dense NVFP4 per GPU in NVIDIA's top-SKU table ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)), and 35 dense and 50 sparse-specification PFLOPS on the Rubin page ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)), which section 3 explains.

### What the design fits, and what it does not

**W1 Train.** Meta reports that Llama 3 405B pre-training ran on up to 16,384 H100 GPUs at an overall BF16 model FLOPs utilisation (MFU) of 38 to 43 per cent ([15, Llama Team, 2024](29_references.md#source-15)). NVIDIA's own Megatron-LM paper reports 52 per cent of the A100's 16-bit peak, 163 teraFLOP/s per GPU, on 3,072 GPUs training a one-trillion-parameter model ([210, Narayanan et al., 2021](29_references.md#source-210)). Both are reports by the operator or the vendor of the library on its own run (E4). Chapter 2 defines MFU; the point here is that the best-documented GPU training runs deliver well under two thirds of the stated peak.

**W2 Prefill and W3 Decode.** The mechanism is architecture-independent and is documented on another accelerator. Pope and colleagues show on TPU v4 that each decoding step loads the parameters and the KV cache from HBM, "hence a large total memory bandwidth required to meet a given latency target", while large-batch prefill reaches 76 per cent MFU ([12, Pope et al., 2022](29_references.md#source-12)). A roofline analysis of Llama-2-7b on an NVIDIA A6000, a consumer-class GPU, finds prefill mostly compute-bound and every decode computation memory-bound ([211, Yuan et al., 2024](29_references.md#source-211)). A GPU fits W2 when the prompt supplies the batch and fits W3 only when concurrent requests do; section 4 puts numbers on this.

**What it is poor at.** Divergent control flow (above). Scale: the Llama 3 MFU fell from 43 per cent on 8,192 GPUs to 41 per cent on 16,384 because the batch per data-parallel group had to shrink ([15, Llama Team, 2024](29_references.md#source-15)). Reliability: a 54-day snapshot of that run had 466 job interruptions, 419 unexpected, about 78 per cent of which were attributed to confirmed or suspected hardware issues; it is one operator, one run and one cluster ([15, Llama Team, 2024](29_references.md#source-15)). Double precision: section 2.

## 2. The generations: a dated record

The tables give, per product, the year of availability, the key figures with their precision and scope, the evidence grade, the source and the limitation. The year is that of the first documented shipment or deployment where one was found, and otherwise the vendor's own statement, and the row says which. Announced is not available: products that have not shipped are in Table 4. Figures are per GPU or package unless the scope is named, are vendor peak specifications and not results, and are dense unless marked sparse; where NVIDIA's page lists only sparse figures and states that dense is half, the dense figure is shown and marked derived.

**Table 1: NVIDIA data-centre GPUs, as of 2026-12-04**

| Product (scope) | Year of availability | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| V100 SXM2 (GPU) | 2017: first documented hand-over to researchers, July 2017 | FP16 tensor 125 TFLOPS (boost clock); FP32 15.7; FP64 7.8; 16 GB HBM2 at 900 GB/s; NVLink 2 at 300 GB/s; 300 W | E3 | ([87, NVIDIA, 2017](29_references.md#source-87)) ([145, NVIDIA Corporation, 2017](29_references.md#source-145)) | General availability not documented; launch release says 120 TFLOPS ([88, NVIDIA, 2017](29_references.md#source-88)). |
| A100 SXM4 40 GB (GPU) | 2020: "in full production and shipping", 14 May 2020 | FP16 and BF16 312 dense (624 with 2:4 sparsity); TF32 156 (312); FP64 tensor 19.5; 40 GB HBM2 at 1,555 GB/s; NVLink 600 GB/s; 400 W | E3 | ([94, NVIDIA, 2020](29_references.md#source-94)) ([95, NVIDIA, 2020](29_references.md#source-95)) | Sparse peak needs a network pruned to 2:4. The 80 GB part (2,039 GB/s, SXM) is on the vendor page ([144, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-144)); its launch date was not opened. |
| H100 SXM5 (GPU) | 2022: shipping "in the fall" in individual and select board units; cloud access 2023 | FP16 and BF16 989.5 dense (1,979 sparse, derived: page lists sparse only); FP8 1,979 dense (3,958 sparse); FP64 tensor 67; 80 GB HBM3 at 3.35 TB/s; NVLink 900 GB/s; up to 700 W | E3 | ([146, Andersch et al., 2022](29_references.md#source-146)) ([43, NVIDIA, n.d.](29_references.md#source-43)) ([147, NVIDIA Corporation, 2023](29_references.md#source-147)) | Architecture blog figures were labelled preliminary; month of first shipment not given. |
| H200 SXM (GPU) | 2024: announced November 2023 for the second quarter of 2024; page now says available | Compute as H100; 141 GB HBM3e at 4.8 TB/s; up to 700 W | E3 | ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148)) ([119, NVIDIA, 2023](29_references.md#source-119)) | First delivery not verified; page marked "Preliminary". |
| B200 (GPU; three NVIDIA documents, three SKUs) | 2024 to 2025: NVIDIA reported billions of dollars of Blackwell sales in the quarter reported on 26 February 2025 (E4) | NVFP4 dense 9 PFLOPS (HGX B200 board, 72 divided by 8, derived) or 10 PFLOPS (top-SKU table); FP8 dense 4.5 or 5 PFLOPS; HBM3e 180 GB (DGX B200 page) or 192 GB (blog table) at 8 TB/s; NVLink 1.8 TB/s; up to 1,200 W (blog); DGX B200 system about 14.3 kW maximum | E3 | ([44, NVIDIA, n.d.](29_references.md#source-44)) ([45, NVIDIA, n.d.](29_references.md#source-45)) ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)) ([152, NVIDIA Corporation, 2025](29_references.md#source-152)) | The pages describe different SKUs and power bins and must not be mixed. FP64 is 296 TFLOPS per 8-GPU board, 37 per GPU (derived). |
| GB200 NVL72 (rack of 72 GPUs and 36 Grace CPUs) | Not documented: no first rack delivery found | NVFP4 720 PFLOPS dense (1,440 sparse); FP64 2,880 TFLOPS; 13.4 TB HBM3e at 576 TB/s (186 GB per GPU by division); NVLink 130 TB/s; rack power about 120 kW | E3 | ([47, NVIDIA, n.d.](29_references.md#source-47)) ([149, NVIDIA Corporation, 2026](29_references.md#source-149)) | Product page has no shipping status or power; the 120 kW is from the DGX user guide (Chapter 16 governs rack power). |
| B300 and GB300 NVL72 | 2025: HGX page says "shipping now" (page undated); first delivery not documented | Per GPU: 288 GB HBM3e at 8 TB/s; NVFP4 dense 15 PFLOPS (13.5 on the HGX board, derived); FP8 dense unchanged at 5; up to 1,400 W. HGX B300 board: FP64 10 TFLOPS and INT8 3 POPS against 296 and 72 for the B200 board. GB300 NVL72 rack: NVFP4 1,080 PFLOPS dense; about 20 TB HBM | E3 | ([44, NVIDIA, n.d.](29_references.md#source-44)) ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)) ([151, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-151)) | The blog is internally inconsistent on the number of HBM stacks; the GB300 page gives no power or status; Chapter 16 reports 135 kW designed from another NVIDIA document. |
| Vera Rubin NVL72 (rack; GPU per row) | 2026: NVIDIA states that it has shipped; no delivery count is public (17 November 2026, E4); month not given | GPU: 288 GB HBM4 at 19.2 TB/s; NVFP4 50 PFLOPS "inference" (page: sparse specification) and 35 PFLOPS training (dense); FP64 33 TFLOPS; NVLink 6 at 3 TB/s. Rack: 20.7 TB HBM4 at 1,400 TB/s; NVLink 216 TB/s; 45 °C inlet; rack power 156, 187 or 227 kW by profile (Chapter 16) | E3 (specification), E4 (availability) | ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) ([154, Aubrey, 2026](29_references.md#source-154)) ([125, NVIDIA, 2026](29_references.md#source-125)) ([155, Super Micro Computer & Inc, 2026](29_references.md#source-155)) | Page undated and revised downward (below); the 50 PFLOPS figure is not comparable with Blackwell dense figures; no independent measurement. |

The V100 was a 125 TFLOPS part at FP16; the B200 row's NVFP4 figure is 72 times that number, but at a different precision, which is the first reason a bare comparison of peaks misleads.

**Table 2: AMD Instinct, as of 2026-12-04**

| Product (scope) | Year of availability | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| MI250X (package of two dies) | 2021: launch date 8 November 2021 | FP16 and BF16 matrix 383 TFLOPS; FP64 matrix 95.7; 128 GB HBM2e at 3.2 TB/s; 500 or 560 W; no FP8, no sparsity | E3 | ([161, AMD, 2026](29_references.md#source-161)) ([49, AMD, 2025](29_references.md#source-49)) | Launch date is not first deployment. |
| MI300X | 2023 to 2024: availability announced 6 December 2023 (Azure ND MI300X v5 named) | FP16 and BF16 1,307.4 dense; FP8 2,614.9 dense (5,229.8 sparse); FP64 vector 81.7; 192 GB HBM3 at 5.3 TB/s; seven links of 128 GB/s; 750 W | E3 (specification), E4 (status) | ([49, AMD, 2025](29_references.md#source-49)) ([136, AMD, 2023](29_references.md#source-136)) | "Announced the availability" is not a volume shipment. |
| MI300A (APU with 24 Zen 4 cores) | 2024: a blade "available in early 2024"; El Capitan | FP16 980.6 dense; FP8 1,961.2; 128 GB unified HBM3 at 5.3 TB/s; 550 W air or 760 W liquid | E3 | ([159, AMD, 2025](29_references.md#source-159)) ([136, AMD, 2023](29_references.md#source-136)) | TDP includes the CPU cores. |
| MI325X | 2024: launched 10 October 2024; production shipments "on track" for the fourth quarter | Compute as MI300X; 256 GB HBM3E at 6 TB/s; 1,000 W | E3, E4 | ([160, AMD, 2025](29_references.md#source-160)) ([167, AMD, 2024](29_references.md#source-167)) | Shipment date not verified from a customer source. |
| MI350X and MI355X | 2025: released 12 June 2025; "broad availability in 2H 2025" | 288 GB HBM3E at 8 TB/s; MXFP4 10.07 PFLOPS (MI355X, 1,400 W) or 9.23 (MI350X, 1,000 W); FP8 5.03 dense; FP16 2.52 dense; FP64 78.6 (MI355X); eight-GPU domain, seven links of 144 GB/s | E3, E4 | ([48, AMD, 2026](29_references.md#source-48)) ([158, AMD, 2026](29_references.md#source-158)) ([137, AMD, 2025](29_references.md#source-137)) | 1,400 W needs liquid cooling; deployment sizes not verified. |
| MI455X (Helios rack of 72) | 2026: launch date 23 July 2026; AMD says volume shipping began in the third quarter (E4) | 432 GB HBM4 at 23.3 TB/s; MXFP4 40.3 PFLOPS; FP8 20.1; FP16 5 dense; FP64 5 TFLOPS; scale-up 3.6 TB/s. Rack: 31 TB HBM4; scale-up 260 TB/s | E3, E4 | ([162, AMD, 2026](29_references.md#source-162)) ([163, AMD, 2026](29_references.md#source-163)) ([164, AMD, 2026](29_references.md#source-164)) ([166, AMD, 2026](29_references.md#source-166)) | AMD's June 2026 brochure says 19.6 TB/s; the page and white paper say 23.3. Board and rack power not published. Ramp "still early" in AMD's words. |

**Table 3: Intel accelerators, as of 2026-12-04**

| Product | Year of availability | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Gaudi 2 | 2022 ("introduced in 2022") | 96 GB HBM2e at 2.46 TB/s; BF16 432 and FP8 865 TFLOPS; 600 W | E3 | ([171, Intel, 2025](29_references.md#source-171)) ([172, Kaplan, 2024](29_references.md#source-172)) | Peak. |
| Gaudi 3 | 2025: IBM Cloud, including Frankfurt, "first service provider", 1 May 2025 (E4) | 128 GB HBM2e at 3.7 TB/s; BF16 and FP8 1,678 TFLOPS each; 24 ports of 200 Gb/s Ethernet; 900 W air, 1,200 W liquid in the Hot Chips slides | E3, E4 | ([171, Intel, 2025](29_references.md#source-171)) ([172, Kaplan, 2024](29_references.md#source-172)) ([176, Intel, 2025](29_references.md#source-176)) | The white paper's prose says 1.8 PFLOPS, its table 1,678 TFLOPS. The copy of the white paper is hosted by a reseller. Gaudi is absent from Intel's 2026 portfolio slide; no end-of-life notice was found. |
| Data Center GPU Max 1550 | 2023: launch Q1 2023; in use in Aurora | 128 GB HBM2e at 3.28 TB/s; 600 W | E3 | ([177, Intel, 2026](29_references.md#source-177)) ([168, TOP500, 2026](29_references.md#source-168)) | Intel's page lists "expected discontinuance Jan 2026"; compute figures not retrieved. |

**Table 4: Announced or expected, not available as of 2026-12-04**

| Item | What the owner says | Label | Source | Limitation |
|---|---|---|---|---|
| NVIDIA Rubin HPC | "A new GPU in the Vera Rubin platform designed to accelerate simulation and data processing" (17 November 2026) | *expected* (NVIDIA) | ([125, NVIDIA, 2026](29_references.md#source-125)) | No specification opened. |
| AMD MI430X | Up to 288 TFLOPS FP64, 432 GB HBM4 at 23.3 TB/s; "expected to be available in 2027" | *expected* (AMD) | ([165, AMD, 2026](29_references.md#source-165)) | Board power not published. |
| Intel GPU D-series (Crescent Island) | 160 to 480 GB LPDDR5X, 1.5 TB/s, 350 W; "customer sampling underway" | *expected* (Intel) | ([174, Mohan & S. and Jiang, 2026](29_references.md#source-174)) ([175, Intel, 2026](29_references.md#source-175)) | No availability date; FP8 figure of 1.3 PFLOPS not marked dense or sparse. |
| Intel Falcon Shores | "An internal test chip only without bringing it to market" (30 January 2025) | Not a product (Intel) | ([173, Intel, 2025](29_references.md#source-173)) | Jaguar Shores: no specification or date could be verified from an Intel document, and none is stated here. |

### What the tables show

**Memory-led steps.** Between H100 and H200 the compute rows are identical while capacity rises from 80 to 141 GB and bandwidth from 3.35 to 4.8 TB/s, a rise of 43 per cent (derived) ([43, NVIDIA, n.d.](29_references.md#source-43)) ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148)). AMD's MI300X to MI325X keeps compute and raises capacity from 192 to 256 GB and bandwidth from 5.3 to 6 TB/s ([49, AMD, 2025](29_references.md#source-49)) ([160, AMD, 2025](29_references.md#source-160)). NVIDIA's B200 to B300 leaves FP8 unchanged at 5 PFLOPS, raises dense FP4 from 10 to 15, raises capacity from 192 to 288 GB and leaves bandwidth at 8 TB/s ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)). Three recent steps therefore changed memory more than arithmetic.

**Precision-led steps.** At constant precision the progression is slower than the headline. The FP16 dense peak is 125 TFLOPS on V100, 312 on A100, 989.5 on H100 and 2,250 per GPU on the HGX B200 board (18 PFLOPS dense for eight GPUs, derived) ([44, NVIDIA, n.d.](29_references.md#source-44)). Over the same generations bandwidth rose from 0.9 to 1.555 to 3.35 to 8 TB/s ([87, NVIDIA, 2017](29_references.md#source-87)) ([94, NVIDIA, 2020](29_references.md#source-94)) ([43, NVIDIA, n.d.](29_references.md#source-43)) ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)). The ratio of FP16 FLOP to bytes per second is 139, 201, 295 and 281 (derived, E5). Arithmetic rose 18-fold and bandwidth about 9-fold between Volta and Blackwell, and the ratio stopped rising at Hopper. Lower precision raises the peak without raising bandwidth: the HGX B200 board's dense NVFP4 figure, 9 PFLOPS per GPU, is 72 times the V100's FP16 figure.

**General purpose is narrowing.** NVIDIA's HGX pages give 296 TFLOPS of FP64 for the B200 board and 10 TFLOPS for the B300 board, with INT8 falling from 72 to 3 POPS while dense FP4 rises from 72 to 108 PFLOPS ([44, NVIDIA, n.d.](29_references.md#source-44)). Per GPU that is about 37 and 1.25 TFLOPS of FP64 (derived) against 67 on the H100 ([43, NVIDIA, n.d.](29_references.md#source-43)); the Rubin page lists 33 ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)). AMD shows the same drift: FP64 vector is 81.7 TFLOPS on the MI300X, 78.6 on the MI355X and 5 on the MI455X, while the MI430X is listed at up to 288 ([49, AMD, 2025](29_references.md#source-49)) ([48, AMD, 2026](29_references.md#source-48)) ([164, AMD, 2026](29_references.md#source-164)) ([165, AMD, 2026](29_references.md#source-165)). The sources show the numbers and not the intent. The pattern is consistent with a split between parts for low-precision AI and parts for simulation, and both vendors name a separate FP64 part (Table 4). A buyer whose W1 work is simulation, as much of European public supercomputing is, should read the FP64 row and not the AI price list.

## 3. Peak against sustained, and what the evidence allows

### Four ways a vendor's figures differ from each other

**Sparse and dense.** The A100 sparse peak is exactly twice the dense one, and is reached only on a network pruned to the 2:4 pattern ([94, NVIDIA, 2020](29_references.md#source-94)). NVIDIA's H100 page lists its Tensor Core figures "with sparsity" and its Blackwell pages state that dense is half the sparse figure ([43, NVIDIA, n.d.](29_references.md#source-43)) ([44, NVIDIA, n.d.](29_references.md#source-44)). A reader who copies the larger figure into a comparison with a dense figure from another vendor overstates the first by a factor of two.

**The Rubin figure.** NVIDIA's Vera Rubin NVL72 page gives 50 PFLOPS of NVFP4 for inference, footnoted as the sparse specification, and 35 PFLOPS for training, footnoted as dense; the blog labels them "Transformer Engine compute" and "dense compute" and, in the part read for this chapter, does not define the first term ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) ([154, Aubrey, 2026](29_references.md#source-154)). The 50 PFLOPS is therefore not comparable with the dense 10 and 15 PFLOPS of Blackwell and Blackwell Ultra. Like for like, the page's 35 PFLOPS is 2.3 times the B300's 15, and the HBM bandwidth ratio is 2.4 (19.2 over 8 TB/s); both are derived and both are peak.

**The SKU.** A Blackwell GPU has 180 GB on the DGX B200 page ([45, NVIDIA, n.d.](29_references.md#source-45)), 186 GB by dividing the GB200 NVL72 page's 13.4 TB by 72 ([47, NVIDIA, n.d.](29_references.md#source-47)) and 192 GB in the Blackwell Ultra blog's table ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)); dense NVFP4 is 9 PFLOPS on the HGX B200 board and 10 in the blog ([44, NVIDIA, n.d.](29_references.md#source-44)) ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)). They describe different SKUs and power bins, and the chapter cites the page of the product it names.

**The date.** The HTML page for Vera Rubin NVL72, retrieved on 2026-12-04, gives 19.2 TB/s of HBM4 per GPU, 3 TB/s of NVLink 6 per GPU, 1,400 TB/s of rack bandwidth and 216 TB/s of rack NVLink. The markdown copy of the same page, marked "Preliminary information", and NVIDIA's January 2026 blog give 22, 3.6, 1,580 and 260 TB/s ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) ([154, Aubrey, 2026](29_references.md#source-154)); Supermicro's datasheet agrees with the lower NVLink figures ([155, Super Micro Computer & Inc, 2026](29_references.md#source-155)). NVIDIA gives no reason in the sources opened. AMD has its own conflict: the MI455X page and the CDNA 5 white paper say 23.3 TB/s, the June 2026 Helios brochure 19.6 ([164, AMD, 2026](29_references.md#source-164)) ([162, AMD, 2026](29_references.md#source-162)) ([163, AMD, 2026](29_references.md#source-163)). The chapter uses the later documents and states the earlier figure. Neither has an independent measurement behind it.

### What independent measurement shows

**Table 5: Delivered against peak, selected measurements**

| Measurement | Hardware | Delivered | Peak used | Grade | Source | Limitation |
|---|---|---|---|---|---|---|
| BF16 matrix multiply, December 2024 | AMD MI300X | about 620 TFLOP/s | 1,307 (marketed) | E1, with caveats | ([190, Patel et al., 2024](29_references.md#source-190)) | About 47 per cent (derived). Two generations old; AMD had pre-publication access and supplied builds. |
| BF16 matrix multiply, December 2024 | NVIDIA H100 and H200 | about 720 TFLOP/s | 989.5 | E1, with caveats | ([190, Patel et al., 2024](29_references.md#source-190)) | About 73 per cent (derived). Same source and caveats. |
| LLM pre-training, 140B-parameter class, 48-node setup | AMD MI250X on LUMI | 161.2 TFLOPS per GPU | 383 (BF16) | E1 (operator, method on the page) | ([196, Hatanpää, 2024](29_references.md#source-196)) | About 42 per cent; a blog by an operator specialist, not peer reviewed. |
| Llama 3 405B pre-training | NVIDIA H100, 8,192 to 16,384 GPUs | 380 to 430 TFLOPs per GPU, MFU 38 to 43 per cent | Not stated in the paper (about 1,000 implied, derived) | E4 | ([15, Llama Team, 2024](29_references.md#source-15)) | Operator's own report, BF16, one run. |
| One-trillion-parameter GPT training | NVIDIA A100, 3,072 GPUs | 163 TFLOP/s per GPU, 52 per cent | 312 | E4 | ([210, Narayanan et al., 2021](29_references.md#source-210)) | Authored by the library's vendor. |

The measurements that exist span about 40 to 75 per cent of peak. Decode at low batch is lower by construction (section 4), and the ledger holds no decode utilisation figure for a GPU.

### The audited benchmarks and what they permit

MLPerf Inference v6.1 (16 September 2026) had 30 submitting organisations and a largest system of 512 accelerators; MLPerf Training v6.1 (16 November 2026) had 24 submitters, 153 systems and a largest of 10,240 accelerators, with hardware from NVIDIA, AMD and Google ([34, MLCommons, 2026](29_references.md#source-34)) ([35, MLCommons, 2026](29_references.md#source-35)). Those are the organiser's statements of scope (E1 as to the round). The rules decide what can be said from them ([29, MLCommons, 2026](29_references.md#source-29)) ([31, MLCommons, 2026](29_references.md#source-31)) ([181, MLCommons, 2026](29_references.md#source-181)):

1. Only Available submissions in the Closed division are auditable, and up to two submissions are audited in each round.
2. A Preview system is a commitment by the submitter to qualify as Available by the next round and not a result on a shipping product; in Inference v6.1 NVIDIA Rubin and Vera Rubin NVL72 were Preview ([34, MLCommons, 2026](29_references.md#source-34)).
3. Results may be compared only with compatible MLPerf results, with differences in version, division, category, scenario or chip count identified, and never with non-MLPerf results.
4. A result is a system result; a "per GPU" figure is the vendor's division of it and not an MLCommons metric.

The MLCommons results tables were not readable in the research for this chapter (the dashboard is a JavaScript page), so no ranking is stated. What can be said is what vendors reported from the same rounds (E4), and why it does not rank. AMD reports that the MI355X led NVIDIA's B200 and B300 on GPT-OSS-120B at eight GPUs in Inference v6.1 ([178, AMD, 2026](29_references.md#source-178)) and, for v6.0, 92, 93 and 104 per cent of the B300's single-node Llama 2 70B result in the Offline, Server and Interactive scenarios ([186, AMD, 2026](29_references.md#source-186)). One vendor reports "led" on one model and 92 per cent on another, so the order depends on model, scenario and round, and each vendor chooses its comparison set. NVIDIA reports that Vera Rubin NVL72 trained DeepSeek-V3 671B in 4.14 minutes on 1,024 GPUs against 8.03 for GB300 NVL72, "close to 2x per GPU" ([182, NVIDIA, 2026](29_references.md#source-182)); the post contradicts itself on the GPU count of one table, and the comparison is with the vendor's own previous generation. Chapter 15 takes up the tables when they have been read.

The open benchmark InferenceX (SemiAnalysis) is a different instrument: an open-source harness that reruns inference on the target accelerators from public workflows when software changes ([37, SemiAnalysis, 2026](29_references.md#source-37)). It is E1 for throughput by the book's definition, a measurement by a party that is not the chip vendor under a published method, but a third party has not audited it, vendor staff contributed recipes and debugging, and its cost figures are an analyst's model (E5). Its February 2026 report quotes gains of up to 98 and 100 times for GB200 and GB300 NVL72 at FP4 over an H100 FP8 baseline at 116 tokens per second per user ([187, Patel et al., 2026](29_references.md#source-187)); the baseline, the precision and the point on the curve were the authors' choice, which is why the figure is not carried further.

### Practical guide: reading a GPU specification

Purpose: to turn a vendor table into a figure that can enter the token ledger. Roles: the architect who writes the requirement and the procurement lead who sends it. Steps:

1. Find the footnote that says dense or sparse and write the dense figure.
2. Write the precision and the vendor's format (NVFP4, MXFP4).
3. Write the scope: GPU, package, eight-GPU board, rack or facility.
4. Write the SKU: HBM in GB, power bin in W and the cooling it needs.
5. Write the date and status of the page: shipped, preview or announced.
6. Divide bandwidth into arithmetic (FLOP per byte) and compare it with the 2 FLOP per byte of a batch-1 decode step (section 4).
7. Replace the vendor figure with an E1 result at the stated model, precision, context and latency as soon as one exists.

Definition of done: every figure in the requirement has a precision, a scope, a basis (dense or sparse), a date and a grade, and none is a bare peak.

## 4. Worked example: the decode bound across generations

A decode step reads every weight once, whatever the batch, and produces one token for each stream in the batch. For a model whose weights occupy W bytes, a single stream therefore cannot exceed B / W tokens per second, where B is the memory bandwidth in bytes per second. With a batch of n streams the same read serves n tokens, so the arithmetic per byte read rises with n. At FP8 each weight is one byte and each token needs two operations per weight, so the arithmetic intensity is 2n FLOP per byte. The ridge point is the intensity at which the arithmetic limit equals the bandwidth limit: the peak in FLOP per second divided by the bandwidth in bytes per second. The batch that reaches it is the ridge point divided by 2.

**Assumptions** (illustrative, not measured). A dense decoder with 40 GB of FP8 weights, which is a model of 40 billion parameters; all weights read once per step; no KV cache traffic; 100 per cent of peak bandwidth and peak dense FP8 arithmetic. The figures are therefore upper bounds. Inputs are vendor peak specifications (E3); results are derived (E5). The Rubin FP8 figure is the page's training-row figure for FP8 and FP6, 17.5 PFLOPS, which is half the dense NVFP4 figure of 35 as in the other generations; the page does not state it as dense in the part read, which is a limitation of this row.

```python
"""Chapter 4 artefact: ridge point and batch-1 decode bound per GPU.
Inputs: vendor peak specifications (E3), dense FP8, per GPU, as of 2026-12-04.
Outputs: derived arithmetic (E5). Assumption: 40 GB of weights (40B at FP8)."""
WEIGHTS_GB = 40.0          # assumption, illustrative model
FLOP_PER_WEIGHT_BYTE = 2   # one multiply-add per FP8 weight per token
GPUS = {  # name: (FP8 dense TFLOPS, HBM TB/s, HBM GB, source)
    "H100 SXM":  (1979.0, 3.35, 80, 407),
    "H200 SXM":  (1979.0, 4.80, 141, 409),
    "B200 (top SKU)": (5000.0, 8.0, 192, 415),
    "B300":      (5000.0, 8.0, 288, 415),
    "Rubin (page)": (17500.0, 19.2, 288, 419),
    "MI300X":    (2614.9, 5.3, 192, 427),
    "MI325X":    (2614.9, 6.0, 256, 429),
    "MI355X":    (5030.0, 8.0, 288, 425),
    "MI455X":    (20100.0, 23.3, 432, 433),
}
def row(name, tflops, tbs, gb, src):
    ridge = tflops / tbs                       # FLOP per byte (1e12 / 1e12)
    batch = ridge / FLOP_PER_WEIGHT_BYTE       # batch at which compute binds
    tok_s = tbs * 1000.0 / WEIGHTS_GB          # batch 1: read all weights per token
    spare = gb - WEIGHTS_GB                    # HBM left for KV cache and buffers
    return f"{name:15s} ridge {ridge:6.0f} FLOP/B  batch {batch:5.0f}  " \
           f"bound {tok_s:6.1f} tok/s  spare {spare:5.0f} GB  [{src}]"
if __name__ == "__main__":
    for n, v in GPUS.items():
        print(row(n, *v))
```

Run as shown, the artefact prints the table below. Worked by hand for the H100: 1,979 TFLOPS over 3.35 TB/s is 591 FLOP per byte; divided by 2 that is a batch of 295; and 3.35 TB/s over 40 GB is 83.8 tokens per second for one stream. The ridge column is the FP8 ridge. Chapter 2's ridge point for the H100 is 295 FLOP per byte at dense BF16 (989.5 over 3.35 TB/s); because the dense FP8 peak is twice the FP16 peak, the FP8 ridge is 591 and its batch (591 over 2) is numerically the same 295. The B200 differs for the same reason and for the SKU: 281 at FP16 on the HGX board per GPU (Chapter 2), 625 at FP8 on the top SKU here. The long version, with the model size varied, is in Appendix A.

**Table 6: Ridge point and batch-1 decode bound for a 40 GB FP8 model (derived, E5)**

| GPU | FP8 ridge (FLOP/byte) | Batch at FP8 ridge | Batch-1 bound (tokens/s) | HBM left for KV cache (GB) |
|---|---|---|---|---|
| H100 SXM | 591 | 295 | 83.8 | 40 |
| H200 SXM | 412 | 206 | 120.0 | 101 |
| B200 (top SKU) | 625 | 312 | 200.0 | 152 |
| B300 | 625 | 312 | 200.0 | 248 |
| Rubin (page figures) | 911 | 456 | 480.0 | 248 |
| MI300X | 493 | 247 | 132.5 | 152 |
| MI325X | 436 | 218 | 150.0 | 216 |
| MI355X | 629 | 314 | 200.0 | 248 |
| MI455X | 863 | 431 | 582.5 | 392 |

Three readings follow, and each is a statement about the arithmetic and not about any product's measured speed.

First, the single-stream bound rose 5.7 times from the H100 to the Rubin page figures (480 against 83.8), in line with the bandwidth ratio of 5.7 (19.2 over 3.35), because the bound is bandwidth divided by a constant. Arithmetic does not enter it. A part that raised its peak FLOPS and left its bandwidth alone would show no change in this bound; the B200 to B300 step is close to that case (dense FP4 up by half, bandwidth unchanged).

Second, the batch needed to reach the peak did not fall. It was 295 on the H100, 206 on the H200, about 312 on both Blackwell parts and 456 on the Rubin page figures. To be compute-bound at FP8 a decoder still has to serve some 200 to 450 concurrent streams per GPU, and every stream carries its own KV cache. That is why the last column matters: capacity is what pays for batch, which links L2 Memory to the token ledger term "tokens per second per accelerator". On the H100 a 40 GB model leaves 40 GB, on the H200 101 GB, on the B300 248 GB. The sizing of KV cache is Chapter 9's worked example.

Third, the arithmetic shows why the vendors raised memory, and it is a ceiling that a real server sits under. NVIDIA's H200 release reports nearly double the H100's Llama 2 70B speed ([119, NVIDIA, 2023](29_references.md#source-119)) against a bandwidth ratio of 1.43, which a single-stream bound cannot produce; the larger batch that the extra capacity allows is one possible route, and the release does not show it. Measured numbers belong to Chapters 14 and 15.

## 5. The unit of delivery and the power it carries

The unit a GPU buyer purchases changed between Hopper and Blackwell. On the HGX boards eight GPUs share NVLink and 1.4 TB of HBM3e (B200) or 2.1 TB (B300) ([44, NVIDIA, n.d.](29_references.md#source-44)); in GB200 NVL72, 72 GPUs share 13.4 TB of HBM3e and 130 TB/s of NVLink ([47, NVIDIA, n.d.](29_references.md#source-47)). The memory in one scale-up domain therefore rose by a factor of about 9.3 from the DGX B200's 1,440 GB to the rack's 13.4 TB (derived) ([45, NVIDIA, n.d.](29_references.md#source-45)) ([47, NVIDIA, n.d.](29_references.md#source-47)). AMD's MI355X platform has an eight-GPU domain with seven links of 144 GB/s (bidirectional) per GPU, 1,008 GB/s in aggregate (derived) ([48, AMD, 2026](29_references.md#source-48)); its Helios rack has a 72-GPU domain and 260 TB/s of scale-up bandwidth ([163, AMD, 2026](29_references.md#source-163)). Intel's Gaudi 3 uses 21 of its 24 ports of 200 Gb/s Ethernet to connect eight cards all to all ([171, Intel, 2025](29_references.md#source-171)). Per-GPU scale-up bandwidth is 300 GB/s on V100, 600 on A100, 900 on H100, 1,800 on Blackwell and 3 TB/s on the Rubin page ([87, NVIDIA, 2017](29_references.md#source-87)) ([94, NVIDIA, 2020](29_references.md#source-94)) ([43, NVIDIA, n.d.](29_references.md#source-43)) ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)) ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)). Chapter 11 owns the fabric; this chapter records only that the unit grew, which is the L3 step of the diagram.

**Table 7: Power, by boundary (not comparable across rows)**

| Item | Figure | Boundary | Source |
|---|---|---|---|
| V100 SXM2, A100 SXM4, H100 SXM | 300, 400, up to 700 W | GPU module | ([87, NVIDIA, 2017](29_references.md#source-87)) ([94, NVIDIA, 2020](29_references.md#source-94)) ([43, NVIDIA, n.d.](29_references.md#source-43)) |
| B200 top SKU, B300 | Up to 1,200 and 1,400 W | GPU module (total graphics power) | ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150)) |
| MI250X, MI300X, MI325X, MI355X | 500 or 560, 750, 1,000, 1,400 W | Accelerator module | ([161, AMD, 2026](29_references.md#source-161)) ([49, AMD, 2025](29_references.md#source-49)) ([160, AMD, 2025](29_references.md#source-160)) ([48, AMD, 2026](29_references.md#source-48)) |
| Gaudi 3 | 900 W (air); 1,200 W liquid in slides | OAM module | ([171, Intel, 2025](29_references.md#source-171)) ([172, Kaplan, 2024](29_references.md#source-172)) |
| MI455X | Not published | Not applicable | ([164, AMD, 2026](29_references.md#source-164)) |
| DGX B200 | About 14.3 kW maximum, 1.79 kW per GPU (derived) | System of eight GPUs with host and networking | ([45, NVIDIA, n.d.](29_references.md#source-45)) |
| GB200 NVL72 | About 120 kW, 1.67 kW per GPU (derived) | Rack; compute trays liquid-cooled, networking air-cooled | ([149, NVIDIA Corporation, 2026](29_references.md#source-149)) |
| Vera Rubin NVL72 rack | 156, 187 and 227 kW (MaxLPS, MaxQ, MaxP profiles) | Rack; profiles undefined by NVIDIA (Chapter 16) | ([840, NVIDIA, 2026](29_references.md#source-840)) |
| Vera Rubin NVL72, Supermicro rack | Four 110 kW power shelves | Nameplate shelf capacity of 440 kW, not rack draw; the shelves are redundant (Chapter 16) | ([155, Super Micro Computer & Inc, 2026](29_references.md#source-155)) |
| Vera Rubin facility | 40,000 GPUs in 100 MW, 2.5 kW per GPU (derived) | "At-scale AI factory"; boundary of the 100 MW not stated | ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) |

Module power rose from 300 W (V100, 2017) to 1,400 W (B300, 2025) on the NVIDIA side and from 500 W (MI250X, 2021) to 1,400 W (MI355X, 2025) on the AMD side, and rack power is about 120 kW for GB200 NVL72, with the later racks specified higher in Chapter 16's record. Three limits apply. The rack figures are E3 vendor specifications, and Chapter 16, not this chapter, governs them. AMD gives no rack power for Helios in the two documents read. The Supermicro power shelves are nameplate capacity, a ceiling on what they can supply and not a rating of the load, and the 2.5 kW per GPU is the book's division, with the boundary of the 100 MW unstated. NVIDIA also reports up to ten times more tokens per megawatt than GB200 NVL72 for one model (Kimi-K2 Thinking, 32,000 tokens in and 8,000 out) and a tenth of the cost per million tokens against Blackwell (E4) ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)). Against GB200 the per-GPU specification ratios are about 3.5 (dense FP4, 35 over 10 PFLOPS) and 2.4 (bandwidth), and the vendor does not decompose the remainder into precision, software and power, so the claim cannot carry a conclusion here. The facility consequences belong to Chapters 16 and 17, and the 45 °C coolant inlet temperature of the Rubin rack ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153)) to Chapter 19.

HPL gives a reference point for power at FP64: JUPITER's 1,000 PFLOP/s on 15,794 kW is 63.3 GFLOPS per watt (derived; EuroHPC states "more than 63" billion operations per watt), TOP500 states El Capitan's 60.94, and Aurora, on Intel Max GPUs, is about 26 (derived: 1,012 PFLOP/s on 38,698 kW) ([199, TOP500.org, 2026](29_references.md#source-199)) ([201, EuroHPC JU, 2025](29_references.md#source-201)) ([168, TOP500, 2026](29_references.md#source-168)). These are FP64 measurements as submitted by the sites, with an unstated boundary, and say nothing about FP8 efficiency.

## 6. Software and ecosystem as part of the architecture

The counter-position of this chapter is that the GPU's lead is mainly software and ecosystem and not architecture. The evidence for it is real and is stated first.

### The case that the lead is software

The programming model and the hardware are one design. CUDA's model is defined around the SM, the warp and the thread block, and thread block clusters exist from compute capability 9.0 ([156, NVIDIA Corporation, 2026](29_references.md#source-156)), so a kernel records what this hardware offers and not only what the arithmetic needs. AMD says HIP is "not intended to be a drop-in replacement for NVIDIA CUDA" and that a developer should "expect to do some manual coding and performance tuning work" ([192, AMD, 2026](29_references.md#source-192)); its ROCm documentation says that a GPU not on its table is "not officially supported by AMD" ([191, AMD, 2026](29_references.md#source-191)). NVIDIA's annual report for the year ended 25 January 2026 states "over 7.5 million developers worldwide using CUDA", a count that is not audited and whose method is not given in the pages read (E4) ([123, NVIDIA Corporation, 2026](29_references.md#source-123)). The French competition authority recorded in 2024 stakeholder statements that CUDA "is predominant in LLM training" and that ROCm use "appears to be very marginal"; they are recorded views and not findings, and are two and a half years old ([193, Autorité de la concurrence, 2024](29_references.md#source-193)).

The measurement that most directly isolates software is two generations old. In December 2024 SemiAnalysis found that the MI300X, whose marketed BF16 peak (1,307 TFLOPS) and memory (192 GB) exceeded the H100's (989.5 TFLOPS, 80 GB), delivered about 620 TFLOP/s on matrix multiplication against about 720 for the NVIDIA parts. It found AMD's public stable PyTorch build "still broken" and concluded that "the CUDA moat has yet to be crossed" ([190, Patel et al., 2024](29_references.md#source-190)) ([43, NVIDIA, n.d.](29_references.md#source-43)) ([49, AMD, 2025](29_references.md#source-49)). On paper the AMD part was larger; delivered, it was smaller. The study cannot say how much of the difference is software and how much is the interaction of software with the hardware.

Software also changes results on unchanged hardware. NVIDIA reports "unverified" reruns on a newer stack that cut gpt-oss 20B training from 11.213 to 8.080 minutes and DLRMv4 from 2.829 to 1.628, factors of 1.39 and 1.74 (derived, E4) ([182, NVIDIA, 2026](29_references.md#source-182)), and software alone raising GB300 NVL72 throughput on Qwen3-VL by up to 1.6 times between rounds ([183, NVIDIA, 2026](29_references.md#source-183)). Intel reports gains of 36 and 27 per cent on gpt-oss-120B over its own v6.0 result "through software improvements alone" ([185, Intel, 2026](29_references.md#source-185)). InferenceX measured pre-release Rubin NVL72 at a peak P90 interactivity of 276 tokens per second per user against 172 for GB300 NVL72 on one engine, about 61 per cent more, but GB300 on the SGLang engine reached similar interactivity ([188, Shan et al., 2026](29_references.md#source-188)). NVIDIA's v6.1 post allows an arithmetic check: for the same 72-GPU racks it reports up to 2.5 times GB300 NVL72's throughput on DeepSeek-R1 and up to 3.7 times on Qwen3-VL ([183, NVIDIA, 2026](29_references.md#source-183)), while the per-GPU specification ratios are 2.3 (dense FP4) and 2.4 (bandwidth), derived. The first result matches the hardware ratios; the second exceeds both, so something else contributed: software, precision format or the benchmark's settings, undecomposed. It was a Preview submission and a vendor comparison against its own previous generation (E4).

### The case that the lead is architecture

Software parity does not give result parity. In InferenceX in February 2026, on one inference engine (SGLang) at FP8, the MI355X was "competitive" on performance per total cost of ownership with the B200, while NVIDIA's own engine on the B200 stayed ahead, and at FP4 with all optimisations the authors judged AMD "currently not competitive" ([187, Patel et al., 2026](29_references.md#source-187)). They put the main AMD problem down to the "composability" of software features, which is a software finding, but the same-engine result shows that the parts differ where the code path is shared. The source is partisan in tone and the data a snapshot.

Scale-up is hardware. The 72-GPU NVLink domain, with 13.4 TB of HBM and 130 TB/s, had no AMD counterpart before Helios, whose predecessor platform had an eight-GPU domain ([47, NVIDIA, n.d.](29_references.md#source-47)) ([48, AMD, 2026](29_references.md#source-48)). AMD says volume MI455X shipments began in the third quarter of 2026 and that deployments should increase substantially in the fourth ([166, AMD, 2026](29_references.md#source-166)). There is no independent measurement of Helios in the ledger, and AMD's own v6.1 claim of 95 per cent scaling efficiency at 72 GPUs is E4 ([178, AMD, 2026](29_references.md#source-178)).

Operators report that for mainstream work the software gap is narrower than the first case implies. CSC reports that standard PyTorch workloads run on ROCm on LUMI "usually with no code changes", that custom CUDA kernels were converted with HIPIFY, and that the communication library and attention kernel needed AMD-specific builds ([196, Hatanpää, 2024](29_references.md#source-196)). Oak Ridge reports 100 per cent weak scaling on 1,024 and 3,072 MI250X for models of 175 billion and one trillion parameters ([195, Dash et al., 2023](29_references.md#source-195)). These are feasibility results on vendor-supported public systems, not parity at equal cost, and neither measures effort. A peer-reviewed study of one blood-flow code ported from CUDA to SYCL, HIP and Kokkos reports "trade-offs between performance, portability, and development time" (one CFD code, not an AI workload) ([194, Martin et al., 2023](29_references.md#source-194)); no study found measures the effort of porting a production LLM stack. Last, the large FP64 systems are not CUDA-bound: of the four systems above JUPITER on the November 2026 list, two run AMD accelerators, one Intel Max GPUs and one custom processors ([168, TOP500, 2026](29_references.md#source-168)).

### Where the evidence leaves it

No study holds software constant across vendors at the current generation. The E1 measurements are snapshots from parties with a stake: SemiAnalysis had access and help from both vendors and sells cost models, the operators collaborate with vendors, and every vendor figure is E4. The evidence supports something narrower than either side claims. At specification parity the persistence of the lead points to software: the 2024 delivered-to-peak gap, the same-hardware gains and the Rubin result beyond the specification ratios. At rack scale in 2025 and 2026 the NVIDIA lead includes an architectural component, the 72-GPU domain, and AMD's equivalent had shipped for one quarter at the date of writing. The framework-level gap is shrinking (LUMI, Frontier), the feature-level gap in the inference engines is not yet (InferenceX), and the scale-up gap is being closed by shipment, which is *expected* on AMD's stated ramp ([166, AMD, 2026](29_references.md#source-166)) and unmeasured. The question is **open**; Chapter 12 returns to portability with a test a buyer can run.

## 7. Europe first

### What is installed

European public GPU capacity runs on parts from two vendors, NVIDIA and AMD. On the TOP500 of November 2026 JUPITER Booster at Jülich is at rank 5 with NVIDIA GH200 Superchips and 1.000 EFLOP/s on HPL, a figure TOP500 describes as the first European exascale system on that measure ([168, TOP500, 2026](29_references.md#source-168)) ([199, TOP500.org, 2026](29_references.md#source-199)); EuroHPC puts the Booster at about 24,000 GH200 Superchips, inaugurated in September 2025 ([201, EuroHPC JU, 2025](29_references.md#source-201)). LUMI at CSC in Finland runs 2,978 GPU nodes of four MI250X, 11,912 modules (derived), and reaches 379.70 PFLOP/s ([169, LUMI, 2026](29_references.md#source-169)). Table 8 lists the GPU systems of the list that are in Europe, with the limits of the measure.

**Table 8: European GPU systems on the TOP500 list of November 2026**

| System (operator, country) | Accelerator | HPL Rmax (PFLOP/s) | Rank | Source |
|---|---|---|---|---|
| JUPITER Booster (EuroHPC, Jülich, Germany) | NVIDIA GH200 | 1,000.0 | 5 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| HPC7 (Eni, Italy) | AMD MI300A | 571.5 | 6 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| HPC6 (Eni, Italy) | AMD MI250X | not recorded | 8 | ([168, TOP500, 2026](29_references.md#source-168)) |
| Alps (CSCS, Switzerland, not an EU state) | NVIDIA GH200 | 434.9 | 10 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| LUMI (EuroHPC, CSC, Finland) | AMD MI250X | 379.7 | 11 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| Leonardo (EuroHPC, CINECA, Italy) | NVIDIA A100 SXM4 64 GB | 241.2 | 13 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| ISEG2 (Nebius, Netherlands) | NVIDIA H200 SXM5 141 GB | 202.4 | 17 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| MareNostrum 5 ACC (EuroHPC, BSC, Spain) | NVIDIA H100 64 GB | 175.3 | 18 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| Gefion (Danish Centre for AI Innovation) | NVIDIA DGX H100 | 66.6 | 46 | ([199, TOP500.org, 2026](29_references.md#source-199)) |
| LISA (EuroHPC, CINECA, Italy) | NVIDIA H100 | 56.9 | 49 | ([199, TOP500.org, 2026](29_references.md#source-199)) |

HPL is FP64 dense linear algebra, the Rmax is submitted by sites and checked by TOP500, and the boundary of the reported power is as submitted; none of it measures FP8 or BF16 throughput, and accelerator counts are not on the list page. LISA is the AI-oriented upgrade of Leonardo, with 166 eight-way GPU servers, 1,328 GPUs, a budget of EUR 50 million and an inauguration on 11 June 2026; EuroHPC calls it its first partition designed for AI workloads, and the GPU model comes from the list and not from the funder's page ([203, EuroHPC JU, 2026](29_references.md#source-203)) ([202, EuroHPC JU, 2026](29_references.md#source-202)). A January 2026 EuroHPC slide deck, dated from its file name, counts 30,324 GPUs in EuroHPC systems (A100, H100, H200 and MI250X) and a further 27,104 GH200 "coming soon", without saying whether the second count is of GPUs or Superchips ([204, Axner & L. (EuroHPC Joint Undertaking), 2026](29_references.md#source-204)).

Commercial capacity is documented mostly by its operators. Deutsche Telekom's Industrial AI Cloud in Munich was launched on 4 February 2026 with "nearly 10,000" Blackwell GPUs (DGX B200 and RTX PRO Server parts) and "up to 0.5 ExaFLOPS" at an unstated precision (E4) ([207, Deutsche Telekom, 2026](29_references.md#source-207)); in November it reported the first expansion stage at capacity, planned B300 systems and expansion to 20 MW, with a PUE of 1.2 at an unstated boundary (E4) ([208, Deutsche Telekom, 2026](29_references.md#source-208)). An NVIDIA blog reports a Mistral data centre of 44 MW "already operational with 18,000 NVIDIA GB200 systems" ([209, NVIDIA, 2026](29_references.md#source-209)); "systems" is not defined, and the figure is not used further. No primary document on allocation or lead times for European customers was found, and the chapter states none.

### What is expected

All of the following are *expected*, with the owner named, and none is installed. EuroHPC signed a contract with Bull for LUMI-AI at CSC on 31 August 2026, with a budget of EUR 387.8 million shared equally between EuroHPC and the LUMI AI Factory consortium and installation and availability "in 2027" ([170, EuroHPC JU, 2026](29_references.md#source-170)); AMD says EuroHPC selected the MI430X and that the system is planned to come online in the second half of 2027 ([166, AMD, 2026](29_references.md#source-166)). EuroHPC expects the first compute racks of Alice Recoque, the second European exascale system, at TGCC in France in 2027 ([202, EuroHPC JU, 2026](29_references.md#source-202)); AMD's FAQ lists it and Herder at HLRS as MI430X sites, which the procurement documents were not opened to confirm ([165, AMD, 2026](29_references.md#source-165)). The Mimer AI Factory at Linköping, Sweden, has a EUR 29.76 million contract with Bull, signed on 21 April 2026 and shared equally between EuroHPC and the Swedish Research Council; its GPU model and count are not published ([205, EuroHPC JU, 2026](29_references.md#source-205)). The January 2026 deck counts 19 AI Factory sites and 13 antennas, expects "around 25 000 advanced AI processors" at the largest, and states investment of about EUR 10 billion for 2021 to 2027 ([204, Axner & L. (EuroHPC Joint Undertaking), 2026](29_references.md#source-204)).

The AI Gigafactories call was launched by EuroHPC on 30 July 2026 for up to seven gigafactories in at least seven member states, each with "a very large number of state-of-the-art AI processors", selection expected in early 2027 and operation within 18 months of it, under Council Regulation (EU) 2026/150 ([103, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-103)). The call page showed "Open" on 2026-12-04 although the notice gave a deadline of 12 November 2026; the reason, possibly an extension, was reported only in sources not opened. A law firm's memorandum gives minimum capacities in H100 equivalents (25,000 and 75,000 for Lot 1, 40,000 and 100,000 for Lot 2) and says tenderers are "encouraged to consider gradually integrating European sovereign hardware during Phase 2" ([206, Sullivan & Cromwell LLP, 2026](29_references.md#source-206)); it is a secondary summary (E5) and not the tender text. No gigafactory has been selected, and all of it is *expected*.

### Export controls: what this chapter does and does not establish

The US Bureau of Industry and Security announced on 13 May 2025 the rescission of the AI Diffusion Rule and a replacement to follow ([198, BIS, 2025](29_references.md#source-198)); an interim final rule, 91 FR 74970, effective on 19 November 2026, formally removes it ([197, BIS, 2026](29_references.md#source-197)). Its new section 744.24 requires a licence for listed items, including ECCN 3A090 other than 3A090.c and 4A090, where the exporter knows the destination is a data centre giving companies headquartered in Macau or Country Group D:5 access to more than 12,000,000 "aggregate TPP", the rule's own measure defined in the ECCN notes. It also requires a licence for advanced semiconductors to or within Indonesia, Malaysia, Singapore, Brazil and Thailand, with an exclusion for consignees headquartered in the United States that follow the reporting requirements, and sets case-by-case review for some destinations at thresholds that include a total DRAM bandwidth of 6,500 GB/s ([197, BIS, 2026](29_references.md#source-197)). No EU member state is named in those paragraphs. That does not show that no licence is needed for a European destination, because the rule's other provisions and Supplement No. 1 to Part 740 were not read in full. The chapter therefore does not say that European customers are licence-free and does not summarise the framework from memory. *AI Export Control* (Chapter 6, on what is controlled, and Chapter 8, on services and remote access) is the reference ([8, Nordqvist, 2026](29_references.md#source-8)), and an organisation's own export-control register is where the instrument belongs.

## What this means

The conclusions below are the book's own, drawn from the evidence above and not findings of any source. They rest on evidence graded E3 to E5 in this chapter.

1. **Buy on memory and scope, not on peak.** For W3 the single-stream bound is bandwidth over weight bytes, and the batch that reaches the arithmetic peak has stayed in the hundreds. A requirement names HBM capacity and bandwidth at the stated precision before it names FLOPS, and treats a bare peak as a specification of the part and not a result. This is consistent with **T2**, which Chapter 15 tests against the ledger.
2. **Ask which kind of step a generation is.** The steps since 2023 are memory-led (H200, MI325X, B300) or precision-led. A memory-bound workload gains from the first and little from the second, and the reverse holds for a compute-bound one. This is the evidence for **T0** that the limit inside the GPU moved from L1 to L2, on E3 specifications and E5 arithmetic, open to an E1 measurement at one model and latency.
3. **Plan the facility for a range.** Module power rose from 300 W in 2017 to 1,400 W in 2025 (Table 7), and Chapter 16 reports rack specifications of about 120 kW (GB200 NVL72), 135 kW (GB300 NVL72) and up to 227 kW (Vera Rubin NVL72, MaxP). Buildings are slower than the vendor cadence of chips: the site and the power are decided before the chip, and a facility has to be designed for a range of rack powers, which is **T3**, tested in Part V.
4. **Price the software dependency and test it.** The dependency is documented (HIP is not a drop-in replacement, ROCm lists the parts it supports) and the cost of removing it is not measured. **T5** is neither weakened nor confirmed here. A portability test with exit conditions is the cheapest way to turn the question into evidence (Chapter 12).
5. **A general-purpose GPU is no longer one part.** A European buyer who needs simulation specifies FP64 and notes that the AMD part built for it, the MI430X, is expected in 2027.
6. **European public GPU capacity rests on two vendors, and the next step is on the order books.** NVIDIA and AMD are both present in the systems of Table 8. The next large AMD-based system and the AI Gigafactories are expected, and the evidence does not establish allocation or export-control status for European customers. A programme that depends on a date in 2027 depends on a vendor's statement.

### Across the usage modes

The demand side of GPU hardware by usage mode is the book's reading of the series' modes. The chapter's evidence quantifies none of them; Chapters 14 and 15 do.

| Usage mode | Dominant GPU workload | What the generation record implies |
|---|---|---|
| **Mode 0 Ambient AI** | Mostly W5 Perceive at the edge | Little data-centre GPU time; the limit is not the data-centre GPU (Chapter 7). |
| **Mode 1 Conversational assistants** | W2 and W3 at interactive latency, short to medium context | The batch-1 decode bound and HBM capacity for concurrent users matter more than peak FLOPS. |
| **Mode 2 Embedded workplace assistants** | W2 and W3 with retrieval (W4), steady daytime load | As Mode 1, with a fixed estate that is busy in business hours only. |
| **Mode 3 Agentic work tools** | W2-heavy: long contexts and repeated tool loops | Capacity for long contexts and prompt reuse: the spare-HBM column of Table 6. |
| **Mode 4 Built AI applications** | W2 and W3 at volume, some W1 fine-tuning | A choice among SKUs on the ledger and the portability test of Chapter 12. |
| **Mode 5 Autonomous production agents** | Sustained W2 and W3, many concurrent streams | High batch is available, so the compute-bound regime matters; rack power and the facility bind first. |

### Nordvik Region and Hansa Mutual

*Illustrative, and consistent with `docs/EXAMPLE_ORGANISATIONS.md`; the figures of this chapter are inputs and not the organisations' own.*

**Nordvik Region** has no data centre of its own and runs on a regional shared-services platform and a public cloud contract, so its interactive assistants (W2 and W3) are served from cloud GPU instances. From this chapter it takes a requirement and not a product: every offer states, per instance, the GPU SKU, the HBM in GB, the precision, the dense or sparse basis of any throughput figure and the scope. The hardware demand profile below records it. The simulation and model development of the Analytics and Optimisation Unit use a national or EuroHPC allocation, where FP64 throughput matters and not the low-precision peak; the Swedish AI Factory Mimer at Linköping publishes no GPU model (section 7).

```yaml
record: HWD-NR-0401
status: illustrative
organisation: Nordvik Region
as_of: 2026-12-04
workloads:
  - {class: W2, latency: interactive, use: citizen assistant}
  - {class: W3, latency: interactive, use: citizen assistant}
  - {class: W4, latency: batch, use: retrieval over records}
offer_must_state:
  gpu_sku: required
  hbm_gb: required
  precision: [FP16, FP8]
  throughput_basis: dense
  scope: per_gpu
  page_date_and_status: required
evidence_required:
  minimum_grade_for_shortlist: E3
  measured_before_award: "own test at stated model, context and latency, or an Available-category MLPerf result"
simulation_work:
  route: national_or_eurohpc_allocation
  figure_that_matters: FP64
```

**Hansa Mutual** runs commercial cloud inside the Union for its claims and underwriting assistants, colocation space in Germany for a fixed inference estate serving regulated workloads, and a research cluster. Two consequences follow. The colocation estate is where the power question of section 5 bites: for a GB200 NVL72-class rack the specification is about 120 kW and Chapter 16 reports higher figures for later racks, none measured in service and none published for Helios, so the contract needs a stated range and not a point (Chapters 16 and 17). The compute that entities outside the Union use sits in a separate arrangement under export-control review, as the profile says; the register should record interim final rule 91 FR 74970 as a source, with an owner who reads it against *AI Export Control* (Chapter 6), and should record no destination as licence-free on the strength of this chapter.

## Summary

This chapter followed the GPU from Volta to Rubin, with the AMD and Intel parts beside it. It concerns **L1 Silicon**, **L2 Memory** and **L3 Interconnect** and the workload classes **W1 Train**, **W2 Prefill** and **W3 Decode**. A GPU runs warps of 32 threads on streaming multiprocessors, with tensor cores as the unit of work; it suits regular, dense work and is poor at divergent control flow, at low-batch decode and, in the latest parts, at FP64. Nearly every product figure is an E3 specification or an E4 vendor claim, delivered fractions of peak in independent measurements lie between about 40 and 75 per cent, and Rubin's 50 PFLOPS is a sparse specification that is not comparable with Blackwell's dense figures.

**T0**, that the binding constraint moves, is supported inside the GPU: at constant precision the ratio of arithmetic to bandwidth rose to Hopper and has been flat since, recent steps are memory-led, and the unit moved to the rack. Whether the facility binds there is, as Chapter 16 reads it, an expectation and not measured here. The support is E3 and E5 and awaits E1 measurement. **T1**, that fit beats rank, is open from this chapter alone: the GPU's fit for W1 and W2 and conditional fit for W3 is shown, and the comparison with other architectures belongs to Chapters 5, 6 and 14. **T2**, that the token ledger is the unit, is consistent with this chapter and not tested by it: peaks differ within one vendor's pages by sparsity, SKU, scope and date, the benchmark rules forbid the comparisons that peaks invite, and delivered fractions are well under peak. No ranking by peak is compared here with a ranking by cost per token; Chapter 15 makes that test. **T5**, that dependency is an architectural risk, is open: the software dependency is documented, its cost is not measured, and the export-control position for Europe was not established.

The strongest counter-position, that the lead is mainly software, is neither confirmed nor refuted. Software explains the persistence of the lead at specification parity and the gains on unchanged hardware; architecture, above all the 72-GPU scale-up domain, explains the rack-scale lead until AMD's equivalent is measured. Chapter 5 turns to the accelerators that gave up generality for dense matrix work: the TPU and the custom ASICs of the hyperscalers.

## Sources

1. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([8, Nordqvist, 2026](29_references.md#source-8))
2. **NVIDIA Corporation (2017).** *NVIDIA Tesla V100 GPU Architecture: the world's most advanced data center GPU* (white paper WP-08608-001_v1.1, August 2017). NVIDIA. ([87, NVIDIA, 2017](29_references.md#source-87))
3. **NVIDIA Corporation (2020).** *NVIDIA A100 Tensor Core GPU Architecture: unprecedented acceleration at every scale* (white paper V1.0). NVIDIA. ([94, NVIDIA, 2020](29_references.md#source-94))
4. **NVIDIA Corporation (2020).** *NVIDIA's New Ampere Data Center GPU in Full Production* (press release, 14 May 2020). NVIDIA Newsroom. ([95, NVIDIA, 2020](29_references.md#source-95))
5. **NVIDIA Corporation (n.d.).** *NVIDIA A100 Tensor Core GPU* (product page with specification table for the A100 80GB). NVIDIA. ([144, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-144))
6. **NVIDIA Corporation (2017).** *Top AI Researchers Receive First NVIDIA Tesla V100s* (NVIDIA Technical Blog, 24 July 2017). NVIDIA. ([145, NVIDIA Corporation, 2017](29_references.md#source-145))
7. **Andersch, M., Palmer, G., Krashinsky, R., Stam, N., Mehta, V., Brito, G. and Ramaswamy, S. (2022).** *NVIDIA Hopper Architecture In-Depth* (NVIDIA Technical Blog, 22 March 2022). NVIDIA. ([146, Andersch et al., 2022](29_references.md#source-146))
8. **NVIDIA Corporation (n.d.).** *NVIDIA H100 Tensor Core GPU* (product page with specification table). NVIDIA. ([43, NVIDIA, n.d.](29_references.md#source-43))
9. **NVIDIA Corporation (2023).** *NVIDIA Hopper GPUs Expand Reach as Demand for AI Grows* (press release, 21 March 2023). NVIDIA Newsroom. ([147, NVIDIA Corporation, 2023](29_references.md#source-147))
10. **NVIDIA Corporation (n.d.).** *NVIDIA H200 Tensor Core GPU* (product page with specification table). NVIDIA. ([148, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-148))
11. **NVIDIA Corporation (2023).** *NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform* (press release, 13 November 2023). NVIDIA Newsroom. ([119, NVIDIA, 2023](29_references.md#source-119))
12. **NVIDIA Corporation (n.d.).** *NVIDIA HGX Platform* (specification table for HGX B300 and HGX B200). NVIDIA. ([44, NVIDIA, n.d.](29_references.md#source-44))
13. **NVIDIA Corporation (n.d.).** *NVIDIA DGX B200* (product page with specification table). NVIDIA. ([45, NVIDIA, n.d.](29_references.md#source-45))
14. **NVIDIA Corporation (n.d.).** *NVIDIA GB200 NVL72* (product page with specification table). NVIDIA. ([47, NVIDIA, n.d.](29_references.md#source-47))
15. **NVIDIA Corporation (2026).** *DGX GB200 and DGX GB300 User Guide: Hardware overview* (page last updated 17 September 2026). NVIDIA Docs. ([149, NVIDIA Corporation, 2026](29_references.md#source-149))
16. **Aubrey, K. and Stam, N. (2025).** *Inside NVIDIA Blackwell Ultra: the chip powering the AI factory era* (NVIDIA Technical Blog, 22 August 2025, updated 24 September 2025). NVIDIA. ([150, Aubrey & K. and Stam, 2025](29_references.md#source-150))
17. **NVIDIA Corporation (n.d.).** *NVIDIA GB300 NVL72* (product page with specification table). NVIDIA. ([151, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-151))
18. **NVIDIA Corporation (2017).** *NVIDIA Launches Revolutionary Volta GPU Platform, Fueling Next Era of AI and High Performance Computing* (press release, 10 May 2017). NVIDIA Newsroom. ([88, NVIDIA, 2017](29_references.md#source-88))
19. **NVIDIA Corporation (2025).** *NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025* (press release, 26 February 2025). NVIDIA Newsroom. ([152, NVIDIA Corporation, 2025](29_references.md#source-152))
20. **NVIDIA Corporation (n.d.).** *NVIDIA Vera Rubin NVL72* (product page with specification table, HTML version). NVIDIA. ([153, NVIDIA Corporation (undated & page current at retrieval), n.d.](29_references.md#source-153))
21. **Aubrey, K. (2026).** *Inside the NVIDIA Rubin Platform: Six New Chips, One AI Supercomputer* (NVIDIA Technical Blog, 5 January 2026, updated 16 March 2026). NVIDIA. ([154, Aubrey, 2026](29_references.md#source-154))
22. **NVIDIA Corporation (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027* (press release, 17 November 2026). NVIDIA Investor Relations. ([125, NVIDIA, 2026](29_references.md#source-125))
23. **Super Micro Computer, Inc. (2026).** *NVIDIA Vera Rubin NVL72 (SRS-VR-NVL72) datasheet.* Supermicro. ([155, Super Micro Computer & Inc, 2026](29_references.md#source-155))
24. **NVIDIA Corporation (2026).** *CUDA Programming Guide, v13.5: 1.2 Programming Model* (last updated 31 October 2026). NVIDIA Docs. ([156, NVIDIA Corporation, 2026](29_references.md#source-156))
25. **NVIDIA Corporation (2026).** *CUDA Programming Guide, v13.5: Compute Capabilities* (appendix, last updated 31 October 2026). NVIDIA Docs. ([157, NVIDIA Corporation, 2026](29_references.md#source-157))
26. **AMD (2026).** *AMD Instinct MI355X GPU* (product brief). Advanced Micro Devices, Inc. ([48, AMD, 2026](29_references.md#source-48))
27. **AMD (2026).** *AMD Instinct MI350X GPU* (product brief). Advanced Micro Devices, Inc. ([158, AMD, 2026](29_references.md#source-158))
28. **AMD (2025).** *AMD Instinct MI300X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([49, AMD, 2025](29_references.md#source-49))
29. **AMD (2025).** *AMD Instinct MI300A APU* (data sheet). Advanced Micro Devices, Inc. ([159, AMD, 2025](29_references.md#source-159))
30. **AMD (2025).** *AMD Instinct MI325X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([160, AMD, 2025](29_references.md#source-160))
31. **AMD (2026).** *AMD Instinct MI250X Accelerators* (product page with specifications). Advanced Micro Devices, Inc. ([161, AMD, 2026](29_references.md#source-161))
32. **AMD (2026).** *Introducing AMD CDNA 5 Architecture: Enabling the Future of Frontier AI With the AMD Helios Rackscale Solution* (white paper). Advanced Micro Devices, Inc. ([162, AMD, 2026](29_references.md#source-162))
33. **AMD (2026).** *AMD Helios Rack-Scale Solution* (brochure). Advanced Micro Devices, Inc. ([163, AMD, 2026](29_references.md#source-163))
34. **AMD (2026).** *AMD Instinct MI455X GPUs* (product page with specifications, launch date 23 July 2026). Advanced Micro Devices, Inc. ([164, AMD, 2026](29_references.md#source-164))
35. **AMD (2026).** *AMD Instinct MI430X GPUs* (product page). Advanced Micro Devices, Inc. ([165, AMD, 2026](29_references.md#source-165))
36. **AMD (2026).** *AMD Third Quarter 2026 Financial Results: Prepared Remarks* (3 November 2026). Advanced Micro Devices, Inc. ([166, AMD, 2026](29_references.md#source-166))
37. **AMD (2023).** *AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD Instinct MI300 Series* (press release, 6 December 2023). Advanced Micro Devices, Inc. ([136, AMD, 2023](29_references.md#source-136))
38. **AMD (2024).** *AMD Delivers Leadership AI Performance with AMD Instinct MI325X Accelerators* (press release, 10 October 2024). Advanced Micro Devices, Inc. ([167, AMD, 2024](29_references.md#source-167))
39. **AMD (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025* (press release, 12 June 2025). Advanced Micro Devices, Inc. ([137, AMD, 2025](29_references.md#source-137))
40. **TOP500 (2026).** *TOP500 List, November 2026 (68th edition)* . TOP500.org. ([168, TOP500, 2026](29_references.md#source-168))
41. **LUMI (2026).** *GPU nodes - LUMI-G* (LUMI documentation). CSC and the LUMI consortium. ([169, LUMI, 2026](29_references.md#source-169))
42. **EuroHPC Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Deploy the LUMI-AI Supercomputer* (press release, 31 August 2026). EuroHPC JU. ([170, EuroHPC JU, 2026](29_references.md#source-170))
43. **Intel (2025).** *Intel Gaudi 3 AI Accelerator White Paper* (technical paper, V1 Rev. 2, March 2025). Intel Corporation. ([171, Intel, 2025](29_references.md#source-171))
44. **Kaplan, R. (2024).** *Intel Gaudi 3 AI Accelerator* (Hot Chips 2024 presentation, August 2024). Intel Corporation. ([172, Kaplan, 2024](29_references.md#source-172))
45. **Intel (2025).** *CEO/CFO Earnings Call Comments, Q4 and full-year 2024* (prepared remarks of interim co-CEOs Holthaus and Zinsner, 30 January 2025). Intel Corporation. ([173, Intel, 2025](29_references.md#source-173))
46. **Mohan, S. and Jiang, H. (2026).** *Crescent Island: GPU Designed for Agentic AI Inference* (Hot Chips 2026 presentation, August 2026). Intel Corporation. ([174, Mohan & S. and Jiang, 2026](29_references.md#source-174))
47. **Intel (2026).** *Intel Accelerates Open Infrastructure for the Agentic AI Era* (newsroom article, OCP Global Summit, October 2026; the page shows no date). Intel Corporation. ([175, Intel, 2026](29_references.md#source-175))
48. **Intel (2025).** *IBM Cloud is First Service Provider to Deploy Intel Gaudi 3* (newsroom article, 1 May 2025). Intel Corporation. ([176, Intel, 2025](29_references.md#source-176))
49. **Intel (2026).** *Intel Data Center GPU Max 1550: Product Specifications* (ARK). Intel Corporation. ([177, Intel, 2026](29_references.md#source-177))
50. **AMD (2026).** *AMD Delivers Its Broadest MLPerf Inference 6.1 Submission* (blog, 16 September 2026). Advanced Micro Devices, Inc. ([178, AMD, 2026](29_references.md#source-178))
51. **MLCommons (2026).** *New MLPerf Inference v6.1 benchmark results* (published 16 September 2026). MLCommons Association. ([34, MLCommons, 2026](29_references.md#source-34))
52. **MLCommons (2026).** *MLPerf Training v6.1 results* (published 16 November 2026). MLCommons Association. ([35, MLCommons, 2026](29_references.md#source-35))
53. **MLCommons (2026).** *MLPerf Inference rules (inference_rules.adoc), inference_policies repository.* MLCommons Association. ([29, MLCommons, 2026](29_references.md#source-29))
54. **MLCommons (2026).** *MLPerf submission rules (submission_rules.adoc), policies repository.* MLCommons Association. ([31, MLCommons, 2026](29_references.md#source-31))
55. **MLCommons (2026).** *MLPerf Results Messaging Guidelines.* MLCommons Association. ([181, MLCommons, 2026](29_references.md#source-181))
56. **NVIDIA (2026).** *NVIDIA Vera Rubin NVL72 achieves up to 2x Blackwell Ultra performance in MLPerf Training v6.1* (16 November 2026). NVIDIA Technical Blog. ([182, NVIDIA, 2026](29_references.md#source-182))
57. **NVIDIA (2026).** *NVIDIA Vera Rubin NVL72 delivers leading performance in MLPerf Inference v6.1 debut* (16 September 2026). NVIDIA Blog. ([183, NVIDIA, 2026](29_references.md#source-183))
58. **Intel (2026).** *Intel software optimizations boost AI inference in MLPerf v6.1.* Intel Newsroom. ([185, Intel, 2026](29_references.md#source-185))
59. **AMD (2026).** *AMD Instinct GPUs MLPerf Inference v6.0 submission.* ROCm Blogs, Advanced Micro Devices. ([186, AMD, 2026](29_references.md#source-186))
60. **SemiAnalysis (2026).** *InferenceX (formerly InferenceMAX): open-source continuous inference benchmark, repository README.* GitHub, SemiAnalysisAI. ([37, SemiAnalysis, 2026](29_references.md#source-37))
61. **Patel, D., Quilici, C., Shan, B. et al. (2026).** *InferenceX v2: NVIDIA Blackwell vs AMD vs Hopper* (16 February 2026). SemiAnalysis. ([187, Patel et al., 2026](29_references.md#source-187))
62. **Shan, B., Ibarra, A., Quilici, C. et al. (2026).** *Vera Rubin NVL72 agentic inference* (14 September 2026). SemiAnalysis. ([188, Shan et al., 2026](29_references.md#source-188))
63. **Patel, D., Nishball, D. and Knuhtsen, R. (2024).** *MI300X vs H100 vs H200 benchmark part 1: training, CUDA moat still alive* (22 December 2024). SemiAnalysis. ([190, Patel et al., 2024](29_references.md#source-190))
64. **AMD (2026).** *ROCm system requirements (Linux): supported GPUs and operating systems.* ROCm Documentation, Advanced Micro Devices. ([191, AMD, 2026](29_references.md#source-191))
65. **AMD (2026).** *What is HIP?* HIP Documentation, Advanced Micro Devices. ([192, AMD, 2026](29_references.md#source-192))
66. **NVIDIA Corporation (2026).** *Annual report on Form 10-K for the fiscal year ended 25 January 2026.* U.S. Securities and Exchange Commission. ([123, NVIDIA Corporation, 2026](29_references.md#source-123))
67. **Autorité de la concurrence (2024).** *Opinion 24-A-05 of 28 June 2024 on the competitive functioning of the generative artificial intelligence sector* (English translation; only the French version is authentic). Autorité de la concurrence. ([193, Autorité de la concurrence, 2024](29_references.md#source-193))
68. **Martin, A., Liu, G., Ladd, W., Lee, S., Gounley, J. P., Vetter, J. S., Patel, S., Rizzi, S., Mateevitsi, V., Insley, J. and Randles, A. (2023).** *Performance evaluation of heterogeneous GPU programming frameworks for hemodynamic simulations.* In: Proceedings of the SC '23 Workshops, ACM, pp. 1126-1137. DOI 10.1145/3624062.3624188. ([194, Martin et al., 2023](29_references.md#source-194))
69. **Dash, S., Lyngaas, I., Yin, J., Wang, X., Egele, R., Cong, G., Wang, F. and Balaprakash, P. (2023).** *Optimizing distributed training on Frontier for large language models.* arXiv:2312.12705 (v1 20 December 2023; later presented at ISC High Performance 2024, venue per search result only). ([195, Dash et al., 2023](29_references.md#source-195))
70. **Hatanpää, V. (2024).** *Scaling the pre-training of large language models of 100B parameters to thousands of AMD MI250X GPUs on LUMI* (10 January 2024). CSC, LUMI Supercomputer. ([196, Hatanpää, 2024](29_references.md#source-196))
71. **Bureau of Industry and Security, U.S. Department of Commerce (2026).** *Addressing Remote Access to Advanced Semiconductors (interim final rule, 91 FR 74970, document 2026-23529).* Federal Register, 19 November 2026. ([197, BIS, 2026](29_references.md#source-197))
72. **Bureau of Industry and Security, U.S. Department of Commerce (2025).** *Department of Commerce Announces Rescission of Biden-Era Artificial Intelligence Diffusion Rule, Strengthens Chip-Related Export Controls.* BIS press release, 13 May 2025. ([198, BIS, 2025](29_references.md#source-198))
73. **TOP500.org (2026).** *TOP500 List, November 2026 (68th edition), ranks 1 to 100.* TOP500.org. ([199, TOP500.org, 2026](29_references.md#source-199))
74. **EuroHPC Joint Undertaking (2025).** *JUPITER officially propels Europe into the exascale era.* EuroHPC JU news, 17 November 2025. ([201, EuroHPC JU, 2025](29_references.md#source-201))
75. **EuroHPC Joint Undertaking (2026).** *EuroHPC supercomputers confirm Europe's strong position in global rankings, as preparations advance for the next generation of computing.* EuroHPC JU news, 16 November 2026. ([202, EuroHPC JU, 2026](29_references.md#source-202))
76. **EuroHPC Joint Undertaking (2026).** *Inauguration of SOL, a new quantum computer, together with LISA, the upgrade of the Leonardo supercomputer.* EuroHPC JU news, 11 June 2026. ([203, EuroHPC JU, 2026](29_references.md#source-203))
77. **Axner, L. (EuroHPC Joint Undertaking) (2026).** *AI Factories update: EuroHPC AIF infrastructure and services* (slide deck, file dated 2026-01-15). European Economic and Social Committee. ([204, Axner & L. (EuroHPC Joint Undertaking), 2026](29_references.md#source-204))
78. **EuroHPC Joint Undertaking (2026).** *EuroHPC JU signs contract to deploy a new AI-optimised supercomputer in Sweden.* EuroHPC JU news, 21 April 2026. ([205, EuroHPC JU, 2026](29_references.md#source-205))
79. **EuroHPC Joint Undertaking (2026).** *The EuroHPC Joint Undertaking launches the AI Gigafactories Call.* EuroHPC JU news, 30 July 2026. ([103, European High Performance Computing Joint Undertaking, 2026](29_references.md#source-103))
80. **Sullivan & Cromwell LLP (2026).** *EuroHPC Joint Undertaking Launches AI Gigafactories Call.* Client memorandum, 8 October 2026 (secondary summary of the tender documents). ([206, Sullivan & Cromwell LLP, 2026](29_references.md#source-206))
81. **Deutsche Telekom AG (2026).** *Germany's first AI factory for industry officially goes into operation in Munich.* Telekom media information, 4 February 2026. ([207, Deutsche Telekom, 2026](29_references.md#source-207))
82. **Deutsche Telekom AG (2026).** *AI demand rises: Deutsche Telekom expands AI factory in Munich.* Telekom media information, 9 November 2026. ([208, Deutsche Telekom, 2026](29_references.md#source-208))
83. **NVIDIA (2026).** *France Advances Europe's AI Future With NVIDIA Technologies.* NVIDIA blog, 17 June 2026. ([209, NVIDIA, 2026](29_references.md#source-209))
84. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783v3, 23 November 2024. ([15, Llama Team, 2024](29_references.md#source-15))
85. **Narayanan, D., Shoeybi, M., Casper, J. et al. (2021).** *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM.* arXiv:2104.04473. ([210, Narayanan et al., 2021](29_references.md#source-210))
86. **Pope, R., Douglas, S., Chowdhery, A. et al. (2023).** *Efficiently Scaling Transformer Inference.* Proceedings of Machine Learning and Systems 5 (MLSys 2023) (arXiv:2211.05102). ([12, Pope et al., 2022](29_references.md#source-12))
87. **Yuan, Z., Shang, Y., Zhou, Y. et al. (2024).** *LLM Inference Unveiled: Survey and Roofline Model Insights.* arXiv:2402.16363v6, 1 May 2024 (preprint). ([211, Yuan et al., 2024](29_references.md#source-211))
88. **Lindholm, E., Nickolls, J., Oberman, S. and Montrym, J. (2008).** *NVIDIA Tesla: A Unified Graphics and Computing Architecture.* IEEE Micro 28(2), 39-55. ([80, Lindholm et al., 2008](29_references.md#source-80))
89. **NVIDIA (2026).** *CUDA Programming Guide, v13.5 (last updated 31 October 2026), section 3.2.2.1 SIMT Execution Model.* NVIDIA Corporation. ([212, NVIDIA, 2026](29_references.md#source-212))
