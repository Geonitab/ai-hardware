# Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum {#beyond-digital-silicon}

Chapters 4 to 7 described the architectures that a European buyer can order and operate today. This chapter asks what lies beyond them and answers by separating what exists as a product, as a demonstrator and as research. It concerns **L1 Silicon**, because analogue, photonic, neuromorphic, superconducting and quantum designs all change how arithmetic is done; **L2 Memory**, because in-memory designs move the arithmetic to where the weights are stored; and **L3 Interconnect**, because co-packaged optics is the one photonic technology that has reached volume on its vendor's statements. Each approach is a bet on a different binding constraint (Chapter 2). Each is judged here against the token ledger and the evidence grades **E1** to **E5**. The chapter tests T1 (fit beats rank), because the question is which class of work, if any, each approach fits; T3 (buildings are slower than chips), because the dated roadmaps can be set against the time a facility takes; and T5 (dependency is an architectural risk), because a second source decides whether adopting one of these is a dependency. All statuses are as of 2026-12-04.

*Research question: Which approaches beyond digital silicon can a European buyer order today, for which work and on what evidence, and what would have to be true for the others to matter before 2030?*

*Answer in brief: Three groups of products are offered on vendor statements: digital in-memory inference chips, co-packaged optics in network switches, and neuromorphic microcontrollers for sensors. Analogue, photonic and most neuromorphic compute are demonstrators or limited products whose efficiency figures come from small or non-transformer networks at the chip boundary. Quantum computing is demonstrated as physics and error correction, not as a way to produce tokens. No source read for this chapter gives an independent measurement (E1) of energy or cost per token for any of them.*

![Approaches beyond digital silicon by the layer they target and their readiness on 2026-12-04](images/diagram_08_beyond_silicon.png)

*Figure 8.1: The approaches of this chapter by the layer each targets, shaded by readiness (graphite: offered on vendor statements; copper: demonstrator or limited product; tint: research). Status as of 2026-12-04; Table 8.1 and Table 8.2 give dates, figures and grades.*

## Six propositions

The chapter argues six propositions. Each is a statement about what the evidence read for this chapter shows, and each is supported in the section named.

1. **Each approach targets one layer, and the layer fixes what a buyer must test.** In-memory designs, analogue and digital, and processing in DRAM target L2 Memory; co-packaged optics targets L3 Interconnect; photonic, neuromorphic, superconducting and reversible designs target arithmetic at L1 Silicon; and quantum computing targets none of the three for AI in the sources read (sections on each approach).
2. **The record is thinner than the claims.** The best-graded figures are E2 papers written by the developers; the sources read hold no independent measurement (E1) of energy or cost per token for any approach (Tables 8.1 and 8.2).
3. **Chip-level efficiency figures from analogue and neuromorphic work do not transfer to a W3 Decode ledger.** They are taken at the chip boundary, on small or non-transformer networks, with designs that hold weights fixed and digitise attention (worked example).
4. **Digital in-memory designs avoid analogue noise and keep the capacity question.** The capacity of a model still has to be held somewhere, and the offered designs add a second memory or more chips for it (section on memory-centric compute).
5. **Photonic interconnect has reached early volume on vendor statements; photonic compute has not.** An independent 2026 review finds general-purpose photonic accelerators behind digital electronics (section on photonics).
6. **Quantum computing's demonstrated results lie outside token production, and the sources give specific reasons, not only a matter of scale.** Loading classical data, reading results out and classical rivals that match the claimed speedups are named (section on quantum computing).

## Reading the figures: peak, sustained and the boundary

The token ledger of Chapter 2 asks for tokens per second per user, per accelerator and per rack, joules per token at the wall and at the meter, and euro per million tokens, each at a stated model, precision, context length and latency target. The sources of this chapter rarely give any of these. They give operations per second per watt (TOPS/W), a ratio against an unnamed or older baseline, or a latency on one set-up. Four differences make the figures incomparable with each other and with the ledger.

