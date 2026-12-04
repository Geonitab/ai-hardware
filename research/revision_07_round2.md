# Revision, Chapter 7, round 2

Date: 2026-12-04. Chapter: `docs/07_cpus_npus_and_the_edge.md`. Prose 6,409 words by the `wc.py` method of round 1 (excludes tables, code, citations and Sources; includes captions and the research-question box; 6,474 by a plain whitespace count of the same text); the draft the round-2 critic reviewed counted 6,916 by the same method (6,992 by the critic's). Checks run in a throwaway copy (`research/integrate_refs.py` applied there only; the real `docs/29_references.md` was not touched): `bookengine test -q` 262 passed, 3 failed, all three also failing for reasons outside this chapter (stub chapters below the minimum length and paragraph count; a LaTeX figure-reference test); `format_citations --check` 0 problems; `check_doc_numbering` passed; `validate_diagram_readability` passed; `check_mermaid_diagrams` reports divergence only for diagrams 01 and 02 (other chapters, renderer difference), not 07; `audit_references` shows no orphaned chapter-7 source; both YAML blocks parse (the placement record is 43 lines); the Python script in `research/appendix_a_07.md` runs and reproduces every derived number in the chapter.

New reading this round: MLPerf Inference v6.1 `summary.csv` re-parsed (492 rows, identical to the earlier download); `inference_rules.adoc` read as raw text (accuracy gate, TTFT/TPOT tiers, agentic, RAG); AI Act Articles 2, 6, 25 and Annexes I and III from the cached consolidated text; MDR Annex VIII Rule 11, Article 52 and Annex IX 2.1 from `data/law/32017R0745.eng.xhtml`; mlcommons.org MLPerf Client page; NVIDIA GB200 NVL72 page.

Structural changes. Table 7.2 is now the legal table and Table 7.3 the dated record (first-mention order); Table 7.4 is now total time per cell. The seven propositions are one line each. The sources list is renumbered 1 to 75; seven sources were dropped as uncited and removed from `research/bibliography_07.md` (lines below). Source 729 is now cited in the TOPS paragraph. The pointer to Appendix A is removed from the chapter (the script stays in `research/appendix_a_07.md` and is to be merged into `docs/28_appendix_a_code_examples.md` at integration).

## Grade rule (specific guidance 2)

One sentence in the chapter: an MLCommons-audited submission by a party independent of the silicon vendor is E1, and a vendor's own submission is E4 even when audited. Applied to Table 7.1 (Intel rows E4; Supermicro, Dell, Cisco, H200, B300, MI355X rows E1), the Answer in brief ("vendor submission (E4)"), Proposition 2, the Summary, Table 7.3 (Xeon row E4, MLPerf Tiny E4, "chip vendor, audited round") and the W5 paragraph (Thor row E4, GB10 and RTX PRO rows E1). Replication is described as reproducibility on Intel's software, not independence. Recorded as ledger 7R-23 for Chapter 2 to confirm.

## Critic objections (28)

| # | Resolution |
|---|---|
| 1 | Headline uses Server for the latency-limited figure (15 per cent H200, 5.6 B300; 27 B70) and states Offline (25, 9, 42) separately as having no limit; "smallest GPU node" replaced by "slowest GPU rows in the file (four Arc Pro B70 cards), slower than one H200"; percentages stated as those of Intel's row. Values re-parsed from the CSV. |
| 2 | W5 sentence in the Answer in brief and Summary; new subsection "Measured edge rows for W5" uses the audited v6.1 edge rows (YOLO11l on a GB10, 78.7 samples/s Offline and 13.9 ms single-stream; Whisper on five RTX PRO 4500; 27B agentic function-calling on the Thor developer kit 1,466 ms against DGX Spark 3,808 and Strix Halo 7,059) with accuracy gate, speculative-decoding rule, submitter grades and "no power data"; Thor row set against 27B at 4 bits (13.5 GB, 49.5 ms per pass, at most about 30 passes; consistent, does not test). Embedding half of W4: Scope lists it; Intel's CPU-only RAG-DB build row (22.6141 samples/s, e5-base-v2 and FAISS HNSW, one vendor row, unit and size not read) reported; NPU embedding not covered, said so. |
| 3 | Table 7.1 has Availability, Precision and Grade columns; H200 row marked rdi, individual submitter, fp8; accuracy gate (99 per cent of FP32 ROUGE) stated as why mixed precision is admissible; no CPU-only row in Interactive (500 ms / 30 ms), GPU rows there named. |
| 4 | AI Act paragraph rewritten: Article 6(1) and Annex I with third-party assessment, or Article 6(2) and Annex III (points 1 and 2) with 2 December 2027 (*expected*, Article 113(c)); Article 25(3) cited; vehicles and machinery through Annex I Section B items 18, 19 and 21 and Article 2(2) (exact wording of the consolidated text: Article 6(1), Articles 102 to 109 and Article 112; Article 57 conditional), with the gap that integration in the type-approval acts was not read; Table 7.2 row and Proposition 7 corrected. (The critic's "60a and 102 to 112" does not match the consolidated text.) |
| 5 | Resolved by the grade rule above. |
| 6 | "Through batching and not memory bandwidth" removed everywhere; the text states a lower bound on requests per weight pass (5.4 and 9.1 at the MRDIMM-8800 peak, 7.4 and 12.5 at DDR5-6400), says the submission's memory configuration is not in the file, and that the sources do not separate arithmetic, KV traffic and scheduling. |
| 7 | Recomputed (see fact-check A23 below). The "about a quarter" figure now appears in the Answer and Summary only as "about 0.25 per cent of the peak, 24 to 42 per cent of the bound" in the TOPS paragraph with the 135 GB/s assumption and both bit widths; Answer carries the 0.6 to 1.2 per cent bound only. |
| 8 | "For LLM prefill and decode" in the TOPS section, Answer, Proposition 3 and Summary; sentence that no perception measurement on an NPU was opened. |
| 9 | MLPerf Client page opened: no results table, no results link, /client-results/ 404; the chapter says "whether an audited NPU ranking exists elsewhere is not established"; Summary "no audited ranking was established". Mode 2 row now "independent results on NPUs are split". |
| 10 | MDR Rule 11 and Article 52(6) and (7), Annex IX 2.1 read and stated; reading for diagnostic image-analysis software (class IIa or above, notified body, so Article 6(1) met, high-risk from 2 August 2028 *expected*; class I not caught); Annex XI not read, said so; Table 7.2 row updated. |
| 11 | Nordvik: Article 26 duties "apply from the dates in Table 7.2 (*expected*)"; road-maintenance machine: Article 25(2) arises only if the safety function uses machine learning, which the profile does not say. |
| 12 | Edge defined as two cases; regional platform called a near-data server counted with the pooled side; MLPerf's "edge" category and MLPerf Tiny noted; "at the wall" for devices and nodes, "at the meter" for facility; YAML and text use "at the wall". |
| 13 | YAML now has fit (with KV cache and runtime), quality, duty, latency (total time), pooling and fleet-security rules, open where not decidable; Table 7.4 now total transfer plus round trip per cell with the ratio as a column. |
| 14 | Three buyer requests moved into the body (legal buyer questions); Summary no longer lists them; "in an audited round" singular; energy sentence scoped to the edge-against-server measurement; T2 softened to "consistent with". |
| 15 | Support-period sentence relabelled (*expected*, basis the observed 11 to 50 TOPS rise, *observable*, one vendor); "lower sustained throughput is expected" replaced by "no sustained-throughput measurement was opened". |
| 16 | The conclusion is marked as the book's reading and restated (impossible below the round trip to the nearest platform plus compute, about 5 ms at 500 km; nothing about sufficiency). Corneo's measured round-trip medians were not opened (they are cited as not opened). Partly open. |
| 17 | Apple qualification added where the figure is given (counter-position: full optimisation package of 2-bit QAT, ASTC and recovery adapters) with the pro-edge reading of a 3.4-point drop; the duplicate in the memory-fit section was cut. Data-share forecasts disposed of as a class (count data, not inference); the Gartner statement itself could not be opened (challenge page) and is not named. Partly open. |
| 18 | Omnibus and CRA mechanics reduced to what is hardware-specific; propositions one line each; prose 6,409 against the 6,916 reviewed. |
| 19 | The C2C scope could not be resolved from the pages opened (GB200 page names NVLink-C2C with no figure); the chapter states that the 900 GB/s is Grace Hopper (one GPU per link), gives only the LPDDR5X to HBM ratio (about 1/31, per Grace CPU against per superchip) and no HBM-to-link ratio, and says the Vera link figure scope is not stated. Partly open. |
| 20 | About 114 streams, with the open-loop caveat. |
| 21 | Proposition 5: "tracked batching in one preprint, which the book reads as pooling". |
| 22 | CRA Article 2 exclusions cited (MDR, IVDR, 2019/2144; certified aviation); GDPR Articles 44 and 28(3)(a) in Table 7.2; Machinery Annex III 1.1.9 removed from the table; the logging clause reworded as a design duty. |
| 23 | "Determines" for memory fit; the GI Genius sentence removed; "binds" kept for layers only (the YAML field is now `..._duty_applies`). |
| 24 | Table order: 7.1, 7.2 (law), 7.3 (devices), 7.4. Vera efficiency wording removed; DRIVE Thor "status not verified"; Orin and Hailo years "not established (page cited gives none)", not resolved (no source); Grace row notes no Blackwell C2C figure. Partly open. |
| 25 | Li's battery drain scoped to Llama-3.2-3B; "per SoC" dropped for DRIVE AGX Thor. |
| 26 | The 524 TOPS and 5.7 ratio removed; AMX per-core rate kept with a statement that no prefill rate was separated; socket and node scopes stated (844.8 per socket, two sockets 1.69 TB/s). |
| 27 | Tomosynthesis note added; YAML note on newer volumes. |
| 28 | Hansa: "If its hosts were under-sized (the profile does not say so)". |

## Fact-check (92 rows; 11 mismatches, 5 unverifiable, 3 no ledger row)

| Row | Action |
|---|---|
| A4 | "Slowest GPU node among the rows read", Answer in brief and the paragraph after Table 7.1. |
| A6 | "In an audited round", singular, in the Summary. |
| A7 | "Through batching and not memory bandwidth" removed; memory configuration "not in the file". |
| A20 | Hedge kept; one CPU-only RAG-DB row now reported, so the sentence was changed to "no CPU retrieval at a stated scale"; the Mode 4 row agrees. |
| A23 | 4B at 4.5 bits is 2.25 GB (60 tokens/s, 24 and 14 per cent); 8-bit case 4.0 GB (33.75, 42 and 24); ledger 7B-D3 corrected; 0.25 per cent of 45 TOPS stated independent of bit width. |
| A31 | "Experimental" removed; "the authors say the backend's HVX implementation has had less optimisation than the CPU path". |
| A33 | GENIE 0.32 J and MLLM about 0.087 J against CPU rows 0.092 to 0.097 J; reconciled with Li (matrix-multiplication latency, less optimised backend). |
| A35 | "CPU and GPU in Q4_K_M with the NPU weight format not stated". |
| A36 | "None of the studies varies the software stack and the device together". |
| A39 | Mode 2 row: "no MLPerf Client results table was readable"; paragraph says the page opened holds no results table. |
| A42 | Apple 64.4 as the full optimisation package, in the counter-position (one place after the memory-fit duplicate was cut). |
| A48 | Hedge kept (no independent Hailo or Axelera figure, no audited MLPerf Automotive result). |
| A57 | Pointer to Appendix A removed from the YAML comment. |
| A63 | Hedge kept, scope stated. |
| A87 | Source 729 cited in the TOPS paragraph. |
| A88 | iPhone meter: "external meter at the battery"; Apple qualification applied. |
| N1, N2 | Ledger rows 7R-11 to 7R-15 (counts, absolute values, availability, precision, edge and RAG rows). |
| N3 | Ledger rows 7A-16, 7A-20, 7B-05, 7C-12 rewritten; 7B-D3, 7R-03, 7R-09 corrected; 7B-26 and 7C-05 annotated. |

Optional items taken: A3 (individual, rdi, precision), A52 (84 to 87 in the body, 88 to 90 in the abstract: the chapter no longer gives either), A66 (Article 113(c) exception for 6(5) not carried).

## Objections left open

Four partly: 16 (Corneo medians not opened), 17 (the Gartner data-share statement not opened), 19 (link scope), 24 (Orin and Hailo years). Not established: an audited NPU ranking; the integration of the AI Act requirements in the vehicle type-approval acts; MDR Annex XI. None of these is stated in the chapter as a fact.

## Dropped bibliography lines (for other chapters)

- [**Source [739]:**]{#source-739} Microsoft (2024). *Phi Silica, small but mighty on-device SLM.* Windows Experience Blog, 6 December 2024. Available at: [https://blogs.windows.com/windowsexperience/2024/12/06/phi-silica-small-but-mighty-on-device-slm/](https://blogs.windows.com/windowsexperience/2024/12/06/phi-silica-small-but-mighty-on-device-slm/) (accessed 2026-12-04).
- [**Source [740]:**]{#source-740} IDC (2026). *Higher ASPs, lower unit volumes: How the memory crisis is reshaping the PC and smartphone outlook.* IDC blog, 26 February 2026. Available at: [https://www.idc.com/resource-center/blog/higher-asps-lower-unit-volumes-how-the-memory-crisis-is-reshaping-the-pc-and-smartphone-outlook/](https://www.idc.com/resource-center/blog/higher-asps-lower-unit-volumes-how-the-memory-crisis-is-reshaping-the-pc-and-smartphone-outlook/) (accessed 2026-12-04).
- [**Source [759]:**]{#source-759} NVIDIA (2024). *NVIDIA IGX and Holoscan for real-time healthcare, industrial and scientific AI applications* (press release, 2 June 2024). NVIDIA Newsroom. Available at: [https://nvidianews.nvidia.com/news/real-time-healthcare-industrial-scientific-ai-applications-igx-holoscan](https://nvidianews.nvidia.com/news/real-time-healthcare-industrial-scientific-ai-applications-igx-holoscan) (accessed 2026-12-04).
- [**Source [774]:**]{#source-774} Mobileye (2026). *Form 10-Q for the quarter ended 26 September 2026.* U.S. Securities and Exchange Commission. Available at: [https://www.sec.gov/Archives/edgar/data/0001910139/000110465926120226/mbly-20260926x10q.htm](https://www.sec.gov/Archives/edgar/data/0001910139/000110465926120226/mbly-20260926x10q.htm) (accessed 2026-12-04).
- [**Source [777]:**]{#source-777} NVIDIA (2022). *NVIDIA Unveils DRIVE Thor, Centralized Car Computer Unifying Cluster, Infotainment, Automated Driving, and Parking in a Single, Cost-Saving System* (press release, 20 September 2022). NVIDIA Newsroom. Available at: [https://nvidianews.nvidia.com/news/nvidia-unveils-drive-thor-centralized-car-computer-unifying-cluster-infotainment-automated-driving-and-parking-in-a-single-cost-saving-system](https://nvidianews.nvidia.com/news/nvidia-unveils-drive-thor-centralized-car-computer-unifying-cluster-infotainment-automated-driving-and-parking-in-a-single-cost-saving-system) (accessed 2026-12-04).
- [**Source [784]:**]{#source-784} Ding, D., Mallick, A., Wang, C., Sim, R., Mukherjee, S., Ruhle, V., Lakshmanan, L. V. S. and Awadallah, A. H. (2024). *Hybrid LLM: Cost-Efficient and Quality-Aware Query Routing.* International Conference on Learning Representations (ICLR 2024), arXiv:2404.14618. Available at: [https://arxiv.org/abs/2404.14618](https://arxiv.org/abs/2404.14618) (accessed 2026-12-04).
- [**Source [787]:**]{#source-787} Google. *Gemini Nano* (Android Developers documentation, undated). Android Developers. Available at: [https://developer.android.com/ai/gemini-nano](https://developer.android.com/ai/gemini-nano) (accessed 2026-12-04).
