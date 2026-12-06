# Gaps, TAG 05c (could not verify; for open_issues)

Retrieval date 2026-12-04.

## Chinese designs
1. **Ascend 910B/910C chip specifications from a Huawei primary document.** The CloudMatrix384 paper [552] names the chip "Ascend 910" and gives no peak TFLOPS in the sections read; no Huawei datasheet for 910B or 910C was found. 910C per-chip BF16, HBM capacity and bandwidth are therefore unverified (secondary figures such as 780 TFLOPS BF16 circulate but were not opened).
2. **Absolute CloudMatrix 384 power (about 559 to 560 kW) and GB200 NVL72 comparison figures**: only the relative ratios (4.1x power, 2.5x/2.6x per FLOP) were read on the public part of the SemiAnalysis article [555]; the kW values are in the paywalled part.
3. **Ascend 950PR shipment in Q1 2026 and Ascend 950DT / Atlas 950 SuperPoD delivery in Q4 2026**: Huawei says "large-scale commercial use" [551] but no unit count, customer or independent confirmation was found. The product page [553] shows 96 GB per 950DT NPU and a 1,024-NPU maximum, which conflicts with 144 GB and 8,192 chips in [550]; the reason (variant, memory supply or configuration) is unexplained. A Tom's Hardware article (July 2026) about a 1,024-card demonstration with 256 CPUs was reported by a search summary but not opened; the 256-CPU figure is not supported by [553] (16 CPUs per cabinet).
4. **Huawei Cloud commercial Ascend 950 cluster service dates** (reported as 30 Sept 2026 China, 30 Nov 2026 global) come from a search summary of Huawei Cloud statements; not opened.
5. **No audited benchmark (MLPerf) result for any Chinese accelerator** was found. All performance figures for Ascend, Kunlun, Zhenwu and Cambricon are vendor-reported (E4) or estimates (E5).
6. **Cambricon**: the filed 2025 annual report (SSE / cninfo, ticker 688256) was not opened; figures rest on a Yicai report [559]. Siyuan 590/690 specifications, process node (reported as SMIC N+2) and unit volumes (reported 2025 estimate 116,000 to 142,000; 2026 target about 500,000) are press or analyst figures not opened.
7. **Baidu Kunlunxin**: no primary Baidu or HKEX document was read. P800 specifications, the claim of a 30,000-card cluster (April 2025, one AI-generated timeline), M100 shipment, Tianchi 256 launch (reported April to June 2026 by one Chinese source) and the Hong Kong IPO prospectus (HKEX file 108701) are unverified. Kunlun N-series (2029) and the million-card cluster (2030) come from TrendForce citing IT Home; not used as claims.
8. **Alibaba T-Head**: only the Alibaba Cloud table [560] was read (undated). The compute throughput, precision, memory type and process of Zhenwu 810E/M890 are not stated there. The CCTV comparison with Nvidia H20 and A800 and the "100,000 chips" report (SCMP) are secondary and unverified.
9. **Export-control context.** Only US texts were read. Not read: the BIS Entity List additions for Huawei and its fabs, the December 2024 and January 2025 rules, any 2026 amendment after 15 Jan 2026, and any Chinese countermeasures. Whether H200 licences were issued under [558] was not verified. The EU's own dual-use regulation (Regulation (EU) 2021/821) was not checked with `fetch_eu_law` in this slice; the chapter should say these controls have US jurisdiction and no direct EU legal effect, which is a book conclusion, not a source statement.
10. **Other Chinese designs** (Moore Threads, MetaX, Biren, Hygon, Enflame, Iluvatar) were not researched; they are GPU-like and may belong to Chapter 4.

## European silicon
11. **EPI funding amounts** (SGA1, SGA2 totals) are not in the closing release [562]; not verified.
12. **Rhea1 HBM capacity and bandwidth, and Rhea1 performance**: the May 2026 release [563] gives 4 HBM stacks only. The vendor flyer (64 GiB HBM2e, 96 or 104 PCIe lanes, a conflict inside SiPearl's own documents) was seen in search results but not opened. No Rhea1 benchmark beyond "executed HPL and STREAM" exists in the sources read.
13. **Rhea2 tape-out and date**: HPCwire (14 July 2026) and heise report tape-out in 2027, chiplet design; HPCwire returned HTTP 403 and was not opened. Only the SiPearl and EuroHPC statements that Rhea2 will serve Alice Recoque were read. Alice Recoque operation date not stated in [566].
14. **SiPearl funding**: EUR 130 million Series A (closed July 2025) and a launched Series B appear in search results and SiPearl PDFs; not opened, not used.
15. **Titania status in Dec 2026**: only the March 2025 post [570] (systems "by 2027") was read; other reports say 2028. No tape-out evidence.
16. **Europa**: power (45 W per card, 30 to 40 W typical), 16 to 256 GB configurations and the date inconsistency (announcement 21 Oct 2025 gives shipments in H1 2026; launch release 15 Sept 2026 says "Shipping now") were not reconciled; datasheet not opened. No MLPerf or independent token result. Europa is an edge-first INT8 part, not a datacentre LLM accelerator with HBM.
17. **VSORA Jotunn8**: no specification (memory, TFLOPS, power) or benchmark was read from a primary page; the "3x GPU performance" claim on the EIC Fund page was seen in search results only.
18. **Openchip**: the SETT EUR 115 million investment (29 June 2026) and BER10 launch (30 July 2026) appear in search results; the Spanish ministry PDF was not readable and HPCwire returned 403. BER10 is a RISC-V CPU, not an AI accelerator, with reported (unverified) 4 cores and sub-2 nm node. Catalan loan amounts conflict (EUR 10 million vs 35 million).
19. **Other European efforts not researched**: Chips JU, Kalray, Graphcore (UK, owned by SoftBank), Mythic, Hailo (Israel), Semidynamics, the EU "AI gigafactories" and any "Chips Act 2" proposal. EuroHPC chips efforts beyond DARE (EUPEX, EUPILOT) are named in [562] only.

## Other entrants
20. **Qualcomm AI200**: no shipment or customer delivery found. The two Qualcomm pages disagree on rack power (160 kW in [572], 140 kW on the product page). AI250 per-card memory not stated. Humain's 200 MW is a target [573].
21. **Intel Crescent Island**: Hot Chips 2026 and Computex 2026 details (32 Xe3P cores, up to 480 GB LPDDR5X, 350 W) are from Tom's Hardware / Wccftech search summaries only; Intel's Jaguar Shores (rack-scale) and Gaudi 3 were not researched in this session.
22. **Apple**: only the 2024 Private Cloud Compute security blog was read (custom server hardware with Apple silicon, no chip named). Reports of a server chip ("Baltra") were not found in primary sources and are not used. Not numbered in the bibliography for lack of range.
23. **Not researched**: Groq, Cerebras, SambaNova, Tenstorrent (Chapter 6), and AMD (Chapter 4).

## Process notes
24. One WebFetch call (arXiv HTML of the CloudMatrix paper) was rejected by the fetch tool; the paper was read instead from the arXiv PDF downloaded to text. No personal details were sent in any request.
