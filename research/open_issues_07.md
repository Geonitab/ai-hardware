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

## Round 2 (2026-12-04)
- Resolved: MDR Annex VIII Rule 11 and Article 52 read from the cached text (ledger 7R-21); Annex XI not read. AI Act Article 2(2), 25(3), Annex III points 1 and 2, Annex I Section B items 18, 19 and 21 read (7R-20).
- Still open: whether Regulations (EU) 2018/858 and 2019/2144 have integrated the AI Act's requirements (Article 2(2), Article 57); stated in the chapter as a gap.
- Still open: an audited NPU ranking. The MLPerf Client page (opened) holds no results table and no results link; /benchmarks/client-results/ is 404. Nothing was found on MLPerf Mobile v6.0 beyond the post.
- Not opened: Corneo et al. measured round-trip medians (the chapter says so); the Gartner statement on the share of enterprise data created or processed outside data centres (gartner.com returns a challenge page; the chapter disposes of the class of statement without naming or quoting it); the GB200 NVL72 C2C bandwidth (the NVIDIA page opened names NVLink-C2C without a figure; the chapter gives no HBM-to-link ratio); the Vera and Grace link scopes.
- Not established: years of availability for the Jetson AGX Orin and the Hailo-10H (the pages cited give none); Snapdragon X2 Elite retail date; series production of any DRIVE Thor vehicle.
- Not read: the unit and collection size of the MLPerf RAG-DB sample (22.6141 samples/s); the output length per query of the agentic edge benchmark; the memory configuration of Intel's CPU submission.
- Sources dropped from the chapter as uncited in round 2 and removed from bibliography_07.md; kept here for other chapters: 739 Phi Silica (Microsoft, 2024, blog 6 December 2024), 740 IDC (2026, 26 February 2026), 759 NVIDIA IGX press release (GI Genius, 2 June 2024: Chapter 24 or 25), 774 Mobileye Form 10-Q (single supplier STMicroelectronics: Chapter 20), 777 NVIDIA DRIVE Thor 2022 (FP8 2,000 teraflops announced for 2025: Chapter 20), 784 Ding et al. (Hybrid LLM routing, up to 40 per cent fewer large-model calls: Chapter 14 or 24), 787 Google Gemini Nano documentation (cloud fallback: Chapter 24). The lines are in revision_07_round2.md.
- For other chapters: Chapter 2 should confirm the grade rule (audited submission by a party independent of the silicon vendor E1; vendor's own submission E4 even when audited). Chapter 14: MLPerf Interactive scenario (500 ms / 30 ms) has no CPU-only rows in v6.1. Chapter 22: AI Act Article 2(2) and Annex I Section B routing for vehicles and machinery; the consolidated text lists the Machinery Regulation as item 21 of Section B.

## Round 3 (2026-12-04)
- Resolved: AI Act Article 2(2) restated from the consolidated text of 2026-07-27 (Article 6(1), Article 60a, Articles 102 to 112; Articles 57, 58, 59 conditional); Article 6(1a) to (1c) mentioned; Machinery Regulation Article 8 (Omnibus Article 3(1)) added to Table 7.2 (7R-20).
- Resolved: "audited" replaced by published closed-division wording (7R-23); the H200 rdi row is E2; OEM CPU rows E1 on Intel's software, a decision still for Chapter 2.
- Resolved: RAG-DB collection (2,515 Wikipedia pages) recorded; what one sample is remains not found (7R-14).
- Restored: source 787 (Google, Gemini Nano documentation) for the Mode 0 row and the routing statement. Not restored: 784 (Hybrid LLM, Microsoft authors).
- Dropped from the chapter in round 3 to meet the word ceiling, removed from bibliography_07.md; available to other chapters: 708 (NVIDIA GH200 multiturn KV-offload blog, 2024; Chapter 9), 710 (Intel AMX solution brief, 2022; Chapter 3 or 14), 746 (Renesas R-Car V4H page; ASIL wording), 783 (Ehsani et al., 2026; on-device energy and privacy trade-offs), 792 (IDC, 2024, AI PC forecast).
- Still open: whether a published MLPerf Client or Mobile NPU ranking exists; Cai et al. may now be published in Proc. ACM Meas. Anal. Comput. Syst. 10(3) (fact-check round 3; the bibliography keeps the arXiv wording); the monitoring limb of MDR Rule 11 is named, not applied.
- Not established: whether the MLPerf v6.1 summary.csv lowest GPU Server row for this model is the B70 rows only (the chapter says "among the rows read").


## Round 4 (2026-12-04)
- Resolved: grade rule restated on the WRITING_PLAN 0.1 definitions (7R-23). Table 7.1 is E4 except the H200 "rdi" row (E1, with the limits unaudited, class rdi, one GPU of four); W5 GB10, RTX PRO, Atlas and Thor rows E4; papers E2 where peer-reviewed, E1 for a preprint of an independent measurement, Meng et al. not graded. Chapter 2 (a stub) must adopt the plan's definitions, not the round-3 wording; the earlier "E1 on Intel's software" hybrid is withdrawn.
- Resolved: batch-1 bound stated per part (45 TOPS, 135 GB/s: 0.6 to 1.2 per cent; Jetson AGX Thor T5000 at 4 bits about 0.05 per cent; 7R-31). Intel node memory from the Intel post (24 x 96 GB MRDIMM-8800), ceiling 211 tokens/s, the 154 ceiling dropped (7R-32). Figure 7.1 caption agrees with the figure (7R-38). Delegated-acts date labelled *expected* (7R-40). Cai et al. published reference (7R-34); 787 dated 2026 (7R-35).
- MLPerf v6.1 date: cited to source 685 (Chapter 6's entry for the MLCommons post, same address) instead of a new 780. The fresh fetch of the post returned 403 in this pass; the date was read from the fact-check pass's download.
- AMX: the chapter says only that Intel's specification lists AMX (709) and that whether the rows used it was not read. The AMX brief (710) stays dropped: it would cost about 60 words of a chapter at the 6,400 ceiling, and no measurement ties AMX to the 1,139.51 tokens/s row.
- Still open: Intel's post identifier (mint-lark-1a28) is not a column of summary.csv, so the match between the post's memory configuration and the file row rests on Intel's statement. Whether VibeHPC and MiTAC are independent of the systems they submit is not established; their rows are E4 until the ledger shows otherwise. Whether Meng et al. are independent of any vendor was not checked.
- Dropped from the prose to meet the ceiling (citations kept in Table 7.3 cells): the AMD 3.7 times sentence (712), the R-Car X5 sentence (747), the Intel NPU-platform sentence in the TOPS paragraph (725 and 727 remain cited), the Corneo 7 ms and 715 km sentence, the MLPerf Tiny 22.2 microjoule example (in Table 7.3), the Class IIa notified-body sentence (in Table 7.2).

## Round 5 closing note (2026-12-04)

Critic round 5 S1 (the H200 "rdi" row graded E1 as an "independent individual's" measurement) was resolved by marking the grade provisional in the Answer in brief, Proposition 2, Table 7.1 and the grade rule, and by dropping "not commercially available" for the availability class. Independence of the submitter ("Naeem Khoshnevis") from the vendor is not shown by the file (fact-check round 5, B7 and B8). Ledger rows 7A-27 and 7A-30 still show E1 for rows the chapter grades E4. These edits were made after the last fact-check; six rounds are the maximum, so no further check was run. Integrators should re-read the grade-rule paragraph.
