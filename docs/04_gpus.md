# GPUs: the general-purpose parallel engine {#gpus}

The graphics processing unit (GPU) is the accelerator on which most AI work runs today and the one against which every other architecture in Part II is measured. This chapter concerns three of the book's five layers: **L1 Silicon** (the streaming multiprocessor and its tensor cores), **L2 Memory** (the high-bandwidth memory on the package) and **L3 Interconnect** (the scale-up links that make eight or seventy-two GPUs behave as one device). It meets **L4 Facility** only through the power a rack draws (Chapters 16 and 17). It concerns the workload classes **W1 Train**, **W2 Prefill** and **W3 Decode** and holds no token ledger (Chapter 15). Nearly every product figure is **E3 Vendor specification** or **E4 Vendor-reported result**. Of the book's claims, the chapter tests **T0** (the binding constraint moves) for the balance of a single part and for W3 only, supplies the GPU side of **T1** (fit beats rank), which Chapters 5, 6 and 14 complete, motivates **T2** (the token ledger is the unit) without testing it, and bears in part on **T3** (buildings are slower than chips) and **T5** (dependency is an architectural risk). Every fact is as of 2026-12-04.

*Research question: What can a buyer in December 2026 conclude from E1 to E4 evidence about the sources of the GPU's lead, architecture (L1 to L3) or software and ecosystem, and what cannot be concluded?*

*Answer in brief: Three things can be concluded and one cannot. The architecture fits dense, regular work (W1, W2) and fits W3 only above a batch of roughly 200 to 450 concurrent streams per GPU at FP8 (derived). The ratio of peak arithmetic to memory bandwidth rose from Volta to Hopper and again on the Rubin page figures, so decode below that batch is limited by memory; W1 and deployments are not decided here. Specification figures differ with sparsity, SKU, scope and date, and delivered figures are lower: 47 to 73 per cent in one 2024 matrix-multiply study, 38 to 52 per cent for end-to-end training in three runs. What cannot be concluded is how much of the lead is architecture and how much software at the current generation: the one independent study, at 2024 parity, points to software; at rack scale the lead has an architectural component; no current-generation cross-vendor study at fixed code and precision was found.*

![GPU generations from Volta to Rubin and the layer each step changed](images/diagram_04_gpu_generations_and_constraint.png)

<!-- Diagram brief for the graphic designer: one top-to-bottom flow of at most 10 boxes: V100 and A100, H100 and H200, B200 and B300, Rubin, with the AMD line (MI300X, MI355X, MI455X) beside it; each step tagged with the layer the step changed on the chapter's reading of the specifications (L1 Silicon, L2 Memory, L3 Interconnect); the Rubin L4 tag is the book's expectation, not a finding; labels at most 7 words, no figures. -->

*Figure 4.1: Data-centre GPU generations and the layer each step changed, on the chapter's reading of the specifications. The L4 tag at Rubin is the book's expectation, resting on Chapters 16 and 17, not a finding of this chapter.*

## The argument in seven propositions

Each proposition is supported in the section named and traced in `research/trace_04.md`.

1. **The architecture (section 1).** A GPU runs regular, dense work (W1, W2) at high efficiency and W3 only above a batch of roughly 200 to 450 streams per GPU at FP8; it is poor at divergent control flow and, in the latest AI-oriented parts, at double precision.
2. **The balance of the part (sections 2 and 4).** The ratio of dense peak arithmetic to memory bandwidth rose from 139 to 295 FLOP per byte between Volta and Hopper at FP16 and, at FP8, from 591 on the H100 to 911 on the Rubin page figures, with one fall at the H200. So W3 decode below the ridge batch is limited by bandwidth; an E1 decode measurement below a batch of 200 that scaled with arithmetic would refute it. It is not shown for W1 (measured utilisation 38 to 52 per cent) or for deployments.
3. **The unit (section 5).** The unit of delivery moved from an eight-GPU board to a 72-GPU rack, announced in 2024 and, by NVIDIA's account, online at a cloud provider on 15 April 2025 (E4); the one documented rack power is about 120 kW.
4. **Specification is not result (section 3).** Specification figures differ with sparsity, SKU, scope and date; delivered figures in the sources found are 47 to 73 per cent of specification at kernel level and 38 to 52 per cent end to end for training. No audited MLPerf result table was read.
5. **Software and architecture (section 6).** At the 2024 generation the one independent cross-vendor study attributes AMD's delivered matrix-multiply gap (47 against 73 per cent of marketed peak) to software at framework level; at rack scale the NVIDIA lead includes an architectural component, the 72-GPU domain, which had no AMD counterpart in shipment before the third quarter of 2026. A fixed-code, fixed-precision study at the current generation finding no delivered-to-peak gap would refute the first half, and an independent measurement of an AMD 72-GPU rack matching NVIDIA's scaling the second.
6. **FP64 (section 2).** FP64 throughput per GPU fell in the NVIDIA B300 (about 1.25 against 37 TFLOPS for the B200, from board figures) and the AMD MI455X (5 against 78.6 for the MI355X). AMD names an FP64 part for 2027; NVIDIA names a simulation part without figures.
7. **Europe (section 7).** All 15 GPU systems at European sites in the top 50 of the November 2026 TOP500 list use NVIDIA or AMD accelerators, none of the Blackwell or Rubin generation. The list is a voluntary FP64 benchmark and omits unlisted and commercial capacity.

Scope: no cross-vendor ranking, no cost per token and no comparison with TPUs or other custom silicon (Chapter 5). No audited MLPerf results table was read; allocation to European customers was not found; the export-control position of a European buyer is not established. The ledger holds no GPU-specific evidence for W4 Retrieve and embed or W5 Perceive at the edge (Chapters 7 and 14).

## 1. The architecture: threads, warps and tensor cores

### The execution model

