# Tools and templates, Chapter 10

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Precision acceptance test (practical guide) | Establish, on the organisation's own held-out workload and at the deployed configuration, that quality at a stated precision is within a tolerance fixed in advance; re-test on every driver, kernel, engine, model or precision change | 10 | `precision-record` YAML (Listing 10.2; long version in Appendix A, A.10.2) and the decision-rule check (A.10.3) |
| Batch-1 decode ceiling | Size the weights and KV cache of a model at a stated precision, check fit on a stated GPU, and compute the memory-bandwidth ceiling on decode tokens per second per stream | 10 | Python function `decode_ceiling` (Listing 10.1; long version in Appendix A, A.10.1); ratio inputs in A.10.4 |
| Precision record fragments for Nordvik Region and Hansa Mutual | Illustrate the record, with slice sizes consistent with the decision rule, against the token-ledger targets TKL-NR-1001 and TKL-HM-1001 | 10 | Two YAML fragments in the closing section |
