# Critic report, Chapter 4 (GPUs), round 1

Date: 2026-12-04. File reviewed: `docs/04_gpus.md` (branch `chapters/04-gpus`). Against `research/QUALITY_RUBRIC.md`, the Chapter 4 brief (`research/WRITING_PLAN.md` section 2.1 and 0.1), `docs/CHAPTER_AUTHORING_GUIDE.md`. Companion files read for cross-checks: `research/claims_04.md`, `research/open_issues_04.md`. The chapter was not edited.

Prose length by script (tables, code, citations and `## Sources` removed, headings and conclusions kept): about 7,300 words against a ceiling of 7,000.

Severity: S = substantive (blocks closing), m = minor. Rubric item numbers refer to `QUALITY_RUBRIC.md`.

## A. Argument against survey

**1. [S] The research question is not answered by the evidence; it is answered by "open". Rubric 1, 2.**
Location: research-question box and "Answer in brief" (lines 5 to 7); proposition 5 (line 23); Section 6 "Where the evidence leaves it".
Problem: the question asks "which part of the GPU's lead is architecture and which is software". The answer is "both, and the evidence does not yet separate them". Rubric 1 requires a question "that can be answered from the evidence the chapter uses". The chapter then states in Section 6 a narrower answer (specification parity points to software; rack-scale lead includes an architectural component), which is the real finding, but the box and proposition 5 say "left open". Propositions 5 and 7 are statements of absence ("no study holds software constant"; "the export-control position is not established here"). Neither is a claim that can be wrong (rubric 2). Two of seven propositions are therefore not propositions.
Fix: re-pose the question as one the evidence can answer ("What can a buyer in December 2026 conclude from E1 to E4 evidence about the sources of the GPU lead, and what cannot be concluded?"). Replace proposition 5 with the narrow, falsifiable claim of Section 6 ("at specification parity the delivered gap in 2024 is software-attributable at the framework level; at rack scale an architectural component exists"), and state what measurement would refute it. Move proposition 7's non-finding into the Scope line, and make the proposition a claim ("every large European public GPU system on the November 2026 list is NVIDIA or AMD", with the selection limit in 24).

**2. [S] The opening says the chapter tests T1 "most directly"; nothing in the chapter tests T1. Rubric 21.**
Location: opening paragraph (line 3) against Summary (line 361).
Problem: the Summary concedes "T1 is open from this chapter alone". No proposition and no table compares architectures or workloads beyond a GPU's own fit. T3 is invoked in "What this means" 3 but never named in the opening or Summary.
Fix: say in the opening that the chapter supplies the GPU side of the T1 test and that Chapters 5, 6 and 14 complete it; name T3 in the opening and Summary, or drop it from conclusion 3.

