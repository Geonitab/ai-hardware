# Open issues, Chapter 6 (2026-12-04)

Items left out of the chapter or hedged in it, with the reason.

## Left out (no verified source or ledger row marked unverified)
1. Artificial Analysis output speed per provider: READ in round 2 from the data embedded in the page (6Y-01) and used. Closed in round 3: the headline is defined in the methodology (681) as the equal-weight average of the workloads over 5 days, and time per task is 73,460 tokens divided by that speed for all 14 providers (6Z-01, 6Z-02). Still open: the decode-isolating metric (inter-token latency of the decode phase alone) is not on the page; the page does not say why the headline differs from the plain mean of the four workload values; no archived snapshot of the page was kept, so the figures cannot be re-read after the rolling average moves.
2. Artificial Analysis methodology overview page (disclaimer that results are not maximum hardware performance, 6E-04) has no bibliography number; the claim was dropped.
3. Cerebras 405B wafer count: the chapter's 19 wafers is the book's arithmetic (E5); no vendor or independent figure. The Llama 3.1 405B result (969 tokens/s, source 606) was cut for length and source 606 pruned.
4. Cerebras IPO share price, market value, lock-up; February 2026 funding round (USD 1 billion at 23 billion); G42 and MBZUAI revenue shares (press only, 6A-30, 6A-31).
5. Price of the Groq transaction: Groq's August 2026 release says USD 17 billion (not repeated as a verified price; the chapter notes only that no primary NVIDIA statement was found). Press figure of about USD 20 billion, staff numbers and regulatory review are unverified.
6. Groq chief executive sequence (Winter) and the Gupta appointment release were not opened; the chapter says only that the CEO letter of 2 December 2026 exists.
7. LPX process node, die size, TDP, rack power and price; whether LPX has served paying customers (NVIDIA says "full production", Groq dates its LPX expansion to 2027).
8. SambaNova SN50 shipping, memory capacities and compute; April 2025 layoffs; Intel talks price (USD 1.6 billion) rests on Bloomberg via CNBC and is not stated as fact.
9. Etched: no dated delivery, the Sohu name and the 2024 claims were not on a primary page; funding figures conflict.
10. d-Matrix: first general availability and the SRAM share of the 2 GB performance memory are not established.
11. Tenstorrent: first availability of Wormhole and Blackhole, unit volumes; the 140 to 120 core firmware change (headline only, 6C-03).
12. Brainwave as a programme: no Microsoft primary document says it was retired; only the NP-series (U250) retirement of 31 May 2027 is verified. The chapter makes no claim about Brainwave's end. The brief's proposition 4 text on "Brainwave retirement" is therefore not supported and was not written.
13. FPGA prices (no verified list price for Alveo, Versal, Agilex), so no throughput-per-euro figure; the chapter rests the FPGA argument on bandwidth. Agilex AI tensor figures, Agilex 3 availability, Achronix and Lattice were not verified or used. FPGA toolchain effort: no quantitative source.
14. Alveo V70 discontinuation date and notice; XCN24001 and XCN23004 (read, no bibliography slot) could add dated evidence.
16. Roofline: the chapter cites the 2008 technical report (687) only. Source 658 (Communications of the ACM, 2009) was pruned because its year and page were not verified (6E-13, 6E-UNVERIFIED 4).
17. Hot Chips 2024 and 2025 programme absences (including the absence of European presenters) were read from fetch summaries only; sources 688 and 689 pruned. No statement about them is in the chapter.
18. MLPerf: absence of Cerebras, Groq, SambaNova, Tenstorrent, d-Matrix and FPGA vendors is checked against submitter lists only, not the results tables or the Edge, Mobile and Tiny suites.
19. European items not verified: EPI funding, SiPearl Rhea2, Openchip, Axelera Europa launch date, MeluXina-AI and LUMI-AI hardware, Cerebras 200 MW European plan (primary page returned 403), whether any European Cerebras capacity operates, current status of the LRZ CS-2.
20. Series-level: Chapter 20 is referred to for dependency (T5) and Chapters 7, 8, 10, 13, 14 for scope; check these against the final tables of contents of those chapters.

