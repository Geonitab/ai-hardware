# Fact-check, Chapter 9 (docs/09_memory.md), round 3

Date: 2026-12-04. Chapter state: after revision round 2. Method: every source below was re-opened live today (HTML by curl, PDFs and arXiv by pdftotext). The Chips Act was read from the Official Journal text served by the Publications Office (Cellar, `publications.europa.eu/resource/cellar/05b5a9f7-...`, XHTML, English), because the `bookengine` command is not installed here and `fetch_eu_law` could not be run. Arithmetic of Tables 9.4 to 9.7, the worked example and the new Rubin rows was recomputed in Python. The chapter was not edited.

Not reachable today: jedec.org (HTTP 403, as in round 2).

Verdicts: MATCH, MISMATCH, UNVERIFIABLE, OVERSTATED.

## 1. Round 2 items, status now

| Location | Sentence | Src | Verdict | What the source says | Proposed wording |
|---|---|---|---|---|---|
| Products paragraph, Table 9.3 Rubin cell (R2 A5/B1) | "a banner on the HGX page repeats the headline of the 2026-05-31 release and says server makers are 'manufacturing at scale and shipping Vera Rubin-based systems' ... Its subject is the supply chain, and it is a teaser" | 917, 918 | MATCH (fixed) | HGX banner, verbatim: "ramping into full production, with Taiwan's top server makers and global supply chain leaders manufacturing at scale and shipping Vera Rubin-based systems". The release (918, May 31, 2026) has "are manufacturing Vera Rubin-based systems at scale" and "Production shipments of Vera Rubin are set to begin starting this fall". Footnote "HGX B300 and HGX B200 shipping now" names Blackwell only. | None. |
| Same (R2 B3) | "No delivery count was found ... relays one customer statement, CoreWeave's to Bloomberg, which was not opened" | 950 | MATCH (fixed) | "CoreWeave, one of the first cloud providers to receive the hardware, told Bloomberg that its NVL72 racks are delivering ten times the token output of the previous generation." No delivery count. | None. |
| Trends, *Expected* (R2 B9) | "HBM4E in production, for which Samsung gives no date and a trade report relays a Micron statement that its first HBM4E ramp is targeted for 2027 (E5, relayed)" | 925 | MATCH (fixed) | "Micron said its first HBM4E product will follow JEDEC standards, with mass production ramp-up targeted for 2027, according to STOCK Analysis"; Samsung "in line with client-specific timelines". | None. |
| Sources 38 and inline label (R2 A8) | "[942, European Union, 2023]" and "European Union (2023)" in Sources | 942 | MATCH (fixed) | Label and Sources entry now agree. | None. |
| Sources 22, 35, 42 (R2 A9) | Titles of 923, 938, 947 | 923, 938, 947 | MATCH (fixed) | 923 page title "SK hynix says HBM4 12-layer chips in mass production, 16-layer in qualification"; 938 "Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, SK hynix Labor Talks Add a Twist"; 947 og:title and h1 "FAMES, a strategic pilot line serving Europe's technological sovereignty". | None. |
| Tables 9.1, 9.2 JEDEC rows (R2 A10) | JESD238, JESD270-4, GDDR7, LPDDR6 figures | 905-908 | UNVERIFIABLE at primary | jedec.org 403. The four trade reproductions agree with the chapter: HBM3 "6.4 Gb/s, equivalent to 819 GB/s", "4GB (8Gb 4-high) to 64GB (32Gb 16-high)", "4-high, 8-high and 12-high ... provision for ... 16-high"; HBM4 "up to 8Gb/s across a 2048-bit interface ... up to 2TB/s", "4-high, 8-high, 12-high and 16-high ... 24Gb or 32Gb", "64GB (32Gb 16-High)"; GDDR7 "192GB/s per device"; LPDDR6 release 2025-07-09 (EE Journal 2025-07-10). | Keep the caveat "re-check against the standards before print". |
| Round 2 items 1 to 4, 6, 7, 11 | DeepSeek 128K and 163,840; 1.35 and 0.54 times; 768 and 256 GB/s; MI355X availability; 38.1 Mb/mm2; Chips Act articles; H100 NVL "HBM3" | 955, 956, 963, 975, 932, 935, 942, 910 | MATCH | Re-read live, unchanged. | None. |

## 2. New or changed claims of round 2

