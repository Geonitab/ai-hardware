# Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum {#beyond-digital-silicon}

Chapters 4 to 7 described the architectures a European buyer can order today. This chapter sorts what lies beyond them into limited products, demonstrators and research. It concerns **L1 Silicon**, because analogue, photonic, neuromorphic, superconducting and reversible designs change how arithmetic is done; **L2 Memory**, because in-memory designs move the arithmetic to the weights; and **L3 Interconnect**, because co-packaged optics is the one photonic technology with a vendor-stated volume. Each approach targets a different binding constraint (Chapter 2) and is judged against the token ledger and the grades **E1** to **E5**. The chapter bears on two theses: T1 (fit beats rank), because each approach fits a different class of work, and T5 (dependency is an architectural risk), because a second source decides whether adoption creates a dependency. The Summary records whether the sources test either. All statuses are as of 2026-12-04.

*Research question: Which approaches beyond digital silicon can a European buyer order today, for which work and on what evidence, and what would have to be true for the others to matter before 2030?*

*Answer in brief: Three groups of products are stated as shipped, on vendor statements only: digital in-memory inference chips (d-Matrix), co-packaged optics in network switches and neuromorphic microcontrollers for sensors. Analogue (Mythic) and photonic (Q.ANT) compute are on offer as an evaluation kit, a proof of concept or a pilot, and most neuromorphic systems are demonstrators; efficiency figures come from small or non-transformer networks at the chip boundary. None reaches product by the chapter's definition, and availability to a European buyer (distributor, delivery, export terms) was not verified for any. Quantum computing is demonstrated as physics and error correction, not as a way to produce tokens. What would have to be true for the others to matter before 2030 is stated as assumed thresholds in Table 8.4, and no source read meets any of them.*

![Approaches beyond digital silicon by the layer they target and their readiness on 2026-12-04](images/diagram_08_beyond_silicon.png)

*Figure 8.1: The approaches of this chapter by the layer each targets, shaded by readiness (graphite: stated as shipped by a vendor; copper: demonstrator or limited product; tint: research). Status as of 2026-12-04; Table 8.1 and Table 8.2 give dates, figures and grades.*

## Six propositions

The chapter argues six propositions; each is supported in the section named.

1. **Each approach targets one layer, and the layer fixes what a buyer must test.** In-memory designs and processing in DRAM target L2 Memory; co-packaged optics L3 Interconnect; photonic, neuromorphic, superconducting and reversible designs L1 Silicon; quantum computing none of the three for AI in the sources read.
2. **The record is thinner than the claims.** The best-graded figures are E2 papers by the developers; no source read holds an independent measurement (E1) of energy or cost per token.
3. **Chip-level efficiency figures from analogue and neuromorphic work do not transfer to a W3 Decode ledger.** They are taken at the chip boundary, on small or non-transformer networks (worked example).
4. **Digital in-memory designs avoid analogue noise but keep the capacity question.** Corsair and NorthPole add a second memory or several chips for capacity (memory-centric compute).
5. **Photonic interconnect has reached early volume on vendor statements; photonic compute has not.** A 2026 review says that, in the cloud, losses and electro-optic interfaces prevent commercial deployment of photonic tensor cores (photonics).
6. **Quantum computing's demonstrated results lie outside token production, for specific reasons beyond scale.** The sources name loading classical data and classical rivals that match some claimed speedups (quantum computing).

## Reading the figures: peak, sustained and the boundary

The token ledger of Chapter 2 asks for tokens per second per user, per accelerator and per rack, joules per token at the wall and at the meter, and euro per million tokens, each at a stated model, precision, context length and latency target. The sources rarely give any of these. They give operations per second per watt (TOPS/W), a ratio against an unnamed or older baseline, or a speedup on one set-up. Four differences make the figures incomparable.

