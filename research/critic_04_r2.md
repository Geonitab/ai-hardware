# Critic report, Chapter 4 (GPUs), round 2

Date: 2026-12-04. File reviewed: `docs/04_gpus.md` (revision answering `critic_04_r1.md` and `factcheck_04_r1.md`), read in full, with `research/critic_04_r1_response.md`, `research/claims_04.md` and `research/open_issues_04.md` for cross-checks, and the figure `docs/images/diagram_04_gpu_generations_and_constraint.png` and its `.mmd`. The chapter was not edited. `bookengine` was not run (not installed in the session, as the author reports).

Prose length, same method as r1 (tables, code, citations and `## Sources` removed, headings and conclusions kept): 6,791 words against a ceiling of 7,000. Within the ceiling. No em-dashes in the chapter. Arithmetic re-run: 591, 412, 625, 911, 795; batches 295, 206, 312, 456, 398; 5.7 and 6.6 times; 47, 73 and 42 per cent; 9.3 times; 1.67 and 1.79 kW per GPU all reproduce from the stated inputs.

Severity: S = substantive (blocks closing), m = minor. Rubric item numbers refer to `QUALITY_RUBRIC.md`.

## A. Status of the r1 substantive objections

| r1 | Verdict | Note |
|---|---|---|
| 1 | Resolved, with a residue | The question is now answerable and proposition 7 is a claim. The word "lead" is still undefined (new objection 2). |
| 2 | Resolved | T1, T2 and T3 handled; one wording inconsistency on T3 (m1). |
| 3 | Partly resolved | The caption is cut and W1 is declared undecided. The T0 verdict for W3 still splices two precisions and does not show that anything moved (new objection 1). |
| 4 | Resolved in wording | "Flat since Hopper" is gone and one precision is used per series. The splice is the new objection 1. |
| 5 | Resolved | The three-way split is clear. Conclusion 2 is not exhaustive (m2). |
| 6 | Resolved as stated, then contradicted | The inference rule is stated. Proposition 5 and Section 6 now disagree with each other (objection 3). |
| 7 | Resolved | One limits sentence covers both uses. |
| 8 | Resolved in form | The co-design form is stated. The InferenceX same-engine result then sits uneasily with the claim that the question needs a study that does not exist (objection 5). |
| 9 | Resolved, one check outstanding | Two ranges with n. The 52 per cent Megatron figure may be hardware utilisation (objection 11). |
| 10 | Verified resolved | The blog says "per MI250X" and the 383 module peak is the right denominator. The row now states its unit. |
| 11 | Resolved | Grades carry reasons. The rule is not cited to Chapter 2 (m12). |
| 12 | Resolved by dropping, but the same page-access problem returns in objection 8 | |
| 13 | Resolved in the two rows, new weakness at objection 1 | |
| 14 | Mostly resolved | MI455X FP64 is still used (objection 8). |
| 15 | Partly resolved | The GB200 basis is now stated (E4). Table 1 and Table 4 apply different standards (objection 7). |
| 16 | Not resolved, handled by the r1 alternative | The audited tables were not read. The Scope line and `open_issues_04.md` item 1 record the gap, which was r1's accepted alternative, so it is not counted below. It still has to be closed by someone with repository access before the stop rule is met. |
| 17 | Resolved | |
| 19 | Mostly resolved | Residual labels at objection 10. |
| 22 | Mostly resolved | One residual at m8. |
| 24 | Resolved | |

## B. New and residual objections