| Location | Sentence | Src | Verdict | What the source says | Proposed wording |
|---|---|---|---|---|---|
| Ledger C9A-69; Tiering paragraph | "389 GB/s per Grace CPU (14 TB/s over the 36 Grace CPUs the page lists, derived)" | 913 | MATCH | "The NVIDIA GB200 NVL72 connects 36 Grace CPUs and 72 Blackwell GPUs"; spec table "Configuration 36 Grace CPU / 72 Blackwell GPUs"; "17 TB LPDDR5X / 14 TB/s"; superchip "Up to 480 GB LPDDR5X / Up to 512 GB/s". 14,000 / 36 = 388.9. | None. |
| Ledger C9A-70; Europe | "the articles read (1, 5, 13 and 14) name no DRAM or HBM production capacity" | 942 | MATCH | Official Journal text searched in full: "DRAM" and "high bandwidth" occur nowhere. "memory" occurs three times: Article 5(a)(ii) ("new types of memory"), Article 2 definition of chip ("typically taking the form of memory, logic, processor ..."), and an innovation criterion ("integration of new functionalities, such as artificial intelligence (AI), memory capacity or other"). None names production capacity for memory. | None. |
| Europe, first paragraph | Article 5 wording: operational objective 1 and 5(a)(ii) "new types of memory, processors, accelerators or low power chips"; operational objective 2 and 5(b)(i) "heterogeneous systems integration and advanced module assembly and packaging" | 942 | MATCH | Verbatim in the Official Journal. 5(a) "under its operational objective 1": (ii) "extend the design capabilities by fostering innovative developments, such as open-source processor architectures ..., new types of memory, processors, accelerators or low power chips". 5(b) "under its operational objective 2": (i) "preparing the development of future technology nodes, such as leading-edge nodes, fully depleted silicon on insulator technologies, new semiconductors materials or heterogeneous systems integration and advanced module assembly and packaging for high, medium or low volumes". | None. |
| Europe, first paragraph | "three measures: the Chips for Europe Initiative, criteria for first-of-a-kind production facilities and open EU foundries (Articles 13 and 14), and a mechanism for monitoring and crisis response (Article 1(1))" | 942 | MATCH | Article 1(1)(a) the Initiative; (b) "criteria to recognise and to support integrated production facilities and open EU foundries that are first-of-a-kind"; (c) "coordination mechanism ... for mapping and monitoring ... as well as crisis prevention and response". Article 13 "Integrated production facilities", Article 14 "Open EU foundries" exist. The operative crisis provisions are in later articles, not 1(1); the sentence cites the list of measures, which is correct. | None. |
| Table 9.5 Rubin HGX NVL8 row | 130 TB/s for eight, 16.25 each; 15.9 ms; 2,822 tokens/s per node; 45 and 720 sequences | 917 | MATCH | HGX page: "2 TB HBM4 / 130 TB/s" (NVL8 board), "288 GB HBM4 / 22 TB/s" per GPU, "2.1x more memory bandwidth at 130 TB/s". Recomputed: 45 sequences, (140 + 45 x 42.95) / 130 = 15.94 ms, 45 / 0.01594 = 2,822; 8K: 720 sequences, 15.94 ms. | None. |
| Table 9.5 Rubin 19.2 TB/s row | 153.6 TB/s, 13.5 ms, 3,335 tokens/s | 916 | MATCH | NVL72 page: "288 GB HBM4 / 19.2 TB/s" per GPU; "20.7 TB HBM4 / 1,400 TB/s" rack; "Available Now". 8 x 19.2 = 153.6; 13.49 ms; 3,335. | None. |
| Table 9.3 Rubin row; Products paragraph | 22 TB/s per GPU and 130 TB/s for eight; read times 17.7, 15.0 and 13.1 ms | 916, 917 | MATCH | Recomputed 288 / 16.25 = 17.72; 288 / 19.2 = 15.0; 288 / 22 = 13.09. Also 11.8 ms at 22 TB/s for the node floor (11.78). | None. |
| Products paragraph | "its blog of 2026-07-21 says NVL72 production is ramping with racks running at five named partners (E4)" | 839 | MATCH | "Vera Rubin NVL72 production is ramping up with racks running at partners CoreWeave, Google Cloud, Microsoft Azure, Oracle Cloud Infrastructure and Nebius." Page dated July 21, 2026. | None. |
| Products paragraph | "a trade report of 2026-08-04 says NVIDIA told reporters on 2026-07-21 that systems were shipping to named customers" | 950 | MATCH | "On July 21, NVIDIA confirmed ... Ian Buck ... telling reporters ... that systems are now shipping to customers including OpenAI, CoreWeave, Google Cloud, Microsoft Azure, Meta, and Dell." Dated August 4, 2026. | None. |
| Products paragraph; release quotation | "set to begin starting this fall" | 918 | MATCH | Exact: "Production shipments of Vera Rubin are set to begin starting this fall." Page dated May 31, 2026. | None. |
| Products paragraph (last sentences); Summary | "this book records Rubin as shipping by NVIDIA's own account (the dated blog and the relayed briefing)"; Summary: "NVIDIA is reported, in a dated briefing and a blog, to say that Rubin systems are shipping" | 839, 950 | OVERSTATED (minor) | Only the relayed briefing (950) uses "shipping". The blog (839) says "production is ramping up with racks running at partners" and "Vera Rubin is here"; the word "shipping" does not occur in it. | Products: "by NVIDIA's own account (the relayed briefing says systems are shipping; the dated blog says racks are running at five partners)". Summary: "NVIDIA is reported to say, in a briefing relayed by a trade outlet, that Rubin systems are shipping, and says in a blog that racks are running at five partners, without a delivery count". |
| Ledger C9A-71 (HBM4E production, Micron 2027) | see above | 925 | MATCH | See section 1. | None. |
| Ledger C9A-72 (CoreWeave second-hand) | see above | 950 | MATCH | See section 1. | None. |
| Worked example, step 2 and Table 9.4 | 800 KiB (819,200 B); 1.68 GB for 2,048 tokens; "1.6 GB" | 952 | MATCH | Paper: "1.6 GB" for 2,048 tokens of OPT-13B; 2 x 5,120 x 40 x 2 = 819,200 B. | None. |
| Trends | "so on or before that date" for the Hot Chips statement | 923 | MATCH | "Published: Aug. 24, 2026"; "announced Sunday (local time) at the Hot Chips conference". | None. |

