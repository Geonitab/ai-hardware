# Open issues, Chapter 14 (as of 2026-12-04)

Everything below was unverifiable in the research round, was dropped from the chapter, or is stated in the chapter with its limitation. Source numbers are the final numbers of `research/bibliography_14.md` unless marked "not cited".

## Ledger inconsistency

- C14A-27 (Mooncake, source 1406): the ledger gives an average of 8,590 input and 182 output tokens and "ratio about 720". 8,590 / 182 is about 47. The chapter states the two averages only and no ratio. Re-open the paper to settle whether one of the averages or the ratio is wrong.

## AMD (could not be verified at AMD)

- AMD product pages (MI300X, MI325X, MI355X, MI400, Helios) returned HTTP 503. Not verified at AMD: MI355X 8 TB/s and its FP4 and FP8 peaks; MI300X 5.3 TB/s (capacity 192 GiB only from the ROCm table, source 1452); MI455X and MI400 bandwidth (19.6 against 23.3 TB/s in different search snippets); any ship date; MI355X general availability; AMD's MLPerf v6.0 claims (1M tokens per second on 87 GPUs, parity with B200 in Interactive), which were seen in search snippets only.
- The MI325X row (C14B-39, The Register, not cited) rests on a press report of vendor statements and is not used. The chapter gives AMD capacity only (E3) and the announced Helios rack (source 1453, no date).
- LUMI-AI uses AMD Instinct MI430X (source 1446): no specification was opened.

## Products: status not established