**1. [S] The T0 verdict "balance rose" is a splice across precisions, and no movement of the constraint is shown. Rubric 17, 21, 23, 25.**
Location: proposition 2; Answer in brief; Section 2 "The balance of the part"; Summary T0 paragraph; Conclusion 2.
Problem: (a) The series 139, 201, 295 is FP16; the series 591, 412, 625, 911 is FP8. No part has both across the whole span. On the chapter's own FP16 figure the Rubin ratio is 208, below the H100's 295, so at FP16 the balance fell at Rubin. "Rose again" holds only at FP8, and the text concedes the dependence in one sentence without letting it reach the verdict. (b) The Rubin FP8 row (17.5) is 4.4 times its FP16 row (4); every other part in the chapter has a ratio of about 2. The chapter reports the oddity and then builds the headline 911 and the 54 per cent rise on the 17.5. If FP8 were 8 PFLOPS the Rubin ridge would be about 417, a fall. (c) Decode at batch 1 is memory-limited on every part in Table 6 and on the V100 (2 FLOP per byte against 139). What the tables show is that the memory-limited region widened (ridge batch 295 to 398 or 456 at FP8), not that the binding constraint moved; the figure's L1 to L2 to L3 sequence and the word "moves" in T0 read as more than that.
Fix: restate the T0 result as "the batch below which W3 is memory-limited widened at FP8 (295 to 398 to 456) and narrowed at FP16 at Rubin; the Rubin FP8 to FP16 ratio of 4.4 is unexplained and the headline depends on it". Add an FP16 column to Table 6 or one sentence with both. Grade T0 "supported at FP8 on vendor-stated Rubin figures; precision-dependent; the constraint moving is not shown by this chapter".

**2. [S] "The GPU's lead" is used in two senses and never defined. Rubric 1, 23.**
Location: opening paragraph (the GPU is "the one against which every other architecture in Part II is measured"); research-question box; Section 6.
Problem: the question asks about the GPU's lead. Section 6 compares NVIDIA with AMD (and one Intel note) only. A lead of the GPU architecture over TPUs and custom silicon is Chapter 5's subject and is excluded by Scope; a lead of one vendor over another is what the evidence addresses. The three "things that can be concluded" in the Answer in brief (fit, specification against delivered) do not bear on the sources of any lead.
Fix: define "lead" once in the research-question box ("NVIDIA's delivered-performance and share lead over AMD in the GPU class") and say in Scope that the lead of GPUs over other architectures is Chapter 5's. Align the Answer in brief: the sentence beginning "What cannot be concluded" is the answer to the question; the other conclusions are supporting findings.

**3. [S] Proposition 5 and Section 6 contradict each other on what the 2024 study shows. Rubric 3, "argument step that does not follow".**
Location: proposition 5 and "What the evidence allows" ("attributes the delivered gap to software at the framework level"); Section 6 case-for-software, last two sentences ("The study cannot separate software from its interaction with the hardware"); Table 5 ("kernel-level matrix multiply").
Problem: a kernel-level GEMM (Table 5) is not a framework-level result, and the chapter says in one place that the study attributes the gap to software and in another that it cannot separate software from hardware. Both cannot be the proposition's basis. The source itself is said to have found a "still broken" public PyTorch build, which is a framework finding about training, not about the GEMM figures of 620 and 720.
Fix: state what the study found for each of the two things it measured (GEMM delivered fraction; end-to-end training state of the software) and restate proposition 5a as "the study reports a delivered-to-marketed-peak gap of 47 against 73 per cent at kernel level and a broken software build at framework level; it does not decompose the gap". Then the refuter in proposition 5 needs rewriting to match.

**4. [S] The rack-scale half of proposition 5 rests on specifications alone. Rubric 2, 8, 25.**
Location: proposition 5 ("at rack scale the NVIDIA lead includes an architectural component"); Section 6 "Scale-up is hardware"; Summary.
Problem: no measured rack-scale lead is cited. The evidence is the domain size and bandwidth (13.4 TB, 130 TB/s) and AMD's own v6.1 scaling claim for Helios (E4). The chapter shows that a 72-GPU domain existed in shipment earlier for NVIDIA; it does not show that a delivered advantage followed from it. "Lead includes" asserts a measured effect.
Fix: reword to "NVIDIA documented a 72-GPU scale-up domain in shipment about a year and a half before AMD; whether this produced a delivered lead is not measured here", or cite a dated independent multi-node measurement (the InferenceX NVL72 results are the obvious candidate) with its limits.