## Hedged in the text
- Rows with "no exact quote captured" or summarising-tool text are used only with attribution: 6A-13 and 6A-30 to 6A-31 (not used), 6B-29, 6B-32 (Graphcore page read through a summarising tool, stated in Table 6.3), 6B-36 (press, E5), 6C-04 to 6C-07, 6C-12 to 6C-15 (d-Matrix, vendor-reported).
- Internal inconsistencies of vendor figures are stated in Table 6.3: LPX rack 315 PFLOPS against 16 trays of 19.2 PFLOPS; SN40L HBM bandwidth 1.8 TB/s in the paper's table against about 2 TB/s in its text.
- Table 6.2 is a rolling five-day average captured once; hardware attribution of providers is the vendors', not the benchmarker's (E5).

## Added in round 1 (2026-12-04)
21. Gimlet Labs article: added as source 603 in round 2 and cited. Author affiliations are not on the page; round 3 could not read a d-Matrix primary page naming an author (home page read, no name; about-us address 404), so the chapter says the article states no affiliations and the role is not used. Open: a d-Matrix leadership page or an article byline.
22. SambaNova European capacity (OVHcloud AI Endpoints, 20 Nov 2025; Argyll UK sovereign cloud) was seen, not verified, and has no bibliography number; the chapter says it "was not verified".
23. Source 602 (Lie): the document is undated; the chapter cites it as n.d. and the PDF file metadata (CreationDate 10 October 2025, file assembly) are the only date evidence.
24. Numbers 603, 645 and 651 were free (dropped in round 1) and now hold the Gimlet article, the gpt-oss model card and the AMD MI355X page. The NVIDIA H200 page is cited as source 716, which lives in bibliography_07.md (same address as the entry first made as 652 here); the integrators must keep 716 as long as Chapter 6 cites it; Sources item 74 carries the title "NVIDIA H200 Tensor Core GPU (product page, specifications marked preliminary)", which Chapter 7's entry should match (fact-check B27). Entries 643, 650, 671, 672, 690 and 694 were removed from the fragment as uncited in round 2 (643 Tenstorrent Galaxy and 650 Etched were cut for length and scope).

## Added in round 2 (2026-12-04)
26. NVIDIA B200 or B300 datasheet: not obtained; the NVIDIA HGX page opened lists Rubin. The Blackwell-generation baseline is stated through the H200 (716) and the AMD MI355X (651) and, with the label "competitor's statement", AMD's table value for the B200 (7.7 TB/s). Needed: a GB200 or B300 datasheet.
27. Availability date of the MI355X and the H200 in service were not established; they are used as specifications, and "2025-generation" and "2022 design" were deleted in round 3. The design year of the H100 would need a dated NVIDIA source.
28. LPX: fraction of parameters in feed-forward and expert layers is not stated by NVIDIA; the LP30 counts are upper bounds. The NVIDIA 8-bit or 16-bit configuration behind 3,431 tokens/s and the rack share are not stated; the model type (dense) is stated in 625 (round 3, 6Z-03).
29. CS-4: no statement that shipments began; the Q3 release says "will soon be in full production". CS-5 (target early summer 2027, "up to 10,000 tokens per second per user") is a vendor target not used. SN50 shipping: not confirmed.
30. Etched (undated banner, no figure) and Tenstorrent Galaxy (source 643) removed from the chapter; Blackhole kept only in Tables 6.2 and 6.4.
31. FPGA literature: no systematic search; multi-FPGA text-generation systems and commercial FPGA inference services not examined; the chapter says so.
32. IEEE Spectrum (660): one density (38.1 Mb/mm2) is given for the two firms; the ISSCC papers were not opened, so each firm's own value is unverified; 0.021 um2 per cell suggests the figure is a macro density.
33. Identifiers: HWD-NR-0601 and HWD-HM-0601 are introduced by this chapter as hardware demand profiles; no TKL identifier is used. Other chapters that cite them should agree.
34. Table 6.3 now shows all 14 providers; the Artificial Analysis page data were read by curl on 2026-12-04 and no archived copy exists.
35. Groq 2020 and 2022 papers (622, 623): abstracts only (ACM and IEEE return 403); read the PDFs before print.

