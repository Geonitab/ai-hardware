# Final report G6: canonical source numbers in the chart datasets and chart metadata (Chapter 15)

Date 2026-12-06. Scope: `charts/build_chart_data.py`, `charts/*.vl.json`, `docs/images/charts.manifest.json`, `data/*/tidy.csv` and the other CSV files with source columns, `data/*/SOURCE.md`. No bibliography entry was invented and `docs/29_references.md` was not touched.

## What was wrong

`build_chart_data.py` mapped the researchers' provisional keys to the final numbers 1501 to 1598 of the chapter fragment `research/bibliography_15.md`. The renumbering changed all of them (the book's bibliography now runs 1 to 1302). The derived datasets (`llama2_70b_series`, `cost_per_mtok`, `hosted_model_prices`, `rebound_panels`) therefore cited numbers that do not exist or belong to other works (Llama 2 v5.0 rows cited 1533, the canonical MLCommons v5.0 entry is 776). The raw researcher datasets still carried the provisional keys (plain numbers, and the `C`, `D`, `X` and `OV` prefixes, which collide with one another across datasets).

## Method

1. Researcher key to old final number: the table in `research/claims_15.md` (the `NUM` dictionary of the script was the same table).
2. Old final number to address: `research/bibliography_15.md`.
3. Address to canonical number: the same address (normalised: case, scheme, `www.`, trailing slash, query, fragment) in `docs/29_references.md`. Title was used as a check. Cross-check: every canonical number for a cited source also appears in the text of `docs/15_generations_of_tokens.md` except 1297 and 1298 (Meta and Amazon 10-K, used only by the depreciation file), and the numbers already in `charts/cost_model_15.yaml` (776, 786, 797, 798, 799, 803, 141, 234, 50) agree with the mapping.
4. Sources that the ledger marks `[uncited:KEY]` (not in the old fragment) were matched by the address in their ledger row, per dataset, using the prefix rule of the ledger header: in `vendor_specs` numbers from 1561 are `C` keys, in `token_prices` numbers from 1561 are `D` keys, everywhere else plain numbers are the researchers' own.

## Changes

- `charts/build_chart_data.py`: `NUM` now maps researcher keys to canonical numbers; a new `check_numbers` stops the script if a number is not an entry of `docs/29_references.md`; the comment that cited source 1572 now says 59. Regeneration (`python3 charts/build_chart_data.py`, then `bookengine run check_charts --write-missing`) reproduces the committed datasets byte for byte; only `source_id` and `price_source_id` columns changed, all other columns equal the earlier files (checked).
- Derived datasets regenerated: `data/llama2_70b_series`, `data/cost_per_mtok`, `data/hosted_model_prices`, `data/rebound_panels`.
- Raw datasets converted in place (source columns and, where they quote keys, the notes): `mlperf_inference` (tidy, power), `continuous_benchmarks`, `token_prices`, `vendor_specs`, `rebound`, `gpu_hour_prices` (tidy, depreciation_lives, electricity_eurostat). `token_prices/tidy.csv` lost some redundant quoting in the rewrite.
- `charts/cost_per_mtok_utilisation.vl.json`, `llama2_70b_per_accelerator.vl.json`, `rebound_tokens_electricity.vl.json`: source text and description now cite canonical numbers. `hosted_model_output_price.vl.json` cites none.
- `docs/images/charts.manifest.json`: refreshed. The PNG and SVG renders are byte-identical to the committed ones (source numbers are not drawn), so only the data and spec hashes changed.
- All ten `data/*/SOURCE.md` files: source numbers converted, provisional-range statements and references to the vanished `claims_15_*.md` and `bibliography_15_*.md` fragments replaced, and a note on `unlisted:` added.
- The captions of Figures 15.2 to 15.5 in `docs/15_generations_of_tokens.md` cite no source numbers; nothing to change there.

## Mapping, cited sources (researcher key, old final number, canonical)

