\cleardoublepage
\part{Memory, numbers and networks}
\setbookpart{Memory, numbers and networks}

# Part III: Memory, numbers and networks {#part-part-iii-memory-numbers-and-networks .unnumbered}

Part II asked what each architecture computes. Part III asks what limits it once the arithmetic units are there. A processor is useful only while data reaches it, in a format it can use, from a memory large enough to hold the model and the cache of the conversation, and, when one chip is not enough, across a fabric that keeps many chips working as one. These three conditions are the layers **L2 Memory** and **L3 Interconnect** of the book's five layers, with numerical format as the choice that changes how much of each a model needs. The part stands here because the workload classes of Chapter 2, above all **W3 Decode**, are often limited by these layers and not by peak arithmetic, as Chapter 9 shows for decode at small batch, and because the figures of Part IV can be read only once the reader knows what they hide.

After this part the reader will be able to size the memory of a serving deployment from a model's configuration, say which precision a hardware generation offers and what the evidence says it costs in quality, tell scale-up from scale-out and judge the size of a useful cluster, and separate what a software stack makes portable from what it locks in. Each chapter grades its figures on the book's scale from **E1 Independently measured** to **E5 Estimate**, and labels every statement about the future as *observable*, *expected* or *speculation*.

The part advances the thesis in three ways. It tests T0, that the binding constraint moves between layers, by asking where it sits for each workload class today. It tests T1, that fit beats rank, by showing that the same chip is bound by memory in one workload and by arithmetic in another. It gives T5, that dependency is an architectural risk, its concrete objects: high-bandwidth memory, interconnect standards and proprietary software stacks. The supply-side detail belongs to Chapter 20 and is not repeated here.

**Chapters in this part:**

- Chapter 9, Memory: bandwidth, capacity and the memory wall: sizes the memory tiers of an accelerator and the key-value cache of a served model, and tests whether bandwidth or capacity binds decode at long context.
- Chapter 10, Numerical formats, quantisation and sparsity: shows how the precision a chip offers changes memory, speed and energy per token at constant model, and what quality evidence supports each format.
- Chapter 11, Interconnect: scale-up, scale-out and the fabric: explains why a model larger than one chip needs a network and how the fabric sets the size of a useful cluster.
- Chapter 12, Systems and software: servers, racks, compilers and lock-in: treats the system as the unit of purchase and tests how far software makes hardware interchangeable.