**3. [S] T0 is "supported" on peak ratios, which are not the binding constraint of deployments. Rubric 17, 21, 22 and the T0 disconfirmer.**
Location: Summary, T0 paragraph (line 361); conclusion 2 (line 306); Figure 4.1 caption (line 13); proposition 2 (line 20).
Problem: T0 (WRITING_PLAN 0.1) is about "the binding constraint of leading deployments". The chapter shows only a ratio of peak FLOP/s to peak bytes/s, which is a property of the part. Which layer binds depends on the workload and the batch (the chapter's own Section 4 says compute binds only at 200 to 450 concurrent streams, and Table 5 shows training MFU at 38 to 52 per cent, so W1 is not shown to be compute-bound or memory-bound at all). The move "from L1 to L2" is therefore shown, at most, for W3 below the ridge batch. The caption goes further ("arithmetic (L1) up to Ampere ... the facility (L4) beyond"): no evidence is given that arithmetic limited anything up to Ampere (the table shows the ratio rising from 139 to 201 already at A100), and no section argues that L4 binds; Section 5 defers it to Chapters 16 and 17 and states that Rubin and Helios rack power are unpublished.
Fix: restrict the T0 claim to "the machine balance moved so that decode below batch ~200 to 450 is memory-limited", say W1 is not decided, cut "up to Ampere" and "L4 beyond" from the caption or mark the L4 step as the book's expectation resting on Chapters 16 and 17, and grade T0 "supported for W3 balance, open for deployments".

**4. [S] "The ratio has been flat since Hopper" is contradicted by the chapter's own Table 6 and by the batch sequence. Rubric 23, 26.**
Location: Section 2 "Precision-led steps" (line 104); Section 4 second reading (line 216); Summary ("has been flat since", line 361); proposition 2.
Problem: Table 6 gives ridge points of 591 (H100), 412 (H200), 625 (B200, B300), 911 (Rubin), 493 to 436 (MI300X, MI325X), 629 (MI355X), 863 (MI455X). Rubin is 54 per cent above H100, MI455X 75 per cent above MI300X. The prose says "the batch needed to reach the peak did not fall" and lists 295, 206, 312, 456; 206 is a fall of 30 per cent from 295. The "flat" claim in Section 2 uses FP16 on an HGX B200 board figure (2,250 TFLOPS per GPU, 281) while Table 6 uses the top-SKU blog's FP8 5,000 (625); the two analyses use different B200 inputs, which Section 3 ("The SKU") says "must not be mixed". The 281 mixes the HGX board FP16 with the blog's 8 TB/s.
Fix: one precision, one SKU, one table. State the result honestly: roughly flat from H100 to Blackwell, up again at Rubin and MI455X on a precision-led step. Reword "did not fall" to "fell once (H200) and has risen since". Remove "flat since" from the Summary.

**5. [S] The same step is called memory-led and arithmetic-led. Rubric 23.**
Location: Section 2 "Memory-led steps" (line 102); conclusion 2 (line 306); Section 4 first reading (line 214).
Problem: B300 is listed as a memory-led step ("changed memory more than arithmetic"), yet bandwidth is unchanged at 8 TB/s, FP8 is unchanged, dense FP4 rises 50 per cent and capacity rises 50 per cent. Section 4 then says B200 to B300 "is close to" the case of raised FLOPS with unchanged bandwidth. Conclusion 2 tells a bandwidth-bound buyer that memory-led steps help them (H200, MI325X, B300), which is false for B300 on bandwidth. "Memory" conflates capacity and bandwidth throughout.
Fix: split the category into "bandwidth-led" (H200, MI325X), "capacity-led" (B300) and "precision-led" (B300 FP4, Rubin, MI455X), and rewrite conclusion 2 with the split. Say which of the two a decode-bound buyer gains from.

**6. [S] The "case for software" proves less than it is credited with; the step to "points to software" does not follow. Rubric 3, 4 and "argument step that does not follow".**
Location: Section 6 case-for-software paragraph 3 and "Where the evidence leaves it" (lines 252, 264).
Problem: gains on unchanged hardware (NVIDIA reruns, Intel gpt-oss, Qwen3-VL) show that software changes absolute performance. They do not show that the vendor's lead over a rival is software, which is the counter-position. The Rubin result "beyond the specification ratios" is described one paragraph earlier as "undecomposed: software, precision format or the benchmark's settings", then used in the conclusion as evidence that points to software. The only study that compares vendors on delivered performance (the December 2024 GEMM test) is two generations old, as the chapter says, and the "persistence of the lead" at today's generation is not measured anywhere in the chapter.
Fix: state the inference rule ("same-hardware gains show software matters in absolute terms; only cross-vendor delivered-to-peak gaps at parity bear on the lead"), drop the Rubin result from the software column or list it as undecomposed, and say that no current-generation cross-vendor delivered-to-peak comparison was found.

**7. [S] Asymmetric treatment of one source. Rubric 3.**
Location: Section 6, "The case that the lead is architecture" ("The source is partisan in tone and the data a snapshot", line 256) against the case for software (line 250).
Problem: SemiAnalysis is the E1 source for the software case (the December 2024 study) and is used without such a caveat; the same organisation's InferenceX is dismissed as "partisan in tone" when it supports the architecture case. Tone is not a ground for discounting data; the limits that matter (vendor help, cost models sold by the publisher, snapshot) apply to both and are stated only at the end.
Fix: apply the same limits sentence to both uses of SemiAnalysis where each is first cited; delete "partisan in tone" or support it with a quotation and a reason.

**8. [S] The strongest form of the counter-position is not stated. Rubric 3.**
Location: Section 6 opening and "case for software".
Problem: the counter-position "the lead is mainly software and ecosystem" is argued almost wholly from benchmark snapshots. Its strongest form is about ecosystem: libraries, collective-communication tooling, hiring, framework defaults, procurement habit, and the fact that a kernel is written for one SM design. The evidence offered is a developer count that the chapter calls unaudited, one competition-authority opinion of 2024 and AMD's own HIP statement. The chapter also concedes that "the programming model and the hardware are one design", which dissolves the dichotomy of the research question without saying so.
Fix: state the strong version in one paragraph (software and architecture are co-designed, so "mainly software" and "mainly architecture" are not exclusive), say what evidence would separate them (a fixed-code, fixed-precision, cross-vendor study at the current generation), and keep the "left open" only for that question.

## B. Grade discipline, peak against result, dense against sparse

**9. [S] "Independent measurements deliver about 40 to 75 per cent of peak" mixes unlike things and overstates independence. Rubric 9, 25.**
Location: Answer in brief (line 7); Table 5 and line 132; Summary (line 359).
Problem: of five rows, two are E4 (Meta's own run, NVIDIA's library paper) and are not independent. The three E1 rows are one GEMM microbenchmark (two rows from one source) and one operator blog. GEMM utilisation is an upper envelope of training MFU, so putting 73 per cent GEMM beside 38 per cent end-to-end MFU in one range is a category mixture; the range is not a "delivered fraction of peak" of any single kind of work. The Llama row has no stated peak ("about 1,000 implied").
Fix: report two ranges separately (kernel-level GEMM 47 to 73 per cent, one source, 2024; end-to-end training 38 to 52 per cent, E4) and drop "independent" from the answer in brief and the Summary. Add n to every range.

**10. [S] LUMI row may be a scope error that changes the utilisation by a factor of two. Rubric 12, 25, 26.**
Location: Table 5, row 3 (line 128).
Problem: the ledger row 04c-37 says the largest job was 768 nodes with 6,144 "virtual GPUs", which is eight per node, i.e. each MI250X package of two dies counted as two GPUs. The table divides 161.2 TFLOPS "per GPU" by 383 TFLOPS, which is the peak of the whole package (the chapter's own Table 2 says "package of two dies"). If 161.2 is per die, the peak is about 191.5 and the utilisation is about 84 per cent, not 42; if 161.2 is per package, the table must say so. The scope is not stated in Table 5.
Fix: re-open the blog, state the unit of the 161.2 figure, compute against the matching peak, and write the scope in the cell. Until then remove the row from the "40 to 75" range.

**11. [S] The grade "E1, with caveats" is not in the scheme. Rubric 9, 25.**
Location: Table 5 grade column; Section 3 InferenceX paragraph (line 145).
Problem: E1 is "a measurement by a party independent of the vendor under a published method". For the GEMM study the chapter records that "AMD had pre-publication access and supplied builds" and for InferenceX that "vendor staff contributed recipes and debugging". Either the measurement is independent or it is not; "with caveats" lets a reader take the grade at face value and skip the limitation column.
Fix: decide per row (E1 or E4) and give the reason in the grade cell; or add the rule to Chapter 2 and cite it. The MLCommons "E1 as to the round" (line 136) is the same problem: an organiser's statement of the number of submitters is documentation of scope (E2 at most), not a measurement.

**12. [S] MI455X FP8 figure is probably sparse, and Table 6 builds a row on it. Rubric 25 (dense against sparse).**
Location: Table 2 MI455X row (line 81); Table 6 row MI455X; artefact `GPUS` dict.
Problem: Table 2 gives "FP8 20.1; FP16 5 dense; MXFP4 40.3". For MI355X the FP8 to FP16 ratio is 2.0 (5.03 to 2.52); here it is 4.0 (20.1 to 5). Either the FP8 figure is not dense or the FP16 figure is anomalous; the chapter marks only FP16 as dense. If FP8 20.1 is sparse, the dense figure is about 10 and the ridge point falls from 863 to about 431, which reverses the "AMD ridge nearly doubled" reading and changes Table 6's batch column. The same applies to "MXFP4 40.3" with no stated basis.
Fix: state the basis for every MI455X figure from the source footnote, or exclude the row from Table 6 until it is stated; add a basis column to Table 2.

**13. [S] The Rubin ridge and the "5.7 times" rest on an unestablished chronology and a derived FP8. Rubric 11, 25.**
Location: Section 3 "The date" (line 118); Table 6 Rubin row; Section 4 first reading; Table 1 limitation ("revised downward").
Problem: the chapter calls the 19.2 TB/s HTML page the "later" document and the 22 TB/s markdown page and blog the earlier. The HTML page is undated (open issue 3 in `open_issues_04.md`: "the HTML product page is undated"); the markdown copy was retrieved on the same day. "Revised downward" is an inference. The 17.5 PFLOPS FP8 is half of 35 by analogy with other generations, not read as dense. Table 6's Rubin row (ridge 911, batch 456, 480 tokens/s, 5.7 times H100) depends on both.
Fix: give Table 6 two Rubin rows (19.2 and 22 TB/s) or a sensitivity line (bound 480 against 550; 5.7 against 6.6), say that the order of the two documents is not established, and mark the FP8 input as derived in the table, not only in the paragraph.

**14. [S] The FP64 "specialisation" proposition outruns its sources. Rubric 2, 25.**
Location: proposition 6 (line 24); Section 2 "General purpose is narrowing" (line 106); Table 4 row "Rubin HPC".
Problem: (a) The proposition says both vendors "name separate parts for it"; for NVIDIA the only source is a one-line "designed to accelerate simulation and data processing" with "no specification opened"; it does not mention FP64. (b) "Fell sharply in the latest parts of both major vendors": AMD's MI300X to MI355X is 81.7 to 78.6, a four per cent fall; only the MI455X (5) is sharp. NVIDIA's B200 to Rubin is 37 to 33. Only the B300 (1.25) is sharp. (c) FP64 is compared across tensor and vector bases (H100 "tensor 67", MI300X "vector 81.7", MI250X "matrix 95.7"). (d) The text itself says "the sources show the numbers and not the intent", which contradicts proposition 6 and Section 4's "the arithmetic shows why the vendors raised memory".
Fix: state each FP64 figure with its basis, restate the proposition as "FP64 is falling in the AI-oriented parts that are the latest in the NVIDIA B300 and AMD MI455X lines; AMD names an FP64 part for 2027, NVIDIA names a simulation part without figures", and delete "why the vendors raised memory".

**15. [S] Announced against available: the central "unit of delivery" proposition rests on a rack with no documented delivery. Rubric 25; WRITING_PLAN 1.1 rule 2.**
Location: proposition 3 (line 21); Table 1 GB200 NVL72 row ("Not documented: no first rack delivery found"); Section 5; Section 6 "Scale-up is hardware".
Problem: the chapter argues that the unit of delivery moved to a 72-GPU rack and that the NVIDIA lead "includes an architectural component, the 72-GPU domain". The ledger (open issue 6) found no first delivery of a GB200 NVL72 and no shipping status on the product page. The reader is not told on what basis the rack counts as available (an MLPerf Available-category submission? an operator?). The Vera Rubin NVL72 row sits in the table of available parts on the strength of NVIDIA's earnings statement, though Rubin was Preview in MLPerf Inference v6.1 two months earlier.
Fix: cite a dated, independent record of GB200 or GB300 NVL72 in service (an MLPerf Available entry, an operator announcement with a date) or reword proposition 3 to "announced in 2024, availability not documented in the sources opened". Move Vera Rubin NVL72 to Table 4 or add a status column (shipping per vendor, E4; no independent confirmation).

**16. [S] No audited MLPerf result is read; the brief's E1 evidence base is absent. Rubric 4, "missing limit a hostile expert would raise first".**
Location: Section 3 "The audited benchmarks" (lines 134 to 145).
Problem: the brief lists "audited MLPerf results (E1)" as the evidence. The chapter states that the results tables were not readable and so states no ranking, and then uses vendors' summaries of the same rounds (E4). That is honest, but the consequence is that the chapter's sole audited evidence is the rules, and proposition 4 and the T2 verdict lean on them. "The rules forbid the comparisons peaks invite" overstates: the rules forbid comparing MLPerf results with non-MLPerf results; they do not address peak-based rankings.
Fix: read the results from the MLCommons results repositories (the CSV or JSON summaries are public), add at least two Available-category rows per vendor to Table 5 with system scope and chip count, or record the gap in `open_issues_04.md` and in the Scope line. Reword the rules sentence to what the rules say.

**17. [S] T2 is graded "supported" with no evidence about token cost. Rubric 21, 22.**
Location: Summary, T2 sentence (line 361); conclusion 1 (line 305).
Problem: T2's disconfirmer is evidence that "peak figures or list prices predict token cost as well as the ledger does". The chapter excludes cost per token and the ledger (Scope), compares nothing against a ledger term, and has no E1 token-level measurement. What it shows is that peaks differ by basis and delivered fractions are below peak, which motivates T2 and does not test it.
Fix: grade T2 "motivated, not tested here; Chapter 15 tests it".

**18. [m] Peak, sustained, delivered, result, specification are not kept apart. Rubric 23.**
Location: Section 3 heading "Peak against sustained"; Table 5 "Delivered against peak"; line 132.
Problem: "sustained" is in the heading and never defined; the section uses "delivered", the Chapter 2 term is "utilisation" and "MFU". Section 3 also says "peak" for the vendor figure and for the figure "used" in Table 5.
Fix: use "specification" for the vendor figure, "delivered" for the measured, define once or drop "sustained".

## C. Future statements, labels, superlatives, anthropomorphism

**19. [S] Unlabelled forward statements. Rubric 16.**
Location: (a) proposition 7 ("the next generation is expected in 2027") has no label basis or owner; (b) conclusion 5 ("the MI430X is expected in 2027") without the italic label; (c) Section 6 "AMD says ... deployments should increase substantially in the fourth [quarter]" (line 258); (d) conclusion 6 "the next step is on the order books" (an idiom, a claim about unsigned orders, no source); (e) Table 4 rows for Rubin HPC and Crescent Island are labelled *expected* with no date, no specification and no decided instrument ("No specification opened", "No availability date"); (f) section 6: "the scale-up gap is being closed by shipment" before the *expected* label.
Fix: label each with the exact word, the owner and the basis (instrument, dated statement). Re-label (e) *speculation* if no date or instrument is available, or keep *expected* only with the dated statement quoted. Delete "on the order books". Proposition 7's "next generation" is ambiguous (Rubin and MI455X are said to have shipped in 2026); say which.

**20. [m] Superlatives and unsupported adjectives. Rubric 7.**
Location: "the best-documented GPU training runs" (line 47); "the measurement that most directly isolates software" (line 250, and the next sentence says it cannot separate software from hardware); "the first European exascale system" (line 270, attributed, acceptable); "first service provider" and "first partition designed for AI" (quotes, acceptable).
Fix: replace the first two with "two documented runs" and "the measurement of 2024 closest to separating". Keep attributed "first" as quotation.

**21. [m] Anthropomorphism and personification. Rubric 24.**
Location: "The design asks for regular work" (line 35); "a kernel records what this hardware offers" (line 248); "the arithmetic shows why the vendors raised memory" (line 218; also attributes intent); "the batch ... pays for" (line 216, acceptable idiom, but "capacity is what pays for batch" is loose).
Fix: "The design runs regular work at full efficiency"; "a kernel is written to what this hardware offers"; replace the third as in 14.

**22. [S] The book's own conclusions appear outside the conclusion sections. Rubric 17.**
Location: Section 2 "General purpose is narrowing" ("A buyer whose W1 work is simulation ... should read the FP64 row and not the AI price list", line 106); Section 4 ("capacity is what pays for batch", "the arithmetic shows why"); Section 6 "Where the evidence leaves it" (the chapter's answer to its research question sits in a section not headed as a conclusion); Section 5 "which is the L3 step of the diagram".
Fix: keep buyer advice in "What this means" (it already repeats it in conclusion 5), report in Sections 2 and 4, and rename the Section 6 close "What the evidence allows" with a statement that it is the book's reading, or move the narrow answer to "What this means".

## D. Scope, length, structure, red thread

**23. [m, but a ceiling breach] Length. Rubric 28.**
About 7,300 words of prose against a 7,000 ceiling ("a ceiling, not a goal; delete before adding").
Cuts, in order of least loss: (i) Section 1 cache sizes (128, 192, 256 KB; 6, 40, 50 MB) are used by no proposition; cut the passage to one sentence; (ii) Section 7 "What is installed" and "What is expected" list nine programmes and a deck; keep Table 8, the two commercial examples and the three expected items that affect a buyer, cut the rest to the ledger; (iii) the export-control paragraph (about 230 words) reproduces details of a rule the chapter says it has "not read in full" and ends with "does not establish"; the brief asks for a cross-reference to *AI Export Control* (Chapter 6); reduce to the cross-reference and one sentence saying that the position is not established; (iv) Section 4 re-derives arithmetic intensity and the roofline, which Chapter 2 owns (rubric 6, 14), and Section 1 "W2 and W3" repeats Chapter 2's decode mechanism; keep the numbers, point to Chapter 2 for the definitions; (v) the "72 times" sentence appears twice (line 70 and line 104) and the Rubin 50 PFLOPS caveat four times (Table 1, line 43, Section 3, Summary).

**24. [S] Europe: selection effect and a partial-rule summary. Rubric 4, 18.**
Location: proposition 7; Table 8; conclusion 6; export-control paragraph (line 299).
Problem: (a) "European public GPU capacity rests on two vendors" is drawn from the top 100 of a voluntary HPL list; machines not on the list, and commercial capacity such as Deutsche Telekom's Blackwell cloud, are outside it, and Table 8 contains Eni (a company), Nebius (a company), CSCS (Switzerland, which the table marks as not an EU state) and a Danish public-private centre, so "public" is not accurate. Intel Max GPUs in Europe, if any exist below rank 100 or off the list, are not searched. (b) The chapter gives paragraph-level detail of 91 FR 74970 (section 744.24, ECCN notes, 12,000,000 TPP, named countries) while stating that Supplement No. 1 to Part 740 and the other provisions were not read. A partial reading presented as detail is a legal-accuracy risk; rubric 18 requires the instrument and article to be verified.
Fix: state the selection limit in proposition 7 and conclusion 6, replace "public" by "on the list". Reduce the rule to what was verified, quoted, with the paragraph reference, or cross-refer only.

**25. [m] Brief coverage gaps. Rubric 27; brief section 2.1.**
(a) The brief names "CUDA, ROCm, oneAPI"; Section 6 contains no oneAPI and treats Intel only in tables, with Gaudi's software unmentioned. (b) "Allocation to European customers" is reported as not found; acceptable, but the limit belongs in the Scope line, not only in Section 7. (c) "Independent teardown or measurement" is covered only for 2024 and one blog. Fix: add two sentences on oneAPI/SYCL with a source (the Martin study already uses SYCL), or state in Scope that it is not covered.

**26. [m] Unverified value retained in the text. Rubric 8, 12.**
Location: Section 1, "328 KB for the Blackwell data-centre capability 10.0, a value read from a flattened table by column order and so probable rather than certain" (line 39); open issue 10 records an earlier reading of 228 KB.
Problem: a number the writer says is probable, with a conflicting earlier reading, is printed in a figure-bearing sentence. Rubric 12 says unverifiable items are removed or recorded.
Fix: remove the 328 KB figure or confirm it against the guide's live table, and keep only the 164 and 228 KB values.

**27. [m] Red-thread names and usage-mode table. Rubric 20, 21, 23, 27.**
Names are exact in the opening and Summary (L1 Silicon, L2 Memory, L3 Interconnect, W1 Train, W2 Prefill, W3 Decode, E3 Vendor specification, E4 Vendor-reported result, the six mode names). Two exceptions: "W4 Retrieve and embed" and "W5 Perceive at the edge" appear only in the Scope line and the Nordvik YAML in short form (`W4`, `W5`); the Summary names "L1 Silicon, L2 Memory and L3 Interconnect" but not L4 Facility, although it says "the facility binds" and Figure 4.1 includes L4. The "Across the usage modes" subsection is placed after "What this means", not before "Nordvik Region and Hansa Mutual" as a sibling of the Summary's preceding sections; this is allowed by the guide, but the table's "What the generation record implies" column states Mode 5 conclusions ("rack power and the facility bind first") with no evidence in the chapter.
Fix: name L4 Facility in the Summary if it is claimed, delete the Mode 5 claim or add the basis.

**28. [m] Hansa Mutual and Nordvik Region consistency. Rubric 27.**
Hansa's paragraph says compute "that entities outside the Union use sits in a separate arrangement under export-control review, as the profile says". Confirm the sentence against `docs/EXAMPLE_ORGANISATIONS.md`; the chapter should not carry profile facts that the profile does not hold. Nordvik YAML parses (checked by eye); the artefact script is under 60 lines.

## Checks that passed

No em-dashes in prose. No rhetorical-question transitions. Series titles written as the registry spells them (*AI Export Control*). The arithmetic of Table 6 reproduces from the artefact (checked: H100 591/295/83.8; Rubin 911/456/480; MI455X 863/431/582.5; spare-HBM column). The ratios 139, 201, 295 and 281 reproduce from the stated inputs. The 5.7, 2.3, 2.4 and 1.43 ratios reproduce. Proposition count (seven) is in range. Tables 1 to 4 carry the limitation column and mark announced against shipped for most rows; the Rubin 50 PFLOPS sparse caveat and the AMD 19.6 against 23.3 conflict are handled well. Vendor "up to ten times" and "close to 2x per GPU" are correctly kept at E4 and not carried into a conclusion.

## Verdict

Not closable. The chapter is stronger than a survey: it has propositions, a limitation column, a careful dense-against-sparse discipline in prose and an honest account of what was not read. But the T0 verdict is not supported by the evidence offered (3, 4, 5), the counter-position is not argued symmetrically (6, 7, 8), the headline "40 to 75 per cent independent" range mixes unlike things and may contain a scope error (9, 10), two rows of Table 6 rest on unverified basis or chronology (12, 13), the central rack claim has no documented delivery (15), and the only audited evidence the brief names was not read (16). The chapter is also over the length ceiling.

Count: 20 substantive (1 to 17, 19, 22, 24) and 8 minor (18, 20, 21, 23, 25, 26, 27, 28); 28 objections in total. Objection 23 (length) is minor under the rubric but is a breach of a stated ceiling and must be fixed before close.

Priority for round 2: 10 (verify LUMI unit), 12 and 13 (Table 6 rows), 3, 4 and 5 (re-derive T0 on one table), 15 and 16 (evidence), then the Section 6 rebalance (6, 7, 8), then the cuts (23).
