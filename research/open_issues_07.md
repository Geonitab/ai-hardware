# Open issues, Chapter 7

Dated 2026-12-04. Items left out of the text or hedged, with the reason.

## Rows not used or used with hedges
- 7A-12 second result (RTX 5080 prototype, 5 to 7 per cent offload cost): seen in a search snippet only; left out. 7A-11 (NVIDIA GH200 TTFT 2x) used with E4 and the H100/H200 inconsistency stated.
- 7A-17, 7A-22 (Vera efficiency claim, AMD 3.7x): used only as contested vendor statements. 7A-19, 7A-31 (AMD 1.9x, Graviton5 35%): not used, no baseline. 7A-33 to 7A-38 overflow (HNSW, FAISS, ANN-Benchmarks, Meta ingestion, CXL, Ampere): not used.
- 7A-16: Oracle GA of Vera (2026-10-27) unverified (HTTP 403); only NVIDIA's own delivery statements used.
- 7B-07, 7B-13, 7B-17, 7B-31 (Qualcomm footnote, Ryzen AI Max+ 395, Exynos 2600, Gartner/IDC via press releases): unopened primary pages; not used. Gartner and IDC forecasts taken from the 7E rows (mirror pages read by the reader tool) and graded E5.
- 7B-10, 7B-12, 7B-14 used as vendor claims (E4) with limits. 7B-11, 7B-15, 7B-29: 7B-29 used as source 776; 7B-11 and 7B-15 not used. 7B-20, 7B-21: used only as method descriptions.
- 7C-04, 7C-07 (second source), 7C-10, 7C-14, 7C-16, 7C-18, 7C-21, 7C-28, 7C-37, 7C-38: overflow sources not allocated or marketing-like; not used (7C-07 used through source 777; 7C-11 through source 774). Hailo-8, Axelera Europa, Ethos-U85/U65/U55, EyeQ6: not used for lack of space or a conflict (Axelera Europa).
- 7C-34 (405B KV cache value questioned): not used. 7C-35 own arithmetic used, recomputed.
- 7E-04, 7E-09 (Phi Silica 4.8 mWh also in 7B-28): used with the no-boundary caveat. 7E-10 used (E4). 7E-24 to 7E-26 used with the pre-2021 and skewed-probe limits. 7E-31 used as a vendor position.
- Overflow sources used: 773 (GDPR), 774 (Mobileye 10-Q), 775 (Microsoft 20 May 2024 blog; read by the researcher, blocked to me by Cloudflare, so the 18 June 2024 date is not re-checked), 776 (Phi Silica transparency note), 777 (NVIDIA DRIVE Thor 2022; opened by me). Source 750 author list now confirmed from arXiv (Banbury et al.). Sources 701 and 745 and others are pruned as uncited.

## Not verified, for the fact-check pass
- Reader-tool quotes (7E-22 Corning via reseller, 7E-28 to 7E-30, 7D-10, 7D-16, 7D-17) must be re-read in a browser. The grade of 735 and 719 rest on abstracts and arXiv comments.
- Whether Official Journal citation of EN 18031 changed after 2025-01-30, and whether any CRA standard is cited in the OJ.
- CRA Articles 14(4)(c), 14(5) to 14(8), 69(3); Annex III implementing descriptions; MDR class rules and MDCG 2025-6; delegated acts under AI Act Article 2(13) and Machinery Annex III (adoption); vehicle type-approval route for AI Act high-risk automotive.
- Series production of any DRIVE Thor vehicle; EyeQ6 High start of production; Snapdragon X2 Elite retail date; Panther Lake retail date.
- No Swedish or Nordic public-sector edge case was found; none stated where inference runs. The brief's "automotive and industrial edge as a European strength" has no supporting row in the ledger and is not asserted. ISO 26262 ASIL definitions not read; not cited.
- No independent CPU decode measurement with a stated method, no CPU embedding or FAISS cost comparison, no published MLPerf Client or Mobile v6.0 result tables, no audited MLPerf Automotive results, no IEA statement on edge versus data-centre inference, no sourced control-loop deadlines, no verified camera bitrate or modern imaging payload.

## For other chapters
- Chapter 9: KV offload and CXL memory tiers; C2C and LPDDR5X figures are in Table 7.1. Chapter 10: 2-bit and 4-bit on-device formats (Apple QAT, Gemini Nano). Chapter 14: batching, not location, drives energy per token. Chapter 15: do not place 7E-01 (battery against counters) beside 7E-05 (full-fleet energy per prompt). Chapter 20: Mobileye sole-source dependency on STMicroelectronics. Chapter 22: AI Omnibus dates (2 Dec 2027, 2 Aug 2028), Machinery from 14 Jan 2027 (not 20 January), CRA 11 Sep 2026 and 11 Dec 2027.
