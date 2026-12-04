# Response to critic_04_r1 and factcheck_04_r1, Chapter 4 (round 2 revision)

Date: 2026-12-04. `docs/04_gpus.md` revised; prose 6,779 words by the script used for the critic's count (about 7,300 before). `bookengine` is not installed here, so `bookengine test`, `audit_references` and `format_citations` were not run; the artefact and the YAML were run and parsed by hand, citation labels were checked by script (every cited source is listed in `## Sources`, none listed uncited).

Re-verification this session: LUMI blog (opened: figure label "TFLOPS per MI250X", 161.2 against the 383 module peak, "768 nodes are 6144 virtual GPUs"); NVIDIA Vera Rubin NVL72 page (footnotes 2 and 3, "Available Now", "ramping into full production"); TOP500 November 2026 top 50 (re-read; 15 GPU systems at European sites; HPC6 Rmax 477.90); NVIDIA blog of 15 April 2025 (CoreWeave GB200 NVL72); Intel oneAPI page. Not reachable: www.amd.com (503), the HPE press release (503), the MLCommons results tables (JavaScript dashboard; the per-submitter log repository exists but no summary was located).

## Critic objections

| No. | Status | What was done |
|---|---|---|
| 1 | Resolved | Question re-posed as one the evidence answers; answer in brief states three conclusions and one non-conclusion; proposition 5 rewritten as a falsifiable two-part claim with its refuters; proposition 7 is now a claim ("all 15 GPU systems ... use NVIDIA or AMD") and the export-control non-finding is in Scope. |
| 2 | Resolved | Opening says T0 is tested for the part and for W3 only, the chapter supplies the GPU side of T1, motivates T2, bears in part on T3 and T5; T3 named in opening and Summary. |
| 3 | Resolved | T0 restricted to balance of the part and W3 below the ridge batch; W1 undecided (38 to 52 per cent stated); caption cut to what the tables show, L4 at Rubin marked as the book's expectation resting on Chapters 16 and 17; Summary grades T0 supported for W3 balance, not decided for W1 and deployments. |
| 4 | Resolved | One precision, one SKU: FP16 dense for Volta to Hopper (139, 201, 295), FP8 dense one top SKU per generation from Hopper. "Flat since Hopper" removed; wording is "rose, roughly flat to Blackwell with one fall at the H200, rose again at Rubin (54 per cent over H100)". HGX board FP16 2,250 and ratio 281 removed from the chapter; the FP16 Rubin ratio of 208 is stated as precision dependence. |
| 5 | Resolved | Steps split into bandwidth-led (H200, MI325X), capacity-led (B300) and precision-led (B300 at FP4, Rubin at FP8); conclusion 2 rewritten, saying which a decode-bound buyer gains from. |
| 6 | Resolved | Inference rule stated in section 6; Rubin result moved to a "neither side" paragraph as undecomposed; stated that no current-generation cross-vendor delivered-to-peak comparison was found. |
| 7 | Resolved | One limits sentence in section 3 covers both SemiAnalysis uses (sells analysis and cost models, vendor access or help, snapshot); "partisan in tone" deleted. |
| 8 | Resolved | Section 6 opens with the co-design form of the counter-position (libraries, collectives, framework defaults, hiring, procurement habit, kernels for one SM design), says what would separate the two, and keeps "open" only for the narrow question. |
| 9 | Resolved | Two ranges with n (GEMM 47 and 73, one source; training 38 to 52, three runs); "independent" dropped from answer and Summary; Llama peak stated as the H100 page's 989.5. |
| 10 | Resolved by verification | The blog's figure is "TFLOPS per MI250X", so 161.2 is per module against the module peak 383: 42 per cent stands. Row now says "per MI250X module (two dies)" and notes that the blog counts each die as a "virtual GPU". Row kept in the training range. |
| 11 | Resolved | "E1, with caveats" removed. GEMM rows E1 with the reason in the grade cell (author independent of both vendors, method published) and the vendor build and access in the limitation column; LUMI E1 (operator, method on page); Llama and Megatron E4. MLCommons scope statements graded E2, not E1. |
| 12 | Resolved by dropping | AMD's MI455X page could not be opened (503). The MI455X row is removed from Table 6 and the artefact; Table 2's MI455X FP8 and FP16 are not stated; the chapter says so in the assumptions and in the Table 4 limitation. (A search summary and a trade-press table give FP8 20.1 and FP16 5.03 dense; neither is the AMD page and neither is used.) |
| 13 | Resolved | Table 6 carries two Rubin rows (19.2 and 22 TB/s: ridge 911 and 795, batch 456 and 398, bound 480.0 and 550.0; ratios 5.7 and 6.6); the order of the two documents is declared not established and "revised downward" removed; FP8 17.5 is the page's dense-footnoted FP8/FP6 row, so the derived-from-35 caveat is gone. |
| 14 | Resolved | Proposition 6 restated as the critic proposed, with FP64 bases stated (H100 tensor 67, 34 without; AMD vector; MI455X label unconfirmed; HGX basis not stated); fall of 4 per cent for MI300X to MI355X and 37 to 33 for B200 to Rubin given; "why the vendors raised memory" deleted; NVIDIA Rubin HPC labelled *speculation* as to availability. |
| 15 | Partly resolved; open | No independent or dated GA record of GB200 NVL72 found. Found: NVIDIA blog of 15 April 2025 (E4) that CoreWeave brought GB200 NVL72 online at scale; proposition 3 and Table 1 rewritten on that basis with "no independent record found". (The HPE shipment release of February 2025 returned 503 and is not cited.) Vera Rubin NVL72 and MI455X/Helios moved to Table 4, retitled "Announced, preview or shipping by the owner's statement only", with status text and labels. |
| 16 | Declined in part (reason) | The MLCommons results are not read: the dashboard is JavaScript and the v6.1 repository is a tree of per-submitter logs with no summary file located in this session; reading Available rows per vendor needs a session with repository access. The Scope line and proposition 4 say no audited table was read; the sentence that "the rules forbid the comparisons peaks invite" is replaced by what the rules say; recorded in `open_issues_04.md`. |
| 17 | Resolved | T2 graded "motivated, not tested here; Chapter 15 tests it" (opening, conclusion 1, Summary). |
| 18 | Resolved | "Sustained" removed; "specification" for the vendor figure, "delivered" for the measured, "utilisation" and MFU for the ratio (Chapter 2); glossary entry added. |
| 19 | Resolved | Labels with owner and basis: LUMI-AI, Alice Recoque, MI430X (*expected*, owner named, contract or dated statement); AMD's Q4 deployments *expected* (prepared remarks of 3 November 2026); Rubin HPC *speculation* (no date, no instrument); Crescent Island sampling *observable*, availability *speculation*; "on the order books" deleted; proposition 7 no longer forecasts. |
| 20 | Resolved | "Best-documented" replaced by "two documented runs"; "most directly isolates" replaced by "the one independent cross-vendor measurement". |
| 21 | Resolved | "The design runs regular work at full efficiency"; "a kernel is written to what this hardware offers"; the intent sentence deleted. |
| 22 | Resolved | Buyer advice (FP64 for simulation, power range) moved to "What this means"; Section 6 close renamed "What the evidence allows" and marked as the book's reading; "L3 step of the diagram" and "capacity is what pays for batch" removed. |
| 23 | Resolved | About 7,300 to 6,779 words: cache sizes cut to one shared-memory sentence; Section 7 expected list reduced to LUMI-AI, Alice Recoque, Mimer and the Gigafactories call (S&C memorandum and the Axner 19/13/25,000/EUR 10 billion items removed); export-control paragraph reduced to cross-reference plus one verified sentence; Section 4 and Section 1 point to Chapter 2; "72 times" and the 50 PFLOPS caveat no longer repeated. |
| 24 | Resolved | Table 8 re-scoped to a stated criterion (GPU systems at European sites, EU, Switzerland, UK, ranks 1 to 50: 15 rows, DAEDALUS and Arrhenius GPU and Isambard-AI added), with 16 further systems at ranks 51 to 100 noted; "public" replaced by "on the list" and companies named; proposition 7 and conclusion 6 carry the selection limit; export rule reduced to what was verified. |
| 25 | Resolved | oneAPI added with a new source [497] and the Martin et al. study; the lack of a delivered-performance measurement for oneAPI stated; allocation gap in Scope. Gaudi's software is covered only by the oneAPI paragraph. |
| 26 | Resolved | 328 KB removed as a value for 10.0; 228 KB for 10.0 and 328 KB for 10.7 only, per guide v13.5 (fact-check item 4). |
| 27 | Resolved | L4 Facility named in Summary; Mode 5 claim replaced by what Table 6 shows plus "not shown here"; W4 named in full in the Mode 2 row and Scope. |
| 28 | Checked | The Hansa sentence follows `docs/EXAMPLE_ORGANISATIONS.md` ("Compute used by entities outside the Union sits in a separate arrangement subject to export-control review"). |

