| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Practical guide: characterise a serving workload before choosing hardware | Fix the inputs of the token ledger from a replayed trace (token distributions, tier, KV-cache size, bound, residency) before comparing candidates | 14 | Serving profile `HWD-NR-1401` (YAML, 41 lines, in the chapter); KV-cache formula and decode memory-time bound as worked examples in the chapter |
| Worked example: KV-cache size of a Llama 3 sequence | Compute bytes per token and per sequence from layers, key-value heads, head dimension and cache precision | 14 | Formula in the chapter; inputs from Llama 3 hyperparameters, head dimension derived (E5) |
| Worked example: decode at batch 1 against batch N | Bound tokens per second per user and per accelerator from weights, KV cache and memory bandwidth, and find the capacity limit of the batch | 14 | Formula and table in the chapter; inputs are one H200 specification and stated assumptions |