- Rubin CPX: announced (September 2025, "expected end of 2026"); press reports its removal from the roadmap; NVIDIA has not confirmed either. Whether it shipped: no source found. A reported statement that the idea may return with a later generation was not opened.
- Groq 3 LPX: "in full production" (2026-08-24); no general-availability date or price; Nebius named as first adopting cloud. Process node (Samsung 4 nm) and ship quarter come from press only and are not used.
- Vera Rubin NVL72: the NVIDIA page reads "Available Now"; the Nebius letter says first systems were live ahead of customer deployments. Volume deliveries unproven. HBM4 bandwidth: 19.2 TB/s (NVIDIA page, used) against 22 TB/s (Tom's Hardware).
- Ironwood (TPU7x): general availability announced 2025-11-06; exact date not located. "First TPU designed for inference" seen in search results only.
- SambaNova SN50: shipment unconfirmed (press: second half of 2026; a November 2026 order of 10,000 RDUs seen in search snippets only). Memory bandwidth, power and availability not stated by SambaNova (the product page is source not cited; its further specifications are not used).
- Cerebras: CS-4 shipping date ("this quarter", no date) and CS-4 specification (43.2 PB/s, "up to 30x faster inference", baseline unnamed; O-18) not used. The Cerebras and Trainium disaggregation on Amazon Bedrock is announced, availability not verified. A claimed "1,000 to 2,000 times" memory-bandwidth advantage and a 5 times throughput gain are undefined and not used.
- Etched, d-Matrix Raptor and Corsair "full production", Qualcomm AI200 and AI250 availability, Intel Crescent Island sampling status (and a 480 GB configuration seen in search results): unverified; Etched and Gaudi 3 rows (C14B-46, C14B-43) are not cited.
- NVIDIA's "more than 1,000 Vera Rubin racks a month": search snippet, no primary source.
- Groq's own first-generation LPU specification (230 MB SRAM, 80 TB/s): not confirmed on Groq's page; not used.

## Evidence not found

- Independent (E1) per-phase measurements on TPUs, Trainium and other custom ASICs: none found. The TPU row of the table rests on Google's own PaLM results (E4) and specifications (E3).
- A head-to-head comparison of chunked prefill against disaggregation: none found (Sarathi-Serve defers it to future work). No source measures a workload where disaggregation loses.
- Speculative decoding at the large batch sizes of high-throughput serving: no source in the ledger.
- Artificial Analysis measurement of Gemma 4 31B on Groq 3 LPX: the primary page was not found; the figures come from NVIDIA's technical blog and Tom's Hardware. Artificial Analysis provider-page speeds for Groq and SambaNova were seen in search snippets of moving live pages and are not used.
- Per-model token totals per task for o1, o3, R1 and others (Epoch, Artificial Analysis): only the Epoch ratio of 10 to 20 times for one model family was recorded. OpenAI o1 and o3 chain-of-thought lengths were not researched in a primary document. The Artificial Analysis methodology page was read for the first 100,000 of 206,537 characters.
- SemiAnalysis InferenceX (about USD 0.02 against USD 0.09 per million tokens, Blackwell against Hopper, GPT-OSS-120B): quoted on NVIDIA pages; the primary dashboard was not opened. A candidate E1 source for Chapter 15.
- DeepSeek-V3 throughput, price per token or margin: not in the technical report's deployment section.
- Tokens per second, joules per token and euro per million tokens: deliberately not recorded in Chapter 14; Chapter 15 holds them.
- Xeon 6 inference: Intel's own claims (AMX, MRDIMM, a 100 ms TPOT comparison) seen in search results only; the Lenovo paper gives TTFT and tokens per second per user but no TPOT and no measured power. Its tokens-per-kWh figures (TDP basis) are left to Chapter 15. No NPU serving evidence was gathered (Chapter 7).
- Venues of FlashAttention (NeurIPS 2022), SGLang (NeurIPS 2024), Chen et al. 2023 and Mooncake (FAST 2025) were not shown on the arXiv pages opened; cited as arXiv versions. Pope et al. (MLSys 2023) was confirmed through a search result only.
- Llama 3 head dimension: not published in the paper; 128 is derived (E5). A third-party mirror of the 3.1 70B configuration showed 80 layers, 8 key-value heads, 64 heads and hidden size 8,192 and no head-dimension field; the official configuration was gated.

## Law, residency and public programmes

- Status of the EU-US Data Privacy Framework in December 2026 and of the appeal against T-553/23 (reported filed 2025-10-31, case C-703/25 P in search results): only secondary reports seen; not stated in the chapter beyond the position of 2025-09-15.
- EDPB Guidelines 05/2021 (remote access from a third country as a transfer): not opened. IMY and DIGG guidance on third-country location of public-sector AI inference: none opened (the IMY 2022 report on cloud use is about survey findings). Prop. 2022/23:97 (the bill behind OSL 10:2 a): cited by eSam, not opened.
- Cloud and AI Development Act: Council compromise work (10 November 2026) and an adoption target of the fourth quarter of 2027 appear in search snippets only (Council documents ST-15300-2026 and ST-16007-2026 not opened); the chapter gives no adoption date. EUCS: not adopted as of the June 2026 proposal; later status not confirmed.
- Sovereign Cloud Framework: the eight categories and SEAL-1 to SEAL-3 definitions beyond those quoted are not confirmed verbatim; the Framework is not stated to bind national bodies.
- Hardware of the Mimer AI Factory (any GPU count or model; a social-media claim of 400 GB200 GPUs is not recorded), the JUPITER AI Factory specification, and whether any AI Factory offers an inference service with latency commitments: not found.
- AI Gigafactories call: the 12 November 2026 deadline in the launch notice is superseded by the call page (Lot 2 on 30 December 2026, Lot 1 on 4 February 2027); the "three to four times" processor threshold is a paraphrase and is not used.
- No numeric latency requirement for a public service, and no user-perceived-latency standard, was searched for or found. The chapter says only that none was found in the sources opened.
- AI Act Annex XI cannot be read with `fetch_eu_law get` (no annex option); it was read in the Official Journal XHTML from Cellar. Article 111(2), the Annex III dates and Regulation (EU) 2026/1744 as read in the consolidated text of 2026-07-27: re-check at the next consolidation.

## Sources recorded but not cited, and rows not used

- Not cited (no number): Groq's licence announcement (C14B-01), The Register on MI325X (O-4), AWS Trainium2 announcement (O-6), Intel Gaudi 3 white paper (O-8), Etched website (O-11), NVIDIA DGX B200 and H100 pages (O-16, O-17), Cerebras CS-4 page (O-18), SambaNova SN50 product page (O-2). The licence price of about USD 20 billion is press-reported only (C14B-02, Tom's Hardware, E5) and is not stated.
- Rows C14B-01 to C14B-03, C14B-39, C14B-41, C14B-43 and C14B-46 are in `research/claims_14.md` marked "not used".

## Cross-chapter duplicates for the integrators

- The Chapter 15 fragments contain sources with the same address as Chapter 14 sources: 1507 (= 1449 MLPerf rules), 1517 (= 1435 MLPerf Inference v6.0 results), 1544 (= 1419 H200), 1545 (= 1418 GB200 NVL72), 1568 (= 1426 Vera Rubin NVL72). `renumber_sources --apply` merges them.
- The reserved range 1401 to 1499 is used for 1401 to 1459 (59 sources); 1460 to 1499 are free.
