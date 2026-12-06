# Revision record, Chapter 12 (Systems and software), round 1

Date: 2026-12-04. Reports resolved: `research/critic_12_round1.md` (S1 to S25, C1 to C11), `research/itarch_12_round1.md` (I1 to I22, numbered as in the report), `research/factcheck_12_round1.md` (R-ids, bibliography rows). Chapter prose, by the critic's counting method (headings, caption and the answer box included, tables, code, citations and Sources excluded), is 6,975 words; the ceiling is 7,000. The YAML block in the chapter has 42 lines and parses; the full manifest in `research/appendix_a_12.md` parses and is a superset of the chapter keys. Checks run in a throwaway copy: `integrate_refs.py`, `format_citations --check` (0 problems), `audit_references` (no missing anchors, no malformed citations), `check_doc_numbering`, heading and caption validators, `bookengine test -q -k 12`. The three failures of the full suite are the other chapters' stubs and a LaTeX filter test, not Chapter 12. `docs/29_references.md` is unchanged in the real tree.

Dispositions: fixed, softened (claim weakened to what the evidence bears), removed, disputed (none outright; two partial, marked).

## Critic, substantive

| Id | Disposition | What was done |
|---|---|---|
| S1 | fixed | Research question now "Where in the software of a system does a buyer's dependence on one vendor sit, and what evidence exists on the cost of leaving it?". Answer in brief says presence is documented and no cost measurement was found. |
| S2 | fixed | "Dependence", "lock-in" (switching cost), "portability" (execution) and "efficiency parity" defined once in "The argument in eight propositions"; proposition 4 retitled to presence; collectives moved out of the documented list to "Not shown"; the chapter says it found presence and did not measure lock-in. |
| S3 | fixed | Buyer-view argument (API buyer, open-weight model on vLLM or SGLang) added to the counter-position as its stronger part and conceded; answer maps tiers to buyer types and usage modes; reason 5 (HPC proxies) stated as cutting both ways. |
| S4 | fixed | Table 12.3 gets a scope column; text says the five rows are not comparable and draws no trend; "narrowed", "direction of travel" and "widening quickly" removed from body, counter-position and Summary. |
| S5 | softened | Text says three of five rows come from one analyst and two are AMD's statements, so E1 rests on one publisher. MLCommons tables could not be opened (HTTP 403, GitHub repositories blocked here), so the MLPerf rows carry no conclusion and are marked single-node, AMD-selected (E4). The option of adding NVIDIA rack-scale entries was not possible. |
| S6 | fixed | Davis et al. restricted to the OpenMP twelve-of-twenty-five statement; SYCL quotation tied to the Pennycook metric, said not to be parity; five systems stated. |
| S7 | fixed | Proposition 1 restricted to vendor reference architectures for that vendor's own system; "largest parts" replaced by "rack-scale systems of Table 12.1"; "before the buyer has chosen a site" removed; buyer practice stated as not evidenced; OEM racks flagged as not opened. |
| S8 | fixed | T3 stated as recorded input, open for this chapter, left to Chapters 16 and 17. TDP per SU (150 and 250 kW per rack) separated from shelf capacity (330 kW per rack, 2.64 MW per eight racks); facility load at the wall stated as not given; 1.67 ratio called an observation on two documents, not a trend. |
| S9 | fixed | Inferences moved to "What this means for a buyer" and the Summary or marked as reports; the Section 5 "second platform needs a second set of components" claim and Recommendation 4's second sentence removed (AMD and Intel counterparts not examined); the Section 8 "book's synthesis" sentence on EuroHPC removed. The procurement inference stays, labelled the book's inference and not legal advice. |
| S10 | softened | Proposition 5 restated as documentation stating mechanisms and no numbers; the search described once; the scheduling literature stated as not searched; "no measured gain was found" kept only as "no document opened reports one" and not used as a finding about the world. |
| S11 | fixed | Proposition 2 recast as a claim that can fail, tested by Tables 12.2 and 12.3; 6 reworded to what Section 6 shows; 7 and 8 split; "one to a section" sentence removed. |
| S12 | fixed | Verified text of Article 42 read with the tool. Paragraphs 5 (standards route, 3(b)) and 6 (functional route, 3(a)) both stated, with the proof on the tenderer in its tender. The buyer's test is said not to be that proof; it serves to write functional requirements and as a method tenderers can be asked to apply. Naming platforms by make approaches paragraph 4 and is avoided. |
| S13 | fixed | DORA given as Regulation (EU) 2022/2554, Article 28(8) (verified with the tool, new source 1290); applied to Hansa on the series' profile only; data-residency sentence for Nordvik removed. |
| S14 | fixed | New paragraph: technical requirements (throughput at latency target, quality tolerance) against award criteria and life-cycle costing (Articles 67 and 68, verified with the tool). Table 12.5 row added. |
| S15 | fixed | Writer-toolchain notes removed (page extraction, members page, Business Wire access, NVL144, statute tool). Dagger quotations were re-compared in the fact-check and found verbatim. UXL list corrected to the home-page logos. |
| S16 | fixed | The three figures were verified in the fact-check (Kubernetes 1.37.3, EUR 180 million, Dell text); "record" now quoted from the release. |
| S17 | fixed | Fork statement graded E5 with the "deprecated their fork" caveat; the 28 and 38 per cent figures described as software on one platform improving between two rounds; the six-month interval described as informed by one vendor report. |
| S18 | fixed | FlashAttention-3 described as same-vendor generational specificity, graded E4 (preprint abstract); TPU point reframed on kernel languages. |
| S19 | fixed | "Tier" for software, L1 to L5 for the book's layers; "pod" dropped, "cloud scale-up domain" and "SU" defined; portability (execution) and efficiency parity separated; Table 12.2 uses the four tier names; "exit" kept to the rehearsal and the contract. |
| S20 | fixed | Fabric bandwidths, 45 degrees Celsius, Mt. Diablo detail and facility classes cut to one line with pointers; EuroHPC cut to one short paragraph (JUPITER, LUMI-G, Leonardo, MareNostrum 5, Alice Recoque) with a pointer to Chapter 13. Partly disputed: that paragraph stays because the portability question (single-vendor partitions, no portability policy found) is Chapter 12's. |
| S21 | fixed | Ranking sentence, "first workload class" sentence removed; Answer in brief and Summary reconciled; T1, T3 and T5 each given a verdict (open) and the Chapter 1 falsifier named for T1 and T5. |
| S22 | fixed | Evaluators' lesson for one tender stated as such in every place; "framework treats full sovereignty as out of reach" removed from body, Summary and recommendations. |
| S23 | fixed | Summary names the Chapter 1 falsifier for T1, T3 (left to Chapters 16 and 17) and T5 and says whether this chapter's evidence meets it. |
| S24 | fixed | Rented and owned variants; what a tenant can meter stated; effort stated as the book's assumption; E1 wording aligned to "stated method"; "back on the incumbent" removed; context pinned at 8192 with W2 at 8000 plus 1 tokens. |
| S25 | softened | "Reach a buyer only as cloud services" replaced by what the sources opened describe; OEM racks stated as not opened and possibly different (datasheets not opened, so no range quoted). |

