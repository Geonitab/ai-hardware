\cleardoublepage
\part{Memory, numbers and networks}
\setbookpart{Memory, numbers and networks}

# Part III: Memory, numbers and networks {#part-part-iii-memory-numbers-and-networks .unnumbered}

Part II described the chips that compute. A chip does not work alone: its arithmetic units wait for bytes from **L2 Memory**, they multiply numbers whose format was fixed in silicon before any software chose among them, and past one package they depend on the fabric of **L3 Interconnect**. Part III asks what each of these three limits, and how much of the gap between a peak figure and a delivered token it explains. It stands after the chips because memory, formats and the fabric can only be read against what a chip offers, and before Part V because the facility question depends on which layer binds first.

After Part III the reader has four things. The first is the separation, for decode, of memory bandwidth, which sets the time of each step, from memory capacity, which sets how many sequences fit. The second is the precision term of the **token ledger**: a ledger entry states the weight, activation and key-value cache formats and the quality test run at that precision, since a format changes bytes moved, energy and output quality together. The third is the distinction, for networks, between availability (time lost to interruptions) and efficiency (peak arithmetic achieved while running), which reports often merge. The fourth is the shape of a buyer's dependence on one vendor below the level of the chip, in systems and software.

The part advances the thesis in three ways. For **T0** it records, layer by layer, where the limit sits and whether the generations move it, without claiming a measurement that no source provides. For **T1** it shows that what binds depends on batch size, context length, model and precision as much as on the chip. For **T5** it reports who supplies the memory, the fabric and the software, and what a buyer can and cannot show about the cost of leaving. Each chapter states whether the evidence supports, weakens or leaves open the parts it tests; Chapter 26 judges them together.

**Chapters in this part:**

- Chapter 9, Memory: bandwidth, capacity and the memory wall: separates the bandwidth that limits the per-user token rate of decode from the capacity that limits the throughput of a node, and reads what tiering and the next generations of high-bandwidth memory change.
- Chapter 10, Numerical formats, quantisation and sparsity: shows what precision does to bytes moved, energy and quality, and what a ledger entry must state so that entries at different precisions can be compared.
- Chapter 11, Interconnect: scale-up, scale-out and the fabric: reads what published reports show of the network's share of lost capacity in training and of the parallelism that a decode deployment can use.
- Chapter 12, Systems and software: servers, racks, compilers and lock-in: locates a buyer's dependence on one vendor in the software of a system and asks what evidence exists on the cost of leaving it.