| Researcher key | Old final number | Canonical | Entry |
|---|---|---|---|
| 1509 | 1501 | 181 | MLPerf Results Messaging Guidelines. |
| 1543 | 1502 | 43 | NVIDIA H100 Tensor Core GPU |
| C1562 | 1503 | 541 | NVIDIA Hopper in Full Production (20 September 2022). |
| 1544 | 1504 | 148 | NVIDIA H200 Tensor Core GPU |
| C1563 | 1505 | 119 | NVIDIA Supercharges Hopper, the World's Leading AI Computing Platform. |
| C1564 | 1506 | 124 | NVIDIA Announces Financial Results for Second Quarter Fiscal 2025. |
| 1546 | 1507 | 44 | NVIDIA HGX Platform |
| C1566 | 1508 | 45 | NVIDIA DGX B200 |
| C1565 | 1509 | 152 | NVIDIA Announces Financial Results for Fourth Quarter and Fiscal 2025 |
| 1545 | 1510 | 47 | NVIDIA GB200 NVL72 |
| 1548 | 1511 | 149 | DGX GB200 and DGX GB300 User Guide: Hardware overview |
| 1547 | 1512 | 151 | NVIDIA GB300 NVL72 |
| C1567 | 1513 | 633 | NVIDIA Announces Financial Results for Second Quarter Fiscal 2026. |
| 1549 | 1514 | 49 | AMD Instinct MI300X Accelerator |
| C1569 | 1515 | 778 | AMD Delivers Leadership Portfolio of Data Center AI Solutions with AMD |
| 1550 | 1516 | 160 | AMD Instinct MI325X Accelerator |
| C1570 | 1517 | 779 | AMD Delivers Leadership AI Performance with AMD Instinct MI325X Accele |
| 1551 | 1518 | 48 | AMD Instinct MI355X GPU |
| 1552 | 1519 | 137 | AMD Unveils Vision for an Open AI Ecosystem, Detailing New Silicon, So |
| 1553 | 1520 | 544 | TPU7x (Ironwood) (Cloud TPU documentation, including the comparison ta |
| 1556 | 1521 | 545 | Cloud TPU release notes. |
| 1555 | 1522 | 546 | Ironwood: The first Google TPU for the age of inference (9 April 2025) |
| C1568 | 1523 | 153 | NVIDIA Vera Rubin NVL72 |
| 1559 | 1524 | 780 | Trends in machine learning hardware. |
| 1519 | 1525 | 781 | MLPerf Results Highlight Growing Importance of Generative AI and Stora |
| 1513 | 1526 | 782 | Llama 2 70B: An MLPerf Inference Benchmark for Large Language Models. |
| 1507 | 1527 | 29 | MLPerf Inference Rules |
| 1510 | 1528 | 783 | MLPerf Compatibility Table (MLPerf_Compatibility_Table.adoc), policies |
| 1517 | 1529 | 179 | New MLPerf Inference v6.0 benchmark results |
| 1518 | 1530 | 34 | MLCommons Sets Participation Record with New MLPerf Inference v6.1 Ben |
| 1501 | 1531 | 784 | MLPerf Inference v4.0 results repository (inference_results_v4.0), clo |
| 1502 | 1532 | 785 | MLPerf Inference v4.1 results repository (inference_results_v4.1), clo |
| 1503 | 1533 | 776 | MLPerf Inference v5.0 results repository (inference_results_v5.0), inc |
| 1504 | 1534 | 786 | MLPerf Inference v5.1 results repository (inference_results_v5.1), inc |
| 1505 | 1535 | 787 | MLPerf Inference v6.0 results repository (inference_results_v6.0), inc |
| 1506 | 1536 | 353 | MLPerf Inference v6.1 results: summary.csv |
| 1521 | 1537 | 36 | InferenceMAX open source inference benchmarking |
| 1524 | 1538 | 788 | First results from AA-AgentPerf: the hardware benchmark for the agent  |
| 1525 | 1539 | 789 | AA-AgentPerf methodology. |
| 1557 | 1540 | 790 | NVIDIA Blackwell Delivers Massive Performance Leaps in MLPerf Inferenc |
| C1580 | 1541 | 791 | NVIDIA Platform Delivers Lowest Token Cost Enabled by Extreme Co-Desig |
| 1558 | 1542 | 792 | NVIDIA H200 Tensor Core GPUs and NVIDIA TensorRT-LLM Set MLPerf LLM In |
| C1574 | 1543 | 793 | NVIDIA Blackwell Platform Sets New LLM Inference Records in MLPerf Inf |
| C1575 | 1544 | 777 | NVIDIA Blackwell Ultra Sets New Inference Records in MLPerf Debut (tec |
| C1573 | 1545 | 624 | NVIDIA DGX B300 |
| 1511 | 1546 | 794 | MLPerf Inference Power Measurement Rules (power_measurement.adoc), inf |
| 1520 | 1547 | 28 | MLPerf Power: Benchmarking the Energy Efficiency of Machine Learning S |
| 1528 | 1548 | 795 | Where Do the Joules Go? Diagnosing Inference Energy Consumption. |
| 1529 | 1549 | 796 | From Words to Watts: Benchmarking the Energy Costs of Large Language M |
| 1534 | 1550 | 50 | Measuring the environmental impact of delivering AI at Google Scale. |
| 1533 | 1551 | 51 | How much energy does ChatGPT use? |
| 1594 | 1552 | 797 | Amazon EC2 public price list (offer file AmazonEC2, version 2026120319 |
| OV08 | 1553 | 798 | NVIDIA GPU pricing, Nebius AI Cloud. |
| X19 | 1554 | 799 | Euro foreign exchange reference rates: US dollar |
| 1593 | 1555 | 234 | Amazon EC2 Capacity Blocks for ML pricing |
| OV10 | 1556 | 800 | Silicon Index: H100 rental price. |
| OV11 | 1557 | 801 | GPU Spot-Contract Composite Index methodology. |
| OV12 | 1558 | 802 | The Great GPU Shortage: rental capacity and the H100 1 year rental pri |
| 1598 | 1559 | 803 | Electricity prices for non-household consumers, bi-annual data (nrg_pc |
| 1599 | 1560 | 141 | Annual Report on Form 10-K for the fiscal year ended December 31, 2025 |
| OV01 | 1561 | 142 | Annual Report on Form 10-K for the fiscal year ended June 30, 2026. |
| OV02 | 1562 | 1298 | Amazon.com, Inc., Form 10-K for the fiscal year ended December 31, 202 |
| OV03 | 1563 | 1297 | Meta Platforms, Inc., Form 10-K for the fiscal year ended December 31, |
| D1561 | 1564 | 804 | GPT-4 |
| D1563 | 1565 | 805 | New models and developer products announced at DevDay |
| D1565 | 1566 | 806 | Introducing Structured Outputs in the API |
| D1566 | 1567 | 807 | Introducing GPT-5 for developers |
| X6 | 1568 | 808 | Introducing GPT-5.5 |
| D1569 | 1569 | 809 | Introducing the next generation of Claude |
| D1572 | 1570 | 810 | Introducing Claude Opus 4.5 |
| X12 | 1571 | 811 | Claude Opus 5.5 |
| D1570 | 1572 | 59 | Pricing |
| D1574 | 1573 | 812 | Gemini 1.5 Flash price drop with tuning rollout complete, and more |
| D1564 | 1574 | 813 | GPT-4o mini: advancing cost-efficient intelligence |
| X14 | 1575 | 814 | Gemini 2.5: Updates to our family of thinking models |
| D1573 | 1576 | 815 | Gemini Developer API pricing |
| D1568 | 1577 | 56 | Reasoning models |
| D1571 | 1578 | 57 | Steering thinking |
| D1580 | 1579 | 816 | Benchmarking costs climb: reasoning LLMs are pricey to test |
| D1578 | 1580 | 817 | Welcome to LLMflation: LLM inference cost is going down fast |
| D1576 | 1581 | 818 | LLM inference prices have fallen rapidly but unequally across tasks |
| D1577 | 1582 | 819 | The plunging price of thought |
| D1579 | 1583 | 820 | The Price of Progress: Price Performance and the Future of AI |
| 1581 | 1584 | 821 | Google I/O 2025: From research to reality. |
| 1582 | 1585 | 822 | Q2 earnings call: CEO's remarks. |
| 1583 | 1586 | 823 | Q3 earnings call: Remarks from our CEO. |
| 1584 | 1587 | 824 | I/O 2026: Welcome to the agentic Gemini era. |
| 1585 | 1588 | 825 | Q3 2026 earnings call: Remarks from our CEO. |
| 1586 | 1589 | 826 | Microsoft FY25 Fourth Quarter Earnings Conference Call |
| 1587 | 1590 | 827 | OpenAI DevDay 2025. |
| 1588 | 1591 | 828 | State of AI: An empirical 100 trillion token study with OpenRouter. |
| 1589 | 1592 | 829 | Energy and AI. |
| 1590 | 1593 | 830 | Key questions on energy and AI |
| 1591 | 1594 | 831 | 2024 United States Data Center Energy Usage Report. |
| 1592 | 1595 | 832 | United States Data Center Energy Usage Report: 2025 Update. |
| 1560 | 1596 | 73 | Algorithmic progress in language models. |
| 1526 | 1597 | 833 | AA-AgentPerf: The Hardware Benchmark for the Agent Era (datacenter sys |
| AIACT | 1598 | 140 | Regulation (EU) 2024/1689 of the European Parliament and of the Counci |

## Mapping, sources the chapter does not cite (matched by address)

| Researcher key | Dataset | Canonical | Entry | Matched by |
|---|---|---|---|---|
| 1541 | vendor_specs | 539 | NVIDIA Tesla V100 GPU accelerator (datasheet). | address |
| 1542 | vendor_specs | 737 | NVIDIA A100 Tensor Core GPU datasheet (document dated Jun21). | address |
| C1561 | vendor_specs | 95 | NVIDIA's New Ampere Data Center GPU in Full Production. | address |
| 1554 | vendor_specs | 220 | TPU v4. | address |
| C1572 | vendor_specs | 225 | What's new with Google Cloud's AI Hypercomputer architecture | address |
| 1595 | gpu_hour_prices | 1154 | Accelerator-optimized pricing (GPU-accelerated machines pricing). | address |
| 1596 | gpu_hour_prices | 214 | Cloud TPU pricing. | address |
| 1597 | gpu_hour_prices | 1153 | Azure Retail Prices REST API (prices.azure.com), queries on armSkuName | address |
| 1523 | continuous_benchmarks | 39 | Artificial Analysis Benchmarking Methodology. | address |
| 1530 | continuous_benchmarks | 52 | Power Hungry Processing: Watts Driving the Cost of AI Deployment? | address |
| 1535 | continuous_benchmarks | 715 | Our contribution to a global environmental standard for AI | address |

## Judgement calls

- Old 1519 (AMD Advancing AI 2025 press release) is canonical 137; the address differs (amd.com newsroom against ir.amd.com) but title and date are the same release.
- 1523 (Artificial Analysis System Load Test page) is mapped to 39, the AA methodology page, which is its parent and the address the ledger also cites for the same key. Say so if the sub-page deserves its own entry.
- 1596 (Google Cloud TPU pricing) exists twice in the bibliography (214 and 1155, same address, different query string); 214 is used. `renumber_sources` should merge them.
- Researcher key X11 appears in the ledger both as the Opus 5.5 page and as the Sonnet 5 page; the dataset rows use it for Sonnet 5, and the Opus 5.5 row uses X12 (811), so X11 is treated as Sonnet 5.

## Unresolved: sources in no canonical entry

No entry was added to `research/bibliography_final_G6.md` (not created): for these the fragments hold an address but no title or author, and inventing one is not allowed. In the CSV files the cell reads `unlisted:<address>`; a cell with a description in place of an address means the ledger did not record the address. None of these sources is plotted or cited in Chapter 15. If the integrator wants them, numbers 5800 to 5899 are free.

| Researcher key | Address or description | Used in |
|---|---|---|
| C1571 | cloud.google.com/blog/products/compute/google-unveils-worlds-largest-publicly-available-ml-cluster | vendor_specs |
| D1562 | openai.com/index/introducing-chatgpt-and-whisper-apis | token_prices |
| X4 | developers.openai.com/api/docs/models/gpt-3.5-turbo | token_prices |
| X3 | model page (URL not recorded) | token_prices |
| X24 | OpenAI o1-preview page, URL not recorded | token_prices |
| X1 | developers.openai.com/api/docs/models/o1 | token_prices |
| X2 | developers.openai.com/api/docs/models/o3-mini | token_prices |
| D1567 | developers.openai.com/api/docs/pricing | token_prices |
| X21 | model page (URL not recorded) | token_prices |
| X13 | anthropic.com/news/claude-3-5-sonnet | token_prices |
| X7 | anthropic.com/news/claude-4 | token_prices |
| X8 | anthropic.com/news/claude-sonnet-4-5 | token_prices |
| X9 | anthropic.com/news/claude-opus-4-8 | token_prices |
| X11 | Anthropic Claude Sonnet 5 launch page (URL not recorded) | token_prices |
| X10 | Anthropic Claude Opus 5 launch page (URL not recorded) | token_prices |
| D1575 | docs.mistral.ai/inference/pricing | token_prices |
| X17 | docs.mistral.ai/models/mistral-large-4 | token_prices |
| X23 | mistral.ai/pricing | token_prices |
| X25 | mistral.ai/pricing | token_prices |
| OV14 | press report (URL not recorded) | rebound |
| OV09 | ovhcloud.com/en/public-cloud/prices | gpu_hour_prices |
| 1527 | arxiv.org/abs/2505.06371 | continuous_benchmarks |
| 1532 | arxiv.org/abs/2505.09598 | continuous_benchmarks |

Also without an entry and not in a CSV column: the MLPerf round announcements for v4.0, v4.1, v5.0, v5.1 (keys 1512, 1514, 1515, 1516, only named in `data/mlperf_inference/SOURCE.md`), the AI Energy Score page (1531), the Epoch AI hardware-energy-efficiency page (C1577), the OVHcloud and Azure size pages (OV04 to OV07), the press report OV14 and the Commission page OV17.

## Not changed

`research/claims_15.md` (header sentence "the data files ... still carry the researchers' provisional keys") and `research/open_issues_15.md` item 19 are now out of date; they are research notes, not edited here. The key table in `claims_15.md` remains the key to the ledger itself.

## Checks run

`python3 charts/build_chart_data.py` (idempotent), `bookengine run check_charts` (all 4 charts match), `bookengine check` (all checks passed), `bookengine test -q -k "figures or chart or citation or numbering"` (16 passed, 1 skipped). A scan of every `source_id` and `price_source_id` cell under `data/` finds only canonical numbers (all present in `docs/29_references.md`) or `unlisted:` markers.
