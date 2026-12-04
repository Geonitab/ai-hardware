# Tools and templates, Chapter 13

Revised 2026-12-04 (round 2). The scripts are in `research/appendix_a_13.md` for the integrators, who copy them into the book's Appendix A as section A.13.

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Training run sizing | Compute (6ND), model state (16 bytes per parameter), accelerator-hours at an assumed MFU and the pipeline bubble (ratio to ideal time and idle share of the step) for a stated dense model | 13 | `training_sizing.py`, Appendix A.13.1 |
| Checkpoint overhead model | Checkpoint size, write time at stated bandwidths, the first-order and exact interval and lost-time models at a stated mean time to failure and restart, and the longest blocking write that keeps effective time at 0.90 for restarts of 0 to 15 minutes | 13 | `checkpoint_model.py`, Appendix A.13.2 |
| Training energy bracket | Time (derived from E1) and energy (E5) of an MLPerf Training slice at two stated boundary pairs (neither matched) with the direction of bias unknown; pre-view of the training ledger terms for a full run | 13 | Python block in Chapter 13; `energy_full.py`, Appendix A.13.3 |
| Compute plan and notification check | Practical guide: estimate cumulative compute two ways (both readings for a mixture of experts), compare with 10^23, 10^25 and the modification fraction (both fallbacks, 3.3 × 10^22 and 3.3 × 10^24), check that the record carries the role decision, site and energy fields, name the owner of the two-week notification and the EuroHPC access mode | 13 | Run record `HWD-NR-1301` (YAML in Chapter 13); `notification_check.py`, Appendix A.13.4 and A.13.5 |
| Epoch model count | The filter behind the counts of models at or above 10^25 and 10^26 FLOP in Epoch's CSV files | 13 | `epoch_count.py`, Appendix A.13.6 |
| Model Documentation Form readiness | Keep the compute, training-time and energy fields of the form ready for a request from the AI Office or a national competent authority | 13 | Definition of done in the practical guide of Chapter 13 |