NVIDIA's programming guide (version 13.5, 31 October 2026) describes a GPU as a collection of streaming multiprocessors (SMs). Threads are organised in thread blocks, all threads of a block run on one SM, and the hardware schedules them in groups of 32 called warps. A warp executes the kernel code under the single-instruction, multiple-threads (SIMT) paradigm ([423, NVIDIA, 2026](29_references.md#source-423)). The group of 32 is not new: NVIDIA's 2008 Tesla paper has the SM executing "threads in groups of 32 parallel threads called warps" ([494, Lindholm et al., 2008](29_references.md#source-494)), and the 2026 guide restates the size ([495, NVIDIA, 2026](29_references.md#source-495)).

Under SIMT one instruction controls independent threads, each able to branch ([494, Lindholm et al., 2008](29_references.md#source-494)). The cost is stated in both documents: a warp reaches full efficiency only when all 32 threads take the same path, and on a data-dependent branch it executes each path in turn with the other threads disabled ([494, Lindholm et al., 2008](29_references.md#source-494), [495, NVIDIA, 2026](29_references.md#source-495)). Dense matrix algebra branches little and suits the design; data-dependent control flow uses a fraction of the hardware.

### The memory hierarchy on the die

Each SM has registers, an L1 cache and on-chip shared memory; a larger L2 is shared by all SMs, and global memory is the attached DRAM ([423, NVIDIA, 2026](29_references.md#source-423)). The CUDA guide caps shared memory per SM at 164 KB for compute capability 8.0 and 228 KB for 9.0 and for the Blackwell data-centre capability 10.0; 328 KB appears only for 10.7 and needs an explicit opt-in ([424, NVIDIA, 2026](29_references.md#source-424)). The HBM stacks are the subject of Chapter 9.

### Tensor cores

The V100 has 640 tensor cores, eight per SM, each operating on 4 by 4 matrices with FP16 inputs ([401, NVIDIA, 2017](29_references.md#source-401)); the A100 has 432 and added TF32, BF16, FP64 and 2:4 structured sparsity ([402, NVIDIA, 2020](29_references.md#source-402)); the H100 has 528 and added FP8 with a Transformer Engine ([406, Andersch et al., 2022](29_references.md#source-406)). The count fell from Volta to Ampere while the FP16 dense peak rose from 125 to 312 TFLOPS, so it is not a measure of throughput. Blackwell adds FP4: 10 PFLOPS of dense NVFP4 per GPU in NVIDIA's top-SKU table ([415, Aubrey & Stam, 2025](29_references.md#source-415)).

### What the design fits, and what it does not

**W1 Train.** Meta reports that Llama 3 405B pre-training ran on up to 16,384 H100 GPUs at an overall BF16 model FLOPs utilisation (MFU) of 38 to 43 per cent ([489, Llama Team, 2024](29_references.md#source-489)). NVIDIA's own Megatron-LM paper reports 52 per cent of the A100's 16-bit peak, 163 teraFLOP/s per GPU, on 3,072 GPUs training a one-trillion-parameter model ([491, Narayanan et al., 2021](29_references.md#source-491)). Both are reports on the reporter's own run (E4); two documented runs deliver well under two thirds of the stated peak.

**W2 Prefill and W3 Decode.** The mechanism is architecture-independent (Chapter 2). Pope and colleagues show on TPU v4 that each decoding step loads the parameters and the KV cache from HBM, "hence a large total memory bandwidth required to meet a given latency target", while large-batch prefill reaches 76 per cent MFU ([492, Pope et al., 2023](29_references.md#source-492)). A roofline analysis of Llama-2-7b on an NVIDIA A6000, a workstation GPU, finds prefill mostly compute-bound and every decode computation memory-bound ([493, Yuan et al., 2024](29_references.md#source-493)). A GPU fits W2 when the prompt supplies the batch and W3 only when concurrent requests do; section 4 puts numbers on this.

**What it is poor at.** Divergent control flow (above). Scale: the Llama 3 MFU fell from 43 per cent on 8,192 GPUs to 41 on 16,384 as the batch per data-parallel group shrank ([489, Llama Team, 2024](29_references.md#source-489)). Reliability: a 54-day snapshot of that run had 466 job interruptions, about 78 per cent of the unexpected ones attributed to confirmed or suspected hardware issues; one operator, one run ([489, Llama Team, 2024](29_references.md#source-489)). Double precision: section 2.

## 2. The generations: a dated record

The tables give, per product, the year of availability, the key figures with their precision and scope, the evidence grade, the source and the limitation. The year is that of the first documented shipment or deployment where one was found, and otherwise the vendor's own statement, and the row says which. Parts with no documented availability, or whose shipment rests on the vendor's statement alone, are in Table 4. Figures are per GPU or package unless the scope is named, are specifications and not results, and are dense unless marked sparse; where a page lists only sparse figures and states that dense is half, the dense figure is shown and marked derived.

**Table 1: NVIDIA data-centre GPUs documented as available, as of 2026-12-04**

| Product (scope) | Year of availability | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| V100 SXM2 (GPU) | 2017: first documented hand-over to researchers, July 2017 | FP16 tensor 125 TFLOPS (boost clock); FP32 15.7; FP64 7.8; 16 GB HBM2 at 900 GB/s; NVLink 2 at 300 GB/s; 300 W | E3 | ([401, NVIDIA, 2017](29_references.md#source-401), [405, NVIDIA, 2017](29_references.md#source-405)) | General availability not documented; launch release says 120 TFLOPS ([417, NVIDIA, 2017](29_references.md#source-417)). |
| A100 SXM4 40 GB (GPU) | 2020: "in full production and shipping", 14 May 2020 | FP16 and BF16 312 dense (624 with 2:4 sparsity); TF32 156 (312); FP64 tensor 19.5; 40 GB HBM2 at 1,555 GB/s; NVLink 600 GB/s; 400 W | E3 | ([402, NVIDIA, 2020](29_references.md#source-402), [403, NVIDIA, 2020](29_references.md#source-403)) | Sparse peak needs a network pruned to 2:4. The 80 GB part (2,039 GB/s, SXM) is on the vendor page ([404, NVIDIA, n.d.](29_references.md#source-404)); its launch date was not opened. |
| H100 SXM5 (GPU) | 2022: shipping "in the fall" in individual and select board units; cloud access 2023 | FP16 and BF16 989.5 dense (1,979 sparse, derived: page lists sparse only); FP8 1,979 dense (3,958 sparse); FP64 tensor 67; 80 GB HBM3 at 3.35 TB/s; NVLink 900 GB/s; up to 700 W | E3 | ([406, Andersch et al., 2022](29_references.md#source-406), [407, NVIDIA, n.d.](29_references.md#source-407), [408, NVIDIA, 2023](29_references.md#source-408)) | Architecture blog figures were labelled preliminary; month of first shipment not given. |
| H200 SXM (GPU) | 2024: announced November 2023 for the second quarter of 2024; page now says available | Compute as H100; 141 GB HBM3e at 4.8 TB/s; up to 700 W | E3 | ([409, NVIDIA, n.d.](29_references.md#source-409), [410, NVIDIA, 2023](29_references.md#source-410)) | First delivery not verified; page marked "Preliminary". |
| B200 (GPU; three NVIDIA documents, three SKUs) | 2024 to 2025: NVIDIA reported billions of dollars of Blackwell sales in the quarter reported on 26 February 2025 (E4) | NVFP4 dense 9 PFLOPS (HGX B200 board, 72 divided by 8, derived) or 10 PFLOPS (top-SKU table); FP8 dense 4.5 or 5 PFLOPS; HBM3e 180 GB (DGX B200 page) or 192 GB (blog table) at 8 TB/s; NVLink 1.8 TB/s; up to 1,200 W (blog); DGX B200 system about 14.3 kW maximum | E3 | ([411, NVIDIA, n.d.](29_references.md#source-411), [412, NVIDIA, n.d.](29_references.md#source-412), [415, Aubrey & Stam, 2025](29_references.md#source-415), [418, NVIDIA, 2025](29_references.md#source-418)) | The pages describe different SKUs and power bins and must not be mixed. FP64 is 296 TFLOPS per 8-GPU board, 37 per GPU (derived). |
| GB200 NVL72 (rack of 72 GPUs and 36 Grace CPUs) | 2025: NVIDIA's blog of 15 April 2025 says CoreWeave brought systems online for customers at scale (E4) | NVFP4 720 PFLOPS dense (1,440 sparse); FP64 2,880 TFLOPS; 13.4 TB HBM3e at 576 TB/s (186 GB per GPU by division); NVLink 130 TB/s; rack power about 120 kW | E3 (specification), E4 (status) | ([413, NVIDIA, n.d.](29_references.md#source-413), [414, NVIDIA, 2026](29_references.md#source-414), [496, NVIDIA, 2025](29_references.md#source-496)) | No first-delivery document and no independent record of a rack in service found; the product page has no shipping status or power; the 120 kW is from the DGX user guide, which covers DGX GB200 and DGX GB300 together. |
| B300 and GB300 NVL72 | 2025: HGX page says "shipping now" (page undated); first delivery not documented | Per GPU: 288 GB HBM3e at 8 TB/s; NVFP4 dense 15 PFLOPS (13.5 on the HGX board, derived); FP8 dense unchanged at 5; up to 1,400 W. HGX B300 board: FP64 10 TFLOPS and INT8 3 POPS against 296 and 72 for the B200 board. GB300 NVL72 rack: NVFP4 1,080 PFLOPS dense; about 20 TB HBM | E3 | ([411, NVIDIA, n.d.](29_references.md#source-411), [415, Aubrey & Stam, 2025](29_references.md#source-415), [416, NVIDIA, n.d.](29_references.md#source-416)) | The blog is internally inconsistent on the number of HBM stacks; the GB300 page gives no power or status. |

The V100 was a 125 TFLOPS part at FP16; the HGX B200 board's dense NVFP4 figure, 9 PFLOPS per GPU, is 72 times that number at a different precision, the first reason a bare comparison of peaks misleads.

**Table 2: AMD Instinct documented as available, as of 2026-12-04**

| Product (scope) | Year of availability | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| MI250X (package of two dies) | 2021: launch date 8 November 2021 | FP16 and BF16 matrix 383 TFLOPS; FP64 matrix 95.7; 128 GB HBM2e at 3.2 TB/s; 500 or 560 W; no FP8, no sparsity | E3 | ([430, AMD, 2026](29_references.md#source-430), [427, AMD, 2025](29_references.md#source-427)) | Launch date is not first deployment. |
| MI300X | 2023 to 2024: availability announced 6 December 2023 (Azure ND MI300X v5 named) | FP16 and BF16 1,307.4 dense; FP8 2,614.9 dense (5,229.8 sparse); FP64 vector 81.7; 192 GB HBM3 at 5.3 TB/s; seven links of 128 GB/s; 750 W | E3 (specification), E4 (status) | ([427, AMD, 2025](29_references.md#source-427), [436, AMD, 2023](29_references.md#source-436)) | "Announced the availability" is not a volume shipment. |
| MI300A (APU with 24 Zen 4 cores) | 2024: a blade "available in early 2024"; El Capitan | FP16 980.6 dense; FP8 1,961.2; 128 GB unified HBM3 at 5.3 TB/s; 550 W air or 760 W liquid | E3 | ([428, AMD, 2025](29_references.md#source-428), [436, AMD, 2023](29_references.md#source-436)) | TDP includes the CPU cores. |
| MI325X | 2024: launched 10 October 2024; production shipments "on track" for the fourth quarter | Compute as MI300X; 256 GB HBM3E at 6 TB/s; 1,000 W | E3, E4 | ([429, AMD, 2025](29_references.md#source-429), [437, AMD, 2024](29_references.md#source-437)) | Shipment date not verified from a customer source. |
| MI350X and MI355X | 2025: released 12 June 2025; "broad availability in 2H 2025" | 288 GB HBM3E at 8 TB/s; MXFP4 10.07 PFLOPS (MI355X, 1,400 W) or 9.23 (MI350X, 1,000 W); FP8 5.03 dense; FP16 2.52 dense; FP64 78.6 (MI355X); eight-GPU domain, seven links of 144 GB/s | E3, E4 | ([425, AMD, 2026](29_references.md#source-425), [426, AMD, 2026](29_references.md#source-426), [438, AMD, 2025](29_references.md#source-438)) | 1,400 W needs liquid cooling; deployment sizes not verified. |

**Table 3: Intel accelerators, as of 2026-12-04**

| Product | Year of availability | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Gaudi 2 | 2022 ("introduced in 2022") | 96 GB HBM2e at 2.46 TB/s; BF16 432 and FP8 865 TFLOPS; 600 W | E3 | ([442, Intel, 2025](29_references.md#source-442), [443, Kaplan, 2024](29_references.md#source-443)) | Peak. |
| Gaudi 3 | 2025: IBM Cloud, including Frankfurt, "first service provider", 1 May 2025 (E4) | 128 GB HBM2e at 3.7 TB/s; BF16 and FP8 1,678 TFLOPS each; 24 ports of 200 Gb/s Ethernet; 900 W air, 1,200 W liquid in the Hot Chips slides | E3, E4 | ([442, Intel, 2025](29_references.md#source-442), [443, Kaplan, 2024](29_references.md#source-443), [447, Intel, 2025](29_references.md#source-447)) | The white paper's prose says 1.8 PFLOPS, its table 1,678 TFLOPS. The copy of the white paper is hosted by a reseller. Gaudi is absent from Intel's 2026 portfolio slide; no end-of-life notice was found. |
| Data Center GPU Max 1550 | 2023: launch Q1 2023; in use in Aurora | 128 GB HBM2e at 3.28 TB/s; 600 W | E3 | ([448, Intel, 2026](29_references.md#source-448), [439, TOP500, 2026](29_references.md#source-439)) | Intel's page lists "expected discontinuance Jan 2026"; compute figures not retrieved. |

**Table 4: Announced, preview or shipping by the owner's statement only, as of 2026-12-04**

| Item | Status as the owner states it | Key figures (per GPU unless stated) | Label | Source | Limitation |
|---|---|---|---|---|---|
| NVIDIA Vera Rubin NVL72 | Product page, undated, retrieved 2026-12-04: "Available Now", "ramping into full production". Earnings release of 17 November 2026: "has shipped". MLPerf Inference v6.1 (16 September 2026): Preview | 288 GB HBM4 at 19.2 TB/s (HTML page) or 22 (markdown copy and blog); NVFP4 50 PFLOPS (sparse specification) and 35 (dense); FP8 and FP6 17.5 (footnoted dense); FP64 33 TFLOPS; NVLink 3 or 3.6 TB/s. Rack: 20.7 TB HBM4 at 1,400 or 1,580 TB/s; rack power not published | Vendor statement of shipment (E4); specification E3 | ([419, NVIDIA, n.d.](29_references.md#source-419), [420, Aubrey, 2026](29_references.md#source-420), [421, NVIDIA, 2026](29_references.md#source-421), [422, Supermicro, 2026](29_references.md#source-422), [450, MLCommons, 2026](29_references.md#source-450)) | No independent confirmation of delivery; the order of the page and the markdown copy is not established (section 3). |
| AMD MI455X and Helios rack of 72 | Launch date 23 July 2026; "We started shipping MI455X in volume in the quarter" (3 November 2026); ramps "still early" | 432 GB HBM4 at 23.3 TB/s (a June 2026 brochure says 19.6); MXFP4 40.3 PFLOPS; FP64 5 TFLOPS; scale-up 3.6 TB/s. Rack: 31 TB HBM4, scale-up 260 TB/s | Vendor statement of shipment (E4); specification E3 | ([431, AMD, 2026](29_references.md#source-431), [432, AMD, 2026](29_references.md#source-432), [433, AMD, 2026](29_references.md#source-433), [435, AMD, 2026](29_references.md#source-435)) | AMD's product pages could not be opened in the last verification round; FP8 and FP16 figures are therefore not stated. Board and rack power not published. |
| NVIDIA Rubin HPC | "A new GPU in the Vera Rubin platform designed to accelerate simulation and data processing" (17 November 2026) | None published | No date or instrument: *speculation* as to availability (NVIDIA) | ([421, NVIDIA, 2026](29_references.md#source-421)) | No specification; FP64 not mentioned. |
| AMD MI430X | Up to 288 TFLOPS FP64, 432 GB HBM4 at 23.3 TB/s; "expected to be available in 2027" | As stated | *expected* (AMD, product page) | ([434, AMD, 2026](29_references.md#source-434)) | Board power not published. |
| Intel GPU D-series (Crescent Island) | 160 to 480 GB LPDDR5X, 1.5 TB/s, 350 W; "customer sampling underway" | FP8 1.3 PFLOPS, basis unstated | Sampling *observable* (Intel); availability *speculation*: no date | ([445, Mohan & Jiang, 2026](29_references.md#source-445), [446, Intel, 2026](29_references.md#source-446)) | Dense or sparse not marked. |
| Intel Falcon Shores | "An internal test chip only without bringing it to market" (30 January 2025) | Not a product | *observable* (Intel) | ([444, Intel, 2025](29_references.md#source-444)) | Jaguar Shores: no specification or date verified; none stated. |

### What the tables show

**Bandwidth-led, capacity-led and precision-led steps.** The H100 to H200 step leaves the compute rows identical, raises capacity from 80 to 141 GB and bandwidth from 3.35 to 4.8 TB/s, a rise of 43 per cent (derived) ([407, NVIDIA, n.d.](29_references.md#source-407), [409, NVIDIA, n.d.](29_references.md#source-409)). The MI300X to MI325X step keeps compute and raises capacity from 192 to 256 GB and bandwidth from 5.3 to 6 TB/s ([427, AMD, 2025](29_references.md#source-427), [429, AMD, 2025](29_references.md#source-429)). Both are bandwidth-led. The B200 to B300 step leaves FP8 at 5 PFLOPS and bandwidth at 8 TB/s and raises dense FP4 from 10 to 15 and capacity from 192 to 288 GB ([415, Aubrey & Stam, 2025](29_references.md#source-415)): capacity-led, and precision-led at FP4 only. On the Rubin page figures the FP8 peak is 3.5 times the B300's (17.5 over 5 PFLOPS) against a bandwidth ratio of 2.4, so the FP8 balance rises; at dense FP4 the ratio is unchanged (about 1,800 FLOP per byte on both, derived) ([419, NVIDIA, n.d.](29_references.md#source-419)).

**The balance of the part.** The FP16 dense peak and bandwidth were 125 TFLOPS and 0.9 TB/s on the V100, 312 and 1.555 on the A100 and 989.5 and 3.35 on the H100, so the ratio of arithmetic to bytes was 139, 201 and 295 FLOP per byte (derived, E5) ([401, NVIDIA, 2017](29_references.md#source-401), [402, NVIDIA, 2020](29_references.md#source-402), [407, NVIDIA, n.d.](29_references.md#source-407)). From Hopper onwards the comparison is at FP8 dense, one top-SKU figure per generation (Table 6): 591 for the H100, 412 for the H200, 625 for the B200 and B300 and 911 on the Rubin page figures, and on the AMD side 493, 436 and 629 for the MI300X, MI325X and MI355X. The balance therefore rose across Volta to Hopper, was roughly flat from Hopper to Blackwell with one fall at the H200, and rose again at Rubin by 54 per cent over the H100 on a precision-led step, on figures that are preview or vendor-stated. These are properties of the part and depend on the precision chosen: at FP16 the Rubin page gives 208, because its FP8 row is 4.4 times its FP16 row (Appendix A).

**FP64.** NVIDIA's HGX pages give 296 TFLOPS of FP64 for the B200 board and 10 for the B300 board, with INT8 falling from 72 to 3 POPS while dense FP4 rises from 72 to 108 PFLOPS; the page does not state the FP64 basis ([411, NVIDIA, n.d.](29_references.md#source-411)). Per GPU that is about 37 and 1.25 TFLOPS (derived), against 67 for the H100 tensor cores (34 without) and 33 on the Rubin page ([407, NVIDIA, n.d.](29_references.md#source-407), [419, NVIDIA, n.d.](29_references.md#source-419)). AMD's vector FP64 is 81.7 TFLOPS on the MI300X and 78.6 on the MI355X, a fall of 4 per cent, and 5 on the MI455X, whose English page label was not confirmed, while the MI430X is listed at up to 288 ([427, AMD, 2025](29_references.md#source-427), [425, AMD, 2026](29_references.md#source-425), [433, AMD, 2026](29_references.md#source-433), [434, AMD, 2026](29_references.md#source-434)). The sharp falls are at the B300 and the MI455X; B200 to Rubin is 37 to 33.

## 3. Specification against delivered, and what the evidence allows

### Four ways a vendor's figures differ from each other

**Sparse and dense.** The A100 sparse peak is exactly twice the dense one and is reached only on a network pruned to the 2:4 pattern ([402, NVIDIA, 2020](29_references.md#source-402)). NVIDIA's H100 page lists its Tensor Core figures "with sparsity" and its Blackwell pages state that dense is half the sparse figure ([407, NVIDIA, n.d.](29_references.md#source-407), [411, NVIDIA, n.d.](29_references.md#source-411)). Copying the larger figure into a comparison with a dense figure overstates it twofold.

**The Rubin page.** NVIDIA's Vera Rubin NVL72 page, retrieved on 2026-12-04, gives 50 PFLOPS of NVFP4 for inference, footnoted as a sparse specification, and 35 for training, 17.5 for FP8 and FP6 and 4 for FP16 and BF16, footnoted as dense ([419, NVIDIA, n.d.](29_references.md#source-419)). The 50 is not comparable with Blackwell's dense 10 and 15; like for like, 35 is 2.3 times the B300's 15, against a bandwidth ratio of 2.4 (derived).

**The SKU.** A Blackwell GPU has 180, 186 or 192 GB depending on the source, and dense NVFP4 is 9 or 10 PFLOPS (Table 1); the sources describe different SKUs and power bins, and the chapter uses one source per statement.

**The date.** The HTML page of Vera Rubin NVL72 is undated; on 2026-12-04 it gives 19.2 TB/s of HBM4 per GPU, 3 TB/s of NVLink 6 and 1,400 and 216 TB/s for the rack's HBM and NVLink. The markdown copy, marked "Preliminary information", gives 22, 3.6, 1,580 and 260 TB/s; NVIDIA's blog of 5 January 2026 (updated 16 March 2026) gives 22, 3.6 and 260 TB/s, and Supermicro's datasheet gives the lower NVLink figures but 1.6 PB/s of HBM bandwidth ([419, NVIDIA, n.d.](29_references.md#source-419), [420, Aubrey, 2026](29_references.md#source-420), [422, Supermicro, 2026](29_references.md#source-422)). Which is later is not established, so Table 6 carries both Rubin bandwidths. AMD's MI455X documents conflict too (23.3 TB/s, or 19.6 in the June 2026 brochure; Table 4).

### What independent measurement shows

**Table 5: Delivered against specification, selected measurements**

| Measurement | Hardware | Delivered | Specification used | Grade | Source | Limitation |
|---|---|---|---|---|---|---|
| BF16 matrix multiply, December 2024 | AMD MI300X | about 620 TFLOP/s | 1,307 (marketed) | E1: author independent of both vendors, method published | ([466, Patel et al., 2024](29_references.md#source-466)) | About 47 per cent (derived). Two generations old; AMD supplied builds and had pre-publication access. |
| BF16 matrix multiply, December 2024 | NVIDIA H100 and H200 | about 720 TFLOP/s | 989.5 | E1, as above | ([466, Patel et al., 2024](29_references.md#source-466)) | About 73 per cent (derived). Same source and limits. |
| LLM pre-training, 140B-parameter class, 48 nodes | AMD MI250X on LUMI | 161.2 TFLOPS per MI250X module (two dies) | 383 (BF16, module) | E1: operator, method on the page | ([474, Hatanpää, 2024](29_references.md#source-474)) | About 42 per cent. The blog counts each die as a "virtual GPU" (6,144 at 768 nodes); 161.2 is read against the module peak. Operator blog, not peer reviewed. |
| Llama 3 405B pre-training | NVIDIA H100, 8,192 to 16,384 GPUs | 380 to 430 TFLOPs per GPU; MFU 38 to 43 per cent | 989.5 (H100 page, dense BF16) | E4: Meta's own report | ([489, Llama Team, 2024](29_references.md#source-489)) | One run, BF16. |
| One-trillion-parameter GPT training | NVIDIA A100, 3,072 GPUs | 163 TFLOP/s per GPU, 52 per cent | 312 | E4: the library vendor's own paper | ([491, Narayanan et al., 2021](29_references.md#source-491)) | One run. |

Two ranges, not one. For kernel-level matrix multiply, one source in 2024 and two rows, the delivered fraction is 47 and 73 per cent. For end-to-end training utilisation, three runs of which one is E1 and two are E4, it is 38 to 43, 42 and 52 per cent. A matrix-multiply fraction is an upper envelope of a training fraction, so the two are not pooled. The ledger holds no decode utilisation figure for a GPU.

Both SemiAnalysis sources in this chapter, the 2024 study and the InferenceX benchmark, share three limits: the publisher sells analysis and cost models, vendors gave access or help, and each is a dated snapshot. InferenceX is an open-source harness that reruns inference on the target accelerators when software changes ([462, SemiAnalysis, 2026](29_references.md#source-462)); its throughput is E1 (independent of the chip vendor, published method, vendor staff contributing recipes) and its cost figures are the publisher's model (E5). Its February 2026 headline gains of 98 and 100 times for GB200 and GB300 NVL72 rest on the authors' choice of baseline, precision and point on the curve, and are not carried further ([463, Patel et al., 2026](29_references.md#source-463)).

### The audited benchmarks and what they permit

MLPerf Inference v6.1 (16 September 2026) had 30 submitting organisations and a largest system of 512 accelerators; MLPerf Training v6.1 (16 November 2026) had 24 submitters, 153 systems and a largest of 10,240 accelerators, with hardware from NVIDIA, AMD and Google ([450, MLCommons, 2026](29_references.md#source-450), [451, MLCommons, 2026](29_references.md#source-451)). These are the organiser's statements of scope (E2, not a measurement). The rules say ([454, MLCommons, 2026](29_references.md#source-454), [455, MLCommons, 2026](29_references.md#source-455), [456, MLCommons, 2026](29_references.md#source-456)):

1. Only Available submissions in the Closed division are auditable, and up to two submissions are audited in each round.
2. A Preview system is a commitment to qualify as Available by the next round, not a result on a shipping product; in Inference v6.1 NVIDIA Rubin and Vera Rubin NVL72 were Preview ([450, MLCommons, 2026](29_references.md#source-450)).
3. Results may be compared only with compatible MLPerf results, with differences in version, division, category, verified status, scenario or chip count identified.

The results tables are an interactive dashboard and a tree of per-submitter logs; the research for this chapter did not read them, so the chapter states no ranking and no audited number. The rules do not address peak-based rankings. What can be said is what vendors reported from the same rounds (E4). AMD reports that the MI355X led NVIDIA's B200 and B300 on GPT-OSS-120B at eight GPUs in v6.1 ([449, AMD, 2026](29_references.md#source-449)) and, for v6.0, 92, 93 and 104 per cent of the B300's Llama 2 70B result in three scenarios ([461, AMD, 2026](29_references.md#source-461)). NVIDIA reports that Vera Rubin NVL72 trained DeepSeek-V3 671B in 4.14 minutes on 1,024 GPUs against 8.03 for GB300 NVL72 ([457, NVIDIA, 2026](29_references.md#source-457)). Each vendor chooses its comparison set. A "per GPU" figure in a vendor post is the vendor's division of a system result, and the guidelines require the chip count to be identified in a comparison (the book's reading).

### Practical guide: reading a GPU specification

Purpose: to turn a vendor table into a figure that can enter the token ledger. Roles: the architect who writes the requirement and the procurement lead who sends it. Steps: (1) find the footnote that says dense or sparse and write the dense figure; (2) write the precision and the vendor's format (NVFP4, MXFP4); (3) write the scope: GPU, package, eight-GPU board, rack or facility; (4) write the SKU: HBM in GB, power bin in W and the cooling it needs; (5) write the date and status of the page: shipped, preview or announced; (6) divide bandwidth into arithmetic (FLOP per byte) and compare it with the 2 FLOP per byte of a batch-1 decode step (section 4); (7) replace the vendor figure with an E1 result at the stated model, precision, context and latency as soon as one exists.

Definition of done: every figure in the requirement has a precision, a scope, a basis (dense or sparse), a date and a grade, and none is a bare peak.

## 4. Worked example: the decode bound across generations

Chapter 2 defines the roofline and the ridge point. A decode step reads every weight once and produces one token per stream, so a single stream cannot exceed B / W tokens per second for W bytes of weights and a bandwidth of B. At FP8 the intensity is 2n FLOP per byte for a batch of n streams, so the batch at the ridge point is the ridge divided by 2.

**Assumptions** (illustrative, not measured). A dense decoder with 40 GB of FP8 weights, a model of 40 billion parameters; all weights read once per step; no KV cache traffic; 100 per cent of peak bandwidth and peak dense FP8 arithmetic. Inputs are vendor specifications (E3), results are derived upper bounds (E5), one top SKU per generation. The Rubin FP8 figure is the page's FP8 and FP6 row, 17.5 PFLOPS, footnoted as a dense specification. The MI455X is omitted because its FP8 figure and its dense basis could not be read from AMD's page in the last verification round. Rubin appears at both documented bandwidths.

```python
"""Chapter 4 artefact: ridge point and batch-1 decode bound per GPU.
Inputs: vendor specifications (E3), dense FP8, per GPU, one top SKU, as of 2026-12-04.
Outputs: derived arithmetic (E5). Assumption: 40 GB of weights (40B at FP8)."""
WEIGHTS_GB = 40.0          # assumption, illustrative model
FLOP_PER_WEIGHT_BYTE = 2   # one multiply-add per FP8 weight per token
GPUS = {  # name: (FP8 dense TFLOPS, HBM TB/s, HBM GB, source)
    "H100 SXM":  (1979.0, 3.35, 80, 407),
    "H200 SXM":  (1979.0, 4.80, 141, 409),
    "B200 (top SKU)": (5000.0, 8.0, 192, 415),
    "B300":      (5000.0, 8.0, 288, 415),
    "Rubin (19.2)": (17500.0, 19.2, 288, 419),
    "Rubin (22)": (17500.0, 22.0, 288, 420),
    "MI300X":    (2614.9, 5.3, 192, 427),
    "MI325X":    (2614.9, 6.0, 256, 429),
    "MI355X":    (5030.0, 8.0, 288, 425),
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

Run as shown, the artefact prints the table below. Worked by hand for the H100: 1,979 TFLOPS over 3.35 TB/s is 591 FLOP per byte; divided by 2 that is a batch of 295; and 3.35 TB/s over 40 GB is 83.8 tokens per second for one stream. The long version, with the model size varied, is in Appendix A.

**Table 6: Ridge point and batch-1 decode bound for a 40 GB FP8 model (derived, E5; Rubin rows are specification of a part whose shipment rests on the vendor's statement)**

| GPU | Ridge (FLOP/byte) | Batch at ridge | Batch-1 bound (tokens/s) | HBM left for KV cache (GB) |
|---|---|---|---|---|
| H100 SXM | 591 | 295 | 83.8 | 40 |
| H200 SXM | 412 | 206 | 120.0 | 101 |
| B200 (top SKU) | 625 | 312 | 200.0 | 152 |
| B300 | 625 | 312 | 200.0 | 248 |
| Rubin, 19.2 TB/s (HTML page) | 911 | 456 | 480.0 | 248 |
| Rubin, 22 TB/s (markdown copy, blog) | 795 | 398 | 550.0 | 248 |
| MI300X | 493 | 247 | 132.5 | 152 |
| MI325X | 436 | 218 | 150.0 | 216 |
| MI355X | 629 | 314 | 200.0 | 248 |

Three readings follow, each a statement about the arithmetic and not about any product's measured speed.

First, the single-stream bound rose 5.7 to 6.6 times from the H100 to the Rubin figures (480 or 550 against 83.8), in line with the bandwidth ratio, because the bound is bandwidth divided by a constant; a part that raised its peak and left its bandwidth alone, as the B300 did, shows no change.

Second, the batch needed to reach the peak fell once and has risen since. It was 295 on the H100, 206 on the H200, about 312 on both Blackwell parts and 398 to 456 on the Rubin figures; on the AMD line it was 247, 218 and 314. To be compute-bound at FP8 a decoder serves some 200 to 450 concurrent streams per GPU, each with its own KV cache; the last column is the capacity left for it (Chapter 9 sizes the cache). For a decode-bound buyer the bandwidth-led and capacity-led steps help (the first raises the bound, the second raises the batch the memory can hold); the precision-led step helps only above the ridge batch.

Third, the bound is a ceiling under a real server: NVIDIA's H200 release reports nearly double the H100's Llama 2 70B speed ([410, NVIDIA, 2023](29_references.md#source-410)) against a bandwidth ratio of 1.43, which a single-stream bound cannot produce and the release does not explain.

## 5. The unit of delivery and the power it carries

The unit a GPU buyer purchases changed between Hopper and Blackwell. On the HGX boards eight GPUs share NVLink and 1.4 TB of HBM3e (B200) or 2.1 TB (B300) ([411, NVIDIA, n.d.](29_references.md#source-411)); in GB200 NVL72, 72 GPUs share 13.4 TB of HBM3e and 130 TB/s of NVLink ([413, NVIDIA, n.d.](29_references.md#source-413)). The memory in one scale-up domain rose about 9.3 times, from the DGX B200's 1,440 GB to 13.4 TB (derived) ([412, NVIDIA, n.d.](29_references.md#source-412)). NVIDIA reported on 15 April 2025 that CoreWeave "became one of the first cloud providers to bring NVIDIA GB200 NVL72 systems online for customers at scale" ([496, NVIDIA, 2025](29_references.md#source-496)); it is a vendor blog (E4), and no independent record of a rack in service, and no first-delivery document, was found. AMD's MI355X platform has an eight-GPU domain, 1,008 GB/s per GPU (seven links of 144 GB/s, derived) ([425, AMD, 2026](29_references.md#source-425)), and its Helios rack a 72-GPU domain with 260 TB/s ([432, AMD, 2026](29_references.md#source-432)). Per-GPU scale-up bandwidth is 300 GB/s on the V100, 600 on the A100, 900 on the H100, 1,800 on Blackwell and 3 TB/s on the Rubin page ([401, NVIDIA, 2017](29_references.md#source-401), [402, NVIDIA, 2020](29_references.md#source-402), [407, NVIDIA, n.d.](29_references.md#source-407), [415, Aubrey & Stam, 2025](29_references.md#source-415), [419, NVIDIA, n.d.](29_references.md#source-419)).

**Table 7: Power, by boundary (not comparable across rows)**


| Item | Figure | Boundary | Source |
|---|---|---|---|
| V100 SXM2, A100 SXM4, H100 SXM | 300, 400, up to 700 W | GPU module | ([401, NVIDIA, 2017](29_references.md#source-401), [402, NVIDIA, 2020](29_references.md#source-402), [407, NVIDIA, n.d.](29_references.md#source-407)) |
| B200 top SKU, B300 | Up to 1,200 and 1,400 W | GPU module (total graphics power) | ([415, Aubrey & Stam, 2025](29_references.md#source-415)) |
| MI250X, MI300X, MI325X, MI355X | 500 or 560, 750, 1,000, 1,400 W | Accelerator module | ([430, AMD, 2026](29_references.md#source-430), [427, AMD, 2025](29_references.md#source-427), [429, AMD, 2025](29_references.md#source-429), [425, AMD, 2026](29_references.md#source-425)) |
| Gaudi 3 | 900 W (air); 1,200 W liquid in slides | OAM module | ([442, Intel, 2025](29_references.md#source-442), [443, Kaplan, 2024](29_references.md#source-443)) |
| MI455X, Rubin | Not published | Not applicable | ([433, AMD, 2026](29_references.md#source-433), [419, NVIDIA, n.d.](29_references.md#source-419)) |
| DGX B200 | About 14.3 kW maximum, 1.79 kW per GPU (derived) | System of eight GPUs with host and networking | ([412, NVIDIA, n.d.](29_references.md#source-412)) |
| GB200 NVL72 | About 120 kW, 1.67 kW per GPU (derived) | Rack; compute trays liquid-cooled, networking air-cooled | ([414, NVIDIA, 2026](29_references.md#source-414)) |
| Vera Rubin NVL72, Supermicro rack | Four 110 kW power shelves | Installed conversion capacity of 440 kW, not rack draw | ([422, Supermicro, 2026](29_references.md#source-422)) |
| Vera Rubin facility | 40,000 GPUs in 100 MW, 2.5 kW per GPU (derived) | "At-scale AI factory"; boundary of the 100 MW not stated | ([419, NVIDIA, n.d.](29_references.md#source-419)) |

Module power rose from 300 W (V100, 2017) to 1,400 W (B300, 2025) on the NVIDIA side and from 500 W (MI250X, 2021) to 1,400 W (MI355X, 2025) on the AMD side, and the one rack figure is about 120 kW. Three limits apply. The DGX guide covers GB200 and GB300 together; no page gives a rack power for Vera Rubin NVL72 or Helios; the Supermicro shelves are conversion capacity, not a load rating, while the 2.5 kW per GPU is the book's division with the 100 MW boundary unstated. NVIDIA also projects up to ten times more tokens per megawatt and a tenth of the cost per million tokens against GB200 NVL72 for one model (Kimi-K2 Thinking, 32,000 tokens in and 8,000 out) ([419, NVIDIA, n.d.](29_references.md#source-419)), both E4. The specification ratios against GB200 are about 3.5 (dense FP4) and 2.4 (bandwidth), and the vendor does not decompose the remainder, so the claim carries no conclusion here. Facility consequences belong to Chapters 16 and 17, and the 45 °C coolant inlet ([419, NVIDIA, n.d.](29_references.md#source-419)) to Chapter 19.

## 6. Software and ecosystem as part of the architecture

The counter-position of this chapter is that the GPU's lead is mainly software and ecosystem and not architecture. Its strongest form is not a benchmark claim but a claim about co-design: the programming model and the hardware are one design, so "mainly software" and "mainly architecture" are not exclusive. CUDA's model is defined around the SM, the warp and the thread block, and thread block clusters exist from compute capability 9.0 ([423, NVIDIA, 2026](29_references.md#source-423)); a kernel is written to what this hardware offers. Around that sit libraries, collective-communication tooling, framework defaults, hiring, procurement habit and kernels written for one SM design; if that is right, no single measurement isolates the lead.

Two inference rules apply. Gains on unchanged hardware show that software matters in absolute terms, not that a vendor's lead over a rival is software; only a cross-vendor comparison of delivered to specified performance at parity bears on the lead. The limits of the SemiAnalysis sources (section 3) apply to both uses below.

### The case that the lead is software

AMD says HIP is "not intended to be a drop-in replacement for NVIDIA CUDA" and that a developer should "expect to do some manual coding and performance tuning work" ([469, AMD, 2026](29_references.md#source-469)); its ROCm documentation says that a GPU not on its table is "not officially supported by AMD" ([468, AMD, 2026](29_references.md#source-468)). NVIDIA's annual report for the year ended 25 January 2026 states "over 7.5 million developers worldwide using CUDA", an unaudited count without a stated method (E4) ([470, NVIDIA, 2026](29_references.md#source-470)). The French competition authority recorded in 2024 a stakeholder's statement that CUDA "is predominant in LLM training" and that ROCm use "appears to be very marginal"; it is a recorded view, not a finding, and two and a half years old ([471, Autorité de la concurrence, 2024](29_references.md#source-471)).

The one independent cross-vendor measurement of delivered against specified performance is two generations old. In December 2024 SemiAnalysis found that the MI300X, whose marketed BF16 peak (1,307 TFLOPS) and memory (192 GB) exceeded the H100's (989.5 TFLOPS, 80 GB), delivered about 620 TFLOP/s on matrix multiplication against about 720 for the NVIDIA parts. It found AMD's public stable PyTorch build "still broken" and concluded that "the CUDA moat has yet to be crossed" ([466, Patel et al., 2024](29_references.md#source-466), [407, NVIDIA, n.d.](29_references.md#source-407), [427, AMD, 2025](29_references.md#source-427)). On paper the AMD part was larger; delivered, it was smaller. The study cannot separate software from its interaction with the hardware, and no current-generation cross-vendor delivered-to-peak comparison was found.

Intel's route is oneAPI, whose SYCL-based extensions are presented as a multi-vendor open-standard layer ([497, Intel, n.d.](29_references.md#source-497)). The one peer-reviewed porting study found ports a blood-flow code from CUDA to SYCL, HIP and Kokkos and reports "trade-offs between performance, portability, and development time" (one CFD code, not an AI workload) ([472, Martin et al., 2023](29_references.md#source-472)). No delivered-performance measurement of oneAPI on Intel GPUs for an LLM workload was found, and none is stated here.

Software also changes results on unchanged hardware, which is the weaker inference. NVIDIA reports "unverified" reruns on a newer stack that cut gpt-oss 20B training from 11.213 to 8.080 minutes and DLRMv4 from 2.829 to 1.628, factors of 1.39 and 1.74 (derived, E4) ([457, NVIDIA, 2026](29_references.md#source-457)), and software alone raising GB300 NVL72 throughput on Qwen3-VL by up to 1.6 times between rounds ([458, NVIDIA, 2026](29_references.md#source-458)). Intel reports gains of 36 per cent (Server) and 27 per cent (Offline) on gpt-oss-120B over its own v6.0 result on the same node, attributed to the "continued maturity" of its software stack ([460, Intel, 2026](29_references.md#source-460)).

### The case that the lead is architecture

Software parity does not give result parity. In InferenceX in February 2026, on one engine (SGLang) at FP8, the MI355X was "competitive" on performance per total cost of ownership with the B200, NVIDIA's own engine stayed ahead, and at FP4 with all optimisations the authors judged AMD "currently not competitive" ([463, Patel et al., 2026](29_references.md#source-463)). They put the main AMD problem down to the "composability" of software features, which is a software finding, but the same-engine result shows the parts differing where the code path is shared.

Scale-up is hardware. The 72-GPU NVLink domain, with 13.4 TB of HBM and 130 TB/s, had no AMD counterpart in shipment before Helios; its predecessor platform had eight GPUs ([413, NVIDIA, n.d.](29_references.md#source-413), [425, AMD, 2026](29_references.md#source-425)). AMD says volume MI455X shipments began in the third quarter of 2026 and that deployments should increase substantially in the fourth, which is *expected* on AMD's stated ramp (AMD, prepared remarks of 3 November 2026) ([435, AMD, 2026](29_references.md#source-435)). There is no independent measurement of Helios in the ledger; AMD's v6.1 claim of 95 per cent scaling at 72 GPUs is E4 ([449, AMD, 2026](29_references.md#source-449)).

One result sits on neither side. InferenceX measured pre-release Rubin NVL72 at a peak P90 interactivity of 276 tokens per second per user against 172 for GB300 NVL72 on one engine, about 61 per cent more, but GB300 on the SGLang engine reached similar interactivity ([464, Shan et al., 2026](29_references.md#source-464)). NVIDIA's v6.1 post reports up to 2.5 times GB300 NVL72's throughput on DeepSeek-R1 and up to 3.7 times on Qwen3-VL for 72-GPU racks ([458, NVIDIA, 2026](29_references.md#source-458)), against per-GPU specification ratios of 2.3 (dense FP4) and 2.4 (bandwidth). The first matches the hardware ratios; the second exceeds both, and the excess is undecomposed (software, precision format or benchmark settings). Both are Preview submissions compared by the vendor with its own previous generation (E4).

Operators report a narrower gap for mainstream work. CSC reports that standard PyTorch workloads run on ROCm on LUMI "usually with no code changes", with custom CUDA kernels converted by HIPIFY and AMD-specific builds of the communication library and attention kernel ([474, Hatanpää, 2024](29_references.md#source-474)); Oak Ridge reports 100 per cent weak scaling on 1,024 and 3,072 MI250X for models of 175 billion and one trillion parameters ([473, Dash et al., 2023](29_references.md#source-473)). These are feasibility results, not parity at equal cost, and neither measures effort.

### What the evidence allows

This is the book's reading of the evidence above, not a finding of any source. At 2024 specification parity the one independent study attributes the delivered gap to software at the framework level, and the LUMI and Frontier reports show mainstream training feasible on AMD without large code changes. At rack scale the NVIDIA lead includes an architectural component, the 72-GPU domain, and AMD's equivalent had been in volume shipment for one quarter at the date of writing. Nothing in the evidence separates the two at the current generation, because that needs a fixed-code, fixed-precision cross-vendor study at one generation, with the kernels and the collectives held constant; that question stays **open**, and Chapter 12 returns to portability.

## 7. Europe first

### What is installed

On the TOP500 of November 2026 JUPITER Booster at Jülich is at rank 5 with NVIDIA GH200 Superchips and 1.000 EFLOP/s on HPL, which TOP500 describes as the first European exascale system on that measure ([439, TOP500, 2026](29_references.md#source-439), [477, TOP500, 2026](29_references.md#source-477)); EuroHPC puts it at about 24,000 GH200 Superchips ([479, EuroHPC JU, 2025](29_references.md#source-479)). LUMI at CSC in Finland runs 2,978 GPU nodes of four MI250X, 11,912 modules (derived), and reaches 379.70 PFLOP/s ([440, LUMI, 2026](29_references.md#source-440)). Table 8 lists the GPU systems at European sites (EU states, Switzerland and the United Kingdom) in the top 50 of the list, 15 systems; the criterion is the rank cut-off, and 16 further such systems lie at ranks 51 to 100, among them the MI355X systems Sunrise and Zenith at Cambridge, UK, at ranks 65 and 71 ([477, TOP500, 2026](29_references.md#source-477)).

**Table 8: GPU systems at European sites in the top 50 of the TOP500 list of November 2026**

| System (operator, country) | Accelerator | HPL Rmax (PFLOP/s) | Rank | Source |
|---|---|---|---|---|
| JUPITER Booster (EuroHPC, Jülich, Germany) | NVIDIA GH200 | 1,000.0 | 5 | ([477, TOP500, 2026](29_references.md#source-477)) |
| HPC7 (Eni, Italy) | AMD MI300A | 571.5 | 6 | ([477, TOP500, 2026](29_references.md#source-477)) |
| HPC6 (Eni, Italy) | AMD MI250X | 477.9 | 8 | ([477, TOP500, 2026](29_references.md#source-477)) |
| Alps (CSCS, Switzerland) | NVIDIA GH200 | 434.9 | 10 | ([477, TOP500, 2026](29_references.md#source-477)) |
| LUMI (EuroHPC, CSC, Finland) | AMD MI250X | 379.7 | 11 | ([477, TOP500, 2026](29_references.md#source-477)) |
| Leonardo (EuroHPC, CINECA, Italy) | NVIDIA A100 | 241.2 | 13 | ([477, TOP500, 2026](29_references.md#source-477)) |
| Isambard-AI phase 2 (University of Bristol, UK) | NVIDIA GH200 | 216.5 | 15 | ([477, TOP500, 2026](29_references.md#source-477)) |
| ISEG2 (Nebius, Netherlands) | NVIDIA H200 | 202.4 | 17 | ([477, TOP500, 2026](29_references.md#source-477)) |
| MareNostrum 5 ACC (EuroHPC, BSC, Spain) | NVIDIA H100 | 175.3 | 18 | ([477, TOP500, 2026](29_references.md#source-477)) |
| CEA-HE (CEA, France) | NVIDIA GH200 | 90.8 | 32 | ([477, TOP500, 2026](29_references.md#source-477)) |
| DAEDALUS (EuroHPC, GRNET, Greece) | NVIDIA GH200 | 85.7 | 34 | ([477, TOP500, 2026](29_references.md#source-477)) |
| Njoerd (Northern Data Group, UK) | NVIDIA H100 | 78.2 | 38 | ([477, TOP500, 2026](29_references.md#source-477)) |
| Arrhenius GPU (EuroHPC, NAISS, Sweden) | NVIDIA GH200 | 66.8 | 45 | ([477, TOP500, 2026](29_references.md#source-477)) |
| Gefion (Danish Centre for AI Innovation) | NVIDIA H100 | 66.6 | 46 | ([477, TOP500, 2026](29_references.md#source-477)) |
| LISA (EuroHPC, CINECA, Italy) | NVIDIA H100 | 56.9 | 49 | ([477, TOP500, 2026](29_references.md#source-477)) |

HPL is FP64 dense linear algebra, the list is voluntary, the Rmax is submitted by sites and checked by TOP500, and none of it measures FP8 or BF16 throughput; accelerator counts are not on the list page. Eni, Nebius and Northern Data are companies, so the list does not describe public capacity alone. A January 2026 EuroHPC slide deck counts 30,324 GPUs in EuroHPC systems (A100, H100, H200 and MI250X) and a further 27,104 GH200 "coming soon", without saying whether the second count is of GPUs or Superchips ([482, Axner, 2026](29_references.md#source-482)); the November list already holds EuroHPC GH200 systems beyond JUPITER (DAEDALUS and Arrhenius GPU), so part of that capacity is listed. LISA, the AI-oriented upgrade of Leonardo, has 1,328 GPUs and was inaugurated on 11 June 2026; the GPU model comes from the list ([481, EuroHPC JU, 2026](29_references.md#source-481)).

Commercial capacity is documented mostly by its operators: Deutsche Telekom reports "nearly 10,000" Blackwell GPUs in Munich from 4 February 2026 and "up to 0.5 ExaFLOPS" at an unstated precision (E4) ([486, Deutsche Telekom, 2026](29_references.md#source-486)), reporting in November its first expansion stage at capacity ([487, Deutsche Telekom, 2026](29_references.md#source-487)), and an NVIDIA blog reports a Mistral data centre "already operational with 18,000 NVIDIA GB200 systems", a term it does not define ([488, NVIDIA, 2026](29_references.md#source-488)). No primary document on allocation or lead times for European customers was found, and the chapter states none.

### What is expected

All of the following are *expected* by the owner named, on a signed contract or a stated plan, and none is installed. EuroHPC signed a contract with Bull for LUMI-AI at CSC on 31 August 2026 (EUR 387.8 million, availability "in 2027") ([441, EuroHPC JU, 2026](29_references.md#source-441)); AMD says EuroHPC selected the MI430X, for the second half of 2027 ([435, AMD, 2026](29_references.md#source-435)). EuroHPC expects the first compute racks of Alice Recoque, the second European exascale system, in France in 2027 ([480, EuroHPC JU, 2026](29_references.md#source-480)). The Mimer AI Factory at Linköping has a EUR 29.76 million contract with Bull of 21 April 2026 and has published no GPU model ([483, EuroHPC JU, 2026](29_references.md#source-483)). The AI Gigafactories call of 30 July 2026, under Council Regulation (EU) 2026/150, expects selection in early 2027; none has been selected ([484, EuroHPC JU, 2026](29_references.md#source-484)).

### Export controls: not established here

The US Bureau of Industry and Security announced on 13 May 2025 the rescission of the AI Diffusion Rule ([476, BIS, 2025](29_references.md#source-476)), and an interim final rule, 91 FR 74970, effective on 19 November 2026, formally removes it ([475, BIS, 2026](29_references.md#source-475)). A text search of that rule found no EU member state named, which does not show that no licence is needed for a European destination; the chapter did not read the rest of the framework and does not say that European customers are licence-free. *AI Export Control* (Chapter 6, on what is controlled, and Chapter 8, on services and remote access) is the reference ([15, Nordqvist, 2026](29_references.md#source-15)).

## What this means

The conclusions below are the book's own, not findings of any source.

1. **Specify on the stated basis, not on peak.** A requirement names HBM capacity and bandwidth at the stated precision before it names FLOPS, and treats a bare peak as a specification of the part. This motivates **T2**; Chapter 15 tests it, and this chapter holds no ledger evidence either way.
2. **Ask which kind of step a generation is.** The steps since 2023 are bandwidth-led (H200, MI325X), capacity-led (B300) or precision-led (B300 at FP4, Rubin at FP8). A decode-bound buyer gains from the first two and a compute-bound buyer from the third. For **T0** the evidence is: supported for the balance of the part and for W3 below the ridge batch, on E3 specifications and E5 arithmetic; not decided for W1, whose utilisation is 38 to 52 per cent; open for deployments. The step from the GPU to the facility as the binding layer is the book's expectation, resting on Chapters 16 and 17, and is not shown here.
3. **Plan the facility for a range.** The one documented rack power is about 120 kW, the two newer generations publish none, and module power rose from 300 W in 2017 to 1,400 W in 2025 (Table 7). A facility should be designed for several generations of rack power, the claim of **T3** that Part V tests.
4. **Price the software dependency and test it.** The dependency is documented and the cost of removing it is not measured, so **T5** is neither weakened nor confirmed here; a portability test with exit conditions is the cheapest way to turn the question into evidence (Chapter 12).
5. **A general-purpose GPU is no longer one part.** A buyer whose W1 work is simulation, as much of European public supercomputing is, reads the FP64 row and not the AI price list, and notes that AMD's FP64 part, the MI430X, is *expected* in 2027 (AMD, product page).
6. **Treat 2027 dates as the vendor's.** All 15 GPU systems at European sites in the top 50 of the list use NVIDIA or AMD parts. LUMI-AI and the AI Gigafactories are *expected* by EuroHPC and AMD, and allocation and export-control status for European customers are not established. A programme that depends on a date in 2027 depends on a vendor's or a funder's statement.

### Across the usage modes

The demand side of GPU hardware by usage mode is the book's reading of the series' modes. The chapter's evidence quantifies none of them (Chapters 14 and 15).

| Usage mode | Dominant GPU workload | What the generation record implies |
|---|---|---|
| **Mode 0 Ambient AI** | Mostly W5 Perceive at the edge | Little data-centre GPU time; the limit is not the data-centre GPU (Chapter 7). |
| **Mode 1 Conversational assistants** | W2 and W3 at interactive latency, short to medium context | The batch-1 decode bound and HBM capacity for concurrent users matter more than peak FLOPS. |
| **Mode 2 Embedded workplace assistants** | W2 and W3 with retrieval (W4 Retrieve and embed), steady daytime load | As Mode 1, with a fixed estate that is busy in business hours only. |
| **Mode 3 Agentic work tools** | W2-heavy: long contexts and repeated tool loops | Capacity for long contexts and prompt reuse: the spare-HBM column of Table 6. |
| **Mode 4 Built AI applications** | W2 and W3 at volume, some W1 fine-tuning | A choice among SKUs on the ledger and the portability test of Chapter 12. |
| **Mode 5 Autonomous production agents** | Sustained W2 and W3, many concurrent streams | High batch is available, so the compute-bound regime of Table 6 matters; rack power is a question for Chapters 16 and 17 and is not shown here. |

### Nordvik Region and Hansa Mutual

*Illustrative, and consistent with `docs/EXAMPLE_ORGANISATIONS.md`; the figures of this chapter are inputs and not the organisations' own.*

**Nordvik Region** has no data centre of its own and runs on a regional shared-services platform and a public cloud contract, so its interactive assistants (W2 and W3) are served from cloud GPU instances. From this chapter it takes a requirement and not a product: every offer states, per instance, the GPU SKU, the HBM in GB, the precision, the dense or sparse basis of any throughput figure and the scope. The profile below records it. The Analytics and Optimisation Unit's simulation and model development use a national or EuroHPC allocation, where FP64 throughput matters and not the low-precision peak.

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

**Hansa Mutual** runs commercial cloud inside the Union for its claims and underwriting assistants, colocation space in Germany for a fixed inference estate serving regulated workloads, and a research cluster. Two consequences follow. The colocation estate is where the power question of section 5 bites: for a GB200 NVL72-class rack the one documented figure is about 120 kW, and for Rubin and Helios no rack figure is public, so the contract needs a stated range and not a point (Chapters 16 and 17). Compute that entities outside the Union use sits in a separate arrangement under export-control review, as the profile says; the register should record 91 FR 74970 as a source, with an owner who reads it against *AI Export Control* (Chapter 6), and no destination as licence-free on the strength of this chapter.

## Summary

This chapter followed the GPU from Volta to Rubin, with the AMD and Intel parts beside it. It concerns **L1 Silicon**, **L2 Memory** and **L3 Interconnect**, touches **L4 Facility** only through the one documented rack power, and concerns **W1 Train**, **W2 Prefill** and **W3 Decode**. A GPU suits regular, dense work and is poor at divergent control flow, at decode below a batch of some 200 to 450 streams and, in the latest AI-oriented parts, at FP64. Nearly every product figure is an E3 specification or an E4 vendor claim; delivered fractions are 47 to 73 per cent for one 2024 matrix-multiply study and 38 to 52 per cent for end-to-end training in three runs; and Rubin's 50 PFLOPS is a sparse specification not comparable with Blackwell's dense figures.

**T0**, that the binding constraint moves, is supported for the balance of the part and for W3 below the ridge batch: the ratio of dense arithmetic to bandwidth rose from Volta to Hopper, was roughly flat to Blackwell with one fall at the H200, and rose again on the Rubin page figures. It is not decided for W1, and the step to **L4 Facility** in deployments is the book's expectation, resting on Chapters 16 and 17. **T1**, that fit beats rank, is open from this chapter alone; Chapters 5, 6 and 14 complete it. **T2**, that the token ledger is the unit, is motivated and not tested: the chapter holds no ledger evidence, and Chapter 15 tests it. **T3** is not tested here. **T5**, that dependency is an architectural risk, is open: the software dependency is documented, its cost is not measured, and the export-control position for Europe was not established.

The strongest counter-position is that the lead is mainly software and ecosystem, in its strongest form that software and architecture are co-designed and cannot be separated by one measurement. At 2024 specification parity the one independent study points to software at the framework level; at rack scale the 72-GPU domain is an architectural component whose AMD counterpart had been in volume shipment, by AMD's account, for one quarter. How much of the delivered gap is each at the current generation stays open. Of the 15 GPU systems at European sites in the top 50 of the November 2026 list, all use NVIDIA or AMD accelerators. Chapter 5 turns to the accelerators that gave up generality for dense matrix work: the TPU and the custom ASICs of the hyperscalers.

## Sources

1. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
2. **NVIDIA Corporation (2017).** *NVIDIA Tesla V100 GPU Architecture: the world's most advanced data center GPU* (white paper WP-08608-001_v1.1, August 2017). NVIDIA. ([401, NVIDIA, 2017](29_references.md#source-401))
3. **NVIDIA Corporation (2020).** *NVIDIA A100 Tensor Core GPU Architecture: unprecedented acceleration at every scale* (white paper V1.0). NVIDIA. ([402, NVIDIA, 2020](29_references.md#source-402))
4. **NVIDIA Corporation (2020).** *NVIDIA's New Ampere Data Center GPU in Full Production* (press release, 14 May 2020). NVIDIA Newsroom. ([403, NVIDIA, 2020](29_references.md#source-403))
5. **NVIDIA Corporation (n.d.).** *NVIDIA A100 Tensor Core GPU* (product page with specification table for the A100 80GB). NVIDIA. ([404, NVIDIA, n.d.](29_references.md#source-404))
6. **NVIDIA Corporation (2017).** *Top AI Researchers Receive First NVIDIA Tesla V100s* (NVIDIA Technical Blog, 24 July 2017). NVIDIA. ([405, NVIDIA, 2017](29_references.md#source-405))
7. **Andersch, M., Palmer, G., Krashinsky, R., Stam, N., Mehta, V., Brito, G. and Ramaswamy, S. (2022).** *NVIDIA Hopper Architecture In-Depth* (NVIDIA Technical Blog, 22 March 2022). NVIDIA. ([406, Andersch et al., 2022](29_references.md#source-406))
8. **NVIDIA Corporation (n.d.).** *NVIDIA H100 Tensor Core GPU* (product page with specification table). NVIDIA. ([407, NVIDIA, n.d.](29_references.md#source-407))
9. **NVIDIA Corporation (2023).** *NVIDIA Hopper GPUs Expand Reach as Demand for AI Grows* (press release, 21 March 2023). NVIDIA Newsroom. ([408, NVIDIA, 2023](29_references.md#source-408))
10. **NVIDIA Corporation (n.d.).** *NVIDIA H200 Tensor Core GPU* (product page with specification table). NVIDIA. ([409, NVIDIA, n.d.](29_references.md#source-409))
11. **NVIDIA Corporation (2023).** *NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform* (press release, 13 November 2023). NVIDIA Newsroom. ([410, NVIDIA, 2023](29_references.md#source-410))
12. **NVIDIA Corporation (n.d.).** *NVIDIA HGX Platform* (specification table for HGX B300 and HGX B200). NVIDIA. ([411, NVIDIA, n.d.](29_references.md#source-411))
13. **NVIDIA Corporation (n.d.).** *NVIDIA DGX B200* (product page with specification table). NVIDIA. ([412, NVIDIA, n.d.](29_references.md#source-412))
14. **NVIDIA Corporation (n.d.).** *NVIDIA GB200 NVL72* (product page with specification table). NVIDIA. ([413, NVIDIA, n.d.](29_references.md#source-413))
15. **NVIDIA Corporation (2026).** *DGX GB200 and DGX GB300 User Guide: Hardware overview* (page last updated 17 September 2026). NVIDIA Docs. ([414, NVIDIA, 2026](29_references.md#source-414))
16. **Aubrey, K. and Stam, N. (2025).** *Inside NVIDIA Blackwell Ultra: the chip powering the AI factory era* (NVIDIA Technical Blog, 22 August 2025, updated 24 September 2025). NVIDIA. ([415, Aubrey & Stam, 2025](29_references.md#source-415))
17. **NVIDIA Corporation (n.d.).** *NVIDIA GB300 NVL72* (product page with specification table). NVIDIA. ([416, NVIDIA, n.d.](29_references.md#source-416))
18. **NVIDIA Corporation (2017).** *NVIDIA Launches Revolutionary Volta GPU Platform, Fueling Next Era of AI and High Performance Computing* (press release, 10 May 2017). NVIDIA Newsroom. ([417, NVIDIA, 2017](29_references.md#source-417))
19. **NVIDIA Corporation (2025).** *NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025* (press release, 26 February 2025). NVIDIA Newsroom. ([418, NVIDIA, 2025](29_references.md#source-418))
20. **NVIDIA Corporation (n.d.).** *NVIDIA Vera Rubin NVL72* (product page with specification table, HTML version). NVIDIA. ([419, NVIDIA, n.d.](29_references.md#source-419))
21. **Aubrey, K. (2026).** *Inside the NVIDIA Rubin Platform: Six New Chips, One AI Supercomputer* (NVIDIA Technical Blog, 5 January 2026, updated 16 March 2026). NVIDIA. ([420, Aubrey, 2026](29_references.md#source-420))
22. **NVIDIA Corporation (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027* (press release, 17 November 2026). NVIDIA Investor Relations. ([421, NVIDIA, 2026](29_references.md#source-421))
23. **Super Micro Computer, Inc. (2026).** *NVIDIA Vera Rubin NVL72 (SRS-VR-NVL72) datasheet.* Supermicro. ([422, Supermicro, 2026](29_references.md#source-422))
24. **NVIDIA Corporation (2026).** *CUDA Programming Guide, v13.5: 1.2 Programming Model* (last updated 31 October 2026). NVIDIA Docs. ([423, NVIDIA, 2026](29_references.md#source-423))
25. **NVIDIA Corporation (2026).** *CUDA Programming Guide, v13.5: Compute Capabilities* (appendix, last updated 31 October 2026). NVIDIA Docs. ([424, NVIDIA, 2026](29_references.md#source-424))
26. **AMD (2026).** *AMD Instinct MI355X GPU* (product brief). Advanced Micro Devices, Inc. ([425, AMD, 2026](29_references.md#source-425))
27. **AMD (2026).** *AMD Instinct MI350X GPU* (product brief). Advanced Micro Devices, Inc. ([426, AMD, 2026](29_references.md#source-426))
28. **AMD (2025).** *AMD Instinct MI300X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([427, AMD, 2025](29_references.md#source-427))
29. **AMD (2025).** *AMD Instinct MI300A APU* (data sheet). Advanced Micro Devices, Inc. ([428, AMD, 2025](29_references.md#source-428))
30. **AMD (2025).** *AMD Instinct MI325X Accelerator* (data sheet). Advanced Micro Devices, Inc. ([429, AMD, 2025](29_references.md#source-429))
31. **AMD (2026).** *AMD Instinct MI250X Accelerators* (product page with specifications). Advanced Micro Devices, Inc. ([430, AMD, 2026](29_references.md#source-430))
32. **AMD (2026).** *Introducing AMD CDNA 5 Architecture: Enabling the Future of Frontier AI With the AMD Helios Rackscale Solution* (white paper). Advanced Micro Devices, Inc. ([431, AMD, 2026](29_references.md#source-431))
33. **AMD (2026).** *AMD Helios Rack-Scale Solution* (brochure). Advanced Micro Devices, Inc. ([432, AMD, 2026](29_references.md#source-432))
34. **AMD (2026).** *AMD Instinct MI455X GPUs* (product page with specifications, launch date 23 July 2026). Advanced Micro Devices, Inc. ([433, AMD, 2026](29_references.md#source-433))
35. **AMD (2026).** *AMD Instinct MI430X GPUs* (product page). Advanced Micro Devices, Inc. ([434, AMD, 2026](29_references.md#source-434))
36. **AMD (2026).** *AMD Third Quarter 2026 Financial Results: Prepared Remarks* (3 November 2026). Advanced Micro Devices, Inc. ([435, AMD, 2026](29_references.md#source-435))
37. **AMD (2023).** *AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD Instinct MI300 Series* (press release, 6 December 2023). Advanced Micro Devices, Inc. ([436, AMD, 2023](29_references.md#source-436))
38. **AMD (2024).** *AMD Delivers Leadership AI Performance with AMD Instinct MI325X Accelerators* (press release, 10 October 2024). Advanced Micro Devices, Inc. ([437, AMD, 2024](29_references.md#source-437))
39. **AMD (2025).** *AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, Software and Systems at Advancing AI 2025* (press release, 12 June 2025). Advanced Micro Devices, Inc. ([438, AMD, 2025](29_references.md#source-438))
40. **TOP500 (2026).** *TOP500 List, November 2026 (68th edition)* . TOP500.org. ([439, TOP500, 2026](29_references.md#source-439))
41. **LUMI (2026).** *GPU nodes - LUMI-G* (LUMI documentation). CSC and the LUMI consortium. ([440, LUMI, 2026](29_references.md#source-440))
42. **EuroHPC Joint Undertaking (2026).** *EuroHPC JU Signs Contract to Deploy the LUMI-AI Supercomputer* (press release, 31 August 2026). EuroHPC JU. ([441, EuroHPC JU, 2026](29_references.md#source-441))
43. **Intel (2025).** *Intel Gaudi 3 AI Accelerator White Paper* (technical paper, V1 Rev. 2, March 2025). Intel Corporation. ([442, Intel, 2025](29_references.md#source-442))
44. **Kaplan, R. (2024).** *Intel Gaudi 3 AI Accelerator* (Hot Chips 2024 presentation, August 2024). Intel Corporation. ([443, Kaplan, 2024](29_references.md#source-443))
45. **Intel (2025).** *CEO/CFO Earnings Call Comments, Q4 and full-year 2024* (prepared remarks of interim co-CEOs Holthaus and Zinsner, 30 January 2025). Intel Corporation. ([444, Intel, 2025](29_references.md#source-444))
46. **Mohan, S. and Jiang, H. (2026).** *Crescent Island: GPU Designed for Agentic AI Inference* (Hot Chips 2026 presentation, August 2026). Intel Corporation. ([445, Mohan & Jiang, 2026](29_references.md#source-445))
47. **Intel (2026).** *Intel Accelerates Open Infrastructure for the Agentic AI Era* (newsroom article, OCP Global Summit, October 2026; the page shows no date). Intel Corporation. ([446, Intel, 2026](29_references.md#source-446))
48. **Intel (2025).** *IBM Cloud is First Service Provider to Deploy Intel Gaudi 3* (newsroom article, 1 May 2025). Intel Corporation. ([447, Intel, 2025](29_references.md#source-447))
49. **Intel (2026).** *Intel Data Center GPU Max 1550: Product Specifications* (ARK). Intel Corporation. ([448, Intel, 2026](29_references.md#source-448))
50. **AMD (2026).** *AMD Delivers Its Broadest MLPerf Inference 6.1 Submission* (blog, 16 September 2026). Advanced Micro Devices, Inc. ([449, AMD, 2026](29_references.md#source-449))
51. **MLCommons (2026).** *New MLPerf Inference v6.1 benchmark results* (published 16 September 2026). MLCommons Association. ([450, MLCommons, 2026](29_references.md#source-450))
52. **MLCommons (2026).** *MLPerf Training v6.1 results* (published 16 November 2026). MLCommons Association. ([451, MLCommons, 2026](29_references.md#source-451))
53. **MLCommons (2026).** *MLPerf Inference rules (inference_rules.adoc), inference_policies repository.* MLCommons Association. ([454, MLCommons, 2026](29_references.md#source-454))
54. **MLCommons (2026).** *MLPerf submission rules (submission_rules.adoc), policies repository.* MLCommons Association. ([455, MLCommons, 2026](29_references.md#source-455))
55. **MLCommons (2026).** *MLPerf Results Messaging Guidelines.* MLCommons Association. ([456, MLCommons, 2026](29_references.md#source-456))
56. **NVIDIA (2026).** *NVIDIA Vera Rubin NVL72 achieves up to 2x Blackwell Ultra performance in MLPerf Training v6.1* (16 November 2026). NVIDIA Technical Blog. ([457, NVIDIA, 2026](29_references.md#source-457))
57. **NVIDIA (2026).** *NVIDIA Vera Rubin NVL72 delivers leading performance in MLPerf Inference v6.1 debut* (16 September 2026). NVIDIA Blog. ([458, NVIDIA, 2026](29_references.md#source-458))
58. **Intel (2026).** *Intel software optimizations boost AI inference in MLPerf v6.1.* Intel Newsroom. ([460, Intel, 2026](29_references.md#source-460))
59. **AMD (2026).** *AMD Instinct GPUs MLPerf Inference v6.0 submission.* ROCm Blogs, Advanced Micro Devices. ([461, AMD, 2026](29_references.md#source-461))
60. **SemiAnalysis (2026).** *InferenceX (formerly InferenceMAX): open-source continuous inference benchmark, repository README.* GitHub, SemiAnalysisAI. ([462, SemiAnalysis, 2026](29_references.md#source-462))
61. **Patel, D., Quilici, C., Shan, B. et al. (2026).** *InferenceX v2: NVIDIA Blackwell vs AMD vs Hopper* (16 February 2026). SemiAnalysis. ([463, Patel et al., 2026](29_references.md#source-463))
62. **Shan, B., Ibarra, A., Quilici, C. et al. (2026).** *Vera Rubin NVL72 agentic inference* (14 September 2026). SemiAnalysis. ([464, Shan et al., 2026](29_references.md#source-464))
63. **Patel, D., Nishball, D. and Knuhtsen, R. (2024).** *MI300X vs H100 vs H200 benchmark part 1: training, CUDA moat still alive* (22 December 2024). SemiAnalysis. ([466, Patel et al., 2024](29_references.md#source-466))
64. **AMD (2026).** *ROCm system requirements (Linux): supported GPUs and operating systems.* ROCm Documentation, Advanced Micro Devices. ([468, AMD, 2026](29_references.md#source-468))
65. **AMD (2026).** *What is HIP?* HIP Documentation, Advanced Micro Devices. ([469, AMD, 2026](29_references.md#source-469))
66. **NVIDIA Corporation (2026).** *Annual report on Form 10-K for the fiscal year ended 25 January 2026.* U.S. Securities and Exchange Commission. ([470, NVIDIA, 2026](29_references.md#source-470))
67. **Autorité de la concurrence (2024).** *Opinion 24-A-05 of 28 June 2024 on the competitive functioning of the generative artificial intelligence sector* (English translation; only the French version is authentic). Autorité de la concurrence. ([471, Autorité de la concurrence, 2024](29_references.md#source-471))
68. **Martin, A., Liu, G., Ladd, W., Lee, S., Gounley, J. P., Vetter, J. S., Patel, S., Rizzi, S., Mateevitsi, V., Insley, J. and Randles, A. (2023).** *Performance evaluation of heterogeneous GPU programming frameworks for hemodynamic simulations.* In: Proceedings of the SC '23 Workshops, ACM, pp. 1126-1137. DOI 10.1145/3624062.3624188. ([472, Martin et al., 2023](29_references.md#source-472))
69. **Dash, S., Lyngaas, I., Yin, J., Wang, X., Egele, R., Cong, G., Wang, F. and Balaprakash, P. (2023).** *Optimizing distributed training on Frontier for large language models.* arXiv:2312.12705 (v1 20 December 2023; later presented at ISC High Performance 2024, venue per search result only). ([473, Dash et al., 2023](29_references.md#source-473))
70. **Hatanpää, V. (2024).** *Scaling the pre-training of large language models of 100B parameters to thousands of AMD MI250X GPUs on LUMI* (10 January 2024). CSC, LUMI Supercomputer. ([474, Hatanpää, 2024](29_references.md#source-474))
71. **Bureau of Industry and Security, U.S. Department of Commerce (2026).** *Addressing Remote Access to Advanced Semiconductors (interim final rule, 91 FR 74970, document 2026-23529).* Federal Register, 19 November 2026. ([475, BIS, 2026](29_references.md#source-475))
72. **Bureau of Industry and Security, U.S. Department of Commerce (2025).** *Department of Commerce Announces Rescission of Biden-Era Artificial Intelligence Diffusion Rule, Strengthens Chip-Related Export Controls.* BIS press release, 13 May 2025. ([476, BIS, 2025](29_references.md#source-476))
73. **TOP500.org (2026).** *TOP500 List, November 2026 (68th edition), ranks 1 to 100.* TOP500.org. ([477, TOP500, 2026](29_references.md#source-477))
74. **EuroHPC Joint Undertaking (2025).** *JUPITER officially propels Europe into the exascale era.* EuroHPC JU news, 17 November 2025. ([479, EuroHPC JU, 2025](29_references.md#source-479))
75. **EuroHPC Joint Undertaking (2026).** *EuroHPC supercomputers confirm Europe's strong position in global rankings, as preparations advance for the next generation of computing.* EuroHPC JU news, 16 November 2026. ([480, EuroHPC JU, 2026](29_references.md#source-480))
76. **EuroHPC Joint Undertaking (2026).** *Inauguration of SOL, a new quantum computer, together with LISA, the upgrade of the Leonardo supercomputer.* EuroHPC JU news, 11 June 2026. ([481, EuroHPC JU, 2026](29_references.md#source-481))
77. **Axner, L. (EuroHPC Joint Undertaking) (2026).** *AI Factories update: EuroHPC AIF infrastructure and services* (slide deck, file dated 2026-01-15). European Economic and Social Committee. ([482, Axner, 2026](29_references.md#source-482))
78. **EuroHPC Joint Undertaking (2026).** *EuroHPC JU signs contract to deploy a new AI-optimised supercomputer in Sweden.* EuroHPC JU news, 21 April 2026. ([483, EuroHPC JU, 2026](29_references.md#source-483))
79. **EuroHPC Joint Undertaking (2026).** *The EuroHPC Joint Undertaking launches the AI Gigafactories Call.* EuroHPC JU news, 30 July 2026. ([484, EuroHPC JU, 2026](29_references.md#source-484))
80. **Deutsche Telekom AG (2026).** *Germany's first AI factory for industry officially goes into operation in Munich.* Telekom media information, 4 February 2026. ([486, Deutsche Telekom, 2026](29_references.md#source-486))
81. **Deutsche Telekom AG (2026).** *AI demand rises: Deutsche Telekom expands AI factory in Munich.* Telekom media information, 9 November 2026. ([487, Deutsche Telekom, 2026](29_references.md#source-487))
82. **NVIDIA (2026).** *France Advances Europe's AI Future With NVIDIA Technologies.* NVIDIA blog, 17 June 2026. ([488, NVIDIA, 2026](29_references.md#source-488))
83. **Llama Team, AI @ Meta (2024).** *The Llama 3 Herd of Models.* arXiv:2407.21783v3, 23 November 2024. ([489, Llama Team, 2024](29_references.md#source-489))
84. **Narayanan, D., Shoeybi, M., Casper, J. et al. (2021).** *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM.* arXiv:2104.04473. ([491, Narayanan et al., 2021](29_references.md#source-491))
85. **Pope, R., Douglas, S., Chowdhery, A. et al. (2023).** *Efficiently Scaling Transformer Inference.* Proceedings of Machine Learning and Systems 5 (MLSys 2023) (arXiv:2211.05102). ([492, Pope et al., 2023](29_references.md#source-492))
86. **Yuan, Z., Shang, Y., Zhou, Y. et al. (2024).** *LLM Inference Unveiled: Survey and Roofline Model Insights.* arXiv:2402.16363v6, 1 May 2024 (preprint). ([493, Yuan et al., 2024](29_references.md#source-493))
87. **Lindholm, E., Nickolls, J., Oberman, S. and Montrym, J. (2008).** *NVIDIA Tesla: A Unified Graphics and Computing Architecture.* IEEE Micro 28(2), 39-55. ([494, Lindholm et al., 2008](29_references.md#source-494))
88. **NVIDIA (2026).** *CUDA Programming Guide, v13.5 (last updated 31 October 2026), section 3.2.2.1 SIMT Execution Model.* NVIDIA Corporation. ([495, NVIDIA, 2026](29_references.md#source-495))
89. **NVIDIA (2025).** *Thousands of NVIDIA Grace Blackwell GPUs Now Live at CoreWeave, Propelling Development for AI Pioneers* (NVIDIA Blog, 15 April 2025). NVIDIA. ([496, NVIDIA, 2025](29_references.md#source-496))
90. **Intel (n.d.).** *oneAPI: A New Era of Heterogeneous Computing* (overview page, undated, retrieved 2026-12-04). Intel Corporation. ([497, Intel, n.d.](29_references.md#source-497))
