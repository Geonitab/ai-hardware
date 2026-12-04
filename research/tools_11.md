# Tools fragment: Chapter 11, Interconnect

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Fabric acceptance test (practical guide) | Check that a delivered cluster fabric meets the contracted bandwidth, recovers from link, NIC and switch failures, holds up under concurrent jobs and can be serviced, before acceptance | Chapter 11 | `fabric-acceptance` YAML (short in the chapter, long in Appendix A, A.11.2) |
| All-reduce time helper | Predict the time of an all-reduce from a measured NCCL-tests bus bandwidth, and compare algorithms by latency term | Chapter 11 | Python, 26 lines in the chapter; long version in Appendix A, A.11.1 |
| Fabric fragment of a token ledger target (TKL-NR-1101, TKL-HM-1101) | Record, per organisation, the scale-up domain, the scale-out choice and the acceptance rule that the token ledger targets of Chapter 25 depend on | Chapter 11 | Two illustrative YAML fragments in the chapter |
