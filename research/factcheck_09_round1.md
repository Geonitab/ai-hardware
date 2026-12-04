# Fact-check, Chapter 9 (docs/09_memory.md), round 1

Date: 2026-12-04. Every source in the chapter was re-opened in this session: HTML pages by curl, PDFs and arXiv papers through pdftotext, the Chips Act through the Publications Office's Cellar service (the `bookengine` command is not installed in this environment, so `fetch_eu_law` could not be run; the Cellar resource `publications.europa.eu/resource/celex/32023R1781` was read directly), Ma and Patterson's journal reference through Crossref. Chapter, ledgers (claims_09_a/b) and bibliography fragments were compared with the live text. The chapter was not edited.

Not reachable: jedec.org (HTTP 403 for the HBM4 and LPDDR6 press releases, as in the ledger), counterpointresearch.com (403; source 937 is not cited in the chapter). Sources 903, 904, 937, 938, 946, 960 are in the bibliography fragments but not cited in the chapter text (renumbering will drop them).

Verdicts: MATCH, MISMATCH, OVERSTATED, UNVERIFIABLE. "Ledger" = research/claims_09_*.md.

## A. Findings that need a change

| # | Chapter location | Sentence | Src | Verdict | What the source says | Proposed wording |
|---|---|---|---|---|---|---|
| 1 | "The KV cache and decode", below Table 9.4 | "the evidence does not give DeepSeek-V2's supported context" | 955, 956 | MISMATCH | The abstract and section 1 say DeepSeek-V2 "supports a context length of 128K tokens", and the context tests run to 128K. The config file 956 gives `max_position_embeddings` 163840 (YaRN factor 40 on 4,096). | "DeepSeek-V2 supports 128K tokens ([955]), so the 131,072-token column of Table 9.4 is within its stated context." |
| 2 | Capacity case, "Memory is also becoming more expensive" | "rose 1.35 times from 2023 to 2025 while DDR4 capacity cost fell to 0.54 times" | 963 | OVERSTATED | HBM: 1.35x "from 2023-2025". DDR4: "From 2022-2025, capacity cost shrank to 0.54x and bandwidth cost to 0.45x". The periods differ (ledger C9B-36 has it right). | "...rose 1.35 times from 2023 to 2025, while the cost per GB of DDR4 fell to 0.54 times from 2022 to 2025..." |
| 3 | CXL paragraph | "Its white paper illustrates 768 GB/s in each direction for a x16 link" | 975 | OVERSTATED | Figure 1 is a Bundled Port between host and device; the caption reads "Assuming a x16 link at 128 GT/s, the figure depicts 768 GB/s BW in each direction (1.536 TB/s total)". A single x16 link at 128 GT/s is 16 x 128 / 8 = 256 GB/s raw per direction (derived), so 768 GB/s is the bundled figure, not one link. | "...illustrates 768 GB/s in each direction for a bundled port of x16 links at 128 GT/s (one x16 link is 256 GB/s raw per direction, derived), a raw link rate and not a measured memory bandwidth." |
| 4 | Table 9.3, MI355X row; "Availability" cell | "AMD release of 2025-06-12: broad availability in the second half of 2025" | 932 | OVERSTATED | The release says the rack-scale infrastructure with MI350 Series is "already rolling out ... in hyperscaler deployments such as OCI and set for broad availability in 2H 2025". It states no MI355X capacity or bandwidth (those rest on 931, a 2024-10-10 pre-launch article). Forward-looking in 2025; no later delivery evidence was opened. | "AMD release of 2025-06-12: MI350 Series racks rolling out at hyperscalers, broad availability planned for the second half of 2025; no later delivery evidence opened." |
| 5 | Table 9.3 Rubin row; Products paragraph; Summary | "No delivery count and no independent confirmation was found, so this book records Rubin as announced" | 916, 917, 918 | OVERSTATED (outdated) | 917 (HGX page, live today) says Vera Rubin "is ramping into full production ... shipping Vera Rubin-based systems"; the same page lists a third bandwidth, 130 TB/s for 8 GPUs (16.25 TB/s per GPU, derived), next to 22 TB/s. NVIDIA's newsroom (918) lists a 2026-12-01 item on a "Vera Rubin NVL72 Space Computing Platform". A web search (summaries only, pages not opened by me) points to press reports of shipments to cloud providers in August 2026 (GCN, 2026-08-04) and first samples earlier. "This fall" has passed on 2026-12-04. | Re-check press reports of shipment, and if confirmed state: "NVIDIA states that Vera Rubin systems are shipping (HGX page, 2026-12-04); press reports of deliveries to cloud providers are dated 2026-08; no delivery count was found." Add the 130 TB/s HGX figure to the list of disagreeing numbers. |
| 6 | Table 9.1 paragraph on SRAM | "(E5, which does not say which companies the sentence names)" | 935 | MISMATCH | The article names them: at ISSCC 2025 Intel (18A) and TSMC (N2) detailed SRAM; their densest block is 38.1 Mb/mm2 with a 0.021 um2 cell, a 23 per cent gain for Intel and 12 per cent for TSMC. It concerns N2/18A, not N3E. | "...the densest SRAM block reported by Intel (18A) and TSMC (N2) at ISSCC 2025 was 38.1 Mb/mm2 with a 0.021 um2 cell ([935])." |
| 7 | Europe section | "design objectives ... (Article 5(a)(ii))" and "capabilities to be strengthened ... (Article 5(b)(i))" | 942 | OVERSTATED (minor) | Article 5 is "Content of the Initiative": (a) under operational objective 1, (a)(ii) "extend the design capabilities by fostering ... new types of memory, processors, accelerators or low power chips". (b)(i): "strengthen capabilities in next-generation chip production technologies ... by ... preparing the development of future technology nodes, such as ... heterogeneous systems integration and advanced module assembly and packaging for high, medium or low volumes". The packaging phrase is an example of technologies to prepare. Both quotations are exact. | "Article 5 (content of the Initiative) names, under operational objective 1, 'new types of memory...' (5(a)(ii)), and, under operational objective 2, preparation of future technology nodes such as 'heterogeneous systems integration and advanced module assembly and packaging' (5(b)(i))." |
| 8 | Inline citations, Sources list | "[942, European Union, 2023]" against "European Parliament and Council (2023)" in the list; "[963, Ma & X. and Patterson]", "[934, Patel & D. and Ahmad]", "[975, Benavides & T. and Wagh]" | 942, 963, 934, 975 | MISMATCH (format) | Author labels in the inline form disagree with the list (942) or carry stray initials from a parser (Ma & X., Patel & D., Benavides & T.). | Use "European Parliament and Council, 2023", "Ma and Patterson, 2026", "Patel and Ahmad, 2022", "Benavides and Wagh, 2025", or fix in the bibliography name field. |
| 9 | Bibliography titles | 924, 925 titles | 924, 925 | MISMATCH (minor) | Page headlines: 924 "Samsung Delivers First-Ever Commercial HBM4, Boosting Speeds from 11.7 Gbps to 13 Gbps" (matches); 925 "Samsung Starts Shipping Industry-First HBM4E Samples 3 Months After HBM4 Ramp; Performance Up 20%+" (bibliography has the URL slug: "...three months after HBM4 mass production, performance up over 20%"). | Use the page headline for 925. The notes already admit that 905, 907, 909, 923, 939, 946-948 titles rest on slugs or search results; re-read them from the pages. |
| 10 | Table 9.2 and 9.1 | JEDEC rows (HBM3 905, HBM4 906, LPDDR6 908, GDDR7 907) | 905-908 | UNVERIFIABLE at primary | jedec.org returned 403 again. The trade reproductions say what the chapter says (see B), but the primary text could not be compared. The chapter already says so. | Keep the caveat; a human re-check against jedec.org before print. |
| 11 | Worked example, Table 9.3 | H100 "HBM (type not on page)" | 910 | OVERSTATED (minor) | The H100 page names "188GB HBM3 memory" for the NVL pair; the SXM column lists only "80GB". Not a contradiction. | "HBM3 (named on the page for the NVL variant)". |

