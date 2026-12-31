# Dataset: audited MLPerf Inference results, LLM benchmarks (Chapter 15, ledger C15A)

Source numbers: the `source_id` values are the canonical numbers of `docs/29_references.md`. The researchers' provisional keys were converted on 2026-12-06 by matching each source's address (key to address from `research/claims_15.md` and `research/bibliography_15.md`; table in `research/final_report_G6.md`). `unlisted:<address>` marks a source that is in no bibliography entry yet: none in this dataset.

Retrieved 2026-12-04. Grade E1 for every performance and power value (audited MLPerf Inference result, MLCommons review, closed division). The derived columns and the J/token column are the book's own arithmetic (E1 inputs, derived output).

## Files

- `tidy.csv`: one row per accelerator family, benchmark, scenario and round, columns `round,date,benchmark,scenario,system,accelerator,accelerators_in_system,system_tokens_per_s,tokens_per_s_per_accelerator,precision,category,source_id,grade,notes`.
- `power.csv`: power-measured LLM submissions with derived joules per token and the measurement boundary.

## Selection rules (applied by script to the published tables, no value typed by hand, no interpolation)

1. Division closed, suite datacenter, Availability `available`. Preview and RDI rows are listed individually, with `category` set to preview or rdi and the notes starting "EXCEPTION"; they are not part of any series.
2. Benchmarks: `llama2-70b-99.9` (v4.0 to v6.1; the 99.9% accuracy variant is the only one in every round, the 99% variant is absent from v6.1), `llama3.1-405b` (v5.0 to v6.0), `deepseek-r1` (v5.1 to v6.1), `gpt-oss-120b` (v6.0, v6.1), `llama3.1-8b` (v5.1 to v6.1; spellings llama3.1-8b and llama3_1-8b merged). In v5.0 the Interactive scenario is the Server row of benchmark `llama2-70b-interactive-99.9`; it is mapped to scenario `Interactive` (the system field then carries a bracketed note). From v5.1 the table column Scenario itself reads Interactive.
3. Only homogeneous accelerator systems; systems whose accelerator field lists several types or a count suffix such as "(x87)" are skipped. Datacenter CPU-only systems are not LLM accelerators and are skipped.
4. Per (benchmark, round, scenario, accelerator family): the row with the highest tokens/s per accelerator among (a) single-node systems, (b) single-node systems with exactly 8 accelerators when the best single-node system is not an 8-accelerator system, and (c) multi-node systems. The `notes` column gives the number of available submissions in the group, the per-accelerator range and median, accelerator count as a# (accelerators per node) times nodes, the software stack, the submitter and the repository location. This picks the best per cell, a maximum, not a typical result; medians are in the notes.
4a. Round 1 amendment: where the group's best row is a single-node 4- or 8-accelerator system but an available closed rack-scale submission (72 accelerators) of the same family exists in the same round, scenario and benchmark, the rack-scale row is added beside it, so that rack-scale results are not omitted. Added for Llama 2 70B v6.1: CoreWeave GB300 NVL72 (72x GB300-288GB, 18 nodes, closed, available, fp4; Offline 1,136,100.0 tokens/s = 15,779.2 per accelerator; Server 944,902.0 = 13,123.6), read from `summary.csv` of the v6.1 repository on 2026-12-04. The Oracle and NVIDIA GB300 entries with 4 and 8 accelerators score higher per accelerator (best 16,531.6 Offline, 15,998.0 Server) and remain the best-per-cell rows. The v6.1 RDI entry "Orrick Optimized 6x NVIDIA B200 L2" (open division, availability rdi, nvfp4, Offline 130,928.0 tokens/s = 21,821.3 per accelerator) was added as an exception row; it is in the open division, not the closed division.
5. `accelerators_in_system` = accelerators per node times number of nodes (v6.1: the `total_accelerators` field); `tokens_per_s_per_accelerator` = `system_tokens_per_s` divided by `accelerators_in_system`, rounded to 0.1. Example: 98,858.0 / 8 = 12,357.2 (v5.0, 8x B200 SXM, Offline).
6. `precision` is the submission's `weight_data_types` field. For v4.0 and v4.1 the result files do not carry it, so the cell reads "not stated in summary", except in the eight 8-accelerator H100 SXM, H200 SXM and MI300X rows used in Figure 15.2: there it is read from the submission's measurement JSON (`closed/<submitter>/measurements/<system>/llama2-70b-99.9/<scenario>/`), which gives fp16 with the transformations "quantization, affine fusion" for the NVIDIA rows and fp8 for MI300X. The NVIDIA rows are entered as fp8, because the submitted code sets `use_fp8 = True` (`closed/<submitter>/configs/llama2-70b/`) and `builder.py` stops unless an FP8-quantised checkpoint is used; fp16 is the type the unquantised checkpoint is loaded in.
7. `date` is the public results date on the MLCommons announcement (v4.0 2024-03-27, v4.1 2024-08-28, v5.0 2025-04-02, v5.1 2025-09-09, v6.0 2026-04-01, v6.1 2026-09-16).
8. Latency limits of the scenarios: Offline none; Server TTFT 2,000 ms and TPOT 200 ms (confirmed in the v4.0 and v4.1 run logs: `ttft_latency (ns): 2000000000`, `tpot_latency (ns): 200000000`); Interactive TTFT 450 ms and TPOT 40 ms for Llama 2 70B (rules file, source 29); other models have their own limits (rules file table).