## Added in round 3 (2026-12-04)
36. Source 606 (Llama 3 paper, Table 3) was added for the KV-cache sizing; the PDF text was read, the arXiv abstract page was not; context window 128K per the paper. No source number outside the chapter's range was added. Source 693 (Axelera Titania, Q3 2027 production start) was removed from the chapter and the bibliography to meet the length limit; the *expected* Titania item is gone from Proposition 6 and the Summary.
37. KV-cache sizes are the book's arithmetic at an assumed 16-bit cache (6Z-09, 6Z-10); no vendor states the KV precision or the share of wafer SRAM left for the cache on the hosted service. The 18:18 split of dense and banded layers of gpt-oss-120b is inferred from the model card's word "alternate".
38. Batch: the roofline argument (6Z-11) uses the H100 INT8 figure "with sparsity" and halves it as the usual convention, which the page does not state; the WSE-3 figure is FP16 sparse, so the two ridge points are indicative only. No source gives throughput per accelerator, cost per token at high batch or a batch for any SRAM result; the software ecosystems of SRAM designs were not examined and are in the scope sentence.
39. Hosting hardware of providers on Table 6.3: the page does not state it; the chapter calls no provider GPU-based. SambaNova's hardware for gpt-oss-120b is not documented (the SN40L attribution holds for the 405B case only).
41. No in-Union operating service of the family was verified (Groq Helsinki and Cerebras Norway and Finland are announced or signed; EPCC is in the United Kingdom). Hansa's candidacy for a latency tier is stated as conditional on one.
42. Chapter 2 is a stub: the definitions of binding constraint (two senses), roofline and token ledger used here must be re-checked against Chapter 2 when it is written (fact-check B25).
43. B21: the statement that no primary NVIDIA statement on the Groq transaction was opened rests on the sources opened (626 is about LPX production), not on a documented search.

## Added in round 4 (2026-12-04)
45. Norway and EEA, United Kingdom outside the Union: the statement was removed from the chapter (no source in the bibliography). If wanted, add an EEA or EU source and restore it.
46. Long-context batch argument (6Z-15): the intensity figures are the book's arithmetic from cited architecture parameters (606) and the H100 page (677); the cache precision (16-bit) and 2 operations per multiply-add are assumptions; no measured long-context result for any design was read.
47. Whether the 450 tokens per second (605) is per user is not stated; the chapter states the condition and (round 5, 6Z-22) shows that concurrency alone explains it only at utilisation under about 3 per cent of dense peak, since 4,000 streams would need about 1.3 TB of cache against 36 GB spare. A Cerebras or Artificial Analysis per-user figure for Llama 3.1 70B at a stated date would close it.
48. Cerebras 700 MW and 750 MW "capacity" and Groq 54 MW "live capacity": whether system or facility power is not stated; no system count is given (6Z-19). Norway and Finland contracts: signing date not stated; not shown to serve European customers.
49. Blackhole (180 MB SRAM, 641) and Corsair (2 GB SRAM, 603) pair SRAM with a larger tier; a decode result isolating the effect for either is missing (6Z-14 corrected).
50. Hansa estate: the profile gives no size, power budget or rack density; the screening gives no verdict. Chapter 16 is the cross-reference for rack density and liquid cooling.
51. Prose length (round 5): about 6,294 words by the same rule (my script read 6,283 on the round 4 text, 6,275 by the earlier count, and 6,302 now); tables, code, headings, citation links and Sources excluded.

## Added in round 5 (2026-12-04)
52. Removed as stale or closed: items 15 and 25 (closed), 40 (duplicate of 35) and 44 (done; the 716 entry text is in bibliography_06.md). Item 41 no longer mentions the EEA.
53. Cerebras release (616) calls the Norway and Finland contracts an expansion of "European capacity"; the chapter quotes it and says no European customer is named. Groq Helsinki: "in collaboration with Equinix" (698); the Equinix director's "hosting" is attributed in the text.
54. Open question of Proposition 1: the arithmetic (6Z-22) leaves the pipeline-latency reading, low utilisation and a 450 that is not per user; the sources cannot separate them. A per-user figure for Llama 3.1 70B on the hosted service at a stated date would.
55. Cerebras speed ratio against SambaNova: 3.7 on the headline; 3.3 against SambaNova's plain mean of four workloads (6Z-20).

## Round 6 closing note (2026-12-04)

Round 6 critic objection 1 ("the off-chip ceiling" used for two ceilings) was fixed in three phrases (Answer in brief, Open question, Summary) after the last fact-check. The edited sentences were checked by the book's owner session against the Table 6.1 ceilings and the 330 to 1,300 times range already verified in round 6; no independent fact-check of the new wording was run (six rounds are the maximum).
