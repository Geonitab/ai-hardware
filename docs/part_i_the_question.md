\cleardoublepage
\part{The question}
\setbookpart{The question}

# Part I: The question {#part-part-i-the-question .unnumbered}

A European organisation that wants AI capacity has to choose hardware, a place to house it and a supply of power, at a time when new generations of chips arrive every year or two and the connections, buildings and contracts that carry them are measured in years. Part I states that question and the thesis that the rest of the book tests, and then fixes the vocabulary and the method with which every later chapter works. It stands first because nothing in Parts II to VI can be compared unless the terms are the same: a figure for a chip, a rack or a facility means something only at a stated model, precision, context length and latency target, with a boundary and an evidence grade.

After Part I the reader has three things. The first is the question and the six parts of the thesis (T0 to T5), each with the observation that would show it wrong, and the five layers, **L1 Silicon**, **L2 Memory**, **L3 Interconnect**, **L4 Facility** and **L5 Energy**, in which the book reports its evidence. The second is the method: the arithmetic of what AI computes, the roofline, the **binding constraint**, the workload classes **W1 Train** to **W5 Perceive at the edge**, the **token ledger** and the evidence grades **E1** to **E5**. The third is a reading rule: absence of a disconfirming observation in a thin record is not a test that a claim has passed, and the book says which of its checks are of which kind.

The part advances the thesis by making it testable and by setting the standard of proof. It does not test any part of the thesis itself, except that Chapter 2 shows, in two worked cases, that a peak figure and a figure bounded by bytes differ by a large factor for decode, which bears on T2 but does not decide it, since whether the bound predicts measured throughput better than the peak is left to Chapters 4, 14 and 15. Chapter 26 returns to the observations stated here and judges them in four words: supported, consistent, open and not tested.

**Chapters in this part:**

- Chapter 1, Introduction: the question and the thesis: states the question, the five layers, the six parts of the thesis with what would show each wrong, and how the book is organised.
- Chapter 2, Foundations: what AI computes, and how to measure it: defines the binding constraint, the workload classes, the token ledger and the evidence grades, and shows the roofline method in worked cases.