## Critic, cosmetic

| Id | Disposition | What was done |
|---|---|---|
| C1 | fixed | "record" quoted; "largest documented movement" and "most concrete account" replaced; "widely licensed" and "numerous" removed. |
| C2 | fixed | "Scheduling determines", "enters it through the vendor's components", "the instrument sets the date"; no "the framework treats". |
| C3 | fixed | Caption and alt text rewritten for the seven-box figure (engine, framework, API-coverage marker, compiler and IR, kernels and collectives, parity marker, rack-scale system and facility envelope); no board, node, pod or cluster. |
| C4 | fixed | Section 7 repeated evidence reduced to pointers; practical guide moved after "What this means" under "Planning a portability test in practice"; headings unnumbered with "(proposition N)" as in Chapter 13. |
| C5 | fixed | EUCS and the Commission's "will promote" labelled *expected*; the speculation in the recommendation has its basis named. |
| C6 | fixed | Table 12.1 retitled, Gaudi 3 as a slide, status column dated by source; Table 12.2 uses four tiers, Triton under kernels; Table 12.5 drops Articles 23 and 43. |
| C7 | fixed | PT-NR removed; HWD-NR-1201 and TKL-NR-1201 stated as illustrative; the AIDR placeholder removed; Appendix A is in `research/appendix_a_12.md` for integration. |
| C8 | fixed | *AI Governance*, Chapter 7 and *AI Export Control*, Chapter 6 added as pointers (sources 2 and 15). |
| C9 | fixed | One-sentence disclosure that Anthropic develops the model family used to draft the book. |
| C10 | fixed | Sources 1205, 1215, 1243, 1216, 1219, 1221, 1287 and 1288 removed from the bibliography (uncited after the cuts); ledger rows marked UNUSED; 2 and 1289 exist. |
| C11 | fixed | "ten platform entries" and "seven rows", said not comparable. |

## IT architect

