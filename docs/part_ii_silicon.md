\cleardoublepage
\part{Silicon: the architectures}
\setbookpart{Silicon: the architectures}

# Part II: Silicon: the architectures {#part-part-ii-silicon-the-architectures .unnumbered}

Part II asks which processor architectures exist for AI work, what each fits and what each fails at. It uses the method of Chapter 2: an architecture is read by its place on the roofline, the workload classes **W1 Train**, **W2 Prefill**, **W3 Decode**, **W4 Retrieve and embed** and **W5 Perceive at the edge** it serves and its token ledger, with every figure graded from **E1 Independently measured** to **E5 Estimate**. It concerns **L1 Silicon** first and reaches into **L2 Memory** and **L3 Interconnect** where an architecture is defined by them.

The part opens with history, because the architectures are answers to a common problem. Chapter 3 argues that the end of free speedup in general-purpose processors pushed the field towards parallelism and specialisation, and reads each generation of AI hardware as relieving one limit and exposing the next. Chapters 4 to 7 then take the architectures one by one: GPUs, TPUs and other custom ASICs, dataflow, wafer-scale and reconfigurable chips, and CPUs, NPUs and edge devices. Chapter 8 separates what exists as a product from what exists as a demonstrator or a research result among approaches beyond digital silicon, and labels every statement about the future as *observable*, *expected* or *speculation*.

After the part the reader has a dated record of the main architectures, a way to read a vendor claim against it, and the questions to put to a supplier: at what precision, batch, context length and latency was a figure obtained, and what limited it. The part tests two claims of the thesis. **T0**, that the binding constraint moves between layers as generations turn, finds only weak support in Chapter 3: sources name memory beside arithmetic, the step to L3 rests on one vendor post, and L4 and L5 are tested in Part V. **T1**, that fit beats rank, is tested architecture by architecture in Chapters 4 to 8: no architecture is assumed best at everything, and each chapter states what would show it wrong. Part III takes up the memory, numbers and networks on which every architecture here depends.

**Chapters in this part:**

- Chapter 3, From CPU to accelerator: how AI hardware came about: the end of free speedup, the GPU, the first TPU and the scaling era, with a dated timeline that later chapters use and do not repeat.
- Chapter 4, GPUs: the general-purpose parallel engine: the architecture and generations of the GPUs that carry most W1 to W3 work today, and the part the software ecosystem plays.
- Chapter 5, TPUs and custom ASICs: systolic arrays at hyperscale: what custom silicon buys, what it costs and who can afford it.
- Chapter 6, Dataflow, wafer-scale and reconfigurable chips: designs that keep weights on chip or stream data across a fabric, where they win and where they do not.
- Chapter 7, CPUs, NPUs and the edge: the host processor, the neural processing unit and the edge device, and when work belongs there rather than in a data centre.
- Chapter 8, Beyond digital silicon: in-memory, analogue, photonic, neuromorphic and quantum: what is a product, a demonstrator or research, and what would have to be true for each to matter to a buyer.