**5. [S] The InferenceX same-engine, same-precision result is, on the chapter's own wording, the study the chapter says does not exist. Rubric 3, 23.**
Location: proposition 5 (refuter); Section 6 "The case that the lead is architecture" first paragraph; "What the evidence allows" ("needs a fixed-code, fixed-precision cross-vendor study at one generation"); "the one independent cross-vendor study".
Problem: InferenceX in February 2026 ran the MI355X and B200 on one engine (SGLang) at FP8, which is a current-generation, fixed-code, fixed-precision, cross-vendor comparison. The chapter grades it E1 and then states that nothing at the current generation separates the two. The difference (it reports performance per cost and throughput, not delivered-to-peak; the cost model is the publisher's E5; the engine versions differ in tuning) may be real, but the chapter does not say it, and "the one independent cross-vendor study" is false by the chapter's own table of sources.
Fix: say why InferenceX does not qualify (what it measures, what is held constant, what is not) or accept that the question is narrower than "open"; replace "the one independent" by "the only independent delivered-to-peak comparison found".

**6. [S] The decode batch range of 200 to 450 is carried into the answer, proposition 1 and Summary without its assumptions. Rubric 4, 25, 26.**
Location: Answer in brief; proposition 1; Summary; Section 4 assumptions.
Problem: the figures are derived under no KV-cache traffic, 100 per cent of peak bandwidth and peak dense FP8, weights read once, a dense decoder. Each simplification moves the answer in a different direction (KV traffic raises the bytes per step so the compute-bound batch rises, or is never reached at long context; achievable bandwidth below peak lowers the ridge; a mixture-of-experts model reads a subset of weights per token). The spare-HBM column is only the capacity side. A hostile expert raises this first. The words "(derived)" in the Answer in brief do not carry the assumptions.
Fix: in the Answer in brief, proposition 1 and the Summary write "an idealised batch of about 200 to 450 at FP8 (weights only, peak bandwidth, dense model; Section 4)". Add one sentence in Section 4 giving the direction of each omission.

**7. [S] Table 1 ("documented as available") and Table 4 ("owner's statement only") apply different standards. Rubric 25; WRITING_PLAN 1.1 rule 2.**
Location: Table 1 rows H200, B200, B300 and GB300 NVL72, GB200 NVL72; Table 4 title; propositions 3 and 5.
Problem: Vera Rubin NVL72 is moved to Table 4 because its availability rests on an undated vendor page and an earnings statement. The B300 and GB300 NVL72 row rests on an undated HGX page ("shipping now"), "first delivery not documented"; the H200 row on a page "now says available"; the B200 row on a revenue statement. These are the same kind of basis and stay in the table of available parts. The figure marks Rubin "(preview)" and B200 and B300 unmarked.
Fix: add a status column to Table 1 (independent record, vendor statement dated, vendor page undated) or move the undated-page rows to Table 4. Retitle Table 1 "documented by the vendor as available".

**8. [S] AMD figures not re-opened on the as-of date are still used; the MI455X FP64 is the clearest case. Rubric 8, 11, 12, 14.**
Location: opening ("Every fact is as of 2026-12-04"); proposition 6; Table 2; Table 4 (MI455X row); Table 6 (MI300X, MI325X, MI355X); Section 2 FP64 paragraph; Conclusion 5; `critic_04_r1_response.md` fact-check item 16.
Problem: the author reports that amd.com returned 503 and that the MI355X FP8, FP16, FP64 and power, the MI300X, MI300A, MI325X rows, the MI455X FP64 label and 3.6 TB/s, the Helios 260 TB/s and the 19.6 against 23.3 conflict were not re-verified. The chapter drops the MI455X FP8 and FP16 for that reason but keeps its FP64 (5 TFLOPS), bandwidth and MXFP4 in Table 4, and uses the FP64 for proposition 6. The ledger row (04b-13) quotes the page label as "Peak Matrix FP64 Performance"; the chapter compares it with AMD "vector" FP64 for the MI355X and says the label "was not confirmed". The three AMD rows of Table 6 and the AMD ridge points quoted in Section 2 depend on pages not re-opened in the last round. The opening sentence and the table titles state the as-of date for all of them.
Fix: re-verify from a machine that reaches amd.com before close (the stop rule requires no fact-check mismatch), or state in the chapter that the AMD figures were read in earlier rounds and not re-opened on the as-of date, restrict proposition 6 to NVIDIA and AMD figures that were re-read, and align the FP64 basis label with the ledger quote.

**9. [S] The figure disagrees with the text, and its L4 tag is an author projection outside Chapter 31 with a circular basis. Rubric 16, 17, 30.**
Location: `diagram_04_gpu_generations_and_constraint.png` and Figure 4.1 caption; Section 2 and Section 4; Conclusion 2; Summary.
Problem: (a) Rubin is tagged only "L4 Facility: expected". The chapter's own reading of the Rubin step is precision-led (L1, FP8 3.5 times B300's) with bandwidth 2.4 times (L2). (b) "MI355X: Eight-GPU scale-up domain" is not a change from the MI300X (eight GPUs with seven links of 128 GB/s; the chapter says the predecessor of Helios had eight GPUs); the chapter reads the MI355X step as bandwidth 5.3 to 8 TB/s and ridge 493 to 629. (c) "H100 and H200: L2 Memory: bandwidth rises" omits that the Hopper step added FP8 and a Transformer Engine, and the text calls only the H200 bandwidth-led. (d) MI455X carries no preview or vendor-statement mark while Rubin does. (e) The L4 step is labelled *expected* with the basis "Chapters 16 and 17", which are chapters of this book; a label's basis is an evidence row or an instrument (rubric 16). A projection of the book's own, outside Chapter 31 and not labelled as the author's judgement, breaks rubric 17; it appears in the caption, in Conclusion 2 and in the Summary.
Fix: retag each node from Table 6 and the text (Rubin: L1 precision, L2 bandwidth; MI355X: L2 bandwidth); mark MI455X as vendor statement; delete the L4 node or relabel it *speculation* with the sentence "the author's judgement, tested in Chapters 16 and 17", and remove the corresponding sentence from Conclusion 2 and the Summary or move it to Chapter 31.

