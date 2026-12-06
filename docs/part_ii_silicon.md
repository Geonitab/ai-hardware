\cleardoublepage
\part{Silicon: the architectures}
\setbookpart{Silicon: the architectures}

# Part II: Silicon: the architectures {#part-part-ii-silicon-the-architectures .unnumbered}

Part II answers the question of what each kind of AI hardware is good at, and what a European buyer can conclude about it from the evidence of December 2026. It stands after the method of Part I and before memory, networks and facilities because the buyer has to know what the chip is before the layers around it can be judged. It works on **L1 Silicon**, with **L2 Memory** and **L3 Interconnect** entering wherever a chip is limited by them, in the workload classes and evidence grades of Chapter 2.

The part moves from the history of the field to the architectures that exist, and ends with those that are not yet products. Chapter 3 tells how AI computing left the general-purpose processor. Chapters 4 to 7 treat each architecture at the workloads it fits and the evidence it has. Chapter 8 assesses the approaches beyond digital silicon by their readiness.

After Part II the reader has, for each class of architecture, what it computes well at a stated batch, context, latency and precision, what the independent measurements show and what only the vendor states, and what the buyer can order today and in what form. The independent measurement across architectures at stated latency with cost and energy does not exist for most classes, so the comparison stays open as a ranking.

The part advances the thesis in two places. It tests T1, that fit beats rank, on the architectures themselves, and it tests the first claim of T0, that the binding constraint moved from arithmetic toward memory and the fabric, in the generations of the GPU, the TPU and the device. It touches T5 where a dependency is visible. It does not rank vendors or recommend a product, and it does not judge the thesis; Chapter 26 does.

**Chapters in this part:**

- Chapter 3, From CPU to accelerator: how AI hardware came about: tells the history as an argument about the end of free speedup and asks what each generation's authors said limited it.
- Chapter 4, GPUs: the general-purpose parallel engine: follows the GPU from Volta to Rubin, separates architecture from software and shows the unit of delivery moving from a board to a rack.
- Chapter 5, TPUs and custom ASICs: systolic arrays at hyperscale: asks whether the record supports displacement of merchant GPUs and what a European buyer reaches as a cloud service.
- Chapter 6, Dataflow, wafer-scale and reconfigurable chips: tests the claim that SRAM-centric designs are the end state for decode.
- Chapter 7, CPUs, NPUs and the edge: asks for which workloads hardware other than a data-centre accelerator is a feasible placement.
- Chapter 8, Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum: says what can be ordered today and what would have to be true for the rest to matter.