The boundary differs. IBM's 12.4 TOPS/W is "chip-sustained", the best of five chips; the paper estimates 6.7 TOPS/W for the system ([801, Ambrogio et al., 2023](29_references.md#source-801)). Mythic's "up to 100x" is "system-level performance-per-watt-per-dollar", which includes price ([814, Mythic, 2026](29_references.md#source-814)). The precision and the load differ: IBM's inputs are 8-bit unsigned integers; Intel's "as high as 15 TOPS/W" is for 8-bit operations on a pruned perceptron of 14,784 layers with random-noise input ([805, Intel Corporation, 2024](29_references.md#source-805)). The baseline differs: NorthPole is compared with 12 nm GPUs and 14 nm CPUs ([803, Murphy, 2023](29_references.md#source-803)), not current parts. The network differs: keyword spotting, speech transcription, ResNet-50 and that perceptron appear, none a long-context transformer decoder.

Axelera's 214 TOPS for a four-core Metis chip is a peak figure from the company's chief technology officer ([816, Eleftheriou, 2023](29_references.md#source-816)); a peak is a specification (E3), not a result. A vendor's ratio is "vendor-reported" (E4) and says nothing about joules per token until the baseline, model and boundary are known.

## The record: what exists, by approach

Tables 8.1 and 8.2 give, for each approach, an example, the date from which it is available (not announced), a readiness class, the figure with its boundary, the grade, the source and the limitation. The classes are: research (a laboratory result), demonstrator (a system shown but not sold), limited product (sold or shipped only on restricted terms: a pilot, an evaluation kit, a proof of concept, early access or priority customers, or reported by one secondary source) and product (sold, with a documented deployment). The classification is the book's own; no source states it. "Vendor-stated" means the only evidence is the vendor's own statement. "Stated as shipped" means a dated vendor statement that the part ships or is in volume production, even first to priority customers; an evaluation kit, early access, a proof of concept or a pilot for selected participants does not count. The test was applied to the vendor pages read and tests wording, not delivery.

**Table 8.1: Memory-centric and neuromorphic approaches, as of 2026-12-04.**

| Approach | Example | Available (basis) | Readiness | Figure (boundary) | Grade | Source | Limitation |
|---|---|---|---|---|---|---|---|
| Analogue in-memory, phase-change devices | IBM analogue-AI chip, 35 million devices on 34 tiles | Paper 2023; not sold | Demonstrator | Up to 12.4 TOPS/W chip-sustained (best of five chips; system estimate 6.7), 8-bit unsigned integer inputs | E2 | ([801, Ambrogio et al., 2023](29_references.md#source-801)) | Developer-authored; software-equivalent accuracy only on a small network; speech model 9.475% word error rate (9.258% with weight expansion, which raises devices per weight from 2.9 to 3.1) against 7.452% in software, some operations off-chip; no replication |
| Analogue in-memory, product claim | Mythic | Vendor page of 2026-12-04 says "available today" and invites a request for an evaluation kit; an image on the page has the alt text "Specifications for the 2027 Vanguard M2 processor, featuring 24 analog cores, full chiplet platform architecture, and use cases in robotics, auto, and enterprise."; the menu lists "Vanguard"; no dated roadmap text found | Limited product (evaluation kit; vendor-stated, unverified) | "Up to 100x system-level performance-per-watt-per-dollar" against "comparable conventional digital/GPU inference" | E4 | ([814, Mythic, 2026](29_references.md#source-814)) | Metric includes price; no benchmark, model, precision or GPU named; shipments not verified; the alt text is the only dated trace of a later part |
| Analogue in-memory, switched capacitors | EnCharge EN100 | Early-access developers at 2025-06-02 | Demonstrator | 200 trillion operations per second at 8.25 W (press report of a specification) | E5 | ([815, Moore, 2025](29_references.md#source-815)) | Peak; precision not captured; later availability not verified |
| Digital in-memory, SRAM | Axelera Metis, four cores, 12 nm | Described 2023-12-10; no shipment statement read | Limited product (description only; no shipment statement read) | 214 TOPS peak; 6.65 TOPS/mm2 | E3 | ([816, Eleftheriou, 2023](29_references.md#source-816)) | Peak; precision and workload not captured |
| Digital in-memory chiplets with LPDDR5 | d-Matrix Corsair | Full production stated 2026-06-09; volume shipping to priority customers from summer 2026 | Limited product (vendor-stated) | Gimlet Labs post of 2026-03-11: 2 to 5 times speedup in end-to-end request time (interactivity-optimised), up to 10 times (energy-optimised), against the same speculative decoder on GPU "and equivalent energy consumption"; one model, measured and modelled data | E4 | ([817, d-Matrix, 2026](29_references.md#source-817)), ([826, Bartlett et al., 2026](29_references.md#source-826)) | A speedup at equal energy, not joules per token; one model and set-up; partly modelled; no named customer; unconfirmed; the release restates the test as 24 s to under 2 s, a figure the post lacks |
| Processing in DRAM | SK hynix GDDR6-AiM; AiMX card | Sample announced 2022-02-16; prototype card shown September 2023 | Demonstrator | 16 times faster on certain computation, 80% less power; AiMX over 10 times less processing time than GPU systems at one-fifth the power, if built with an ASIC control hub | E4 | ([818, SK hynix, 2022](29_references.md#source-818)), ([819, SK hynix, 2023](29_references.md#source-819)) | "Certain" computations; baseline, batch size and boundary not stated; 13-billion-parameter demonstration |
| Digital inference chip, brain-inspired | IBM NorthPole, 12 nm | Paper 2023; no product found | Demonstrator | 25 times more energy efficient in frames per joule than comparable 12 nm GPUs and 14 nm CPUs on ResNet-50 | E4 | ([802, Modha et al., 2023](29_references.md#source-802)), ([803, Murphy, 2023](29_references.md#source-803)) | Older-node comparators; one vision benchmark; Modha (IBM) says it cannot run GPT-4 |
| Neuromorphic research system | Intel Hala Point, 140,544 cores | Delivered to Sandia on 1 February 2024 (Sandia's photo caption); announced 2024-04-17 | Demonstrator ("research prototype" per Intel) | Up to 1.15 billion neurons and 128 billion synapses, at most 2,600 W; "as high as 15 TOPS/W" in a characterisation | E3 (specification); E4 (efficiency) | ([805, Intel Corporation, 2024](29_references.md#source-805)), ([806, Sandia National Laboratories, 2024](29_references.md#source-806)) | Maximum power, not typical; efficiency is a pruned perceptron on random-noise input, not a task result |
| Digital neuromorphic | SpiNNaker2; spinncloud.com redirects to sparxity.ai on 2026-12-04 | Preprint 2024-01 | Demonstrator (commercial status not verified) | No core count, node or energy figure in the abstract | E3 | ([807, Gonzalez et al., 2024](29_references.md#source-807)), ([808, Sparxity, 2026](29_references.md#source-808)) | Preprint by the design team; Sparxity's page does not mention SpiNNaker; product status not verified |
| Edge neuromorphic | BrainChip Akida 2 | Cloud access announced 2025-08-05 | Limited product | 4 times performance and efficiency gain over Akida 1 | E4 | ([809, BrainChip Holdings, 2025](29_references.md#source-809)), ([810, BrainChip Holdings, 2026](29_references.md#source-810)) | Baseline, workload and boundary not given; cloud access is not a silicon shipment |
| Edge neuromorphic microcontroller | Innatera Pulsar (Delft, the Netherlands, per its release) | "Available now" at 2025-05-21 | Limited product (vendor-stated) | Up to 100 times lower latency and 500 times lower energy than conventional AI processors | E4 | ([811, Innatera, 2025](29_references.md#source-811)), ([812, Innatera Nanosystems BV, 2026](29_references.md#source-812)) | "Up to"; baseline, task and boundary unspecified |

**Table 8.2: Photonic, superconducting, reversible and quantum approaches, as of 2026-12-04.**

| Approach | Example | Available (basis) | Readiness | Figure (boundary) | Grade | Source | Limitation |
|---|---|---|---|---|---|---|---|
| Photonic compute, general | Lightmatter processor | Paper 2025-04-09; no offer found | Demonstrator | ResNet, BERT and an Atari agent run with "near-electronic precision for many workloads" | E2 | ([830, Ahmed et al., 2025](29_references.md#source-830)) | Vendor staff; abstract only read |
| Photonic compute, fixed task | ACCEL (Tsinghua), analogue photoelectronic chip | Paper 2023-10-25 | Research | 74.8 peta-operations per second per watt systemic, 4.6 peta-operations per second | E2 | ([832, Chen et al., 2023](29_references.md#source-832)) | Fixed vision tasks; no language model |
| Photonic co-processor | Q.ANT NPU Gen 2 (8 optical cores); Gen 2+ (16 cores) | Gen 2 and Gen 2+ both tagged "Available now" on the vendor page of 2026-12-04, with "Available as proof of concept" beneath both; IONOS pilot announced 2026-11-09, beginning November 2026, for a limited number of selected participants | Limited product (proof of concept, pilot) | 500 million operations per second per channel (about 100 million in the first generation), as reported by LRZ; LRZ report: Gen 2 over 50 times Gen 1 on matrix-matrix products, 25 times on ResNet-18, card energy about six times lower for the former, precision about 6 to 7 bits | E5; E4 (report) | ([833, Q.ANT GmbH, 2026](29_references.md#source-833)), ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)), ([836, Q.ANT GmbH, 2026](29_references.md#source-836)), ([866, Saleh et al., 2026](29_references.md#source-866)) | Per channel, not a system; generation-to-generation, not against a GPU; the report has a Q.ANT co-author; the page tag is a vendor statement (E4) |
| Photonic interconnect, co-packaged optics switches | NVIDIA Quantum-X Photonics and Spectrum-X Photonics | Announced 2025-03-18; "volume manufacturing" stated 2026-07-21; deployment reported 2026-11-16 | Limited product (volume and deployment stated by the vendor only) | 5 times lower power and 10 times higher mean time between interruptions (MTBI) than pluggable transceivers (2026-07-21) | E4 | ([837, NVIDIA, 2025](29_references.md#source-837)), ([838, Sparks, 2026](29_references.md#source-838)), ([839, NVIDIA, 2026](29_references.md#source-839)) | Different products and metrics in three statements; baseline pluggable optics; boundary not stated; no independent measurement |
| Photonic interconnect, co-packaged optics Ethernet | Broadcom Tomahawk 6 Davisson | Trade press of 2025-10-12 reports shipping | Limited product (shipping reported, unconfirmed) | "On the order of 70%" lower power than front-panel pluggable optics | E5 | ([841, Kumar, 2025](29_references.md#source-841)) | Secondary source; Broadcom's own page not opened; boundary of the 70% not given |
| Optical I/O and fabrics | Lightmatter Passage; Ayar Labs; Celestial AI (Marvell) | Lightmatter roadmap: near-packaged optics 2026, co-packaged 2027; Marvell acquisition completed 2026-02-02 | Limited product to demonstrator | Roadmap and funding only; Ayar Labs reported raising USD 500 million (2026-03-03) | E3 to E5 | ([842, Marvell Technology, 2026](29_references.md#source-842)), ([843, Mann, 2026](29_references.md#source-843)), ([844, Lightmatter, 2026](29_references.md#source-844)) | No shipment figures; roadmaps are not deliveries |
| Superconducting logic | Snowcap Compute | Launched 2025-06-23 with USD 23 million seed funding | Research | No energy or throughput figure in the release | E4 | ([845, Snowcap Compute, 2025](29_references.md#source-845)) | Company's own description; no 2026 update found |
| Reversible, adiabatic logic | Vaire Ice River test chip | Tested August 2025 | Research | Around 30 percent less energy than a regular chip doing the same computation | E5 | ([846, Hulick, 2025](29_references.md#source-846)) | Press report of a company test; benchmark and boundary not stated |
| Quantum error correction | Google Willow | Paper online 2024-12-09 | Research | Logical error suppressed by 2.14 (plus or minus 0.02) per two steps of code distance; distance-7 memory | E2 | ([847, Google Quantum AI and Collaborators, 2025](29_references.md#source-847)) | Vendor-authored; a memory, not a computation |
| Quantum advantage claim | Google Quantum Echoes | Paper and blog 2025-10-22 | Research | 2.1 hours per circuit on Willow against an estimated 3.2 years for a tensor-network contraction on Frontier, a factor of about 13,000 | E2 | ([865, Google Quantum AI and Collaborators, 2025](29_references.md#source-865)), ([848, Mi & Kechedzhi, 2025](29_references.md#source-848)) | Vendor-authored; a physics observable; classical time is an estimate for one method; other claims in text |
| Quantum roadmap | IBM Starling | Press release 2025-06-10; delivery stated "by 2029" | Research (roadmap) | 200 logical qubits, 100 million quantum operations | E3 | ([857, IBM, 2025](29_references.md#source-857)) | A vendor roadmap, not a result |
| Quantum as HPC accelerator | EuroHPC Euro-Q-Exa (LRZ) and SOL (Bologna) | Inaugurated 2026-02-12 and 2026-06-11 | Limited product (research access) | 54 physical qubits (150 planned for end 2026 or early 2027); at least 140 qubits in analogue mode | E5 (public-body press release) | ([858, EuroHPC JU, 2026](29_references.md#source-858)), ([859, EuroHPC JU, 2026](29_references.md#source-859)) | For science users; the 150-qubit upgrade and SOL user access not verified on 2026-12-04 |

The sources read hold no record of approaches tried and withdrawn, so the tables show survivors and the base rate of success is unknown; that selection effect limits every sentence below that starts from what exists.

## Memory-centric compute: analogue, digital and in the DRAM

**Analogue in-memory computing** stores a weight matrix in a crossbar of memory devices and performs the matrix-vector multiplication in place as a physical process ([822, Haensch et al., 2022](29_references.md#source-822)), so the weights do not travel to the arithmetic ([820, Sebastian et al., 2020](29_references.md#source-820)). IBM's chip is documented in a peer-reviewed paper by its developers ([801, Ambrogio et al., 2023](29_references.md#source-801)), which reports up to 12.4 TOPS/W chip-sustained, software-equivalent accuracy on a small keyword-spotting network and, on the MLPerf speech-transcription model (more than 45 million weights on more than 140 million devices across five chips, about three per weight), a word error rate of 9.475% (9.258% with the paper's weight-expansion technique, which raises the devices per weight from 2.9 to 3.1) against 7.452% in software. The joint block and the recurrent-layer vector operations run off-chip, and a week of drift added 0.4 points. The paper states three limits. First, analogue AI "has yet to demonstrate" software-equivalent accuracy on models that need many tiles. Second, given finite endurance and slow programming, such systems must be fully weight-stationary, meaning that every weight must be programmed before inference begins. Third, "digitization becomes a necessity for transformer attention". The book infers from the second limit that the keys and values of attention, new for every request, cannot live in such devices.

Mythic states that its product is "operational, proven, and available today" and invites a request for an evaluation kit, but gives no benchmark ([814, Mythic, 2026](29_references.md#source-814)). A trade-press account of EnCharge's switched-capacitor design names signal-to-noise ratio as analogue computing's problem and reports early-access developers on 2 June 2025 ([815, Moore, 2025](29_references.md#source-815)).

**Digital in-memory computing** keeps the idea and drops the noise. Axelera describes its Metis chip as digital in-memory computing in SRAM and calls it immune to noise ([816, Eleftheriou, 2023](29_references.md#source-816)). Digital designs keep the capacity question. d-Matrix describes Corsair as an SRAM-based in-memory compute chiplet architecture combined with LPDDR5 ([817, d-Matrix, 2026](29_references.md#source-817)): on that description, which is the book's inference, the memory that computes is small and a second memory holds the rest. IBM's NorthPole, a digital chip, shows the same limit from the other side: networks larger than its on-chip memory need several chips, and Dharmendra Modha of IBM says it cannot run GPT-4 ([803, Murphy, 2023](29_references.md#source-803)). Chapters 6 and 9 treat SRAM-centric designs and the memory wall. The one test found for Corsair is a Gimlet Labs analysis of one model's speculative decoding: a 2 to 5 times speedup in end-to-end request time (up to 10 times in an energy-optimised configuration) against the same decoder on GPU at equal energy, on measured and modelled data ([826, Bartlett et al., 2026](29_references.md#source-826)). d-Matrix's release restates it as a 24-second response falling to under two seconds, a figure the post does not contain.

**Processing in DRAM** puts arithmetic in the memory die. SK hynix announced a GDDR6-AiM sample on 2022-02-16 and showed an AiMX card prototype in September 2023, running a 13-billion-parameter model ([818, SK hynix, 2022](29_references.md#source-818)), ([819, SK hynix, 2023](29_references.md#source-819)). Its ratios apply to "certain" computations, and the AiMX figures assume a control hub built as an ASIC. The sources read give no shipment date. Samsung's HBM-PIM is omitted because its primary sources could not be opened.

No independent benchmark of any product in this section was found; MLCommons' MLPerf Tiny page names no analogue, in-memory or neuromorphic entry, though its results sheet was not read ([823, MLCommons, 2026](29_references.md#source-823)).

## Neuromorphic computing

In the sources, neuromorphic hardware covers chips modelled on neural circuits, from event-driven microcontrollers for sensors to research systems with billions of simulated neurons; much of the work has focused on hardware development ([821, Schuman et al., 2022](29_references.md#source-821)).

At the large end, Intel's Hala Point supports up to 1.15 billion neurons and 128 billion synapses at no more than 2,600 W, and Intel reports efficiencies "as high as 15 TOPS/W", from a characterisation of a pruned perceptron (Table 8.1) ([805, Intel Corporation, 2024](29_references.md#source-805)). Intel calls it a research prototype. Sandia, its recipient, says researchers do not seek "global replacements of all traditional processing" ([806, Sandia National Laboratories, 2024](29_references.md#source-806)).

IBM's NorthPole is a digital, inference-only chip made on a 12 nm process ([803, Murphy, 2023](29_references.md#source-803)). Being digital, it has no analogue device noise, and its release reports a 22 times lower latency metric than comparable technology ([804, American Association for the Advancement of Science (AAAS), 2023](29_references.md#source-804)). The abstract says NorthPole "outperforms all prevalent architectures, even those that use more-advanced technology processes" ([802, Modha et al., 2023](29_references.md#source-802)); the tests were ResNet-50 and Yolo-v4, and the authors are IBM staff.

At the small end, three vendors sell or describe parts for always-on sensing: BrainChip's Akida 2 through a cloud service from 2025-08-05, Innatera's Pulsar microcontroller from 2025-05-21 and, from SynSense, an event-based vision sensor with a 327,000-neuron convolutional pipeline described in a 2023 paper ([813, Richter et al., 2023](29_references.md#source-813)). All efficiency ratios are vendor-reported (E4), with unspecified baselines. The sources show no spiking network matching a transformer language model, an absence of evidence, not of possibility. BrainChip describes its state-space networks as using less memory and fewer computations than transformers, without discussing spiking transformers ([810, BrainChip Holdings, 2026](29_references.md#source-810)).

## Photonics: interconnect and compute

**Photonic interconnect** replaces electrical signalling between chips and switches with light, and co-packaged optics places the optical engine beside the switch silicon. It targets L3 (Chapter 11). On 2025-03-18 NVIDIA announced co-packaged-optics InfiniBand and Ethernet switches for 2025 and 2026, with 3.5 times better power efficiency ([837, NVIDIA, 2025](29_references.md#source-837)). On 2026-07-21 it stated that its co-packaged-optics scale-out switch was in volume manufacturing with 5 times lower power and 10 times higher MTBI (mean time between interruptions) than pluggable transceivers, naming CoreWeave, Lambda and OCI among the first adopters ([839, NVIDIA, 2026](29_references.md#source-839)). On 2026-11-16 it reported that Lambda uses the switches to connect GB300 NVL72 racks with more than 10,000 GPUs; the same post gives product claims of up to 5 times better power efficiency and 15 times higher reliability, and no measurement at Lambda ([838, Sparks, 2026](29_references.md#source-838)). The three statements concern different products and metrics, are vendor-reported (E4) and state no boundary; no source read gives the share of a cluster's power or cost taken by optical links, so the effect at the wall cannot be judged. Trade press reports Broadcom's co-packaged-optics Ethernet switch shipping on 2025-10-12; Broadcom's own page was not opened ([841, Kumar, 2025](29_references.md#source-841)). Marvell, which completed its acquisition of Celestial AI on 2026-02-02, expects initial revenue in the second half of its fiscal 2028 (*expected*) ([842, Marvell Technology, 2026](29_references.md#source-842)), and Lightmatter's roadmap places co-packaged optics in 2027 (*expected*, attributed) ([844, Lightmatter, 2026](29_references.md#source-844)).

**Photonic compute** performs the multiply-accumulate in light. A 2025 *Nature* paper by Lightmatter's authors reports a processor running ResNet, BERT and an Atari agent with "near-electronic precision for many workloads" ([830, Ahmed et al., 2025](29_references.md#source-830)). A 2026 Perspective in *Nature Photonics*, by authors at the University of California, Irvine with no vendor affiliation listed (one declares a patent application on programmable photonic waveguides), says in its abstract that photonic systems are "closing the gap" with digital accelerators, that in the cloud (heterogeneous systems with large vector inputs) losses and electro-optic interfaces "dominate power and impede throughput, preventing the commercial deployment of photonic tensor cores", and that photonics is "a viable near-term strategy within the existing digital ecosystem" ([831, Nechipurenko et al., 2026](29_references.md#source-831)). Only its abstract could be re-read; nothing else is used.

Q.ANT of Germany is the one supplier of a photonic co-processor found in the sources read. Its product page tags the eight-core NPU Gen 2 and the 16-core Gen 2+ "Available now" and adds beneath both "Available as proof of concept"; a trade-press item quoted on the page says commercial systems are planned for the second half of 2027 ([833, Q.ANT GmbH, 2026](29_references.md#source-833)). These are vendor statements (E4); the chapter does not count Q.ANT as stated as shipped. The Leibniz Supercomputing Centre (LRZ) evaluated the first two generations on MNIST, ResNet and HPC workloads. It reports, without a stated workload or boundary, a fall in power consumption of about 50 to 84 percent from the first to the second generation on typical HPC workloads, and 350 to 420 W for server and card against up to 1,000 W for GPUs. LRZ's test report, issued on Zenodo on 11 November 2026 with one Q.ANT-affiliated author among five, reports in its abstract that Gen 2 exceeds Gen 1 by more than 50 times on matrix-matrix multiplication and 25 times on ResNet-18 inference, that card energy for the former falls about sixfold and that analogue noise limits effective precision to about 6 to 7 bits; it names conversion, data movement and compiler support as constraints ([866, Saleh et al., 2026](29_references.md#source-866)). The second generation reaches 500 million operations per second per channel, about five times the first, and LRZ gives the total over eight channels as 4 Gop/s, though its text misprints "four trillion" ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)). Q.ANT and IONOS announced on 2026-11-09 a bare-metal pilot, from November 2026, free for a limited number of selected participants ([836, Q.ANT GmbH, 2026](29_references.md#source-836)); on 2026-11-17 Q.ANT announced an AMD GPU hybrid running a language model with an optical layer in place of an attention layer, a modified model with no throughput or energy figure ([835, Q.ANT GmbH, 2026](29_references.md#source-835)). No like-for-like GPU comparison was found.

## Superconducting and reversible logic

Both are research. Snowcap Compute launched on 2025-06-23 with USD 23 million of seed funding to build a superconducting compute platform and gave no energy or throughput figure ([845, Snowcap Compute, 2025](29_references.md#source-845)). Vaire's test chip drew around 30 percent less energy than a regular chip doing the same computation, according to a press report whose experts expect reversible computing to take a long time to become mainstream ([846, Hulick, 2025](29_references.md#source-846)). A token ledger can take an energy figure for superconducting logic only if its boundary includes cooling power.

## Quantum computing and AI: demonstrated and not

**Demonstrated.** Google reported a distance-7 surface-code memory on Willow with logical error suppressed by a factor of 2.14 for each increase of code distance by two ([847, Google Quantum AI and Collaborators, 2025](29_references.md#source-847)). Others report a neutral-atom architecture of up to 448 atoms ([854, Bluvstein et al., 2026](29_references.md#source-854)), a 98-qubit trapped-ion processor ([855, Ransford et al., 2025](29_references.md#source-855)) and, in a preprint, computations with 48 to 94 logical qubits beyond break-even, with postselection ([856, Dasu et al., 2026](29_references.md#source-856)). "Logical qubit" has no common definition, so counts are not comparable. Google's Nature paper on its Quantum Echoes experiment gives about 2.1 hours per circuit on Willow against an estimated 3.2 years for a tensor-network contraction on Frontier, for a physics observable ([865, Google Quantum AI and Collaborators, 2025](29_references.md#source-865)); the companion molecular application is "not yet beyond classical" ([848, Mi & Kechedzhi, 2025](29_references.md#source-848)). A 2026 preprint (not peer reviewed at retrieval; authors include quantum-software staff) reviews advantage experiments by IBM, D-Wave and Google where classical tensor-network simulations were demonstrated or attempted ([853, Kshetrimayum et al., 2026](29_references.md#source-853)). None of the claims in the sources read concerns an AI workload.

**Obstacles for machine learning.** The sources give specific results, each tied to an input model. Aaronson's 2015 commentary finds that the HHL linear-systems algorithm achieves its logarithmic time only under four caveats, the first being loading the input into quantum memory ([849, Aaronson, 2015](29_references.md#source-849)). Tang showed that the quantum recommendation algorithm of Kerenidis and Prakash gives no exponential speedup over a classical algorithm with classical sampling access ([850, Tang, 2019](29_references.md#source-850)), and Chia and co-authors found compelling evidence that quantum singular value transformation in the QRAM input model gives none either, though polynomial speedups remain possible ([851, Chia et al., 2022](29_references.md#source-851)). A 2025 arXiv survey of end-to-end complexities, whose peer-review status was not verified, concludes that few of the quantum machine learning algorithms considered show promise of advantage soon ([852, Dalzell et al., 2025](29_references.md#source-852)). These results do not cover sampling, optimisation or simulation, and no source read addresses large language models on quantum hardware. IBM's roadmap, a system called Starling by 2029 with 200 logical qubits and 100 million quantum operations, is a vendor expectation that names no AI workload ([857, IBM, 2025](29_references.md#source-857)).

## Putting a figure into a ledger

### Worked example: what a chip's TOPS/W implies for a decoder's joules per token

*Illustrative. Inputs from sources are marked with their number; assumptions are marked A.*

This example asks what IBM's 12.4 TOPS/W implies for the weight matrices of a decoder-only model in a W3 Decode ledger. The inputs are 12.4 TOPS/W, chip-sustained, 8-bit inputs, the best of five chips, with a system estimate of 6.7 (801); 35 million devices per chip (801); 2.9 devices per weight on average for the speech model, 3.1 with weight expansion, 2 on the best chip (801). The assumptions are A1, 70 billion weights, all mappable; A2, two operations per weight per token (conventions vary); A3, 3.1 devices per weight; A4, 80 layers, width 8,192, context 8,192 tokens, for the attention count; A5, 9 million weights per chip, derived as the 45 million weights of the speech model over its five chips (the paper states no per-chip capacity, and chip 5 holds only about 1.8 million).

```python
eff, eff_sys = 12.4e12, 6.7e12      # operations per joule: best chip, system estimate (801)
dev_per_chip = 35e6                 # 801
weights, ops_per_weight = 70e9, 2   # A1, A2
for dpw in (3.1, 2.0):              # A3; the best chip uses 2
    print(round(weights * dpw / dev_per_chip))     # 6200, then 4000 chips
print(round(weights / 9e6))                        # A5: 7778 chips at 9 million weights per chip
for e in (eff, eff_sys):
    print(weights * ops_per_weight / e)            # 0.0113, then 0.0209 J per token
layers, width, ctx = 80, 8192, 8192                # A4
print(f"{4 * layers * width * ctx:.3e}")         # 2.147e+10 attention operations per token
```

**Step 1, capacity.** At 3.1 devices per weight the model needs 70 x 10^9 x 3.1 / 35 x 10^6 = about 6,200 chips; at the best chip's 2 devices per weight, 4,000; at A5, about 7,800. On the paper's weight-stationary limit, chips cannot be time-shared between layers or models. Decode weights are static, which a weight-stationary part needs, and a 13-billion-parameter model would need about 1,150 chips.

**Step 2, energy of the weight matrices at the chip boundary.** One token needs 70 x 10^9 x 2 = 1.4 x 10^11 operations: 0.0113 J, about 11 mJ, at 12.4 x 10^12 operations per joule; about 21 mJ at the system estimate of 6.7; 2.1 mJ for 13 billion weights at 12.4.

**Step 3, what is outside the boundary.** The paper says attention must be digitised, so its operations run elsewhere: 4 x 80 x 8,192 x 8,192 = 2.1 x 10^10 per token at 8,192 tokens, about 15% of the weight operations, and 3.4 x 10^11 at 131,072 tokens, about 2.5 times as many. The KV cache, host, network and cooling are also outside. The 11 mJ is a floor, at the best chip's efficiency, for one part of the work at one context, not joules per token at the wall (Chapter 2).

**Step 4, what cannot be concluded.** The ledger also needs tokens per second per user at a latency target; the sources give none, and the chapter holds no cited GPU joules-per-token figure with a stated boundary, so it states no ratio. The example yields a boundary, not a comparison.

## The counter-position: one of these will arrive within the decade

The strongest form of the argument runs as follows. Photonic interconnect has arrived: a vendor states volume manufacturing, names three adopters and describes a deployment of over 10,000 GPUs. Photonic compute has a German supplier, an operator evaluation showing a fivefold rise in channel rate, a pilot and a review whose authors say that, with focused advances, photonics can open the door to broader adoption over the next decade ([831, Nechipurenko et al., 2026](29_references.md#source-831)); LRZ's researchers believe that Q.ANT chips could be ready for AI clusters within one or two further development cycles ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)). Digital in-memory chips are in production on their maker's statement; quantum error correction crossed a threshold in a peer-reviewed paper. Three arguments strengthen the case: hardware transitions usually begin as niche parts with vendor-reported gains; a hybrid analogue-digital design is a design choice, not a defect; and decode weights are static, which suits a weight-stationary part. With four to five approaches and a decade, one is likely to matter.

The answer has four parts. First, a concession: if "arrive" means that a vendor states shipment in volume, co-packaged optics qualifies, and digital in-memory chips more weakly; that rests on vendor statements, one trade-press report and a roadmap, so it is *observable* only as vendor-reported (Table 8.3) until a second operator reports field data. Second, in the book's view a purchase case needs a higher bar (practical guide): an orderable product with an E1 or E2 measurement, at equal accuracy and node or wall boundary, on a model class the organisation runs; co-packaged optics does not yet meet it. Third, the tables show survivors only, so no base rate for failed niche parts exists in the sources, and the worked example, which concedes hybrid designs and static weights, counts thousands of chips for a 70-billion-weight model at one 2023 research chip's device density; a denser device would lower the count. Fourth, in the book's view "within the decade" cannot fail before the 2030s and so cannot guide a decision in 2027; the register replaces the date with triggers. Whether a verified gain would lower totals is open: *AI Environment*, Chapter 10 found per-unit figures falling while data-centre totals rose, a pattern consistent with rebound but not demonstrating it ([14, Nordqvist, 2026](29_references.md#source-14)).

## What would have to be true: labelled statements about the future

Here "matter to a buyer" means "become eligible for a purchase case under the buyer's rule" (practical guide): limited product or above, with an E1 or E2 result at the buyer's boundary. The sources read hold no figure for how much better a part must be, so Table 8.4 states thresholds as assumptions of the book, supplied by no source and chosen so that each can be checked. No source read meets any row of Table 8.4; for edge neuromorphic parts that follows from the evidence (vendor ratios only, row M6), not from the frame. Table 8.3 lists the statements about the future that the sources do support, each labelled (*AI Governance*, Chapter 22). *Observable* means happening now or already happened and documented; where the only document is the seller's own statement, the row says "vendor-reported". *Expected* means supported by a stated trend or a decided instrument or, as the book's rule for roadmaps, a vendor's dated roadmap item, attributed and unconfirmed. *Speculation* means plausible but unsupported by present evidence. A statement about the present is never labelled *expected*. The author's own projections are confined to the Summary.

**Table 8.3: Statements about the future, with labels and basis.**

| Statement | Label | Basis |
|---|---|---|
| Co-packaged-optics scale-out switches are in volume manufacturing and deployed at Lambda (statements of 2026-07-21 and 2026-11-16) | *observable*, vendor-reported (E4) | NVIDIA's statements ([839, NVIDIA, 2026](29_references.md#source-839)), ([838, Sparks, 2026](29_references.md#source-838)); no second operator's field data |
| Broadcom's co-packaged-optics Ethernet switch is shipping (report of 2025-10-12) | *observable*, trade-press report, unconfirmed (E5) | ([841, Kumar, 2025](29_references.md#source-841)); Broadcom's own page not opened |
| Lightmatter offers co-packaged optics in 2027 | *expected* | Lightmatter's roadmap, attributed ([844, Lightmatter, 2026](29_references.md#source-844)); not shown to be a switch |
| Marvell's Celestial AI fabric earns initial revenue in the second half of Marvell's fiscal 2028 | *expected* | Marvell's statement ([842, Marvell Technology, 2026](29_references.md#source-842)); later than 2027; not shown to be a switch |
| Corsair ships in volume to priority customers ("beginning this summer", statement of 2026-06-09) | *observable* as a statement, vendor-reported (E4); the shipment itself is undocumented | ([817, d-Matrix, 2026](29_references.md#source-817)); the summer has passed and no delivery report was found |
| General-purpose photonic compute matches digital before 2030 | *speculation* | The review's abstract names losses and electro-optic interfaces as barriers; its expectation of broader adoption is conditional ([831, Nechipurenko et al., 2026](29_references.md#source-831)) |
| A photonic co-processor could be ready for AI clusters in one or two development cycles | *speculation* | LRZ evaluators' belief ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)); the only measured trend is one generation of one vendor |
| Analogue in-memory compute serves a transformer decoder | *speculation* | The paper says attention needs digitisation and many-tile accuracy is not shown ([801, Ambrogio et al., 2023](29_references.md#source-801)) |
| Neuromorphic systems replace conventional hardware for language models | *speculation* | Sandia's researchers do not aim at replacement ([806, Sandia National Laboratories, 2024](29_references.md#source-806)) |
| Superconducting or reversible logic is buyable before 2030 | *speculation* | One seed-funding release and one test chip ([845, Snowcap Compute, 2025](29_references.md#source-845)), ([846, Hulick, 2025](29_references.md#source-846)) |
| IBM delivers 200 logical qubits by 2029 | *expected* | IBM's roadmap, attributed ([857, IBM, 2025](29_references.md#source-857)) |
| Quantum computers lower the cost of producing tokens before 2030 | *speculation* | No end-to-end resource estimate for a machine-learning task; data-loading results ([849, Aaronson, 2015](29_references.md#source-849)), ([852, Dalzell et al., 2025](29_references.md#source-852)) |
| Euro-Q-Exa reaches 150 qubits by the end of 2026 or in early 2027 | *expected* | EuroHPC's release gives both dates ([858, EuroHPC JU, 2026](29_references.md#source-858)); not confirmed on 2026-12-04 |
| Chalmers' Wallenberg Centre achieves a superconducting quantum computer with 100 well-functioning qubits | *speculation* | An aim stated without a date ([863, Chalmers University of Technology, 2025](29_references.md#source-863)); achieved qubit count not verified |
| The Quantum Act is adopted as proposed | *speculation* | Proposal of 2026-11-25 only ([861, European Commission, 2026](29_references.md#source-861)) |

**Table 8.4: Assumed thresholds for an approach to matter before 2030 (assumptions of the book, not findings).**

*Common frame, M0, a default for hosted decoder inference that the buyer replaces with the model class it runs (row M6 does so for edge parts):* a decoder model of at least 70 billion weights at a context of 8,192 tokens, at the per-user rate the buyer's service level requires, measured at node or wall with conversion, memory and host inside, at equal accuracy within the buyer's tolerance, against the buyer's current GPU node measured the same way. *Orderable:* on sale in the Union by 2028-12-31, to leave a procurement and deployment cycle before 2030.

| Approach | Assumed threshold | Held in the sources read |
|---|---|---|
| Co-packaged optics | M1: field data on power and failure rate from at least two operators, independent of the vendor, showing at least 2 times lower optical power and no higher failure rate than pluggable optics; a second supplier whose switch works with the GPUs, network cards and software of the platform bought, orderable | Vendor-reported 5 times lower power and 10 times higher MTBI; one operator named; interoperability not addressed |
| Digital in-memory and photonic compute (hosted inference) | M2: common frame, joules per token at least 2 times lower and euro per million tokens no higher, with conversion (photonic) inside the boundary and a model not redesigned for the part, orderable | One speedup at equal energy, partly modelled; no E1 or E2 result at the wall; the one photonic language-model demonstration replaced an attention layer ([835, Q.ANT GmbH, 2026](29_references.md#source-835)) |
| Analogue in-memory compute | M3: attention mapped without a digital fallback and accuracy in tolerance on a model of at least 7 billion weights across chips (about 620 chips at 3.1 devices per weight, Appendix A), then M2 | Software-equivalent accuracy on a small network; attention digitised ([801, Ambrogio et al., 2023](29_references.md#source-801)) |
| Superconducting and reversible logic | M4: a measured chip with cooling power inside the boundary, at least 2 times lower energy than CMOS for the same computation | A seed-funding release and a press report of a test chip |
| Edge neuromorphic and in-memory parts (W5 Perceive at the edge) | M6: M0 does not apply, because these parts target small sensor models, not a 70-billion-weight decoder. Joules per inference and latency at a stated sensor task and model class of the buyer (for example keyword spotting or image classification), measured at the device boundary with sensor interface and memory inside, at equal accuracy, an E1 or E2 result at least 2 times lower in energy per inference at equal or lower latency than a conventional microcontroller or NPU measured the same way, orderable by 2028-12-31 | Vendor-reported "up to" 100 times lower latency and 500 times lower energy, with baseline, task and boundary unspecified ([811, Innatera, 2025](29_references.md#source-811)); MLPerf Tiny page names no such entry, results sheet not read ([823, MLCommons, 2026](29_references.md#source-823)) |
| Quantum computing | M5: fault-tolerant machines of the size IBM's roadmap names (200 logical qubits, 100 million operations, stated for 2029) ([857, IBM, 2025](29_references.md#source-857)) and a machine-learning algorithm, not dequantised, with an end-to-end resource estimate that includes loading data and shows a lower cost than classical for a named task ([852, Dalzell et al., 2025](29_references.md#source-852)) | No such estimate; data-loading results |

## Europe first: programmes, suppliers and access

**Quantum infrastructure.** EuroHPC inaugurated Euro-Q-Exa at the Leibniz Supercomputing Centre on 2026-02-12 with 54 physical qubits. The release gives the 150-qubit upgrade for "the end of 2026" and, in a quotation, "early 2027" (*expected*, plans); installation was not confirmed on 2026-12-04 ([858, EuroHPC JU, 2026](29_references.md#source-858)). SOL, supplied by Pasqal, was inaugurated in Bologna on 2026-06-11 as the sixth EuroHPC quantum computer, with at least 140 qubits in analogue mode. It was calibrating, with user availability expected by autumn 2026, a date now past and not verified ([859, EuroHPC JU, 2026](29_references.md#source-859)). These are research infrastructure, not capacity for tokens. *AI Export Control* (Chapter 8) examines how far export controls reach cloud compute and remote access: under the United States rule it reads, the shipment of a chip to a data centre is controlled, not the cloud service as such ([15, Nordqvist, 2026](29_references.md#source-15)).

**Policy.** The Commission put forward a Quantum Europe Strategy on 2025-07-02 with the aim of making Europe a global leader by 2030, which as a forecast is *speculation* ([860, European Commission, 2025](29_references.md#source-860)). It published a proposal for a Quantum Act, COM(2026) 965, on 2026-11-25, a proposal stage only ([861, European Commission, 2026](29_references.md#source-861)). Sweden's government presented a quantum technology strategy on 2026-08-18 with measures in five areas ([862, Regeringen (Utbildningsdepartementet), 2026](29_references.md#source-862)). Chalmers' Wallenberg Centre for Quantum Technology states the aim of a superconducting quantum computer with one hundred well-functioning qubits and one useful algorithm, without a date (*speculation*); its status was not verified ([863, Chalmers University of Technology, 2025](29_references.md#source-863)).

**Photonics and neuromorphic work.** The PIXEurope photonic integrated circuits pilot line runs from 2025-06-01 to 2030-05-31, a grant period (*expected*), at a total cost of about EUR 176 million, half from the EU ([864, European Commission, 2025](29_references.md#source-864)). Q.ANT of Stuttgart, IONOS of Karlsruhe and LRZ are the photonic-compute supplier, pilot partner and evaluator in the sources read; Photonics21 was not searched. EBRAINS offers free remote access for evaluation and basic research to BrainScaleS in Heidelberg (analogue or mixed-signal) and SpiNNaker in Manchester (digital); its wiki was down on 2026-12-01 ([824, EBRAINS, 2026](29_references.md#source-824)). The FAMES pilot line (Chips Joint Undertaking) lists neuromorphic computing among seven demonstrators ([825, FAMES Pilot Line (via EE Journal), 2026](29_references.md#source-825)). No European co-packaged-optics source appears in the sources read.

## Acting on the record

### Practical guide: run a watch list for post-silicon technologies

**Purpose.** Keep a short, dated register of technologies that cannot yet be bought on evidence, each with a trigger that reopens the hardware choice (Chapter 24) when the evidence changes.

**Roles.** The watch-list owner (a hardware architect) is accountable. The procurement lead checks availability claims against actual offers, a security and export-control contact checks provenance and remote access, and an independent reviewer from outside the architecture team re-opens sources. The architecture board sponsors the list.

**Steps.**

1. Limit the list to eight entries, one per approach family, each tied to a layer (L1 to L3) and a workload class (W1 to W5).
2. Record for each entry the readiness class, the as-of date, the best evidence grade and the sources with number and date.
3. Write the promotion trigger as a condition at the buyer's boundary: an E1 or E2 measurement, at equal accuracy, counted at node or wall, on a model class the organisation runs, with the thresholds of Table 8.4 adapted to the organisation.
4. Let a vendor statement move an entry up one class at most, and never to product.
5. Write a removal trigger: no new evidence for 24 months, or a source corrected or withdrawn, which forces re-grading within 30 days.
6. Review every six months and on named events (a new E1 or E2 source, an offer, a change in an export or procurement rule); the independent reviewer re-opens at least two sources.
7. Commit every change with date, sources and reviewer. Cite an entry in a purchase case only at limited product or above with E1 or E2 evidence.

```yaml
register: HWD-NR-0801
kind: post-silicon-watch-list
illustrative: true
as_of: 2026-12-04
next_review: 2027-06-04
owner_role: hardware architect
reviewer_role: independent reviewer
scale: [research, demonstrator, limited_product, product]
entries:   # best_result_grade: best grade of a figure in Tables 8.1 and 8.2; specifications, roadmaps and reviews are not results
  - id: W-01
    approach: co-packaged optics
    layer: L3
    readiness: limited_product   # vendor statements move an entry one class
    best_result_grade: E4
    sources: [837, 838, 839, 841, 842, 844]
    promote_when: field data on power and failure rate from a second operator
  - id: W-02
    approach: digital in-memory and in-DRAM inference
    layer: L2
    readiness: limited_product
    best_result_grade: E4
    sources: [816, 817, 818, 819, 826]
    promote_when: E1 energy per token at equal accuracy on a decoder model
  - id: W-03
    approach: photonic co-processor
    layer: L1
    readiness: limited_product
    best_result_grade: E2   # laboratory results (830, 832); the vendor's product page is E4
    sources: [830, 831, 832, 833, 834, 836, 866]
    promote_when: E1 node-level result including conversion and host
  - id: W-04
    approach: analogue in-memory
    layer: L2
    readiness: demonstrator
    best_result_grade: E2
    sources: [801, 814]
    promote_when: transformer attention mapped without digital fallback
  - id: W-05
    approach: neuromorphic
    layer: L1
    readiness: demonstrator
    best_result_grade: E4   # NorthPole efficiency, Innatera; Hala Point specification is E3
    sources: [802, 805, 811]
    promote_when: matched transformer-class task at E1 (large systems); joules per inference at a stated sensor task at E1 or E2 against a conventional microcontroller (edge parts)
  - id: W-06
    approach: superconducting and reversible logic
    layer: L1
    readiness: research
    best_result_grade: E5
    sources: [845, 846]
    promote_when: published chip energy with cooling inside the boundary
  - id: W-07
    approach: quantum for AI
    layer: none
    readiness: research
    best_result_grade: E2
    sources: [847, 849, 852, 857]
    promote_when: end-to-end resource estimate for a named task
remove_when: no new evidence for 24 months
```

**Definition of done.** The register is in version control, every entry has dated sources and a promotion trigger, one review has been held with the independent reviewer's sign-off, and the next date is set. The interval, the 24-month rule and the limit of eight entries are defaults to adapt.

### Across the usage modes

Rows are the chapter's reading, not findings of the sources.


| Usage mode | What the demand asks of hardware | Position of the approaches of this chapter |
|---|---|---|
| **Mode 0 Ambient AI** | Always-on small models on sensors and devices (W5) | Edge neuromorphic parts are stated as shipped for this class on vendor statements (E4); no independent benchmark found |
| **Mode 1 Conversational assistants** | Hosted prefill and decode at interactive latency (W2, W3) | Only digital in-memory inference is stated as shipped, with one latency result; no decode ledger exists for any approach |
| **Mode 2 Embedded workplace assistants** | Hosted inference plus retrieval (W4) | No evidence specific to retrieval; exposure is through the hosting provider |
| **Mode 3 Agentic work tools** | Many sequential calls with long contexts and per-request state | Weight-stationary analogue designs cannot hold per-request state (the chapter's reading of ([801, Ambrogio et al., 2023](29_references.md#source-801))) |
| **Mode 4 Built AI applications** | The organisation chooses the serving platform | A post-silicon part enters as a provider's choice; the watch list and the portability test (Chapter 12) are the controls |
| **Mode 5 Autonomous production agents** | Sustained, unattended, high-volume use | Reliability data are the condition; the only figures, for optics, are vendor-reported (E4) |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.*

Nordvik Region has no data centre of its own, so it buys none of these technologies directly. Its architecture board keeps the watch list HWD-NR-0801, reviewed twice a year, and its procurement function cites no entry in a purchase case below limited product or without an E1 or E2 result. If a hospital-imaging supplier (W5 Perceive at the edge) sold a device built on an in-memory part, the promotion rule would require an E1 or E2 result at the device boundary and the supplier's source terms. Quantum hardware evaluation for the Analytics and Optimisation Unit belongs with the national or EuroHPC allocation it already uses.

Hansa Mutual's watch list HWD-HM-0801 is owned by group procurement with the third-party risk manager. A research request for photonic or quantum hardware as a remote service passes through the DORA third-party risk process (its profile reads Article 2(1)(n) as bringing it in scope) and, where the compute sits outside the Union or serves entities there, through the export-control review of its profile, for which *AI Export Control* (Chapter 8) is the reference.

## Summary

This chapter concerned **L1 Silicon**, **L2 Memory** and **L3 Interconnect**. The approaches beyond digital silicon differ in what they target: in-memory designs take L2 Memory as the binding constraint, co-packaged optics L3 Interconnect, and the arithmetic-level approaches change L1 Silicon. Three groups are stated as shipped, all on vendor statements: digital in-memory inference chips (d-Matrix), co-packaged-optics switches and neuromorphic microcontrollers. Mythic (an evaluation kit) and Q.ANT (a proof of concept and a pilot, despite an "Available now" tag) are not counted, and availability to a European buyer was not verified for any approach. No source read gives an E1 measurement of energy or cost per token. The worked example showed why a chip-level TOPS/W cannot enter a decode ledger, and Table 8.4 states, as assumptions, what each approach would need to matter before 2030.

For T1, fit beats rank, the result is open: no independent benchmark of fit was found for any approach, so the evidence cannot test the thesis. For T5, dependency is an architectural risk, the result is open (not tested). T2, the token ledger as the unit, is partly supported: the incomparability of the figures and the worked example show that peak and ratio figures cannot enter a ledger, though no ledger result was tested. The disconfirming observation of Chapter 1, a measurable effect of supply, controls or lock-in on delivery time or cost, is not held here. NVIDIA is the one vendor documenting volume, d-Matrix states it, Broadcom is reported shipping by trade press, and Lightmatter's and Marvell's products are roadmaps for 2027 and later. Concentration among stated volumes is the premise of T5, not evidence for it. A second co-packaged-optics source lowers dependency only if it works with the platform's GPUs, network cards and software, which the sources read do not address.

In my judgement, the proportionate response is a short watch list with evidence triggers rather than purchases. The thresholds of Table 8.4 are mine, not drawn from any source: a factor of two so that an uncertain boundary cannot erase a gain, and 2028-12-31 so that a procurement and deployment cycle fits before 2030. Chapter 9 turns to memory, the layer that in-memory designs target, and to the capacity and bandwidth that every architecture in Part II has to supply.

## Sources

1. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
2. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
3. **Ambrogio, S., Narayanan, P., Okazaki, A. et al. (2023).** *An analog-AI chip for energy-efficient speech recognition and transcription.* Nature 620, 768-775. ([801, Ambrogio et al., 2023](29_references.md#source-801))
4. **Modha, D. S., Akopyan, F., Andreopoulos, A. et al. (2023).** *Neural inference at the frontier of energy, space, and time.* Science 382(6668), 329-335 (DOI 10.1126/science.adh1174). ([802, Modha et al., 2023](29_references.md#source-802))
5. **Murphy, M. (2023).** *A new chip architecture points to faster, more energy-efficient AI.* IBM Research blog, 19 October 2023. ([803, Murphy, 2023](29_references.md#source-803))
6. **American Association for the Advancement of Science (AAAS) (2023).** *Introducing NorthPole: a brain-inspired chip design that enables low-power AI inference.* EurekAlert!, 19 October 2023. ([804, American Association for the Advancement of Science (AAAS), 2023](29_references.md#source-804))
7. **Intel Corporation (2024).** *Intel Builds World's Largest Neuromorphic System to Enable More Sustainable AI.* Intel Newsroom, 17 April 2024. ([805, Intel Corporation, 2024](29_references.md#source-805))
8. **Sandia National Laboratories (2024).** *1.15 billion artificial neurons arrive at Sandia.* Sandia Lab News, 18 April 2024. ([806, Sandia National Laboratories, 2024](29_references.md#source-806))
9. **Gonzalez, H. A., Huang, J., Kelber, F. et al. (2024).** *SpiNNaker2: A Large-Scale Neuromorphic System for Event-Based and Asynchronous Machine Learning.* arXiv:2401.04491 (preprint). ([807, Gonzalez et al., 2024](29_references.md#source-807))
10. **Sparxity (2026).** *Sparxity home page* (the address spinncloud.com redirects to it). Sparxity. ([808, Sparxity, 2026](29_references.md#source-808))
11. **BrainChip Holdings (2025).** *BrainChip Launches Akida Cloud for Instant Access to Latest Akida Neuromorphic Technology.* Silicon UK (press release), 5 August 2025. ([809, BrainChip Holdings, 2025](29_references.md#source-809))
12. **BrainChip Holdings (2026).** *Akida generations (web page).* BrainChip. ([810, BrainChip Holdings, 2026](29_references.md#source-810))
13. **Innatera (2025).** *Innatera unveils Pulsar: The world's first mass-market neuromorphic microcontroller for the sensor edge.* EE Journal (press release), 21 May 2025. ([811, Innatera, 2025](29_references.md#source-811))
14. **Innatera Nanosystems BV (2026).** *Innatera home page.* Innatera. ([812, Innatera Nanosystems BV, 2026](29_references.md#source-812))
15. **Richter, O., Xing, Y., De Marchi, M. et al. (2023).** *Speck: A Smart event-based Vision Sensor with a low latency 327K Neuron Convolutional Neuronal Network Processing Pipeline.* arXiv:2304.06793; IEEE ASYNC 2023. ([813, Richter et al., 2023](29_references.md#source-813))
16. **Mythic (2026).** *Mythic home page.* Mythic. ([814, Mythic, 2026](29_references.md#source-814))
17. **Moore, S. K. (2025).** *EnCharge's Analog AI Chip Promises Low-Power and Precision.* IEEE Spectrum, 2 June 2025. ([815, Moore, 2025](29_references.md#source-815))
18. **Eleftheriou, E. (2023).** *The Metis AI Platform A technical Deepdive.* Axelera AI blog, 10 December 2023. ([816, Eleftheriou, 2023](29_references.md#source-816))
19. **d-Matrix (2026).** *d-Matrix Corsair AI Inference Platform Enters Full Production to Meet Customer Demand.* d-Matrix press release, 9 June 2026. ([817, d-Matrix, 2026](29_references.md#source-817))
20. **SK hynix (2022).** *SK hynix Develops PIM, Next-Generation AI Accelerator.* SK hynix Newsroom, 16 February 2022. ([818, SK hynix, 2022](29_references.md#source-818))
21. **SK hynix (2023).** *SK hynix Debuts Prototype of First GDDR6-AiM Accelerator Card 'AiMX' for Generative AI.* SK hynix Newsroom, 18 September 2023. ([819, SK hynix, 2023](29_references.md#source-819))
22. **Sebastian, A., Le Gallo, M., Khaddam-Aljameh, R. and Eleftheriou, E. (2020).** *Memory devices and applications for in-memory computing.* Nature Nanotechnology (review); open-access copy on Zenodo. ([820, Sebastian et al., 2020](29_references.md#source-820))
23. **Schuman, C. D., Kulkarni, S. R., Parsa, M., Mitchell, J. P., Date, P. and Kay, B. (2022).** *Opportunities for neuromorphic computing algorithms and applications.* Nature Computational Science 2(1), 10-19 (DOE OSTI record 1881146). ([821, Schuman et al., 2022](29_references.md#source-821))
24. **Haensch, W., Raghunathan, A., Roy, K., Chakrabarti, B., Phatak, C. M., Wang, C. and Guha, S. (2022).** *A Co-design view of Compute in-Memory with Non-Volatile Elements for Neural Networks.* arXiv:2206.08735 (preprint; later published in Advanced Materials 2023). ([822, Haensch et al., 2022](29_references.md#source-822))
25. **MLCommons (2026).** *MLPerf Tiny benchmark (web page).* MLCommons. ([823, MLCommons, 2026](29_references.md#source-823))
26. **EBRAINS (2026).** *Neuromorphic Computing (web page; title as listed by search).* EBRAINS. ([824, EBRAINS, 2026](29_references.md#source-824))
27. **FAMES Pilot Line (via EE Journal) (2026).** *FAMES Announces 2026 Open-Access Call for Chip Industry Stakeholders.* EE Journal (press release), 9 March 2026. ([825, FAMES Pilot Line (via EE Journal), 2026](29_references.md#source-825))
28. **Bartlett, J., Serrino, N., Asgar, Z. et al. (2026).** *Low-Latency Inference with Speculative Decoding on d-Matrix Corsair and GPU.* Gimlet Labs blog, 11 March 2026. ([826, Bartlett et al., 2026](29_references.md#source-826))
29. **Ahmed, S.R., Baghdadi, R., Bernadskiy, M. et al. (2025).** *Universal photonic artificial intelligence acceleration.* Nature, 640, pp. 368-374. ([830, Ahmed et al., 2025](29_references.md#source-830))
30. **Nechipurenko, D., Gautam, A. and Shcherbakov, M.R. (2026).** *Photonic accelerators for AI across cloud and edge platforms.* Nature Photonics, 20(10), pp. 1131-1138, doi:10.1038/s41566-026-01987-z. ([831, Nechipurenko et al., 2026](29_references.md#source-831))
31. **Chen, Y., Nazhamaiti, M., Xu, H. et al. (2023).** *All-analog photoelectronic chip for high-speed vision tasks.* Nature, 623, pp. 48-57. ([832, Chen et al., 2023](29_references.md#source-832))
32. **Q.ANT GmbH (2026).** *Q.ANT: Photonic computing for energy-efficient AI and HPC.* Q.ANT GmbH (product page). ([833, Q.ANT GmbH, 2026](29_references.md#source-833))
33. **Leibniz-Rechenzentrum (LRZ) (2026).** *LRZ Puts Photonic Computers to Real World Test.* Leibniz Supercomputing Centre, news, 21 April 2026. ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834))
34. **Q.ANT GmbH (2026).** *Q.ANT Unveils NPU Gen 2+: Photonic Fourier Transforms Power Large Language Model.* Q.ANT GmbH, press release, 17 November 2026. ([835, Q.ANT GmbH, 2026](29_references.md#source-835))
35. **Q.ANT GmbH (2026).** *Q.ANT and IONOS Launch Photonic Computing Pilot.* Q.ANT GmbH, press release, 9 November 2026. ([836, Q.ANT GmbH, 2026](29_references.md#source-836))
36. **NVIDIA (2025).** *NVIDIA Announces Spectrum-X Photonics, Co-Packaged Optics Networking Switches to Scale AI Factories to Millions of GPUs.* NVIDIA Newsroom, 18 March 2025. ([837, NVIDIA, 2025](29_references.md#source-837))
37. **Sparks, B. (2026).** *Lambda Boosts AI Factory Resiliency and Efficiency With NVIDIA Photonics.* NVIDIA Blog, 16 November 2026. ([838, Sparks, 2026](29_references.md#source-838))
38. **NVIDIA (2026).** *NVIDIA Vera Rubin Driving Performance Per Watt, Lower Token Costs for Partners Worldwide.* NVIDIA Blog, page dated 21 July 2026. ([839, NVIDIA, 2026](29_references.md#source-839))
39. **Kumar, R. (2025).** *Broadcom Tomahawk 6 - Davisson 102.4T Switch with Co-Packaged Optics Shipping.* ServeTheHome, 12 October 2025. ([841, Kumar, 2025](29_references.md#source-841))
40. **Marvell Technology (2026).** *Marvell Completes Acquisition of Celestial AI.* Marvell Technology, Inc. (publisher), press release, 2 February 2026. ([842, Marvell Technology, 2026](29_references.md#source-842))
41. **Mann, T. (2026).** *Nvidia-backed photonics startup Ayar Labs fills its wallet to mass-produce CPO chiplets.* The Register, 3 March 2026. ([843, Mann, 2026](29_references.md#source-843))
42. **Lightmatter (2026).** *Lightmatter llms.txt (site summary, last updated 2026-4-24).* Lightmatter, Inc. (publisher). ([844, Lightmatter, 2026](29_references.md#source-844))
43. **Snowcap Compute (2025).** *Snowcap Compute Launches with $23 Million Led by Playground Global to Power the Next Era of AI and Quantum Compute.* Business Wire press release, 23 June 2025, as reposted by Silicon UK. ([845, Snowcap Compute, 2025](29_references.md#source-845))
44. **Hulick, K. (2025).** *This experimental computer chip reuses energy.* Science News, 23 September 2025. ([846, Hulick, 2025](29_references.md#source-846))
45. **Google Quantum AI and Collaborators (2025).** *Quantum error correction below the surface code threshold.* Nature, 638, pp. 920-926. ([847, Google Quantum AI and Collaborators, 2025](29_references.md#source-847))
46. **Mi, X. & Kechedzhi, K. (2025).** *A verifiable quantum advantage.* Google Research blog, 22 October 2025. ([848, Mi & Kechedzhi, 2025](29_references.md#source-848))
47. **Aaronson, S. (2015).** *Read the fine print.* Nature Physics, 11, pp. 291-293. ([849, Aaronson, 2015](29_references.md#source-849))
48. **Tang, E. (2019).** *A quantum-inspired classical algorithm for recommendation systems.* arXiv:1807.04271 (v3). ([850, Tang, 2019](29_references.md#source-850))
49. **Chia, N.-H., Gilyén, A., Li, T., Lin, H.-H., Tang, E. and Wang, C. (2022).** *Sampling-based sublinear low-rank matrix arithmetic framework for dequantizing quantum machine learning.* Journal of the ACM, 69; arXiv:1910.06151 (v4). ([851, Chia et al., 2022](29_references.md#source-851))
50. **Dalzell, A.M., McArdle, S., Berta, M. et al. (2025).** *Quantum algorithms: A survey of applications and end-to-end complexities.* arXiv:2310.03011 (v2). ([852, Dalzell et al., 2025](29_references.md#source-852))
51. **Kshetrimayum, A., Jahromi, S.S., Singh, S. and Orús, R. (2026).** *Quantum Advantage: a Tensor Network Perspective.* arXiv:2603.18825 (v2). ([853, Kshetrimayum et al., 2026](29_references.md#source-853))
52. **Bluvstein, D., Geim, A.A., Li, S.H. et al. (2026).** *A fault-tolerant neutral-atom architecture for universal quantum computation.* Nature, 649, pp. 39-46. ([854, Bluvstein et al., 2026](29_references.md#source-854))
53. **Ransford, A., Allman, M.S., Arkinstall, J. et al. (2025).** *Helios: A 98-qubit trapped-ion quantum computer.* arXiv:2511.05465. ([855, Ransford et al., 2025](29_references.md#source-855))
54. **Dasu, S., DeCross, M., Guo, A.Y. et al. (2026).** *Computing with many encoded logical qubits beyond break-even.* arXiv:2602.22211. ([856, Dasu et al., 2026](29_references.md#source-856))
55. **IBM (2025).** *IBM Sets the Course to Build World's First Large-Scale, Fault-Tolerant Quantum Computer at New IBM Quantum Data Center.* IBM Newsroom, press release, 10 June 2025. ([857, IBM, 2025](29_references.md#source-857))
56. **EuroHPC Joint Undertaking (2026).** *Inauguration of Euro-Q-Exa: Expanding the European Quantum Computing Infrastructure.* EuroHPC JU, press release, 12 February 2026. ([858, EuroHPC JU, 2026](29_references.md#source-858))
57. **EuroHPC Joint Undertaking (2026).** *Inauguration of SOL, a New Quantum Computer Together with LISA: the Upgrade of the Leonardo Supercomputer.* EuroHPC JU, press release, 11 June 2026. ([859, EuroHPC JU, 2026](29_references.md#source-859))
58. **European Commission (2025).** *The EU's plan to become a global leader in quantum by 2030.* European Commission, news article, 2 July 2025. ([860, European Commission, 2025](29_references.md#source-860))
59. **European Commission (2026).** *Proposal for a Quantum Act, COM(2026) 965.* European Commission, Shaping Europe's digital future, 25 November 2026. ([861, European Commission, 2026](29_references.md#source-861))
60. **Regeringen (Utbildningsdepartementet) (2026).** *Regeringen presenterar en strategi för kvantteknik.* Regeringskansliet, pressmeddelande, 18 augusti 2026. ([862, Regeringen (Utbildningsdepartementet), 2026](29_references.md#source-862))
61. **Chalmers University of Technology (2025).** *Research in quantum computing and simulation (Wallenberg Centre for Quantum Technology).* Chalmers University of Technology (web page, published 17 March 2023, updated 19 November 2025). ([863, Chalmers University of Technology, 2025](29_references.md#source-863))
62. **European Commission (CORDIS) (2025).** *Advanced Photonic Integrated Circuits Pilot Line for Europe (PIXEurope), grant agreement 101213727.* CORDIS, European Commission. ([864, European Commission, 2025](29_references.md#source-864))
63. **Google Quantum AI and Collaborators (2025).** *Observation of constructive interference at the edge of quantum ergodicity.* Nature, 646, pp. 825-830 (published 22 October 2025). ([865, Google Quantum AI and Collaborators, 2025](29_references.md#source-865))
64. **Saleh, E., Weidendorfer, J., Moradpour, S., Coleridge, D. and Lohrmann, C. (2026).** *A System-Level Evaluation of Q.ANT Native Processing Units in an HPC Environment.* Zenodo, report (version 1.0), 11 November 2026, DOI 10.5281/zenodo.24112408. ([866, Saleh et al., 2026](29_references.md#source-866))