**10. [S] Residual future statements without a label, and a projection graded as a result. Rubric 16, 25.**
Location: proposition 6 ("AMD names an FP64 part for 2027; NVIDIA names a simulation part without figures"); Section 5 ("NVIDIA also projects up to ten times more tokens per megawatt and a tenth of the cost per million tokens ... both E4"); Conclusion 6 ("LUMI-AI and the AI Gigafactories are *expected* by EuroHPC and AMD").
Problem: the first carries no label (the table does, the proposition does not). The second grades a projection E4, which is "vendor-reported result"; a projection is not a result and carries no future label. The third attributes the Gigafactories expectation to AMD, who says nothing about them.
Fix: *expected* (AMD, product page) in the proposition; for the projection "NVIDIA projects (*expected* on NVIDIA's statement, not a result)"; split the attribution in Conclusion 6.

**11. [S, pending a check] The training-utilisation range may pool model FLOPs utilisation with hardware FLOPs utilisation. Rubric 9, 23, 25.**
Location: Answer in brief; Table 5 row 5 (Megatron, 52 per cent); Section 3 "Two ranges"; Summary; Section 1 W1.
Problem: the Llama figure is MFU. The Megatron-LM paper's throughput count includes activation recomputation, which makes its 52 per cent a hardware utilisation; the ledger (04d-35) itself notes that the MFU denominator excludes rematerialisation and HFU includes it. The chapter pools 38 to 43, 42 and 52 as "end-to-end training utilisation" and the LUMI blog's basis is not stated. A reader may take 38 to 52 as one quantity.
Fix: open the Megatron paper's FLOP formula; if recomputation is counted, label the row HFU and either separate it or say so in the range sentence; state the basis of the LUMI figure.

## C. Minor

