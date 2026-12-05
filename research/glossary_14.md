**Continuous batching** — a serving method that schedules one model iteration at a time, so that finished requests leave a batch and new ones join without waiting for the whole batch to end; introduced as iteration-level scheduling (Chapter 14).

**PagedAttention** — a method that stores the KV cache in fixed-size blocks that need not be contiguous, as an operating system pages memory, to reduce reservation and fragmentation waste (Chapter 14).

**Chunked prefill** — splitting a long prompt into pieces that are batched together with decode steps, so that a long prefill does not stall the token stream of other requests; it costs repeated KV-cache reads for later chunks (Chapter 14).

**Prefix caching** — keeping the KV cache of prompt prefixes that recur across requests, for example a shared system prompt or an earlier turn, so that prefill is not repeated; its gain depends on how much of the prompt is shared (Chapter 14).

**Speculative decoding** — a method in which a small draft model proposes several tokens and the large model verifies them in one parallel pass; it uses spare compute while decode is memory-bound, and its gain depends on how often the draft is accepted (Chapter 14).

**Disaggregated serving** — running prefill and decode on separate pools of accelerators, each sized and tuned for its own phase, with the KV cache moved from the first pool to the second (Chapter 14).

**KV transfer** — the movement of a request's KV cache from a prefill pool to a decode pool; its cost depends on link bandwidth, prompt length and placement (Chapter 14).

**Time to first token (TTFT)** — the latency of the first generated token, the latency metric of prefill, as MLPerf Inference defines it (Chapter 14).

**Time per output token (TPOT)** — the average interval between the generated tokens, the latency metric of decode, as MLPerf Inference defines it; a mean, not a tail percentile (Chapter 14).

**Latency tier** — the book's vocabulary for what is waiting on a response: interactive (a person; TTFT and TPOT bind), bulk (a process; completion time binds) or batch (a deadline of hours; throughput and utilisation dominate) (Chapter 14).

**Serving profile** — a versioned record of a serving workload: its class (W2, W3), tier, token distributions, concurrency, latency targets, model dimensions, derived KV-cache memory and residency constraints, written before hardware is chosen (Chapter 14).

**E1\*** — the ledger's mark for a measurement by an independent party under a restricted method that reached the reader through the vendor; a stricter reader treats it as E4 (Chapter 14).
