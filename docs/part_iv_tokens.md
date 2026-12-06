\cleardoublepage
\part{Tokens}
\setbookpart{Tokens}

# Part IV: Tokens {#part-part-iv-tokens .unnumbered}

Parts II and III described the parts of an AI system one layer at a time: the silicon, the memory, the number formats and the interconnect. Part IV puts them to work. A buyer does not use a peak figure; a buyer uses tokens, produced by a run that trains a model or by a service that answers requests, and pays for them in energy and money. The part stands here because the earlier parts supply the mechanisms, and only a stated workload can show which of them binds. It asks what training and serving demand of the hardware, and what a token costs in time, joules and euro at a stated model, precision, context length and latency target.

After Part IV the reader has three things. The first is the demand of a training run, which can be computed in advance and which large runs meet at a model FLOPs utilisation well below the peak, with interruptions every few hours at the scale of tens of thousands of accelerators. The second is the two jobs of serving, **W2 Prefill** and **W3 Decode**, which bind different layers, so that the architectures of Part II fit them differently, and the latency tiers that an organisation sets for itself. The third is the numeric record of the **token ledger**: throughput, joules per token and euro per million tokens, with the boundary and the evidence grade of each figure, and with the limits of what can be assigned to silicon, memory, precision, interconnect or software.

The part tests three parts of the thesis, and it says which tests are thin. T0 (the binding constraint moves) and T1 (fit beats rank) are open for training, where no source separates the layers that limit a run; for serving, T1 is supported as a mechanism and open as a ranking. T2 (the token ledger is the unit of comparison) is examined against measured and derived figures and finds narrow support, from few products and one model. T3, that buildings are slower than the vendor cadence of chips, is not tested here; Part V takes it up. Chapter 26 judges all of them.

**Chapters in this part:**

- Chapter 13, Training hardware: what building a model demands: computes the demands of a run on compute, memory and fabric, reports what large runs use and lose, and sets the size and energy of a run against the AI Act's thresholds.
- Chapter 14, Inference hardware: prefill, decode and serving: matches the two phases of serving to the architectures and latency tiers, and shows why serving-software gains cannot be added across baselines.
- Chapter 15, Generations of tokens: throughput, energy and cost per token: keeps the generation-to-generation ratios that survive a check, with joules and euro per token at stated boundaries and prices.