**m1. T3.** The opening says the chapter "bears in part on T3"; the Summary says "T3 is not tested here"; Conclusion 3 calls it "the claim of T3 that Part V tests". Say once what the chapter supplies (the chip-side dates and rack powers) and that it does not test T3.
**m2. Conclusion 2 and Section 2 wording.** "The steps since 2023 are ..." is not exhaustive (H200 to B200 and MI325X to MI355X are the largest steps and are not classified); "roughly flat from Hopper to Blackwell" takes the H100 as the base, while the H200 to B200 ridge rose 52 per cent (412 to 625).
**m3. Section 5, "2.1 TB (B300)".** Eight times 288 GB is 2.3 TB; 2.1 TB is the HGX page figure, and Table 6 uses 288. Say which SKU, as Table 1 requires.
**m4. Practical guide step 6.** "The 2 FLOP per byte of a batch-1 decode step" holds at FP8 weights only (1 at FP16, 4 at FP4). Add the precision.
**m5. Reader-facing repository path.** Proposition lead-in says "traced in `research/trace_04.md`"; that file is not part of the published manuscript. Cite Appendix A or remove.
**m6. Conclusion 3.** "The two newer generations publish none" sits against the DGX guide, which the chapter says covers GB200 and GB300 together; GB300 has a documented range, not none.
**m7. Usage-mode table, Mode 5.** "High batch is available" is an assertion with no evidence in the chapter, in a table said to quantify nothing.
**m8. Buyer advice in Section 4.** "For a decode-bound buyer the bandwidth-led and capacity-led steps help ..." is a conclusion of the book outside the conclusion sections (rubric 17); it already appears in Conclusion 2. Cut from Section 4.
**m9. Answer in brief.** "Three things can be concluded and one cannot" does not enumerate the three; the reader counts two or four.
**m10. Europe.** Conclusion 6 draws "a programme that depends on a date in 2027 depends on a vendor's or a funder's statement" from a list of installed systems, which does not follow; and "none of the Blackwell or Rubin generation" omits that MI355X systems exist at ranks 65 and 71 (text, Section 7). Say that the top-50 cut leaves out the newest installed AMD generation.
**m11. Open items outside the chapter text.** `docs/29_references.md` integration, `renumber_sources --apply`, `format_citations --fix` and `update_reference_backlinks` are not run; source 485 is now uncited and must be dropped; `bookengine test` and `audit_references` were not run. These must be done before the stop rule (e) can be met.
**m12. E1 rule.** The condition for E1 in the grade cells ("author independent of both vendors", "operator, method on the page", InferenceX "vendor staff contributing recipes") is the chapter's own; cite the Chapter 2 definition or add the rule there.

## D. Checks that passed

Length under the ceiling. Seven propositions, each with a named section. Sparse and dense are kept apart in text and tables; the Rubin 50 PFLOPS is not carried into any ratio. The two Rubin bandwidths are both in Table 6 and the chronology is declared unestablished. The LUMI row is verified and its unit stated. The MI455X FP8 and FP16 are not used. Table 8 states its criterion and the 15 rows match the count. The MLPerf rules sentence is now what the rules say. The "partisan" wording is gone and one limits sentence covers both SemiAnalysis uses. Series titles are written as the registry spells them. No anthropomorphism found beyond idioms ("the design runs regular work"). The Hansa sentence matches the profile.

## Verdict

Not closable. 11 substantive objections remain (1 to 11, of which 11 is pending a one-line check against the Megatron paper) and 12 minor (m1 to m12). Of the r1 list, 17 of 20 substantive items are resolved or resolved by the stated alternative (item 16 is the recorded gap); the residue and the new problems are in the argument that the revision itself created: the T0 verdict (1), the two readings of the 2024 study (3, 5), the rack claim (4) and the figure (9). Priority for round 3: 8 (re-verify AMD pages), 1 and 6 (T0 and the batch range, one table with both precisions and the stated assumptions), 3, 4 and 5 (rewrite proposition 5 and Section 6 as one coherent claim), 9 (redraw the figure from Table 6), then 7, 10, 11 and 2.