## Fact-check mismatches

| No. | Status | What was done |
|---|---|---|
| 1 | Fixed | HPC6 Rmax 477.9, source [477]; ledger row 04d-12 corrected (see `open_issues_04.md` addendum). |
| 2 | Fixed | Table 8 now states its selection criterion (ranks 1 to 50, 15 systems); the 31 systems in the top 100 are mentioned as 15 plus 16 further. DAEDALUS and Arrhenius are in the table and noted as on the November list. |
| 3 | Fixed | Text notes that the November list already holds EuroHPC GH200 systems beyond JUPITER; MI355X systems at Cambridge (UK) named. |
| 4 | Fixed | 228 KB for CC 10.0; 328 KB only for 10.7 with opt-in. |
| 5 | Fixed | Rubin FP8 17.5 footnoted dense on the page (also re-read this session: footnote 3); limitation removed. |
| 6 | Fixed | The 1,580 TB/s attribution moved to the markdown copy only; the blog gives 22, 3.6 and 260; Supermicro's 1.6 PB/s noted. |
| 7 | Fixed | Intel gains attributed to "continued maturity", on the same node; "software improvements alone" quote removed. |
| 8 | Resolved by removal | The 744.24 and TPP detail was cut from the chapter; the definitional point no longer appears. Ledger row 04d-04 to be amended with the fact-check wording if the detail returns. |
| 9 | Resolved by removal | As item 8 (the 6,500 GB/s sentence is gone). |
| 10 | Fixed | The "not an MLCommons metric" claim removed from the rules; replaced by the guidelines' chip-count requirement, marked as the book's reading. |
| 11 | Fixed | Per MI250X module, verified against the blog. |
| 12 | Fixed | "A workstation GPU". |
| 13 | Fixed | "A stakeholder's statement". |
| 14 | Fixed | "A tenth of the cost per million tokens against GB200 NVL72", both projected, E4. |
| 15 | Used | "Available Now" and "ramping into full production" recorded in Table 4. |
| 16 | Open | AMD pages still unreachable (503 again this session). Not re-verified: MI355X FP8, FP16, FP64, power; MI350X; MI300X; MI300A; MI325X; MI250X date; MI455X FP64 label and 3.6 TB/s; Helios 260 TB/s; the 19.6 against 23.3 conflict. The Table 6 AMD rows (MI300X, MI325X, MI355X) depend on them; Table 4 and the text say the MI455X FP8 and FP16 are not stated. Re-check from a machine that reaches amd.com before print. |
| 17 | Fixed | "FP64 5 TFLOPS" for MI455X, "vector" dropped; the chapter says the English page label was not confirmed. |
| 18 | Open | `docs/29_references.md` integration (`research/integrate_refs.py`), then `renumber_sources --apply` and `format_citations --fix`; sources 452, 453, 459, 465, 467, 478, 490 are gaps and 485 (Sullivan & Cromwell) is now uncited and must be dropped at renumbering. New entries 496 and 497 are in `research/bibliography_04.md`. |