The boundary differs. IBM's 12.4 TOPS/W is "chip-sustained" ([801, Ambrogio et al., 2023](29_references.md#source-801)). Mythic's "100x vs. GPU" is "at system level" ([814, Mythic, 2026](29_references.md#source-814)). The photonic review compares whole-system metrics ([831, Nechipurenko et al., 2026](29_references.md#source-831)). Intel gives 2,600 W for Hala Point as a maximum, not a typical draw ([805, Intel Corporation, 2024](29_references.md#source-805)). The precision differs: IBM's inputs are 8-bit unsigned integers, and Intel's 15 TOPS/W is for 8-bit operations. The baseline differs: NorthPole is compared with GPUs on a 12 nm process and CPUs on 14 nm ([803, Murphy, 2023](29_references.md#source-803)), not with a current part, and several vendor pages name no baseline at all. The network differs: keyword spotting, speech transcription, ResNet-50 and a multi-layer perceptron appear, none of them a transformer decoder at long context.

Peak and sustained are therefore kept apart. Axelera's 214 TOPS for a four-core Metis chip is a peak figure from the company's chief technology officer ([816, Eleftheriou, 2023](29_references.md#source-816)); a peak is a specification (E3), not a result. Where a source gives a sustained figure it says so, and the chapter repeats the qualifier. Every ratio from a vendor is written "vendor-reported" and carries E4. A ratio such as 25x, 100x or 500x says nothing about joules per token until the baseline, the model and the boundary are known.

## The record: what exists, by approach

Tables 8.1 and 8.2 give, per approach, an example, the date from which it is available (not announced), a readiness class, the figure with its boundary, the evidence grade, the source and the limitation. Readiness uses four classes: research (a laboratory result), demonstrator (a system shown but not offered), limited product (offered to a few customers, as a pilot or as a proof of concept) and product (sold, with a documented deployment). The class is the book's classification from the sources cited; no source states it. "Vendor-stated" means the only evidence for the class is the vendor's own statement.

**Table 8.1: Memory-centric and neuromorphic approaches, as of 2026-12-04.**

| Approach | Example | Available (basis) | Readiness | Figure (boundary) | Grade | Source | Limitation |
|---|---|---|---|---|---|---|---|
| Analogue in-memory, phase-change devices | IBM analogue-AI chip, 35 million devices on 34 tiles | Paper 2023; not offered | Demonstrator | Up to 12.4 TOPS/W chip-sustained, 8-bit unsigned integer inputs | E2 | ([801, Ambrogio et al., 2023](29_references.md#source-801)) | Developer-authored; software-equivalent accuracy only on a small keyword-spotting network; no independent replication |
| Analogue in-memory, product claim | Mythic | Vendor page of 2026-12-04 says "available today"; a 2027 processor is listed | Limited product (vendor-stated, unverified) | "100x vs. GPU" performance per watt at system level | E4 | ([814, Mythic, 2026](29_references.md#source-814)) | No benchmark, model, precision or GPU named; shipments not verified |
| Analogue in-memory, switched capacitors | EnCharge EN100 | Early-access developers at 2025-06-02 | Demonstrator | 200 trillion operations per second at 8.25 W (press report of a specification) | E5 | ([815, Moore, 2025](29_references.md#source-815)) | Peak; precision not captured; no independent measurement; later availability not verified |
| Digital in-memory, SRAM | Axelera Metis, four cores, 12 nm | Described 2023-12-10; shipment date not verified | Limited product (vendor-stated) | 214 TOPS peak; 6.65 TOPS/mm2 | E3 | ([816, Eleftheriou, 2023](29_references.md#source-816)) | Peak, not sustained; precision and workload not captured |
| Digital in-memory chiplets with LPDDR5 | d-Matrix Corsair | Vendor states full production on 2026-06-09, volume shipping to priority customers from summer 2026 | Product (vendor-stated) | One test: response time 24 s to under 2 s in a GPU plus Corsair cluster, speculative decoding, tested by Gimlet Labs | E4 | ([817, d-Matrix, 2026](29_references.md#source-817)) | One latency, one set-up; no energy figure; no named customers; no independent confirmation |
| Processing in DRAM | SK hynix GDDR6-AiM; AiMX card | Sample announced 2022-02-16; prototype card shown September 2023 | Demonstrator | 16 times faster on certain computation, 80% less power; AiMX over 10 times faster than GPU systems at one-fifth the power | E4 | ([818, SK hynix, 2022](29_references.md#source-818)), ([819, SK hynix, 2023](29_references.md#source-819)) | "Certain" computations; baseline, batch size and boundary not stated; a 13-billion-parameter demonstration |
| Digital inference chip, brain-inspired | IBM NorthPole, 12 nm | Paper 2023; no product found | Demonstrator | 25 times more energy efficient in frames per joule than comparable 12 nm GPUs and 14 nm CPUs on ResNet-50 | E4 | ([802, Modha et al., 2023](29_references.md#source-802)), ([803, Murphy, 2023](29_references.md#source-803)) | Older-node comparators; one vision benchmark; IBM says it cannot run GPT-4 |
| Neuromorphic research system | Intel Hala Point, 140,544 cores | Delivered to Sandia in April 2024 | Demonstrator ("research prototype" per Intel) | 1.15 billion neurons, 128 billion synapses, at most 2,600 W; over 15 TOPS/W in early results | E3 (specification); E4 (efficiency) | ([805, Intel Corporation, 2024](29_references.md#source-805)), ([806, Sandia National Laboratories, 2024](29_references.md#source-806)) | Maximum power, not typical; efficiency from a footnoted configuration that is not a transformer |
| Digital neuromorphic | SpiNNaker2 (TU Dresden design); spinncloud.com redirects to sparxity.ai on 2026-12-04 | Preprint 2024-01 | Demonstrator (commercial status not verified) | No core count, node or energy figure in the abstract | E3 | ([807, Gonzalez et al., 2024](29_references.md#source-807)), ([808, Sparxity (formerly SpiNNcloud Systems; spinncloud.com redirects to this address), 2026](29_references.md#source-808)) | Preprint by the design team; the rebrand and the product status are not verified |
| Edge neuromorphic | BrainChip Akida 2 | Cloud access announced 2025-08-05 | Limited product | 4 times performance and efficiency gain over Akida 1 | E4 | ([809, BrainChip Holdings, 2025](29_references.md#source-809)), ([810, BrainChip Holdings, 2026](29_references.md#source-810)) | Baseline, workload and boundary not given; cloud access is not a verified silicon shipment |
| Edge neuromorphic microcontroller | Innatera Pulsar (Rijswijk, the Netherlands) | "Available now" at 2025-05-21 | Product (vendor-stated) | Up to 100 times lower latency and 500 times lower energy than conventional AI processors | E4 | ([811, Innatera, 2025](29_references.md#source-811)), ([812, Innatera Nanosystems BV, 2026](29_references.md#source-812)) | "Up to"; baseline, task and boundary unspecified |

**Table 8.2: Photonic, superconducting, reversible and quantum approaches, as of 2026-12-04.**

| Approach | Example | Available (basis) | Readiness | Figure (boundary) | Grade | Source | Limitation |
|---|---|---|---|---|---|---|---|
| Photonic compute, general | Lightmatter processor | Paper 2025-04-09; no offer found | Demonstrator | ResNet, BERT and an Atari agent run with "near-electronic precision for many workloads" | E2 | ([830, Ahmed et al., 2025](29_references.md#source-830)) | Vendor staff; abstract only read; throughput, power and accuracy loss not seen |
| Photonic compute, fixed task | ACCEL (Tsinghua), analogue photoelectronic chip | Paper 2023-10-25 | Research | 74.8 peta-operations per second per watt systemic, 4.6 peta-operations per second | E2 | ([832, Chen et al., 2023](29_references.md#source-832)) | Authors' figures for fixed vision tasks; not a general matrix engine; no language model |
| Photonic co-processor | Q.ANT NPU Gen 2 (8 optical cores); Gen 2+ (16 cores) | Gen 2 "available now" on the vendor page of 2026-12-04; Gen 2+ proof of concept; IONOS pilot from 2026-11-09 | Limited product | 500 million operations per second per channel (about 100 million in the first generation), as reported by LRZ | E5 | ([833, Q.ANT GmbH, 2026](29_references.md#source-833)), ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)), ([836, Q.ANT GmbH, 2026](29_references.md#source-836)) | Per channel, not a system; no like-for-like GPU comparison; the LRZ test report was not located |
| Photonic interconnect, co-packaged optics switches | NVIDIA Quantum-X Photonics and Spectrum-X Photonics | Announced 2025-03-18; "volume manufacturing" stated 2026-07-21; deployment reported 2026-11-16 | Product (early volume, vendor-stated) | 5 times lower power and 10 times higher mean time between incidents than pluggable transceivers (2026-07-21) | E4 | ([837, NVIDIA, 2025](29_references.md#source-837)), ([838, Sparks, 2026](29_references.md#source-838)), ([839, NVIDIA, 2026](29_references.md#source-839)) | Figures moved between statements; baseline is pluggable optics; boundary not stated; no independent measurement |
| Photonic interconnect, co-packaged optics Ethernet | Broadcom Tomahawk 6 Davisson | Trade press of 2025-10-12 reports shipping | Product (shipping unconfirmed) | "On the order of 70%" lower power than front-panel pluggable optics | E5 | ([841, Kumar, 2025](29_references.md#source-841)) | Secondary source; Broadcom's own page not opened; boundary of the 70% not given |
| Optical I/O and fabrics | Lightmatter Passage; Ayar Labs; Celestial AI (Marvell) | Lightmatter roadmap: near-packaged optics 2026, co-packaged 2027; Marvell acquisition completed 2026-02-02 | Limited product to demonstrator | Roadmap and funding only; Ayar Labs reported raising USD 500 million (2026-03-03) | E3 to E5 | ([842, Marvell Technology & Inc, 2026](29_references.md#source-842)), ([843, Mann, 2026](29_references.md#source-843)), ([844, Lightmatter & Inc, 2026](29_references.md#source-844)) | No shipment figures; roadmaps are not deliveries |
| Superconducting logic | Snowcap Compute | Launched 2025-06-23 with USD 23 million seed funding | Research | No energy or throughput figure in the release | E4 | ([845, Snowcap Compute, 2025](29_references.md#source-845)) | "Commercially viable" is the company's description; no primary 2026 update found |
| Reversible, adiabatic logic | Vaire Ice River test chip | Tested August 2025 | Research | Around 30 percent less energy than a regular chip doing the same computation | E5 | ([846, Hulick, 2025](29_references.md#source-846)) | Press report of a company test; benchmark and boundary not stated |
| Quantum error correction | Google Willow | Paper online 2024-12-09 | Research | Logical error suppressed by 2.14 (plus or minus 0.02) per two steps of code distance; distance-7 memory | E2 | ([847, Google Quantum AI and Collaborators, 2025](29_references.md#source-847)) | Vendor-authored; a memory, not a computation |
| Quantum advantage claim | Google Quantum Echoes | Blog 2025-10-22 | Research | About 2 hours on Willow against an estimated 13,000 times longer on a classical supercomputer | E4 | ([848, Mi & X. and Kechedzhi, 2025](29_references.md#source-848)) | A physics observable; the classical time is an estimate; for other advantage claims, classical simulations were demonstrated or attempted (see text) |
| Quantum roadmap | IBM Starling | Press release 2025-06-10; delivery stated "by 2029" | Research (roadmap) | 200 logical qubits, 100 million quantum operations | E3 | ([857, IBM, 2025](29_references.md#source-857)) | A vendor roadmap, not a result |
| Quantum as HPC accelerator | EuroHPC Euro-Q-Exa (LRZ) and SOL (Bologna) | Inaugurated 2026-02-12 and 2026-06-11 | Limited product (research access) | 54 physical qubits (150 planned by end 2026); at least 140 qubits in analogue mode | E2 | ([858, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-858)), ([859, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-859)) | For science users; the 150-qubit upgrade and SOL user access not verified |

The ledger holds no record of approaches that were tried and withdrawn, so the tables show survivors and the base rate of success is unknown. That selection effect limits every sentence below that starts from what exists.

## Memory-centric compute: analogue, digital and in the DRAM

**Analogue in-memory computing** stores a weight matrix in a crossbar of memory devices and performs the matrix-vector multiplication as a physical process in place ([822, Haensch et al., 2022](29_references.md#source-822)), so the weights do not travel to the arithmetic ([820, Sebastian et al., 2020](29_references.md#source-820)). The most fully documented chip is IBM's. Its authors report up to 12.4 TOPS/W chip-sustained, software-equivalent accuracy on a small keyword-spotting network and near-equivalent accuracy on the larger MLPerf speech-transcription model, which needed more than 45 million weights on more than 140 million devices across five chips, about three devices per weight ([801, Ambrogio et al., 2023](29_references.md#source-801)). The same paper states three limits. Analogue AI "has yet to demonstrate" software-equivalent accuracy on models that need many tiles. Given finite endurance and slow, power-hungry programming of the devices, such systems must be fully weight-stationary, meaning the weights are written once and not changed. And "digitization becomes a necessity for transformer attention". The chapter's reading of the second limit is that the keys and values of attention, which are new for every request, cannot live in such devices. That reading is the book's inference, not a statement of the paper.

Commercial analogue offers are less documented than the paper. Mythic states that its product is "operational, proven, and available today" and lists a 2027 processor, but the page gives no benchmark ([814, Mythic, 2026](29_references.md#source-814)). A trade-press account of EnCharge's switched-capacitor design names the signal-to-noise ratio as the problem of analogue computing and reports products with early-access developers on 2 June 2025 ([815, Moore, 2025](29_references.md#source-815)).

**Digital in-memory computing** keeps the idea and drops the noise. Axelera describes its Metis chip as digital in-memory computing in SRAM and calls it immune to noise ([816, Eleftheriou, 2023](29_references.md#source-816)); the second claim is a vendor's characterisation of competing approaches. What digital designs do not remove is the capacity question. d-Matrix describes Corsair as an SRAM-based in-memory compute chiplet architecture combined with LPDDR5, on organic substrates rather than HBM with CoWoS packaging ([817, d-Matrix, 2026](29_references.md#source-817)): the memory that computes is small, and a second memory holds the rest. IBM's NorthPole, a digital chip, tells the same story from the other side: networks larger than its on-chip memory need several chips, and IBM's spokesperson says it cannot run GPT-4 ([803, Murphy, 2023](29_references.md#source-803)). Chapter 6 treats SRAM-centric and dataflow designs in full; Chapter 9 treats the memory wall they are built against. The one result d-Matrix publishes for Corsair is a latency, from 24 seconds to under two in one speculative-decoding set-up, and it carries no energy figure.

**Processing in DRAM** puts arithmetic in the memory die. SK hynix announced a GDDR6-AiM sample on 2022-02-16 and showed an AiMX card prototype in September 2023, running a 13-billion-parameter model ([818, SK hynix, 2022](29_references.md#source-818)), ([819, SK hynix, 2023](29_references.md#source-819)). Its ratios apply to "certain" computations. No shipment date appears in the sources read. Samsung's HBM-PIM is not used here because its primary sources could not be opened.

In the sources read, no independent benchmark of any product in this section was found. The MLCommons MLPerf Tiny page names no analogue, in-memory or neuromorphic entry, although its results sheet was not read ([823, MLCommons, 2026](29_references.md#source-823)).

## Neuromorphic computing

Neuromorphic hardware, in the sense of the sources, covers chips modelled on neural circuits, from event-driven microcontrollers for sensors to research systems with billions of simulated neurons. A review in *Nature Computational Science* notes that much of the work has focused on hardware development, with algorithms and applications behind ([821, Schuman et al., 2022](29_references.md#source-821)).

At the large end, Intel's Hala Point holds 1.15 billion neurons and 128 billion synapses in 140,544 cores at no more than 2,600 W, with an efficiency above 15 TOPS/W in early results ([805, Intel Corporation, 2024](29_references.md#source-805)). Intel calls it a research prototype. Sandia, its recipient, states the aim as tools for brain-based computing at large scale and says its researchers do not seek "global replacements of all traditional processing" ([806, Sandia National Laboratories, 2024](29_references.md#source-806)). Intel also states that Loihi-based systems can use 100 times less energy at up to 50 times the speed of conventional architectures on certain tasks; the statement concerns Loihi-based systems in general, not Hala Point.

IBM's NorthPole is a digital, inference-only chip made on a 12 nm process ([803, Murphy, 2023](29_references.md#source-803)). The release for its *Science* paper states that, being digital, it is not subject to the device noise, biases and drifts that afflict analogue systems and reports a 22 times lower latency metric than comparable technology ([804, American Association for the Advancement of Science (AAAS), 2023](29_references.md#source-804)). The abstract says NorthPole "outperforms all prevalent architectures, even those that use more-advanced technology processes" ([802, Modha et al., 2023](29_references.md#source-802)); the tests were ResNet-50 and Yolo-v4, and the authors are IBM staff.

At the small end, three vendors offer or describe parts for always-on sensing: BrainChip's Akida 2 through a cloud service from 2025-08-05, Innatera's Pulsar microcontroller from 2025-05-21 and, from SynSense, an event-based vision sensor with a 327,000-neuron convolutional pipeline described in a 2023 paper ([813, Richter et al., 2023](29_references.md#source-813)). All efficiency ratios are vendor-reported (E4), with baselines unspecified. The sources show no spiking network matching a transformer language model. That is an absence of evidence in the sources opened, not a finding that it is impossible. BrainChip itself positions its state-space networks, not spiking transformers, as the edge alternative to transformers ([810, BrainChip Holdings, 2026](29_references.md#source-810)).

## Photonics: interconnect and compute

**Photonic interconnect** replaces electrical signalling between chips and switches with light, and co-packaged optics places the optical engine beside the switch silicon. It is the approach nearest to production, and it concerns L3 Interconnect, which Chapter 11 develops. NVIDIA announced on 2025-03-18 that its Quantum-X Photonics InfiniBand switches would arrive later in 2025 and Spectrum-X Photonics Ethernet switches in 2026, with 3.5 times better power efficiency than traditional methods ([837, NVIDIA, 2025](29_references.md#source-837)). On 2026-07-21 it stated that its co-packaged-optics scale-out switch was in volume manufacturing with 5 times lower power and 10 times higher mean time between incidents than pluggable transceivers ([839, NVIDIA, 2026](29_references.md#source-839)). On 2026-11-16 it reported that the cloud provider Lambda uses the switches to connect GB300 NVL72 racks with more than 10,000 GPUs, with gains of up to 5 times in power efficiency and up to 15 times in reliability ([838, Sparks, 2026](29_references.md#source-838)). The figures moved between three statements in twenty months, all are vendor-reported (E4), the baseline is pluggable optics and the boundary is not stated. Broadcom's co-packaged-optics Ethernet switch is reported shipping by trade press on 2025-10-12 ([841, Kumar, 2025](29_references.md#source-841)), and Marvell completed its acquisition of Celestial AI on 2 February 2026 and expects initial revenue from it in the second half of its fiscal 2028 ([842, Marvell Technology & Inc, 2026](29_references.md#source-842)). Lightmatter's roadmap places near-packaged optics in 2026 and co-packaged optics in 2027 ([844, Lightmatter & Inc, 2026](29_references.md#source-844)). A buyer therefore has one documented volume source, with a second unconfirmed, which is a T5 condition and not a finished market.

**Photonic compute** performs the multiply-accumulate in light. A 2025 *Nature* paper by Lightmatter's authors states that no earlier photonic chip had reached the precision needed for practical AI, and reports a processor running ResNet, BERT and an Atari agent with "near-electronic precision for many workloads" ([830, Ahmed et al., 2025](29_references.md#source-830)). The independent view is a 2026 Perspective in *Nature Photonics* that compares 13 published general-purpose photonic accelerators and concludes they are, overall, behind digital electronics in throughput and energy efficiency ([831, Nechipurenko et al., 2026](29_references.md#source-831)). It names the reasons: data movement between modules including memory access and analogue-to-digital and digital-to-analogue conversion; an optical multiply-accumulate array of about 100 by 100 today, where above 1,000 would need over a million modulators in a single-pass design; and the need for nonlinear activation, without which optical layers collapse into one linear operation. The Perspective's own comparison uses published, mostly self-reported figures. The all-analogue ACCEL chip reports 74.8 peta-operations per second per watt on fixed vision tasks, which is the peak of a narrow device, not a language-model figure ([832, Chen et al., 2023](29_references.md#source-832)).

The nearest product is European. Q.ANT lists an eight-core NPU Gen 2 as available and a 16-core Gen 2+ as proof of concept ([833, Q.ANT GmbH, 2026](29_references.md#source-833)). The Leibniz Supercomputing Centre (LRZ) evaluated the first two generations on MNIST, ResNet and HPC workloads and reports 500 million operations per second per channel in the second, about five times the first ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)). Q.ANT and IONOS announced a pilot of photonic processors in bare-metal servers on 2026-11-09 ([836, Q.ANT GmbH, 2026](29_references.md#source-836)), and on 2026-11-17 Q.ANT announced a hybrid with an AMD GPU running a language model with an optical layer in place of an attention layer, which is a modified model and comes with no throughput or energy figure ([835, Q.ANT GmbH, 2026](29_references.md#source-835)). No like-for-like GPU comparison was found.

## Superconducting and reversible logic

These two sit at research. Snowcap Compute launched on 2025-06-23 with USD 23 million of seed funding to build a superconducting compute platform and gave no energy or throughput figure ([845, Snowcap Compute, 2025](29_references.md#source-845)). Vaire's test chip, tested in August 2025, drew around 30 percent less energy than a regular chip doing the same computation, according to a press report, and experts quoted there expect reversible computing to take a long time to become mainstream ([846, Hulick, 2025](29_references.md#source-846)). Any energy figure for superconducting logic must count the power of the cooling inside its boundary before it can enter a ledger.

## Quantum computing and AI: demonstrated and not

**Demonstrated.** Google reported a distance-7 surface-code memory on Willow with logical error suppressed by a factor of 2.14 for each increase of code distance by two ([847, Google Quantum AI and Collaborators, 2025](29_references.md#source-847)). A Harvard, MIT and QuEra team reported a neutral-atom architecture with up to 448 atoms and protocols using dozens of logical qubits ([854, Bluvstein et al., 2026](29_references.md#source-854)). Quantinuum describes a 98-qubit trapped-ion processor ([855, Ransford et al., 2025](29_references.md#source-855)) and a preprint reports computations beyond break-even with 48 to 94 logical qubits, using error-detecting codes with postselection ([856, Dasu et al., 2026](29_references.md#source-856)). "Logical qubit" has no common definition across codes, vendors or papers, so the counts are not comparable. Google reported that its Quantum Echoes experiment took about two hours against an estimated 13,000 times longer classically, for a physics observable, and states that a companion molecular application is "not yet beyond classical" ([848, Mi & X. and Kechedzhi, 2025](29_references.md#source-848)). A 2026 preprint reviews advantage experiments by IBM, D-Wave and Google where classical tensor-network simulations were demonstrated or attempted ([853, Kshetrimayum et al., 2026](29_references.md#source-853)). Advantage claims are contested, and none concerns an AI workload.

**Not demonstrated.** For machine learning the sources give specific reasons. Aaronson's 2015 analysis finds that the HHL linear-systems algorithm achieves its logarithmic time only under four caveats, the first of which is loading the input into quantum memory ([849, Aaronson, 2015](29_references.md#source-849)). Tang showed that the quantum recommendation algorithm of Kerenidis and Prakash gives no exponential speedup over a classical algorithm ([850, Tang, 2019](29_references.md#source-850)). Chia and co-authors found compelling evidence that quantum singular value transformation in the QRAM input model does not yield exponential speedups, though polynomial ones are not excluded ([851, Chia et al., 2022](29_references.md#source-851)). A 2025 survey of end-to-end complexities concludes that few of the quantum machine learning algorithms considered show promise of advantage in the immediate future ([852, Dalzell et al., 2025](29_references.md#source-852)). No source read addresses large language models on quantum hardware. IBM's stated roadmap, a system called Starling by 2029 with 200 logical qubits and 100 million quantum operations, is a vendor expectation ([857, IBM, 2025](29_references.md#source-857)). It names no AI workload.

## Putting a figure into a ledger

### Worked example: why a chip's TOPS/W does not become a joule per token

*Illustrative. Inputs from sources are marked with their number; assumptions are marked A.*

The question is what IBM's 12.4 TOPS/W implies for a decoder-only language model, and whether it can be put in a W3 Decode ledger. The inputs are 12.4 TOPS/W, chip-sustained, 8-bit inputs (801); 35 million devices per chip (801); more than 45 million weights on more than 140 million devices across five chips for the speech model, which gives 140 / 45 = 3.1 devices per weight (801). The assumptions are A1, a model with 70 billion weights, all mappable; A2, two operations per weight per token, one multiply and one accumulate (conventions for counting an operation vary and the paper's was not checked); and A3, the 3.1 devices per weight carries over.

```python
eff = 12.4e12            # operations per joule (12.4 TOPS/W), source 801
dev_per_chip = 35e6      # source 801
dev_per_weight = 3.1     # 140 / 45, source 801 (A3)
weights = 70e9           # A1
ops_per_weight = 2       # A2
chips = weights * dev_per_weight / dev_per_chip
print(round(chips))                              # 6200
print(round(weights / 9e6))                      # 7778, at 45 million weights over 5 chips
print(weights * ops_per_weight / eff)            # 0.0113 joule per token
```

**Step 1, capacity.** The model needs 70 x 10^9 x 3.1 = 2.17 x 10^11 devices, which is 2.17 x 10^11 / 35 x 10^6 = about 6,200 chips. At the paper's own mapping of 45 million weights over five chips, 9 million weights per chip, the count is 70 x 10^9 / 9 x 10^6 = about 7,800. Capacity, not efficiency, is the first obstacle, and on the paper's weight-stationary limit, a chip cannot be time-shared between layers or models, because the weights cannot be rewritten cheaply.

**Step 2, energy of the weight matrices at the chip boundary.** One token needs 70 x 10^9 x 2 = 1.4 x 10^11 operations. At 12.4 x 10^12 operations per joule that is 1.4 x 10^11 / 12.4 x 10^12 = 0.0113 J, or about 11 mJ per token. The same figure restated: 1 / 12.4 x 10^12 = 0.081 pJ per operation.

**Step 3, what is outside the boundary.** The 11 mJ excludes the attention computation, which the paper says must be digitised, the KV cache, the host, the network among 6,000 or more chips and the cooling. It is a floor for one part of the work under three assumptions, not joules per token at the wall (Chapter 2).

**Step 4, what cannot be concluded.** The ledger also needs tokens per second per user at a latency target, and the sources read give no such figure. The chapter has no like-for-like GPU figure for the same model, so it states no ratio. The honest result is a boundary, not a comparison: the 12.4 TOPS/W is real at the chip, and transferring it to a decode ledger needs a model mapped, a system measured and a boundary at the wall, none of which exists in the sources.

## The counter-position: one of these will arrive within the decade

At its best, the argument runs as follows. Photonic interconnect has arrived already: a vendor states volume manufacturing, and a cloud provider connects racks with more than 10,000 GPUs through it. Photonic compute has a European supplier, an operator evaluation across two generations that showed a fivefold rise in channel rate, a commercial pilot and a review whose authors expect broader adoption over the next decade with focused advances ([831, Nechipurenko et al., 2026](29_references.md#source-831)); LRZ's researchers believe the chips could be ready for AI clusters within one or two further development cycles ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)). Digital in-memory inference chips are in production on their maker's statement. Quantum error correction crossed a threshold in a peer-reviewed paper, and a vendor roadmap names 2029. Given four to five approaches and a decade, one is likely to matter.

The answer has three parts. The first is a concession: co-packaged optics is the one approach for which the claim holds, on vendor evidence, and a buyer should plan on it as an observable development, subject to independent field data. The second concerns what "arrive" means for a buyer. It means an offer that can be ordered with an E1 or E2 measurement, at equal accuracy and at the node or wall boundary, on a model class the organisation runs. For compute, none of the sources read supplies that, and the independent review points the other way. The third is that "within the decade" cannot fail before the 2030s, so it cannot guide a decision in 2027. The register of the practical guide replaces the date with triggers. Even a verified efficiency gain would lower the energy of a token, not necessarily the total: the series concluded that total demand has so far grown faster than unit cost fell (*AI Environment*, Chapter 10) ([14, Nordqvist, 2026](29_references.md#source-14)).

## What would have to be true: labelled statements about the future

Table 8.3 lists the statements about the future that the sources support. Each has a label (*AI Governance*, Chapter 22): *observable* is happening now and documented, *expected* is supported by a stated trend or a decided instrument or is a vendor's roadmap, attributed, and *speculation* is plausible but unsupported by present evidence. The author's own projections are confined to the Summary.

**Table 8.3: Statements about the future, with labels and basis.**

| Statement | Label | Basis |
|---|---|---|
| Co-packaged-optics switches are in early volume in 2026 | *observable* | NVIDIA's statements of 2026-07-21 and 2026-11-16 ([839, NVIDIA, 2026](29_references.md#source-839)), ([838, Sparks, 2026](29_references.md#source-838)); vendor-reported, one named deployment |
| Co-packaged optics is offered by a second source in 2027 | *expected* | Lightmatter's roadmap ([844, Lightmatter & Inc, 2026](29_references.md#source-844)); Marvell's revenue not before the second half of its fiscal 2028 ([842, Marvell Technology & Inc, 2026](29_references.md#source-842)); Broadcom's shipping unconfirmed ([841, Kumar, 2025](29_references.md#source-841)) |
| Digital in-memory chips ship in volume from 2026 | *expected* | d-Matrix's statement of 2026-06-09 ([817, d-Matrix, 2026](29_references.md#source-817)); not independently confirmed |
| General-purpose photonic compute matches digital before 2030 | *speculation* | The independent review finds it behind; its authors' expectation of broader adoption is conditional ([831, Nechipurenko et al., 2026](29_references.md#source-831)) |
| A photonic co-processor is ready for AI clusters in one or two development cycles | *speculation* | LRZ evaluators' belief ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834)); the only measured trend is one generation of one vendor |
| Analogue in-memory compute serves a transformer decoder | *speculation* | The paper says attention needs digitisation and many-tile accuracy is not shown ([801, Ambrogio et al., 2023](29_references.md#source-801)) |
| Neuromorphic systems replace conventional hardware for language models | *speculation* | Sandia's researchers do not aim at replacement ([806, Sandia National Laboratories, 2024](29_references.md#source-806)); no matching spiking network in the sources |
| Superconducting or reversible logic is buyable before 2030 | *speculation* | One seed-funding release and one test chip ([845, Snowcap Compute, 2025](29_references.md#source-845)), ([846, Hulick, 2025](29_references.md#source-846)) |
| IBM delivers 200 logical qubits by 2029 | *expected* | IBM's roadmap, attributed ([857, IBM, 2025](29_references.md#source-857)) |
| Quantum computers lower the cost of producing tokens before 2030 | *speculation* | No end-to-end resource estimate for a machine-learning task; the data-loading and dequantisation results ([849, Aaronson, 2015](29_references.md#source-849)), ([852, Dalzell et al., 2025](29_references.md#source-852)) |
| Euro-Q-Exa reaches 150 qubits by the end of 2026 | *expected* | EuroHPC's announced plan ([858, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-858)); completion not verified on 2026-12-04 |
| The Quantum Act is adopted as proposed | *speculation* | Proposal of 2026-11-25 only ([861, European Commission, 2026](29_references.md#source-861)) |

## Europe first: programmes, suppliers and access

**Quantum infrastructure.** EuroHPC inaugurated Euro-Q-Exa at the Leibniz Supercomputing Centre on 2026-02-12 with 54 physical qubits, to be expanded to 150 by the end of 2026 ([858, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-858)), and SOL, supplied by Pasqal, in Bologna on 2026-06-11. SOL is the sixth EuroHPC quantum computer, offers at least 140 qubits in analogue mode and cost EUR 13 million in total, half of it funded by EuroHPC JU. It was undergoing calibration, with user availability expected by autumn ([859, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-859)). These are research infrastructure for science users, not capacity for tokens. Where a buyer reaches such hardware as a remote service, the treatment of services and remote access in *AI Export Control* (Chapter 8) is the place to start ([15, Nordqvist, 2026](29_references.md#source-15)).

**Policy.** The Commission adopted a Quantum Europe Strategy on 2025-07-02 with the aim of making Europe a global leader by 2030, which is an aim, not a finding ([860, European Commission, 2025](29_references.md#source-860)). It published a proposal for a Quantum Act, COM(2026) 965, on 2026-11-25; the proposal stage is all the source states ([861, European Commission, 2026](29_references.md#source-861)). Sweden's government presented a strategy for quantum technology on 2026-08-18 with measures in five areas ([862, Regeringen (Utbildningsdepartementet), 2026](29_references.md#source-862)). The Wallenberg Centre for Quantum Technology at Chalmers states a core aim of a superconducting quantum computer with one hundred well-functioning qubits and at least one useful algorithm; its achieved status was not verified ([863, Chalmers University of Technology (n.d.), n.d.](29_references.md#source-863)).

**Photonics and neuromorphic work.** The PIXEurope photonic integrated circuits pilot line runs from 2025-06-01 to 2030-05-31 at a total cost of about EUR 176 million, of which the EU contributes about EUR 88 million ([864, CORDIS & European Commission, 2025](29_references.md#source-864)). Q.ANT of Stuttgart and IONOS of Karlsruhe are the European photonic-compute pair, with LRZ as evaluator. EBRAINS offers free remote access for evaluation and basic research to BrainScaleS in Heidelberg, an analogue or mixed-signal system, and to SpiNNaker in Manchester, a digital Arm multicore system ([824, EBRAINS, 2026](29_references.md#source-824)). The FAMES pilot line, launched in December 2023 by the Chips Joint Undertaking, coordinated by CEA-Leti with imec, lists neuromorphic computing among seven demonstrators ([825, FAMES Pilot Line (via EE Journal), 2026](29_references.md#source-825)). Innatera is established in Rijswijk, the Netherlands (Table 8.1). The European contribution is strongest in research access and in small edge parts; no European co-packaged-optics source appears in the ledger.

## Acting on the record

### Practical guide: run a watch list for post-silicon technologies

**Purpose.** Keep a short, dated register of technologies that cannot yet be bought on evidence, each with a trigger that reopens the hardware choice (Chapter 24) when the evidence changes and not when a vendor presents.

**Roles.** The watch-list owner (a hardware architect) is accountable. The procurement lead checks availability claims against actual offers. A security and export-control contact checks provenance and remote access. An independent reviewer from outside the architecture team re-opens sources. The architecture board sponsors the list.

**Steps.**

1. Limit the list to eight entries, one per approach, each tied to a layer (L1 to L3) and a workload class (W1 to W5).
2. Record for each entry the readiness class, the as-of date, the best evidence grade and the sources with number and date.
3. Write the promotion trigger as a condition at the buyer's boundary: an E1 or E2 measurement, at equal accuracy, counted at node or wall, on a model class the organisation runs.
4. Let a vendor statement move an entry up one class at most, and never to product.
5. Write a removal trigger: no new evidence for 24 months, or a source corrected or withdrawn, which forces re-grading within 30 days.
6. Review every six months and on named events: a new E1 or E2 source, an offer to the organisation, a change in an export or procurement rule. The independent reviewer re-opens at least two sources per review.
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
entries:
  - id: W-01
    approach: co-packaged optics
    layer: L3
    readiness: product
    best_result_grade: E4
    sources: [837, 838, 839, 841, 842, 844]
    promote_when: field data on power and failure rate from a second operator
  - id: W-02
    approach: digital in-memory inference
    layer: L2
    readiness: product
    best_result_grade: E4
    sources: [816, 817]
    promote_when: E1 energy per token at equal accuracy on a decoder model
  - id: W-03
    approach: photonic co-processor
    layer: L1
    readiness: limited_product
    best_result_grade: E5
    sources: [831, 833, 834, 836]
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
    best_result_grade: E2
    sources: [802, 805, 811]
    promote_when: matched transformer-class task at E1
  - id: W-06
    approach: quantum for AI
    layer: none
    readiness: research
    best_result_grade: E2
    sources: [847, 849, 852, 857]
    promote_when: end-to-end resource estimate for a named task
remove_when: no new evidence for 24 months
```

**Definition of done.** The register is in version control. Every entry has dated sources and a promotion trigger. One review has been held with the independent reviewer's sign-off recorded, and the next date is set. The review interval, the 24-month removal rule and the limit of eight entries are defaults; adapt them to the procurement rules and risk appetite of the organisation.

### Across the usage modes

The demand side decides which of these approaches could matter. The rows are the chapter's reading of the record, not findings of the sources.

| Usage mode | What the demand asks of hardware | Position of the approaches of this chapter |
|---|---|---|
| **Mode 0 Ambient AI** | Always-on small models on sensors and devices (W5) | Edge neuromorphic parts are offered for this class on vendor statements (E4); no independent benchmark found |
| **Mode 1 Conversational assistants** | Hosted prefill and decode at interactive latency (W2, W3) | Only digital in-memory inference is offered, with one latency result; no decode ledger exists for any approach |
| **Mode 2 Embedded workplace assistants** | Hosted inference plus retrieval (W4) | No evidence specific to retrieval; exposure is indirect, through the hosting provider's network |
| **Mode 3 Agentic work tools** | Many sequential calls with long contexts and per-request state | Weight-stationary analogue designs cannot hold per-request state (the chapter's reading of ([801, Ambrogio et al., 2023](29_references.md#source-801))) |
| **Mode 4 Built AI applications** | The organisation chooses the serving platform | A post-silicon part enters as a provider's choice; the watch list and the portability test (Chapter 12) are the controls |
| **Mode 5 Autonomous production agents** | Sustained, unattended, high-volume use | Reliability data decide; the only figures, for optics, are vendor-reported (E4) |

### Nordvik Region and Hansa Mutual

*Illustrative; consistent with `docs/EXAMPLE_ORGANISATIONS.md`.*

Nordvik Region has no data centre of its own and reaches compute through a regional shared-services platform and a public cloud contract. It buys none of these technologies directly. Its architecture board keeps the watch list HWD-NR-0801 of the practical guide, reviewed twice a year, and its procurement function applies the rule that no entry is cited in a purchase case below limited product. If a supplier of hospital imaging equipment (W5 Perceive at the edge) offered a device built on an in-memory part, the promotion rule would ask for an E1 or E2 result at the device boundary and for the supplier's source terms. Evaluation of quantum hardware, for the Analytics and Optimisation Unit's simulation and model development, belongs with the national or EuroHPC allocation it already uses for its heaviest work, not with production procurement.

Hansa Mutual runs cloud inside the Union, colocation in Germany and a research cluster. Its watch list HWD-HM-0801 is owned by group procurement with the third-party risk manager. A research request for photonic or quantum hardware as a remote service passes through the DORA third-party risk process and, where the compute sits outside the Union or serves entities there, through the separate export-control review of its profile. The independent reviewer comes from outside the infrastructure team.

## Summary

This chapter concerned **L1 Silicon**, **L2 Memory** and **L3 Interconnect**, the binding constraint, the token ledger and the evidence grades. It found that the approaches beyond digital silicon differ in kind. In-memory designs bet that L2 Memory is the constraint, co-packaged optics that L3 Interconnect is, and the arithmetic-level approaches that L1 Silicon can be changed. Three groups are offered on vendor statements: digital in-memory inference chips, co-packaged optics in switches and neuromorphic microcontrollers for sensors. Analogue, photonic and most neuromorphic compute are demonstrators or limited products. Quantum computing is demonstrated as physics and error correction, with specific, documented obstacles to machine learning. No source read gives an E1 measurement of energy or cost per token, and the worked example showed why a chip-level TOPS/W cannot be carried into a decode ledger.

For T1, fit beats rank, the chapter supports the thesis: every approach fits a narrow class of work, such as small fixed-weight networks, sensor workloads or the links between chips, and none is shown to fit W1 to W4 at scale. The qualification is that most of the evidence is vendor-graded and that a missing match in the sources is not a proof of impossibility. For T3, buildings are slower than chips, the result is open. The dated roadmaps fall in 2027 and later, a second source of co-packaged optics in 2027 at the earliest and quantum fault tolerance in 2029, so a facility planned now cannot wait for them, but the ledger holds no data on the rack power or cooling of any of these. For T5, dependency is an architectural risk, the result is supported in a specific form: the one approach in volume has a single documented source, and that is where optionality has to be bought.

In my judgement, the proportionate response is a short watch list with evidence triggers, not purchases, and a design that does not assume any of these approaches. That judgement rests on the tables above and on nothing outside them. Chapter 9 turns to memory, the layer that in-memory designs wager against, and to the capacity and bandwidth that every architecture in Part II has to supply.

## Sources

1. **Nordqvist, G. (2026).** *AI Environment.* The Transformed Architecture, Book 14, published at environment.geon.se. ([14, Nordqvist, 2026](29_references.md#source-14))
2. **Nordqvist, G. (2026).** *AI Export Control.* The Transformed Architecture, Book 15, published at exportcontrol.geon.se. ([15, Nordqvist, 2026](29_references.md#source-15))
3. **Ambrogio, S., Narayanan, P., Okazaki, A. et al. (2023).** *An analog-AI chip for energy-efficient speech recognition and transcription.* Nature 620, 768-775. ([801, Ambrogio et al., 2023](29_references.md#source-801))
4. **Modha, D. S., Akopyan, F., Andreopoulos, A. et al. (2023).** *Neural inference at the frontier of energy, space, and time.* Science 382(6668), 329-335 (DOI 10.1126/science.adh1174). ([802, Modha et al., 2023](29_references.md#source-802))
5. **Murphy, M. (2023).** *A new chip architecture points to faster, more energy-efficient AI.* IBM Research blog, 19 October 2023. ([803, Murphy, 2023](29_references.md#source-803))
6. **American Association for the Advancement of Science (AAAS) (2023).** *News release on 'Neural inference at the frontier of energy, space, and time' (title as given by the page text extraction).* EurekAlert!, 19 October 2023. ([804, American Association for the Advancement of Science (AAAS), 2023](29_references.md#source-804))
7. **Intel Corporation (2024).** *Intel Builds World's Largest Neuromorphic System to Enable More Sustainable AI.* Intel Newsroom, 17 April 2024. ([805, Intel Corporation, 2024](29_references.md#source-805))
8. **Sandia National Laboratories (2024).** *1.15 billion artificial neurons arrive at Sandia.* Sandia Lab News, 18 April 2024. ([806, Sandia National Laboratories, 2024](29_references.md#source-806))
9. **Gonzalez, H. A., Huang, J., Kelber, F. et al. (2024).** *SpiNNaker2: A Large-Scale Neuromorphic System for Event-Based and Asynchronous Machine Learning.* arXiv:2401.04491 (preprint). ([807, Gonzalez et al., 2024](29_references.md#source-807))
10. **Sparxity (formerly SpiNNcloud Systems; spinncloud.com redirects to this address) (2026).** *Sparxity home page.* Sparxity. ([808, Sparxity (formerly SpiNNcloud Systems; spinncloud.com redirects to this address), 2026](29_references.md#source-808))
11. **BrainChip Holdings (2025).** *BrainChip Launches Akida Cloud for Instant Access to Latest Akida Neuromorphic Technology.* Silicon UK (press release), 5 August 2025. ([809, BrainChip Holdings, 2025](29_references.md#source-809))
12. **BrainChip Holdings (2026).** *Akida generations (web page).* BrainChip. ([810, BrainChip Holdings, 2026](29_references.md#source-810))
13. **Innatera (2025).** *Innatera unveils Pulsar: The world's first mass-market neuromorphic microcontroller for the sensor edge.* EE Journal (press release), 21 May 2025. ([811, Innatera, 2025](29_references.md#source-811))
14. **Innatera Nanosystems BV (2026).** *Innatera home page.* Innatera. ([812, Innatera Nanosystems BV, 2026](29_references.md#source-812))
15. **Richter, O., Xing, Y., De Marchi, M. et al. (2023).** *Speck: A Smart event-based Vision Sensor with a low latency 327K Neuron Convolutional Neuronal Network Processing Pipeline.* arXiv:2304.06793; IEEE ASYNC 2023. ([813, Richter et al., 2023](29_references.md#source-813))
16. **Mythic (2026).** *Mythic home page.* Mythic. ([814, Mythic, 2026](29_references.md#source-814))
17. **Moore, S. K. (2025).** *IEEE Spectrum article of 2 June 2025 on EnCharge AI's EN100 (title not captured by the fetch tool; address slug 'encharge-ai').* IEEE Spectrum. ([815, Moore, 2025](29_references.md#source-815))
18. **Eleftheriou, E. (2023).** *The Metis AI Platform A technical Deepdive.* Axelera AI blog, 10 December 2023. ([816, Eleftheriou, 2023](29_references.md#source-816))
19. **d-Matrix (2026).** *d-Matrix Corsair AI Inference Platform Enters Full Production to Meet Customer Demand.* d-Matrix press release, 9 June 2026. ([817, d-Matrix, 2026](29_references.md#source-817))
20. **SK hynix (2022).** *SK hynix Develops PIM, Next-Generation AI Accelerator.* SK hynix Newsroom, 16 February 2022. ([818, SK hynix, 2022](29_references.md#source-818))
21. **SK hynix (2023).** *SK hynix Debuts Prototype of First GDDR6-AiM Accelerator Card 'AiMX' for Generative AI.* SK hynix Newsroom, 18 September 2023. ([819, SK hynix, 2023](29_references.md#source-819))
22. **Sebastian, A., Le Gallo, M., Khaddam-Aljameh, R. and Eleftheriou, E. (2020).** *Memory devices and applications for in-memory computing.* Nature Nanotechnology (review); open-access copy on Zenodo. ([820, Sebastian et al., 2020](29_references.md#source-820))
23. **Schuman, C. D., Kulkarni, S. R., Parsa, M., Mitchell, J. P., Date, P. and Kay, B. (2022).** *Opportunities for neuromorphic computing algorithms and applications.* Nature Computational Science 2(1), 10-19 (DOE OSTI record 1881146). ([821, Schuman et al., 2022](29_references.md#source-821))
24. **Haensch, W., Raghunathan, A., Roy, K., Chakrabarti, B., Phatak, C. M., Wang, C. and Guha, S. (2022).** *A Co-design view of Compute in-Memory with Non-Volatile Elements for Neural Networks.* arXiv:2206.08735 (preprint; later published in Advanced Materials 2023). ([822, Haensch et al., 2022](29_references.md#source-822))
25. **MLCommons (2026).** *MLPerf Tiny benchmark (web page).* MLCommons. ([823, MLCommons, 2026](29_references.md#source-823))
26. **EBRAINS (2026).** *Neuromorphic Computing (web page; title as listed by search).* EBRAINS. ([824, EBRAINS, 2026](29_references.md#source-824))
27. **FAMES Pilot Line (via EE Journal) (2026).** *FAMES announces 2026 open access call for chip industry stakeholders (title derived from the address; page title not captured).* EE Journal (press release), 9 March 2026. ([825, FAMES Pilot Line (via EE Journal), 2026](29_references.md#source-825))
28. **Ahmed, S.R., Baghdadi, R., Bernadskiy, M. et al. (2025).** *Universal photonic artificial intelligence acceleration.* Nature, 640, pp. 368-374. ([830, Ahmed et al., 2025](29_references.md#source-830))
29. **Nechipurenko, D., Gautam, A. and Shcherbakov, M.R. (2026).** *Photonic accelerators for AI across cloud and edge platforms.* Nature Photonics, 20(10), pp. 1131-1138, doi:10.1038/s41566-026-01987-z. ([831, Nechipurenko et al., 2026](29_references.md#source-831))
30. **Chen, Y., Nazhamaiti, M., Xu, H. et al. (2023).** *All-analog photoelectronic chip for high-speed vision tasks.* Nature, 623, pp. 48-57. ([832, Chen et al., 2023](29_references.md#source-832))
31. **Q.ANT GmbH (2026).** *Q.ANT: Photonic computing for energy-efficient AI and HPC.* Q.ANT GmbH (product page). ([833, Q.ANT GmbH, 2026](29_references.md#source-833))
32. **Leibniz-Rechenzentrum (LRZ) (2026).** *LRZ Puts Photonic Computers to Real World Test.* Leibniz Supercomputing Centre, news, 21 April 2026. ([834, Leibniz-Rechenzentrum (LRZ), 2026](29_references.md#source-834))
33. **Q.ANT GmbH (2026).** *Q.ANT Unveils NPU Gen 2+: Photonic Fourier Transforms Power Large Language Model.* Q.ANT GmbH, press release, 17 November 2026. ([835, Q.ANT GmbH, 2026](29_references.md#source-835))
34. **Q.ANT GmbH (2026).** *Q.ANT and IONOS Launch Photonic Computing Pilot.* Q.ANT GmbH, press release, 9 November 2026. ([836, Q.ANT GmbH, 2026](29_references.md#source-836))
35. **NVIDIA (2025).** *NVIDIA Announces Spectrum-X Photonics, Co-Packaged Optics Networking Switches to Scale AI Factories to Millions of GPUs.* NVIDIA Newsroom, 18 March 2025. ([837, NVIDIA, 2025](29_references.md#source-837))
36. **Sparks, B. (2026).** *Lambda Boosts AI Factory Resiliency and Efficiency With NVIDIA Photonics.* NVIDIA Blog, 16 November 2026. ([838, Sparks, 2026](29_references.md#source-838))
37. **NVIDIA (2026).** *NVIDIA Vera Rubin Driving Performance Per Watt, Lower Token Costs for Partners Worldwide.* NVIDIA Blog, page dated 21 July 2026. ([839, NVIDIA, 2026](29_references.md#source-839))
38. **Kumar, R. (2025).** *Broadcom Tomahawk 6 - Davisson 102.4T Switch with Co-Packaged Optics Shipping.* ServeTheHome, 12 October 2025. ([841, Kumar, 2025](29_references.md#source-841))
39. **Marvell Technology, Inc. (2026).** *Marvell Completes Acquisition of Celestial AI.* Marvell Technology, Inc., press release, 2 February 2026. ([842, Marvell Technology & Inc, 2026](29_references.md#source-842))
40. **Mann, T. (2026).** *Nvidia-backed photonics startup Ayar Labs fills its wallet to mass-produce CPO chiplets.* The Register, 3 March 2026. ([843, Mann, 2026](29_references.md#source-843))
41. **Lightmatter, Inc. (2026).** *Lightmatter llms.txt (site summary, last updated 2026-4-24).* Lightmatter, Inc.. ([844, Lightmatter & Inc, 2026](29_references.md#source-844))
42. **Snowcap Compute (2025).** *Snowcap Compute Launches with $23 Million Led by Playground Global to Power the Next Era of AI and Quantum Compute.* Business Wire press release, 23 June 2025, as reposted by Silicon UK. ([845, Snowcap Compute, 2025](29_references.md#source-845))
43. **Hulick, K. (2025).** *This experimental computer chip reuses energy.* Science News, 23 September 2025. ([846, Hulick, 2025](29_references.md#source-846))
44. **Google Quantum AI and Collaborators (2025).** *Quantum error correction below the surface code threshold.* Nature, 638, pp. 920-926. ([847, Google Quantum AI and Collaborators, 2025](29_references.md#source-847))
45. **Mi, X. and Kechedzhi, K. (2025).** *A verifiable quantum advantage.* Google Research blog, 22 October 2025. ([848, Mi & X. and Kechedzhi, 2025](29_references.md#source-848))
46. **Aaronson, S. (2015).** *Read the fine print.* Nature Physics, 11, pp. 291-293. ([849, Aaronson, 2015](29_references.md#source-849))
47. **Tang, E. (2019).** *A quantum-inspired classical algorithm for recommendation systems.* arXiv:1807.04271 (v3). ([850, Tang, 2019](29_references.md#source-850))
48. **Chia, N.-H., Gilyén, A., Li, T., Lin, H.-H., Tang, E. and Wang, C. (2022).** *Sampling-based sublinear low-rank matrix arithmetic framework for dequantizing quantum machine learning.* Journal of the ACM, 69; arXiv:1910.06151 (v4). ([851, Chia et al., 2022](29_references.md#source-851))
49. **Dalzell, A.M., McArdle, S., Berta, M. et al. (2025).** *Quantum algorithms: A survey of applications and end-to-end complexities.* arXiv:2310.03011 (v2). ([852, Dalzell et al., 2025](29_references.md#source-852))
50. **Kshetrimayum, A., Jahromi, S.S., Singh, S. and Orús, R. (2026).** *Quantum Advantage: a Tensor Network Perspective.* arXiv:2603.18825 (v2). ([853, Kshetrimayum et al., 2026](29_references.md#source-853))
51. **Bluvstein, D., Geim, A.A., Li, S.H. et al. (2026).** *A fault-tolerant neutral-atom architecture for universal quantum computation.* Nature, 649, pp. 39-46. ([854, Bluvstein et al., 2026](29_references.md#source-854))
52. **Ransford, A., Allman, M.S., Arkinstall, J. et al. (2025).** *Helios: A 98-qubit trapped-ion quantum computer.* arXiv:2511.05465. ([855, Ransford et al., 2025](29_references.md#source-855))
53. **Dasu, S., DeCross, M., Guo, A.Y. et al. (2026).** *Computing with many encoded logical qubits beyond break-even.* arXiv:2602.22211. ([856, Dasu et al., 2026](29_references.md#source-856))
54. **IBM (2025).** *IBM Sets the Course to Build World's First Large-Scale, Fault-Tolerant Quantum Computer at New IBM Quantum Data Center.* IBM Newsroom, press release, 10 June 2025. ([857, IBM, 2025](29_references.md#source-857))
55. **European High-Performance Computing Joint Undertaking (EuroHPC JU) (2026).** *Inauguration of Euro-Q-Exa: Expanding the European Quantum Computing Infrastructure.* EuroHPC JU, press release, 12 February 2026. ([858, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-858))
56. **European High-Performance Computing Joint Undertaking (EuroHPC JU) (2026).** *Inauguration of SOL, a New Quantum Computer Together with LISA: the Upgrade of the Leonardo Supercomputer.* EuroHPC JU, press release, 11 June 2026. ([859, European High-Performance Computing Joint Undertaking (EuroHPC JU), 2026](29_references.md#source-859))
57. **European Commission (2025).** *The EU's plan to become a global leader in quantum by 2030.* European Commission, news article, 2 July 2025. ([860, European Commission, 2025](29_references.md#source-860))
58. **European Commission (2026).** *Proposal for a Quantum Act, COM(2026) 965.* European Commission, Shaping Europe's digital future, 25 November 2026. ([861, European Commission, 2026](29_references.md#source-861))
59. **Regeringen (Utbildningsdepartementet) (2026).** *Regeringen presenterar en strategi för kvantteknik.* Regeringskansliet, pressmeddelande, 18 augusti 2026. ([862, Regeringen (Utbildningsdepartementet), 2026](29_references.md#source-862))
60. **Chalmers University of Technology (n.d.).** *Research in quantum computing and simulation (Wallenberg Centre for Quantum Technology).* Chalmers University of Technology. ([863, Chalmers University of Technology (n.d.), n.d.](29_references.md#source-863))
61. **CORDIS, European Commission (2025).** *Advanced Photonic Integrated Circuits Pilot Line for Europe (PIXEurope), grant agreement 101213727.* CORDIS, European Commission. ([864, CORDIS & European Commission, 2025](29_references.md#source-864))