## Per-value locations

| Rounds | Value location | Source id |
|---|---|---|
| v4.0 | `closed/<submitter>/results/<system>/llama2-70b-99.9/<Offline|Server>/performance/run_1/mlperf_log_summary.txt`, line "Tokens per second" (Offline) or "Completed tokens per second" (Server); accelerator count and status (available/preview) from `closed/<submitter>/systems/<system>.json` (`accelerators_per_node`, `number_of_nodes`, `status`, `framework`); repository commit 343c3d2 | 784 |
| v4.1 | same layout; commit 198fc46 | 785 |
| v5.0 | `summary_results.json`: fields Submitter, Availability, Category, Suite, System, Model, Scenario, Accelerator, `a#`, Nodes, Software, `weight_data_types`, Performance_Result (Units Tokens/s), Power_Result (Watts), Location; commit 0bc17ab | 776 |
| v5.1 | `summary_results.json`, same fields; commit 5ea4f62 | 786 |
| v6.0 | `summary_results.json`, same fields; commit 4d3916a | 787 |
| v6.1 | `summary.csv`: Organization, Availability, Division, SystemType, SystemName, Model, Scenario, Result, number_of_nodes, accelerator_model_name, total_accelerators, framework, weight_data_types, has_power, Units; commit 6623c6c | 353 |
| Rules, comparability, categories, power boundary | sources 29 (rules), 31 (submission rules), 181 (messaging guidelines), 783 (compatibility table), 794 (power rules), 28 (MLPerf Power paper) | 29, 31, 181, 783, 794, 28 |
| Round dates, announced changes | sources 782 (Llama 2 70B benchmark paper), 179 (v6.0 announcement), 34 (v6.1 announcement), 781 (v3.1 announcement); the announcements of v4.0, v4.1, v5.0 and v5.1 are read from mlcommons.org and have no bibliography entry yet (see research/final_report_G6.md) | 782, 179, 34, 781 |

Retrieval: the repositories were read from github.com through a blobless git clone and `raw.githubusercontent.com`; announcement pages and the policy files from mlcommons.org and the `mlcommons/inference_policies` and `mlcommons/policies` repositories. The MLCommons results pages (mlcommons.org/benchmarks/inference-datacenter) load their tables by script; the v6.1 page links `summary.xlsx` of the v6.1 repository, which agrees with the `summary.csv` used here for the sheet "datacenter - closed" structure.

## What cannot be compared (state in the chapter)

- Across rounds, only where the Compatibility Table (783) says the benchmark did not change. For Llama 2 70B that is v4.0 to v6.0; the table has no v6.1 column. No change in accuracy target, token limits or conversational latency limits was found in the rules history for v4.0 to v6.1 (claim C15A-11), but a harness option (LoadGen++, v6.0) and the speculative-decoding allowance (interactive scenarios, v6.0 and v6.1) changed how submitters may run.
- Across scenarios (Offline, Server, Interactive): different latency limits.
- Across precisions: H100 and H200 submissions are fp8 weights, B200, B300, GB200, GB300 and MI355X mostly fp4, with the same 99.9% accuracy target; the ratio contains both silicon and precision.
- Across system sizes: a rack of 72 (NVL72) or 512 accelerators is a different measurement from one 8-accelerator node; the per-accelerator division is a derived metric that MLCommons says must not be presented as an official metric (181).
- Maximum per cell, not typical: the CSV picks the best available result per cell; per-cell medians are in the notes.
- Software stacks differ by submitter and round (TensorRT-LLM, vLLM, vendor stacks); several of the same-hardware gains are software gains.

## Power

MLPerf Power measures AC power at the wall for the whole system under test (host, accelerators, memory, fans) with an external SPEC-approved analyzer, in the performance run only (794); cooling plant and storage nodes are outside (28). Power-measured LLM submissions in the tables read: v5.0 Fujitsu 8x H100 NVL (Llama 2 70B, Llama 2 70B Interactive, Mixtral, GPT-J); v5.1 Lenovo 8x B200 SXM (Llama 2 70B, Llama 3.1 405B, Llama 3.1 8B). v6.0 and v6.1 have no power rows. v4.0 and v4.1 include NVIDIA and Dell "MaxQ" Llama 2 70B power runs (files present; power not read, not in power.csv). Joules per token = `Power_Result` (W) / `Performance_Result` (tokens/s), e.g. 10,400.999 W / 102,909.0 tokens/s = 0.1011 J per token (v5.1, Lenovo SR680a V3, 8x B200 SXM, Llama 2 70B 99.9% Offline).

## Open issues

- The repositories for v5.0, v5.1, v6.0 and v6.1 carry commits dated after the public results date (2026-01-16, 2026-01-25, 2026-04-03, 2026-11-16); the tables read are those of the main branch on 2026-12-04, and a later revision of an individual result cannot be excluded.
- v4.0 and v4.1 values were read from per-run `mlperf_log_summary.txt` files because no summary file exists in those repositories; the status (available/preview) comes from the system JSON.
- The v6.1 "NVL72" rows of NVIDIA and Oracle that list 4 or 8 accelerators are sub-rack submissions under an NVL72 product name; the CSV uses the submitted accelerator count.
