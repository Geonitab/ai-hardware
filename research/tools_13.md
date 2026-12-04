# Tools and templates, Chapter 13

| Name | Purpose | Chapter | Artefact |
|---|---|---|---|
| Training run sizing | Compute (6ND), model state (16 bytes per parameter), accelerator-hours at an assumed MFU and pipeline idle fraction for a stated dense model | 13 | `training_sizing.py`, Appendix A.13.1 |
| Checkpoint overhead model | Checkpoint size, write time at stated bandwidths and the first-order interval and lost-time model at a stated mean time to failure | 13 | `checkpoint_model.py`, Appendix A.13.2 |
| Training energy bracket | Time (E1) and energy (E5) of an MLPerf Training slice at stated boundaries; training token ledger for a full run from a model card | 13 | Python block in Chapter 13; `energy_full.py`, Appendix A.13.3 |
| Compute plan and notification check | Practical guide: estimate cumulative compute two ways, compare with 10^23, 10^25 and the modification fraction, name the owner of the two-week notification and the EuroHPC access mode | 13 | Run record `HWD-NR-1301` (YAML in Chapter 13); `notification_check.py`, Appendix A.13.4 |
| Model Documentation Form readiness list | Step 8 of the practical guide: the compute, training-time and energy fields to be kept ready for a request from the AI Office or a national competent authority | 13 | Fields listed in the practical guide of Chapter 13 |
