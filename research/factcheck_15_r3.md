# Fact-check round 3, Chapter 15 (changes since 9a72468), 2026-12-04

Method: git diff 9a72468; recomputed from data/mlperf_inference/tidy.csv; pages re-opened with WebFetch; Eurostat queried by API. Chapter, Chapter 14, charts and data were not edited. data/ and charts/ are unchanged since 9a72468.

| Claim | Location | Verdict | Evidence |
|---|---|---|---|
| Release notes: Preview 24 Nov 2025, GA 31 Mar 2026 for TPU7x | Ch15 Table 15.2 (Ironwood row); Ch14 TPU row | Verified | docs.cloud.google.com/tpu/docs/release-notes (cloud.google.com redirects 301). Nov 24, 2025: "Feature Preview : TPU7x is available in Preview." Mar 31, 2026: "Feature Generally available : TPU7x is generally available (GA)." Both add "TPU7x is the first release within the Ironwood family, Google Cloud's seventh generation TPU." The page was read through a summariser limited to short quotes, so the fuller wording in claims C15R2-01 is consistent but not re-confirmed character by character. |
| Ch14 sentence on Ironwood: blog 6 Nov 2025 "will be generally available in the coming weeks" | Ch14 TPU row | Release-notes half verified; blog quote not re-opened this round | Preview and GA dates match the release notes. The 6 Nov blog quote is unchanged from earlier rounds. |
| Ch14 and Ch15 carry the same GA wording | Ch14 / Ch15 | Verified | Identical dates and the "release notes list TPU7x in Preview ... generally available" wording in both. |
| Ch15 Ironwood announced 9 April 2025 | Table 15.2 | Not re-opened | Unchanged from earlier rounds. |
| H100 8x Server v4.0 2,688.0 to B200 v5.0 12,305.4 = 4.6 times in about one year | Ch15 line 132, Table 15.10 | Verified | 12305.4/2688.0 = 4.578. Dates 2024-03-27 to 2025-04-02 = 1.02 years. |
| to B200 v6.0 12,953.4 = 4.8 times in 2.0 years, about 2.2 a year | same | Verified | 4.819 times; 2.012 years; 4.819^(1/2.012) = 2.18, rounds to 2.2. |
| With v6.1 B200 (12,799.8) rate is 1.9 a year; v6.1 outside the compatibility table | same | Verified | 4.762 times over 2.472 years = 1.88 a year. (Compatibility-table exclusion rests on the earlier-round check, not redone.) |
| B200 v5.0 to v6.0: +5.8 per cent Offline, +5.3 Server | Ch15 line 86 | Verified | 13071.5/12357.2 = 1.0578; 12953.4/12305.4 = 1.0527. |
| v6.1 B200 is 1.8 and 1.2 per cent below v6.0 | line 86 | Verified | 12837.9/13071.5 = 0.982; 12799.8/12953.4 = 0.988. |
| MI355X vs B200, v6.0: 0.99 Offline, 0.97 Server | line 86 | Verified | 12935.0/13071.5 = 0.9896; 12535.2/12953.4 = 0.9677. |
| MI355X vs B200, v6.1: 3.7 and 2.1 per cent above | line 86 | Verified | 13314.6/12837.9 = 1.0371; 13067.6/12799.8 = 1.0209. |
| B300 vs B200: v6.0 +8.0 / +4.6; v6.1 +12.5 / +12.1 | line 86 | Verified | 1.0802, 1.0460; 1.1249, 1.1214 (14441.2/12837.9; 14354.0/12799.8). |
| GB200 NVL72 vs best 8x B200: v6.0 0.87 Server / 0.94 Offline; v6.1 0.99 / 0.97 | line 86 | Verified | 0.8686 / 0.9436; 0.9881 / 0.9672. |
| GB300 NVL72 vs best 8x B300: v6.0 0.89 / 1.11; v6.1 0.91 / 1.09 | line 86 | Verified | 0.8901 / 1.1085; 0.9143 / 1.0927. |
| Same-round v5.0 B200 / H100: 3.16 Server, 3.16 Offline; 2.79 vs H200 Offline | line 86 | Verified | 3.165; 3.158; 12357.2/4431.6 = 2.788. |
| Cross-round ratio 3.19 (Lenovo 12,400.5 / 3,888.3) | line 168 | Verified | 99,203.9/8 = 12,400.49; ratio 3.189. |
| Lenovo Power_Result about 8 per cent above raw log average (9,650 W) | line 140 | Partly verified | Published 10,401 W is in power.csv; 10,401/9,650 = 1.078 (7.8 per cent, Server run 1.081). The raw 9,650 W figure comes from the open-issues note (spl.txt), not re-read here. |
| Joules per token and ratios (0.274, 0.296, 0.101, 0.105; 2.7 Offline, 2.8 Server) | line 140 | Verified | power.csv: 0.2738, 0.2964, 0.1011, 0.1052; ratios 2.71, 2.82. |
| Eurostat nrg_pc_205 2026-S1 (E7000, KWH, EUR, MWH_GE150000, X_VAT): DE 0.1267 provisional, SE 0.0881 | line 311, Table 15.9 | Verified | API response: EU27_2020 0.1128, DE 0.1267 with status flag "p", SE 0.0881 with no flag; updated 2026-10-19. |
| SemiAnalysis (1537) quotes C15B-03, 06, 08, 09, 10 | claims_15.md | Verified (C15B-03 with a note) | Re-opened. 06, 08, 09 and 10 are verbatim. C15B-03: the page reads "Model: LLaMA 70B, DeepSeek R1, gpt-oss 120B" and "Precision: MXFP4 weights, FP8, FP4". The claims quote has a space before each colon, which is a punctuation difference; the "GPU : H100 ... MI355X" part of that quote was not individually confirmed. |
| AA-AgentPerf methodology (1539) C15B-19 | claims_15.md | Verified | "Input Sequence Length (ISL): Ranges from ~5K to ~131K tokens, with a mean of approximately 27K tokens." and "The full test dataset is kept private to prevent benchmark-targeted optimizations." are verbatim. |
| AA-AgentPerf article (1538) C15B-18 and article line in C15B-19 | claims_15.md | Verified in part | The page is artificialanalysis.ai/articles/aa-agentperf. It has "In the launch results for DeepSeek V4 Pro, the B300 and GB300 configurations were submitted by NVIDIA," and "that headroom may be greater for the MI355X and H200". The caption "inputs 1K–131K tokens, mean ~27K · outputs median ~150 tokens, P95 ~2K" is verbatim. The tail of the first sentence ("while the H200 and MI355X ... built by Artificial Analysis") was cut by the summariser, which confirmed only the substance. |
| ML.ENERGY 2026 (1548) C15B-26 | claims_15.md | Verified | arXiv abstract: "46 models, 7 tasks, and 1,858 different configurations on NVIDIA H100 and B200 GPUs"; "LLM task type can lead to 25$\times$ energy differences". |
| Mistral C15B-41 | claims_15.md | Verified, quote is composite | The page has the lead-in "...the use of our AI assistant Le Chat for a 400-token response - excluding users' terminals:" followed by bullets "1.14 gCO₂e", "45 mL of water", "0.16 mg of Sb eq". The claims quote joins lead-in and bullets with a colon and "and", so it is a join, not one sentence. Carbone 4 and ADEME text confirmed. |
| Mistral C15B-42 | claims_15.md | Verified | "They also include “upstream emissions” – impacts from manufacturing servers for instance, and not just energy use." and "peer-reviewed by Resilio and Hubblo, two consultancies specializing in environmental audits in the digital industry." |
| Quotes marked "not re-opened" (C15B-13, 25, 28, 34, 35) | claims_15.md | Not verified, not used | The claims file itself marks them unverified and unused in the chapter. |
| Chart llama2_70b_per_accelerator: 48 rows equal tidy.csv | charts/, data/llama2_70b_series/tidy.csv | Verified | Each of the 48 rows matches exactly one Available closed row of data/mlperf_inference/tidy.csv on round, scenario, system tokens/s and per-accelerator value (0 mismatches). Re-running charts/build_chart_data.py left git status clean. |
| Chart cost_per_mtok_utilisation inputs | charts/cost_model_15.yaml | Verified | The model uses 3,888.3 (v5.0 H100 Server) and 12,400.5 (Lenovo v5.1 Server), both equal to tidy.csv and power.csv. The chart plots euro per million tokens computed from these, not tidy.csv rows. |
| Charts hosted_model_output_price and rebound_tokens_electricity | charts/ | Out of scope | They use token_prices and rebound data, not tidy.csv. Unchanged since 9a72468. |

Counts: 28 rows. 23 verified, 4 partly or with a note, 1 group of unverified-and-unused claims. No error found in the chapter text.

Unverified this round: the Google blog quote of 6 Nov 2025, the 9 April 2025 announcement date, the raw 9,650 W Lenovo log average, the rest of the C15B-03 quote after "Precision", and the claims marked "not re-opened".
