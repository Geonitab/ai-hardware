| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Specification-reading guide | Turns a vendor table into a figure that can enter the token ledger: dense or sparse, precision, scope, SKU, power bin, page date and status, FLOP per byte | 4, section 3 | Seven-step practical guide with definition of done (in the chapter) |
| Ridge point and decode bound script | Computes the ridge point, the batch at ridge, the batch-1 decode bound and the spare HBM for a stated model size from vendor peak specifications, with the assumptions in a dictionary | 4, section 4 | Python, 26 lines in the chapter (one top SKU per generation, dense FP8, Rubin at both documented bandwidths, MI455X omitted); long version in Appendix A (`research/appendix_a_04.md`) |
| Hardware demand profile HWD-NR-0401 | A record of what an offer must state (SKU, HBM, precision, dense or sparse basis, scope, page date) and what evidence grade is needed before award; illustrative for Nordvik Region | 4, Nordvik Region and Hansa Mutual | YAML, 21 lines |
| Claims trace | Maps each numbered proposition and each table row to ledger IDs, for the fact-check round | 4 | `research/trace_04.md` |
