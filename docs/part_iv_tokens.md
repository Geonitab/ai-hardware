\cleardoublepage
\part{Tokens}
\setbookpart{Tokens}

# Part IV: Tokens {#part-part-iv-tokens .unnumbered}

Parts II and III described the silicon, the memory, the numbers and the networks that make up AI hardware. Part IV asks what they produce. The unit that matters to a buyer is not the peak operation but the token: how many tokens per second a user, an accelerator and a rack deliver, how many joules and how many euro a million of them cost, each at a stated model, precision, context length and latency target. This is the token ledger of Chapter 2, and the part applies it, first to the work of building a model, then to the work of serving one, and then to the record that successive generations of hardware leave.

The part follows the workload classes in the order in which a model meets hardware. **W1 Train** comes first because it sets what the model is and who can build it. **W2 Prefill** and **W3 Decode** follow, because serving puts opposite demands on the same chips. The part closes on the empirical question that the first two raise: what each generation did to the rate, the energy and the cost at which tokens are produced, and what cannot be compared.

The part tests three parts of the thesis. T0, whether the binding constraint moves from arithmetic to memory, fabric, building and power, is tested on training clusters and on serving systems. T1, whether fit beats rank, is tested by asking which architecture suits which phase. T2, whether the token ledger predicts cost better than peak figures and list prices, is tested in Chapter 15, where the ledger meets the record. Each chapter states what it found as supported, weakened or open. The reader should leave the part able to size a training run before buying anything, to say which evidence grade a published figure carries, and to state what a claimed cost per token includes and leaves out.

The part also meets European obligations that attach to the work: the AI Act's compute presumption and documentation duties for general-purpose AI models, and the European systems that can and cannot carry a large run. The chapters frame these as organisational and architectural implications, not legal advice.

**Chapters in this part:**

- Chapter 13, Training hardware: what building a model demands: sizes a run in compute, memory, communication, failures and energy, compares what the audited benchmarks and published reports allow, and sets the size of a run against the AI Act's compute presumption and Europe's public systems.
- Chapter 14, Inference hardware: prefill, decode and serving: separates the two phases of serving, with their opposite demands, and matches each architecture of Part II to the work of serving.
- Chapter 15, Generations of tokens: throughput, energy and cost per token: records the token ledger across generations of hardware, with each figure's boundary and grade, and states what cannot be compared.
