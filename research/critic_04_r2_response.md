# Response to critic_04_r2, Chapter 4 (round 3 revision)

Date: 2026-12-04. `docs/04_gpus.md` revised; prose 6,772 words by the script used for the critic's count (6,779 for the round 2 text by the same script, where the critic counted 6,791; the ceiling is 7,000 and the lead writer's cap 6,800). No em-dashes. `bookengine` is not installed in this session: `bookengine test`, `audit_references`, `format_citations` and `renumber_sources` were not run. Checked by hand instead: both code blocks run and parse (`python3 -I`, `yaml.safe_load`), the chapter's output equals Table 6 on every row, every cited source is listed in `## Sources` and none is listed uncited, `research/integrate_refs.py --check` reports 0 problems, the figure re-rendered from the edited `.mmd`.

## Re-verification of the AMD figures (objection 8)

Routes tried on 2026-12-04: www.amd.com (HTTP 503 or refused connection, again), web.archive.org (the availability API answered and listed a 22 November 2026 snapshot of the MI355X page; the snapshot URL itself was blocked by the session's egress policy), WebFetch of the MI455X page (503), AMD press releases (ir.amd.com lists only recent items). Reached: AMD's ROCm documentation (rocm.docs.amd.com), ROCm blogs and instinct.docs.amd.com.

| Figure | Result |
|---|---|
| MI300X FP16 1,307.4, FP8 2,614.9, FP64 matrix 163.4 and vector 81.7, 5.3 TB/s, seven links, 192 GiB | Re-verified from the ROCm MI300 page (new source 499, ledger 04b-39) and the ROCm hardware table. 750 W and 128 GB/s per link: not re-verified, marked. |
| MI355X FP8 5.0 PF, FP16 2.5 PF, MXFP4 10 PF, FP64 78.6 matrix and vector, 8 TB/s, 288 GB, seven links, "over 1 TB/s" | Re-verified from the ROCm MI350 page (new source 498, 04b-40). The table rounds to 5.0 and 2.5; the earlier brief said 5.03 and 2.52. Table 6 now uses 5,000 and 2,500, so the MI355X ridge is 625 and batch 312 (it was 629 and 314). The 1,008 GB/s derived figure is dropped (ROCm says "over 1 TB/s aggregate"). 1,400 W and 1,000 W: not re-verified, marked. |
| MI355X FP64 against MI300X | New finding from the re-read: MI300X matrix FP64 is 163.4 (twice its vector figure), MI355X matrix FP64 is 78.6. The chapter's earlier "fall of 4 per cent" was a vector figure; matrix FP64 fell 52 per cent. Proposition 6 and Section 2 state both. |
| MI455X 432 GB, Helios 31 TB, 260 TB/s, 3.6 TB/s per GPU | Re-read in AMD's ROCm blog on CDNA 5 and Helios (new source 467, 04b-41). |
| MI455X 19.6 against 23.3 TB/s | Resolved to 23.3 by AMD's own "2.91x" over the MI355X's 8 TB/s (derived; a second ROCm blog says "about three times", which does not fit 19.6). |
| MI455X MXFP4 40.3 PF | Corroborated by a second ROCm blog quoting the specifications page; kept in Table 4 from the earlier read, marked. |
| MI455X FP64 "Peak Matrix FP64 Performance 5 TFLOPs" | The ledger quote (04b-13) says Matrix; the chapter's "vector dropped, label not confirmed" is withdrawn. The page cannot be re-opened, so the figure is marked not re-verified in Table 4 and is used in no comparison; proposition 6 no longer uses it. |
| MI325X compute, 6 TB/s, 1,000 W; MI300A; MI250X (other than 383, which the LUMI blog states); MI350X power | Not re-verified at a primary AMD page. A SemiAnalysis page (an unofficial copy, E5) agrees on MI325X and MI355X but is not cited. The MI325X row is removed from Table 6 and the artefact (no derived row on an unverified figure) and moved from Table 2 to Table 4 as a plan. |

The chapter states the position in its opening and in the Section 2 introduction; Tables 2, 4 and 7 carry "not re-verified" where it applies.

## Substantive objections

| No. | Status | What was done |
|---|---|---|
| 1 | Resolved | Table 6 now carries FP16 and FP8 ridge points in one table (V100 and A100 added for FP16), with the assumptions in its introduction and one sentence on the direction of each omission. Proposition 2, Section 2, Conclusion 2 and the Summary now say the memory-limited batch widened at FP8 (295 to 312 to 398 or 456) and narrowed at FP16 at Rubin (295 to 208 or 182); the Rubin FP8 to FP16 ratio of 4.4 is called an outlier, with the sensitivity (ridge 417 at 8 PFLOPS, a fall); batch-1 decode is memory-limited on every part; the constraint moving is stated as not shown. "Moved" is removed from the Answer in brief and the figure caption. |
| 2 | Resolved | "Lead" is defined in the research question as NVIDIA's lead over AMD in delivered performance within the GPU class; the opening and Scope assign GPUs against other architectures to Chapter 5; the Answer in brief opens with the answer to the question, and the supporting findings follow. |
| 3 | Resolved | Proposition 5 and Section 6 now say the same: the 2024 study reports two findings (kernel level 47 against 73 per cent of marketed peak; framework level a broken public AMD build) and does not decompose the gap. |
| 4 | Resolved | "Lead includes an architectural component" is gone. The rack statement is dated and attributed (NVIDIA online 15 April 2025, E4; AMD volume shipments in Q3 2026, *expected* ramp) and says the delivered effect is not measured; the only rack-scale measurements found compare NVIDIA parts with NVIDIA parts. |
| 5 | Resolved | InferenceX (MI355X against B200, SGLang, FP8) is named the current cross-vendor same-engine test and its limits are stated: it reports throughput at fixed interactivity and a cost model (E5), not delivered fraction of specification; an engine name does not hold kernels, collectives and builds constant (AMD's vLLM image was a fork of 0.10.1); vendor staff contributed recipes. "The one independent study" is replaced by "the only delivered-to-peak cross-vendor comparison found". |
| 6 | Resolved | "Idealised batch of about 200 to 450 ... (weights only, peak bandwidth, dense model)" in the Answer in brief, propositions 1, Summary; Section 4 gives the direction of each omission (KV traffic up, achieved bandwidth below peak up, achieved arithmetic below peak down, mixture of experts up; the last is marked the book's reasoning). |
| 7 | Resolved | One standard: Tables 1 to 3 hold products with a dated vendor availability statement or an independent record; a Status column says which. H200 is kept on the TOP500 record (ISEG2, rank 17). B300 and GB300 NVL72 (undated page only) and the MI325X (a plan) move to Table 4, retitled; Table 6 marks the B300 and Rubin rows. |
| 8 | Resolved in part | See the table above. Remaining not re-verified figures are marked and enter no derived row; the MI455X FP64 is dropped from the argument. Open: re-read the remaining AMD pages from a machine that reaches amd.com. |
| 9 | Resolved | Figure 4.1 redrawn from Table 6 and Section 2 (Rubin: L1 FP8, L2 bandwidth; MI355X: L1 and L2; H100: FP8 and Transformer Engine; H200: bandwidth; B200: compute, bandwidth, NVL72 rack; B300: capacity; MI455X and Rubin marked vendor statements). The L4 node is deleted from figure, caption, Summary and Answer. One labelled sentence remains in Conclusion 2 ("the author's projection, *speculation* ... Chapters 16 and 17 test it"). |
| 10 | Resolved | Proposition 6: *expected* (AMD, product page) for the MI430X and *speculation* as to availability for Rubin HPC. NVIDIA's ten-times and tenth-of-cost projection is "*expected* on NVIDIA's statement, a projection and not a result, and so ungraded" (no E4). Conclusion 6 splits the attribution: LUMI-AI and the Gigafactories selection by EuroHPC, the MI430X by AMD. |
| 11 | Resolved | Read the paper: equation (3) "assumes activation recomputation", so the 52 per cent is a hardware FLOPs utilisation (ledger 04d-40). Table 5 labels it HFU; Llama 3 is MFU; the LUMI blog's basis is not stated (04c-37 basis). The chapter reports three bases and does not pool them; PaLM (source 490, now cited) shows HFU above MFU for one run. |

## Minor objections

| No. | Status | What was done |
|---|---|---|
| m1 | Resolved | Once, in the opening: supplies chip-side dates and rack powers, does not test T3; the Summary and Conclusion 3 agree. |
| m2 | Resolved | "Roughly flat" removed; Conclusion 2 and Section 2 classify H200 to B200 and MI300X to MI355X as compute and bandwidth together, and give the 52 per cent rise of the FP8 ridge. |
| m3 | Resolved | The 2.1 TB is stated as the HGX page's figure; eight 288 GB B300 GPUs would hold 2.3 TB, so the page describes a different SKU. |
| m4 | Resolved | Step 6 of the guide: 2 FLOP per byte at FP8 weights (1 at FP16, 4 at FP4). |
| m5 | Resolved | No `research/` path remains in the chapter (checked by grep). |
| m6 | Resolved | Conclusion 3: the documented range covers GB200 and GB300 together; Rubin and Helios publish none. |
| m7 | Resolved | Mode 5 row states what the regime requires and that the chapter holds no evidence on whether the mode supplies it. |
| m8 | Resolved | Buyer advice removed from Section 4; it stays in Conclusion 2. |
| m9 | Resolved | The Answer in brief enumerates: one non-conclusion with three findings, then three supporting findings. |
| m10 | Resolved | Conclusion 6 no longer infers from the installed list; it says the cut at rank 50 leaves out the MI355X systems at ranks 65 and 71. |
| m11 | Open | `docs/29_references.md` integration, `renumber_sources --apply`, `format_citations --fix`, `update_reference_backlinks`, `bookengine test` and `audit_references` need the engine. New fragment entries 467, 498, 499; no number outside 401 to 499. Sources the chapter no longer cites and renumbering must drop: 452, 453, 459, 465, 470, 478, 479, 481, 482, 483, 485, 487 (source 490 is cited again). |
| m12 | Resolved | The Table 5 introduction cites the Chapter 2 definition of E1 and says the limitation column states what vendor help qualifies a row. |

## Cuts made to stay under 6,800 words

Layer glosses in the opening (Chapter 1 defines them); the 9.3 times memory ratio; the JUPITER 24,000 count, LISA's GPU count, Mimer, the Deutsche Telekom expansion, the Axner deck count, NVIDIA's CUDA developer count, the Llama 3 reliability snapshot, the H200 release remark in Section 4 and the gpt-oss 20B rerun. None carried a conclusion.

## What stays open

1. AMD pages re-read from a machine that reaches amd.com (MI325X, MI300A, MI250X other than 383, MI350X and MI355X power, MI455X FP8, FP16, FP64 and the label, MI430X page).
2. The MLCommons results tables (critic 16, the recorded gap).
3. The engine steps of m11.
4. The Rubin FP8 17.5 PFLOPS against FP16 4 (the outlier) and the order of the two Rubin documents: only NVIDIA can explain them.
5. A first-delivery document or independent record for GB200 NVL72 and for Rubin; a dated record for B300 and GB300.
6. Another session committed work-in-progress snapshots of the shared working tree during this round (commits 69fd2bc and fd05c4e touch `docs/04_gpus.md`); the file on disk is the round 3 text.