## B. Source-by-source comparison

| Chapter location | Sentence (shortened) | Src | Verdict | What the source says | Note |
|---|---|---|---|---|---|
| Table 9.1 SRAM | WSE-3: 44 GB on-chip | 929 | MATCH | "44GB on-chip SRAM"; page dated March 13, 2024 | Page header also shows "Mar 11 2024" as a banner date; the release is 2024-03-13. No bandwidth on the page. |
| Table 9.1, SRAM paragraph | N3E bit cell 0.021 um2 equal to N5 (IEDM 2022) | 934 | MATCH | "During IEDM, TSMC revealed that N3E had a bit-cell size of 0.021 um2, precisely the same as N5" | SemiAnalysis (2022-12-21) is a trade report, E5 is right. |
| Table 9.1 | HBM 141 GB at 4.8 TB/s (H200) to 288 GB at 8 TB/s | 911, 914 | MATCH | H200: 141GB, 4.8TB/s, "Now available."; Blackwell Ultra: 288 GB, 8 TB/s per GPU | |
| Table 9.1 | GDDR7 96 GB at 1,597 GB/s | 919 | MATCH | "96 GB GDDR7", "1597 GB/s", "96GB GDDR7 with ECC" | |
| Table 9.1 | GDDR7 up to 192 GB/s per device | 907 | MATCH | "doubling the bandwidth over GDDR6 to 192GB/s per device" | Site's wording of JEDEC release. |
| Table 9.1 | LPDDR5X up to 480 GB at up to 500 GB/s (GH200) | 970 | MATCH | "Up to 480GB of LPDDR5X", "up to 500GB/s" | |
| Table 9.1 | LPDDR6 standard published 2025-07 | 908 | MATCH | JESD209-6 announced 9 July 2025 (EE Journal dated 10 July) | JEDEC primary 403. |
| Table 9.1 | DDR5: weakness is bandwidth | 963 | MATCH | "weaknesses ... bandwidth for DDR5, capacity for HBM" | |
| Energy paragraph | DRAM access 1 to 2 nJ, "a couple of orders-of-magnitude higher", about 10 pJ; 10 pJ/bit, 0.6 nJ/8 B; 40 nm | 901 | MATCH | Verbatim ("1 to 2nJ ... couple of orders-of-magnitude higher ... (10pJ)"; "10pJ/bit, 0.6nJ/8B"; 40nm 8-core) | |
| Memory wall | FLOPS 3.0x, DRAM 1.6x, interconnect 1.4x per two years; about 20 years | 902 | MATCH | Abstract: 3.0x/2yrs, 1.6 and 1.4 | Compounding checked: 3.0^10 = 59,049; 1.6^10 = 110; 1.4^10 = 29. Figure 1 labels 60,000x, 100x, 30x. |
| Memory wall | "the main performance bottleneck is increasingly shifting to memory bandwidth" | 902 | MATCH | Verbatim in abstract | |
| Memory wall | decoders: BERT and GPT-2 at batch 1; bandwidth "can become" the bottleneck | 902 | MATCH | BERT-Base, BERT-Large, GPT-2; footnote: 8-bit, batch size 1; "can become a major bottleneck for decoder models (at low batch sizes)" | |
| Capacity case | 410x per two years against about 2x; GPU memory divided by six | 902 | MATCH | Fig. 2 caption, verbatim | |
| Memory wall | FP64 FLOPS 80x 2012 to 2022, bandwidth 17x | 963 | MATCH | "NVIDIA GPU 64-bit FLOPS rose by 80X from 2012 to 2022, but bandwidth grew only 17X" | |
| Counter-position | decode inherently sequential, memory bound; prefill parallel, often compute bound | 963 | MATCH | Verbatim | |
| Capacity case | capacity determines the minimum hardware to hold a model | 963 | MATCH | Verbatim | |
| Proposal | high-bandwidth flash is a research proposal | 963 | MATCH | HBF proposed in section on research directions; "10X capacity" | |
| Bibliography | Computer 59(5), pp. 55-64 | 963 | MATCH | Crossref for 10.1109/MC.2026.3652916: volume 59, issue 5, pages 55-64, May 2026. arXiv v3 revised 6 Feb 2026; arXiv itself says only "Accepted for IEEE Computer, 2026". | |
| Memory wall | Williams et al.: off-chip bandwidth often the constraining resource | 966 | MATCH | "off-chip memory bandwidth will often be the constraining resource" (UCB/EECS-2008-134, 2008) | CACM 2009 article; the tech report is 2008. |
| HBM Table 9.2 | HBM3 6.4 Gb/s, 819 GB/s, 4-, 8-, 12-high, 16-high provision, 4 to 64 GB | 905 | MATCH | Verbatim; article dated 2022-01-28 | |
| HBM Table 9.2 | HBM4 8 Gb/s, 2048-bit, 2 TB/s, 4- to 16-high, 24 or 32 Gb, 64 GB | 906 | MATCH | Verbatim; JESD270-4, StorageNewsletter 2025-04-17 | JEDEC primary 403. |
| HBM Table 9.2 | HBM3E: SK hynix 9.6 Gb/s, 1.23 TB/s, 24 to 36 GB, 8-, 12-high; Micron more than 1.2 TB/s | 922, 921 | MATCH | Verbatim | |
| HBM Table 9.2 | HBM4: Micron over 11 Gb/s, more than 2.8 TB/s, 36 GB 12-high, "high-volume production" | 921 | MATCH | "in high-volume production of HBM4 36GB 12H ... Over 11 Gb/s ... greater than 2.8 TB/s"; footnote: "internal Micron testing" | Undated page, as stated. |
| HBM Table 9.2 | HBM4: SK hynix 11.0 Gb/s, 2.8 TB/s, 24 to 48 GB, 8-, 12-, 16-high | 922 | MATCH | Verbatim | |
| HBM Table 9.2 and Trends | SK hynix 12-layer mass production per press 2026-08-24; Hot Chips 2026-08-23; 16-layer in qualification | 923 | MATCH | Published Aug. 24, 2026; "announced Sunday (local time)" at Hot Chips; 23 August 2026 is a Sunday | Date of the talk is inferred from "Sunday"; say so. |
| HBM Table 9.2 | Samsung 11.7 Gb/s up to 13, up to 3.3 TB/s, 12-layer 24 to 36 GB, mass production 2026-02-12, 16-layer 48 GB planned | 924 | MATCH | Verbatim; TrendForce dated 2026-02-12 | Derived: 11.7 x 2048 / 8 = 2.995 TB/s; 13 gives 3.328 TB/s. Arithmetic correct. The article also says SK hynix showed 16-Hi HBM4 at CES 2026 at 10 GT/s, below the 11.0 Gbps on SK hynix's page; not used in the chapter. |
| HBM Table 9.2 | HBM4E samples 2026-05, 14 Gb/s to 16, up to 3.6 TB/s, 12-layer 48 GB, sampling only | 925 | MATCH | Verbatim; dated 2026-05-29 | |
| After Table 9.2 | JEDEC relaxed nominal package thickness 775 micrometres for 12- and 16-high HBM4 | 909 | MATCH | Verbatim; the article relays ZDNet | Chapter says "TrendForce reports"; it relays ZDNet, grade E5 right. |
| Table 9.2 reading | 2 TB/s against 0.819 TB/s = 2.4; 2.8 against 1.2 to 1.23 = about 2.3 | 906, 905, 921, 922 | MATCH | 2.44; 2.28 to 2.33 | Micron itself says "2.3 times". |
| Table 9.3 H100 | 80 GB, 3.35 TB/s; NVL 94 GB, 3.9 TB/s; 1,979 TFLOPS BF16 with sparsity | 910 | MATCH | Table: 80GB / 94GB; 3.35TB/s / 3.9TB/s; BF16 1,979; asterisk "With sparsity" | Page prose says "3 TB/s", table 3.35. Ridge 989.5 / 3.35 = 295 correct. |
| Table 9.3 H200 | 141 GB, 4.8 TB/s, "Now available" | 911 | MATCH | Verbatim | |
| Table 9.3 B200 | 1,440 GB, 64 TB/s per system; 8 GPUs; 180 GB and 8 TB/s per GPU derived | 912 | MATCH | "8x NVIDIA Blackwell GPUs ... 1,440 GB total, 64 TB/s HBM3e bandwidth" | |
| Table 9.3, 9.6 | GB200 NVL72: 13.4 TB, 576 TB/s; 372 GB, 16 TB/s; 17 TB LPDDR5X at 14 TB/s; 480 GB at 512 GB/s; sign-up note | 913 | MATCH | Verbatim; "Sign up to hear when NVIDIA Blackwell becomes available." | 13.4 TB / 72 = 186 GB (derived). Ratios 31 : 1 and 41 : 1 correct. |
| Table 9.3 | Blackwell Ultra 288 GB, 8 TB/s; 3.6x capacity, 2.4x bandwidth over H100; blog 2025-08-22; "corrects its own stack count" | 914 | MATCH | Verbatim; "updated on 9/24/25 to correct Figure 1 and the HBM configuration section to show the proper 12 HBM stacks instead of 8" | The text still reads "Eight 12-Hi stacks" in the HBM configuration line; the blog is internally inconsistent after the correction. |
| Table 9.3 | GB300 NVL72 page "Available Now" | 915 | MATCH | Verbatim | |
| Table 9.3 | Rubin NVL72: 288 GB, 19.2 TB/s per GPU; 20.7 TB and 1,400 TB/s per rack; "Available Now" | 916 | MATCH | Verbatim | See finding 5 on status. |
| Table 9.3 | HGX page 22 TB/s | 917 | MATCH | "288 GB HBM4 / 22 TB/s" (Network World 933 also quotes Rubin at 22 TB/s) | See finding 5. |
| Table 9.3, Trends | Release of 2026-05-31: "starting this fall" | 918 | MATCH | "Production shipments of Vera Rubin are set to begin starting this fall." Dated May 31, 2026 | |
| Table 9.3 | Grace CPU Superchip 240, 480, 960 GB; up to 1,024 GB/s (768 at 960 GB) | 920 | MATCH | Verbatim | |
| Table 9.3 | MI325X 256 GB, 6 TB/s, production shipments Q4 (2024), press of 2024-10-10 | 930 | MATCH | "on track for production shipments in Q4" | The Register; grade E5 right. |
| Table 9.3 | MI355X 288 GB, 8 TB/s | 931 | MATCH | "288GB HBM3E and 8TB/s"; dated 10 October 2024 | See finding 4 for availability. |
| Table 9.3 | MI455X 432 GB, up to 23.3 TB/s, shipping from end of Q3 2026 | 933 | MATCH | Verbatim; Network World 2026-08-03; "volume ramping through Q4 and into H1 2027" | Chapter correctly says delivery not verified. |
| Table 9.3 | TPU7x 192 GiB, about 7.37 TB/s; GA 2026-03-31 | 927, 928 | MATCH | "192 GiB ... approximately 7.37 TB/s"; release note dated March 31, 2026: "TPU7x is generally available (GA)"; preview 2025-11-24 | |
| Reading times | 23.9, 29.4, 36.0, 22.5, 15.0, 13.1 ms; 1,400/72 = 19.4 | 910-917 | MATCH | Recomputed: 23.88, 29.38, 36.0, 22.5, 15.0, 13.09, 19.44 | |
| KV cache | cache loaded from off-chip memory for each token | 951 | MATCH | "load this KV cache from off-chip memory once for every token generated" | |
| Pope paragraph | 500B+ MHA, batch 512, context 2,048: cache 3 TB, three times the parameters; weight load dominates at small batch; core "essentially idle" | 951 | MATCH | Verbatim | PaLM uses multiquery: stated. |
| vLLM paragraph | 800 KB per token (2 x 5,120 x 40 x 2 B); 1.6 GB per 2,048-token request | 952 | MATCH | Verbatim | 800 KB is 800 KiB = 819,200 B; the chapter's own cross-check (1.68 GB) is correct. |
| vLLM paragraph | close to 30 per cent on a 40 GB A100; only 20.4 to 38.2 per cent; 2 to 4 times throughput | 952 | MATCH | Fig. 1: A100 40GB, 65 per cent weights, close to 30 per cent request state; "20.4% - 38.2%"; "2-4x" | |
| Attention variants | MQA: incremental decoding slow owing to memory-bandwidth cost | 958 | MATCH | Verbatim in abstract | |
| Attention variants | GQA quality close to MHA at speed comparable to MQA (T5) | 957 | MATCH | Abstract | |
| Attention variants | Llama 3: GQA with 8 KV heads in 8B, 70B, 405B | 953 | MATCH | Table 3: Key/Value Heads 8, 8, 8; text: "to reduce the size of key-value caches during decoding" | |
| Worked example | 70B: 80 layers, 8,192, 64 heads, 8 KV heads | 954 | MATCH | config.json (unsloth copy) | Copy, not Meta's gated file; stated. |
| Table 9.4 | 405B: 126 layers, 16,384, 128 heads, 8 KV heads; 516,096 B per token; 67.65 GB | 953 | MATCH | Table 3; recomputed 516,096 and 67.65 GB | |
| Table 9.4 | DeepSeek-V2: 60 layers, (512 + 64) x 60 = 34,560; MHA 2 x 128 x 128 x 60 = 1,966,080; 1.76 per cent; 56.9x; 9.06 GB, 515.4 GB | 955, 956 | MATCH | Config: kv_lora_rank 512, qk_rope_head_dim 64, 60 layers, 128 heads, v_head_dim 128; formula (d_c + d_h^R) l | Recomputed. See finding 1 for context. |
| After Table 9.4 | 93.3 per cent reduction against DeepSeek 67B; 6-bit average cache quantisation | 955 | MATCH | Abstract; "into 6 bits on average" | |
| After Table 9.4 | KIVI: 2.6x lower peak memory, up to 4x larger batch, 2-bit, Llama-2-7B, one A100 80 GB | 959 | MATCH | Verbatim | |
| Worked example | arithmetic: 320 KiB per token; 2.68, 10.74, 42.95 GB; 11, 46, 186 sequences; 5.2, 17.6, 22.9 ms; 43.8 and 481 tokens/s; 23.9 ms, 41.9 and 7,800; 6.8 ms and 146; ratio 16; 3.4x | 910 | MATCH | Recomputed to the stated precision | Nordvik example: 429.5 + 140 = 569.5 GB, 21.3 ms: correct. |
| Capacity case | ZeRO-Infinity: three years, over 1,000x, GPU memory 5x (16 to 80 GB) | 968 | MATCH | Verbatim | "2018 to 2021" is the chapter's reading, not in the abstract. |
| Capacity case | LMCache: "far exceeding the capacity of GPU memory" | 961 | MATCH | Verbatim | |
| Capacity case | Moonshot: local DRAM capacity supports only up to 50 per cent of the theoretical cache hit rate | 962 | MATCH | Verbatim (section 5.3) | |
| Capacity case | Epoch: HBM 63 per cent in Q4 2025 | 940 | MATCH | "Memory: HBM stacks"; 63 per cent (range 60-67); posted May 21, 2026 | Also 52 to 63 and packaging 19 to 15: match. |
| Counter-position | H100: over 50 per cent of attention-kernel cycles stalled; OPT-1.3B, 2.7B, Llama-2-7B, 13B | 964 | MATCH | "over 50% of the attention kernel cycles stalled due to data access delays for all tested models"; H100 (64GB HBM2 per the paper's setup line) | Authors are the BSC, UPC and IBM Research group; "independent" means independent of the hardware vendor. v2 only. |
| Counter-position | Llama-2-7b on A6000, all decode computations memory-bound | 965 | MATCH | "in the decode stage, all computations are memory-bound" | |
| Tiering | 4 TB/s vs 500 GB/s = 8 : 1; NVLink-C2C 900 GB/s, 7x PCIe Gen5; 96 GB HBM3 or 144 GB HBM3e at 4.9 TB/s | 970 | MATCH | Verbatim | 4.9 TB/s gives 9.8 : 1 for the HBM3e variant; the chapter's "8" uses the HBM3 variant, fine. |
| Tiering | One 128K sequence: 10.7 ms from HBM3 at 4 TB/s, 85.9 ms at 500 GB/s | derived | MATCH | Recomputed | |
| Tiering | LMCache up to 15x on multi-round QA and document analysis | 961 | MATCH | Abstract | |
| Tiering | Mooncake 59 to 498 per cent; Kimi 115 per cent (A800), 107 per cent (H800) | 962 | MATCH | Verbatim | |
| CXL | Pond: up to 25 per cent stranded DRAM; 7 per cent lower DRAM cost, 1 to 5 per cent; pools of 8 to 16 sockets; emulated latency | 969 | MATCH | Verbatim | |
| CXL | CXL 3.0: 2022-08-02, 64 GT/s; CXL 4.0: 2025-11-18, 128 GT/s | 973, 941 | MATCH | Verbatim | |
| CXL | CMM-D MD220 CXL 2.0, PCIe 5.0, 128 and 256 GB; MD310 CXL 3.2, PCIe Gen 6, up to 72 GB/s | 977 | MATCH | Verbatim; MD310 capacity on the page is 256 GB | Chapter gives no MD310 capacity; no error. |
| CXL | Samsung white paper June 2026: about 92 per cent of DRAM at TP 8; eight RTX PRO 6000; custom kernel; modified LMCache; no interleaving in switch environments | 976 | MATCH | Verbatim | |
| NVMe | FlexGen 1 token/s, OPT-175B, one 16 GB GPU, 4-bit, effective batch 144 | 967 | MATCH | Abstract | |
| NVMe | ZeRO-Infinity: fine-tune trillion-parameter models on a single DGX-2 node | 968 | MATCH | Abstract | |
| Packaging | TrendForce Q3 2026 DRAM shares 37.8, 28.7, 20.6; 87.1 together | 936 | MATCH | Verbatim; 37.8 + 28.7 + 20.6 = 87.1 | Total DRAM, not HBM: stated. |
| Packaging | Micron: agreements for the vast majority of calendar 2027 HBM bit supply, significant price increases | 926 | MATCH | Verbatim | |
| Packaging | Epoch: packaging down from 19 to 15 per cent | 940 | MATCH | Verbatim | |
| Packaging | CoWoS gap about 20 to about 10 per cent by end of 2026, relayed from a Taiwanese newspaper | 939 | MATCH | "According to Economic Daily News ... from around 20% currently to about 10% by the end of 2026" | TrendForce 2026-06-15. |
| Trends | Micron: HBM bit shipments grow faster than conventional DRAM through 2028; Singapore HBM packaging output early 2027 | 926 | MATCH | Verbatim | |
| Trends | Ma and Patterson's high-bandwidth flash: no shipping product | 963 | UNVERIFIABLE | The paper proposes HBF (citing a SanDisk announcement); "no shipping product" is the chapter's own negative | Mark as the book's own finding. |
| Europe | Chips Act 2.0 adopted as proposal 2026-06-03; procedure 2026/0139(COD); no mention of memory or packaging | 943, 944 | MATCH | Commission page dated 03 June 2026; OEIL lists 2026/0139(COD) | Full proposal text not opened (stated). |
| Europe | NanoIC: 2024-01-01 to 2028-12-31, EUR 551,778,479, EU EUR 448,006,739.89; SOT-MRAM, eDRAM, 3D-DRAM; die-to-wafer hybrid bonding | 945 | MATCH | Verbatim (CORDIS, 101183277) | |
| Europe | FAMES inaugurated, 2026-01-30; EUR 830 million; 11 partners in 8 countries; five technologies | 947 | MATCH | Verbatim | |
| Europe | CEA-Leti and Fraunhofer plan to extend work on OxRAM, FeRAM, MRAM, FeFETs | 948 | MATCH | Press release June 24, 2024 | |
| Europe | JUPITER: 5,884 nodes, four GH200 each; 96 GB HBM3 at 4 TB/s; 120 GB LPDDR5X at 500 GB/s; | 978 | MATCH | Verbatim; last updated 26 June 2026 | |
| Europe | Chips Act text, Article 5(a)(ii) and 5(b)(i), quotations | 942 | MATCH (quotes) | Exact; see finding 7 for framing | |
| Intro, summary | "no European HBM producer appears in the evidence" | all | UNVERIFIABLE | A negative; the chapter already marks it as not verified | |
| Table 9.3, other | "NVIDIA RTX PRO ... Not stated" availability | 919 | UNVERIFIABLE | Page undated; no availability statement found | |

## C. Counts

Findings in A: MISMATCH 3 (items 1, 6, 8; plus 9 minor), OVERSTATED 6 (2, 3, 4, 5, 7, 11), UNVERIFIABLE 1 (10).
Section B rows: MATCH 83 (rows counting grouped claims as one), UNVERIFIABLE 3, no other verdicts.

## D. Check list for the writer

1. Item 1 (DeepSeek-V2 context) and item 6 (Moore) contradict the live sources: fix first.
2. Item 3 (CXL 768 GB/s) and item 5 (Rubin status) change what a reader would conclude.
3. Item 2, 4, 7, 8, 9, 11 are wording and citation form.
4. Ledger corrections: C9A-41 is precise (rack-scale), the chapter is looser; C9B-36 is precise, the chapter merged the periods; C9B-48 repeats the ambiguous caption.
5. Before print: JEDEC primary pages (905-908), the unsloth copy of the Llama config against Meta's gated repository, and the full text of the Chips Act 2.0 proposal.
