# TPUs and custom ASICs: systolic arrays at hyperscale {#tpus-and-custom-asics}

The merchant GPU of Chapter 4 is one answer to the question of how to build **L1 Silicon** for matrix arithmetic. This chapter treats the other answer: accelerators designed by or for a single large buyer, from the systolic arrays of Google's TPU line to AWS Trainium and Inferentia, Microsoft Maia and Meta MTIA, the designs that OpenAI and others have announced, and the Chinese and European efforts. It concerns **L1 Silicon** first and then **L2 Memory** and **L3 Interconnect**, because that is where these parts differ most from a GPU, and it concerns the workload classes **W1 Train**, **W2 Prefill** and **W3 Decode**. It tests T1 (fit beats rank), T2 (the token ledger is the unit) and T5 (dependency is an architectural risk), and it returns evidence to T0 where one product line shows the binding constraint moving. Every figure carries an evidence grade from E1 to E5 (Chapter 2), and the chapter says where the only grade available is E4, vendor-reported. The state of the record is as of 2026-12-04.

*Research question: Does the public record support the claim that custom accelerators will displace merchant GPUs for inference, and what follows for a European organisation that can reach these parts only as a cloud service?*

*Answer in brief: The record supports a narrower claim. Custom accelerators serve stable, high-volume workloads of the companies that design or finance them, and the capital committed is large. The record does not show displacement: no operator discloses a workload share, no audited inference result for a TPU, Trainium, Maia or MTIA part was found, and the designers keep buying merchant GPUs. A buyer can compare chip-hour prices, which are not token prices. A European organisation reaches these parts as cloud services, with thinner availability and higher list prices, and no European-designed data-centre accelerator has published inference results.*

![Decision path for custom silicon: stable workload, volume, software capacity, financing, or renting the result as a service](images/diagram_05_custom_silicon_decision.png)

<!-- Diagram description for the graphic-designer: a left-to-right decision flow of at most 12 boxes. Start: "Workload stable and high volume?" If no: "Merchant GPU or rented service". If yes: "Own software and compiler capacity?" If no: "Rent as a cloud service". If yes: "Design partner and financing in place?" If no: "Rent as a cloud service". If yes: "Custom accelerator programme". A side note on the programme box: "Volume risk and NRE sit with the buyer". A second side note on the rented-service box: "Priced per chip-hour, not per token". GEON classes: graphite for decisions, copper for the two outcomes, muted for the notes. Labels at most 7 words and 45 characters. -->

*Figure 5.1: The decision that custom silicon puts to a buyer. A European public authority or insurer normally sits on the "rent as a cloud service" branches.*

## The propositions this chapter tests

The chapter argues seven propositions. They are the author's working conclusions, not findings of any source, and "What this means" returns to each with a verdict.

1. The efficiency case for custom accelerators is an energy argument that no longer separates a custom matrix unit from a GPU tensor core; what remains is the system around the unit.
2. In the TPU line, memory and fabric changed more than the matrix peak.
3. A price per chip-hour is not a price per token.
4. Custom silicon is a financing and volume decision, and the record holds no primary figure for what a design costs.
5. Independent evidence on custom-chip inference is thin.
6. The record shows segmentation, not displacement.
7. For a European organisation custom silicon is a rented service, and European-designed accelerators have no published inference results.

## What a custom accelerator is

### The energy argument

