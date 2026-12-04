# Tools and templates, Chapter 2

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Claim card | Convert a vendor claim or benchmark result into a token-ledger line, or record why it cannot be converted; a second reader repeats steps 2 to 7 from the card alone | 2 (practical guide: reading a vendor claim or benchmark result) | YAML claim card in the chapter (illustrated on the 30x slide); long form in `research/appendix_a_02.md` |
| TKL-NR-0201 | Token-ledger target record for Nordvik Region's citizen-facing assistant (W2 and W3, interactive latency); illustrative, all values assumed | 2 (Nordvik Region and Hansa Mutual) | YAML record in the chapter |
| TKL-HM-0201 | Token-ledger target record for Hansa Mutual's claims-handling agents on the commercial cloud inside the Union; illustrative, all values assumed | 2 (Nordvik Region and Hansa Mutual) | YAML record in the chapter |
| Roofline and KV-cache script | Compute ridge points, KV-cache sizes, the largest batch that fits and meets the TPOT target, and the decode bound per accelerator for a stated model and part | 2 (worked example) | Python script in the chapter (42 lines); YAML-driven version `chapter02_roofline.py` in `research/appendix_a_02.md` |
| Four-test method | Find the binding layer at a stated operating point: fit (precondition), roofline, fabric, site; the lowest bound names the layer | 2 (the binding constraint and the workload classes) | Test table and two worked cases in the chapter; tests 1, 2 and 4 in the script; Figure 2.1 |
| Evidence-grade rule | Assign E1 to E5 by the type of the version cited, before any comparison | 2 (evidence grades) | Grade table in the chapter |