## 3. Table cells, Tables 9.1 to 9.8, re-checked against the live source

| Table | Cells checked | Src | Verdict | Note |
|---|---|---|---|---|
| 9.1 | WSE-3 44 GB, 2024-03-13; 38.1 Mb/mm2, 0.021 um2 (ISSCC 2025); N3E 0.021 um2 equal to N5 (IEDM); H200 141 GB at 4.8 TB/s; Blackwell Ultra 288 GB at 8 TB/s; RTX PRO 6000 96 GB at 1,597 GB/s (page "1597 GB/s"); GDDR7 192 GB/s; GH200 480 GB at 500 GB/s; LPDDR6 2025-07 | 929, 935, 934, 911, 914, 919, 907, 970, 908 | MATCH | 934: "TSMC revealed that N3E had a bit-cell size of 0.021 um2, precisely the same as N5". |
| 9.2 | All rows (JEDEC floor figures via trade reproductions; Micron over 11 Gb/s, more than 2.8 TB/s, 36 GB 12H, HBM3E more than 1.2 TB/s; SK hynix 9.6 Gb/s / 1.23 TB/s / 24-36 GB / 8,12Hi and 11.0 Gb/s / 2.8 TB/s; Samsung 11.7 to 13 Gb/s, 3.3 TB/s, 24 to 36 GB, 48 GB, 2026-02-12; HBM4E 14 to 16 Gb/s, 3.6 TB/s, 48 GB; 775 micrometres) | 905, 906, 921, 922, 923, 924, 925, 909 | MATCH (JEDEC rows UNVERIFIABLE at primary) | 11.7 x 2048 / 8 = 2.995; 13 gives 3.328; 2 / 0.819 = 2.44; 2.8 / 1.2 to 1.23 = 2.28 to 2.33. |
| 9.3 | H100 80 GB, 3.35 TB/s, NVL 94 GB, 3.9 TB/s; H200; DGX B200 1,440 GB, 64 TB/s; GB200 NVL72 13.4 TB, 576 TB/s; Blackwell Ultra 288 GB, 8 TB/s, GB300 page "Available Now"; Rubin row (see section 2); MI355X 288 GB, 8 TB/s (TechRadar 2024-10-10), AMD "rolling out ... 2H 2025"; MI455X 432 GB, 23.3 TB/s, end of Q3 2026, volume into 2027; TPU7x 192 GiB, about 7.37 TB/s, GA 2026-03-31 | 910-918, 931-933, 927, 928 | MATCH | 186 GB per GPU = 13,400 / 72; 180 = 1,440 / 8; derived values correct. |
| 9.4 | 163,840; 1,310,720; 258,048; 34,560; 1,966,080 elements; bytes per token; GB per 131,072-token sequence (42.95, 343.6, 67.65, 9.06, 515.4); 1.76 per cent; 56.9 | 954, 953, 955, 956 | MATCH | Config files read live: Llama 3.1 70B 80 layers, hidden 8,192, 64 heads, 8 KV heads; DeepSeek-V2 60 layers, kv_lora_rank 512, qk_rope_head_dim 64, 128 heads, max_position_embeddings 163,840. |
| 9.5 | All 40 cells | 910, 911, 914, 916, 917 | MATCH | Python: H100 10 / 21.25 / 471 / 162 / 21.45; H200 20 / 26.02 / 769 / 326 / 26.43; Blackwell Ultra 45 / 32.39 / 1,389 / 720 / 32.39; Rubin NVL8 45 / 15.94 / 2,822 / 720 / 15.94; Rubin 19.2 45 / 13.49 / 3,335 / 720 / 13.49. 8.9 ms at a fixed 10 sequences (8.898). |
| 9.6 | Book's reading; cell values 10, 162, 21.25 ms | 902, 964, 951, 961, 962 | MATCH | Derived from worked example. |
| 9.7 | GH200 96 GB at up to 4 TB/s or 144 GB at up to 4.9 TB/s, 480 GB at up to 500 GB/s; GB200 superchip 372 GB at 16 TB/s, 480 GB at 512 GB/s; NVL72 13.4 TB at 576 TB/s, 17 TB at 14 TB/s; ratios 8, 9.8, 31, 41; NVLink-C2C 900 GB/s, 7 times PCIe Gen5 | 970, 913 | MATCH | 4,000 / 500 = 8; 4,900 / 500 = 9.8; 16,000 / 512 = 31.25; 576 / 14 = 41.1; capacity ratios 5, 1.29, 1.27 (stated "1.3 to 5"). |
| 9.8 | Book's assumptions; no source figures | none | MATCH | Labelled as assumptions. |