The case for specialised silicon rests on where the energy goes. Horowitz's 2014 analysis for the ISSCC gives the numbers that later authors cite. In 45 nm technology a DRAM access cost 1 to 2 nJ, against about 10 pJ for an internal cache access or an arithmetic operation, "a couple of orders-of-magnitude" more. A simple in-order processor spent about 70 pJ per instruction, against a few pJ for the operation itself. The same paper adds that "the dollar cost of creating custom solutions is also high" ([575, Horowitz, 2014](29_references.md#source-575)). Hennessy and Patterson's Turing lecture restates the point: a 32 KB cache access costs about 200 times the energy of a 32-bit integer add, and domain-specific architectures reach higher efficiency partly through a better use of the memory hierarchy ([577, Hennessy & Patterson, 2019](29_references.md#source-577)). Both are E2.

The limits matter. The Horowitz figures are for 45 nm in 2014 and concern DRAM, not the stacked HBM of 2026. The 70 pJ figure describes a simple in-order core, and the paper notes that wide SIMD engines amortise instruction cost, as a GPU does. The Hennessy and Patterson lecture is a position paper and a forecast of 2018 to 2019. It predicted specialisation, not the GPU's adoption of the matrix unit.

### The systolic array

A systolic array is a grid of multiply-accumulate cells in which each value, once read from memory, passes from cell to cell and is reused many times before a result leaves the array. Google's 2017 paper on the first TPU describes the arrangement used there. The matrix unit holds 65,536 8-bit multiply-accumulate cells in a 256 by 256 grid. Weights are preloaded from the top, data flows in from the left, and a 256-element multiply-accumulate moves through the array as a diagonal wavefront. The paper states the purpose: "the matrix unit uses systolic execution to save energy by reducing reads and writes of the Unified Buffer". The chip was deployed in Google data centres from 2015 for neural-network inference, with a peak of 92 TOPS at 8-bit integer precision and 28 MiB of software-managed on-chip memory ([501, Jouppi et al., 2017](29_references.md#source-501)).

The same paper reports what limited the chip. On Google's production workloads, multilayer perceptrons and LSTMs were bound by memory bandwidth and only convolutional networks by arithmetic. A model with fourfold memory bandwidth gave about three times the average performance, while a faster clock gave almost nothing for those two classes. Convolutional networks were 5% of Google's inference demand. The paper's widely quoted result, about 15 to 30 times the speed and 30 to 80 times the TOPS per watt of contemporary CPUs and GPUs, is a Google-run comparison on Google's workloads against 2015-era parts (Haswell and K80), so it is E4 and says nothing about a 2026 GPU ([501, Jouppi et al., 2017](29_references.md#source-501)). For most of Google's workload the chip was limited by memory, not arithmetic.

### What a GPU already has

The matrix unit no longer distinguishes a custom accelerator. NVIDIA's Volta tensor core operates on 4 by 4 matrices ([401, NVIDIA, 2017](29_references.md#source-401)), each streaming multiprocessor executes threads in warps of 32 under SIMT ([423, NVIDIA, 2026](29_references.md#source-423)), and a Blackwell-class GPU is specified at up to 192 GB of HBM3e at up to 8 TB/s ([415, Aubrey & Stam, 2025](29_references.md#source-415)). What differs is how a matrix unit is fed. TPUs use one large array per core, 128 by 128 on v5p and earlier and 256 by 256 on v6e and the seventh generation ([506, Google Cloud, 2026](29_references.md#source-506)), where a GPU schedules many small units through threads. No measurement in the record isolates the effect on utilisation, so the book treats this as a design difference and does not rank it. Chapter 4 describes the GPU side.

## Google's TPU: the record from 2015 to 2026

Google's TPU has the longest public record of the custom accelerators in this chapter, partly in peer-reviewed papers by its designers (E2) and partly in cloud documentation (E3). Table 5.1 lists what has been available. Figures are vendor-printed peaks, not results.

**Table 5.1: Google TPU generations that have been available, as of 2026-12-04**

| Product | Year available | Key figures per chip (peak, precision stated) | Grade | Source | Limitation |
|---|---|---|---|---|---|
| TPU v1 | 2015, in Google data centres only | 92 TOPS INT8; 65,536 MACs; 28 MiB on-chip; 34 GB/s DDR3; 700 MHz; 28 nm | E2 | ([501, Jouppi et al., 2017](29_references.md#source-501)) | Inference only; Google's workloads; peak |
| TPU v2 | Year not stated in the sources opened | Custom ICI fabric; pods up to 256 chips; two TensorCores per chip | E2, E3 | ([503, Jouppi et al., 2021](29_references.md#source-503)) ([513, Google Cloud, 2026](29_references.md#source-513)) | Per-chip FLOPS and HBM not on the vendor page; legacy API, bug and security fixes only |
| TPU v3 | 2018 | 123 TFLOPS bf16; 32 GiB HBM at 900 GB/s; 1,024-chip pod; liquid cooled | E3 | ([512, Google Cloud, 2026](29_references.md#source-512)) ([502, Jouppi et al., 2023](29_references.md#source-502)) ([503, Jouppi et al., 2021](29_references.md#source-503)) | Peak; HBM bandwidth from the vendor page only |
| TPU v4 | 2020 | 275 TFLOPS bf16 or int8; 32 GiB HBM at 1,200 GB/s; 4,096-chip pod with optical circuit switches | E2, E3 | ([502, Jouppi et al., 2023](29_references.md#source-502)) ([511, Google Cloud, 2026](29_references.md#source-511)) | Peak; Google-authored paper |
| TPU v5e | 2023 (GA announced 9 November) | 197 TFLOPS bf16; 393 TOPS int8; 16 GiB HBM at 819 GB/s; 256-chip pod | E3 | ([510, Google Cloud, 2026](29_references.md#source-510)) ([518, Google Cloud, 2023](29_references.md#source-518)) | Peak; the 2.3x and 2.7x price-performance claims versus v4 are E4 and Google's footnote says they are not an MLPerf metric |
| TPU v5p | 2024 (GA announced 9 April; access by request from 6 December 2023) | 459 TFLOPS bf16; 95 GiB HBM at 2,765 GB/s; 8,960-chip pod | E3 | ([509, Google Cloud, 2026](29_references.md#source-509)) ([516, Google Cloud, 2023](29_references.md#source-516)) ([517, Google Cloud, 2024](29_references.md#source-517)) | Peak; the book states no FP8 figure because the vendor page entry for it is ambiguous |
| Trillium (v6e) | 2024 (GA 11 December per Google's blog, 16 December per its release notes) | 918 TFLOPS bf16; 1,836 TOPS int8; 32 GB HBM at 1,638 GB/s; 256-chip pod | E3 | ([508, Google Cloud, 2026](29_references.md#source-508)) ([515, Google Cloud, 2024](29_references.md#source-515)) ([505, Google Cloud, 2026](29_references.md#source-505)) | Peak; the five-day date conflict is unresolved; "4.7x peak compute" versus the previous generation is E4 |
| Ironwood (TPU7x) | 2026 (GA 31 March per release notes; preview 24 November 2025) | 2,307 TFLOPS bf16; 4,614 TFLOPS FP8; 192 GiB HBM at 7,380 GB/s; 9,216-chip pod | E3 | ([507, Google Cloud, 2026](29_references.md#source-507)) ([505, Google Cloud, 2026](29_references.md#source-505)) ([514, Google Cloud, 2025](29_references.md#source-514)) | Peak; dense or sparse not stated; Google's blog of 6 November 2025 said "in the coming weeks" |

Four features of the record deserve comment. First, the pod grew faster than the chip. Between v5e and Ironwood the per-chip bf16 peak grew about 11.7 times (197 to 2,307 TFLOPS), HBM bandwidth about 9.0 times and HBM capacity 12 times (16 to 192 GiB), while the pod grew 36 times (256 to 9,216 chips), arithmetic that is the book's (E5). The optical circuit switches behind the large pods, introduced with v4, account for under 5% of system cost and under 3% of system power by Google's own accounting ([502, Jouppi et al., 2023](29_references.md#source-502)). That is an L3 design choice with a stated, unaudited price.

Second, bandwidth per unit of arithmetic did not rise steadily. HBM bandwidth divided by the bf16 peak gives, in GB/s per TFLOPS, 4.4 for v4, 4.2 for v5e, 6.0 for v5p, 1.8 for Trillium and 3.2 for Ironwood (E5, derived from Table 5.1). Trillium cut the ratio and Ironwood restored part of it: a design rebalanced at each step, not a monotone move.

Third, Google tailors parts to a workload class. Recent TPUs carry SparseCores, dataflow processors for embedding lookups, four per chip on v5p, two on v6e and four on TPU7x ([506, Google Cloud, 2026](29_references.md#source-506)). On TPU v4 they gave 5 to 7 times the speed on embedding-heavy models for about 5% of die area and power ([502, Jouppi et al., 2023](29_references.md#source-502)), a Google-measured gain on Google's recommendation models. A block that serves one workload class is paid for in every chip, which bears on T1.

Fourth, Google's comparisons with GPUs are dated and self-selected. The v4 paper reports 1.2 to 1.7 times the speed and 1.3 to 1.9 times less power than the A100 at similar system sizes, and states that the H100 was not available to hyperscalers during the research ([502, Jouppi et al., 2023](29_references.md#source-502)). Benchmarks, precision and boundary are Google's choice, the A100 is two generations older than the GPUs of 2026, and the result is E4.

### What the benchmarks show

For training there is audited evidence. MLCommons records TPU entries in MLPerf Training v5.0 of 4 June 2025 ([524, MLCommons, 2025](29_references.md#source-524)) and Ironwood in v6.1 of 16 November 2026 ([451, MLCommons, 2026](29_references.md#source-451)). Google's post reports that 8,192 Ironwood chips reached the target quality of one benchmark in 1.70 minutes and 256 Blackwell Ultra GPUs one in 31.96 minutes ([459, Google Cloud, 2026](29_references.md#source-459)). The chip counts differ and the benchmarks may too, so the times do not compare the parts. The post is vendor-published, the audited table was not opened, and energy and cost are not stated. These are W1 results.

For inference the picture is thinner. The announcement of MLPerf Inference v6.1 of 16 September 2026 lists Google among 30 submitters and names five new accelerators, none a TPU, Trainium, Maia or MTIA ([450, MLCommons, 2026](29_references.md#source-450)). Google's supplemental statement describes a DeepSeek-R1 submission using A4X and NVIDIA Dynamo and names no TPU ([592, MLCommons, 2026](29_references.md#source-592)). The results database was not searched, so the finding is that no audited TPU inference result was identified, not that none exists.

### The eighth generation: announced, not available

Google announced TPU 8t and TPU 8i on 22 April 2026 as two separate chips and said both "will be generally available later this year" ([519, Vahdat, 2026](29_references.md#source-519)). No general-availability notice had been found on 2026-12-04, so both are announced and expected (Google), not available (Table 5.4). Google gives only FP4 peaks, 12.6 PFLOPS per 8t chip and 10.1 PFLOPS per 8i chip ([520, Google Cloud, 2026](29_references.md#source-520)), which are not comparable with Ironwood's 4,614 TFLOPS at FP8.

The split is informative even so. The inference chip (8i) is specified with 288 GB of HBM at 8,601 GB/s and 384 MB of SRAM, against 216 GB at 6,528 GB/s and 128 MB for the training chip (8t) ([520, Google Cloud, 2026](29_references.md#source-520)): 33% more capacity, 32% more bandwidth and three times the SRAM for a 20% lower FP4 peak (E5, derived). The book reads this as consistent with decode being limited by memory (W3, Chapter 2), from announced specifications and not a measurement.

### Who uses it

On its third-quarter 2026 call Alphabet said that Google now makes TPU systems available in customers' own data centres and through partners, and put the number of TPU customers at nearly 100, a count that differs between prepared remarks and the question period. Its cloud chief said TPU inventory is built only against committed contracts and that margins for individual products are not broken out ([579, Alphabet, 2026](29_references.md#source-579)). Anthropic announced on 23 October 2025 a plan to use up to one million TPUs and bring well over a gigawatt online in 2026 ([521, Anthropic, 2025](29_references.md#source-521)), and on 6 April 2026 an agreement with Google and Broadcom for multiple gigawatts of next-generation TPU capacity from 2027 ([522, Anthropic, 2026](29_references.md#source-522)). These are announced plans (E4) with no TPU generation named and no delivered counts.

## The hyperscalers' other designs

### AWS Inferentia and Trainium

AWS has shipped two chip families, and its pages count generations inconsistently, so the book counts by product name. Table 5.2 gives the record.

**Table 5.2: AWS Inferentia and Trainium, as of 2026-12-04**

| Product | Year available | Key figures (peak, precision stated) | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Inf1 | 2019 (GA 3 December) | Up to 16 chips per instance; AWS claims up to 3x throughput and up to 40% lower cost per inference than G4 (T4 GPU) instances | E4 | ([533, Amazon Web Services, 2019](29_references.md#source-533)) | Compared with a 2019 GPU instance; "up to"; Neuron documentation now says Inf1 is no longer supported ([536, Amazon Web Services, n.d.](29_references.md#source-536)) |
| Trn1 | 2022 (GA 10 October) | Up to 16 chips per instance; AWS claims up to 50% cost saving over comparable GPU instances for training NLP models | E4 | ([534, Amazon Web Services, 2022](29_references.md#source-534)) | Maximum figure; baseline instance not named |
| Inf2 | Year not recorded in the sources opened | 32 GB HBM per chip; 1 to 12 chips per instance; AWS claims up to 4x throughput and 10x lower latency than Inf1 | E3, E4 | ([535, Amazon Web Services, n.d.](29_references.md#source-535)) | Customer cost claims on the page are customer-reported |
| Trn2 | 2024 (GA 3 December, through Capacity Blocks in US East, Ohio) | Chip: 1,299 TFLOPS FP8 dense, 667 TFLOPS BF16 dense, 96 GiB at 2.9 TB/s; instance of 16 chips 20.8 PFLOPS FP8 | E3 | ([529, Amazon Web Services, 2024](29_references.md#source-529)) ([528, Amazon Web Services, n.d.](29_references.md#source-528)) ([530, Amazon Web Services, n.d.](29_references.md#source-530)) | Peaks; UltraServer (64 chips) was in preview on 3 December 2024 and its GA date was not found |
| Trn3 | 2025 (GA 2 December) | Chip: 2.52 PFLOPS FP8; 144 GB HBM3e at 4.9 TB/s; UltraServer up to 144 chips, 3 nm | E3 | ([525, Amazon Web Services, 2025](29_references.md#source-525)) ([527, Amazon Web Services, n.d.](29_references.md#source-527)) | Peak; dense or sparse basis of the FP8 figure not stated (see text); regions not listed on the page |

The Trn3 figure illustrates a recurring problem. AWS gives 2.52 PFLOPS of FP8 per chip ([525, Amazon Web Services, 2025](29_references.md#source-525)). The Neuron documentation lists 2,517 TFLOPS for MXFP8 and MXFP4 but 671 TFLOPS for BF16 dense ([527, Amazon Web Services, n.d.](29_references.md#source-527)), a ratio of 3.75, where Trainium2's dense FP8 to BF16 ratio is 1.95 (1,299 to 667 TFLOPS) ([528, Amazon Web Services, n.d.](29_references.md#source-528)). The documents do not show whether the Trn3 FP8 figure is dense, so the book does not compare it with other vendors' dense FP8 peaks.

AWS reports Trn3 gains over Trn2 UltraServers of up to 4.4 times the performance and 4 times the performance per watt, and on Bedrock more than 5 times the output tokens per megawatt at similar latency per user. Model, workload and latency are not stated, so these are E4 ([525, Amazon Web Services, 2025](29_references.md#source-525)). Trainium4 is announced only (Table 5.4).

Two facts bear on scale. AWS describes Project Rainier, a cluster for Anthropic, as featuring "nearly half a million Trainium2 chips", with no independent count ([537, Amazon, 2025](29_references.md#source-537)). Amazon's CEO said on the third-quarter 2026 call that the majority and most of Bedrock runs on Trainium and that revenue commitments for Trainium and Graviton each rose more than 20 times year on year, according to a third-party transcript ([584, Amazon.com, 2026](29_references.md#source-584)) and Amazon's own post ([539, Amazon, 2026](29_references.md#source-539)). A revenue commitment is not revenue, no base or percentage is given, and Bedrock is not all of Amazon's inference. Amazon intends to sell Trainium outside AWS from late 2027 (*expected*, Amazon). Anthropic, an Amazon investee, is among the customers behind the "up to 50%" cost claim, so that claim is not independent ([538, Amazon, 2025](29_references.md#source-538)) ([540, Amazon, 2026](29_references.md#source-540)).

The Neuron documentation says Inf1, generally available on 2019-12-03, "is no longer supported". The page is undated, so the date is unknown, but end of support fell less than seven years after launch ([536, Amazon Web Services, n.d.](29_references.md#source-536)). The software lifetime of a proprietary accelerator is part of its cost, and the vendor sets it.

### Microsoft Maia and Meta MTIA

**Table 5.3: Microsoft Maia and Meta MTIA, as of 2026-12-04**

| Product | Year available | Key figures (peak, precision stated) | Grade | Source | Limitation |
|---|---|---|---|---|---|
| Maia 100 | Disclosed at Hot Chips 2024; no deployment date, size or rentable instance found | About 820 mm2 on TSMC N5; 64 GB HBM2E at 1.8 TB/s; dense peak 3 POPS at 6-bit, 1.5 POPS at 9-bit, 0.8 POPS BF16; design TDP 700 W | E3 | ([542, Xu & Ramakrishnan, 2024](29_references.md#source-542)) | 6-bit and 9-bit peaks are not comparable with FP8 or FP4 |
| Maia 200 | 2026: in service in a Microsoft region in Iowa at the announcement of 26 January; not described as an Azure instance type | TSMC 3 nm; over 10 PFLOPS FP4 and over 5 PFLOPS FP8; 216 GB HBM3e at 7 TB/s; 272 MB SRAM; 750 W; Ethernet-based scale-up across up to 6,144 accelerators | E3 | ([541, Guthrie, 2026](29_references.md#source-541)) | Peaks; BF16 not given; no price; no European region named |
| MTIA v1 | Designed 2020; announced 18 May 2023 | TSMC 7 nm; 102.4 TOPS INT8; 51.2 TFLOPS FP16; 25 W; 128 MB SRAM; up to 128 GB LPDDR5 | E3 | ([545, Meta Platforms, 2023](29_references.md#source-545)) | Fleet size not stated |
| MTIA 2i | Deployed at scale by 2025 (Meta's ISCA 2025 paper) | TSMC 5 nm; 354 TFLOPS INT8; 177 TFLOPS FP16 or BF16 dense (double with sparsity); 256 MB SRAM at 2.7 TB/s; 64 to 128 GB LPDDR5 at 204.8 GB/s; no HBM; 85 W; 24 chips per server | E2 for the specification, E4 for performance claims | ([544, Coburn et al., 2025](29_references.md#source-544)) | Recommendation inference only; authors are Meta engineers |
| MTIA 300 | In production for ranking and recommendation training (Meta, March 2026) | Relative figures only; no absolute FLOPS, bandwidth or TDP | E3 | ([543, Song et al., 2026](29_references.md#source-543)) | MTIA 400, 450 and 500 are in Table 5.4 |

Microsoft's claims for Maia 200 are narrow. The 26 January 2026 post claims "30% better performance per dollar than the latest generation hardware in our fleet today", a comparison with Microsoft's own fleet and not with a rival ([541, Guthrie, 2026](29_references.md#source-541)). On its October 2026 call Microsoft said Maia 200 "is already delivering up to 1.7 times more tokens per watt across AI experiences in Teams and Copilot" ([585, Microsoft, 2026](29_references.md#source-585)). Baseline and boundary are not stated, so both claims are E4. Microsoft also claims three times the FP4 performance of Trainium3, but its own figure (over 10 PFLOPS) against AWS's (2,517 TFLOPS) gives a ratio of about 4, and the documents do not reconcile the two ([541, Guthrie, 2026](29_references.md#source-541)) ([527, Amazon Web Services, n.d.](29_references.md#source-527)). Peak comparisons across vendors with different dense and sparse conventions are not results.

MTIA gives the strongest primary evidence found for a stated cost saving from a hyperscaler ASIC, and the claim is narrow. Meta's ISCA 2025 paper states that for models launched into production MTIA 2i "reduces the TCO by an average of 44% compared to GPUs" with competitive performance per watt. It is Meta's method, on models Meta chose to run on MTIA, against an unnamed GPU, and GPUs remain for models that do not suit the chip. The paper also records the effort: 23 firmware-bundle releases in 2024, a stress test across about 3,000 chips, and a silicon defect that deadlocked PCIe connectivity in about 0.1% of production servers on certain models, mitigated in firmware. The authors thank "hundreds of contributors"; no cost in money is given. The chip is for recommendation inference, and "our goal is not to stretch MTIA 2i to accommodate every model at Meta" ([544, Coburn et al., 2025](29_references.md#source-544)). Meta runs "hundreds of thousands of MTIA chips for inference workloads" while sourcing silicon from "a range of industry leaders" ([587, Meta, 2026](29_references.md#source-587)), a chip count and not a share of workloads or tokens.

### Announced, not available

**Table 5.4: Announced or expected, not available as of 2026-12-04**

| Product | Announced | What the vendor says | Status in the record | Source |
|---|---|---|---|---|
| TPU 8t | 22 April 2026 | 12.6 PFLOPS FP4 per chip; 216 GB HBM at 6,528 GB/s; 128 MB SRAM; superpod of 9,600 chips; Google claims up to 2.7x training performance per dollar and 2x performance per watt versus Ironwood | Google: GA "later this year"; no GA notice found; FP4 only, not comparable with Ironwood FP8 | ([519, Vahdat, 2026](29_references.md#source-519)) ([520, Google Cloud, 2026](29_references.md#source-520)) |
| TPU 8i | 22 April 2026 | 10.1 PFLOPS FP4 per chip; 288 GB HBM at 8,601 GB/s; 384 MB SRAM; pod of up to 1,024 active chips; Google claims 80% better inference performance per dollar | As for 8t; Broadcom said on its call (automated third-party transcript) that production shipments of the 8i began, which is not GA to cloud customers | ([520, Google Cloud, 2026](29_references.md#source-520)) ([582, Broadcom, 2026](29_references.md#source-582)) |
| Trainium4 | 2 December 2025 | "Being designed" for at least 6x FP4, 3x FP8 and 4x memory bandwidth, baseline and scope unstated; NVLink Fusion support | AWS: no date or specification (*expected*, AWS) | ([538, Amazon, 2025](29_references.md#source-538)) |
| Maia 300 | October 2026 call | Microsoft says it will deliver 40 percent more tokens per watt than leading GPU-based systems | Microsoft: no date, no baseline (*expected*, Microsoft) | ([585, Microsoft, 2026](29_references.md#source-585)) |
| MTIA 400, 450, 500 | 11 March 2026 | Relative gains only; 450 "scheduled for mass deployment in early 2027", 500 in 2027 | Meta: MTIA 400 in lab testing complete, "on the path to deploying it" (*expected*, Meta) | ([543, Song et al., 2026](29_references.md#source-543)) |
| OpenAI accelerators with Broadcom | 13 October 2025 | 10 GW of OpenAI-designed accelerators; rack deployments "targeted to start in the second half of 2026", complete by end of 2029; a term sheet, no financial terms | No confirmation of tape-out, delivery or production use found (*expected*, OpenAI and Broadcom) | ([546, OpenAI and Broadcom, 2025](29_references.md#source-546)) |
| Qualcomm AI200, AI250 | 28 October 2025 | AI200: 768 GB LPDDR per card, 160 kW per rack, commercial availability "expected" in 2026; AI250 in 2027 | No shipment found; Qualcomm's product page gives 140 kW for a rack, so its two pages differ; HUMAIN "targeting" 200 MW is a target ([573, Qualcomm, 2025](29_references.md#source-573)) | ([572, Qualcomm, 2025](29_references.md#source-572)) |

The MTIA 300 to 500 numbers need care. Meta's relative claims (for example 25 times the compute from 300 to 500) compare different number formats (MX8 against MX4), and the sources show four generations announced in two years, with only MTIA 300 stated as in production ([543, Song et al., 2026](29_references.md#source-543)).

## Chinese designs

The evidence for Chinese accelerators is weaker than for any other family here. All performance figures are vendor-reported (E4) or estimated (E5), no audited benchmark was found, and Huawei's own pages disagree.

**Table 5.5: Chinese accelerators, as of 2026-12-04**

| Product | Status | Key figures | Grade | Source | Limitation |
|---|---|---|---|---|---|
| CloudMatrix 384 (Ascend 910 NPUs) | Huawei Cloud instance; Huawei reported over 300 Atlas 900 A3 SuperPoDs to over 20 customers by September 2025 and over 1,000 by September 2026 | 384 NPUs and 192 CPUs on a Unified Bus all-to-all network; DeepSeek-R1 (671B): prefill 6,688 tokens/s per NPU, decode 1,943 tokens/s per NPU at under 50 ms per token, INT8 | E4 | ([552, Zuo et al., 2025](29_references.md#source-552)) ([550, Xu, 2025](29_references.md#source-550)) ([551, Wang, 2026](29_references.md#source-551)) | Vendor-run on its own serving stack, one model, one context length; no energy or cost; "SuperPoD" counts not reconciled with 384-NPU units |
| CloudMatrix 384, analyst view | April 2025 estimate | About 300 PFLOPS dense BF16, about 4.1 times the power of a GB200 NVL72 and about 2.5 times worse power per FLOP | E5 | ([555, Patel et al., 2025](29_references.md#source-555)) | Estimate; absolute kW figures paywalled |
| Ascend 950PR and 950DT | Huawei stated Q1 2026 and Q4 2026; shipment not independently confirmed | 2025 announcement: 950DT 144 GB, 4 TB/s memory, 1 PFLOPS FP8, 2 PFLOPS MXFP4; its own proprietary HBM-class memories | E3, E4 | ([550, Xu, 2025](29_references.md#source-550)) | Huawei's product page lists 96 GB per 950DT NPU and 1,024 NPUs per SuperPoD, against 144 GB and up to 8,192 chips in the keynote: the pages disagree ([553, Huawei, n.d.](29_references.md#source-553)) |
| Ascend 960 and 970 | Roadmap; 960DT pulled forward to Q1 2027 | 960: 2 PFLOPS FP8; 970 in Q4 2028 | E4 | ([550, Xu, 2025](29_references.md#source-550)) ([551, Wang, 2026](29_references.md#source-551)) | *Expected* (Huawei) |
| Alibaba Zhenwu 810E, M890 | "Commercially available" in four China regions per Alibaba Cloud; V900 planned | 96 GB (810E), 96 or 144 GB (M890), 700 to 800 GB/s inter-chip | E3 | ([560, Alibaba Cloud, n.d.](29_references.md#source-560)) | Undated; memory type, compute and power not stated |
| Baidu Kunlunxin M100, M300 | Announced November 2025 for 2026 and 2027 | No specifications | E5 | ([561, Mann, 2025](29_references.md#source-561)) | Press report; delivery not verified |

The CloudMatrix-Infer figures come from a paper by Huawei staff that is not peer-reviewed. It states that its efficiency per TFLOPS exceeds published results for SGLang on H100 and DeepSeek on H800, but the comparison is against other parties' results at other cluster sizes and settings and uses a peak figure as denominator ([552, Zuo et al., 2025](29_references.md#source-552)). The book reports the numbers and draws no ranking from them.

Output is an estimate. Epoch AI puts Huawei's production at about 800,000 Ascend units in 2025 against 4.5 million NVIDIA units sold, and about 1.5 million in 2026, equal to about 880,000 H100-equivalents and under 4% of NVIDIA's compute. It names HBM supply as the bottleneck, with output possibly near 1% of NVIDIA's through 2028 on Chinese-made HBM alone ([554, Somala, 2026](29_references.md#source-554)). Those are E5, with wide confidence intervals and a peak-performance conversion. Cambricon's reported 2025 revenue of about CNY 6.5 billion and first annual profit come from a press report of company statements, not the filed annual report (E5) ([559, Yicai Global, 2026](29_references.md#source-559)).

Export controls bear on who may use these parts. The US Bureau of Industry and Security guidance of 13 May 2025 states that use of PRC advanced-computing chips, including Huawei Ascend 910B and 910C, risks violating US export controls under General Prohibition 10 ([556, Bureau of Industry and Security, 2025](29_references.md#source-556)). The controlled parameters are total processing performance and performance density ([557, Bureau of Industry and Security, 2023](29_references.md#source-557)), and a rule of 15 January 2026 moved licence review for chips such as the H200 and MI325X to China from a presumption of denial to case-by-case, below stated thresholds ([558, Bureau of Industry and Security, 2026](29_references.md#source-558)). Whether licences were granted is not in the rule. These are US instruments with US jurisdiction. The book reads them as having no direct legal effect in the Union, and *AI Export Control*, Chapters 6 and 14, covers what is controlled and Europe's own controls ([15, Nordqvist, 2026](29_references.md#source-15)).

## Comparison by design choice

Table 5.6 compares the families by the design choices that matter to a buyer. It states facts that sources give and does not rank. Chapter 9 develops memory, Chapter 11 the fabrics and Chapter 12 the software stacks.

**Table 5.6: Design choices across families, as of 2026-12-04**

| Design choice | Merchant GPU (Chapter 4) | Google TPU | AWS Trainium | Microsoft Maia, Meta MTIA |
|---|---|---|---|---|
| Execution model | Threads in warps of 32 under SIMT on streaming multiprocessors; tensor cores for matrices ([423, NVIDIA, 2026](29_references.md#source-423)) ([401, NVIDIA, 2017](29_references.md#source-401)) | One or more systolic matrix units per core, 128 by 128 or 256 by 256; SparseCores for embeddings ([506, Google Cloud, 2026](29_references.md#source-506)) | Eight NeuronCores per chip; 224 MiB (Trn2) and 256 MiB (Trn3) on-chip SBUF ([528, Amazon Web Services, n.d.](29_references.md#source-528)) ([527, Amazon Web Services, n.d.](29_references.md#source-527)) | Maia 200: 272 MB SRAM ([541, Guthrie, 2026](29_references.md#source-541)). MTIA 2i: 256 MB SRAM at 2.7 TB/s ([544, Coburn et al., 2025](29_references.md#source-544)) |
| Main memory | HBM3e up to 192 GB at up to 8 TB/s (Blackwell-class); HBM4 288 GB at 19.2 TB/s on the current Rubin page ([415, Aubrey & Stam, 2025](29_references.md#source-415)) ([419, NVIDIA, n.d.](29_references.md#source-419)) | HBM: Ironwood 192 GiB at 7,380 GB/s; 8i (announced) 288 GB at 8,601 GB/s plus 384 MB SRAM ([507, Google Cloud, 2026](29_references.md#source-507)) ([520, Google Cloud, 2026](29_references.md#source-520)) | HBM: Trn3 144 GB at 4.9 TB/s ([525, Amazon Web Services, 2025](29_references.md#source-525)) | Maia 200: 216 GB HBM3e at 7 TB/s. MTIA 2i: LPDDR5 at 204.8 GB/s "instead of costly HBM" ([541, Guthrie, 2026](29_references.md#source-541)) ([544, Coburn et al., 2025](29_references.md#source-544)) |
| Scale-up topology | NVLink domain of 72 GPUs in GB200 NVL72, 130 TB/s ([413, NVIDIA, n.d.](29_references.md#source-413)) | 3D torus of ICI links with optical circuit switches, up to 9,216 chips ([507, Google Cloud, 2026](29_references.md#source-507)) ([506, Google Cloud, 2026](29_references.md#source-506)) | NeuronSwitch-v1 all-to-all, up to 144 chips per UltraServer ([525, Amazon Web Services, 2025](29_references.md#source-525)) | Maia 200: Ethernet-based scale-up across up to 6,144 accelerators, 2.8 TB/s bidirectional ([541, Guthrie, 2026](29_references.md#source-541)) |
| Software stack | CUDA ([423, NVIDIA, 2026](29_references.md#source-423)) | PyTorch support through TorchTPU was in private beta in September 2026 ([595, Ibarra et al., 2026](29_references.md#source-595)) | Neuron SDK: compiler, runtime, NKI kernels, native PyTorch, JAX via XLA, vLLM plugin ([536, Amazon Web Services, n.d.](29_references.md#source-536)) | Maia SDK in preview: PyTorch, Triton, kernel library, simulator ([541, Guthrie, 2026](29_references.md#source-541)). MTIA: PyTorch-native, Triton, vLLM plugin ([543, Song et al., 2026](29_references.md#source-543)) |
| Who can buy | Any buyer, through OEMs and clouds | Google Cloud; TPU systems in customers' data centres through partners, as Google states ([579, Alphabet, 2026](29_references.md#source-579)) | AWS only; outside AWS from late 2027 (*expected*, Amazon) ([539, Amazon, 2026](29_references.md#source-539)) | Microsoft's own services; Meta internally ([541, Guthrie, 2026](29_references.md#source-541)) ([544, Coburn et al., 2025](29_references.md#source-544)) |
| Independent measurement found | MLPerf Inference and Training; InferenceX ([450, MLCommons, 2026](29_references.md#source-450)) ([462, SemiAnalysis, 2026](29_references.md#source-462)) | MLPerf Training v5.0 and v6.1; InferenceX; no TPU inference result identified in MLPerf ([451, MLCommons, 2026](29_references.md#source-451)) ([595, Ibarra et al., 2026](29_references.md#source-595)) | None found | None found |

Two choices stand out. The first is memory type. Meta chose SRAM plus LPDDR over HBM for a recommendation chip, while Google and Microsoft use HBM and add large SRAM. Qualcomm's announced AI200 and Axelera's Europa use LPDDR as well ([572, Qualcomm, 2025](29_references.md#source-572)) ([569, Axelera AI, 2025](29_references.md#source-569)). In the record, the LPDDR parts pair larger capacity or lower cost with much lower bandwidth: 204.8 GB/s for MTIA 2i and 200 GB/s for Europa, against 4.9 to 8.6 TB/s for the HBM parts of Table 5.6. The book reads this as a trade that suits some workloads and not decode of large models at high batch (Chapter 9). The second is topology. The TPU, Trainium and Maia families scale up with three different fabrics (optical-switched torus, all-to-all switch, Ethernet), so portability across them is a software question as much as a hardware one (Chapter 12).

## The business logic of custom silicon

### Why a company builds one

A buyer's stated reasons are on record in one place. Meta's authors write that the chip is meant to "significantly reduce the total cost of ownership and mitigate risks posed by unpredictable GPU supplies" ([544, Coburn et al., 2025](29_references.md#source-544)). Cost and supply risk are both named, and the second bears on T5. The paper also gives a volume argument: load varies, so a buyer must reserve substantial buffer capacity for peak demand, and "larger, underutilized devices result in greater inefficiencies and waste, thus favoring smaller devices". These are arguments for fit, not a break-even calculation. Google limits its own volume risk by building TPU inventory only against committed contracts ([579, Alphabet, 2026](29_references.md#source-579)).

The margin argument needs care. NVIDIA reported a company-wide gross margin of 71.1% for fiscal 2026 and names Alibaba, Alphabet, Amazon, Baidu, Huawei and Microsoft as large cloud companies with internal teams designing hardware and software ([470, NVIDIA, 2026](29_references.md#source-470)). A buyer with its own chip avoids that supplier margin but not a design partner's or the foundry's. Broadcom's semiconductor-solutions segment, which includes custom accelerators, earned a gross margin of about 66.9% in the quarter to 2 August 2026 (E5, derived from revenue of USD 20,839 million and cost of revenue of USD 6,892 million), and its filing describes ASICs "built to our individual customers' specifications" won through "design wins" ([547, Broadcom, 2026](29_references.md#source-547)). Both margins are company-level, the segment includes non-AI products, and the comparison is the book's inference: the saving is smaller than the supplier margin.

### Volume risk, NRE and who carries them

The record shows who carries the cost of a custom design and says nothing on its size. Marvell's annual report says that for certain products it offers "end-to-end solutions for intellectual property, design team, fab and packaging", that this model "tends to have a lower gross margin", that it involves "significant NRE costs that customers pay based on the completion of milestones", and that operating margin may fall "if we are unable to sell products in sufficient volumes to cover the development costs" ([548, Marvell, 2026](29_references.md#source-548)). Non-recurring engineering (NRE) is the one-off cost of designing, verifying and preparing a chip for manufacture. The customer pays it by milestone and the supplier carries the volume risk. Marvell's investor deck estimates a 2028 data-centre market of USD 94 billion, of which USD 55.4 billion is accelerated custom compute, and lists 18 custom sockets and "multi-$B lifetime" revenue per XPU socket, company estimates with a forward-looking-statements disclaimer ([549, Marvell, 2025](29_references.md#source-549)).

The book states no NRE figure and no break-even volume, because none rests on a primary source. Blog and press estimates exist but are secondary and mutually inconsistent. The indirect evidence is milestone-paid NRE and lifetime revenue per socket in the billions of dollars. Chapter 21 carries this gap into the cost model.

### Financing

Broadcom's quarterly report adds a financing layer. In June 2026 it launched an "AI XPV platform" with financial partners "to enable more than 20 gigawatts in compute capacity" using its XPUs for frontier AI labs through 2028. An initial tranche of USD 35 billion covers more than 1 GW for one customer on five-year leases, with a Broadcom backstop of the customer's lease obligations, and Broadcom "may provide residual value guarantees". The filing also says top customers "may make and have made greater demands", such as seeking to lease AI racks or systems, and that Broadcom competes with customers' "internal development of competing products or customer-owned tooling". The top five end customers were about 50% of net revenue for the three quarters to 2 August 2026, across all products. The 20 GW is an enablement target, not signed demand ([547, Broadcom, 2026](29_references.md#source-547)).

Two points follow, both the book's reading. The design partner takes credit and residual-value exposure, so who can afford a custom accelerator now has a financial answer as well as an engineering one. And USD 35 billion for more than 1 GW is at most USD 35 billion per gigawatt (E5), with the boundary of what the tranche finances not stated. Alphabet, Amazon, Microsoft and Meta guide to about USD 730 billion of 2026 capital expenditure together (the sum of midpoints of USD 195 to 205 billion, about 220, about 170 and USD 135 to 145 billion, E5), on different definitions of capex ([579, Alphabet, 2026](29_references.md#source-579)) ([584, Amazon.com, 2026](29_references.md#source-584)) ([585, Microsoft, 2026](29_references.md#source-585)) ([586, Meta Platforms, 2026](29_references.md#source-586)). None discloses the share spent on custom silicon.

### Who can afford one

The record shows three routes. A company can design and operate its own chip with a design partner, as Google, Amazon, Microsoft and Meta do and OpenAI has announced. It can be a large customer of someone else's chip: Anthropic states that it trains and runs Claude on AWS Trainium, Google TPUs and NVIDIA GPUs ([522, Anthropic, 2026](29_references.md#source-522)). Or a financier can carry the lease, as the XPV platform describes. A regional authority or an insurer is none of the three, and rents. Amazon's commitment to Anthropic (USD 5 billion now and up to USD 20 billion more tied to milestones) also links supplier and customer financially ([540, Amazon, 2026](29_references.md#source-540)), a reason to read customer cost claims with care.

## Worked example: from chip-hour to token

List prices are what a buyer can read. The example computes a ceiling, not a result, and states what it leaves out.

**Assumptions.** A dense model of 70 billion parameters at one byte per parameter (FP8) has 70 GB of weights; the model is the book's assumption, not a ledger figure. At batch size 1 each generated token reads all the weights once, so the per-chip decode ceiling is memory bandwidth divided by weight bytes, and at batch size B it is B times higher while the step stays bandwidth-bound. The example ignores the KV cache, interconnect, utilisation, power and staff. Prices are list prices per chip-hour in US dollars: Google on-demand figures for the stated region ([504, Google Cloud, n.d.](29_references.md#source-504)), and AWS Capacity Block fees per accelerator-hour ([531, Amazon Web Services, 2026](29_references.md#source-531)). Bandwidths are vendor specifications (E3): H100 SXM ([407, NVIDIA, n.d.](29_references.md#source-407)), B200 per GPU in the DGX B200 ([412, NVIDIA, n.d.](29_references.md#source-412)), and the TPU and Trainium pages cited in Tables 5.1 and 5.2.

```yaml
# Chapter 5 worked example: bandwidth-bound decode ceiling per chip-hour (illustrative)
as_of: 2026-12-04
model:                      # assumption of the book, not a ledger figure
  parameters_billion: 70
  bytes_per_parameter: 1    # FP8 weights
  weight_gb: 70
  flop_per_parameter_per_token: 2
batch_sizes: [1, 64]
boundary: chip-hour at list price; excludes KV cache, interconnect, utilisation, power, staff
grade: E5                   # book's arithmetic on E3 inputs
chips:                      # hbm_gb_s from specification (E3); usd per chip-hour from list price (E3)
  - {name: TPU v5e,    hbm_gb_s: 819,  usd: 1.20,    purchase: on-demand us-central1, src: [510, 504]}
  - {name: TPU v5p,    hbm_gb_s: 2765, usd: 4.20,    purchase: on-demand, src: [509, 504]}
  - {name: Trillium,   hbm_gb_s: 1638, usd: 2.70,    purchase: on-demand us-east1, src: [508, 504]}
  - {name: Ironwood,   hbm_gb_s: 7380, usd: 12.00,   purchase: on-demand us-central1, src: [507, 504]}
  - {name: Ironwood 3y, hbm_gb_s: 7380, usd: 5.40,   purchase: 3-year commitment, src: [507, 504]}
  - {name: H100,       hbm_gb_s: 3350, usd: 5.970,   purchase: capacity block, src: [407, 590]}
  - {name: B200,       hbm_gb_s: 8000, usd: 14.208,  purchase: capacity block, src: [412, 590]}
  - {name: Trainium2,  hbm_gb_s: 2900, usd: 2.235,   purchase: capacity block, src: [528, 531]}
  - {name: Trainium3,  hbm_gb_s: 4900, usd: 4.47,    purchase: capacity block, src: [527, 531]}
  - {name: Trainium3 od, hbm_gb_s: 4900, usd: 10.7455, purchase: on-demand US East Ohio, src: [527, 532]}
formula:
  tokens_per_s_per_chip: batch * hbm_gb_s / weight_gb
  usd_per_million_tokens: usd / (tokens_per_s_per_chip * 3600) * 1.0e6
```

**Results.** Table 5.7 applies the formula.

**Table 5.7: Bandwidth-bound ceiling and list price per million tokens (book's arithmetic, E5)**

| Part and purchase model | HBM GB/s | List USD per chip-hour | Ceiling tokens/s at batch 1 | USD per million tokens at batch 1 | At batch 64 |
|---|---|---|---|---|---|
| TPU v5e, on demand | 819 | 1.20 | 11.7 | 28.49 | 0.445 |
| TPU v5p, on demand | 2,765 | 4.20 | 39.5 | 29.54 | 0.461 |
| Trillium, on demand | 1,638 | 2.70 | 23.4 | 32.05 | 0.501 |
| Ironwood, on demand | 7,380 | 12.00 | 105.4 | 31.62 | 0.494 |
| Ironwood, 3-year commitment | 7,380 | 5.40 | 105.4 | 14.23 | 0.222 |
| H100, Capacity Block | 3,350 | 5.970 | 47.9 | 34.65 | 0.541 |
| B200, Capacity Block | 8,000 | 14.208 | 114.3 | 34.53 | 0.540 |
| Trainium2, Capacity Block | 2,900 | 2.235 | 41.4 | 14.99 | 0.234 |
| Trainium3, Capacity Block | 4,900 | 4.47 | 70.0 | 17.74 | 0.277 |
| Trainium3, on demand | 4,900 | 10.7455 | 70.0 | 42.64 | 0.666 |

**What the arithmetic shows.** First, within Google's on-demand list, four generations span USD 28.49 to 32.05 per million tokens at batch 1, a spread of 12.5%, and HBM bandwidth per list dollar-hour lies between 607 and 683 GB/s. At the decode ceiling, list price tracked memory bandwidth, so a buyer reading only the price list would not see later chips as cheaper at low batch. The gain shows elsewhere: in capacity, which decides whether weights and KV cache fit (the 70 GB of weights need at least five v5e chips of 16 GiB and fit on one Ironwood chip of 192 GiB), and in batch and precision, which a price does not capture.

Second, the purchase model changes the result more than the chip does. Trainium3 on demand is USD 42.64 per million tokens at the ceiling and the same chip as a Capacity Block USD 17.74, a ratio of 0.42; Ironwood on a three-year commitment is 0.45 of its on-demand price. AWS lists Capacity Block prices as reservation fees for reserved blocks, so on-demand and Capacity Block prices are not like for like ([590, Amazon Web Services, 2026](29_references.md#source-590)). Across the Capacity Block rows the two GPUs come out near USD 34.5 and the two Trainium parts near 15.0 and 17.7. That describes AWS's list prices, not its costs: the example takes no measured throughput, and no audited token measurement for Trainium was found.

Third, a compute limit is far away at modest batches. At 2 FLOP per parameter per token the model needs 140 GFLOP per token, so Ironwood's FP8 peak of 4,614 TFLOPS (dense or sparse not stated) allows about 32,960 tokens/s, which equals the bandwidth ceiling at a batch of about 313. At batch 64 bandwidth binds. Real systems reach neither ceiling.

**What the example does not show.** It shows no cost per token, which needs utilisation, interconnect, power, staff and a measured throughput (Chapter 15), and it ranks no chip. European regions cost more: Google lists Ironwood at USD 13.20 in europe-west2 against 12.00 in us-central1, Trillium at 2.97 in europe-west4 against 2.70 in us-east1, and v5e at 1.56 in europe-west4 against 1.20 in us-central1, premiums of 10%, 10% and 30%. The page is undated and shows selected regions ([504, Google Cloud, n.d.](29_references.md#source-504)). Appendix A holds the script that recomputes Table 5.7.

## The counter-position at its best

The strongest form of the opposing view is that custom silicon will displace merchant GPUs for inference. Specialisation wins on energy (E2). The buyers with the largest and most predictable inference loads can finance the design, and the capital described above is real: Alphabet guides to USD 195 to 205 billion for 2026 with a significant increase expected in 2027, and about 65% of its third-quarter spend of USD 51.4 billion went to servers and networking ([579, Alphabet, 2026](29_references.md#source-579)). Google places TPU systems in customers' own data centres, and Anthropic plans up to one million TPUs. Broadcom reports AI semiconductor revenue of USD 16.7 billion in its third fiscal quarter of 2026, up 221% year on year ([581, Broadcom, 2026](29_references.md#source-581)), and, according to an automated transcript, six XPU customers, with Anthropic on track to be the largest in 2027 ([582, Broadcom, 2026](29_references.md#source-582)). Amazon says most of Bedrock runs on Trainium, Meta runs hundreds of thousands of MTIA chips for inference, and Microsoft reports up to 1.7 times more tokens per watt from Maia 200 in Teams and Copilot.

There is independent evidence in favour. SemiAnalysis's InferenceX, an open-source benchmark with a published method, reported on 7 September 2026 that on Qwen3.5 397B in FP8 (8k input, 1k output, aggregated serving) Ironwood delivered up to 50% better performance per dollar than B200 and B300, at about USD 0.181 per million tokens against 0.222 and 0.276 at 100 tokens/s per user ([595, Ibarra et al., 2026](29_references.md#source-595)). A report of 5 November 2026 found 1.2 to 2.7 times the tokens per dollar of B200, B300 and MI355X on GLM-5.2 ([465, Shan et al., 2026](29_references.md#source-465)). *Observable*: custom-silicon capacity is financed and deployed at gigawatt scale. *Expected*: TPU system sales ramp "meaningfully" in 2027 (Alphabet) ([579, Alphabet, 2026](29_references.md#source-579)), Trainium is sold outside AWS from late 2027 (Amazon) ([539, Amazon, 2026](29_references.md#source-539)), MTIA 450 and 500 deploy at scale in 2027 (Meta) ([543, Song et al., 2026](29_references.md#source-543)), and AI revenue doubles to about USD 115 billion in fiscal 2027 (Broadcom) ([582, Broadcom, 2026](29_references.md#source-582)).

The answer has five parts.

**No disclosed share.** The evidence is capital and capacity, not workload. Meta gives a chip count, Microsoft an efficiency, Amazon a qualitative statement and Alphabet no split between TPU and GPU ([587, Meta, 2026](29_references.md#source-587)) ([585, Microsoft, 2026](29_references.md#source-585)) ([584, Amazon.com, 2026](29_references.md#source-584)) ([579, Alphabet, 2026](29_references.md#source-579)). A capex line does not say what the money buys.

**The designers keep buying merchant parts.** Google lists the latest NVIDIA GPUs among its infrastructure and sells A4X instances. Microsoft says its fleet scales with NVIDIA and AMD "alongside our own Maia systems" and that GB300 make up the majority of its GPU deployments in its biggest regions. AWS lists p7-rubin Capacity Blocks ([579, Alphabet, 2026](29_references.md#source-579)) ([585, Microsoft, 2026](29_references.md#source-585)) ([590, Amazon Web Services, 2026](29_references.md#source-590)). NVIDIA reported Data Center revenue of USD 107.6 billion for the quarter to 25 October 2026 and said Vera Rubin NVL72 has shipped ([421, NVIDIA, 2026](29_references.md#source-421)). That is about 6.4 times Broadcom's AI semiconductor revenue of the preceding quarter (E5), across different quarters and boundaries (Broadcom's includes networking, NVIDIA's includes systems), so it is an order of magnitude and not a market share.

**The independent evidence is mixed and conflicted.** InferenceX is E1 for throughput under a published method and E5 for cost, a modelled total cost of ownership, and SemiAnalysis sells subscriptions and consulting to chip buyers. The September Ironwood result ran on preview software (TorchTPU in private beta), Ironwood has no native FP4, time to first token was higher at high concurrency (5.41 s against 3.75 s for B200 at concurrency 256), and the same report found that GB300 NVL72 with disaggregated serving held about a 30% performance-per-dollar advantage over Ironwood in the mid-latency range ([595, Ibarra et al., 2026](29_references.md#source-595)). In the November report the TPU recipes were submitted by Google and framework maintainers, NVIDIA FP4 was set against TPU FP8, and on one model (Kimi K3) the GB300 in FP4 led by 1.5 to 2.6 times ([465, Shan et al., 2026](29_references.md#source-465)). This is the best independent evidence available, and it falls short of an audited MLPerf Inference result. A TCO estimate of November 2025 (about 44% below a GB200 server per Ironwood chip, from Google's procurement view) compares a per-chip figure with a per-server one ([596, Patel et al., 2025](29_references.md#source-596)).

**The GPU adapted.** Hennessy and Patterson forecast that specialisation would win. The GPU responded with matrix units and low-precision formats: Blackwell-class parts are specified for FP4 ([415, Aubrey & Stam, 2025](29_references.md#source-415)), which Ironwood lacks natively according to the analyst series. Specialisation arrived, and the incumbent absorbed much of it.

**Segmentation fits the record better than displacement.** Custom parts take work whose model class, volume and latency are stable and known to the designer. Meta says so about MTIA, and Anthropic's statement that it uses three chip platforms ([522, Anthropic, 2026](29_references.md#source-522)) shows a buyer choosing by workload, which is T1. *Speculation*: that custom silicon displaces merchant GPUs for most inference within the planning horizon. No source asserts it, and the record cannot test it until an operator discloses shares or an audited inference result exists.

## What is not public

Table 5.8 lists what a reader would need for the token ledger and does not find. Each row says what exists in its place.

**Table 5.8: What is not public, as of 2026-12-04**

| Missing item | What exists instead | Consequence |
|---|---|---|
| NRE per design, break-even volume | Milestone-paid NRE described in a filing; lifetime revenue per socket in an investor deck; secondary estimates not used | The book states no figure ([548, Marvell, 2026](29_references.md#source-548)) ([549, Marvell, 2025](29_references.md#source-549)) |
| Workload share on custom silicon | Chip counts (Meta), efficiency claims (Microsoft), qualitative statements (Amazon), no split (Alphabet) | Displacement cannot be measured |
| Audited inference result for TPU, Trainium, Maia or MTIA | MLPerf Inference v6.1 announcement names none; Google's statement names A4X and NVIDIA Dynamo, no TPU; results database not searched | The ledger cannot be filled for these parts at E1 for inference |
| Joules per token and euro per million tokens | Vendor ratios with unstated baselines (Trn3 5x tokens per megawatt, Maia 1.7x tokens per watt) | No ledger term at the wall or the meter |
| Die size, clock, TDP and process of TPU v5e onward | Peaks and memory figures only | Efficiency per watt cannot be derived |
| Absolute specifications of MTIA 300 to 500 | Relative gains only | No ledger entry |
| Deployed counts and revenue | "Nearly half a million" Trainium2 chips in one cluster (AWS); Trainium revenue commitments up more than 20x with no base; TPU revenue not broken out | Scale is inferred from capex and commitments |
| Dense or sparse basis of Ironwood and Trn3 peaks | Peaks printed without the basis | Cross-vendor peak comparison is unsafe |
| Independent TCO | Paywalled analyst models; Meta's 44% with a method not published | Cost claims are E4 or E5 |
| Independent confirmation of Ascend shipments and specifications | Huawei statements, two Huawei pages that disagree, an analyst estimate | All Chinese figures are E4 or E5 |

## Europe: access through clouds, silicon in development

European organisations reach these parts as services. The AWS price list published on 2026-12-03 shows Inferentia 2 on demand in the three European regions checked: USD 14.28 per hour for inf2.48xlarge in Stockholm, 16.23 in Ireland and 19.47 in Frankfurt, against 12.98 in US East (Ohio), a premium of 10% to 50% for the same instance. The same files show no on-demand Linux price for any Trainium instance there. Trn1 Capacity Blocks are offered in Stockholm, while Trn2 and Trn3 Capacity Blocks are listed only for US East (Ohio), Asia Pacific (Hyderabad), Australia (Melbourne), South America (Sao Paulo) and a US Local Zone ([532, Amazon Web Services, 2026](29_references.md#source-532)) ([531, Amazon Web Services, 2026](29_references.md#source-531)). Absence from a price file does not prove unavailability through private pricing or Bedrock, and the check covered three European regions. Google lists higher prices in its European regions (see the worked example), Microsoft names no European region for Maia 200 ([541, Guthrie, 2026](29_references.md#source-541)), and Huawei's and Alibaba's offers are for China regions ([560, Alibaba Cloud, n.d.](29_references.md#source-560)).

European silicon has not reached the data-centre inference role. The European Processor Initiative, funded by the EuroHPC Joint Undertaking, held its final review on 1 and 2 July 2026 and demonstrated first Rhea1 silicon booting Linux and running the HPL and STREAM benchmarks, with no AI-workload result; its successors are EUPEX, EUPILOT and DARE ([562, European Processor Initiative, 2026](29_references.md#source-562)). SiPearl's Rhea1 is a CPU with 80 Arm Neoverse V1 cores and four HBM stacks, with general availability scheduled for the end of 2026 ([563, SiPearl, 2026](29_references.md#source-563)). On 3 December 2026 SiPearl and Axelera AI announced a server pairing Rhea1 with Axelera's Europa accelerator, with availability across Europe from 2027 (E4, vendor statement) ([564, SiPearl and Axelera AI, 2026](29_references.md#source-564)). Europa is specified at up to 629 TOPS at INT8, 256-bit LPDDR5 at 200 GB/s and 128 MB of on-chip SRAM on 5 nm, in cards of 16 to 256 GB ([569, Axelera AI, 2025](29_references.md#source-569)), and Axelera says it is shipping ([568, Axelera AI, 2026](29_references.md#source-568)). That memory is more than twenty times below the HBM figures of Table 5.6, so the book reads Europa as an edge-first and enterprise part and not a data-centre accelerator for large models, a reading of the specification. Axelera's claim of 3 to 5 times efficiency names no competitor or test. Its data-centre chiplet Titania is stated by its CTO, in March 2025, to reach first systems "by 2027" ([570, Eleftheriou, 2025](29_references.md#source-570)), and VSORA said on 1 July 2026 that Jotunn8 entered manufacturing, with no specification or benchmark published ([571, XAnge, 2026](29_references.md#source-571)).

The public programmes and their budgets are on record. DARE, run by the EuroHPC Joint Undertaking from 1 March 2025 to 28 February 2030, has EUR 240 million, 38 partners in 13 countries and three RISC-V chiplet-based components, including an AI processing unit for inference ([565, EuroHPC Joint Undertaking, n.d.](29_references.md#source-565)). Alice Recoque, the second European exascale system, has a contract with Eviden of EUR 354.8 million, co-funded equally by EuroHPC and the Jules Verne consortium, with a unified partition using AMD's Venice and MI430x GPUs and a scalar partition using SiPearl Rhea2, so its AI-accelerator partition uses American silicon ([566, EuroHPC Joint Undertaking, 2025](29_references.md#source-566)). The sources opened hold no published inference result for any European-designed data-centre accelerator.

## What this means

The verdicts below are the book's own conclusions from the evidence above.

1. **Proposition 1, supported and narrowed.** The energy case is E2, and the GPU has adopted the matrix unit, so the contest is about memory, fabric and software. No source isolates that effect.
2. **Proposition 2, supported for the TPU line.** Pod size grew 36-fold against a roughly 12-fold chip peak, bandwidth per unit of arithmetic was rebalanced at each generation, and the announced 8i trades FP4 peak for memory. Most of Google's workload on the first TPU was already memory-bound.
3. **Proposition 3, supported.** List price tracked bandwidth within Google's list, and the purchase model moved the result by a factor of 2.2 to 2.4, more than chip against chip. T2 is supported: neither peak nor list price predicts a token's cost, and the ledger of Chapter 15 cannot be filled for these parts from the public record.
4. **Proposition 4, supported.** The record names who pays NRE and carries volume risk and shows a financing structure for custom racks. The absence of a primary cost figure is a gap in the record, not evidence that costs are low.
5. **Proposition 5, supported.** One conflicted analyst series and a vendor-published training result are the independent evidence; the rest is E4 and E5.
6. **Proposition 6, supported as the best fit to the record.** Showing displacement would need a disclosed workload share or an audited inference result.
7. **Proposition 7, supported.** Access is through clouds, with premiums and gaps, and European silicon is early, CPU-first or edge-first. T5 applies twice: a proprietary accelerator service ties a buyer to one cloud's runtime (Chapter 12), and the vendor sets the software lifetime, as Inf1 shows. A European buyer's second source is a merchant GPU.

Three observations would change these conclusions: an audited MLPerf Inference result for a TPU, Trainium, Maia or MTIA part at a stated model, precision and latency; a disclosed workload share from a designer; or a primary figure for NRE and volume.

### Practical guide: five questions before a custom-silicon figure enters a decision

*Purpose.* Keep a vendor's peak, ratio or price from entering an architecture decision record unexamined. *Roles.* The architect owns the record, procurement supplies the price basis, and a finance lead checks the boundary.

1. State scope and precision: chip, package, node or rack; precision; dense or sparse. If the source does not say, record "basis not stated" and do not compare the figure with another vendor's.
2. State the grade (E1 to E5), who ran the test, the source and its date.
3. Name the baseline of any ratio: part, generation, software, model, context length and latency target. A ratio against an unnamed baseline is not a result.
4. Record the price basis (on-demand, committed or Capacity Block), region and date. Do not compare across purchase models, and do not turn a chip-hour price into a token price without a measured throughput.
5. Ask for the token-ledger terms at your own model, context and latency, or run the portability test of Chapter 12, and record the software support lifetime the vendor commits to.

*Definition of done.* A one-page record per candidate holding the five answers, stored with the AI Decision Record and reopened when a new generation is announced. A template is in Appendix A.

### Across the usage modes

The demand side is the book's reading. It uses the ledger only where a claim is attributed.

| Usage mode | What reaches the silicon | What the record shows for custom parts | Consequence for choice |
|---|---|---|---|
| **Mode 0 Ambient AI** | Ranking and recommendation inference inside products, at very high volume | MTIA 2i is built for it, with a stated 44% TCO saving on Meta's chosen models (E4) ([544, Coburn et al., 2025](29_references.md#source-544)) | The clearest case for a custom ASIC: stable, high volume and a model class the designer controls |
| **Mode 1 Conversational assistants** | Hosted models served by providers | Providers run on several platforms; Anthropic states three ([522, Anthropic, 2026](29_references.md#source-522)) | The buyer does not choose the chip; the silicon is a property of the service |
| **Mode 2 Embedded workplace assistants** | Assistants inside office tools | Microsoft reports up to 1.7x tokens per watt from Maia 200 in Teams and Copilot (E4) ([585, Microsoft, 2026](29_references.md#source-585)) | Hosted by the platform vendor; the claim has no stated baseline |
| **Mode 3 Agentic work tools** | Long contexts and tool loops | Google calls 8t and 8i the chips for "the agentic era" (announced) ([519, Vahdat, 2026](29_references.md#source-519)) | A vendor framing, no measurement; decode and memory capacity matter most (Chapter 14) |
| **Mode 4 Built AI applications** | The organisation's own applications on a chosen service or instance | Chip-hour prices are visible and a portability test can be run ([504, Google Cloud, n.d.](29_references.md#source-504)) ([531, Amazon Web Services, 2026](29_references.md#source-531)) | The point at which the five questions above apply |
| **Mode 5 Autonomous production agents** | Continuous, predictable load | Commitments lower list price, for example Ironwood at USD 5.40 against 12.00 on demand over three years ([504, Google Cloud, n.d.](29_references.md#source-504)) | Committed capacity suits steady load, and the exit cost of a three-year commitment to one silicon is the risk |

### Nordvik Region and Hansa Mutual

*Illustrative, consistent with `docs/EXAMPLE_ORGANISATIONS.md`.*

**Nordvik Region** has no data centre of its own and runs on a regional shared-services platform and a public cloud contract. Its demand is modest and mixed: interactive assistants (W2 Prefill and W3 Decode), retrieval over its records (W4 Retrieve and embed), imaging at the modality (W5 Perceive at the edge) and small fine-tuning (W1 Train), with the heaviest work on a national or EuroHPC allocation. Custom silicon reaches Nordvik only as a property of a service it buys. In AWS's price list the Stockholm region carries Inferentia 2 on demand and no Trainium on-demand price ([532, Amazon Web Services, 2026](29_references.md#source-532)), so a Nordvik wanting a Trainium-backed service in Sweden would need the supplier to say where it runs and under which residency terms for health and social-care records. **AIDR-1700** (illustrative): do not procure custom-silicon capacity directly; require each managed-service supplier to state the silicon, the region, the price per million tokens at a stated model and latency, and the software support lifetime. **TKL-NR-0501** holds the token-ledger target for the citizen-facing assistant, with values set in Chapter 25.

**Hansa Mutual** runs a hybrid: commercial cloud inside the Union for claims and underwriting agents (W2 and W3 at volume), colocation in Germany for a fixed-size inference estate for regulated workloads, and a research cluster. Frankfurt carries Inferentia 2 on demand at USD 19.47 for inf2.48xlarge against 12.98 in US East (Ohio) ([532, Amazon Web Services, 2026](29_references.md#source-532)), and a custom-silicon cloud service would add a third-party dependency of the kind that DORA third-party risk management addresses (Chapter 22). Alphabet says it places TPU systems in customers' data centres through partners ([579, Alphabet, 2026](29_references.md#source-579)); the record gives no European availability, price or support terms, so for the German estate this is a question to ask and not an option to count. Compute outside the Union stays under the separate export-control review, for which the US guidance on Huawei Ascend chips (US jurisdiction) is an input and not a statement of EU law ([556, Bureau of Industry and Security, 2025](29_references.md#source-556)). **AIDR-1750** (illustrative): keep the fixed regulated estate on merchant GPUs; evaluate a custom-silicon cloud service for the agent workload under the portability test and an exit condition. **HWD-HM-0501** records the demand profile for the evaluation.

## Summary

Custom accelerators answer **L1 Silicon** by changing what surrounds the matrix unit, in **L2 Memory** and **L3 Interconnect**. The systolic array saves buffer traffic by reusing each value ([501, Jouppi et al., 2017](29_references.md#source-501)), and the energy argument is E2. The GPU has since adopted the matrix unit, so the difference lies in memory, fabric and software. In the TPU line pods grew far faster than chips, bandwidth per unit of arithmetic was rebalanced at each generation, and the announced eighth generation separates a training chip from an inference chip with more memory. That supports T0 for one product line and T1 for fit by workload class.

T2 is supported, and it exposes a gap. A price per chip-hour is not a price per token: at the decode bandwidth ceiling list price tracked memory bandwidth across four TPU generations, and the purchase model moved one chip's price by a factor of 2.2 to 2.4. The token ledger cannot be filled for TPU, Trainium, Maia or MTIA from the public record, because no audited inference result was identified, no vendor publishes joules or euro per million tokens, and every cost claim has an unstated baseline or boundary. The one narrow primary figure, Meta's 44% TCO for MTIA 2i, is vendor-reported and limited to models Meta chose.

The counter-position, that custom silicon will displace merchant GPUs for inference, is not shown. Capital, commitments and gigawatt-scale announcements are real (*observable*), and designers expect large ramps in 2027 (*expected*: Alphabet, Amazon, Broadcom, Meta). The record also shows the same designers buying NVIDIA GPUs, one conflicted analyst series with mixed results, and no disclosed workload share. Complete displacement is *speculation*. T5 is supported: custom silicon is a financing and volume decision, it ties a buyer to one cloud's runtime and software lifetime, and a European organisation has no European second source in data-centre accelerators, only merchant GPUs. Chapter 6 turns to dataflow, wafer-scale and reconfigurable chips, which attack the memory wall by a different route.

## Sources

1. **Horowitz, M. (2014).** *1.1 Computing's energy problem (and what we can do about it).* 2014 IEEE International Solid-State Circuits Conference (ISSCC) Digest of Technical Papers, pp. 10-14, DOI 10.1109/ISSCC.2014.6757323. ([575, Horowitz, 2014](29_references.md#source-575))
2. **Hennessy, J. L. and Patterson, D. A. (2019).** *A new golden age for computer architecture.* Communications of the ACM (Turing Lecture), DOI 10.1145/3282307. ([577, Hennessy & Patterson, 2019](29_references.md#source-577))
3. **Jouppi, N. P., Young, C., Patil, N., Patterson, D. et al. (2017).** *In-Datacenter Performance Analysis of a Tensor Processing Unit.* Proceedings of the 44th International Symposium on Computer Architecture (ISCA), arXiv:1704.04760. ([501, Jouppi et al., 2017](29_references.md#source-501))
4. **NVIDIA Corporation (2017).** *NVIDIA Tesla V100 GPU Architecture: the world's most advanced data center GPU* (white paper WP-08608-001_v1.1, August 2017). NVIDIA. ([401, NVIDIA, 2017](29_references.md#source-401))
5. **NVIDIA Corporation (2026).** *CUDA Programming Guide, v13.5: 1.2 Programming Model* (last updated 31 October 2026). NVIDIA Docs. ([423, NVIDIA, 2026](29_references.md#source-423))
6. **Aubrey, K. and Stam, N. (2025).** *Inside NVIDIA Blackwell Ultra: the chip powering the AI factory era* (NVIDIA Technical Blog, 22 August 2025, updated 24 September 2025). NVIDIA. ([415, Aubrey & Stam, 2025](29_references.md#source-415))
7. **Google Cloud (2026).** *TPU architecture (system architecture and TPU versions).* Google LLC. ([506, Google Cloud, 2026](29_references.md#source-506))
8. **Jouppi, N. P., Yoon, D. H., Ashcraft, M., Gottscho, M., Jablin, T. B., Kurian, G., Laudon, J., Li, S., Ma, P., Ma, X., Norrie, T., Patil, N., Prasad, S., Young, C., Zhou, Z. and Patterson, D. (2021).** *Ten Lessons From Three Generations Shaped Google's TPUv4i.* 48th ACM/IEEE International Symposium on Computer Architecture (ISCA), DOI 10.1109/ISCA52012.2021.00010. ([503, Jouppi et al., 2021](29_references.md#source-503))
9. **Google Cloud (2026).** *TPU v2.* Google LLC. ([513, Google Cloud, 2026](29_references.md#source-513))
10. **Google Cloud (2026).** *TPU v3.* Google LLC. ([512, Google Cloud, 2026](29_references.md#source-512))
11. **Jouppi, N. P., Kurian, G., Li, S., Ma, P., Nagarajan, R., Nai, L., Patil, N., Subramanian, S., Swing, A., Towles, B., Young, C., Zhou, X., Zhou, Z. and Patterson, D. (2023).** *TPU v4: An Optically Reconfigurable Supercomputer for Machine Learning with Hardware Support for Embeddings.* Proceedings of the 50th International Symposium on Computer Architecture (ISCA), DOI 10.1145/3579371.3589350. ([502, Jouppi et al., 2023](29_references.md#source-502))
12. **Google Cloud (2026).** *TPU v4.* Google LLC. ([511, Google Cloud, 2026](29_references.md#source-511))
13. **Google Cloud (2026).** *TPU v5e.* Google LLC. ([510, Google Cloud, 2026](29_references.md#source-510))
14. **Google Cloud (2023).** *Announcing Cloud TPU v5e in GA* (blog post, 9 November 2023). Google LLC. ([518, Google Cloud, 2023](29_references.md#source-518))
15. **Google Cloud (2026).** *TPU v5p.* Google LLC. ([509, Google Cloud, 2026](29_references.md#source-509))
16. **Google Cloud (2023).** *Enabling next-generation AI workloads: Announcing TPU v5p and AI Hypercomputer* (blog post, 6 December 2023). Google LLC. ([516, Google Cloud, 2023](29_references.md#source-516))
17. **Google Cloud (2024).** *What's new with Google Cloud's AI Hypercomputer architecture* (blog post, 9 April 2024). Google LLC. ([517, Google Cloud, 2024](29_references.md#source-517))
18. **Google Cloud (2026).** *TPU v6e (Trillium).* Google LLC. ([508, Google Cloud, 2026](29_references.md#source-508))
19. **Google Cloud (2024).** *Trillium TPU is GA* (blog post, 11 December 2024). Google LLC. ([515, Google Cloud, 2024](29_references.md#source-515))
20. **Google Cloud (2026).** *Cloud TPU release notes.* Google LLC. ([505, Google Cloud, 2026](29_references.md#source-505))
21. **Google Cloud (2026).** *TPU7x (Ironwood).* Google LLC. ([507, Google Cloud, 2026](29_references.md#source-507))
22. **Google Cloud (2025).** *Ironwood TPUs and new Axion-based VMs for your AI workloads* (blog post, 6 November 2025). Google LLC. ([514, Google Cloud, 2025](29_references.md#source-514))
23. **MLCommons (2025).** *MLPerf Training v5.0 results* (4 June 2025). MLCommons Association. ([524, MLCommons, 2025](29_references.md#source-524))
24. **MLCommons (2026).** *MLPerf Training v6.1 results* (published 16 November 2026). MLCommons Association. ([451, MLCommons, 2026](29_references.md#source-451))
25. **Google Cloud (2026).** *New AI training performance benchmarks for Google TPUs* (16 November 2026, updated 18 November 2026). Google, The Keyword. ([459, Google Cloud, 2026](29_references.md#source-459))
26. **MLCommons (2026).** *New MLPerf Inference v6.1 benchmark results* (published 16 September 2026). MLCommons Association. ([450, MLCommons, 2026](29_references.md#source-450))
27. **MLCommons (2026).** *Supplemental: MLCommons MLPerf Inference v6.1* (submitter statements, embargo to 16 September 2026). MLCommons. ([592, MLCommons, 2026](29_references.md#source-592))
28. **Vahdat, A. (2026).** *Our eighth generation TPUs: two chips for the agentic era* (blog post, Google Cloud Next, 22 April 2026). Google LLC. ([519, Vahdat, 2026](29_references.md#source-519))
29. **Google Cloud (2026).** *TPU 8t and TPU 8i technical deep dive* (blog post, 22 April 2026). Google LLC. ([520, Google Cloud, 2026](29_references.md#source-520))
30. **Alphabet Inc. (2026).** *Alphabet Q3 2026 earnings conference call transcript, 28 October 2026.* Alphabet Investor Relations. ([579, Alphabet, 2026](29_references.md#source-579))
31. **Anthropic (2025).** *Expanding our use of Google Cloud TPUs and services* (23 October 2025). Anthropic PBC. ([521, Anthropic, 2025](29_references.md#source-521))
32. **Anthropic (2026).** *Google and Broadcom partnership: compute* (6 April 2026). Anthropic PBC. ([522, Anthropic, 2026](29_references.md#source-522))
33. **Amazon Web Services (2019).** *Introducing Amazon EC2 Inf1 instances, high performance and the lowest cost machine learning inference in the cloud* (What's New, posted 2019-12-03). Amazon Web Services, Inc. ([533, Amazon Web Services, 2019](29_references.md#source-533))
34. **Amazon Web Services (n.d.).** *What is AWS Neuron?* (AWS Neuron documentation). Amazon Web Services, Inc. ([536, Amazon Web Services, n.d.](29_references.md#source-536))
35. **Amazon Web Services (2022).** *Announcing Amazon EC2 Trn1 instances for high-performance, cost-effective deep learning training* (What's New, posted 2022-10-10). Amazon Web Services, Inc. ([534, Amazon Web Services, 2022](29_references.md#source-534))
36. **Amazon Web Services (n.d.).** *Amazon EC2 Inf2 instances.* Amazon Web Services, Inc. ([535, Amazon Web Services, n.d.](29_references.md#source-535))
37. **Amazon Web Services (2024).** *Amazon EC2 Trn2 instances are generally available* (What's New, posted 2024-12-03). Amazon Web Services, Inc. ([529, Amazon Web Services, 2024](29_references.md#source-529))
38. **Amazon Web Services (n.d.).** *Trainium2 architecture* (AWS Neuron documentation). Amazon Web Services, Inc. ([528, Amazon Web Services, n.d.](29_references.md#source-528))
39. **Amazon Web Services (n.d.).** *Amazon EC2 Trn2 instances and UltraServers.* Amazon Web Services, Inc. ([530, Amazon Web Services, n.d.](29_references.md#source-530))
40. **Amazon Web Services (2025).** *Announcing Amazon EC2 Trn3 UltraServers for faster, lower-cost generative AI training* (What's New, posted 2025-12-02). Amazon Web Services, Inc. ([525, Amazon Web Services, 2025](29_references.md#source-525))
41. **Amazon Web Services (n.d.).** *Trainium3 architecture* (AWS Neuron documentation). Amazon Web Services, Inc. ([527, Amazon Web Services, n.d.](29_references.md#source-527))
42. **Amazon (2025).** *Project Rainier: AWS Trainium chips compute cluster* (published 2025-06-24, updated 2025-10-29). Amazon.com, Inc. ([537, Amazon, 2025](29_references.md#source-537))
43. **Amazon.com, Inc. (2026).** *Amazon.com Inc. Q3 2026 earnings call transcript, 29 October 2026* (third-party transcript by The Singju Post; not Amazon's own). The Singju Post. ([584, Amazon.com, 2026](29_references.md#source-584))
44. **Amazon (2026).** *Q3 earnings: Andy Jassy on why demand for Amazon's custom chips keeps growing* (published 2026-10-30). Amazon.com, Inc. ([539, Amazon, 2026](29_references.md#source-539))
45. **Amazon (2025).** *Trainium3 UltraServer: faster AI training at lower cost* (key takeaways, dated 2025-12-02). Amazon.com, Inc. ([538, Amazon, 2025](29_references.md#source-538))
46. **Amazon (2026).** *Amazon announces $5B Anthropic investment, up to $20B more* (published 2026-04-20). Amazon.com, Inc. ([540, Amazon, 2026](29_references.md#source-540))
47. **Xu, S. and Ramakrishnan, C. (2024).** *Inside Maia 100* (slides, Hot Chips 2024, day 2). Microsoft Corporation, IEEE Hot Chips 36. ([542, Xu & Ramakrishnan, 2024](29_references.md#source-542))
48. **Guthrie, S. (2026).** *Maia 200: The AI accelerator built for inference* (posted 2026-01-26). Microsoft Corporation, The Official Microsoft Blog. ([541, Guthrie, 2026](29_references.md#source-541))
49. **Meta Platforms, Inc. (2023).** *MTIA v1: Meta's first-generation AI inference accelerator* (posted 2023-05-18). Meta AI blog. ([545, Meta Platforms, 2023](29_references.md#source-545))
50. **Coburn, J., Tang, C. et al. (2025).** *Meta's Second Generation AI Chip: Model-Chip Co-Design and Productionization Experiences.* Proceedings of the 52nd International Symposium on Computer Architecture (ISCA '25), Tokyo, DOI 10.1145/3695053.3731409. ([544, Coburn et al., 2025](29_references.md#source-544))
51. **Song, Y. J., Tulloch, A., Reddy, H., Tang, C. and Thakkar, V. (2026).** *Four MTIA chips in two years: scaling AI experiences for billions* (posted 2026-03-11). Meta Platforms, Inc., Meta AI blog. ([543, Song et al., 2026](29_references.md#source-543))
52. **Microsoft Corporation (2026).** *FY27 Q1 earnings conference call transcript, 28 October 2026.* Microsoft Investor Relations. ([585, Microsoft, 2026](29_references.md#source-585))
53. **Meta (2026).** *Expanding Meta's custom silicon to power our AI workloads* (11 March 2026). Meta Newsroom. ([587, Meta, 2026](29_references.md#source-587))
54. **Broadcom Inc. (2026).** *Broadcom Q3 FY2026 earnings conference call, 2 September 2026* (automated third-party transcript published by Benzinga via Webull; not Broadcom's own transcript). Webull. ([582, Broadcom, 2026](29_references.md#source-582))
55. **OpenAI and Broadcom (2025).** *OpenAI and Broadcom announce strategic collaboration to deploy 10 gigawatts of OpenAI-designed AI accelerators* (2025-10-13). OpenAI. ([546, OpenAI and Broadcom, 2025](29_references.md#source-546))
56. **Qualcomm Technologies (2025).** *HUMAIN and Qualcomm to deploy AI infrastructure in Saudi Arabia (27 October 2025).* Qualcomm Incorporated. ([573, Qualcomm, 2025](29_references.md#source-573))
57. **Qualcomm Technologies (2025).** *Qualcomm unveils AI200 and AI250: redefining rack-scale data center inference performance for the AI era (28 October 2025).* Qualcomm Incorporated. ([572, Qualcomm, 2025](29_references.md#source-572))
58. **Zuo, P. et al. (2025).** *Serving Large Language Models on Huawei CloudMatrix384.* arXiv:2506.12708 (v3, 19 June 2025; not peer-reviewed; authors from Huawei). ([552, Zuo et al., 2025](29_references.md#source-552))
59. **Xu, E. (2025).** *Keynote speech by Eric Xu at Huawei Connect 2025, Shanghai, 18 September 2025.* Huawei Technologies Co., Ltd. ([550, Xu, 2025](29_references.md#source-550))
60. **Wang, D. (2026).** *Opening keynote by David Wang at Huawei Connect 2026, Shanghai, 17 September 2026.* Huawei Technologies Co., Ltd. ([551, Wang, 2026](29_references.md#source-551))
61. **Patel, D., Nishball, D., Xie, M. et al. (2025).** *Huawei AI CloudMatrix 384: China's answer to Nvidia GB200 NVL72.* SemiAnalysis, 16 April 2025 (public part; remainder paywalled). ([555, Patel et al., 2025](29_references.md#source-555))
62. **Huawei (n.d.).** *Atlas 950 SuperPoD: product features and specifications.* Huawei Ascend Community (hiascend.com). ([553, Huawei, n.d.](29_references.md#source-553))
63. **Alibaba Cloud (n.d.).** *Chip model and specifications (Zhenwu PPU).* Alibaba Cloud Documentation Center. ([560, Alibaba Cloud, n.d.](29_references.md#source-560))
64. **Mann, T. (2025).** *Baidu answers China's call for home-grown silicon with custom AI accelerators.* The Register, 13 November 2025. ([561, Mann, 2025](29_references.md#source-561))
65. **Somala, V. (2026).** *Will Huawei catch up to Nvidia by 2030?* Epoch AI, published 4 September 2026, updated 24 September 2026. ([554, Somala, 2026](29_references.md#source-554))
66. **Yicai Global (2026).** *Chinese AI chip giant Cambricon posts first annual profit since listing.* Yicai, 13 March 2026; reposted by the Shanghai Stock Exchange English site. ([559, Yicai Global, 2026](29_references.md#source-559))
67. **Bureau of Industry and Security (2025).** *Guidance on Application of General Prohibition 10 (GP10) to People's Republic of China (PRC) Advanced-Computing Integrated Circuits (ICs), 13 May 2025.* U.S. Department of Commerce. ([556, Bureau of Industry and Security, 2025](29_references.md#source-556))
68. **Bureau of Industry and Security (2023).** *Implementation of Additional Export Controls: Certain Advanced Computing Items; Supercomputer and Semiconductor End Use; Updates and Corrections (interim final rule).* Federal Register 88(205), 73458, 25 October 2023. U.S. Department of Commerce. ([557, Bureau of Industry and Security, 2023](29_references.md#source-557))
69. **Bureau of Industry and Security (2026).** *Revision to License Review Policy for Advanced Computing Commodities (final rule).* Federal Register 91(10), 1684-1689, 15 January 2026. U.S. Department of Commerce. ([558, Bureau of Industry and Security, 2026](29_references.md#source-558))
70. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
71. **NVIDIA Corporation (n.d.).** *NVIDIA Vera Rubin NVL72* (product page with specification table, HTML version). NVIDIA. ([419, NVIDIA, n.d.](29_references.md#source-419))
72. **NVIDIA Corporation (n.d.).** *NVIDIA GB200 NVL72* (product page with specification table). NVIDIA. ([413, NVIDIA, n.d.](29_references.md#source-413))
73. **Ibarra, A., Quilici, C., Shan, B., et al. (2026).** *TPU inference externalization full steam ahead: InferenceX* (7 September 2026). SemiAnalysis. ([595, Ibarra et al., 2026](29_references.md#source-595))
74. **SemiAnalysis (2026).** *InferenceX (formerly InferenceMAX): open-source continuous inference benchmark, repository README.* GitHub, SemiAnalysisAI. ([462, SemiAnalysis, 2026](29_references.md#source-462))
75. **Axelera AI (2025).** *Axelera announces Europa AIPU, setting new industry benchmark for AI accelerator performance, power efficiency and affordability (21 October 2025).* Axelera AI. ([569, Axelera AI, 2025](29_references.md#source-569))
76. **NVIDIA Corporation (2026).** *Annual report on Form 10-K for the fiscal year ended 25 January 2026.* U.S. Securities and Exchange Commission. ([470, NVIDIA, 2026](29_references.md#source-470))
77. **Broadcom Inc. (2026).** *Quarterly Report on Form 10-Q for the quarter ended 2 August 2026* (filed 2026-09-10). U.S. Securities and Exchange Commission. ([547, Broadcom, 2026](29_references.md#source-547))
78. **Marvell Technology, Inc. (2026).** *Annual Report on Form 10-K for the fiscal year ended 31 January 2026* (filed 2026-03-11). U.S. Securities and Exchange Commission. ([548, Marvell, 2026](29_references.md#source-548))
79. **Marvell Technology, Inc. (2025).** *Custom AI Investor Event* (presentation, 2025-06-17). Marvell Technology, Inc. ([549, Marvell, 2025](29_references.md#source-549))
80. **Meta Platforms, Inc. (2026).** *Meta reports third quarter 2026 results* (21 October 2026; copy of the press release on finviz.com). Finviz. ([586, Meta Platforms, 2026](29_references.md#source-586))
81. **Google Cloud (n.d.).** *Cloud TPU pricing.* Google LLC. ([504, Google Cloud, n.d.](29_references.md#source-504))
82. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML pricing* (page states next update January 2027). Amazon Web Services, Inc. ([531, Amazon Web Services, 2026](29_references.md#source-531))
83. **NVIDIA Corporation (n.d.).** *NVIDIA H100 Tensor Core GPU* (product page with specification table). NVIDIA. ([407, NVIDIA, n.d.](29_references.md#source-407))
84. **NVIDIA Corporation (n.d.).** *NVIDIA DGX B200* (product page with specification table). NVIDIA. ([412, NVIDIA, n.d.](29_references.md#source-412))
85. **Amazon Web Services (2026).** *Amazon EC2 Capacity Blocks for ML pricing.* Amazon Web Services, Inc. ([590, Amazon Web Services, 2026](29_references.md#source-590))
86. **Broadcom Inc. (2026).** *Broadcom Inc. announces third quarter fiscal year 2026 financial results and quarterly dividend* (2 September 2026). Broadcom. ([581, Broadcom, 2026](29_references.md#source-581))
87. **Shan, B., Ibarra, A., Quilici, C. et al. (2026).** *TPU strikes the king* (5 November 2026). SemiAnalysis. ([465, Shan et al., 2026](29_references.md#source-465))
88. **NVIDIA Corporation (2026).** *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027* (press release, 17 November 2026). NVIDIA Investor Relations. ([421, NVIDIA, 2026](29_references.md#source-421))
89. **Patel, D., Xie, M., Nishball, D., et al. (2025).** *TPUv7: Google takes a swing at the king* (28 November 2025). SemiAnalysis. ([596, Patel et al., 2025](29_references.md#source-596))
90. **Amazon Web Services (2026).** *AWS Price List Bulk API, Amazon EC2 offer file, version 20261203190139, published 2026-12-03* (regional files us-east-1, us-east-2, eu-north-1, eu-west-1, eu-central-1). Amazon Web Services, Inc. ([532, Amazon Web Services, 2026](29_references.md#source-532))
91. **European Processor Initiative (2026).** *European Processor Initiative successfully concluded (press release, Paris, 15 July 2026).* EPI consortium. ([562, European Processor Initiative, 2026](29_references.md#source-562))
92. **SiPearl (2026).** *Rhea1 brought to life, one giant leap for EU sovereignty (press release, 26 May 2026).* SiPearl SAS. ([563, SiPearl, 2026](29_references.md#source-563))
93. **SiPearl and Axelera AI (2026).** *Europe's digital sovereignty: SiPearl and Axelera AI launch the first European AI-dedicated server (press release, 3 December 2026).* SiPearl SAS. ([564, SiPearl and Axelera AI, 2026](29_references.md#source-564))
94. **Axelera AI (2026).** *Axelera AI launches Europa: delivers physical and enterprise AI through growing partner ecosystem including Dell and Supermicro (15 September 2026).* Axelera AI. ([568, Axelera AI, 2026](29_references.md#source-568))
95. **Eleftheriou, E. (2025).** *The future of AI inference: introducing Titania (7 March 2025).* Axelera AI Community. ([570, Eleftheriou, 2025](29_references.md#source-570))
96. **XAnge (2026).** *VSORA: new funding to launch Jotunn8 (press release, Meudon-la-Forêt, 1 July 2026).* XAnge. ([571, XAnge, 2026](29_references.md#source-571))
97. **EuroHPC Joint Undertaking (n.d.).** *DARE: Digital Autonomy with RISC-V in Europe.* EuroHPC JU, project page. ([565, EuroHPC Joint Undertaking, n.d.](29_references.md#source-565))
98. **EuroHPC Joint Undertaking (2025).** *Contract signed for Alice Recoque, Europe's new exascale supercomputer (18 November 2025).* EuroHPC JU. ([566, EuroHPC Joint Undertaking, 2025](29_references.md#source-566))