| Id | Disposition | What was done |
|---|---|---|
| I1 | fixed | W2 input 8000 plus 1 output tokens within a 8192 context; same in Appendix A. |
| I2 | fixed | Thresholds name their term, ratio direction and quality metric; energy marked `report_only`. |
| I3 | fixed | `fail_if` lists every threshold failure, latency and `exit_rehearsal_over_max_hours`. |
| I4 | fixed | Boundary is a field (`boundary: node_at_wall`, `cooling_inside: false`) in both manifests. |
| I5 | fixed | Latency target per workload (W2 time to first token, W3 inter-token, W4 request latency). |
| I6 | fixed | Optional W1 entry added to the chapter manifest. |
| I7 | fixed | Version slots and `collectives` in the chapter; `multi_node_job` is in Appendix A and the chapter points to it. |
| I8 | fixed | Alternative to a third platform removed from step 7; `rehearsal_metric` added. |
| I9 | fixed | `next_test_date: 2027-06-04` (as of plus six months). |
| I10 | fixed | HWD and TKL identifiers marked illustrative, in the plan's form; PT type and the AIDR placeholder removed. |
| I11 | fixed | Appendix platforms are `scope: instance`; the rack term is `applies_in_this_example: false`. |
| I12 | fixed | `evidence.measurer.independent_of_vendors` in Appendix A; the chapter says the stated method makes a buyer run E1. |
| I13 | fixed | "39 days after this chapter's as-of date". |
| I14 | fixed | "ROCm notes of 18 November 2026" in Table 12.3 and ledger 12B-26. |
| I15 | fixed | "each successive block size must be a power of two larger than the one before". |
| I16 | softened | 23.11 kept as "on NVIDIA's account; the SchedMD pages give no date". |
| I17 | fixed | Table 12.4 notes that v1.34.2 is NVIDIA's minimum and the Kubernetes page dates stability to v1.35. |
| I18 | fixed | Ironwood row states 1.77 PB (blog) and 192 GiB (documentation), the 192 GB arithmetic and that units are not reconciled. |
| I19 | fixed | Ledger 12A-15 corrected (N+1, not N+N); the chapter states shelf capacity only. |
| I20 | fixed | Four tier labels in Table 12.2; Triton as a kernel language and compiler. |
| I21 | fixed | See S12. |
| I22 | fixed | Fact-check re-compared the dagger and summariser quotes; 12C-07 verified by R054. |

## Fact-check

| Id | Disposition | What was done |
|---|---|---|
| R009 | fixed | "Rack-scale system shown on an OCP 2025 slide"; "reference" dropped. |
| R013 | fixed | Facility classes: all three, same in both documents. |
| R022 | fixed | "orders", not "AI orders"; the sentence says the release does not split them. |
| R045 | fixed | Five systems: NVIDIA V100, A100, H100; AMD MI50, MI250X. |
| R062 | fixed | Row states that the README says "not yet officially supported" while NVIDIA's documentation (v0.5.1) marks full-GPU allocation Generally Available, both read on 2026-12-04. |
| R066 | fixed | UXL list from the home page (Arm, Fujitsu, Google Cloud, Imagination, Intel, Qualcomm, Samsung); AMD dropped. |
| R068 | fixed | Both statements about the AMD vLLM fork given, in Table 12.3 and Section 6. |
| R092 | fixed | "non-binding Communication" deleted; the quotation kept, labelled *expected*. |
| R096 | fixed | 1280 cited for October 2025, 1279 for the April 2026 contract. |
| R103 | fixed | MI430X cited to 1284; 1283 cited only for Leonardo and MareNostrum 5; ledger 12C-43 corrected. |
| Bibliography 1223, 1252, 1272 | fixed | 1223 authored as "Open Compute Project (2026)" with the three authors named (the engine's label list would otherwise print "Microsoft"); 1252 retitled "Hugging Face (heart) TorchTPU: TPUs, Natively"; 1272 retitled "DRA Driver for NVIDIA GPUs". |
| Label derivation | fixed | Undated entries written "Author." without parentheses; "et al." entries written "Surname, et al. (year)"; project names shortened (vLLM, Triton, SGLang, ONNX, LLVM, PyTorch/XLA). `format_citations --check`: 0 problems. |
| Grade observations | fixed | TensorRT-LLM licence statement regraded E3; Table 12.5 gives the source type (instrument text E2, Commission or Parliament page) instead of E2 for news pages. |

## Ledger and companion files changed

`research/claims_12.md`: dated correction notes on 12A-14, 12A-15, 12A-30, 12B-07, 12B-20, 12B-21, 12B-26, 12B-30, 12B-31, 12C-31, 12C-35, 12C-39, 12C-43; UNUSED marks on eight rows. `research/glossary_12.md`, `research/tools_12.md`, `research/appendix_a_12.md`, `research/bibliography_12.md` (new source 1290 for DORA) and `research/open_issues_12.md` updated.