## 4. Quotations, re-read on the live page

| Quotation | Src | Verdict | Note |
|---|---|---|---|
| "the main performance bottleneck is increasingly shifting to memory bandwidth" | 902 | MATCH | Verbatim ("However, the main performance bottleneck is increasingly shifting to memory bandwidth"). "can become" also present. |
| "a couple of orders-of-magnitude higher" | 901 | MISMATCH (minor) | Source: "is a couple of orders-of-magnitude still higher than the cost of an internal cache access or functional operation (10pJ)" (the two-column layout interleaves other text; confirmed in the extracted text). The chapter drops "still" inside the quoted run. Proposed: "a couple of orders-of-magnitude still higher". |
| "essentially idle" | 951 | MATCH | |
| "far exceeding the capacity of GPU memory" | 961 | MATCH | "far exceeding the capacity" occurs twice; the continuation "of GPU memory" was seen in round 2. |
| "high-volume production" | 921 | MATCH | |
| "set to begin starting this fall" | 918 | MATCH | |
| "manufacturing at scale and shipping Vera Rubin-based systems" | 917 | MATCH | |
| "Available Now" | 916 | MATCH | |
| "Now available" | 911 | MATCH | |
| "with sparsity" | 910 | MATCH | Page: "* With sparsity", 1,979 teraFLOPS. |
| "new types of memory, processors, accelerators or low power chips"; "heterogeneous systems integration and advanced module assembly and packaging" | 942 | MATCH | Official Journal text. |
| "1.6 GB" | 952 | MATCH | |

## 5. Citation set (point 4)

All 68 distinct citation numbers in the chapter (2, 839, 901, 902, 905 to 919, 921 to 929, 931 to 936, 938, 940 to 945, 947, 948, 950 to 965, 967 to 970, 973, 975 to 978) have an anchor in `research/bibliography_09_a.md`, `_09_b.md` or source 839 of `bibliography_08_b.md`, with one exception.

| Source | Verdict | Note |
|---|---|---|
| 2 (Nordqvist, 2026, *AI Governance*) | UNVERIFIABLE against the three named files | Not in the 09 fragments or 08_b; the entry exists in `docs/29_references.md` (the series source for the labels of *AI Governance*, Chapter 22). It is the earlier-volume citation the guidelines allow. Confirm that the integrators accept it, or add it to a 09 fragment. |
| 903, 904, 920, 930, 937, 939, 946, 966 | Uncited | Present in the fragments, not cited in the chapter text; removed by `renumber_sources` at integration. |

## 6. Counts

Round 2 items (section 1): MATCH 12 rows, UNVERIFIABLE 1 (JEDEC primary), none open as MISMATCH or OVERSTATED.
New or changed claims (section 2): MATCH 15, OVERSTATED 1 (minor: "shipping" attributed to the blog).
Tables 9.1 to 9.8 (section 3): 8 tables MATCH, JEDEC cells UNVERIFIABLE at primary.
Quotations (section 4): 11 MATCH, 1 MISMATCH (minor; Horowitz drops "still").
Citation set: 1 outside the three files (source 2, in 29_references.md).
No numeric MISMATCH.

## 7. For the writer

1. Summary and Products paragraph: the blog does not say "shipping" (proposed wording in section 2).
2. Horowitz quotation (Energy paragraph): write "a couple of orders-of-magnitude still higher".
3. Source 2: confirm that the integrators accept it as an earlier-volume source outside the 09 fragments.
4. Before print, unchanged: JEDEC primary pages, the Llama configuration against Meta's gated repository, and the Chips Act 2.0 proposal text.
